<h1>Kecepatan, Gaya, dan Kelincahan: Jacobian dan Statika Robot</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Buku 29 membahas pemetaan diferensial kecepatan dan statika gaya manipulator serial dari posisi sendi ke kecepatan spasial ujung efektor melalui matriks Jacobian geometris maupun analitis, sifat aljabar dan rank Jacobian, analisis singularitas kinematis, elipsoid manipulabilitas, bilangan kondisi, pemetaan gaya statis melalui prinsip kerja virtual (τ = J^T F), kekakuan mekanis serta kepatuhan (compliance), dan antarmuka ke pengendalian gaya. Formulasi penuh kinematika posisi maju dan mundur tetap menjadi cakupan Buku 28, sedangkan penurunan dinamika inersia, Coriolis, dan gravitasi manipulator dibahas pada Buku 30.</p>

<details>
<summary><h2>Bab 1: Peta Kinematika Kecepatan dan Statika Robot</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan hubungan antara kinematika posisi, kecepatan ujung-efektor, singularitas, dan statika gaya pada manipulator seri.</p>

  <details>
  <summary><h3>A. Posisi Buku 29 dalam rangkaian robotika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cakupan Jacobian kecepatan dan statika robot serta batasnya terhadap kinematika posisi dan dinamika (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara posisi q, kecepatan q_dot, dan gaya tau</li>
    <li>Perbedaan kinematika diferensial dan dinamika benda kaku</li>
    <li>Kaitan menuju kontrol gaya dan dinamika</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kinematika diferensial</em> memetakan kecepatan sendi <strong>q&#775;</strong> ke kecepatan ujung-efektor <strong>v</strong> melalui matriks Jacobian <strong>J(q)</strong>, sedangkan <em>statika robot</em> memetakan gaya ujung-efektor <strong>F</strong> ke torsi sendi <strong>&tau;</strong> melalui transposnya <strong>J<sup>T</sup>(q)</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun peta alur belajar dari kinematika posisi hingga statika dan kontrol gaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lengan robot 2-sendi sudah diketahui posisi ujungnya (x, y) dari fungsi kinematika maju. Untuk mengatur kecepatan pengelasan 0,2 m/s dan gaya tekan 50 N pada benda kerja diam, kita memerlukan matriks Jacobian <strong>J</strong> dan transposnya <strong>J<sup>T</sup></strong>. Latihan: komponen mana yang dibahas pada dinamika (Buku 30) namun belum dihitung pada statika? (Kunci: percepatan sendi, gaya inersia, Coriolis, dan sentrifugal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Peta konsep awal; kinematika posisi dasar dibahas pada buku sebelumnya dan dinamika pada Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama dari kinematika maju menuju dinamika dan kontrol gaya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks Jacobian hanya digunakan untuk menghitung kecepatan dan tidak berkaitan dengan torsi sendi.</p>
  </details>

  <details>
  <summary><h3>B. Ruang sendi dan ruang tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan koordinat ruang sendi dan ruang tugas beserta dimensi vektor kecepatannya (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor sendi q berdimensi n</li>
    <li>Vektor tugas x berdimensi m (maksimal 6 di ruang 3D)</li>
    <li>Klasifikasi manipulator kurang, pas, dan redundan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ruang sendi</em> (<em>joint space</em>) memuat sudut sendi putar &theta;<sub>i</sub> dan perpindahan sendi prismatik d<sub>i</sub> dalam vektor <strong>q</strong> &isin; &Ropf;<sup>n</sup>. <em>Ruang tugas</em> (<em>task space</em>) memuat posisi dan orientasi ujung-efektor dalam vektor <strong>x</strong> &isin; &Ropf;<sup>m</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai n dan m untuk mengklasifikasi jenis kebebasan mekanisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Manipulator planar 2R yang bekerja pada bidang (x, y) memiliki n = 2 dan m = 2 (pas). Lengan planar 3R untuk tugas posisi saja memiliki n = 3 dan m = 2 (redundan dengan 1 derajat redundansi). Latihan: sebuah robot industri 6-DOF yang mengatur posisi dan orientasi 3D penuh memiliki nilai n dan m berapa? (Kunci: n = 6 dan m = 6.)</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi dimensi ruang sendi dan ruang tugas manipulator seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan ukuran matriks Jacobian m kali n pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah sendi n dengan jumlah koordinat posisi saja tanpa memasukkan komponen orientasi.</p>
  </details>

  <details>
  <summary><h3>C. Kebutuhan praktis kecepatan dan gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi skenario industri yang menuntut kendali kecepatan ujung-efektor dan pembatasan torsi sendi (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan laser dan pengelasan berkecepatan konstan</li>
    <li>Perakitan presisi dengan gaya kontak terkendali</li>
    <li>Batas aman torsi motor di dekat batas jangkauan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam operasi nyata, lintasan ujung-efektor menuntut kecepatan tangensial konstan atau gaya kontak tertentu. Kecepatan sendi yang berubah mendadak dapat melebihi batas aktuator bila konfigurasi mendekati singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persyaratan tugas dalam satuan ruang tugas (m/s, rad/s, N, Nm) sebelum dikonversi ke ruang sendi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proses pemolesan meja kaca, robot wajib menekan dengan gaya vertikal F<sub>z</sub> = -20 N sambil bergerak horizontal v<sub>x</sub> = 0,1 m/s. Tanpa Jacobian, insinyur tidak dapat menghitung torsi tiap motor untuk menahan gaya 20 N tersebut. Latihan: mengapa kecepatan sendi bisa melonjak drastis walau v<sub>x</sub> tetap konstan? (Kunci: ketika lengan mendekati posisi lurus penuh atau singularitas sehingga komponen Jacobian mengecil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Motivasi rekayasa untuk kecepatan diferensial dan statika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke Bab 10 (singularitas) dan Bab 16 (transmisi gaya).</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan lintasan hanya berdasarkan posisi titik awal dan akhir tanpa memeriksa batas kecepatan dan torsi sendi.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi notasi dan satuan SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan notasi vektor kolom, superskrip kerangka, dan satuan SI konsisten sepanjang buku (Craig, 2022, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor kecepatan linier v (m/s) dan sudut omega (rad/s)</li>
    <li>Notasi superskrip kerangka rujukan kiri</li>
    <li>Pemisahan gaya F (N) dan momen tau/n (Nm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh perhitungan kecepatan menggunakan satuan SI: panjang dalam meter (m), sudut dalam radian (rad), kecepatan sudut dalam rad/s, gaya dalam Newton (N), dan torsi dalam Newton-meter (Nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan setiap sudut derajat dan kecepatan RPM ke radian dan rad/s sebelum mengalikannya dengan matriks Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang lengan L = 50 cm dan kecepatan sendi 60 RPM, ubah ke L = 0,5 m dan &theta;&#775; = 2&pi; &approx; 6,283 rad/s. Kecepatan ujung menjadi v = L&theta;&#775; = 3,14 m/s. Latihan: ubah kecepatan sudut 180 derajat/detik ke rad/s. (Kunci: &pi; &approx; 3,1416 rad/s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar notasi dan satuan SI untuk seluruh bab Jacobian dan statika.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat faktor skala saat menghitung torsi dan kelincahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang dalam milimeter atau sudut dalam derajat langsung ke rumus v = &omega;L.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan prasyarat aljabar linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyegarkan operasi perkalian matriks, transpos, rank, dan determinan yang dipakai pada Jacobian (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian matriks dimensi m x n dengan vektor n x 1</li>
    <li>Rank dan ruang nol (null space) untuk redundansi</li>
    <li>Determinan dan invers untuk matriks persegi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Jacobian <strong>J</strong> berukuran m&times;n. Transposnya <strong>J<sup>T</sup></strong> berukuran n&times;m. Nilai <em>rank</em> menyatakan jumlah arah gerak bebas yang dapat dihasilkan ujung-efektor pada konfigurasi saat ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kecocokan dimensi sebelum melakukan setiap operasi matriks kecepatan atau gaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk manipulator 2R, <strong>J</strong> berukuran 2&times;2. Jika determinannya det(<strong>J</strong>) = 0,40 &ne; 0, maka <strong>J</strong> memiliki rank penuh 2 dan dapat dibalik. Latihan: jika <strong>J</strong> berukuran 2&times;3 dan memiliki rank 2, berapa dimensi ruang nolnya? (Kunci: n - rank = 3 - 2 = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prasyarat aljabar linier operasional; teori ruang vektor penuh berada pada cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Bab 4, Bab 9, Bab 10, dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung determinan pada matriks Jacobian non-persegi (misal 2 kali 3).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kecepatan Linier dan Sudut Benda Kaku</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau gerak sesaat benda kaku di ruang tiga dimensi sebagai fondasi penurunan kecepatan tautan manipulator seri.</p>

  <details>
  <summary><h3>A. Turunan waktu vektor posisi dalam kerangka bergerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan linier titik dalam kerangka berputar memakai aturan turunan vektor bergerak (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus v_P = v_O + omega x r_OP</li>
    <li>Suku kecepatan translasi titik asal kerangka</li>
    <li>Suku kecepatan tangensial akibat rotasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sebuah titik P yang melekat pada benda kaku berputar dengan kecepatan sudut <strong>&omega;</strong> adalah <strong>v</strong><sub>P</sub> = <strong>v</strong><sub>O</sub> + <strong>&omega;</strong> &times; <strong>r</strong><sub>OP</sub>, dengan <strong>r</strong><sub>OP</sub> vektor dari titik acuan O ke P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan <strong>v</strong><sub>O</sub>, <strong>&omega;</strong>, dan <strong>r</strong><sub>OP</sub> seluruhnya dinyatakan dalam kerangka koordinat yang sama sebelum melakukan perkalian silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan berputar di bidang xy dengan <strong>&omega;</strong> = [0, 0, 2]<sup>T</sup> rad/s dan titik ujung pada <strong>r</strong> = [0,5, 0, 0]<sup>T</sup> m (v<sub>O</sub> = 0). Maka <strong>v</strong> = <strong>&omega;</strong> &times; <strong>r</strong> = [0, 1,0, 0]<sup>T</sup> m/s. Latihan: hitung <strong>v</strong> bila <strong>&omega;</strong> = [0, 0, -3]<sup>T</sup> rad/s dan <strong>r</strong> = [0, 0,4, 0]<sup>T</sup> m. (Kunci: [1,2, 0, 0]<sup>T</sup> m/s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kecepatan titik pada satu benda kaku; perluasan rantai multi-tautan ada di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus dasar pengisian kolom Jacobian geometris pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perkalian silang <strong>r</strong> &times; <strong>&omega;</strong> sehingga arah kecepatan berbalik tanda.</p>
  </details>

  <details>
  <summary><h3>B. Matriks miring-simetris dan kecepatan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan turunan matriks rotasi dengan matriks miring-simetris kecepatan sudut (Lynch &amp; Park, 2017, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas R_dot = [omega_s] R</li>
    <li>Bentuk matriks miring-simetris [omega] berukuran 3 x 3</li>
    <li>Sifat [omega]^T = -[omega]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turunan waktu matriks rotasi <strong>R</strong> &isin; SO(3) memenuhi <strong>R&#775;</strong> = [&omega;<sub>s</sub>]<strong>R</strong> dalam kerangka ruang tetap, dengan [&omega;] adalah matriks 3&times;3 miring-simetris yang mewakili perkalian silang [&omega;]<strong>p</strong> = <strong>&omega;</strong> &times; <strong>p</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun elemen <strong>&omega;</strong> = [&omega;<sub>x</sub>, &omega;<sub>y</sub>, &omega;<sub>z</sub>]<sup>T</sup> ke matriks miring-simetris dengan diagonal utama seluruhnya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <strong>&omega;</strong> = [0, 0, 4]<sup>T</sup> rad/s, matriks [&omega;] memiliki baris pertama [0, -4, 0], baris kedua [4, 0, 0], baris ketiga [0, 0, 0]. Cek sifat: [&omega;]<sup>T</sup> = -[&omega;]. Latihan: hitung [&omega;]<strong>p</strong> untuk <strong>p</strong> = [1, 0, 0]<sup>T</sup>. (Kunci: [0, 4, 0]<sup>T</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi matriks kecepatan sudut untuk derivasi Jacobian ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 3 (twist) dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi diagonal utama matriks [&omega;] dengan nilai bukan nol.</p>
  </details>

  <details>
  <summary><h3>C. Penjumlahan kecepatan sudut berantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan vektor kecepatan sudut relatif antar tautan dalam rantai kinematika seri (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip aditif omega_n = sum(R_i * omega_rel_i)</li>
    <li>Rotasi sendi putar terhadap sumbu lokal z_i</li>
    <li>Kontribusi nol dari sendi prismatik terhadap omega</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut tautan ke-n terhadap kerangka dasar sama dengan jumlah seluruh kecepatan sudut relatif sendi putar dari sendi 1 hingga n yang telah diproyeksikan ke kerangka yang sama: <sup>0</sup><strong>&omega;</strong><sub>n</sub> = &Sigma; <sup>0</sup><strong>z</strong><sub>i-1</sub> q&#775;<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Abadikan sumbu rotasi sendi putar dan beri nilai nol untuk kecepatan sudut sendi prismatik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan planar 2R dengan kedua sumbu putar searah +z: <sup>0</sup>&omega;<sub>2</sub> = (&theta;&#775;<sub>1</sub> + &theta;&#775;<sub>2</sub>)<strong>z&#770;</strong>. Jika &theta;&#775;<sub>1</sub> = 1,2 rad/s dan &theta;&#775;<sub>2</sub> = -0,5 rad/s, maka &omega;<sub>2</sub> = 0,7 rad/s. Latihan: jika sendi kedua adalah sendi prismatik, berapa &omega;<sub>2</sub>? (Kunci: tetap sama dengan &omega;<sub>1</sub> = 1,2 rad/s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aditivitas kecepatan sudut untuk rantai terbuka manipulator seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan bagian bawah matriks Jacobian geometris pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kontribusi kecepatan sudut untuk sendi prismatik.</p>
  </details>

  <details>
  <summary><h3>D. Propagasi kecepatan linier antar kerangka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan linier titik asal tiap tautan secara rekursif dari pangkal ke ujung (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi putar: v_(i+1) = v_i + omega_i x p_(i,i+1)</li>
    <li>Sendi prismatik: tambahan suku z_i * d_dot_(i+1)</li>
    <li>Alur rekursi maju (pangkal ke ujung)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Propagasi kecepatan linier dari kerangka i ke kerangka i+1 menambahkan efek kecepatan sudut tautan sebelumnya pada lengan jarak <strong>p</strong><sub>i,i+1</sub>, serta menambahkan d&#775;<sub>i+1</sub><strong>z</strong><sub>i</sub> bila sendi bersifat prismatik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan perhitungan bertahap mulai dari dasar diam (<strong>v</strong><sub>0</sub> = <strong>0</strong>, <strong>&omega;</strong><sub>0</sub> = <strong>0</strong>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sendi 1 putar dengan &omega;<sub>1</sub> = 2<strong>z&#770;</strong> rad/s dan jarak <strong>p</strong><sub>12</sub> = [0,5, 0, 0]<sup>T</sup> m menghasilkan <strong>v</strong><sub>2</sub> = [0, 1,0, 0]<sup>T</sup> m/s. Bila sendi 2 prismatik memanjang sepanjang <strong>x&#770;</strong> dengan laju 0,3 m/s, maka kecepatan totalnya [0,3, 1,0, 0]<sup>T</sup> m/s. Latihan: berapa kecepatan ujung jika &omega;<sub>1</sub> = 0? (Kunci: [0,3, 0, 0]<sup>T</sup> m/s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rekursi kecepatan maju untuk manipulator seri.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pula sebagai langkah awal rekursi Newton-Euler pada Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kecepatan translasi <strong>v</strong><sub>i</sub> milik kerangka pangkal saat menghitung <strong>v</strong><sub>i+1</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Contoh gerak sesaat satu tautan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan sesaat ujung lengan 1-DOF pada sudut tertentu dan memeriksa kesesuaiannya dengan turunan posisi (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi x = L cos(theta), y = L sin(theta)</li>
    <li>Turunan waktu x_dot dan y_dot</li>
    <li>Uji silang dengan rumus omega x r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lengan satu sendi sepanjang L, turunan posisi menghasilkan x&#775; = -L&theta;&#775; sin&theta; dan y&#775; = L&theta;&#775; cos&theta;. Besarnya kecepatan selalu |v| = L|&theta;&#775;| dan arahnya tegak lurus terhadap batang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hasil perkalian silang dengan hasil turunan langsung terhadap waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui L = 0,8 m, &theta; = 90 derajat, &theta;&#775; = 2 rad/s. Turunan memberi x&#775; = -1,6 m/s, y&#775; = 0 m/s. Perkalian silang [0,0,2] &times; [0,0,8,0] memberi [-1,6, 0, 0] m/s (cocok). Latihan: hitung hasil bagi |v| terhadap L. (Kunci: 1,6 / 0,8 = 2,0 rad/s = |&theta;&#775;|.)</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi silang dua metode hitung kecepatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 ke representasi twist pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen vektor kecepatan selalu sejajar dengan arah batang lengan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Representasi Twist dan Kecepatan Spasial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan kecepatan sudut dan kecepatan linier benda kaku dalam satu vektor 6-dimensi yang disebut twist.</p>

  <details>
  <summary><h3>A. Definisi vektor twist 6-dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kecepatan sudut dan linier benda kaku ke dalam satu vektor twist 6 kali 1 (Lynch &amp; Park, 2017, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Twist spasial V_s = [omega_s; v_s]</li>
    <li>Twist benda V_b = [omega_b; v_b]</li>
    <li>Makna fisis komponen v_s pada titik asal kerangka tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam formulasi modern, <em>twist</em> menyatukan vektor kecepatan sudut <strong>&omega;</strong> &isin; &Ropf;<sup>3</sup> dan kecepatan linier <strong>v</strong> &isin; &Ropf;<sup>3</sup> menjadi <strong>V</strong> = [<strong>&omega;</strong><sup>T</sup>, <strong>v</strong><sup>T</sup>]<sup>T</sup> &isin; &Ropf;<sup>6</sup>. Untuk twist spasial, <strong>v</strong><sub>s</sub> adalah kecepatan linier titik khayal pada benda kaku yang kebetulan melintas di titik asal kerangka tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konvensi urutan komponen ([<strong>&omega;</strong>; <strong>v</strong>] pada Lynch &amp; Park vs [<strong>v</strong>; <strong>&omega;</strong>] pada Craig/Siciliano) sebelum mengalikan matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konvensi Lynch &amp; Park: rotasi murni terhadap sumbu z melalui titik asal dengan laju 2 rad/s memiliki twist <strong>V</strong><sub>s</sub> = [0, 0, 2, 0, 0, 0]<sup>T</sup>. Latihan: jika objek bertranslasi murni sepanjang +y dengan laju 0,5 m/s tanpa rotasi, tulis twistnya pada konvensi [<strong>&omega;</strong>; <strong>v</strong>]. (Kunci: [0, 0, 0, 0, 0,5, 0]<sup>T</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep vektor twist 6D; perluasan teori grup Lie penuh di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa utama Jacobian spasial dan Jacobian benda pada Bab 4 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur urutan [<strong>&omega;</strong>; <strong>v</strong>] dengan [<strong>v</strong>; <strong>&omega;</strong>] dalam satu persamaan yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Konversi twist dengan peta Adjoint</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah representasi twist antar dua kerangka koordinat menggunakan matriks Adjoint 6 kali 6 (Lynch &amp; Park, 2017, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur matriks Ad_T dari rotasi R dan posisi p</li>
    <li>Hubungan V_s = [Ad_(T_sb)] V_b</li>
    <li>Mengapa translasi p memunculkan suku [p]R</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika transformasi homogen dari kerangka {b} ke {s} adalah <strong>T</strong> = (<strong>R</strong>, <strong>p</strong>), maka matriks <em>Adjoint</em> [Ad<sub><strong>T</strong></sub>] memetakan twist antar kerangka melalui blok atas [<strong>R</strong>, <strong>0</strong>] dan blok bawah [[<strong>p</strong>]<strong>R</strong>, <strong>R</strong>].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [Ad<sub><strong>T</strong></sub>] untuk mentransformasi seluruh twist sekaligus tanpa memecah secara manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk translasi murni <strong>R</strong> = <strong>I</strong>, <strong>p</strong> = [1, 0, 0]<sup>T</sup> m, jika <strong>V</strong><sub>b</sub> = [0, 0, 2, 0, 0, 0]<sup>T</sup> (rotasi di {b}), maka <strong>v</strong><sub>s</sub> = [<strong>p</strong>]<strong>&omega;</strong> = [1,0,0] &times; [0,0,2] = [0, -2, 0]<sup>T</sup> m/s. Latihan: apa makna fisik tanda negatif pada v<sub>s,y</sub> = -2 m/s? (Kunci: titik pada benda kaku yang berada di titik asal x = 0 bergerak ke arah -y ketika berputar berlawanan jarum jam di x = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi twist antar kerangka memakai matriks Adjoint.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk mengubah Jacobian spasial menjadi Jacobian benda pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku [<strong>p</strong>]<strong>R</strong> dan hanya memutar vektor <strong>v</strong> dengan matriks <strong>R</strong>.</p>
  </details>

  <details>
  <summary><h3>C. Sumbu ulir dan interpretasi geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami interpretasi gerak benda kaku sebagai gerak ulir (screw motion) sesaat (Lynch &amp; Park, 2017, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah sumbu ulir s_hat dari omega/|omega|</li>
    <li>Pitch h sebagai rasio gerak maju terhadap rotasi</li>
    <li>Kasus khusus h tak hingga (translasi murni)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap twist bukan nol dapat dipandang sebagai rotasi sesaat mengitari satu sumbu ruang (<em>screw axis</em>) disertai translasi sejajar sumbu tersebut dengan perbandingan <em>pitch</em> h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ||<strong>&omega;</strong>|| = 0: bila nol, gerak adalah translasi murni; bila tidak nol, hitung arah sumbu <strong>&omega;</strong> / ||<strong>&omega;</strong>||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baut yang berputar 2&pi; rad/s sambil maju 0,004 m/s memiliki kecepatan sudut ||<strong>&omega;</strong>|| = 2&pi; rad/s dan pitch h = 0,004 / (2&pi;) &approx; 0,000637 m/rad. Latihan: jika baut berputar tanpa bergerak maju, berapa nilai pitch h-nya? (Kunci: h = 0, rotasi murni.)</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi geometris twist sebagai sumbu ulir.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan penentuan kolom Jacobian dari sumbu sendi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pitch h bernilai nol untuk sendi prismatik.</p>
  </details>

  <details>
  <summary><h3>D. Wrench sebagai pasangan dual dari twist</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan vektor wrench 6-dimensi (momen dan gaya) sebagai pasangan daya kerja dari twist (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wrench F = [m; f] sejalan dengan twist [omega; v]</li>
    <li>Daya mekanik sesaat P = F^T * V</li>
    <li>Kesamaan daya di semua kerangka koordinat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan statik dari twist adalah <em>wrench</em> <strong>F</strong> = [<strong>m</strong><sup>T</sup>, <strong>f</strong><sup>T</sup>]<sup>T</sup> &isin; &Ropf;<sup>6</sup> yang menyatukan momen <strong>m</strong> (Nm) dan gaya linier <strong>f</strong> (N). Hasil kali titik <strong>F</strong><sup>T</sup><strong>V</strong> menyatakan daya mekanik (Watt) yang tidak bergantung pada pilihan kerangka acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan urutan komponen wrench selalu sejajar dengan urutan twist yang dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika twist <strong>V</strong> = [0, 0, 2, 0, 1, 0]<sup>T</sup> dan wrench <strong>F</strong> = [0, 0, 5, 0, 10, 0]<sup>T</sup>, daya mekaniknya P = (2)(5) + (1)(10) = 20 Watt. Latihan: berapa daya bila gaya 10 N tegak lurus sempurna terhadap kecepatan 1 m/s tanpa momen? (Kunci: 0 Watt.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan dualitas daya twist-wrench.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti utama persamaan statika <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> pada Bab 14 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung daya dengan urutan twist [<strong>v</strong>; <strong>&omega;</strong>] tetapi wrench [<strong>m</strong>; <strong>f</strong>].</p>
  </details>

  <details>
  <summary><h3>E. Latihan konversi twist antar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih mengubah vektor kecepatan titik ujung dari satu kerangka ke kerangka lain (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi kecepatan linier murni lewat matriks rotasi R</li>
    <li>Konversi twist penuh lewat [Ad_T]</li>
    <li>Uji silang invarian besar kecepatan sudut ||omega||</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besarnya kecepatan sudut ||<strong>&omega;</strong>|| selalu sama di kerangka mana pun karena blok rotasi matriks Adjoint bersifat ortogonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu bahwa ||<strong>&omega;</strong><sub>s</sub>|| = ||<strong>&omega;</strong><sub>b</sub>|| sebagai audit cepat konversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika <strong>&omega;</strong><sub>b</sub> = [3, 4, 0]<sup>T</sup> rad/s diputar 90 derajat mengitari sumbu z, diperoleh <strong>&omega;</strong><sub>s</sub> = [-4, 3, 0]<sup>T</sup> rad/s. Keduanya memiliki magnitudo &radic;(9+16) = 5 rad/s. Latihan: apakah magnitudo kecepatan linier ||<strong>v</strong>|| juga selalu sama jika titik acuannya digeser? (Kunci: tidak, karena pergeseran titik acuan menambah suku <strong>p</strong> &times; <strong>&omega;</strong>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan audit konversi kerangka twist.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian prasyarat sebelum masuk ke definisi matriks Jacobian Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ||<strong>v</strong><sub>s</sub>|| harus selalu sama dengan ||<strong>v</strong><sub>b</sub>|| saat kerangka digeser.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Definisi Matriks Jacobian Manipulator</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan matriks Jacobian secara formal sebagai matriks turunan parsial dan pemetaan linier sesaat dari kecepatan sendi ke kecepatan ujung.</p>

  <details>
  <summary><h3>A. Jacobian sebagai matriks turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun elemen matriks Jacobian dari turunan parsial fungsi kinematika maju terhadap tiap variabel sendi (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi J_ij = partial f_i / partial q_j</li>
    <li>Hubungan linier lokal x_dot = J(q) * q_dot</li>
    <li>Ketergantungan Jacobian pada konfigurasi q saat ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi posisi tugas <strong>x</strong> = <strong>f(q)</strong> dengan <strong>q</strong> &isin; &Ropf;<sup>n</sup> dan <strong>x</strong> &isin; &Ropf;<sup>m</sup>, matriks Jacobian <strong>J(q)</strong> berukuran m&times;n memiliki elemen (i, j) = &part;f<sub>i</sub> / &part;q<sub>j</sub>. Matriks ini bersifat lokal karena nilainya berubah mengikuti posisi sendi <strong>q</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial tiap koordinat posisi terhadap masing-masing sudut sendi secara sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan planar 2R dengan x = L<sub>1</sub>cos&theta;<sub>1</sub> + L<sub>2</sub>cos(&theta;<sub>1</sub>+&theta;<sub>2</sub>) dan y = L<sub>1</sub>sin&theta;<sub>1</sub> + L<sub>2</sub>sin(&theta;<sub>1</sub>+&theta;<sub>2</sub>), kolom 2 dari <strong>J</strong> adalah [-L<sub>2</sub>sin(&theta;<sub>1</sub>+&theta;<sub>2</sub>), L<sub>2</sub>cos(&theta;<sub>1</sub>+&theta;<sub>2</sub>)]<sup>T</sup>. Latihan: mengapa kolom 2 tidak memuat L<sub>1</sub>? (Kunci: karena posisi pangkal lengan 2 tidak bergantung pada sudut &theta;<sub>2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi analitik dasar matriks Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan bentuk Jacobian analitik pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks Jacobian sebagai matriks konstanta yang tidak perlu diperbarui saat lengan bergerak.</p>
  </details>

  <details>
  <summary><h3>B. Jacobian planar dua sendi putar (2R)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis dan mengevaluasi secara numerik matriks Jacobian 2 kali 2 untuk manipulator planar 2R (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat elemen eksak J_2R</li>
    <li>Evaluasi di konfigurasi siku tertekuk 90 derajat</li>
    <li>Menghitung kecepatan ujung (x_dot, y_dot)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Jacobian planar 2R berukuran 2&times;2 dengan determinan det(<strong>J</strong>) = L<sub>1</sub>L<sub>2</sub> sin&theta;<sub>2</sub>. Rumus determinan yang ringkas ini menjadi contoh klasik untuk memahami singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai panjang L<sub>1</sub>, L<sub>2</sub>, sudut &theta;<sub>1</sub>, &theta;<sub>2</sub>, lalu kalikan dengan vektor kecepatan sendi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui L<sub>1</sub> = 1 m, L<sub>2</sub> = 1 m, &theta;<sub>1</sub> = 0, &theta;<sub>2</sub> = 90 derajat. Maka <strong>J</strong> = [[-1, -1], [1, 0]]. Jika &theta;&#775;<sub>1</sub> = 0,5 dan &theta;&#775;<sub>2</sub> = 0,5 rad/s, maka x&#775; = -1,0 m/s dan y&#775; = 0,5 m/s. Latihan: hitung determinan <strong>J</strong> pada konfigurasi tersebut. (Kunci: (-1)(0) - (-1)(1) = +1,0 = L<sub>1</sub>L<sub>2</sub>sin90&deg;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh numerik lengkap Jacobian planar 2R.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai berulang sebagai contoh uji pada Bab 9, Bab 10, dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada baris pertama turunan kosinus (-sin) sehingga hasil x&#775; berbalik arah.</p>
  </details>

  <details>
  <summary><h3>C. Makna tiap kolom matriks Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kolom ke-j matriks Jacobian sebagai kecepatan ujung-efektor akibat gerakan satuan sendi ke-j saja (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom j = J * e_j</li>
    <li>Uji visual satu sendi bergerak dan sendi lain terkunci</li>
    <li>Kombinasi linier kecepatan tiap sendi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom ke-j dari <strong>J</strong> adalah vektor kecepatan ujung-efektor saat sendi ke-j bergerak dengan kecepatan 1 satuan (q&#775;<sub>j</sub> = 1) sementara seluruh sendi lainnya dikunci diam (q&#775;<sub>k</sub> = 0 untuk k &ne; j).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji intuisi 'kunci semua sendi kecuali satu' untuk memeriksa tanda dan besar setiap kolom Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan 2R di &theta;<sub>1</sub> = 0, &theta;<sub>2</sub> = 90&deg; (ujung berada di posisi (1, 1)): jika hanya sendi 1 yang berputar +1 rad/s (berlawanan jarum jam), ujung bergerak ke arah (-1, +1), persis kolom 1 matriks <strong>J</strong>. Latihan: ke arah mana ujung bergerak jika hanya sendi 2 berputar +1 rad/s pada posisi itu? (Kunci: (-1, 0), persis kolom 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi geometris kolom matriks Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan cepat Jacobian geometris pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kolom Jacobian dengan menganggap sendi lain ikut bergerak bersamaan.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan kecepatan diferensial dan pergeseran kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan perubahan posisi kecil delta x akibat perubahan sudut sendi kecil delta q (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi orde pertama delta x approx J(q) * delta q</li>
    <li>Syarat agar galat linierisasi tetap kecil</li>
    <li>Aplikasi pada kontrol servo visual dan kalibrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk selang waktu sangat kecil &Delta;t, berlaku aproksimasi &Delta;<strong>x</strong> &approx; <strong>J(q)</strong>&Delta;<strong>q</strong>. Hubungan ini dipakai dalam iterasi kinematika balik numerik dan penyesuaian posisi mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi besarnya langkah |&Delta;q<sub>j</sub>| (misal di bawah beberapa derajat) agar galat kelengkungan tetap kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh B (<strong>J</strong> = [[-1, -1], [1, 0]]), bila &Delta;&theta;<sub>1</sub> = 0,02 rad dan &Delta;&theta;<sub>2</sub> = 0 rad, maka perkiraan &Delta;x &approx; -0,02 m dan &Delta;y &approx; +0,02 m. Latihan: mengapa aproksimasi ini menjadi kurang akurat bila &Delta;&theta;<sub>1</sub> = 1,0 rad? (Kunci: karena pada sudut besar, lintasan ujung melengkung tajam dan suku orde dua tidak lagi dapat diabaikan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi diferensial orde pertama dari Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dengan iterasi gerak kecil dan kontrol umpan balik.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus &Delta;<strong>x</strong> = <strong>J</strong>&Delta;<strong>q</strong> untuk perpindahan sudut besar 60 derajat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian RP planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks Jacobian untuk lengan planar satu sendi putar dan satu sendi prismatik (RP) (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kinematika maju: x = d cos(theta), y = d sin(theta)</li>
    <li>Turunan terhadap theta dan d</li>
    <li>Uji determinan det(J) = d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lengan RP (koordinat polar), panjang lengan d berubah oleh sendi prismatik. Matriks Jacobiannya memuat [-d sin&theta;, cos&theta;] pada baris x dan [d cos&theta;, sin&theta;] pada baris y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan terhadap &theta; untuk kolom 1 dan terhadap d untuk kolom 2, lalu hitung determinannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Determinan <strong>J</strong><sub>RP</sub> = (-d sin&theta;)(sin&theta;) - (cos&theta;)(d cos&theta;) = -d(sin<sup>2</sup>&theta; + cos<sup>2</sup>&theta;) = -d. Jadi besar |det(<strong>J</strong>)| = d tidak bergantung pada sudut &theta;. Latihan: di posisi mana manipulator RP mengalami singularitas? (Kunci: tepat di d = 0 saat ujung berada tepat di pusat putar sendi 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penulisan Jacobian dengan campuran sendi putar dan prismatik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan sebelum masuk ke derivasi transformasi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan satuan elemen kolom putar (meter/radian) dari kolom prismatik (tak bersatuan).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Derivasi Jacobian dari Matriks Transformasi dan DH</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan kolom-kolom matriks Jacobian langsung dari tabel parameter Denavit-Hartenberg (DH) dan matriks transformasi homogen.</p>

  <details>
  <summary><h3>A. Mengekstrak sumbu z dan posisi o dari DH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca vektor sumbu sendi z_(i-1) dan posisi titik asal o_(i-1) langsung dari matriks transformasi maju (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom ke-3 matriks rotasi R sebagai z_(i-1)</li>
    <li>Kolom ke-4 matriks transformasi T sebagai o_(i-1)</li>
    <li>Posisi ujung o_n dari transformasi total</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap matriks transformasi kumulatif <sup>0</sup><strong>T</strong><sub>i</sub> memuat orientasi kerangka i (tiga kolom pertama) dan posisi titik asal <sup>0</sup><strong>o</strong><sub>i</sub> (tiga baris pertama kolom keempat). Sumbu kerja sendi i adalah kolom ketiga dari <sup>0</sup><strong>T</strong><sub>i-1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung seluruh transformasi berurutan <sup>0</sup><strong>T</strong><sub>1</sub>, <sup>0</sup><strong>T</strong><sub>2</sub>, ..., <sup>0</sup><strong>T</strong><sub>n</sub> terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada <sup>0</sup><strong>T</strong><sub>1</sub> kolom ketiga adalah [0, -1, 0]<sup>T</sup> dan kolom keempat [0,5, 0, 0]<sup>T</sup>, maka sumbu sendi 2 mengarah ke -y dan titik asalnya di x = 0,5 m. Latihan: dari matriks mana kita mengambil <strong>z</strong><sub>0</sub> dan <strong>o</strong><sub>0</sub>? (Kunci: dari matriks identitas <sup>0</sup><strong>T</strong><sub>0</sub> = <strong>I</strong><sub>4</sub>, sehingga <strong>z</strong><sub>0</sub> = [0, 0, 1]<sup>T</sup> dan <strong>o</strong><sub>0</sub> = [0, 0, 0]<sup>T</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi data geometris dari konvensi DH standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk rumus Jacobian geometris di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kolom ketiga dari <sup>0</sup><strong>T</strong><sub>i</sub> alih-alih <sup>0</sup><strong>T</strong><sub>i-1</sub> pada konvensi DH standar.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Jacobian dari perkalian matriks T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keterkaitan turunan matriks transformasi homogen T_dot dengan twist ujung-efektor (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas T_dot * T^(-1) memuat [omega_s] dan v</li>
    <li>Pengambilan komponen kecepatan dari blok 3x3 dan 3x1</li>
    <li>Keunggulan metode diferensiasi simbolik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turunan waktu matriks transformasi <strong>T(q)</strong> menggunakan aturan rantai menghasilkan kecepatan linier ujung langsung dari <strong>p&#775;</strong><sub>n</sub> = &Sigma;(&part;<strong>p</strong><sub>n</sub>/&part;q<sub>i</sub>)q&#775;<sub>i</sub> dan kecepatan sudut dari matriks miring-simetris <strong>R&#775;</strong><strong>R</strong><sup>T</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode ini untuk memeriksa silang hasil Jacobian geometris yang diturunkan secara visual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rotasi datar murni terhadap sumbu z sebesar &theta;, <strong>R&#775;</strong><strong>R</strong><sup>T</sup> selalu menyederhana menjadi matriks miring-simetris dengan entri (2,1) = &theta;&#775;. Latihan: apa kelemahan menurunkan Jacobian 6-DOF secara simbolik murni dengan tangan? (Kunci: sangat panjang dan rawan salah tanda trigonometri dibanding metode geometris.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan formal antara diferensiasi matriks transformasi dan Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode DH dan metode geometris.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan <strong>R</strong><sup>T</sup><strong>R&#775;</strong> padahal ingin mendapatkan kecepatan sudut dalam kerangka dasar (bukan kerangka benda).</p>
  </details>

  <details>
  <summary><h3>C. Konvensi DH standar vs DH termodifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan indeks sumbu sendi antara DH standar (Siciliano) dan DH termodifikasi (Craig) (Craig, 2022, Bab 3 &amp; 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DH standar: sumbu sendi i berada pada z_(i-1)</li>
    <li>DH termodifikasi: sumbu sendi i berada pada z_i</li>
    <li>Wajib konsisten satu konvensi per proyek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DH standar, sendi ke-i berputar atau bergeser sepanjang <strong>z</strong><sub>i-1</sub>. Pada DH termodifikasi (Craig), kerangka {i} dipasang tepat di sumbu sendi i sehingga sendi ke-i bergerak sepanjang <strong>z</strong><sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis konvensi DH yang dipilih di baris paling atas lembar kerja sebelum mengekstrak kolom Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan menggeser satu indeks membuat kolom 1 menggunakan sumbu sendi 2 sehingga seluruh tabel kecepatan meleset. Latihan: pada DH standar untuk manipulator 3-DOF, sumbu sendi 3 dinyatakan oleh vektor apa? (Kunci: <strong>z</strong><sub>2</sub>, kolom ketiga dari <sup>0</sup><strong>T</strong><sub>2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan kesalahan indeks antar buku rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Penting saat membandingkan rumus Craig (2022) dan Siciliano et al. (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur tabel parameter DH Craig dengan rumus kolom Jacobian indeks i-1 milik Siciliano.</p>
  </details>

  <details>
  <summary><h3>D. Menurunkan Jacobian ruang (PoE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan rumus Jacobian spasial berbasis Product of Exponentials (PoE) secara ringkas (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu ulir awal S_i pada posisi nol</li>
    <li>Transformasi tiap kolom via [Ad_(e^...)]</li>
    <li>Keunggulan bebas masalah indeks DH</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada formulasi <em>Product of Exponentials</em> (PoE), kolom pertama Jacobian spasial langsung sama dengan sumbu ulir awal <strong>S</strong><sub>1</sub>, sedangkan kolom ke-i ditransformasikan oleh matriks Adjoint dari hasil kali eksponensial sendi 1 sampai i-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode PoE saat bekerja pada perangkat lunak robotika modern yang memakai sumbu ulir global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada posisi nol <strong>q</strong> = <strong>0</strong>, seluruh matriks eksponensial bernilai identitas <strong>I</strong> sehingga Jacobian spasial tepat sama dengan daftar sumbu ulir awal [<strong>S</strong><sub>1</sub>, <strong>S</strong><sub>2</sub>, ..., <strong>S</strong><sub>n</sub>]. Latihan: mengapa fitur tersebut membuat PoE sangat mudah diperiksa? (Kunci: karena pada posisi nol kita cukup membaca arah dan letak tiap sumbu sendi langsung dari gambar mekanik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran ringkas penurunan Jacobian PoE.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 (Adjoint) dengan Bab 8 (transformasi kerangka Jacobian).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui matriks Adjoint dari konfigurasi nol ke konfigurasi <strong>q</strong> aktif.</p>
  </details>

  <details>
  <summary><h3>E. Audit tabel transformasi sebelum isi Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan tiga cek kewajaran pada matriks transformasi sebelum membangun Jacobian (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ortonormalitas kolom R (panjang 1, tegak lurus)</li>
    <li>Cek baris ke-4 selalu [0, 0, 0, 1]</li>
    <li>Uji titik khusus theta = 0 dan theta = 90 derajat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kesalahan tanda pada tabel DH akan merambat ke seluruh kolom matriks Jacobian. Menguji matriks <sup>0</sup><strong>T</strong><sub>n</sub> pada dua posisi sederhana menghemat banyak waktu pelacakan galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi <sup>0</sup><strong>o</strong><sub>n</sub> secara mental pada &theta; = 0 dan cocokkan dengan gambar fisik lengan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seluruh sudut 0 membuat lengan terentang lurus ke sumbu +x dengan L<sub>1</sub> = 0,4 m dan L<sub>2</sub> = 0,3 m, maka <sup>0</sup><strong>o</strong><sub>2</sub> wajib [0,7, 0, 0]<sup>T</sup> m. Latihan: bila <sup>0</sup><strong>o</strong><sub>2</sub> menghasilkan [0,1, 0, 0]<sup>T</sup> m, kesalahan apa yang mungkin terjadi? (Kunci: salah tanda pada salah satu sudut offset atau arah sumbu.) </p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kendali mutu sebelum menyusun Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 6 Jacobian geometris.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan matriks simbolik panjang tanpa pernah mengujinya pada posisi nol.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi Jacobian numerik dengan beda hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran matriks Jacobian analitis atau geometris terhadap aproksimasi beda hingga pusat pada konfigurasi sendi acak (Lynch & Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip gangguan kecil delta q pada setiap koordinat sendi.</li>
    <li>Perbandingan beda hingga maju dan beda hingga pusat untuk ketelitian orde dua.</li>
    <li>Menentukan ukuran langkah h optimal agar galat pemotongan dan galat pembulatan seimbang.</li>
    <li>Memetakan perbedaan orientasi matriks rotasi ke vektor kecepatan sudut numerik.</li>
    <li>Kriteria ambang galat absolut dan relatif pada pengujian unit kinematika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom ke-i dari Jacobian numerik didekati oleh [f(q + h e_i) - f(q - h e_i)] / (2h), dengan e_i vektor basis satuan sendi ke-i dan h langkah gangguan kecil (misalnya 1e-6 rad atau 1e-6 m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bagian posisi p(q), kolom ke-i: J_vi_num = (p(q + h e_i) - p(q - h e_i)) / (2h). Untuk bagian orientasi R(q), hitung dR/dq_i = (R(q + h e_i) - R(q - h e_i)) / (2h) lalu ekstrak vektor dari matriks skew-simetris S(J_wi_num) = (dR/dq_i) R(q)^T.</p>
  <ul>
    <li>Pilih konfigurasi uji q0 yang jauh dari singularitas agar semua kolom aktif.</li>
    <li>Hitung Jacobian simbolis J_ana(q0) menggunakan tabel DH atau formulasi PoE.</li>
    <li>Ulangi i = 1..n: beri gangguan +h dan -h pada q_i lalu evaluasi kinematika maju.</li>
    <li>Bentuk matriks J_num dari kolom posisi dan ekstraksi rotasi.</li>
    <li>Evaluasi norma Frobenius ||J_ana - J_num||_F dan periksa apakah nilainya di bawah 1e-6.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk lengan 2R planar L1 = 1 m, L2 = 0,8 m pada q0 = (pi/4, pi/3), hitung kolom pertama posisi p(q + h e_1) dan p(q - h e_1) dengan h = 1e-4 rad. Kunci jawaban: J_v1_ana = (-L1 sin(q1) - L2 sin(q1+q2), L1 cos(q1) + L2 cos(q1+q2))^T = (-1,4798, 0,5001)^T m/rad. Dengan beda hingga pusat h = 1e-4 rad, hasil numerik cocok hingga lebih dari 8 digit signifikan (galat orde h^2 sekitar 1e-8).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas verifikasi numerik terhadap model kinematika maju nominal; tidak membahas identifikasi parameter kalibrasi robot dari data sensor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian derivasi Bab 5 dan menjadi prasyarat pengujian kode sebelum memasuki analisis singularitas (Bab 10) dan perhitungan torsi statis (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan langkah h terlalu besar (misalnya 0,1 rad) sehingga galat pemotongan menyembunyikan salah tanda, atau terlalu kecil (1e-15) sehingga galat pembulatan mendominasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Jacobian Geometris untuk Sendi Putar dan Prismatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan rumus praktis membangun matriks Jacobian geometris 6 kali n secara langsung untuk sendi putar dan prismatik.</p>

  <details>
  <summary><h3>A. Rumus kolom untuk sendi putar (revolute)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun enam elemen kolom Jacobian geometris untuk sendi putar i (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian atas (linier): J_vi = z_(i-1) x (o_n - o_(i-1))</li>
    <li>Bagian bawah (sudut): J_wi = z_(i-1)</li>
    <li>Arti fisis lengan tuas (o_n - o_(i-1))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sendi putar ke-i (DH standar), kolom ke-i Jacobian geometris berukuran 6&times;1 terdiri atas komponen linier <strong>J</strong><sub>v,i</sub> = <strong>z</strong><sub>i-1</sub> &times; (<strong>o</strong><sub>n</sub> - <strong>o</strong><sub>i-1</sub>) dan komponen sudut <strong>J</strong><sub>&omega;,i</sub> = <strong>z</strong><sub>i-1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih vektor posisi dari titik asal sendi i ke ujung-efektor, lalu lakukan perkalian silang dari kiri oleh <strong>z</strong><sub>i-1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika <strong>z</strong><sub>0</sub> = [0,0,1]<sup>T</sup>, <strong>o</strong><sub>0</sub> = [0,0,0]<sup>T</sup>, dan <strong>o</strong><sub>2</sub> = [0,6, 0,8, 0]<sup>T</sup> m, maka <strong>J</strong><sub>v,1</sub> = [0,0,1] &times; [0,6,0,8,0] = [-0,8, 0,6, 0]<sup>T</sup> dan <strong>J</strong><sub>&omega;,1</sub> = [0,0,1]<sup>T</sup>. Latihan: bila <strong>o</strong><sub>n</sub> kebetulan terletak tepat pada garis sumbu sendi <strong>z</strong><sub>i-1</sub>, berapa <strong>J</strong><sub>v,i</sub>? (Kunci: vektor nol [0,0,0]<sup>T</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus standar kolom sendi putar Jacobian geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan bersama sendi prismatik di subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan vektor (<strong>o</strong><sub>i-1</sub> - <strong>o</strong><sub>n</sub>) sehingga arah kecepatan linier terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Rumus kolom untuk sendi prismatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun enam elemen kolom Jacobian geometris untuk sendi prismatik i (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian atas (linier): J_vi = z_(i-1)</li>
    <li>Bagian bawah (sudut): J_wi = 0</li>
    <li>Independensi terhadap posisi ujung o_n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sendi prismatik ke-i, gerak luncur sepanjang <strong>z</strong><sub>i-1</sub> memindahkan ujung-efektor secara lurus tanpa memutarnya, sehingga <strong>J</strong><sub>v,i</sub> = <strong>z</strong><sub>i-1</sub> dan <strong>J</strong><sub>&omega;,i</sub> = <strong>0</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup salin vektor arah sumbu sendi ke tiga baris atas dan isi tiga baris bawah dengan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lengan SCARA memiliki sendi 3 prismatik vertikal ke bawah dengan <strong>z</strong><sub>2</sub> = [0, 0, -1]<sup>T</sup>. Kolom ke-3 Jacobiannya adalah [0, 0, -1, 0, 0, 0]<sup>T</sup>. Latihan: mengapa panjang lengan setelah sendi prismatik tidak memengaruhi kolom sendi prismatik? (Kunci: karena gerak translasi memindahkan semua titik pada tautan berikutnya dengan vektor kecepatan yang sama.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus standar kolom sendi prismatik Jacobian geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kolom sendi putar pada robot hybrid seperti SCARA dan Stanford.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap melakukan perkalian silang <strong>z</strong><sub>i-1</sub> &times; (<strong>o</strong><sub>n</sub> - <strong>o</strong><sub>i-1</sub>) untuk sendi prismatik.</p>
  </details>

  <details>
  <summary><h3>C. Contoh lengkap robot SCARA (RRPR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks Jacobian geometris 6 kali 4 untuk robot industri SCARA (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi 4 sendi: putar, putar, prismatik, putar</li>
    <li>Susunan empat kolom 6 x 1</li>
    <li>Identifikasi baris nol pada gerak datar z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot SCARA memiliki dua sendi putar vertikal untuk bidang xy, satu sendi prismatik vertikal untuk ketinggian z, dan satu sendi putar pergelangan mengitari sumbu z. Karena semua sumbu sejajar z, kecepatan sudut &omega;<sub>x</sub> dan &omega;<sub>y</sub> selalu nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun kolom satu per satu memakai aturan putar/prismatik lalu periksa baris mana yang selalu nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena &omega;<sub>x</sub> = &omega;<sub>y</sub> = 0 pada seluruh ruang kerja SCARA, matriks 6&times;4 dapat dipadatkan menjadi matriks 4&times;4 untuk koordinat tugas [x, y, z, &phi;]. Latihan: elemen sendi mana saja yang menyumbang ke kecepatan z&#775;? (Kunci: hanya sendi 3 yang prismatik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh klasik Jacobian robot industri 4-DOF.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana baris nol menandai batas alami derajat kebebasan mekanisme.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggerakkan ujung SCARA untuk berputar miring (roll atau pitch) padahal baris &omega;<sub>x</sub> dan &omega;<sub>y</sub> seluruhnya nol.</p>
  </details>

  <details>
  <summary><h3>D. Contoh lengan tiga sendi spasial (RRR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun Jacobian geometris 3 kali 3 posisi untuk lengan antropomorfik 3R spasial (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi 1 berputar vertikal (pinggang)</li>
    <li>Sendi 2 dan 3 berputar horizontal sejajar (bahu dan siku)</li>
    <li>Uji simetri baris linier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lengan 3R antropomorfik, sumbu sendi 1 vertikal sementara sumbu sendi 2 dan 3 selalu paralel satu sama lain dan tegak lurus terhadap sumbu sendi 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan perhatian pada tiga baris linier terlebih dahulu sebelum melengkapi tiga baris sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika ujung-efektor berada di tepat di atas sumbu sendi 1 (r = &radic;(x<sup>2</sup>+y<sup>2</sup>) = 0), lengan tuas sendi 1 tegak lurus nol sehingga kolom 1 untuk kecepatan linier menjadi vektor nol (singularitas bahu). Latihan: berapa rank bagian kecepatan linier saat lengan berada tepat di atas sumbu sendi 1? (Kunci: turun dari 3 menjadi 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh spasial 3-DOF klasik untuk persiapan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada pembahasan singularitas bahu dan siku.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui arah vektor sumbu <strong>z</strong><sub>1</sub> dan <strong>z</strong><sub>2</sub> saat sendi 1 berputar.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi geometris Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi matriks Jacobian geometris melalui uji konsistensi fisis sumbu sendi, kesimetrian geometris, dan titik acuan nol tanpa mengulang prosedur beda hingga numerik pada Bab 5.F (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji arah vektor kecepatan sudut omega terhadap aturan tangan kanan pada setiap sumbu z sendi.</li>
    <li>Uji ortogonalitas kolom posisi J_vi terhadap sumbu z_i dan vektor lengan r_i.</li>
    <li>Uji konsistensi kasus degenerat ketika sendi diperpanjang penuh atau berada tepat di atas sumbu basis.</li>
    <li>Uji satuan setiap kolom (m/rad untuk revolut posisi, rad/rad untuk rotasi, m/m untuk prismatik).</li>
    <li>Rujukan silang ke prosedur beda hingga numerik Bab 5.F untuk pengujian otomatis di kode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit geometris adalah serangkaian pemeriksaan tanda, arah, dan skala berbasis diagram mekanik untuk menangkap kesalahan penulisan kolom Jacobian secara cepat sebelum masuk ke perangkat lunak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat ortogonalitas sendi revolut: (J_vi)^T z_{i-1} = 0 dan (J_vi)^T (p_e - o_{i-1}) = 0. Syarat magnitudo: ||J_vi|| = ||z_{i-1} x (p_e - o_{i-1})||.</p>
  <ul>
    <li>Gambar kerangka DH dan sumbu putar z_{i-1} di kertas untuk satu konfigurasi sederhana (sudut 0 atau 90 derajat).</li>
    <li>Periksa tanda kecepatan ujung efektor berdasarkan aturan tangan kanan bila hanya satu sendi i diputar positif.</li>
    <li>Verifikasi produk titik J_vi dengan sumbu z_{i-1} dan vektor lengan r_i sama dengan nol.</li>
    <li>Lanjutkan ke uji numerik otomatis dengan merujuk ke prosedur beda hingga pusat di Bab 5.F.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk lengan 2R planar L1 = 1 m, L2 = 1 m pada posisi lurus q1 = 0, q2 = 0 (p_e = (2, 0, 0)^T m), periksa apakah kolom pertama J_v1 = (0, 2, 0)^T m/rad lolos uji ortogonalitas terhadap z_0 = (0, 0, 1)^T dan r_1 = (2, 0, 0)^T m. Kunci jawaban: J_v1^T z_0 = 0 dan J_v1^T r_1 = 0; magnitudo ||J_v1|| = 2 m/rad tepat sama dengan jangkauan lengan.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik verifikasi rekayasa wajib bagi matriks Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian konstruksi geometris Bab 6 dan berpasangan dengan verifikasi numerik beda hingga pada Bab 5.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji rumus Jacobian hanya pada sudut istimewa 0 atau 180 derajat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Jacobian Analitik dan Hubungan dengan Sudut Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan Jacobian analitik yang berbasis turunan sudut orientasi dari Jacobian geometris yang berbasis kecepatan sudut fisis.</p>

  <details>
  <summary><h3>A. Definisi Jacobian analitik J_A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun Jacobian analitik yang memetakan kecepatan sendi ke laju koordinat posisi dan sudut Euler (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat orientasi minimal phi = [alpha, beta, gamma]</li>
    <li>J_A = [partial p / partial q; partial phi / partial q]</li>
    <li>Perbedaan makna omega vs phi_dot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Jacobian analitik</em> <strong>J</strong><sub>A</sub>(<strong>q</strong>) memetakan kecepatan sendi ke turunan waktu representasi tugas minimal [<strong>p&#775;</strong><sup>T</sup>, <strong>&phi;&#775;</strong><sup>T</sup>]<sup>T</sup>. Tiga baris atas sama dengan bagian linier Jacobian geometris, tetapi tiga baris bawah berbeda karena laju sudut Euler <strong>&phi;&#775;</strong> tidak sama dengan kecepatan sudut fisis <strong>&omega;</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan terlebih dahulu konvensi sudut Euler atau Roll-Pitch-Yaw (RPY) yang dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk urutan ZYZ Euler (&alpha;, &beta;, &gamma;), laju &alpha;&#775; berada pada sumbu z awal, &beta;&#775; pada sumbu y baru, dan &gamma;&#775; pada sumbu z ujung. Ketiganya tidak saling tegak lurus bila &beta; &ne; 90&deg;. Latihan: kapan laju sudut Euler sama persis dengan komponen vektor <strong>&omega;</strong>? (Kunci: hanya untuk gerak rotasi tunggal di sekitar satu sumbu tetap, misalnya planar 1-sumbu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan konseptual Jacobian analitik vs geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke matriks transformasi T(&phi;) pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tiga baris bawah Jacobian geometris sama persis dengan turunan sudut Euler.</p>
  </details>

  <details>
  <summary><h3>B. Matriks transformasi T(phi) penghubung J dan J_A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kecepatan sudut fisis omega dengan laju sudut Euler melalui matriks T(phi) (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan omega = T(phi) * phi_dot</li>
    <li>Hubungan J = T_A(phi) * J_A</li>
    <li>Syarat T(phi) dapat dibalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat matriks transformasi 3&times;3 bernama <strong>T(&phi;)</strong> sehingga <strong>&omega;</strong> = <strong>T(&phi;)&phi;&#775;</strong>. Akibatnya, Jacobian geometris dan analitik dihubungkan oleh <strong>J</strong> = diag(<strong>I</strong><sub>3</sub>, <strong>T(&phi;)</strong>)<strong>J</strong><sub>A</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa determinan <strong>T(&phi;)</strong> sebelum mengonversi <strong>J</strong> menjadi <strong>J</strong><sub>A</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sudut Euler ZYZ, det(<strong>T(&phi;)</strong>) = -sin&beta;. Jika &beta; = 30&deg;, matriks dapat dibalik. Jika &beta; = 0&deg; atau 180&deg;, matriks menjadi singular. Latihan: bila &beta; = 90&deg;, berapa nilai |det(<strong>T(&phi;)</strong>)|? (Kunci: sin90&deg; = 1, kondisi terbaik bagi representasi ZYZ.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi eksak antar dua jenis Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal munculnya singularitas representasi pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa matriks <strong>T(&phi;)</strong> bergantung pada sudut saat ini.</p>
  </details>

  <details>
  <summary><h3>C. Singularitas representasi vs singularitas kinematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan singularitas mekanik nyata (kinematika) dari singularitas buatan akibat pilihan sudut Euler (gimbal lock) (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gimbal lock pada Euler ZYZ (beta = 0 atau pi)</li>
    <li>Robot tetap bebas bergerak fisik meski J_A singular</li>
    <li>Keunggulan Jacobian geometris dan kuaternion</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Singularitas representasi</em> terjadi ketika det(<strong>T(&phi;)</strong>) = 0 meskipun lengan robot secara fisik masih memiliki mobilitas penuh (det(<strong>J</strong>) &ne; 0). Sebaliknya, <em>singularitas kinematika</em> adalah hilangnya arah gerak mekanik nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Jacobian geometris <strong>J</strong> untuk mendeteksi apakah mekanisme benar-benar singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sudut Euler ZYZ dengan &beta; = 0&deg;, sumbu rotasi &alpha; dan &gamma; berimpit (gimbal lock) sehingga &alpha;&#775; dan &gamma;&#775; tidak dapat ditentukan terpisah, padahal pergelangan tangan robot bebas berputar ke segala arah. Latihan: apakah memilih sudut Roll-Pitch-Yaw menghapus seluruh kemungkinan singularitas representasi? (Kunci: tidak, semua representasi 3-parameter orientasi pasti memiliki titik singular; gunakan kuaternion atau matriks rotasi untuk menghindarinya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembedaan kritis dua jenis singularitas.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah diagnosis singularitas pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan lengan robot terkunci secara mekanik padahal yang singular hanyalah parameterisasi sudut Euler.</p>
  </details>

  <details>
  <summary><h3>D. Kapan memakai Jacobian analitik vs geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis Jacobian yang paling sesuai untuk kontrol posisi, kontrol gaya, atau perencanaan lintasan (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian geometris untuk kecepatan fisis dan statika gaya</li>
    <li>Jacobian analitik untuk pelacakan koordinat ruang tugas eksplisit</li>
    <li>Menghindari singularitas representasi dengan rotasi penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk perhitungan statika torsi sendi <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> dan analisis singularitas mekanik, selalu utamakan Jacobian geometris. Jacobian analitik berguna saat hukum kendali dirancang langsung di atas error posisi [<strong>p</strong><sub>d</sub> - <strong>p</strong>; <strong>&phi;</strong><sub>d</sub> - <strong>&phi;</strong>].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan jenis Jacobian yang dipakai pada setiap persamaan kendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam simulasi kontrol impedansi 3D tanpa gimbal lock, insinyur umumnya memakai Jacobian geometris dipasangkan dengan kesalahan orientasi berbasis matriks rotasi atau kuaternion. Latihan: jenis Jacobian mana yang langsung berpasangan secara daya dengan wrench fisis [<strong>f</strong>; <strong>m</strong>]? (Kunci: Jacobian geometris.)</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan representasi Jacobian dalam rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada Bab 14 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan transpos Jacobian analitik langsung dengan momen fisis <strong>m</strong>.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan J dan J_A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan nilai elemen Jacobian analitik dan geometris pada robot planar 3R (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus planar 3R: orientasi tunggal phi = theta_1 + theta_2 + theta_3</li>
    <li>Cek kesamaan baris sudut omega_z = phi_dot</li>
    <li>Alasan mengapa keduanya identik di bidang 2D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Khusus pada manipulator planar yang hanya berputar mengitari satu sumbu tetap (z), tidak ada perkalian rotasi tak komutatif sehingga &omega;<sub>z</sub> = &phi;&#775; = &theta;&#775;<sub>1</sub> + &theta;&#775;<sub>2</sub> + &theta;&#775;<sub>3</sub> dan baris orientasi <strong>J</strong> sama dengan <strong>J</strong><sub>A</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis baris ketiga Jacobian planar 3R sebagai [1, 1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan planar 3R dengan tugas [x, y, &phi;], baris ketiga selalu [1, 1, 1] baik untuk <strong>J</strong> geometris maupun <strong>J</strong><sub>A</sub> analitik. Latihan: mengapa baris itu tidak bernilai [1, 1, 1] lagi jika salah satu sendi dimiringkan 45 derajat ke luar bidang? (Kunci: karena sumbu putarnya tidak lagi sejajar sumbu z sehingga proyeksi sudutnya bergantung konfigurasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan kasus khusus planar 3R.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan baris orientasi [1, 1, 1] untuk robot 3D yang sumbu sendinya saling tegak lurus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Transformasi Jacobian Antar Kerangka Koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memproyeksikan matriks Jacobian dari kerangka dasar ke kerangka ujung-efektor (tool frame) atau kerangka kerja lainnya.</p>

  <details>
  <summary><h3>A. Jacobian dalam kerangka dasar vs ujung-efektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kerangka acuan matriks Jacobian memakai matriks rotasi blok 6 kali 6 (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan ^(n)J = diag(R_0n^T, R_0n^T) * ^(0)J</li>
    <li>Kecepatan ujung-efektor dinyatakan pada sumbu alat</li>
    <li>Kemudahan penyederhanaan ekspresi simbolik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh vektor kecepatan linier dan sudut ingin dinyatakan pada kerangka ujung-efektor {n}, kita cukup memutar tiga baris atas dan tiga baris bawah Jacobian dasar dengan matriks rotasi transpos <sup>0</sup><strong>R</strong><sub>n</sub><sup>T</sup> = <sup>n</sup><strong>R</strong><sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah yang diubah hanya orientasi sumbu pengukuran atau juga titik acuan lokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Robot pengelas memiliki kamera pada ujung alat yang mengukur selisih posisi relatif terhadap sumbu lokal alat (frame {n}). Memakai <sup>n</sup><strong>J</strong> membuat vektor kecepatan [v<sub>x</sub>, v<sub>y</sub>, v<sub>z</sub>] langsung sejajar dengan arah gerak kamera. Latihan: matriks ukuran berapa yang memutar seluruh twist 6D bila titik acuan tetap sama? (Kunci: matriks blok diagonal 6&times;6 dengan dua blok 3&times;3 rotasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi orientasi pengukuran matriks Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi transformasi Adjoint pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memutar tiga baris linier atas dan lupa memutar tiga baris kecepatan sudut bawah.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan Jacobian spasial J_s dan benda J_b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi Jacobian spasial menjadi Jacobian benda menggunakan matriks Adjoint (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus J_b(q) = [Ad_(T_bs)] * J_s(q)</li>
    <li>Perbedaan makna titik acuan asal ruang vs ujung alat</li>
    <li>Kesamaan rank dan singularitas keduanya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam formulasi PoE, <em>Jacobian spasial</em> <strong>J</strong><sub>s</sub> dan <em>Jacobian benda</em> <strong>J</strong><sub>b</sub> dihubungkan tepat oleh <strong>J</strong><sub>b</sub> = [Ad<sub><strong>T</strong><sub>bs</sub></sub>]<strong>J</strong><sub>s</sub>. Karena [Ad<sub><strong>T</strong></sub>] selalu dapat dibalik, keduanya selalu memiliki rank dan titik singularitas yang persis sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [Ad<sub><strong>T</strong><sub>bs</sub></sub>] = [Ad<sub><strong>T</strong><sub>sb</sub></sub>]<sup>-1</sup> untuk berpindah dari spasial ke benda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah konfigurasi siku lurus penuh yang singular di <strong>J</strong><sub>s</sub> pasti juga singular di <strong>J</strong><sub>b</sub>. Tidak ada pemilihan kerangka yang mampu menghilangkan singularitas mekanik nyata. Latihan: apakah memilih kerangka benda bisa mengubah nilai rank matriks Jacobian? (Kunci: tidak pernah, karena dikali matriks invertibel.)</p>

  <h4>Batas Cakupan</h4>
  <p>Invariansi rank dan singularitas antar kerangka twist.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3, Bab 5, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghilangkan singularitas fisik dengan mengganti kerangka acuan Jacobian.</p>
  </details>

  <details>
  <summary><h3>C. Menggeser titik kerja ke ujung alat (TCP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Jacobian baru ketika alat tambahan sepanjang p_tool dipasang pada flens robot (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh pergeseran TCP p_E pada kecepatan linier</li>
    <li>Rumus v_TCP = v_E + omega_E x p_tool</li>
    <li>Kecepatan sudut alat tetap sama dengan flens</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasang bor atau penjepit sepanjang vektor <strong>r</strong> pada ujung robot menambah kecepatan linier sebesar <strong>&omega;</strong> &times; <strong>r</strong> = -[<strong>r</strong>]<strong>&omega;</strong>. Matriks Jacobian baru untuk titik TCP diperoleh dengan mengalikan matriks geser 6&times;6 di sebelah kiri Jacobian flens.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan vektor offset alat <strong>r</strong> sudah diputar ke kerangka dasar sebelum digabung ke <sup>0</sup><strong>J</strong>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah robot memiliki kecepatan sudut pergelangan &omega;<sub>z</sub> = 2 rad/s dengan ujung flens diam. Ketika obeng sepanjang 0,2 m dipasang tegak lurus sumbu z, ujung obeng bergerak dengan laju 2 &times; 0,2 = 0,4 m/s. Latihan: apakah memasang alat kaku mengubah kecepatan sudut <strong>&omega;</strong>? (Kunci: tidak berubah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penyesuaian Jacobian untuk offset Tool Center Point (TCP).</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting pada aplikasi industri dan statika gaya ujung alat di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui Jacobian TCP saat panjang pahat atau penjepit diganti.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan ekspresi simbolik di kerangka tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami trik rekayasa menghitung Jacobian di kerangka tautan tengah agar perhitungan simbolik jauh lebih sederhana (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak suku trigonometri saling meniadakan</li>
    <li>Contoh klasik lengan 2R di kerangka {1} atau {2}</li>
    <li>Proyeksi balik ke kerangka dasar bila diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Jacobian dinyatakan dalam kerangka tautan tengah (misalnya kerangka {1} atau {3} pada robot 6-DOF), banyak elemen berubah menjadi angka 0 atau 1 sehingga invers maupun determinan sangat mudah dihitung secara manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kerangka yang memiliki sumbu paling banyak sejajar dengan sumbu sendi tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan planar 2R di kerangka {1}, sudut &theta;<sub>1</sub> hilang seluruhnya dari matriks <sup>1</sup><strong>J</strong> = [[-L<sub>2</sub>sin&theta;<sub>2</sub>, -L<sub>2</sub>sin&theta;<sub>2</sub>], [L<sub>1</sub>+L<sub>2</sub>cos&theta;<sub>2</sub>, L<sub>2</sub>cos&theta;<sub>2</sub>]]. Determinannya langsung tampak L<sub>1</sub>L<sub>2</sub>sin&theta;<sub>2</sub> tanpa menyederhanakan penjumlahan trigonometri panjang. Latihan: apakah determinan <sup>1</sup><strong>J</strong> sama dengan determinan <sup>0</sup><strong>J</strong>? (Kunci: ya, karena det(<strong>R</strong>) = +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Trik penyederhanaan perhitungan simbolik Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu analisis cepat determinan pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut &theta;<sub>1</sub> memengaruhi bentuk determinan lengan planar 2R.</p>
  </details>

  <details>
  <summary><h3>E. Audit konsistensi transformasi kerangka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil konversi Jacobian antar kerangka dengan menguji kesamaan besar vektor kecepatan (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ||^(n)v|| = ||^(0)v|| pada rotasi murni</li>
    <li>Cek ||^(n)omega|| = ||^(0)omega||</li>
    <li>Cek kesamaan daya mekanik F^T V</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila hanya orientasi kerangka yang diputar (titik acuan sama), besar vektor kecepatan linier dan kecepatan sudut keduanya harus tetap sama di kedua kerangka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung norma Euclid vektor keluaran sebelum dan sesudah konversi sebagai cek otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika <sup>0</sup><strong>v</strong> = [0,6, 0,8, 0]<sup>T</sup> m/s diputar ke kerangka alat dan menghasilkan <sup>n</sup><strong>v</strong> = [0,0, 1,0, 0]<sup>T</sup> m/s, keduanya memiliki norma 1,0 m/s (valid). Latihan: jika hasil rotasi memberi norma 1,4 m/s, kesalahan apa yang terjadi? (Kunci: matriks pengali bukan matriks rotasi ortonormal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi integritas transformasi kerangka.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian formulasi Jacobian sebelum masuk ke invers kecepatan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil konversi matriks tanpa mengecek sifat ortonormal matriks rotasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kinematika Kecepatan Balik dan Solusi Sendi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menghitung kecepatan sendi q_dot yang dibutuhkan untuk menghasilkan kecepatan ujung-efektor x_dot tertentu.</p>

  <details>
  <summary><h3>A. Solusi langsung untuk manipulator non-redundan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan sendi q_dot = J^(-1) x_dot pada manipulator persegi tak singular (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat m = n dan det(J) tidak nol</li>
    <li>Pemetaan tunggal tanpa ambiguitas konfigurasi</li>
    <li>Bandingkan kemudahan dibanding kinematika posisi balik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari kinematika posisi balik yang bersifat tak linier dan sering memiliki banyak solusi, kinematika kecepatan balik pada satu konfigurasi <strong>q</strong> adalah sistem persamaan linier sederhana. Bila <strong>J</strong> persegi dan tak singular, solusinya unik: <strong>q&#775;</strong> = <strong>J<sup>-1</sup>(q) x&#775;</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem linier <strong>J q&#775;</strong> = <strong>x&#775;</strong> secara langsung (eliminasi Gauss lebih stabil daripada invers eksplisit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari <strong>J</strong> = [[-1, -1], [1, 0]] (contoh 2R Bab 4), jika diinginkan kecepatan ujung <strong>x&#775;</strong> = [0, 1]<sup>T</sup> m/s: baris 2 memberi &theta;&#775;<sub>1</sub> = 1 rad/s; baris 1 memberi -1 - &theta;&#775;<sub>2</sub> = 0 sehingga &theta;&#775;<sub>2</sub> = -1 rad/s. Latihan: periksa kembali hasil kali <strong>J</strong>[1, -1]<sup>T</sup>. (Kunci: [-1+1, 1+0]<sup>T</sup> = [0, 1]<sup>T</sup>, tepat cocok.)</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi invers kecepatan untuk manipulator persegi non-singular.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke batas singularitas pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membalik <strong>J</strong> secara eksplisit ketika determinannya sangat mendekati nol.</p>
  </details>

  <details>
  <summary><h3>B. Pseudoinvers Moore-Penrose untuk robot redundan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pseudoinvers kanan J^+ = J^T (J J^T)^(-1) untuk menghasilkan kecepatan sendi bernorma minimum (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus redundan: jumlah sendi n lebih besar dari m</li>
    <li>Solusi minimum norm ||q_dot||^2 terkecil</li>
    <li>Syarat J memiliki rank baris penuh m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika manipulator memiliki lebih banyak sendi daripada koordinat tugas (n &gt; m), terdapat tak terhingga banyaknya solusi kecepatan sendi. <em>Pseudoinvers kanan</em> <strong>J<sup>+</sup></strong> = <strong>J<sup>T</sup>(JJ<sup>T</sup>)<sup>-1</sup></strong> memilih satu solusi unik yang meminimumkan jumlah kuadrat kecepatan sendi ||<strong>q&#775;</strong>||<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa <strong>J J<sup>+</sup></strong> = <strong>I</strong><sub>m</sub> dan verifikasi <strong>J q&#775;</strong> = <strong>x&#775;</strong>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu tugas 1D dengan dua sendi sejajar <strong>J</strong> = [1, 2] dan target x&#775; = 5: <strong>JJ<sup>T</sup></strong> = 1+4 = 5, maka <strong>J<sup>+</sup></strong> = [1/5, 2/5]<sup>T</sup> dan <strong>q&#775;</strong> = [1, 2]<sup>T</sup>. Cek: 1(1) + 2(2) = 5 dan ||<strong>q&#775;</strong>||<sup>2</sup> = 5 minimum. Latihan: berapa ||<strong>q&#775;</strong>||<sup>2</sup> bila memakai solusi lain [5, 0]<sup>T</sup>? (Kunci: 25, jauh lebih besar daripada 5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi kecepatan balik untuk manipulator redundan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari pergerakan motor berlebihan tanpa mengorbankan lintasan ujung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan <strong>J<sup>+</sup></strong> = <strong>(J<sup>T</sup>J)<sup>-1</sup>J<sup>T</sup></strong> pada kasus n &gt; m (rumus tersebut untuk kasus kelebihan kendala n &lt; m).</p>
  </details>

  <details>
  <summary><h3>C. Proyeksi ruang nol untuk tugas sekunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan gerak internal di dalam ruang nol Jacobian untuk menghindari rintangan atau batas sendi (Lynch &amp; Park, 2017, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus q_dot = J^+ x_dot + (I - J^+ J) q_dot_0</li>
    <li>Arti proyektor ruang nol N = I - J^+ J</li>
    <li>Jaminan ujung-efektor tetap tidak terganggu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot redundan mampu menggerakkan siku secara internal tanpa memindahkan ujung-efektor sedikit pun. Suku tambahan (<strong>I</strong> - <strong>J<sup>+</sup>J</strong>)<strong>q&#775;</strong><sub>0</sub> memproyeksikan kecepatan keinginan sekunder <strong>q&#775;</strong><sub>0</sub> ke dalam ruang nol matriks <strong>J</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan <strong>J</strong>(<strong>I</strong> - <strong>J<sup>+</sup>J</strong>)<strong>q&#775;</strong><sub>0</sub> selalu tepat sama dengan vektor nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh <strong>J</strong> = [1, 2], <strong>J<sup>+</sup></strong> = [0,2, 0,4]<sup>T</sup>. Jika diinginkan gerak internal <strong>q&#775;</strong><sub>0</sub> = [2, -1]<sup>T</sup>, karena <strong>J</strong><strong>q&#775;</strong><sub>0</sub> = 1(2)+2(-1) = 0, vektor itu sudah berada di ruang nol sehingga ujung tetap di tempat. Latihan: bila <strong>J</strong> = [1, 1], tulis satu vektor ruang nol bukan nol. (Kunci: [1, -1]<sup>T</sup> atau kelipatannya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan redundansi kinematika untuk tujuan sekunder.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 dengan penghindaran singularitas Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan <strong>q&#775;</strong><sub>0</sub> langsung ke <strong>J<sup>+</sup>x&#775;</strong> tanpa mengalikannya dengan proyektor ruang nol.</p>
  </details>

  <details>
  <summary><h3>D. Kasus kurang sendi (underactuated / n lebih kecil dari m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arti solusi kuadrat terkecil memakai pseudoinvers kiri ketika jumlah sendi kurang dari koordinat tugas (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus J^+_kiri = (J^T J)^(-1) J^T</li>
    <li>Tidak semua arah x_dot dapat dicapai tepat</li>
    <li>Meminimumkan galat ||J q_dot - x_dot||^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika n &lt; m (misalnya lengan planar 2R diminta mengikuti lintasan 3D), solusi eksak umumnya tidak ada. <em>Pseudoinvers kiri</em> memberikan kecepatan sendi yang paling mendekati target dalam arti kuadrat terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa besarnya sisaan galat ||<strong>J q&#775;</strong> - <strong>x&#775;</strong>|| untuk mengetahui apakah lintasan masih cukup akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan planar 2R tidak mampu menghasilkan komponen kecepatan z&#775; &ne; 0. Jika target <strong>x&#775;</strong> = [0,5, 0, 1,0]<sup>T</sup> m/s, solusi terbaik hanya memenuhi v<sub>x</sub> = 0,5 dan membiarkan v<sub>z</sub> = 0. Latihan: mengapa komponen z&#775; = 1,0 mustahil dicapai? (Kunci: karena baris ketiga matriks Jacobian 2R seluruhnya nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Batasan kecepatan balik untuk mekanisme n lebih kecil dari m.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus persegi dan redundan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pseudoinvers selalu menghasilkan error nol pada semua vektor target <strong>x&#775;</strong>.</p>
  </details>

  <details>
  <summary><h3>E. Kendala batas kecepatan aktuator dan penskalaan waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan skala vektor kecepatan ujung-efektor saat solusi sendi melampaui batas maksimum motor (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas |q_dot_i| &lt;= q_dot_max_i</li>
    <li>Faktor skala seragam k = min(q_dot_max / |q_dot|)</li>
    <li>Menjaga arah lintasan tetap lurus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu motor saja dipotong secara independen pada batas maksimumnya, arah gerak ujung-efektor akan menyimpang dari lintasan yang direncanakan. Solusi aman adalah membagi seluruh vektor <strong>q&#775;</strong> dengan faktor yang sama agar rasio kecepatan antar sendi terjaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari rasio terbesar |q&#775;<sub>i</sub>| / q&#775;<sub>max,i</sub>; bila lebih besar dari 1, bagi seluruh <strong>q&#775;</strong> dengan rasio tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua motor sama-sama berbatas 2 rad/s, tetapi hasil invers memberi <strong>q&#775;</strong> = [4, 2]<sup>T</sup> rad/s. Rasio terbesar adalah 4/2 = 2, sehingga kecepatan diskalakan menjadi [2, 1]<sup>T</sup> rad/s (ujung bergerak setengah lebih lambat namun tetap tepat pada jalur). Latihan: apa yang terjadi bila hanya motor 1 dipotong menjadi 2 sehingga menjadi [2, 2]<sup>T</sup>? (Kunci: arah gerak ujung-efektor berbelok meleset dari garis lintasan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan batas praktis aktuator pada invers kecepatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan lonjakan kecepatan di dekat singularitas pada Bab 10 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan clipping independen per sendi saat melacak lintasan garis lurus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Singularitas Manipulator dan Deteksi Determinan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan singularitas kinematika, cara mendeteksinya lewat determinan atau rank Jacobian, serta klasifikasi singularitas batas dan internal.</p>

  <details>
  <summary><h3>A. Definisi singularitas kinematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hilangnya satu atau lebih derajat kebebasan sesaat ketika matriks Jacobian turun rank (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi det(J(q)) = 0 untuk matriks persegi</li>
    <li>Kondisi rank(J) lebih kecil dari min(m, n)</li>
    <li>Arah gerak tak terjangkau dan gerak internal mendadak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Singularitas kinematika</em> adalah konfigurasi sendi <strong>q</strong> di mana rank matriks Jacobian <strong>J(q)</strong> turun di bawah nilai maksimumnya. Pada titik ini, ujung-efektor kehilangan kemampuan bergerak ke minimal satu arah ruang tugas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan det(<strong>J(q)</strong>) = 0 untuk menemukan seluruh himpunan sudut singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada manipulator planar 2R, det(<strong>J</strong>) = L<sub>1</sub>L<sub>2</sub> sin&theta;<sub>2</sub> = 0 terjadi tepat ketika &theta;<sub>2</sub> = 0&deg; (lengan lurus penuh) atau &theta;<sub>2</sub> = 180&deg; (lengan terlipat penuh). Latihan: pada &theta;<sub>2</sub> = 0&deg;, ke arah mana ujung lengan 2R tidak dapat bergerak secara sesaat? (Kunci: ke arah radial menjauh atau mendekat sepanjang garis lengan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi matematis dan fisik singularitas kinematika.</p>

  <h4>Keterkaitan</h4>
  <p>Berbeda dari singularitas representasi sudut Euler pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap robot berhenti total dan tidak bisa bergerak ke arah mana pun di titik singular (sebenarnya masih bisa bergerak tegak lurus).</p>
  </details>

  <details>
  <summary><h3>B. Singularitas batas ruang kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali singularitas yang terjadi ketika lengan terentang penuh atau terlipat di tepi jangkauan (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lengan terentang penuh di radius maksimum L_1 + L_2</li>
    <li>Lengan terlipat penuh di radius minimum |L_1 - L_2|</li>
    <li>Pencegahan lewat batas gerak perangkat lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Singularitas batas</em> muncul di pinggir luar atau pinggir dalam ruang kerja ketika dua atau lebih tautan menjadi segaris sehingga ujung-efektor tak dapat didorong lebih jauh ke arah radial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan margin keamanan ruang kerja (misal 95% radius maksimum) saat merancang tata letak sel robot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan 2R dengan L<sub>1</sub> = 0,6 m dan L<sub>2</sub> = 0,4 m memiliki singularitas batas luar di r = 1,0 m dan batas dalam di r = 0,2 m. Latihan: jika target pengelasan berada di jarak 0,995 m, mengapa masih berisiko tinggi? (Kunci: karena sudut &theta;<sub>2</sub> mendekati nol sehingga det(<strong>J</strong>) sangat kecil dan kecepatan sendi melonjak.)</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi singularitas batas luar dan dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan penataan sel robot industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik kerja utama tepat di batas jangkauan maksimum katalog robot.</p>
  </details>

  <details>
  <summary><h3>C. Singularitas internal (bahu dan pergelangan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan singularitas bahu, siku, dan pergelangan pada manipulator industri 6-DOF berstruktur pergelangan sferis (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas siku: det(J_11) = 0</li>
    <li>Singularitas bahu: pusat pergelangan tepat di atas sumbu sendi 1</li>
    <li>Singularitas pergelangan: sumbu sendi 4 dan 6 sejajar (theta_5 = 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator 6-DOF dengan pergelangan sferis memungkinkan dekomposisi Jacobian menjadi blok posisi (lengan) dan blok orientasi (pergelangan), sehingga det(<strong>J</strong>) = det(<strong>J</strong><sub>11</sub>)&middot;det(<strong>J</strong><sub>22</sub>). Singularitas muncul bila salah satu blok bernilai nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga kondisi secara terpisah: posisi siku, posisi radial bahu, dan sudut sendi 5 pergelangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada robot 6-DOF industri, konfigurasi <em>wrist singularity</em> paling sering terjadi di dalam ruang kerja saat &theta;<sub>5</sub> = 0&deg; karena sumbu sendi 4 dan 6 sejajar sehingga keduanya menghasilkan rotasi identik. Latihan: bila &theta;<sub>5</sub> = 0&deg;, berapakah rank blok orientasi <strong>J</strong><sub>22</sub>? (Kunci: turun dari 3 menjadi 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi tiga singularitas klasik robot 6-DOF.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan untuk pemrograman lengan industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bagian tengah ruang kerja robot 6-DOF bebas dari singularitas.</p>
  </details>

  <details>
  <summary><h3>D. Singularitas pada manipulator redundan (SVD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi singularitas pada matriks Jacobian non-persegi menggunakan nilai singular terkecil (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi nilai singular J = U Sigma V^T</li>
    <li>Nilai singular terkecil sigma_min sebagai ukuran jarak ke singularitas</li>
    <li>Tidak dapat memakai determinan biasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk robot redundan (n &gt; m), determinan <strong>J</strong> tidak terdefinisi karena matriks tidak persegi. Kita memakai <em>Singular Value Decomposition</em> (SVD) atau memeriksa det(<strong>JJ<sup>T</sup></strong>) = 0. Singularitas terjadi tepat saat nilai singular terkecil &sigma;<sub>min</sub> = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau nilai &sigma;<sub>min</sub>(<strong>J</strong>) di sepanjang lintasan gerak sebagai alarm dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah lengan planar 3R sedang melintasi konfigurasi lurus penuh (&theta;<sub>2</sub> = 0&deg; dan &theta;<sub>3</sub> = 0&deg;), maka ketiga kolom Jacobian sejajar, det(<strong>JJ<sup>T</sup></strong>) = 0, dan &sigma;<sub>min</sub> = 0. Latihan: mengapa det(<strong>JJ<sup>T</sup></strong>) tetap bisa dihitung untuk matriks <strong>J</strong> berukuran 2 kali 3? (Kunci: karena hasil kali <strong>JJ<sup>T</sup></strong> selalu persegi berukuran 2 kali 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi singularitas untuk manipulator redundan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke ukuran manipulability Bab 12 dan bilangan kondisi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lengan redundan tidak pernah memiliki titik singularitas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari sudut singular manipulator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menyelesaikan persamaan determinan untuk dua tipe lengan berbeda (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi det(J) lengan planar 2R dan RP</li>
    <li>Mengidentifikasi sudut yang membuat baris atau kolom sejajar</li>
    <li>Menginterpretasikan arah gerak yang hilang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain menghitung determinan, mencari konfigurasi yang membuat dua kolom Jacobian saling sejajar atau satu kolom menjadi nol sering lebih cepat dilakukan secara visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat geometris untuk setiap titik singular yang ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: tentukan konfigurasi singular manipulator planar PR (sendi 1 prismatik sepanjang x, sendi 2 putar sepanjang L<sub>2</sub>). Posisi x = d<sub>1</sub> + L<sub>2</sub>cos&theta;<sub>2</sub>, y = L<sub>2</sub>sin&theta;<sub>2</sub>. Jacobian = [[1, -L<sub>2</sub>sin&theta;<sub>2</sub>], [0, L<sub>2</sub>cos&theta;<sub>2</sub>]]. (Kunci: det(<strong>J</strong>) = L<sub>2</sub>cos&theta;<sub>2</sub> = 0, terjadi saat &theta;<sub>2</sub> = 90&deg; atau 270&deg; di mana arah gerak ujung sejajar sumbu x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan deteksi singularitas berbasis determinan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik mitigasi singularitas Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kedua solusi trigonometri dalam rentang [0, 360) derajat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Dampak Singularitas dan Penanganan Redam (DLS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis konsekuensi fisis melewati singularitas (lonjakan kecepatan sendi dan gaya tak terhingga) serta metode penanganannya menggunakan Damped Least Squares.</p>

  <details>
  <summary><h3>A. Lonjakan kecepatan sendi di sekitar singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa kecepatan sendi membengkak tajam ketika robot diminta melaju konstan dekat singularitas (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan sendi sebanding dengan 1 / det(J)</li>
    <li>Contoh numerik sudut theta_2 = 1 derajat vs 90 derajat</li>
    <li>Pemicu error kelebihan kecepatan motor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rumus invers <strong>q&#775;</strong> = <strong>J<sup>-1</sup>x&#775;</strong>, determinan muncul di penyebut. Ketika lengan mendekati singularitas (det(<strong>J</strong>) &rarr; 0), menjaga kecepatan ujung tetap kecil menuntut kecepatan sendi yang melonjak drastis menuju tak terhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung norma ||<strong>q&#775;</strong>|| di beberapa titik lintasan yang mendekati batas jangkauan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan 2R dengan L<sub>1</sub> = L<sub>2</sub> = 1 m dan target kecepatan radial 0,1 m/s: pada &theta;<sub>2</sub> = 90&deg; (sin = 1), dibutuhkan kecepatan sendi sekitar 0,1 rad/s; pada &theta;<sub>2</sub> = 1&deg; (sin = 0,0175), kecepatan sendi melonjak hampir 60 kali menjadi sekitar 5,7 rad/s. Latihan: bila &theta;<sub>2</sub> dipersempit lagi menjadi 0,1&deg;, berapa kali lipat lonjakan kecepatan dibanding 90&deg;? (Kunci: sekitar 573 kali lipat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dampak kinematika mendekati singularitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pentingnya ukuran kelincahan pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lintasan garis lurus pendek di dekat batas luar aman hanya karena kecepatan ujung-efektornya pelan.</p>
  </details>

  <details>
  <summary><h3>B. Konsekuensi statika di titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena gaya luar dapat ditahan dengan torsi sendi nol tepat di titik singular (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tau = J^T F memiliki ruang nol non-trivial</li>
    <li>Gaya tak terbatas ditahan struktur mekanik (singularitas terkunci)</li>
    <li>Bahaya beban berlebih pada bantalan sendi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada konfigurasi singular, <strong>J<sup>T</sup></strong> juga turun rank. Artinya ada gaya eksternal bukan nol <strong>F</strong> yang menghasilkan torsi sendi <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> = <strong>0</strong>. Gaya tersebut tidak ditahan motor melainkan sepenuhnya ditanggung rangka dan bantalan mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah ruang nol <strong>J<sup>T</sup></strong> untuk memahami arah gaya pasif yang membebani struktur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan 2R yang terentang lurus sempurna (&theta;<sub>2</sub> = 0&deg;) ke arah +x dapat menahan beban tekan radial F<sub>x</sub> = -1000 N tanpa memerlukan torsi motor sedikit pun (&tau;<sub>1</sub> = &tau;<sub>2</sub> = 0), tetapi seluruh beban 1000 N itu langsung menekan bantalan sendi. Latihan: apakah motor dapat menghasilkan gaya radial itu dari posisi tersebut jika sendi hanya diberi torsi? (Kunci: tidak, gaya hanya dapat ditahan secara pasif oleh struktur.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dualisme statik singularitas pada <strong>J<sup>T</sup></strong>.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap torsi nol di titik singular berarti tidak ada gaya yang bekerja pada robot.</p>
  </details>

  <details>
  <summary><h3>C. Metode Damped Least Squares (DLS / Levenberg-Marquardt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan invers teredam J^T (J J^T + lambda^2 I)^(-1) untuk menstabilkan kecepatan sendi di dekat singularitas (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus q_dot = J^T (J J^T + lambda^2 I)^(-1) x_dot</li>
    <li>Pertukaran antara akurasi lintasan dan kelancaran kecepatan</li>
    <li>Pengaruh faktor redaman lambda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode <em>Damped Least Squares</em> (DLS) menambahkan suku pengaman &lambda;<sup>2</sup><strong>I</strong> pada diagonal <strong>JJ<sup>T</sup></strong> sehingga matriks selalu dapat dibalik bahkan tepat di titik singular. Sebagai gantinya, terdapat galat kecil terukur pada lintasan ujung di sekitar singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai &lambda; dinamis yang bernilai nol jauh dari singularitas dan aktif hanya saat &sigma;<sub>min</sub> turun di bawah ambang aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk nilai singular &sigma; = 0,01 dengan &lambda; = 0,1: invers biasa memberi penguatan 1/&sigma; = 100, sedangkan DLS memberi &sigma;/(&sigma;<sup>2</sup> + &lambda;<sup>2</sup>) = 0,01/0,0101 &approx; 0,99 (sangat stabil). Latihan: apa akibatnya jika memilih &lambda; terlalu besar di seluruh ruang kerja? (Kunci: kecepatan sendi menjadi sangat lamban dan ujung-efektor terus meleset dari lintasan target.)</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma stabilisasi invers Jacobian paling populer di industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori SVD Bab 10 dengan implementasi kontrol.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor redaman &lambda; besar secara konstan bahkan saat robot jauh dari singularitas.</p>
  </details>

  <details>
  <summary><h3>D. Strategi penghindaran lintasan dan ruang nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan strategi menghindari singularitas melalui perencanaan lintasan ulang, redaman DLS, dan pemanfaatan redundansi (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perencanaan ulang jalur di ruang sendi (joint-space motion)</li>
    <li>Optimasi indeks manipulability di ruang nol</li>
    <li>Pemberian peringatan berhenti aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cara terbaik menghadapi singularitas adalah tidak melintasinya sama sekali: ubah tata letak benda kerja atau gunakan interpolasi ruang sendi ketika melewati zona berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih strategi sesuai toleransi jalur tugas (gerak pindah bebas vs pengelasan presisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat memindahkan pahat di udara tanpa memotong (gerak cepat), interpolasi ruang sendi bebas dari masalah singularitas karena tidak memakai invers Jacobian. Latihan: mengapa gerak interpolasi linier ruang tugas lebih rentan terkena singularitas pergelangan daripada interpolasi ruang sendi? (Kunci: karena lintasan lurus memaksa invers Jacobian kontinu di tiap titik antara.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan strategi operasional menghindari singularitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke manipulability Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gerak lurus ruang tugas untuk seluruh perjalanan pindah alat di atas meja kerja.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung penguatan DLS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan faktor penguatan invers biasa 1/sigma terhadap faktor DLS sigma/(sigma^2 + lambda^2) (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada sigma = 1,0; 0,1; dan 0,0</li>
    <li>Membandingkan akurasi di titik aman vs stabilitas di titik singular</li>
    <li>Memilih nilai lambda wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu sumbu nilai singular &sigma;, penguatan invers biasa adalah 1/&sigma; dan penguatan DLS adalah &sigma;/(&sigma;<sup>2</sup> + &lambda;<sup>2</sup>). Puncak maksimum penguatan DLS selalu tepat 1/(2&lambda;) yang terjadi saat &sigma; = &lambda;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga titik uji untuk melihat kurva transisi halus metode DLS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: dengan &lambda; = 0,05, hitung penguatan DLS pada &sigma; = 1,0, &sigma; = 0,05, dan &sigma; = 0,0. (Kunci: pada 1,0 &rarr; 1/1,0025 &approx; 0,9975 [nyaris eksak]; pada 0,05 &rarr; 0,05/0,005 = 10,0 [nilai puncak 1/(2&lambda;)]; pada 0,0 &rarr; 0,0 [aman tanpa meledak].)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan numerik mekanisme redaman DLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup topik singularitas sebelum masuk ke elipsoid kelincahan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penguatan DLS mencapai puncak tertinggi di &sigma; = 0 (padahal nilainya nol di &sigma; = 0).</p>
  </details>

  <details>
  <summary><h3>F. Pemilihan faktor redam adaptif dan pemantauan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang aturan penjadwalan faktor redam lambda adaptif pada Damped Least Squares agar tetap stabil saat melintasi sekitar singularitas tanpa mengorbankan akurasi di ruang kerja bebas (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompromi dasar antara akurasi pelacakan dan batas norma kecepatan sendi.</li>
    <li>Indikator kedekatan singularitas berbasis nilai singular terkecil sigma_min.</li>
    <li>Fungsi penjadwalan lambda(sigma_min) kontinu dan mulus.</li>
    <li>Batas bawah wilayah aman sigma_0 dan ambang redam maksimum lambda_max.</li>
    <li>Verifikasi lonjakan torsi dan getaran pada lintasan lintas singularitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor redam adaptif lambda adalah fungsi bernilai non-negatif dari nilai singular terkecil sigma_min(J) yang bernilai nol saat jauh dari singularitas dan naik halus mendekati lambda_max saat sigma_min turun di bawah ambang sigma_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kuadratik Nakamura-Hanafusa: jika sigma_min >= sigma_0 maka lambda^2 = 0; jika sigma_min < sigma_0 maka lambda^2 = lambda_max^2 * (1 - (sigma_min / sigma_0)^2). Invers teredam yang dipakai: J^# = J^T (J J^T + lambda^2 I)^(-1).</p>
  <ul>
    <li>Tentukan batas kecepatan sendi maksimum dan hitung estimasi ambang sigma_0 dari rasio kecepatan tugas terhadap batas sendi.</li>
    <li>Lakukan dekomposisi nilai singular (SVD) pada Jacobian di setiap siklus kendali.</li>
    <li>Evaluasi sigma_min dan hitung lambda^2 dari fungsi transisi mulus.</li>
    <li>Bentuk matriks invers teredam dan periksa norma kecepatan sendi hasil.</li>
    <li>Log nilai galat posisi ujung efektor untuk memastikan penyimpangan sementara masih dalam toleransi proses.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Diketahui sigma_0 = 0,08, lambda_max = 0,15, dan pada suatu titik lintasan sigma_min = 0,04. Hitung lambda^2 dan faktor penguatan untuk mode terkecil sigma_min / (sigma_min^2 + lambda^2). Kunci jawaban: (sigma_min / sigma_0)^2 = (0,04 / 0,08)^2 = 0,25, sehingga lambda^2 = 0,0225 * (1 - 0,25) = 0,016875 (lambda = 0,1299). Penguatan teredam menjadi 0,04 / (0,0016 + 0,016875) = 2,165, jauh lebih aman dibanding invers sejati 1/0,04 = 25,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada regulasi invers kecepatan tingkat pertama; tidak membahas optimasi lintasan global penuh atau kontrol gaya-posisi hibrida.</p>

  <h4>Keterkaitan</h4>
  <p>Memperhalus implementasi DLS di Bab 11 C dan menjadi dasar perancangan kestabilan numerik saat menghitung elipsoid manipulabilitas di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai lambda konstan besar di seluruh ruang kerja sehingga robot terasa lamban dan galat pelacakan meningkat bahkan jauh dari singularitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Elipsoid Kelincahan dan Ukuran Manipulability</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan visualisasi elipsoid manipulability kecepatan dan indeks skalar Yoshikawa sebagai pengukur kelincahan gerak manipulator.</p>

  <details>
  <summary><h3>A. Konsep elipsoid manipulability kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun elipsoid kelincahan di ruang tugas dari bola satuan kecepatan sendi berbatas norma satu (Lynch & Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan bola satuan q_dot^T q_dot &lt;= 1 melalui x_dot = J q_dot</li>
    <li>Persamaan elipsoid x_dot^T (J J^T)^(-1) x_dot &lt;= 1</li>
    <li>Arah sumbu utama sebagai arah gerak tercepat dan terlambat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh kecepatan sendi dibatasi oleh bola satuan ||<strong>q&#775;</strong>|| &le; 1, himpunan seluruh kecepatan ujung-efektor yang dapat dicapai membentuk sebuah <em>elipsoid manipulability</em> yang memenuhi <strong>x&#775;</strong><sup>T</sup>(<strong>JJ<sup>T</sup></strong>)<sup>-1</sup><strong>x&#775;</strong> &le; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan vektor eigen <strong>JJ<sup>T</sup></strong> sebagai arah sumbu elipsoid dan akar nilai eigennya (&sigma;<sub>i</sub>) sebagai panjang jari-jari utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bola sempurna (&sigma;<sub>1</sub> = &sigma;<sub>2</sub>) menandakan lengan sama lincahnya bergerak ke segala arah (isotropik). Elipsoid yang sangat pipih (&sigma;<sub>1</sub> jauh lebih besar dari &sigma;<sub>2</sub>) berarti lengan mudah bergerak searah sumbu panjang namun sulit bergerak searah sumbu pendek. Latihan: apa yang terjadi pada elipsoid tepat di titik singularitas? (Kunci: salah satu jari-jarinya menyusut menjadi nol sehingga elipsoid mengempis menjadi garis atau bidang datar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi geometris kemampuan kecepatan manipulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ukuran Yoshikawa dan bilangan kondisi pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bola kecepatan sendi memetakan bentuk bulat sempurna di seluruh ruang kerja.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung sumbu utama lewat nilai eigen JJ^T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang jari-jari sumbu utama elipsoid dari nilai singular Jacobian (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari utama sama dengan nilai singular sigma_i</li>
    <li>Arah tercepat sejajar vektor eigen untuk sigma_max</li>
    <li>Arah paling sulit sejajar vektor eigen untuk sigma_min</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang setengah sumbu (jari-jari) elipsoid manipulability sama dengan nilai singular &sigma;<sub>i</sub> = &radic;&lambda;<sub>i</sub>(<strong>JJ<sup>T</sup></strong>). Arah gerak tercepat terjadi pada &sigma;<sub>max</sub> dan arah tersulit pada &sigma;<sub>min</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <strong>JJ<sup>T</sup></strong>, cari nilai eigennya, lalu ambil akar kuadrat untuk mendapatkan jari-jari utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan 2R di &theta;<sub>2</sub> = 90&deg; dengan L<sub>1</sub> = L<sub>2</sub> = 1 m: <strong>J</strong> = [[-1, -1], [1, 0]], sehingga <strong>JJ<sup>T</sup></strong> = [[2, -1], [-1, 1]]. Nilai eigennya &lambda; = (3 &plusmn; &radic;5)/2 &approx; 2,618 dan 0,382, maka &sigma;<sub>max</sub> &approx; 1,618 dan &sigma;<sub>min</sub> &approx; 0,618. Latihan: hitung hasil kali &sigma;<sub>max</sub>&middot;&sigma;<sub>min</sub> dan bandingkan dengan |det(<strong>J</strong>)|. (Kunci: 1,618 &times; 0,618 &approx; 1,000 = |det(<strong>J</strong>)|.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik sumbu utama elipsoid.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar eigen dengan interpretasi fisik kelincahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat dari nilai eigen <strong>JJ<sup>T</sup></strong> saat menyatakan panjang jari-jari elipsoid.</p>
  </details>

  <details>
  <summary><h3>C. Indeks manipulability Yoshikawa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan indeks skalar Yoshikawa w(q) = akar(det(J J^T)) (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum w(q) = akar(det(J J^T))</li>
    <li>Penyederhanaan w(q) = |det(J)| untuk matriks persegi</li>
    <li>Kaitan w(q) dengan volume elipsoid</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Indeks manipulability Yoshikawa</em> didefinisikan sebagai w(<strong>q</strong>) = &radic;det(<strong>JJ<sup>T</sup></strong>) = &sigma;<sub>1</sub>&sigma;<sub>2</sub>&hellip;&sigma;<sub>m</sub>, yang sebanding dengan volume elipsoid kelincahan. Makin besar w(<strong>q</strong>), makin jauh konfigurasi dari singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan w(<strong>q</strong>) untuk mencari konfigurasi kerja paling lincah di dalam ruang kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan planar 2R, w(<strong>q</strong>) = |det(<strong>J</strong>)| = L<sub>1</sub>L<sub>2</sub>|sin&theta;<sub>2</sub>|. Nilai maksimumnya selalu tercapai tepat ketika siku ditekuk 90&deg; atau -90&deg; (w<sub>max</sub> = L<sub>1</sub>L<sub>2</sub>) dan tidak bergantung pada sudut bahu &theta;<sub>1</sub>. Latihan: pada sudut siku berapa lengan 2R memiliki manipulability nol? (Kunci: &theta;<sub>2</sub> = 0&deg; dan &theta;<sub>2</sub> = 180&deg;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran skalar volume kelincahan manipulator.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama bilangan kondisi Bab 13 karena volume besar belum menjamin bentuk elipsoid bulat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap indeks Yoshikawa tidak bergantung pada pilihan satuan panjang (padahal untuk 2R satuannya m<sup>2</sup>).</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan indeks Yoshikawa terhadap skala dan satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kelemahan indeks Yoshikawa ketika mencampur komponen translasi (meter) dan rotasi (radian) (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak bebas satuan saat mencampur m dan rad</li>
    <li>Dua elipsoid berbeda bentuk dapat memiliki volume sama</li>
    <li>Solusi: gunakan bilangan kondisi atau pisahkan blok linier/sudut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila panjang lengan dinyatakan dalam milimeter alih-alih meter, nilai determinan linier membengkak jutaan kali. Lebih jauh lagi, pada manipulator 6-DOF yang mencampur baris translasi (m/rad) dan rotasi (rad/rad), angka w(<strong>q</strong>) sensitif terhadap pilihan satuan panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan evaluasi manipulability blok translasi dan blok rotasi pada robot spasial 6-DOF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Elipsoid dengan jari-jari (2; 0,5) dan elipsoid lingkaran (1; 1) keduanya memiliki w = 1,0, padahal yang kedua jauh lebih seimbang ke segala arah. Latihan: ukuran apa yang mampu membedakan bentuk elipsoid (2; 0,5) dari (1; 1)? (Kunci: bilangan kondisi &kappa; = &sigma;<sub>max</sub> / &sigma;<sub>min</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kritis keterbatasan ukuran Yoshikawa.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi langsung pembahasan bilangan kondisi pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka w(<strong>q</strong>) mentah dari dua robot yang katalognya memakai satuan mm dan meter.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan kelincahan dua konfigurasi 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan indeks Yoshikawa dan kelincahan di dua sudut siku yang berbeda (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan theta_2 = 90 derajat vs theta_2 = 30 derajat</li>
    <li>Hitung w(q) keduanya</li>
    <li>Tafsirkan penurunan jarak ke singularitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghitung rasio w(&theta;<sub>2</sub>) / w<sub>max</sub>, kita memperoleh persentase kelincahan relatif bebas satuan untuk satu robot yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio w / w<sub>max</sub> = |sin&theta;<sub>2</sub>| untuk menilai posisi kerja optimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: lengan 2R dengan L<sub>1</sub> = 0,5 m dan L<sub>2</sub> = 0,4 m. Bandingkan w pada &theta;<sub>2</sub> = 90&deg; dan &theta;<sub>2</sub> = 30&deg;. (Kunci: w(90&deg;) = 0,5 &times; 0,4 &times; 1,0 = 0,20 m<sup>2</sup>; w(30&deg;) = 0,5 &times; 0,4 &times; 0,5 = 0,10 m<sup>2</sup>. Kelincahan turun tepat separuh pada &theta;<sub>2</sub> = 30&deg;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perbandingan konfigurasi lengan 2R.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12 ke Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pada &theta;<sub>2</sub> = 45&deg; kelincahan tepat separuh dari maksimum (seharusnya &sin;45&deg; &approx; 0,707).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Bilangan Kondisi dan Peta Ketangkasan Ruang Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bilangan kondisi sebagai pengukur kebulatan elipsoid, titik isotropik, dan pemetaan kualitas seluruh ruang kerja robot.</p>

  <details>
  <summary><h3>A. Definisi bilangan kondisi dan isotropi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bilangan kondisi Jacobian kappa = sigma_max / sigma_min dan indeks isotropi kebalikannya (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kappa(J) = sigma_max / sigma_min &gt;= 1</li>
    <li>Indeks isotropi mu = sigma_min / sigma_max di [0, 1]</li>
    <li>Arti kappa = 1 (isotropik) vs kappa tak hingga (singular)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Bilangan kondisi</em> <strong>&kappa;(J)</strong> = &sigma;<sub>max</sub> / &sigma;<sub>min</sub> mengukur seberapa lonjong elipsoid kelincahan. Nilainya selalu &ge; 1: tepat 1 berarti isotropik sempurna (sama mudah ke semua arah), sedangkan nilai sangat besar menandakan kedekatan dengan singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau baik nilai kebalikannya (&sigma;<sub>min</sub>/&sigma;<sub>max</sub>) maupun &kappa; agar tidak terjadi pembagian nol saat singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari lengan 2R Bab 12 (&theta;<sub>2</sub> = 90&deg;, L<sub>1</sub> = L<sub>2</sub> = 1 m): &sigma;<sub>max</sub> = 1,618 dan &sigma;<sub>min</sub> = 0,618, sehingga &kappa; = 1,618 / 0,618 &approx; 2,618. Latihan: berapa nilai bilangan kondisi untuk elipsoid (2; 0,5) dan (1; 1)? (Kunci: &kappa; = 2/0,5 = 4,0 dan &kappa; = 1/1 = 1,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran kualitas arah dan kepekaan numerik Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran volume Yoshikawa Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap konfigurasi dengan &theta;<sub>2</sub> = 90&deg; pada lengan 2R sama panjang (L<sub>1</sub> = L<sub>2</sub>) sudah isotropik (&kappa; = 1).</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi isotropik pada manipulator 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan syarat geometris agar lengan planar 2R mencapai konfigurasi isotropik sempurna kappa = 1 (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat L_1 = akar(2) * L_2</li>
    <li>Sudut isotropik cos(theta_2) = -L_2 / L_1</li>
    <li>Mengapa rasio panjang lengan penting saat perancangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lengan planar 2R, kondisi &kappa; = 1 (<strong>JJ<sup>T</sup></strong> kelipatan identitas) hanya dapat tercapai bila L<sub>1</sub> &ge; L<sub>2</sub> dan rasio optimum yang memberi isotropi di &theta;<sub>2</sub> = 135&deg; adalah L<sub>1</sub> = &radic;2&middot;L<sub>2</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat dua elemen diagonal <strong>JJ<sup>T</sup></strong> sama dan elemen luar diagonal nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika L<sub>1</sub> = &radic;2 m dan L<sub>2</sub> = 1 m pada &theta;<sub>2</sub> = 135&deg; (cos&theta;<sub>2</sub> = -1/&radic;2): elemen luar diagonal <strong>JJ<sup>T</sup></strong> menjadi nol sehingga kedua jari-jari sama besar (&kappa; = 1,0). Latihan: dapatkah lengan 2R sama panjang (L<sub>1</sub> = L<sub>2</sub>) mencapai &kappa; = 1 tepat pada sudut &theta;<sub>2</sub>? (Kunci: tidak, untuk L<sub>1</sub> = L<sub>2</sub> nilai minimum &kappa; adalah (1 + &radic;5)/2 &approx; 1,618 (terjadi pada cos&theta;<sub>2</sub> = -2/3 atau &theta;<sub>2</sub> &approx; 131,8&deg;).)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh klasik perancangan dimensi lengan untuk ketangkasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kaitan antara analisis Jacobian dan desain mekanik.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang kedua tautan sama panjang sambil mengharapkan ada titik yang isotropik sempurna.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas galat numerik akibat bilangan kondisi besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan bilangan kondisi tinggi dengan pembesaran galat sensor atau pembulatan pada perhitungan invers kecepatan (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas galat relatif ||delta q_dot|| / ||q_dot|| &lt;= kappa * ||delta x_dot|| / ||x_dot||</li>
    <li>Penerjemahan praktis: tiap kenaikan 10 kali kappa mengorbankan 1 digit ketelitian</li>
    <li>Pentingnya kappa rendah pada robot presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan kondisi bertindak sebagai faktor pengali galat relatif ketika memecahkan <strong>J q&#775;</strong> = <strong>x&#775;</strong>. Bila &kappa; = 1000, galat pengukuran kecepatan ujung sebesar 0,1% dapat memicu galat relatif kecepatan sendi hingga 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi area kerja presisi tinggi pada zona dengan &kappa; serendah mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor memiliki derau 0,5% dan robot berada di titik dengan &kappa; = 20, galat relatif terburuk pada perintah sendi adalah 20 &times; 0,5% = 10%. Latihan: jika &kappa; = 2, berapa batas atas galat relatif untuk derau 0,5%? (Kunci: 2 &times; 0,5% = 1,0%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan bilangan kondisi dengan ketangguhan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemetaan ruang kerja subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan kondisi hanya soal kecepatan maksimum dan tidak memengaruhi sensitivitas derau sensor.</p>
  </details>

  <details>
  <summary><h3>D. Peta ketangkasan di seluruh ruang kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta kontur manipulability atau indeks isotropi untuk memilih posisi pemasangan benda kerja terbaik (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskretisasi grid ruang kerja (x, y)</li>
    <li>Hitung mu = 1/kappa atau w(q) di tiap sel</li>
    <li>Identifikasi zona hijau (optimal) vs zona merah (dekat singularitas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta ketangkasan (<em>dexterity map</em>) mewarnai setiap titik ruang kerja sesuai kualitas Jacobian. Karena sifat simetri rotasi bahu, peta manipulator 2R hanya bergantung pada jarak radial r dari pusat dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan stasiun kerja utama di cincin tengah yang jauh dari radius maksimum dan radius minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada robot 2R dengan L<sub>1</sub> = 0,6 m dan L<sub>2</sub> = 0,4 m (rentang radius 0,2 sampai 1,0 m), cincin optimal berada di sekitar r = &radic;(0,6<sup>2</sup> + 0,4<sup>2</sup>) &approx; 0,72 m (&theta;<sub>2</sub> = 90&deg;). Latihan: mengapa radius r = 0,72 m tersebut berada pada sudut siku 90&deg;? (Kunci: teorema Pythagoras, &radic;(L<sub>1</sub><sup>2</sup> + L<sub>2</sub><sup>2</sup>) tepat terjadi saat &theta;<sub>2</sub> = 90&deg;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi peta Jacobian untuk desain tata letak sel robot.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai kembali pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan meja perakitan persis di tengah (r kecil) atau di ujung terjauh jangkauan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan kelayakan dua desain panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih memilih rasio panjang lengan dan posisi kerja menggunakan indeks w dan kappa (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi desain A (sama panjang) vs desain B (L_1 &gt; L_2)</li>
    <li>Bandingkan jangkauan total vs nilai kappa terbaik</li>
    <li>Merumuskan rekomendasi desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu desain terbaik untuk semua tugas: L<sub>1</sub> = L<sub>2</sub> memaksimalkan ruang kerja yang dapat mencapai pusat bahu (r<sub>min</sub> = 0), sedangkan L<sub>1</sub> &gt; L<sub>2</sub> memberi isotropi lebih baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai keduanya berdasarkan kebutuhan jangkauan minimum dan target ketangkasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: Desain A (L<sub>1</sub>=0,5; L<sub>2</sub>=0,5) memiliki r<sub>min</sub> = 0 m dan w<sub>max</sub> = 0,25 m<sup>2</sup>. Desain B (L<sub>1</sub>=0,6; L<sub>2</sub>=0,4) memiliki r<sub>min</sub> = 0,2 m dan w<sub>max</sub> = 0,24 m<sup>2</sup>. Kapan Desain A wajib dipilih? (Kunci: saat ujung-efektor wajib dapat kembali dan bekerja tepat di dekat pusat sumbu bahu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pertukaran desain mekanik manipulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian kecepatan dan kelincahan sebelum masuk ke statika gaya Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rasio panjang hanya dari w<sub>max</sub> tanpa memeriksa radius mati bagian dalam |L<sub>1</sub> - L<sub>2</sub>|.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Statika Robot dan Prinsip Usaha Virtual</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hubungan fundamental statika manipulator menggunakan prinsip usaha virtual dan kekekalan daya sesaat.</p>

  <details>
  <summary><h3>A. Kesetimbangan statis dan gaya kontak ujung-efektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan keseimbangan statis manipulator saat ujung-efektor menekan lingkungan dengan gaya/momen tertentu (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi kecepatan dan percepatan nol (q_dot = 0, q_ddot = 0)</li>
    <li>Wrench F yang diberikan robot ke lingkungan vs reaksi lingkungan</li>
    <li>Torsi sendi tau yang dibutuhkan untuk menahan beban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi kesetimbangan statis tanpa gesekan dan mengabaikan gravitasi tautan terlebih dahulu, torsi sendi <strong>&tau;</strong> wajib mengimbangi gaya dan momen kontak <strong>F</strong> yang dikerahkan ujung-efektor terhadap lingkungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan konvensi tanda dengan tegas: apakah <strong>F</strong> gaya oleh robot pada benda, atau gaya reaksi benda pada robot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika robot menekan meja ke bawah dengan gaya <strong>F</strong> = [0, 0, -30]<sup>T</sup> N, meja mendorong balik ke atas sebesar +30 N. Torsi sendi <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> menghitung torsi yang diperlukan agar robot mampu memberikan gaya -30 N tersebut. Latihan: mengapa efek berat tautan sendiri (gravitasi) ditambahkan terpisah pada Buku 30? (Kunci: agar hubungan murni transmisi gaya ujung-efektor via <strong>J<sup>T</sup></strong> jelas dipahami lebih dulu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Statika gaya kontak murni; gravitasi tautan penuh dibahas pada dinamika Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke penurunan usaha virtual pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membingungkan tanda gaya aksi robot terhadap benda dengan gaya reaksi benda terhadap robot.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan tau = J^T F lewat prinsip usaha virtual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan hubungan tau = J^T F dari kesamaan usaha virtual di ruang sendi dan ruang tugas (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Usaha virtual ruang sendi: delta W_q = tau^T * delta q</li>
    <li>Usaha virtual ruang tugas: delta W_x = F^T * delta x</li>
    <li>Substitusi delta x = J delta q menghasilkan tau = J^T F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan <em>prinsip usaha virtual</em>, sistem dalam kesetimbangan memiliki usaha virtual sama antara ruang sendi dan ruang tugas: <strong>&tau;</strong><sup>T</sup>&delta;<strong>q</strong> = <strong>F</strong><sup>T</sup>&delta;<strong>x</strong> = <strong>F</strong><sup>T</sup><strong>J</strong>&delta;<strong>q</strong> untuk setiap pergeseran sembarang &delta;<strong>q</strong>. Dengan mentranspos kedua sisi diperoleh <strong>&tau;</strong> = <strong>J<sup>T</sup>(q) F</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan dimensi: <strong>J<sup>T</sup></strong> (n&times;m) dikali <strong>F</strong> (m&times;1) menghasilkan <strong>&tau;</strong> (n&times;1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari <strong>&tau;</strong><sup>T</sup> = <strong>F</strong><sup>T</sup><strong>J</strong>, perhatikan bahwa transpos membalik urutan perkalian sehingga (<strong>F</strong><sup>T</sup><strong>J</strong>)<sup>T</sup> = <strong>J<sup>T</sup>F</strong>. Latihan: bila seorang mahasiswa lupa mentranspos dan menulis <strong>&tau;</strong> = <strong>JF</strong> pada robot 2R dengan <strong>J</strong> non-simetris, apakah persamaan daya terpenuhi? (Kunci: tidak, daya ruang sendi tidak lagi sama dengan daya ruang tugas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian fundamental statika manipulator seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi persamaan paling sentral pada Bab 14 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hubungan gaya memakai invers (<strong>J<sup>-1</sup></strong>) alih-alih transpos (<strong>J<sup>T</sup></strong>).</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi kekekalan daya sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi hasil statika dan kecepatan melalui kesamaan daya P = tau^T q_dot = F^T x_dot (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya masukan motor: tau^T * q_dot (Watt)</li>
    <li>Daya keluaran ujung: F^T * x_dot (Watt)</li>
    <li>Audit numerik dua sisi persamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa rugi-rugi gesekan dan pada gerak semu lambat, daya mekanik yang masuk di seluruh sendi harus tepat sama dengan daya mekanik yang keluar di ujung-efektor: <strong>&tau;</strong><sup>T</sup><strong>q&#775;</strong> = <strong>F</strong><sup>T</sup><strong>x&#775;</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kesamaan daya sebagai audit wajib setiap kali menghitung pasangan (<strong>x&#775;</strong>, <strong>&tau;</strong>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila <strong>q&#775;</strong> = [1, 2] rad/s menghasilkan <strong>x&#775;</strong> = [0, 4] m/s pada ujung, dan gaya <strong>F</strong> = [0, 10] N menghasilkan daya keluar 40 Watt, maka total daya <strong>&tau;</strong><sup>T</sup><strong>q&#775;</strong> di sendi juga wajib tepat 40 Watt. Latihan: jika hasil hitung memberi daya sendi 35 Watt sementara daya ujung 40 Watt, apa artinya? (Kunci: ada kesalahan hitung tanda atau elemen pada matriks <strong>J<sup>T</sup></strong>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit fisis kekekalan daya pada pasangan Jacobian dan transposnya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan twist-wrench Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif daya (tanda negatif berarti motor mengerem atau menyerap energi).</p>
  </details>

  <details>
  <summary><h3>D. Satuan campuran sendi putar dan prismatik pada tau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konsistensi satuan pada vektor usaha umum tau (Nm untuk sendi putar, N untuk sendi prismatik) (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris putar pada J^T menghasilkan torsi (Nm)</li>
    <li>Baris prismatik pada J^T menghasilkan gaya linier (N)</li>
    <li>Verifikasi hasil kali titik tetap bersatuan Joule/Watt</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor <strong>&tau;</strong> sebenarnya adalah vektor <em>usaha umum</em> (<em>generalized forces</em>): komponen untuk sendi putar bersatuan torsi (Nm), sedangkan komponen untuk sendi prismatik bersatuan gaya (N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan tiap baris hasil kali <strong>J<sup>T</sup>F</strong> secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan RP (Bab 4E), baris 1 dari <strong>J<sup>T</sup></strong> bersatuan m/rad sehingga dikali N memberi Nm (torsi sendi putar), sedangkan baris 2 tak bersatuan sehingga dikali N memberi N (gaya dorong prismatik). Latihan: jika sendi 2 prismatik diberi gaya 50 N pada laju 0,2 m/s, berapa daya mekanik sendi 2? (Kunci: 50 &times; 0,2 = 10 Watt.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konsistensi satuan pada robot campuran putar-prismatik.</p>

  <h4>Keterkaitan</h4>
  <p>Penting saat menghitung kebutuhan daya motor dan silinder aktuator.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satuan torsi Nm untuk keluaran gaya dorong pada sendi prismatik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan singkat pembuktian tau = J^T F pada 1-DOF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa rumus tau = J^T F pada kasus sederhana tuas tunggal 1-DOF untuk membangun intuisi mekanik (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tuas panjang L dengan sudut theta</li>
    <li>Gaya F di ujung tegak lurus lengan</li>
    <li>Kecocokan dengan rumus torsi klasik r x F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lengan tunggal 1-DOF sepanjang L di &theta; = 0&deg; (mendatar +x), <strong>J</strong> = [0, L]<sup>T</sup>. Maka <strong>J<sup>T</sup>F</strong> = L&middot;F<sub>y</sub>, yang persis sama dengan rumus torsi klasik gaya dikali lengan momen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek arah putaran: gaya F<sub>y</sub> positif pada sumbu +x menghasilkan torsi positif (+z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui L = 0,5 m, &theta; = 0&deg;, dan gaya ujung <strong>F</strong> = [40, 20]<sup>T</sup> N. Maka &tau; = [0, 0,5] &middot; [40, 20]<sup>T</sup> = 10 Nm. Komponen gaya sejajar batang (40 N) menghasilkan torsi nol. Latihan: berapa torsi bila gaya ujung menjadi [40, 0]<sup>T</sup> N? (Kunci: 0 Nm, karena seluruh gaya diarahkan lurus ke poros putar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi intuisi klasik <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong>.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke dua dan tiga sendi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan panjang L dengan total magnitudo gaya ||<strong>F</strong>|| tanpa memproyeksikan arah tegak lurus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Dualitas Gaya-Torsi melalui Transpos Jacobian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan rumus tau = J^T F secara rinci pada manipulator planar 2R dan 3R serta menelaah dualitas antara kecepatan dan gaya.</p>

  <details>
  <summary><h3>A. Contoh numerik torsi sendi manipulator 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung torsi sendi tau_1 dan tau_2 pada manipulator planar 2R akibat gaya eksternal tertentu di ujung-efektor (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun J^T untuk lengan 2R</li>
    <li>Evaluasi di sudut siku 90 derajat</li>
    <li>Uji silang manual memakai lengan momen r x F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lengan 2R dengan <strong>J</strong> = [[-1, -1], [1, 0]], transposnya adalah <strong>J<sup>T</sup></strong> = [[-1, 1], [-1, 0]]. Perkalian <strong>J<sup>T</sup>F</strong> langsung memberikan kedua torsi sendi sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji silang hasil matriks dengan rumus mekanika dasar &tau; = r<sub>x</sub>F<sub>y</sub> - r<sub>y</sub>F<sub>x</sub> untuk masing-masing sendi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada posisi (1, 1) (&theta;<sub>1</sub>=0&deg;, &theta;<sub>2</sub>=90&deg;, L<sub>1</sub>=L<sub>2</sub>=1 m), bila robot mendorong gaya <strong>F</strong> = [10, 20]<sup>T</sup> N: &tau;<sub>1</sub> = -1(10) + 1(20) = 10 Nm; &tau;<sub>2</sub> = -1(10) + 0(20) = -10 Nm. Uji silang sendi 1: (1)(20) - (1)(10) = 10 Nm (cocok). Latihan: hitung &tau;<sub>1</sub> dan &tau;<sub>2</sub> bila <strong>F</strong> = [0, 30]<sup>T</sup> N. (Kunci: &tau;<sub>1</sub> = 30 Nm; &tau;<sub>2</sub> = 0 Nm.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan statika lengkap manipulator planar 2R.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh uji untuk elipsoid gaya Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menukar posisi baris dan kolom ketika membentuk <strong>J<sup>T</sup></strong>.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung gaya ujung-efektor dari torsi sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gaya ujung-efektor F = (J^T)^(-1) tau pada manipulator persegi tak singular (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi balik F = J^(-T) * tau</li>
    <li>Menghindari singularitas di mana J^T tak terbalikkan</li>
    <li>Aplikasi estimasi gaya kontak tanpa sensor gaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika torsi motor <strong>&tau;</strong> dapat diukur dari arus listrik motor, gaya kontak ujung-efektor pada robot tak singular dapat ditaksir dengan menyelesaikan sistem <strong>J<sup>T</sup>F</strong> = <strong>&tau;</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem linier untuk <strong>F</strong> hanya bila <strong>J</strong> berada jauh dari singularitas dan gesekan sendi kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh A, jika motor memberi &tau;<sub>1</sub> = 15 Nm dan &tau;<sub>2</sub> = -5 Nm: baris 2 (-F<sub>x</sub> = -5) memberi F<sub>x</sub> = 5 N; baris 1 (-5 + F<sub>y</sub> = 15) memberi F<sub>y</sub> = 20 N. Latihan: mengapa taksiran gaya dari arus motor kurang akurat dibanding sensor gaya di pergelangan? (Kunci: karena adanya gesekan kotak roda gigi dan kelembaman tautan yang ikut menyerap torsi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi gaya ujung-efektor dari pengukuran torsi sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterkaitan statika dengan sensor gaya dan kontrol gaya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran gaya dari arus motor bebas dari rugi-rugi gesekan kotak gigi.</p>
  </details>

  <details>
  <summary><h3>C. Dualitas ruang gerak dan ruang gaya (ruang kolom vs ruang nol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan teorema fundamental dualitas: arah kecepatan yang hilang menjadi arah gaya yang ditahan pasif oleh struktur (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Im(J) tegak lurus terhadap Ker(J^T)</li>
    <li>Arah singular tidak dapat digerakkan tetapi menahan gaya tak hingga</li>
    <li>Im(J^T) tegak lurus terhadap Ker(J)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar linier menjamin dua pasangan subruang saling tegak lurus: ruang kecepatan yang dapat dicapai (<em>Im</em> <strong>J</strong>) selalu tegak lurus terhadap ruang gaya yang ditahan struktur tanpa torsi motor (<em>Ker</em> <strong>J<sup>T</sup></strong>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dualitas ini untuk merancang pose kerja paling hemat energi saat menahan beban berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat lengan manusia menjulur lurus vertikal ke bawah untuk menenteng koper berat, berat koper ditarik sepanjang arah tulang (ruang nol <strong>J<sup>T</sup></strong>) sehingga otot siku nyaris tidak perlu mengeluarkan torsi. Latihan: mengapa posisi itu justru buruk bila ingin mempercepat koper secara vertikal ke atas? (Kunci: karena arah vertikal tersebut berada di luar ruang kecepatan yang mudah dihasilkan siku lurus.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat dualitas geometris kecepatan vs gaya.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melandasi bentuk tegak lurus elipsoid gaya pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arah gerak tercepat sekaligus merupakan arah dorong gaya terkuat.</p>
  </details>

  <details>
  <summary><h3>D. Statika manipulator redundan (3R)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa satu torsi sendi tidak unik untuk menghasilkan satu gaya F yang sama pada robot redundan (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan J^T F = tau memiliki lebih banyak persamaan dari variabel F</li>
    <li>Konsistensi sistem terhadap torsi ruang nol</li>
    <li>Pemilihan torsi ruang nol untuk distribusi beban motor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk robot redundan (n &gt; m), matriks <strong>J<sup>T</sup></strong> berukuran n&times;m memiliki lebih banyak baris daripada kolom. Satu gaya <strong>F</strong> tetap menghasilkan tepat satu vektor torsi <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong>, namun kebalikannya: tidak sembarang vektor <strong>&tau;</strong> berada di ruang statis murni tanpa menggerakkan sendi secara internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengecek keseimbangan murni pada robot redundan, pastikan proyeksi torsi pada ruang nol bernilai nol (atau menggerakkan sendi internal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan planar 3R untuk menahan gaya 2D saja (m=2, n=3), satu gaya target <strong>F</strong> langsung menentukan ketiga torsi sendi secara tunggal melalui <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong>. Latihan: apakah torsi pada robot redundan punya komponen ruang nol ketika hanya diam menahan <strong>F</strong>? (Kunci: tidak, karena <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> selalu tepat berada di ruang kolom <strong>J<sup>T</sup></strong>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perilaku statika manipulator redundan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman redundansi kecepatan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> menjadi tidak unik pada robot redundan (yang tak unik adalah arah kebalikannya).</p>
  </details>

  <details>
  <summary><h3>E. Latihan konversi gaya ke torsi dengan offset alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung torsi sendi tambahan yang muncul saat gaya kontak bekerja pada ujung alat sepanjang p_tool (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen tambahan m = r x F pada flens</li>
    <li>Mengalikan wrench penuh [m; f] dengan J_flens^T</li>
    <li>Bandingkan dengan memakai J_TCP^T langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah gaya <strong>f</strong> yang menekan ujung obeng sejauh <strong>r</strong> dari flens terasa oleh flens sebagai gabungan gaya <strong>f</strong> sekaligus momen <strong>m</strong> = <strong>r</strong> &times; <strong>f</strong>. Hasil torsi sendi identik baik menggunakan wrench flens maupun Jacobian TCP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan momen <strong>r</strong> &times; <strong>f</strong> saat mentransfer gaya kontak dari ujung alat ke flens.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gaya dorong tegak lurus <strong>f</strong> = 20 N bekerja di ujung tuas 0,25 m dari flens, momen pada flens adalah 20 &times; 0,25 = 5 Nm. Latihan: mengapa memakai pahat yang makin panjang memperbesar beban torsi pada motor pergelangan robot? (Kunci: karena lengan momen <strong>r</strong> membesar sehingga momen <strong>r</strong> &times; <strong>f</strong> meningkat sebanding panjang pahat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi offset TCP dari Bab 8 ke statika gaya.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting saat memilih ukuran pahat atau penjepit robot industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memindahkan vektor gaya <strong>f</strong> ke flens dan melupakan momen <strong>r</strong> &times; <strong>f</strong> yang ditimbulkannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Transmisi Gaya, Elipsoid Gaya, dan Kapasitas Aktuator</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan elipsoid manipulability gaya yang saling tegak lurus dengan elipsoid kecepatan serta cara memetakan batas torsi motor ke gaya ujung.</p>

  <details>
  <summary><h3>A. Elipsoid manipulability gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun elipsoid gaya di ruang tugas dari bola satuan torsi sendi menggunakan matriks Jacobian (Lynch & Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bola satuan torsi tau^T tau &lt;= 1</li>
    <li>Persamaan elipsoid gaya F^T (J J^T) F &lt;= 1</li>
    <li>Sumbu utama berbanding terbalik 1 / sigma_i</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika torsi sendi dibatasi oleh bola satuan ||<strong>&tau;</strong>|| &le; 1, gaya ujung-efektor yang dapat ditopang membentuk <em>elipsoid gaya</em>: <strong>F</strong><sup>T</sup>(<strong>JJ<sup>T</sup></strong>)<strong>F</strong> &le; 1. Panjang setengah sumbu utamanya adalah <strong>1 / &sigma;<sub>i</sub></strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah sumbu utama elipsoid gaya selalu sama dengan arah sumbu utama elipsoid kecepatan, tetapi panjangnya saling terbalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lengan 2R dengan &sigma;<sub>max</sub> = 1,618 dan &sigma;<sub>min</sub> = 0,618: arah tercepat (jari-jari kecepatan 1,618) justru menjadi arah terlemah untuk gaya (jari-jari gaya 1/1,618 = 0,618), sedangkan arah terlambat menjadi arah terkuat (1/0,618 = 1,618). Latihan: berapa luas relatif elipsoid gaya terhadap elipsoid kecepatan? (Kunci: kebalikannya, yaitu 1 / w(<strong>q</strong>).)</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat geometris elipsoid gaya dan pembalikannya terhadap kecepatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan Bab 12 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu panjang elipsoid kecepatan juga merupakan sumbu panjang elipsoid gaya.</p>
  </details>

  <details>
  <summary><h3>B. Poligon gaya sejati dari batas torsi persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan antara pendekatan elipsoid gaya dan batas torsi motor nyata yang berbentuk kotak pada setiap aktuator (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala nyata motor independen: -tau_max &lt;= tau_i &lt;= tau_max</li>
    <li>Pemetaan kotak torsi melalui (J^T)^(-1) membentuk politop/poligon</li>
    <li>Mengapa elipsoid bersifat konservatif atau kurang akurat di sudut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas torsi setiap motor pada robot nyata bersifat independen (|&tau;<sub>i</sub>| &le; &tau;<sub>max,i</sub>), sehingga di ruang sendi batasnya berupa persegi panjang (hiper-kubus), bukan bola. Pemetaannya ke ruang gaya membentuk poligon (2D) atau politop (3D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan elipsoid untuk analisis arah kualitatif cepat, dan periksa batas kotak motor satu per satu untuk verifikasi desain akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua motor masing-masing mampu memberi 10 Nm, kombinasi serentak (10, 10) Nm menghasilkan norma &radic;200 &approx; 14,14 Nm (sudut kotak) yang melampaui bola berjari-jari 10 Nm. Latihan: kapan pengecekan batas tiap motor secara eksplisit wajib dilakukan? (Kunci: pada tahap pemilihan akhir ukuran motor dan kotak roda gigi untuk beban tugas puncak.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan analisis elipsoid vs batas motor kotak nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk spesifikasi aktuator industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa norma ||<strong>&tau;</strong>|| tanpa mengecek apakah masing-masing |&tau;<sub>i</sub>| melewati kapasitas motornya.</p>
  </details>

  <details>
  <summary><h3>C. Keuntungan mekanis di dekat singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa konfigurasi dekat singularitas memberikan keuntungan mekanis tinggi untuk menekan atau menahan beban berat (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meniru mekanisme dongkrak atau penjepit toggle</li>
    <li>Penguatan gaya besar sepanjang sumbu pendek kecepatan</li>
    <li>Risiko tidak dapat menggerakkan cepat di arah yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena panjang sumbu gaya adalah 1/&sigma;<sub>min</sub>, saat lengan mendekati lurus penuh (&sigma;<sub>min</sub> kecil), torsi motor yang kecil mampu mengerahkan gaya dorong radial yang sangat besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan pose dekat singularitas hanya untuk aksi jepit/tekan kuasi-statis, bukan gerak cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin pres atau penjepit <em>toggle clamp</em>, sudut hampir lurus dimanfaatkan agar gaya tangan kecil berubah menjadi gaya jepit ribuan Newton. Latihan: mengapa lengan manusia sedikit menekuk (hampir lurus) saat menahan beban dorong berat? (Kunci: untuk memperbesar keuntungan mekanis di sepanjang arah dorong sambil tetap menjaga kontrol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan praktis keuntungan mekanis elipsoid gaya.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sisi positif geometri yang tampak 'buruk' pada analisis kecepatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap konfigurasi dekat singularitas selalu merugikan untuk segala jenis aplikasi robot.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung kapasitas torsi motor dari gaya puncak tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kebutuhan torsi puncak setiap motor agar mampu menahan gaya kerja di seluruh ruang tugas yang direncanakan (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi tau = J^T F pada beberapa pose terburuk (worst-case)</li>
    <li>Tambahkan faktor keamanan (misal 1,5 sampai 2,0)</li>
    <li>Konversi melalui rasio roda gigi N</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memilih motor yang tepat, hitung <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> di seluruh sudut lintasan kerja dengan gaya maksimum <strong>F</strong><sub>max</sub>, ambil nilai maksimum tiap sendi, lalu kalikan dengan faktor keamanan dan bagi rasio reduksi roda gigi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengujian di beberapa titik grid karena pose dengan torsi terbesar sering tidak berada di titik tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil statika menuntut torsi puncak sendi 1 sebesar 40 Nm, dengan faktor keamanan 1,5 dibutuhkan 60 Nm. Bila dipakai roda gigi rasio 50:1 (efisiensi 80%), torsi motor minimum = 60 / (50 &times; 0,8) = 1,5 Nm. Latihan: apakah torsi motor tersebut sudah mencakup beban inersia saat percepatan? (Kunci: belum, torsi inersia dan gravitasi harus ditambahkan lewat analisis dinamika Buku 30.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pemilihan awal motor dari statika Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemodelan torsi dinamik di Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih motor hanya dari torsi statis tanpa faktor keamanan, efisiensi gigi, dan komponen dinamik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung elipsoid gaya 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan panjang sumbu elipsoid kecepatan dan elipsoid gaya pada satu konfigurasi 2R (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan sigma_1 dan sigma_2 dari Bab 12</li>
    <li>Hitung jari-jari gaya 1/sigma_1 dan 1/sigma_2</li>
    <li>Tentukan arah gaya maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghitung kebalikan masing-masing nilai singular, kita langsung memperoleh rasio gaya terkuat terhadap gaya terlemah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek bahwa hasil kali rasio kecepatan dan gaya tepat sama dengan 1 pada masing-masing sumbu utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: sebuah lengan memiliki &sigma;<sub>1</sub> = 2,0 dan &sigma;<sub>2</sub> = 0,5. Hitung jari-jari elipsoid gaya dan nilai bilangan kondisinya. (Kunci: jari-jari gaya = 1/2,0 = 0,5 dan 1/0,5 = 2,0; bilangan kondisi gaya = 2,0/0,5 = 4,0, persis sama dengan bilangan kondisi kecepatan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perhitungan ganda elipsoid kecepatan dan gaya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian transmisi gaya sebelum masuk ke kekakuan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bilangan kondisi elipsoid gaya berbeda dari bilangan kondisi elipsoid kecepatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kekakuan Manipulator dan Kaitan dengan Kontrol Gaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hubungan kekakuan (stiffness) antara ruang sendi dan ruang tugas melalui Jacobian serta pengantar fungsional menuju kontrol gaya.</p>

  <details>
  <summary><h3>A. Matriks kekakuan sendi dan ruang tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks kekakuan ruang tugas K_x = J^(-T) K_q J^(-1) dari hukum Hooke di ruang sendi (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum pegas sendi: tau = K_q * delta q</li>
    <li>Matriks kelenturan (compliance): C_x = J * K_q^(-1) * J^T</li>
    <li>Matriks kekakuan ruang tugas: K_x = J^(-T) * K_q * J^(-1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sendi berperilaku seperti pegas torsional dengan kekakuan <strong>K</strong><sub>q</sub> (misalnya akibat kelenturan roda gigi atau kontrol proporsional P), gaya kecil menghasilkan defleksi &delta;<strong>x</strong> = <strong>C</strong><sub>x</sub><strong>F</strong> dengan matriks kelenturan <strong>C</strong><sub>x</sub> = <strong>J K</strong><sub>q</sub><sup>-1</sup><strong>J<sup>T</sup></strong>. Kebalikannya adalah matriks kekakuan ruang tugas <strong>K</strong><sub>x</sub> = <strong>J<sup>-T</sup>K<sub>q</sub>J<sup>-1</sup></strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus kelenturan <strong>C</strong><sub>x</sub> karena tidak memerlukan invers Jacobian sehingga tetap terdefinisi di titik singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa <strong>C</strong><sub>x</sub> selalu dapat dihitung bahkan saat <strong>J</strong> singular: pada arah singular, defleksi akibat sendi melentur menjadi nol (sangat kaku secara struktur). Latihan: jika kekakuan semua sendi dinaikkan 2 kali lipat, apa yang terjadi pada kekakuan ujung <strong>K</strong><sub>x</sub> dan defleksi &delta;<strong>x</strong>? (Kunci: <strong>K</strong><sub>x</sub> naik 2 kali lipat dan defleksi berkurang separuh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan kekakuan dan kelenturan antar ruang sendi dan ruang tugas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan statika dengan desain robot presisi dan kontrol impedansi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan kekakuan ujung-efektor konstan di seluruh ruang kerja padahal sangat bergantung pada <strong>J(q)</strong>.</p>
  </details>

  <details>
  <summary><h3>B. Contoh defleksi ujung akibat kelenturan sendi 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya lendutan ujung-efektor lengan 2R akibat gaya eksternal pada sendi berperilaku pegas (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk matriks diagonal K_q = diag(k_1, k_2)</li>
    <li>Hitung delta q = K_q^(-1) J^T F</li>
    <li>Hitung delta x = J delta q</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga langkah berurutan <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong> &rarr; &delta;<strong>q</strong> = <strong>K</strong><sub>q</sub><sup>-1</sup><strong>&tau;</strong> &rarr; &delta;<strong>x</strong> = <strong>J</strong>&delta;<strong>q</strong> jauh lebih cepat dihitung daripada membalik matriks <strong>K</strong><sub>x</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ketiga langkah itu secara urut untuk mendapatkan vektor defleksi ujung (&delta;x, &delta;y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari lengan 2R Bab 15 (<strong>J</strong> = [[-1, -1], [1, 0]], <strong>F</strong> = [0, 20]<sup>T</sup> N): &tau; = [20, 0]<sup>T</sup> Nm. Jika k<sub>1</sub> = k<sub>2</sub> = 1000 Nm/rad, maka &delta;<strong>q</strong> = [0,02, 0]<sup>T</sup> rad dan &delta;<strong>x</strong> = <strong>J</strong>&delta;<strong>q</strong> = [-0,02, +0,02]<sup>T</sup> m (2 cm). Latihan: jika hanya k<sub>2</sub> yang dinaikkan menjadi 5000 Nm/rad pada beban tersebut, apakah &delta;<strong>x</strong> berubah? (Kunci: tidak berubah karena &tau;<sub>2</sub> = 0 Nm.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan bertahap lendutan ujung akibat kelenturan sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya kekakuan sendi bahu (k<sub>1</sub>) dibanding sendi ujung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung &delta;<strong>x</strong> tanpa menyadari komponen defleksi silang akibat suku luar diagonal <strong>C</strong><sub>x</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan kekakuan aktif dengan kontrol impedansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fungsional bagaimana hukum kendali tau = J^T (K_p * e_x) menciptakan pegas maya di ujung-efektor (Siciliano et al., 2010, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Error posisi ruang tugas e_x = x_d - x</li>
    <li>Gaya pegas maya F = K_p e_x + K_d e_x_dot</li>
    <li>Konversi torsi via transpos Jacobian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>kontrol impedansi</em>, kita tidak hanya melawan kelenturan fisik, melainkan sengaja memprogram gaya pegas-peredam maya di ruang tugas <strong>F</strong> = <strong>K</strong><sub>p</sub>(<strong>x</strong><sub>d</sub> - <strong>x</strong>) - <strong>K</strong><sub>d</sub><strong>x&#775;</strong> lalu mengirimkannya ke motor lewat <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arah vektor galat (<strong>x</strong><sub>d</sub> - <strong>x</strong>) menuju titik target agar pegas maya bersifat menarik, bukan menolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam perakitan pasak ke lubang (<em>peg-in-hole</em>), memprogram kekakuan kecil ke arah samping (x, y) dan kekakuan tinggi ke arah dorong (z) membuat robot mampu 'mengalah' mengikuti dinding lubang tanpa macet. Latihan: komponen matriks mana yang menerjemahkan gaya pegas maya ruang tugas menjadi torsi motor? (Kunci: transpos Jacobian <strong>J<sup>T</sup></strong>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar fungsional kaitan Jacobian dengan kontrol gaya dan impedansi.</p>

  <h4>Keterkaitan</h4>
  <p>Detail desain stabilitas kontrol gaya berada di buku kontrol gaya/impedansi berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kekakuan sangat tinggi ke segala arah saat melakukan tugas kontak kaku (memicu lonjakan gaya atau getaran).</p>
  </details>

  <details>
  <summary><h3>D. Kontrol gaya aktif dan pembatasan torsi aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsep pembatasan gaya kontak untuk keselamatan robot kolaboratif (cobot) (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi tabrakan dari selisih torsi terukur dan model</li>
    <li>Gaya batas aman ruang tugas diterjemahkan ke tau_max</li>
    <li>Pemantauan kontinu terhadap konfigurasi q</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot kolaboratif yang bekerja berdampingan dengan manusia membatasi gaya kontak maksimum. Melalui hubungan <strong>&tau;</strong> = <strong>J<sup>T</sup>F</strong>, ambang gaya aman dapat diterjemahkan menjadi ambang torsi sendi yang berubah mengikuti posisi lengan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan model statika dengan model gravitasi/dinamika agar torsi beban sendiri tidak disalahartikan sebagai tabrakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah cobot boleh menekan maksimum 50 N pada manusia, batas torsi sendi bahu harus disetel berbeda saat lengan terentang jauh (1 m) dibanding saat lengan terlipat dekat bahu (0,3 m). Latihan: pada pose mana torsi bahu akibat gaya 50 N yang sama lebih besar? (Kunci: saat lengan terentang jauh 1 m.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi keselamatan robot kolaboratif berbasis Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 29 dengan dinamika Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu batas torsi konstan tanpa memperhitungkan panjang lengan efektif.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan peran J dan J^T dalam arsitektur kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ringkasan terpadu seluruh pemakaian J, J^(-1), J^+, dan J^T dalam robotika (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J: kecepatan maju dan elipsoid kecepatan</li>
    <li>J^(-1) / J^+ / DLS: kecepatan balik dan kendali lintasan</li>
    <li>J^T: statika gaya, estimasi torsi, dan kontrol gaya/impedansi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu matriks Jacobian <strong>J(q)</strong> melayani seluruh ekosistem gerak dan interaksi gaya manipulator: <strong>J</strong> untuk maju, invers/DLS untuk balik, <strong>J<sup>T</sup></strong> untuk gaya, SVD untuk kelincahan, dan kombinasi <strong>J<sup>-T</sup>K<sub>q</sub>J<sup>-1</sup></strong> untuk kekakuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tabel ringkas empat baris tersebut sebagai panduan cepat sebelum masuk ke kajian kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsitektur kendali modern selalu memanggil modul Jacobian di tiap siklus kontrol (umumnya 500 Hz hingga 1 kHz) pada konfigurasi <strong>q</strong> terbaru. Latihan: operasi mana yang selalu gagal tepat di singularitas, <strong>J<sup>T</sup>F</strong> atau <strong>J<sup>-1</sup>x&#775;</strong>? (Kunci: <strong>J<sup>-1</sup>x&#775;</strong>, karena invers tidak ada sementara transpos tetap terdefinisi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis arsitektural sebelum kajian kasus penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 18 dan Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembaruan matriks Jacobian di setiap siklus kontrol saat robot bergerak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Jacobian dan Statika Manipulator Planar-Spasial</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu satu kajian kasus terpadu manipulator planar 2R-3R mulai dari penurunan Jacobian, peta singularitas, kelincahan, statika torsi, hingga rekomendasi desain.</p>

  <details>
  <summary><h3>A. Spesifikasi kasus dan penurunan Jacobian lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan spesifikasi mekanik lengan perakit 2R dan menurunkan matriks Jacobian serta transposnya (Craig, 2022, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L_1 = 0,6 m, L_2 = 0,4 m; batas kecepatan dan gaya tugas</li>
    <li>Menulis J(q), det(J), dan J^T(q)</li>
    <li>Verifikasi titik uji theta_1 = 0, theta_2 = 90 derajat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah lengan perakit planar 2R dengan L<sub>1</sub> = 0,6 m dan L<sub>2</sub> = 0,4 m dirancang untuk menyisipkan komponen dengan kecepatan ujung 0,2 m/s dan gaya tekan 25 N pada radius kerja antara 0,5 m hingga 0,8 m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan <strong>J</strong> secara eksak lalu uji pada sudut &theta;<sub>1</sub> = 0&deg;, &theta;<sub>2</sub> = 90&deg; (posisi ujung: x = 0,6 m, y = 0,4 m, radius = 0,721 m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &theta;<sub>1</sub> = 0&deg;, &theta;<sub>2</sub> = 90&deg;: <strong>J</strong> = [[-0,4, -0,4], [0,6, 0]] dan det(<strong>J</strong>) = 0,24 m<sup>2</sup> (= L<sub>1</sub>L<sub>2</sub>sin90&deg;). Uji beda hingga mengonfirmasi keempat elemen tepat. Latihan: berapa radius maksimum dan minimum ruang kerja lengan ini? (Kunci: r<sub>max</sub> = 1,0 m dan r<sub>min</sub> = 0,2 m.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap perumusan dan verifikasi model Jacobian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan torsi tanpa terlebih dahulu memverifikasi tanda dan satuan elemen <strong>J</strong>.</p>
  </details>

  <details>
  <summary><h3>B. Analisis singularitas, manipulability, dan bilangan kondisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai w(q), nilai singular, dan bilangan kondisi kappa di batas dalam, tengah, dan batas luar rentang kerja (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi di r = 0,5 m; r = 0,721 m; dan r = 0,8 m</li>
    <li>Bandingkan indeks Yoshikawa w(q)</li>
    <li>Tandai margin aman terhadap singularitas batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan aturan kosinus, cos&theta;<sub>2</sub> = (r<sup>2</sup> - L<sub>1</sub><sup>2</sup> - L<sub>2</sub><sup>2</sup>) / (2L<sub>1</sub>L<sub>2</sub>) = (r<sup>2</sup> - 0,52) / 0,48. Dari sana nilai sin&theta;<sub>2</sub> dan w = 0,24|sin&theta;<sub>2</sub>| langsung diperoleh untuk setiap radius.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga titik radius kerja untuk memastikan tidak ada titik yang jatuh terlalu dekat ke singularitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 0,5 m: cos&theta;<sub>2</sub> = -0,5625, sin&theta;<sub>2</sub> = 0,827, w = 0,198 m<sup>2</sup>. Untuk r = 0,721 m: cos&theta;<sub>2</sub> = 0, sin&theta;<sub>2</sub> = 1,0, w = 0,240 m<sup>2</sup> (terbaik). Untuk r = 0,8 m: cos&theta;<sub>2</sub> = +0,25, sin&theta;<sub>2</sub> = 0,968, w = 0,232 m<sup>2</sup>. Seluruh zona kerja [0,5; 0,8] m berada jauh dari singularitas. Latihan: apakah r = 0,98 m masih layak dimasukkan ke zona kerja presisi? (Kunci: tidak, karena cos&theta;<sub>2</sub> &approx; 0,917 sehingga sin&theta;<sub>2</sub> turun drastis menjadi 0,40.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kualitas kelincahan seluruh zona kerja kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10, Bab 12, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai zona kerja hanya dari satu titik tengah tanpa memeriksa tepi dalam dan tepi luar.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan kecepatan sendi dan torsi puncak aktuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan kecepatan sendi maksimum dan torsi statis puncak akibat gaya kerja 25 N pada pose acuan (Lynch &amp; Park, 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kecepatan v = [0, 0,2] m/s dan v = [0,2, 0] m/s</li>
    <li>Uji gaya F = 25 N ke arah paling berat</li>
    <li>Cek kekekalan daya P = tau^T q_dot = F^T v</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari <strong>J</strong> = [[-0,4, -0,4], [0,6, 0]], diperoleh <strong>J<sup>T</sup></strong> = [[-0,4, 0,6], [-0,4, 0]]. Bila gaya tekan penuh 25 N bekerja ke arah +y (<strong>F</strong> = [0, 25]<sup>T</sup> N), maka &tau;<sub>1</sub> = 15 Nm dan &tau;<sub>2</sub> = 0 Nm. Bila 25 N bekerja ke arah -x (<strong>F</strong> = [-25, 0]<sup>T</sup> N), maka &tau;<sub>1</sub> = 10 Nm dan &tau;<sub>2</sub> = 10 Nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pula kecepatan: untuk <strong>v</strong> = [0, 0,2]<sup>T</sup> m/s, &theta;&#775;<sub>1</sub> = 0,333 rad/s dan &theta;&#775;<sub>2</sub> = -0,333 rad/s. Cek daya untuk <strong>F</strong> = [0, 25]: P<sub>sendi</sub> = 15(0,333) + 0 = 5,0 Watt; P<sub>ujung</sub> = 25(0,2) = 5,0 Watt (cocok!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seluruh arah gaya 25 N dimungkinkan, batas torsi terburuk sendi 1 terjadi bila <strong>F</strong> sejajar arah vektor baris 1 <strong>J<sup>T</sup></strong> yaitu [-0,4, 0,6] (norma = 0,721 m), memberi |&tau;<sub>1,max</sub>| = 25 &times; 0,721 = 18,03 Nm. Latihan: berapa torsi maksimum sendi 2 untuk gaya 25 N dari segala arah? (Kunci: 25 &times; L<sub>2</sub> = 25 &times; 0,4 = 10,0 Nm.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kebutuhan aktuator dan audit daya terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9, Bab 14, Bab 15, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu arah gaya horizontal tanpa memeriksa arah terburuk norm(baris <strong>J<sup>T</sup></strong>) &times; ||<strong>F</strong>||.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi defleksi kelenturan dan rekomendasi desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lendutan ujung akibat kelenturan sendi dan menyusun rekomendasi spesifikasi mekanik akhir (Siciliano et al., 2010, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi lendutan bila k_1 = 4000 dan k_2 = 2000 Nm/rad</li>
    <li>Bandingkan dengan toleransi posisi perakitan 5 mm</li>
    <li>Saran faktor keamanan torsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gaya 25 N searah -x (&tau;<sub>1</sub> = 10 Nm, &tau;<sub>2</sub> = 10 Nm): &delta;&theta;<sub>1</sub> = 10/4000 = 0,0025 rad, &delta;&theta;<sub>2</sub> = 10/2000 = 0,0050 rad. Defleksi ujung &delta;<strong>x</strong> = <strong>J</strong>&delta;<strong>q</strong> = [-0,4(0,0075), 0,6(0,0025)]<sup>T</sup> = [-0,0030, +0,0015]<sup>T</sup> m. Besar defleksi total = &radic;(3<sup>2</sup> + 1,5<sup>2</sup>) = 3,35 mm (aman di bawah 5 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rekomendasi akhir berupa angka kebutuhan torsi (dengan faktor keamanan 1,5) dan kekakuan minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi desain: pilih aktuator sendi 1 berkapasitas torsi statis &ge; 27 Nm (18,03 &times; 1,5) dan kekakuan &ge; 4000 Nm/rad; sendi 2 berkapasitas &ge; 15 Nm (10,0 &times; 1,5) dan kekakuan &ge; 2000 Nm/rad. Latihan: mengapa kedua rekomendasi torsi ini masih perlu ditinjau ulang pada Buku 30? (Kunci: karena belum memasukkan torsi gravitasi tautan dan torsi inersia percepatan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kekakuan dan penentuan spesifikasi awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 17 pada keputusan desain nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lendutan gabungan &delta;x dan &delta;y saat membandingkan dengan toleransi perakitan.</p>
  </details>

  <details>
  <summary><h3>E. Transisi menuju dinamika robot (Buku 30)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan batasan model statika-Jacobian dan menguraikan informasi tambahan yang dibutuhkan pada dinamika robot Buku 30 (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta penguasaan Buku 29: J, J^(-1)/DLS, J^T, kelincahan, kekakuan</li>
    <li>Keterbatasan: belum memuat massa, inersia, Coriolis, gravitasi, gesekan</li>
    <li>Persamaan tujuan Buku 30: M(q)q_ddot + C(q,q_dot)q_dot + G(q) = tau</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 29 telah membekali kemampuan memetakan kecepatan, mendeteksi dan meredam singularitas, mengukur kelincahan, serta menghitung torsi akibat gaya kontak statis. Untuk gerak cepat berakselerasi tinggi, torsi aktuator harus ditambah komponen dinamika: inersia, Coriolis/sentrifugal, gravitasi, dan gesekan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh keluaran statika dari Buku 29 sebagai komponen <strong>J<sup>T</sup>F</strong> yang akan masuk ke sisi kanan persamaan dinamika lengkap di Buku 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam buku berikutnya (Buku 30), persamaan gerak lengkap menjadi M(<strong>q</strong>)<strong>q&#776;</strong> + C(<strong>q</strong>,<strong>q&#775;</strong>)<strong>q&#775;</strong> + G(<strong>q</strong>) = <strong>&tau;</strong> - <strong>J<sup>T</sup>F</strong>. Latihan: bila robot bergerak diam tanpa gaya kontak luar (<strong>q&#775;</strong> = <strong>0</strong>, <strong>q&#776;</strong> = <strong>0</strong>, <strong>F</strong> = <strong>0</strong>), suku apa saja yang tersisa pada persamaan dinamika? (Kunci: hanya suku torsi gravitasi G(<strong>q</strong>) = <strong>&tau;</strong>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup sintesis Buku 29 dan jembatan menuju Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga alur estafet bersih antar buku cabang Robotika.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hasil statika murni untuk merancang motor robot berkecepatan tinggi tanpa analisis dinamika.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Craig, J. J. (2022). <em>Introduction to Robotics: Mechanics and Control</em> (ed. ke-4, Global Edition). Pearson Education. <a href="https://www.pearson.com/en-gb/subject-catalog/p/Craig-Introduction-to-Robotics-Global-Edition-4th-Edition/P200000003994/9781292765846">https://www.pearson.com/en-gb/subject-catalog/p/Craig-Introduction-to-Robotics-Global-Edition-4th-Edition/P200000003994/9781292765846</a></li>
  <li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em>. Cambridge University Press. <a href="https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6">https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6</a></li>
  <li>Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2010). <em>Robotics: Modelling, Planning and Control</em>. Springer. <a href="https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC">https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC</a></li>
</ul>
