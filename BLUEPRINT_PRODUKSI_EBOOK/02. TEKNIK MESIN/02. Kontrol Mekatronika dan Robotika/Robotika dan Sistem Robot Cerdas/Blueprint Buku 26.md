<h1>Sendi, Derajat Kebebasan, dan Konfigurasi Robot</h1>
<h2>Daftar Bab Buku 26</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas jenis sendi (revolute, prismatic, cylindrical, spherical, helical, planar), derajat kebebasan (DOF) dan rumus mobilitas Grübler-Kutzbach, ruang kerja (reachable vs dexterous workspace), konfigurasi manipulator (Cartesian/gantry, SCARA, articulated 6R, polar/spherical, cylindrical, Delta/paralel), pemetaan konfigurasi terhadap aplikasi industri, akurasi versus repetabilitas (backlash, compliance, galat termal), perbandingan struktur seri versus paralel, pengantar sistem koordinat dan TCP, serta tata letak dan keselamatan sel robot (ISO 10218-1/2:2025). TIDAK membahas perhitungan kinematika matriks (milik Buku 27-28), tidak membahas desain mekanis joint dan transmisi detail (milik rumpun Elemen Mesin), dan tidak membahas aktuator serta drive detail (milik rumpun Sensor dan Aktuator).</p>
<h2>Daftar Rujukan Utama</h2>
<ol>
  <li><strong>Craig (2018):</strong> Craig, J. J. (2018). <em>Introduction to Robotics: Mechanics and Control</em> (ed. ke-4). Pearson Education. ISBN 978-0-13-348979-8. <a href="https://books.google.com/books/about/Introduction_to_Robotics.html?id=JblZuwAACAAJ">Google Books</a>.</li>
  <li><strong>Siciliano et al. (2010):</strong> Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2010). <em>Robotics: Modelling, Planning and Control</em>. Springer. ISBN 978-1-84628-641-4. <a href="https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC">Google Books</a>.</li>
  <li><strong>Groover (2019):</strong> Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (ed. ke-5). Pearson Education. ISBN 978-0-13-460546-3. <a href="https://books.google.co.id/books?id=utzSswEACAAJ">Google Books</a>.</li>
  <li><strong>ISO 10218:2025:</strong> International Organization for Standardization. (2025). <em>ISO 10218-1:2025 &amp; ISO 10218-2:2025: Robotics - Safety requirements</em>. ISO. <a href="https://se-fa.mitsubishielectric.com/fa/se_en/news/blog/avoid-getting-into-trouble-with-safety">Ringkasan ISO 10218:2025</a>.</li>
</ol>
<h2>Ikhtisar Bab</h2>
<ul>
  <li>Bab 1: Orientasi Morfologi Robot dan Batas Cakupan (6 subbab)</li>
  <li>Bab 2: Jenis Sendi Robot (Lower Pairs dan Pasangan Kinematik) (5 subbab)</li>
  <li>Bab 3: Derajat Kebebasan (DOF) dan Rumus Mobilitas (5 subbab)</li>
  <li>Bab 4: Ruang Kerja (Workspace): Reachable versus Dexterous (5 subbab)</li>
  <li>Bab 5: Konfigurasi Cartesian dan Gantry (PPP) (5 subbab)</li>
  <li>Bab 6: Konfigurasi SCARA (RRP + R) (5 subbab)</li>
  <li>Bab 7: Konfigurasi Articulated / Antropomorfik (6R) (5 subbab)</li>
  <li>Bab 8: Konfigurasi Polar/Spherical (RRP) dan Cylindrical (RPP) (5 subbab)</li>
  <li>Bab 9: Konfigurasi Delta dan Manipulator Paralel (5 subbab)</li>
  <li>Bab 10: Pemetaan Konfigurasi Robot terhadap Aplikasi Industri (5 subbab)</li>
  <li>Bab 11: Akurasi versus Repetabilitas, Backlash, dan Compliance (5 subbab)</li>
  <li>Bab 12: Struktur Rantai Seri versus Paralel (5 subbab)</li>
  <li>Bab 13: Pengantar Sistem Koordinat dan Orientasi End-Effector (5 subbab)</li>
  <li>Bab 14: Tata Letak Sel Robot dan Pertimbangan Keselamatan (5 subbab)</li>
  <li>Bab 15: Katalog Kesalahan Pemilihan Konfigurasi dan Mekanis (5 subbab)</li>
  <li>Bab 16: Studi Kasus Terpadu: Pemilihan Konfigurasi Sel (Kasus 1-3) (5 subbab)</li>
  <li>Bab 17: Studi Kasus Terpadu: Beban Berat, Presisi, dan Akurasi (Kasus 4-5) (5 subbab)</li>
  <li>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 27 (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Orientasi Morfologi Robot dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membaca anatomi mekanis manipulator industri dari tautan (link) dan sendi (joint) menuju klasifikasi konfigurasi, ruang kerja, serta posisi buku ini sebelum perhitungan kinematika pada Buku 27.</p>

  <details>
  <summary><h3>A. Anatomi dasar manipulator: link, joint, base, dan end-effector</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anatomi dasar manipulator: link, joint, base, dan end-effector dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen struktural utama sebuah lengan robot dari pangkal hingga alat ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Base sebagai rangka referensi tetap</li>
    <li>Link sebagai benda kaku penghubung antar-sendi</li>
    <li>Joint sebagai pasangan kinematik pembatas gerak relatif</li>
    <li>End-effector (EOAT) sebagai pemegang alat atau benda kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator adalah rantai mekanis yang tersusun atas sejumlah tautan kaku (link) yang dihubungkan oleh sendi (joint) berderajat kebebasan terbatas (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri rantai dari base (link 0) -> joint 1 -> link 1 -> ... -> joint n -> flange/TCP (Tool Center Point).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manipulator artikulasi 6 sumbu memiliki 7 link (link 0 sebagai base tetap + 6 link bergerak) dan 6 sendi aktif. Latihan: berapa jumlah link pada rantai terbuka 4 sendi termasuk base tetap? Jawaban: 5 link.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan matriks transformasi homogen (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan jenis sendi pada Bab 1.B. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung flange/wrist dan base sebagai bagian yang terpisah tanpa kejelasan nomor link 0.</p>
  </details>

  <details>
  <summary><h3>B. Konsep umum derajat kebebasan (DOF) dalam ruang 3D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konsep umum derajat kebebasan (dof) dalam ruang 3d dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan enam gerakan bebas benda kaku di ruang tiga dimensi (3 translasi, 3 rotasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga translasi independen: sumbu X, Y, Z</li>
    <li>Tiga rotasi independen: roll, pitch, yaw</li>
    <li>Hubungan jumlah DOF terhadap kemampuan memposisikan dan mengorientasikan TCP</li>
    <li>Perbedaan manipulator kurang-aktuasi (underactuated) vs redundan (>6 DOF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah benda kaku bebas di ruang 3D memiliki tepat 6 DOF (3 posisi + 3 orientasi). Untuk mencapai pose penuh sembarang di dalam ruang kerja, manipulator memerlukan minimal 6 DOF (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah tugas membutuhkan posisi saja (mis. pick-and-place 3-4 DOF) atau posisi + orientasi penuh (mis. pengelasan/pengecatan 6 DOF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot palletizing 4 DOF menjaga TCP selalu menghadap ke bawah sehingga cukup 3 translasi + 1 rotasi Z (yaw). Latihan: berapa DOF minimum untuk menempatkan ujung obeng pada posisi dan sudut sembarang di ruang 3D? Jawaban: 6 DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kinematika posisi (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rumus Kutzbach-Grübler pada Bab 3. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira robot 4 DOF sanggup memiringkan benda kerja ke sudut bebas dalam ruang 3D.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan struktur lengan (arm) dan pergelangan (wrist)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada hubungan struktur lengan (arm) dan pergelangan (wrist) dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fungsi sendi pangkal untuk jangkauan posisi dan sendi ujung untuk orientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sumbu utama (major axes) sebagai pembentuk ruang kerja</li>
    <li>Tiga sumbu pergelangan (minor axes) sebagai pengatur orientasi</li>
    <li>Konsep spherical wrist (tiga sumbu berpotongan di satu titik)</li>
    <li>Dampak decoupling terhadap penyederhanaan kinematika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada manipulator 6R standar, 3 sendi pertama menentukan posisi titik pusat pergelangan, sedangkan 3 sendi pergelangan menentukan orientasi end-effector (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan evaluasi beban dan kecepatan: periksa torsi puncak pada sendi pangkal dan kecepatan sudut pada sendi pergelangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sendi 1-3 menggerakkan massa lengan total 120 kg, sedangkan sendi 4-6 hanya memutar EOAT dan beban 10 kg. Latihan: sebutkan manfaat spherical wrist pada kontrol robot. Jawaban: memisahkan solusi posisi dan orientasi (kinematic decoupling).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi inverse kinematics tertutup (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengenalan konfigurasi di Bab 5-9. Rujukan: Craig (2018), Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan motor berat langsung di ujung pergelangan tanpa alasan dinamika.</p>
  </details>

  <details>
  <summary><h3>D. Indikator kinerja dasar manipulator industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada indikator kinerja dasar manipulator industri dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca spesifikasi kunci lembar data robot: payload, reach, kecepatan, akurasi, dan repetabilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Payload maksimum dan jarak pusat massa (CoG offset)</li>
    <li>Jangkauan (reach) horizontal dan vertikal</li>
    <li>Perbedaan akurasi (accuracy) dan repetabilitas (repeatability)</li>
    <li>Siklus kerja dan kelas proteksi IP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payload adalah massa maksimum yang boleh diangkat flange termasuk massa EOAT pada batas jarak pusat gravitasi yang diizinkan pabrikan (Groover, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung payload efektif: <code>Payload_benda = Payload_rated - Massa_EOAT</code>. Periksa juga batas torsi momen inersia bila benda panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot ber-payload 20 kg dipasangi gripper seberat 4,5 kg, maka massa benda maksimum tinggal 15,5 kg. Latihan: jika robot 12 kg memakai vakum gripper 2 kg, berapa sisa payload untuk produk? Jawaban: 10 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis akurasi vs repetabilitas rinci ada di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemetaan aplikasi Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan berat gripper saat memilih kapasitas payload robot.</p>
  </details>

  <details>
  <summary><h3>E. Demarkasi Buku 26 terhadap Buku 27, 28, dan rumpun lain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada demarkasi buku 26 terhadap buku 27, 28, dan rumpun lain dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan pembagian materi antar-buku dalam seri robotika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 26: jenis sendi, DOF, workspace, konfigurasi, akurasi/repetabilitas</li>
    <li>Buku 27: matriks rotasi, transformasi homogen 4x4, Denavit-Hartenberg, forward kinematics</li>
    <li>Buku 28: inverse kinematics</li>
    <li>Rumpun Elemen Mesin &amp; Sensor/Aktuator: desain bantalan, roda gigi, motor servo</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 26 membangun intuisi geometris dan pemilihan morfologi sebelum pembaca memasuki bahasa aljabar matriks pada Buku 27.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan belajar: Buku 26 (bentuk fisik &amp; DOF) -> Buku 27 (transformasi &amp; DH) -> Buku 28 (inverse kinematics).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan mengapa robot SCARA cocok untuk perakitan vertikal dijawab di Buku 26, sedangkan penurunan matriks DH-nya dijawab di Buku 27. Latihan: ke buku mana kajian inverse kinematics dirujuk? Jawaban: Buku 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan matriks rotasi atau kode MATLAB/Python DH.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi cakupan seluruh Bab 2-18. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan aljabar matriks DH panjang lebar di buku pengantar morfologi.</p>
  </details>

  <details>
  <summary><h3>F. Keselamatan dasar sel robot menurut ISO 10218:2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keselamatan dasar sel robot menurut iso 10218:2025 dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal pembaruan persyaratan keselamatan utama pada sel robot industri modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan area kerja, pagar pengaman, dan zona kolaboratif</li>
    <li>Fungsi wajib: Emergency Stop, monitored standstill, pembatasan kecepatan</li>
    <li>Pertimbangan payload, TCP, dan risiko keamanan siber OT</li>
    <li>Tanggung jawab integrator atas seluruh sel dan EOAT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 10218-1:2025 dan ISO 10218-2:2025 menetapkan syarat keselamatan desain robot serta integrasi sel, termasuk penilaian risiko fisik dan siber (ISO 10218:2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiga zona pada tata letak sel: ruang jangkauan maksimum (maximum space), ruang kerja terbatasi (restricted space), dan ruang operasi (operating space).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot industri 6R kecepatan tinggi dipagari interlock pintu sehingga ketika pintu terbuka, fungsi monitored standstill/stop aktif. Latihan: apa bedanya fokus ISO 10218-1 dan ISO 10218-2? Jawaban: bagian 1 untuk pembuat robot, bagian 2 untuk integrator sistem dan sel aplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan PL/SIL keselamatan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar keselamatan bagi seluruh studi kasus Bab 16-17. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap robot berlabel 'kolaboratif' otomatis aman tanpa menilai bahaya alat ujung tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Jenis Sendi Robot (Lower Pairs dan Pasangan Kinematik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan sendi robot berdasarkan jenis gerak relatif, derajat kebebasan lokal, serta ciri kekuatan dan presisi masing-masing.</p>

  <details>
  <summary><h3>A. Sendi revolute (R) / putar satu sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada sendi revolute (r) / putar satu sumbu dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis karakteristik gerak sudut, torsi, dan peran dominan sendi revolute di manipulator industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu DOF rotasi terhadap sumbu tetap (q = θ)</li>
    <li>Kemampuan menghasilkan jangkauan melingkar kompak</li>
    <li>Beban torsi statis akibat lengan tuas gravitasi</li>
    <li>Penggunaan bantalan dan peredam rasio tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sendi revolute (R) hanya mengizinkan 1 rotasi murni relatif antara dua tautan kaku, dengan batas gerak sudut <code>[θ_min, θ_max]</code> (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung torsi statis gravitasi di pangkal lengan mendatar: $\tau = m \cdot g \cdot r$, dengan $g = 9,81\text{ m/s}^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 10 kg di ujung lengan horizontal 0,8 m menimbulkan torsi statis $\tau = 10 \times 9,81 \times 0,8 = 78,48$ Nm. Latihan: hitung torsi jika massa 5 kg berada pada jarak 1,2 m. Jawaban: 58,86 Nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ketahanan fatik roda gigi (milik Elemen Mesin).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi konfigurasi SCARA dan articulated 6R. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir torsi motor hanya dari berat beban tanpa menghitung panjang lengan tuas.</p>
  </details>

  <details>
  <summary><h3>B. Sendi prismatic (P) / geser linier satu sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada sendi prismatic (p) / geser linier satu sumbu dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami keunggulan kekakuan linier dan kesederhanaan kontrol posisi pada sendi prismatik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu DOF translasi lurus (q = d)</li>
    <li>Konstanta inersia dan lengan tuas gravitasi yang relatif seragam</li>
    <li>Keterbatasan panjang langkah fisik terhadap ukuran rangka</li>
    <li>Aplikasi pada gantry/Cartesian dan sumbu vertikal SCARA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sendi prismatic (P) mengizinkan 1 translasi lurus murni sepanjang sumbu geser dengan rentang <code>[d_min, d_max]</code> (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gaya dorong aksial percepatan: $F = m \cdot (a + g)$ untuk gerak vertikal ke atas, atau $F = m \cdot a$ untuk horizontal (mengabaikan gesek).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beban vertikal 15 kg dipercepat ke atas $2\text{ m/s}^2$ membutuhkan gaya $15 \times (2 + 9,81) = 177,15$ N. Latihan: hitung gaya horizontal untuk massa 20 kg pada percepatan $3\text{ m/s}^2$ tanpa gesek. Jawaban: 60 N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain ulir bola (ball screw) atau sabuk penggerak.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan Bab 5 (Cartesian) dan Bab 6 (SCARA). Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi gravitasi $g$ saat menghitung gaya angkat sumbu vertikal P.</p>
  </details>

  <details>
  <summary><h3>C. Sendi cylindrical (C) dan spherical (S)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada sendi cylindrical (c) dan spherical (s) dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal pasangan kinematik multi-DOF dan mengapa robot industri jarang menggerakkannya sebagai satu sendi aktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi cylindrical (C): 2 DOF (1 rotasi + 1 translasi sesumbu)</li>
    <li>Sendi spherical (S / ball joint): 3 DOF rotasi berpusat satu titik</li>
    <li>Komposisi ekuivalen: C = R + P, S = 3R berpotongan</li>
    <li>Penerapan sendi S pasif pada robot paralel Delta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sendi silindris memiliki 2 DOF ($q = [\theta, d]$), sedangkan sendi bola memiliki 3 DOF rotasi yang secara industri biasanya direalisasikan memakai tiga sendi revolute bersumbu berpotongan (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memodelkan sendi multi-DOF dalam analisis mobilitas, pisahkan jumlah DOF terkendali ($f_i$) untuk setiap sendi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada robot Delta, sambungan batang karbon memakai ball joint (S, 3 DOF pasif) karena motor penggerak berada di rangka atas tetap. Latihan: berapa DOF sendi cylindrical? Jawaban: 2 DOF (1 rotasi + 1 translasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keausan tribologi ball joint.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke analisis robot paralel Bab 9 &amp; 12. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu sendi bola selalu mudah dipasangi satu motor langsung.</p>
  </details>

  <details>
  <summary><h3>D. Sendi helical (screw) dan planar sebagai perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada sendi helical (screw) dan planar sebagai perbandingan dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi pemahaman enam lower pairs kinematika klasik pada mekanisme robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi helical (H): 1 DOF (rotasi dan translasi terikat oleh pitch ulir)</li>
    <li>Sendi planar (E): 3 DOF (2 translasi + 1 rotasi dalam satu bidang)</li>
    <li>Hubungan perpindahan aksial $d = p \cdot \theta / (2\pi)$</li>
    <li>Penerapan ulir sebagai mekanisme konversi gerak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sendi heliks mengikat gerak rotasi dan translasi melalui satu konstanta pitch $p$ sehingga hanya memiliki 1 DOF independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung langkah linier per putaran sudut: untuk sudut $\theta$ dalam derajat, $d = p \cdot (\theta / 360^\circ)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mekanisme ulir ber-pitch 5 mm/putaran diputar 3 putaran penuh menghasilkan translasi 15 mm. Latihan: berapa translasi jika ulir pitch 10 mm diputar $180^\circ$? Jawaban: 5 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi ulir daya atau sudut gesek ulir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi sendi di Bab 2.A-C. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sendi helical sebagai 2 DOF padahal gerak putar dan gesernya saling terkunci.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tabel sendi aktif vs sendi pasif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan tabel sendi aktif vs sendi pasif dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sendi yang digerakkan aktuator dari sendi bebas penyeimbang pada mekanisme tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi aktif (actuated) yang menentukan koordinat kendali</li>
    <li>Sendi pasif (unactuated) yang mengikuti geometri rangka tertutup</li>
    <li>Keuntungan inersia rendah bila motor dipusatkan di base</li>
    <li>Contoh pada mekanisme paralel empat-batang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada robot seri, semua sendi umumnya aktif; pada robot paralel, sebagian sendi bersifat pasif untuk menyalurkan gaya tanpa menambah beban motor di lengan bergerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap sendi dalam diagram skematik, beri label tipe (R/P/C/S), jumlah DOF lokal ($f_i$), dan status (aktif/pasif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mekanisme Delta 3 DOF memiliki 3 sendi R aktif di pangkal dan sejumlah sendi universal/ball pasif di lengan paralel. Latihan: mengapa sendi pasif penting pada robot paralel cepat? Jawaban: mengurangi massa bergerak sehingga akselerasi jauh lebih tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis gaya reaksi internal sendi pasif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis mobilitas Kutzbach-Grübler pada Bab 3. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang label aktuator pada seluruh sendi ball joint pasif saat menghitung jumlah motor robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Derajat Kebebasan (DOF) dan Rumus Mobilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan metode sistematis menghitung derajat kebebasan mekanisme planar dan spasial menggunakan kriteria Grübler-Kutzbach beserta pengecualian geometrisnya.</p>

  <details>
  <summary><h3>A. Kriteria Grübler-Kutzbach untuk mekanisme planar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kriteria grübler-kutzbach untuk mekanisme planar dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung mobilitas mekanisme bidang datar dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda kaku planar memiliki 3 DOF dasar</li>
    <li>Rumus $M = 3(n - 1) - 2j_1 - j_2$</li>
    <li>Definisi $n$ (jumlah link termasuk ground), $j_1$ (sendi 1-DOF), $j_2$ (sendi 2-DOF)</li>
    <li>Verifikasi dengan mekanisme 4-batang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak planar ($\lambda = 3$), setiap sendi 1-DOF membatasi 2 DOF gerak relatif antara tautan yang terhubung (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung semua link termasuk base tetap ($n$). 2) Hitung sendi 1-DOF ($j_1$) dan 2-DOF ($j_2$). 3) Masukkan ke rumus $M = 3(n - 1) - 2j_1 - j_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mekanisme 4-batang planar memiliki $n=4$, $j_1=4$, $j_2=0 \Rightarrow M = 3(3) - 2(4) = 1$ DOF. Latihan: hitung $M$ untuk rantai terbuka planar 3 sendi R ($n=4, j_1=3$). Jawaban: $3(3) - 2(3) = 3$ DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis panjang batang Grashof.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat menuju versi spasial di Bab 3.B. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan base/ground tetap sebagai link ke-1 dalam hitungan $n$.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria Kutzbach untuk mekanisme spasial (3D)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kriteria kutzbach untuk mekanisme spasial (3d) dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung mobilitas manipulator ruang menggunakan bentuk umum 6 DOF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda kaku spasial memiliki 6 DOF dasar</li>
    <li>Rumus umum $M = 6(n - 1 - j) + \sum_{i=1}^{j} f_i$</li>
    <li>Penerapan pada rantai terbuka seri</li>
    <li>Pemeriksaan kesesuaian terhadap jumlah motor aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mekanisme spasial ($\lambda = 6$), mobilitas dihitung dengan mengurangi kendala setiap sendi dari total kebebasan $6(n-1)$ tautan bergerak (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua sendi dan nilai $f_i$ (R/P=1, C/U=2, S=3), jumlahkan $j$ dan $\sum f_i$, lalu hitung $M$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengan 6R seri memiliki $n=7, j=6, \sum f_i = 6 \Rightarrow M = 6(7 - 1 - 6) + 6 = 6$ DOF. Latihan: hitung $M$ untuk rantai terbuka RRPR ($n=5, j=4, \sum f_i = 4$). Jawaban: $6(0) + 4 = 4$ DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengecualian kendala redundan secara grup Lie.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara analitis derajat kebebasan Bab 5-9. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus planar ($\lambda=3$) untuk robot artikulasi yang bergerak dalam 3D.</p>
  </details>

  <details>
  <summary><h3>C. Pengecualian rumus mobilitas: kendala redundan dan DOF lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengecualian rumus mobilitas: kendala redundan dan dof lokal dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kapan rumus Kutzbach memberi angka salah akibat simetri geometris atau sumbu sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: mekanisme Sarrus dan paralel empat-batang spasial</li>
    <li>Fenomena DOF pasif/lokal (putaran bebas batang ber-ball joint di kedua ujung)</li>
    <li>Peran inspeksi geometris selain rumus aljabar</li>
    <li>Kasus lengan robot Delta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Kutzbach tidak memperhitungkan ketergantungan geometris khusus (seperti sumbu sejajar presisi), sehingga hasilnya kadang lebih kecil atau lebih besar dari gerak nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesudah menghitung $M$, selalu cek secara visual apakah ada batang yang bisa berputar sendiri tanpa menggerakkan TCP (spin pasif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah batang penghubung dengan ball joint (S) di kedua ujung memiliki 1 rotasi spin lokal terhadap sumbunya sendiri yang tidak memengaruhi posisi ujung. Latihan: apakah rumus Kutzbach selalu benar untuk semua robot paralel? Jawaban: tidak, bila terdapat kendala geometris simetris/redundan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori screw algebra lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah hitung pada robot paralel Bab 9. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai hasil $M = 0$ dari rumus secara membabi buta pada mekanisme sejajar.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan rantai kinematik terbuka vs tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan rantai kinematik terbuka vs tertutup dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sifat mobilitas dan distribusi beban antara struktur seri dan paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai terbuka: tiap link hanya terhubung ke dua tetangga (ujung bebas)</li>
    <li>Rantai tertutup: terdapat minimal satu loop tertutup kembali ke base</li>
    <li>Efek loop tertutup pada kekakuan dan ukuran ruang kerja</li>
    <li>Pengantar jumlah motor yang dibutuhkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai terbuka seri, jumlah DOF sama persis dengan jumlah sendi tunggalnya ($M = \sum f_i$); pada rantai tertutup, loop mengurangi mobilitas namun meningkatkan kekakuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi keberadaan loop tertutup pada diagram skematik sebelum menerapkan rumus mobilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manipulator 6R adalah rantai terbuka (6 DOF = 6 motor), sedangkan Stewart platform 6 DOF menggunakan 6 loop kaki tertutup dengan 6 aktuator linier. Latihan: mana yang lebih kaku terhadap gaya eksternal? Jawaban: rantai tertutup (paralel).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan rinci seri vs paralel dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2.E menuju Bab 12. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah sendi total dengan DOF akhir pada robot ber-loop tertutup.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat menghitung DOF dari sketsa konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan cepat menghitung dof dari sketsa konfigurasi dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih identifikasi cepat tipe sendi, jumlah link, dan DOF dari simbol kinematik standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol R (silinder putar), P (prisma geser), dan S (bola)</li>
    <li>Membaca kode konfigurasi seperti RRR, RPP, RRP, RRPR</li>
    <li>Verifikasi kecocokan DOF dengan jenis tugas industri</li>
    <li>Latihan mandiri berjawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi robot ditulis berurutan dari sendi pertama di base menuju ujung lengan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah huruf untuk rantai seri sederhana: mis. `RRP` (polar/spherical) memiliki 3 sendi utama (2 R + 1 P = 3 DOF posisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot SCARA disebut `RRP` (dengan sumbu sejajar vertikal) plus 1 sendi R pergelangan menjadi `RRPR` (4 DOF). Latihan: sebutkan kode 3 sendi utama untuk robot Cartesian. Jawaban: `PPP`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks transformasi tiap kode (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 4 (ruang kerja). Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan huruf kode konfigurasi dari ujung ke pangkal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang Kerja (Workspace): Reachable versus Dexterous</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mendefinisikan, menghitung, dan membedakan ruang kerja tercapai (reachable workspace) dan ruang kerja cekatan (dexterous workspace).</p>

  <details>
  <summary><h3>A. Definisi reachable workspace vs dexterous workspace</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada definisi reachable workspace vs dexterous workspace dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan titik yang sekadar dapat disentuh dari titik yang dapat dicapai dari segala arah orientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reachable workspace ($W_R$): himpunan semua titik yang dapat disentuh TCP dengan minimal 1 orientasi</li>
    <li>Dexterous workspace ($W_D$): himpunan titik yang dapat dicapai dengan seluruh orientasi yang mungkin</li>
    <li>Hubungan himpunan $W_D \subseteq W_R$</li>
    <li>Pengaruh batas sudut sendi pada bentuk ruang kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dexterous workspace adalah bagian dalam ruang kerja yang memberi kebebasan orientasi penuh, sehingga selalu berada di dalam atau sama dengan reachable workspace (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $W_R$ untuk memeriksa jangkauan ambil-taruh sederhana, dan $W_D$ untuk memeriksa proses pengelasan/perakitan bersudut rumit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengan planar 2R dengan panjang $L_1 = 0,6$ m dan $L_2 = 0,4$ m tanpa batas sudut memiliki $W_R$ berupa cincin (annulus) berjari-jari dalam $0,2$ m hingga luar $1,0$ m. Latihan: berapakah jari-jari luar dan dalam jika $L_1 = L_2 = 0,5$ m? Jawaban: luar $1,0$ m, dalam $0$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma sampling Monte Carlo kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan tata letak sel Bab 14. Rujukan: Craig (2018), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan stasiun pengelasan tepat di tepi terluar jangkauan robot tempat orientasi terkunci.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung luas dan volume ruang kerja ideal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menghitung luas dan volume ruang kerja ideal dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir ukuran geometris ruang kerja Cartesian, silindris, SCARA, dan bola secara analitis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cartesian (PPP): balok $V = L_x \cdot L_y \cdot L_z$</li>
    <li>Cylindrical (RPP): sektor tabung berongga</li>
    <li>SCARA (RRP): cincin silinder dikali langkah vertikal Z</li>
    <li>Polar/Spherical: cangkang bola berlubang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume ideal mengasumsikan batas gerak teratur sebelum dikurangi zona mati (dead zone) rangka belakang atau limit switch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas irisan horizontal terlebih dahulu, lalu kalikan dengan tinggi langkah vertikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot Cartesian dengan langkah $1,2 \times 0,8 \times 0,5$ m memiliki volume $0,48\text{ m}^3$. SCARA ber-reach $L_1=L_2=0,4$ m (luas lingkaran $\pi \cdot 0,8^2 \approx 2,01\text{ m}^2$) dan langkah $Z=0,2$ m memiliki volume maksimum $\approx 0,40\text{ m}^3$. Latihan: hitung volume Cartesian $2,0 \times 1,0 \times 0,6$ m. Jawaban: $1,2\text{ m}^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan voxel 3D CAD.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan konfigurasi Bab 5-9. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ruang kerja SCARA seolah bola penuh 3D.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh batas sudut sendi dan rintangan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengaruh batas sudut sendi dan rintangan mekanis dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami penyusutan ruang kerja nyata akibat stopper mekanis, kabel, dan dinding sel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang rotasi sendi 1 umumnya $\pm 160^\circ$ hingga $\pm 180^\circ$ (bukan kontinu penuh)</li>
    <li>Zona mati tepat di belakang tiang robot</li>
    <li>Batas tekuk kabel dress-pack dan selang pneumatik</li>
    <li>Ruang kerja terbatasi (restricted space) keselamatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang kerja terpakai nyata di lantai pabrik selalu lebih kecil daripada gambar lingkaran ideal pada brosur karena batas sudut sendi dan keberadaan jig/pagar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisakan margin jangkauan minimal 15-20% dari titik paling jauh di meja kerja agar robot tidak selalu beroperasi di posisi lengan lurus penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika batas sudut pangkal hanya $\pm 135^\circ$ (total $270^\circ$ dari $360^\circ$), luas jangkauan langsung menyusut menjadi 75% dari nilai ideal. Latihan: mengapa posisi lengan lurus penuh sebaiknya dihindari? Jawaban: mendekati singularitas kinematika dan menyulitkan penyesuaian orientasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghindaran tabrakan dinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemilihan reach di Bab 10. Rujukan: Craig (2018), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli robot dengan reach tepat sama dengan jarak benda kerja terjauh.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh dimensi EOAT/gripper terhadap ruang kerja efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengaruh dimensi eoat/gripper terhadap ruang kerja efektif dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran titik TCP akibat panjang dan sudut alat ujung yang dipasang pada flange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jangkauan flange vs jangkauan TCP aktual</li>
    <li>Alat panjang menambah jangkauan maju tetapi membatasi ruang putar dalam sudut sempit</li>
    <li>Risiko tabrakan bodi gripper saat berputar di dekat tiang</li>
    <li>Keseimbangan antara reach tambahan dan penurunan payload</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memasang alat ujung panjang menggeser titik kerja TCP keluar sebesar panjang offset alat $L_{\text{tool}}$, namun memperbesar torsi momen pada sendi pergelangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ukur posisi benda kerja terhadap TCP alat nyata, bukan terhadap permukaan flange kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: obor las sepanjang 250 mm memperluas jangkauan ujung tetapi menuntut ruang manuver ekstra di dekat fixture. Latihan: apa efek samping langsung memperpanjang gripper terlalu jauh? Jawaban: menambah torsi beban dan menurunkan kekakuan/akurasi TCP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi TCP 4-titik (Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan payload efektif Bab 1.D. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang tata letak sel memakai gambar envelope flange tanpa memodelkan ukuran gripper.</p>
  </details>

  <details>
  <summary><h3>E. Pengenalan konseptual singularitas di batas ruang kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengenalan konseptual singularitas di batas ruang kerja dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyadari mengapa tepi ruang kerja dan pelurusan siku membatasi arah gerak sesaat robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas batas (boundary singularity) saat lengan terentang penuh</li>
    <li>Singularitas dalam (interior singularity) saat sumbu sejajar</li>
    <li>Kehilangan 1 DOF gerak sesaat pada posisi singular</li>
    <li>Lonjakan kecepatan sendi saat dipaksa bergerak lurus melintasi singularitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas adalah konfigurasi saat dua atau lebih sumbu sendi sejajar atau lengan lurus penuh sehingga manipulator kehilangan kemampuan bergerak ke arah tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji posisi kerja utama (pick, place, process) agar berada di zona tengah nyaman, bukan tepat di tepi batas jangkauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada robot artikulasi 6R, saat sendi pergelangan ke-5 bernilai $0^\circ$ (wrist singularity), sumbu 4 dan 6 menjadi sejajar sehingga memutar cepat secara berlawanan saat diminta gerak miring kecil. Latihan: di mana lokasi paling umum terjadinya boundary singularity? Jawaban: saat lengan terentang maksimum di tepi ruang kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas determinan matriks Jacobian (milik buku kinematika diferensial).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab ruang kerja sebelum bedah konfigurasi Bab 5-9. Rujukan: Siciliano et al. (2010), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh titik proses presisi tepat di posisi sumbu siku lurus $180^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konfigurasi Cartesian dan Gantry (PPP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan anatomi, kekuatan kekakuan, dan penerapan robot Cartesian/gantry tiga sumbu linier tegak lurus.</p>

  <details>
  <summary><h3>A. Geometri tiga sumbu linier ortogonal (X-Y-Z)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada geometri tiga sumbu linier ortogonal (x-y-z) dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kesederhanaan pemetaan posisi koordinat ruang kerja pada konfigurasi PPP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sendi prismatik saling tegak lurus</li>
    <li>Koordinat sendi langsung sama dengan posisi Cartesian $(x, y, z)$</li>
    <li>Tidak ada perubahan torsi gravitasi akibat sudut lengan</li>
    <li>Bentuk ruang kerja balok persegi panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada robot Cartesian (PPP), posisi TCP langsung ditentukan oleh penjumlahan langkah tiga sumbu linier tanpa perhitungan trigonometri rumit (Groover, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan panjang langkah $L_x, L_y, L_z$ tepat melingkupi area pallet atau meja proses ditambah margin clearance EOAT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gantry dengan langkah $X=2,0$ m, $Y=1,5$ m, $Z=0,8$ m menjangkau 100% area palet standar $1,2 \times 1,0$ m tanpa zona mati. Latihan: berapa DOF translasi pada konfigurasi Cartesian standar? Jawaban: 3 DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rel linier atau profil aluminium detail.</p>
  <h4>Keterkaitan</h4>
  <p>Konfigurasi pertama dari seri Bab 5-9. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai robot articulated berbiaya tinggi untuk aplikasi ambil-taruh lurus sederhana di atas meja datar.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan Cartesian cantilever vs gantry jembatan penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan cartesian cantilever vs gantry jembatan penuh dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rangka kantilever (satu tiang) dibanding jembatan (didukung dua sisi) berdasarkan beban dan lendutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cartesian cantilever: akses terbuka satu sisi, cocok beban ringan</li>
    <li>Gantry jembatan: didukung dua sisi sejajar, kekakuan sangat tinggi, payload besar</li>
    <li>Efek lendutan (deflection) ujung balok</li>
    <li>Skalabilitas hingga bentang puluhan meter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangka gantry menumpu beban pada kedua ujung balok melintang sehingga sanggup membawa beban berat melampaui jangkauan lengan artikulasi standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio kekakuan dan akses operator: bila bentang >1,5 m atau payload >50 kg, utamakan struktur gantry dua tumpuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemindah mesin CNC seberat 300 kg melintasi 3 mesin sejauh 8 m hampir selalu memakai gantry jembatan di atas mesin. Latihan: kekurangan utama kantilever untuk bentang panjang? Jawaban: lendutan ujung balok meningkat tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus tegangan lentur balok baja penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait pertimbangan ruang pabrik Bab 14. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai struktur kantilever tipis untuk langkah Y panjang dengan beban berat.</p>
  </details>

  <details>
  <summary><h3>C. Kekakuan tinggi dan presisi linier pada aplikasi CNC/3D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kekakuan tinggi dan presisi linier pada aplikasi cnc/3d dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa konfigurasi PPP mendominasi mesin perkakas, printer 3D, dan inspeksi CMM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak adanya amplifikasi galat sudut (sin θ)</li>
    <li>Kemudahan kompensasi error pitch rel linier</li>
    <li>Stabilitas gaya vertikal saat menekan atau mengebor</li>
    <li>Pemeliharaan dan penyetelan sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada konfigurasi PPP, galat posisi satu sumbu tidak dikalikan oleh panjang lengan tuas sehingga menghasilkan akurasi volumetrik tinggi dan seragam di seluruh balok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kesikuan (orthogonality) antar-rel X, Y, Z diperiksa saat instalasi karena galat sudut kecil pada rel panjang tetap menggeser titik akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat kesikuan $0,05^\circ$ pada langkah 1.000 mm menimbulkan pergeseran lateral $1.000 \cdot \tan(0,05^\circ) \approx 0,87$ mm. Latihan: mengapa printer 3D dan CMM umumnya berstruktur Cartesian/gantry? Jawaban: kekakuan seragam dan akurasi volumetrik tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode laser interferometer CMM.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Bab 11 (akurasi vs repetabilitas). Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penyetelan kesikuan rangka X terhadap Y saat perakitan lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan fleksibilitas dan footprint rangka</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keterbatasan fleksibilitas dan footprint rangka dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali situasi di mana struktur Cartesian kurang ideal dibandingkan lengan artikulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur rangka memakan ruang di atas dan sekitar area kerja</li>
    <li>Kesulitan menjangkau celah samping atau bawah rintangan</li>
    <li>Kurang cocok untuk orientasi bebas 6 DOF</li>
    <li>Waktu ubah rute bila tata letak pabrik berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangka Cartesian memiliki ruang kerja sangat efisien terhadap ukurannya, namun tidak dapat menyelip ke samping atau memutari tiang penghalang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika benda harus dimasukkan dari samping ke dalam rongga mesin atau diputar bebas, beralihlah ke articulated 6R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyemprot cat bagian dalam bodi mobil hampir mustahil bagi gantry 3 sumbu tetapi mudah bagi robot 6R. Latihan: sebutkan satu keunggulan dan satu kelemahan utama robot gantry dibanding 6R. Jawaban: unggul di kekakuan/payload besar/tanpa zona mati; lemah di fleksibilitas orientasi dan akses samping.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pagar pengaman gantry.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan lintas konfigurasi Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memasang gantry di ruang langit-langit rendah yang dilewati crane pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aplikasi ideal robot Cartesian/gantry</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan aplikasi ideal robot cartesian/gantry dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan daftar tugas industri yang paling tepat dilayani oleh konfigurasi PPP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Palletizing kotak berat dan pergudangan AS/RS</li>
    <li>Pemuatan mesin (machine tending) berbaris lurus</li>
    <li>Dispensing lem/sealant dan perakitan PCB besar</li>
    <li>Inspeksi koordinat presisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Robot Cartesian memaksimalkan efisiensi biaya dan presisi ketika gerak utama berupa translasi sejajar sumbu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan 1 sumbu rotasi Z (yaw) di ujung untuk orientasi dasar kotak saat palletizing (konfigurasi PPP+R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini pengemasan kotak karton 25 kg menumpuk 6 lapis di dua palet berdampingan menggunakan gantry 4 DOF (X, Y, Z, θ). Latihan: kapan cukup 3 DOF vs perlu 4 DOF pada palletizing? Jawaban: 3 DOF bila orientasi kotak sudah seragam; 4 DOF bila kotak perlu diputar $90^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan jalur (Buku 27+).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka SCARA di Bab 6. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar ekstra untuk 2 sumbu rotasi tambahan yang tidak pernah dipakai sepanjang umur mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konfigurasi SCARA (RRP + R)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan robot Selective Compliance Assembly Robot Arm yang dirancang khusus untuk perakitan vertikal cepat dan presisi.</p>

  <details>
  <summary><h3>A. Arsitektur dua sendi putar sejajar dan satu sendi geser vertikal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada arsitektur dua sendi putar sejajar dan satu sendi geser vertikal dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asal-usul sifat kepatuhan selektif (selective compliance) pada struktur SCARA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu J1 dan J2 putar vertikal (bidang X-Y)</li>
    <li>Sumbu J3 prismatik vertikal (sumbu Z) dan J4 putar ujung</li>
    <li>Kaku pada arah vertikal Z untuk tekanan perakitan</li>
    <li>Luwes/sedikit lentur pada arah horizontal X-Y untuk penyerapan salah posisi kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SCARA adalah manipulator 4 DOF yang memadukan fleksibilitas horizontal bidang X-Y dengan kekakuan tinggi pada sumbu tekan vertikal Z (Groover, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat kepatuhan horizontal saat memasukkan pin ke lubang (peg-in-hole) vertikal agar bagian tidak macet (jamming).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat memasukkan baut vertikal pada papan elektronik, SCARA dapat menekan tegak lurus tanpa lenturan berarti di sumbu Z. Latihan: sebutkan arti singkatan SCARA. Jawaban: Selective Compliance Assembly Robot Arm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan trigonometri lengan 2R SCARA (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 menuju robot artikulasi Bab 7. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan SCARA untuk memasukkan komponen secara miring horizontal.</p>
  </details>

  <details>
  <summary><h3>B. Ruang kerja berbentuk ginjal/cincin dan konfigurasi siku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ruang kerja berbentuk ginjal/cincin dan konfigurasi siku dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan area kerja horizontal SCARA serta pilihan postur siku kiri vs siku kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari maksimum $R_{\max} = L_1 + L_2$</li>
    <li>Jari-jari minimum $R_{\min} = |L_1 - L_2|$ (ditambah batas sudut J2)</li>
    <li>Area mati di sekitar tiang pangkal</li>
    <li>Dua pilihan postur: elbow-up (kiri) vs elbow-down (kanan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu titik (x, y) di dalam ruang kerja SCARA umumnya dapat dicapai dengan dua postur lengan berbeda (tangan kiri dan tangan kanan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan panjang lengan $L_1$ dan $L_2$ agar area perakitan berada di zona aman di luar $R_{\min}$ dan di dalam 85% $R_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SCARA dengan $L_1 = 350$ mm dan $L_2 = 250$ mm memiliki $R_{\max} = 600$ mm dan $R_{\min} = 100$ mm. Latihan: hitung $R_{\max}$ dan $R_{\min}$ jika $L_1 = 400$ mm dan $L_2 = 300$ mm. Jawaban: $R_{\max} = 700$ mm, $R_{\min} = 100$ mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus inverse kinematics siku kiri/kanan (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep Bab 4.A-B. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan feeder komponen terlalu dekat dengan tiang utama di dalam radius $R_{\min}$.</p>
  </details>

  <details>
  <summary><h3>C. Kecepatan siklus tinggi dan repetabilitas perakitan mikro</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kecepatan siklus tinggi dan repetabilitas perakitan mikro dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai keunggulan waktu siklus pendek SCARA dibandingkan robot articulated 6R untuk tugas 2.5D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor ringan dan gerak bidang datar tanpa melawan gravitasi pada J1/J2</li>
    <li>Waktu siklus tipikal 0,3-0,5 detik pada gerakan pick-and-place standar</li>
    <li>Repetabilitas tipikal $\pm 0,01$ hingga $\pm 0,02$ mm</li>
    <li>Footprint meja kerja sangat ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena sumbu J1 dan J2 bergerak di bidang horizontal, torsi gravitasi hampir tidak membebani keduanya sehingga memungkinkan akselerasi sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu siklus standar (cycle time pada lintasan 25 mm naik, 300 mm geser, 25 mm turun) saat membandingkan SCARA dan 6R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk merakit 100 komponen elektronik per menit (0,6 s/siklus), SCARA lebih murah dan lebih cepat daripada robot 6R berukuran serupa. Latihan: mengapa J1 dan J2 SCARA tidak melawan gravitasi? Jawaban: karena sumbu putarnya sejajar arah gravitasi (vertikal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil kecepatan trapesium (perencanaan lintasan).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis aplikasi Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas panjang stroke Z saat komponen ditaruh di wadah bertingkat tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan gerak miring (pitch/roll) dan payload</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keterbatasan gerak miring (pitch/roll) dan payload dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui batas di mana tugas harus dialihkan dari SCARA ke robot articulated 6R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya memiliki 4 DOF (X, Y, Z, yaw)</li>
    <li>Tidak dapat memiringkan benda kerja (no pitch/roll)</li>
    <li>Umumnya terbatas pada payload ringan-menengah (1-20 kg)</li>
    <li>Langkah vertikal Z terbatas tinggi tiang/quill</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SCARA bekerja pada ruang tugas 2.5D: pergerakan bebas di bidang horizontal X-Y dengan penempatan selalu tegak lurus vertikal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika proses membutuhkan pembalikan komponen, pengelasan miring, atau penyemprotan sisi benda, pilih robot 6R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SCARA gagal mengambil komponen dari wadah miring bersudut $45^\circ$ kecuali wadah diluruskan lebih dulu oleh jig. Latihan: sebutkan dua sumbu rotasi yang tidak dimiliki SCARA standar. Jawaban: pitch dan roll.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat wrist tambahan non-standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan dengan Bab 7 (articulated 6R). Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SCARA untuk tugas pengelasan busur tiga dimensi.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi khas SCARA di industri elektronik dan farmasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada aplikasi khas scara di industri elektronik dan farmasi dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan contoh penggunaan nyata yang memaksimalkan kecepatan dan kekakuan vertikal SCARA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perakitan komponen PCB, konektor, dan mekanisme jam/kamera</li>
    <li>Pemindahan vial obat, pipetting, dan inspeksi visual cepat</li>
    <li>Pengeleman (dispensing) bidang datar 2D</li>
    <li>Operasi pengencangan sekrup vertikal (screwdriving)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi footprint kecil, harga terjangkau, dan repetabilitas tinggi menjadikan SCARA tulang punggung lini perakitan meja (benchtop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih varian cleanroom (IP tinggi/bocor gemuk rendah) untuk produksi semikonduktor atau farmasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel perakitan konektor USB menggunakan 2 SCARA bergantian untuk memasang casing dan menguji kontinuitas pada laju 120 unit/menit. Latihan: satu tugas yang sangat ideal untuk SCARA adalah? Jawaban: perakitan vertikal cepat (peg-in-hole), screwdriving vertikal, atau dispensing 2D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain cleanroom HVAC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka Bab 7 (articulated 6R). Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang SCARA standar di area pencucian air bertekanan tanpa rating IP yang sesuai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konfigurasi Articulated / Antropomorfik (6R)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan manipulator lengan sendi putar 6 sumbu yang paling fleksibel dan dominan dalam otomasi industri berat maupun fleksibel.</p>

  <details>
  <summary><h3>A. Anatomi 6 sendi revolute: pinggang, bahu, siku, dan pergelangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anatomi 6 sendi revolute: pinggang, bahu, siku, dan pergelangan dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan peran keenam sumbu putar pada robot artikulasi standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>J1 (base/waist): putaran vertikal utama</li>
    <li>J2 (shoulder) dan J3 (elbow): jangkauan radial dan vertikal</li>
    <li>J4, J5, J6 (wrist): roll, pitch, roll untuk orientasi penuh</li>
    <li>Kemiripan morfologi dengan lengan manusia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi 6R menyediakan 6 DOF penuh sehingga TCP dapat mencapai posisi dan orientasi sembarang di dalam ruang kerja cekatannya (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai pasangan sumbu sejajar (J2 dan J3) serta titik perpotongan pergelangan (J4-J5-J6) sebagai orientasi visual sebelum mempelajari parameter DH di Buku 27.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: J1 mengarahkan bidang lengan menuju stasiun, J2-J3 menjangkau lokasi titik las, dan J4-J6 memiringkan obor las tepat $45^\circ$ ke kampuh. Latihan: sendi mana yang paling banyak menanggung beban torsi gravitasi seluruh lengan? Jawaban: sendi J2 (shoulder).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks transformasi tiap sendi (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan SCARA Bab 6 ke konfigurasi paling fleksibel. Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas putar J6 yang terbatas saat merancang jalur penggulungan kabel di lengan.</p>
  </details>

  <details>
  <summary><h3>B. Ruang kerja mendekati bola dan zona mati bawah/tengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ruang kerja mendekati bola dan zona mati bawah/tengah dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan karakteristik ruang kerja 3D robot 6R beserta daerah tak terjangkau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Envelope luar mendekati bola berpotongan silinder</li>
    <li>Zona mati di sekitar tiang pangkal sendiri</li>
    <li>Peran offset bahu-ke-siku dalam memperluas jangkauan ke bawah</li>
    <li>Pemasangan lantai, dinding, atau terbalik (ceiling/inverted)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang kerja robot 6R memiliki kepadatan tinggi terhadap luas lantai (footprint) yang ditempatinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa potongan samping (side-view) envelope pabrikan untuk memastikan jangkauan ke permukaan meja kerja terendah maupun tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasang robot 6R secara terbalik di rangka atas (ceiling mount) membebaskan seluruh lantai kerja di bawahnya untuk konveyor atau meja putar. Latihan: mengapa robot 6R lebih hemat ruang lantai dibanding gantry untuk jangkauan 2 meter? Jawaban: karena base-nya ramping dan lengannya melipat ke dalam saat tidak terentang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hitungan baut angkur lantai.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ruang kerja Bab 4. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan jig tepat di dekat tiang base tempat siku tidak dapat menekuk cukup rapat.</p>
  </details>

  <details>
  <summary><h3>C. Fleksibilitas orientasi dan penanganan rintangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada fleksibilitas orientasi dan penanganan rintangan dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai keunggulan 6R untuk menjangkau rongga sempit dan berbelok mengitari fixture.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akses dari atas, samping, dan bawah benda kerja</li>
    <li>Beberapa pilihan konfigurasi (elbow up/down, wrist flip/no-flip)</li>
    <li>Penggunaan sumbu ke-7 eksternal (linear track / rail) untuk memperpanjang jangkauan</li>
    <li>Kesesuaian untuk sel multi-proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sumbu linier eksternal (7th axis rail) memungkinkan satu robot 6R melayani beberapa mesin berjajar tanpa menambah jumlah robot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi apakah satu robot 6R di atas rel linier lebih ekonomis daripada memasang dua robot 6R terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik pengelasan rangka memakai satu robot 6R ber-reach 2,0 m di atas rel 6 m untuk mengelas 3 jig secara bergantian. Latihan: apa efek utama menambah rel linier ke robot 6R? Jawaban: memperluas ruang kerja menjadi memanjang (membuat sistem 7 DOF redundan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi redundansi kinematika.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung studi kasus sel fleksibel Bab 16. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan panjang kabel dress-pack saat robot bergerak penuh di atas rel.</p>
  </details>

  <details>
  <summary><h3>D. Kompromi kekakuan, repetabilitas, dan biaya kontrol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kompromi kekakuan, repetabilitas, dan biaya kontrol dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami konsekuensi struktur rantai seri panjang terhadap kelenturan dan akurasi posisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akumulasi backlash dan lendutan dari 6 sendi berantai seri</li>
    <li>Akurasi absolut umumnya lebih rendah dibanding repetabilitas tanpa kalibrasi</li>
    <li>Kompleksitas pemodelan dinamika dan kontrol</li>
    <li>Batas kapasitas beban dibanding gantry besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap sendi membawa massa dan galat seluruh sendi di depannya, kekakuan robot 6R selalu lebih rendah daripada gantry atau robot paralel pada kelas massa sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan kebutuhan akurasi pemrograman offline (memerlukan akurasi absolut tinggi) dari pengajaran titik langsung (mengandalkan repetabilitas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot 6R ber-reach 2 m memiliki repetabilitas $\pm 0,04$ mm namun akurasi absolut mentah bisa $\pm 0,5$ hingga $\pm 1,0$ mm bila belum dikalibrasi. Latihan: mengapa galat sudut kecil di J1 sangat terasa di ujung TCP? Jawaban: dikalikan lengan tuas panjang reach robot.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian rinci akurasi/repetabilitas dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan morfologi ke batas presisi. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira robot 6R otomatis akurat 0,05 mm secara absolut tanpa kalibrasi sel.</p>
  </details>

  <details>
  <summary><h3>E. Robot kolaboratif (cobot) sebagai varian 6R modern</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada robot kolaboratif (cobot) sebagai varian 6r modern dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal karakteristik mekanis dan batas kecepatan/payload cobot dibanding robot 6R tradisional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Desain sudut membulat tanpa titik jepit tajam</li>
    <li>Sensor torsi/arus terintegrasi untuk deteksi kontak</li>
    <li>Keterbatasan kecepatan dan payload demi keselamatan kontak</li>
    <li>Tetap wajib dinilai risikonya sesuai ISO 10218:2025</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cobot umumnya tetap berarsitektur articulated 6R (atau 7R redundan), namun dibatasi gaya, torsi, dan kecepatannya untuk mendukung interaksi dekat operator (ISO 10218:2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memilih cobot bila lini menuntut siklus sangat cepat dan payload besar yang lebih efisien dilindungi pagar pengaman penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cobot 6R payload 10 kg cocok membantu pengemasan produk akhir bersama operator tanpa pagar masif, asalkan gripper tidak memiliki tepi tajam. Latihan: apakah cobot berarti bebas dari penilaian risiko keselamatan? Jawaban: tidak; seluruh aplikasi termasuk EOAT dan benda kerja wajib dinilai risikonya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas tekanan biomekanis ISO/TS 15066 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka Bab 8 (polar/spherical/cylindrical). Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pisau pemotong tajam pada cobot dan menganggapnya aman tanpa pelindung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Konfigurasi Polar/Spherical (RRP) dan Cylindrical (RPP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua konfigurasi klasik penting secara historis maupun niche industri agar pembaca memahami evolusi desain serta alasan pergeserannya ke 6R dan SCARA.</p>

  <details>
  <summary><h3>A. Anatomi konfigurasi cylindrical (RPP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anatomi konfigurasi cylindrical (rpp) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur 1 sendi putar pangkal dan 2 sendi geser (tinggi vertikal dan radial).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>J1 rotasi Z, J2 translasi vertikal Z, J3 translasi radial</li>
    <li>Ruang kerja berbentuk tabung berongga (hollow cylinder)</li>
    <li>Keunggulan kekakuan tinggi untuk menjangkau rak bertingkat melingkar</li>
    <li>Contoh klasik pada penanganan wafer/semikonduktor dan forging</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator silindris memiliki 3 DOF utama (`RPP`) yang membentuk koordinat silinder $(r, \theta, z)$ langsung pada ruang kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ruang kerja sebagai selisih volume tabung luar ($r_{\max}$) dan dalam ($r_{\min}$) pada sudut putar $\Delta \theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manipulator silindris dengan $r_{\min}=0,3$ m, $r_{\max}=1,0$ m, tinggi $0,6$ m, dan putaran penuh $360^\circ$ memiliki volume $\pi(1,0^2 - 0,3^2) \times 0,6 \approx 1,715\text{ m}^3$. Latihan: hitung volume jika tinggi dikurangi menjadi $0,3$ m. Jawaban: $\approx 0,858\text{ m}^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain robot wafer vakum kelas khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan spektrum konfigurasi setelah Bab 7. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konfigurasi silindris sama dengan SCARA padahal sumbu radial SCARA memakai sendi putar J2, bukan geser P.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi konfigurasi polar / spherical (RRP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anatomi konfigurasi polar / spherical (rrp) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali struktur bersejarah Unimate (1961): rotasi pangkal, elevasi sudut, dan ekstensi teleskopik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>J1 rotasi vertikal, J2 elevasi horizontal (pitch), J3 geser teleskopik</li>
    <li>Bentuk ruang kerja cangkang bola (spherical shell)</li>
    <li>Nilai historis sebagai robot industri pertama</li>
    <li>Batas kepraktisan lengan teleskopik di belakang tiang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi polar/spherical (`RRP`) memetakan posisi ujung langsung ke koordinat bola $(r, \theta, \phi)$ (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan panjang ekor belakang lengan teleskopik yang ikut menyapu ruang di belakang base saat J3 ditarik masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat robot polar menarik lengan ke dalam untuk mengambil benda dekat tiang, ujung belakang silinder teleskopik memanjang keluar dan berisiko menabrak pagar belakang. Latihan: mengapa lengan teleskopik belakang menjadi kelemahan tata letak sel? Jawaban: memakan ruang mati ekstra di belakang base.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah paten Devol secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konteks historis menuju Bab 7 (6R). Rujukan: Craig (2018), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan jarak pagar belakang hanya dari panjang lengan depan tanpa mengecek sapuan belakang teleskopik.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa 6R dan SCARA menggantikan sebagian besar RRP/RPP</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengapa 6r dan scara menggantikan sebagian besar rrp/rpp dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis faktor biaya, ruang, penyegelan debu, dan kontrol perangkat lunak modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi prismatik teleskopik lebih sulit disegel dari debu/percikan las dibanding sendi putar R</li>
    <li>Kebutuhan ruang ekor belakang pada polar</li>
    <li>Murahnya komputasi kinematika modern membuat 6R jauh lebih ekonomis</li>
    <li>Keterbatasan menghindari rintangan samping</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkembangan komputer kontrol murah menghilangkan keunggulan utama koordinat alami silinder/bola, sementara sendi putar R jauh lebih mudah disegel rapat (IP67).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih RPP/RRP hanya jika aplikasi benar-benar membutuhkan gerak radial lurus bertekanan tinggi seperti penanganan billet panas atau wafer tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengecoran logam, lengan radial kaku masih dipilih untuk mengambil benda panas lurus dari tungku, namun untuk pengelasan umum hampir semua berpindah ke 6R. Latihan: mengapa sendi R lebih mudah diberi pelindung debu dibanding sendi P teleskopik? Jawaban: cukup memakai seal putar melingkar ringkas tanpa bellows panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas katalog model robot lama yang sudah dihentikan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemetaan aplikasi Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konfigurasi usang tanpa memeriksa ketersediaan suku cadang modern.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan ruang kerja 3 konfigurasi klasik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbandingan ruang kerja 3 konfigurasi klasik dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan bentuk fisik dan pemanfaatan ruang Cartesian, Cylindrical, dan Polar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Balok (PPP) vs tabung berongga (RPP) vs cangkang bola (RRP)</li>
    <li>Keberadaan zona mati di pusat tiang</li>
    <li>Kemudahan akses dari atas</li>
    <li>Perbandingan luas footprint lantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan tipe sendi (`PPP`, `RPP`, `RRP`) secara langsung menentukan bentuk alami batas luar ruang kerja manipulator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan proyeksi tampak atas dan tampak samping ketiga konfigurasi secara berdampingan untuk memeriksa kecocokan dengan bentuk area kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meja berbentuk kipas melingkar lebih cocok dilayani RPP/RRP dibanding PPP yang menyisakan banyak sudut kosong. Latihan: sebutkan bentuk ruang kerja ideal untuk PPP, RPP, dan RRP. Jawaban: balok, tabung berongga, dan cangkang bola.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan volumetrik numerik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4.B. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat gambar tampak atas tanpa memeriksa ruang vertikal samping.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan posisi RPP dan RRP dalam peta robotika</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan posisi rpp dan rrp dalam peta robotika dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum peran khusus yang masih relevan hingga saat ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemuatan lurus beban tinggi (forging, injection molding)</li>
    <li>Penanganan wafer ruang bersih (silindris presisi)</li>
    <li>Pemahaman intuitif sistem koordinat bola dan silinder</li>
    <li>Transisi ke robot paralel Delta di Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memahami RPP dan RRP melengkapi wawasan seluruh koordinat kinematik klasik (Cartesian, Silindris, Bola) sebelum masuk ke mekanisme paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap aplikasi baru dengan pertanyaan: apakah cukup gerak linier radial sederhana, atau butuh artikulasi penuh?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin cetak injeksi plastik sering memakai robot gantry/silindris sederhana untuk menarik komponen lurus keluar dari bukaan cetakan. Latihan: sebutkan koordinat alami robot polar. Jawaban: koordinat bola $(r, \theta, \phi)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas robot humanoid.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan membuka Bab 9 (Delta/paralel). Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konfigurasi klasik saat belajar struktur koordinat kinematika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konfigurasi Delta dan Manipulator Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan robot paralel berkecepatan ultra-tinggi (Delta/Spider) yang menempatkan motor tetap di rangka atas untuk meminimalkan massa bergerak.</p>

  <details>
  <summary><h3>A. Prinsip desain paralel Delta (3 atau 4 DOF)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada prinsip desain paralel delta (3 atau 4 dof) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara tiga pasang lengan jajar genjang menjaga platform ujung selalu sejajar horizontal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga motor tetap dipasang pada rangka atas (base overhead)</li>
    <li>Lengan atas kaku (biceps) dan pasangan batang bawah ringan (forearms)</li>
    <li>Sifat kinematik menjaga platform bawah tetap datar (translasi X, Y, Z)</li>
    <li>Sumbu teleskopik tengah opsional untuk rotasi Z (yaw)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Robot Delta menggunakan tiga rantai tertutup paralel berpasangan jajar genjang untuk menggerakkan platform ujung dengan massa inersia sangat rendah (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pemisahan massa: motor berat diam di atas, batang serat karbon ringan bergerak di bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena motor 10 kg tidak ikut diayunkan lengan, percepatan ujung TCP dapat mencapai 10-15 G pada pick-and-place makanan ringan. Latihan: berapa DOF translasi utama pada robot Delta standar 3 lengan? Jawaban: 3 DOF (X, Y, Z) tanpa miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika tertutup Delta penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5-8 sebagai konfigurasi paralel utama. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang gripper pneumatik terlalu berat sehingga menghilangkan keunggulan kecepatan robot Delta.</p>
  </details>

  <details>
  <summary><h3>B. Kecepatan siklus ultra-tinggi dan aplikasi pengemasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kecepatan siklus ultra-tinggi dan aplikasi pengemasan dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan robot Delta menjadi pilihan tak tergantikan di lini produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu siklus 0,2-0,3 detik (hingga 150-300 pick/menit pada beban ringan)</li>
    <li>Sinkronisasi umum dengan kamera visi (conveyor tracking)</li>
    <li>Penggunaan di industri makanan, farmasi, dan komponen elektronik kecil</li>
    <li>Rating IP tinggi (IP67/IP69K) untuk area pencucian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan utama Delta muncul pada produk bermassa sangat ringan (<1-5 kg) yang harus dipindahkan ratusan kali per menit dari konveyor berjalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laju output: bila target melampaui 90-100 pick/menit dengan produk ringan, Delta biasanya mengalahkan SCARA maupun 6R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini pengemasan biskuit berkecepatan 240 unit/menit memakai dua robot Delta bergantian dengan pemandu kamera atas. Latihan: mengapa payload robot Delta umumnya rendah? Jawaban: batang bawah ringan dirancang meminimalkan inersia, bukan menahan momen berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemrosesan citra kamera.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait pemilihan aplikasi Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih robot Delta untuk memindahkan kotak karton berat 25 kg.</p>
  </details>

  <details>
  <summary><h3>C. Ruang kerja berbentuk kubah terbalik dan keterbatasan bentang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ruang kerja berbentuk kubah terbalik dan keterbatasan bentang dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bentuk workspace Delta yang cenderung lebar namun dangkal secara vertikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ruang kerja silinder berujung kubah/heksagonal</li>
    <li>Jangkauan vertikal (Z) relatif terbatas dibanding diameter horizontal</li>
    <li>Kebutuhan struktur rangka gantung kuat di atas konveyor</li>
    <li>Tidak dapat menjangkau ke atas rangka dirinya sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang kerja Delta berada sepenuhnya di bawah base rangka atas sehingga menuntut ruang bebas vertikal (clearance) untuk memasang portal gantung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tinggi langit-langit pabrik untuk pemasangan rangka portal atas ditambah tinggi akses perawatan motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Delta berdiameter kerja 1.130 mm umumnya memiliki langkah tinggi vertikal optimal sekitar 250-350 mm. Latihan: di mana posisi motor Delta dipasang terhadap ruang kerjanya? Jawaban: di bagian atas tetap (di luar area gerak produk).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan getaran portal baja.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 4.B pada struktur paralel. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang lini di bawah plafon sangat rendah tanpa menghitung tinggi rangka penggantung Delta.</p>
  </details>

  <details>
  <summary><h3>D. Pengenalan Stewart platform (6 DOF paralel)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengenalan stewart platform (6 dof paralel) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal manipulator paralel 6 kaki linier untuk aplikasi presisi dan kekakuan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam aktuator linier menghubungkan base bawah dan platform atas</li>
    <li>6 DOF penuh (3 translasi + 3 rotasi)</li>
    <li>Kekakuan dan rasio payload-terhadap-berat sangat tinggi</li>
    <li>Ruang kerja sudut dan translasi sangat sempit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stewart platform (hexapod) membagi beban ke 6 kaki secara paralel sehingga sangat ideal untuk simulator gerak, meja optik presisi, dan permesinan berat ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kebutuhan ruang kerja vs kekakuan: Stewart platform unggul di kekakuan ekstrem, namun lemah di luas ruang kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulator penerbangan memakai platform Stewart 6 kaki untuk menggerakkan kabin berat beberapa ton secara responsif. Latihan: sebutkan perbedaan utama jumlah kaki Delta standar vs Stewart platform. Jawaban: Delta umumnya 3 pasang lengan (3 DOF + 1 opsional), Stewart 6 aktuator (6 DOF penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus inverse kinematics hexapod.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan seri vs paralel Bab 12. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap Stewart platform mampu menjangkau jarak beberapa meter seperti robot 6R.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan perawatan dan kalibrasi sendi paralel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keterbatasan perawatan dan kalibrasi sendi paralel dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami tantangan pemeriksaan keausan banyak sendi pasif (ball joint) pada robot paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyaknya sambungan sendi pasif yang harus diperiksa celahnya</li>
    <li>Risiko lepasnya batang bawah (snap-off) akibat pegas jika terjadi tabrakan</li>
    <li>Kebutuhan kalibrasi nol serempak untuk semua lengan</li>
    <li>Prosedur pembersihan area higienis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Robot paralel memiliki komponen pasif lebih banyak sehingga keausan satu ball joint saja dapat menurunkan repetabilitas ujung secara nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan inspeksi visual dan uji kelonggaran tangan pada semua ball joint batang karbon dalam pemeliharaan berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat ujung vacuum Delta menabrak pembatas keras, mekanisme pegas memungkinkan batang karbon terlepas sementara untuk melindungi motor dari patah. Latihan: mengapa batang bawah Delta sering dibuat mudah dilepas dengan pegas? Jawaban: sebagai sekering mekanis pelindung motor dan rangka saat tabrakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan dinamis pegas pelepas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lima bab konfigurasi utama sebelum pemetaan aplikasi Bab 10. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan robot Delta berkecepatan tinggi dengan satu ball joint yang sudah goyang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemetaan Konfigurasi Robot terhadap Aplikasi Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan kelima konfigurasi (Cartesian, SCARA, 6R, Polar/Cylindrical, Delta) ke dalam matriks keputusan pemilihan berbasis kebutuhan aplikasi nyata.</p>

  <details>
  <summary><h3>A. Lima kriteria seleksi morfologi robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada lima kriteria seleksi morfologi robot dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kerangka evaluasi objektif sebelum menentukan jenis konfigurasi robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DOF dibutuhkan (translasi saja vs orientasi penuh)</li>
    <li>Payload efektif (benda + EOAT) dan jarak pusat massa</li>
    <li>Kecepatan siklus (cycle time / pick per minute)</li>
    <li>Ruang kerja, footprint, dan rintangan sel</li>
    <li>Target repetabilitas dan lingkungan (IP/cleanroom)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih konfigurasi yang tepat di awal dapat menghemat puluhan persen biaya sel dibanding memaksakan konfigurasi salah lalu menambah jig rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kriteria sebagai gerbang saring: pertama DOF wajib, kedua payload &amp; reach, ketiga cycle time, keempat biaya &amp; ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: butuh 4 DOF vertikal cepat 100 pick/menit beban 2 kg -> saring langsung mengarah ke SCARA atau Delta, bukan 6R atau gantry berat. Latihan: kriteria pertama apa yang paling cepat menyingkirkan SCARA? Jawaban: kebutuhan memiringkan benda kerja (pitch/roll).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harga tiap merek vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5 sampai Bab 9. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih konfigurasi hanya karena 'merek tersebut paling populer' tanpa memeriksa DOF dan kecepatan.</p>
  </details>

  <details>
  <summary><h3>B. Matriks perbandingan 5 konfigurasi utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada matriks perbandingan 5 konfigurasi utama dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kelemahan relatif antar-konfigurasi secara ringkas dan konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cartesian: paling kaku, payload besar, biaya sederhana, kurang fleksibel</li>
    <li>SCARA: sangat cepat 2.5D, kompak, presisi vertikal tinggi</li>
    <li>Articulated 6R: paling fleksibel orientasi, hemat lantai</li>
    <li>Delta: tercepat untuk ringan, ruang kerja dangkal</li>
    <li>Cylindrical/Polar: niche beban radial lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu konfigurasi robot terbaik untuk segala tugas; setiap bentuk mekanis adalah kompromi antara kecepatan, payload, kekakuan, dan fleksibilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bobot penilaian (mis. kecepatan 30%, fleksibilitas 25%, payload 20%, biaya 25%) untuk membandingkan 2 kandidat terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antara SCARA dan 6R untuk perakitan PCB vertikal, SCARA menang pada kecepatan dan harga; untuk pengelasan rangka mobil, 6R menang mutlak pada fleksibilitas orientasi. Latihan: konfigurasi mana yang memiliki rasio kecepatan pick-and-place tertinggi untuk produk di bawah 1 kg? Jawaban: Delta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman tiap konfigurasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan studi kasus Bab 16-17. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan spesifikasi payload tanpa mencocokkan jangkauan (reach) yang setara.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan tugas pengelasan, pengecatan, dan penanganan berat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemetaan tugas pengelasan, pengecatan, dan penanganan berat dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konfigurasi terbaik untuk tugas berorientasi 3D kompleks dan gaya besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Las busur &amp; las titik: articulated 6R (butuh orientasi penuh &amp; reach miring)</li>
    <li>Pengecatan: articulated 6R berongga (hollow wrist) + rating tahan ledak</li>
    <li>Pemindahan kotak berat &amp; palletizing: gantry atau 4R palletizing khusus</li>
    <li>Pemuatan mesin berat: gantry atau 6R ber-payload tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tugas berlintasan lengkung 3D kontinu hampir selalu menuntut manipulator 6R agar sudut alat terhadap permukaan tetap tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pula kebutuhan kabel dress-pack di dalam lengan (hollow wrist) untuk pengelasan dan pengecatan agar selang tidak menyangkut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: palletizing karung semen 50 kg pada kecepatan 20 karung/menit dapat memakai gantry besar atau robot palletizing 4-sumbu khusus yang dirancang kaku. Latihan: mengapa robot pengecatan memerlukan rating keselamatan khusus (mis. zona ledak)? Jawaban: uap pelarut cat bersifat mudah meledak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter arus las atau tekanan semprot cat.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5 dan Bab 7. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang robot 6R biasa tanpa pelindung uap di dalam bilik semprot cat berpelarut.</p>
  </details>

  <details>
  <summary><h3>D. Pemetaan tugas perakitan cepat, pengemasan, dan inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemetaan tugas perakitan cepat, pengemasan, dan inspeksi dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara SCARA, Delta, dan Cartesian untuk operasi berulang cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perakitan PCB / peg-in-hole vertikal: SCARA</li>
    <li>Pick-and-place makanan/obat dari konveyor bergerak: Delta</li>
    <li>Inspeksi koordinat presisi (CMM) / dispensing besar: Cartesian/gantry</li>
    <li>Pengemasan sekunder ringan: SCARA atau cobot 6R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah gerak 3D yang tidak perlu menjadi gerak 2.5D datar memungkinkan penggunaan SCARA atau Delta yang lebih cepat dan murah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang desain fixture produk: kadang memutar jig $90^\circ$ sudah cukup agar proses bisa dikerjakan SCARA tanpa butuh 6R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik obat mengganti 6R lambat menjadi Delta untuk memasukkan blister ke karton, menaikkan output dari 45 menjadi 110 karton/menit. Latihan: konfigurasi apa yang paling cocok untuk memetakan permukaan datar $1,5 \times 1,5$ m dengan akurasi mikron? Jawaban: Cartesian/gantry presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kamera visi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dan Bab 9. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Delta untuk aplikasi yang membutuhkan gaya tekan perakitan besar terus-menerus.</p>
  </details>

  <details>
  <summary><h3>E. Kapan perlu menggabungkan robot dengan sumbu eksternal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kapan perlu menggabungkan robot dengan sumbu eksternal dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali manfaat positioner putar dan rel linier sebagai perluasan fleksibilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rel linier (linear track) untuk memperpanjang reach horizontal</li>
    <li>Meja putar (turntable / positioner) agar benda kerja berputar menuju posisi ideal</li>
    <li>Peningkatan ergonomi dan pengurangan jumlah robot</li>
    <li>Koordinasi sumbu terintegrasi dalam satu kontroler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu eksternal terkoordinasi memungkinkan manipulator tetap bekerja pada posisi paling kaku dan nyaman di tengah ruang kerjanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya 1 robot + 1 rel/positioner dibanding 2 robot terpisah serta dampak terhadap waktu siklus total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengelas tangki silinder panjang jauh lebih presisi dengan memutar tangki memakai positioner terkoordinasi sambil robot menjaga sudut obor konstan. Latihan: manfaat teknis utama menambahkan positioner 2-sumbu pada sel las? Jawaban: menjaga gravitasi kolam las selalu datar (downhand) dan menjangkau seluruh sisi benda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika koordinasi multi-sumbu (Buku 27+).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian pemilihan konfigurasi sebelum masuk ke akurasi &amp; repetabilitas Bab 11. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan benda kerja besar diam sehingga robot dipaksa menekuk ekstrem hingga batas singularitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Akurasi versus Repetabilitas, Backlash, dan Compliance</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sumber mekanis galat posisi pada manipulator industri, membedakan tegas antara akurasi dan repetabilitas, serta cara mengevaluasi dampaknya terhadap toleransi produk.</p>

  <details>
  <summary><h3>A. Definisi kuantitatif akurasi dan repetabilitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada definisi kuantitatif akurasi dan repetabilitas dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kedekatan terhadap target nominal (akurasi) dan konsistensi kembali ke titik yang sama (repetabilitas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi (accuracy): selisih rata-rata posisi aktual terhadap titik koordinat yang diperintahkan</li>
    <li>Repetabilitas (repeatability): sebaran posisi aktual ketika kembali berulang ke titik ajar yang sama</li>
    <li>Ilustrasi papan panah: akurat vs repetitif</li>
    <li>Standar uji kinerja ISO 9283 (secara umum)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Repetabilitas selalu jauh lebih baik (angkanya lebih kecil) daripada akurasi absolut pada robot industri standar (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan repetabilitas saat menilai tugas berbasis titik ajar (teach pendant); gunakan akurasi saat menilai tugas berbasis koordinat CAD/offline programming.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot diperintahkan ke koordinat `(500, 0, 200)` mm sebanyak 10 kali dan selalu mendarat di antara `500,45` dan `500,51` mm. Galat rata-rata (akurasi) $\approx 0,48$ mm, sedangkan sebaran (repetabilitas) hanya $\pm 0,03$ mm. Latihan: bolehkah robot ber-repetabilitas $\pm 0,02$ mm dianggap pasti ber-akurasi $\pm 0,02$ mm? Jawaban: tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian lengkap ISO 9283.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan definisi spesifikasi Bab 1.D. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar istilah akurasi dan repetabilitas dalam dokumen spesifikasi pembelian.</p>
  </details>

  <details>
  <summary><h3>B. Backlash pada transmisi dan efek arah pendekatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada backlash pada transmisi dan efek arah pendekatan dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan celah bebas roda gigi sebagai sumber utama kehilangan posisi saat arah gerak berbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian backlash (deadband mekanis antar-gigi)</li>
    <li>Pengaruh panjang lengan terhadap pergeseran ujung: $\Delta x = L \cdot \Delta \theta$</li>
    <li>Perbedaan hasil saat mendekati titik dari kiri vs kanan</li>
    <li>Penggunaan peredam presisi (zero/low-backlash) di sendi robot</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah sudut sekecil beberapa busur-menit (arcmin) pada sendi pangkal langsung berubah menjadi pergeseran milimeter di ujung TCP akibat faktor pengali panjang lengan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi arcmin ke radian: $\Delta \theta = \frac{\text{arcmin}}{60} \cdot \frac{\pi}{180}$, lalu hitung $\Delta x = L \cdot \Delta \theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: backlash $3$ arcmin ($0,05^\circ \approx 0,000873$ rad) pada lengan $L = 1.500$ mm menghasilkan pergeseran TCP $\Delta x \approx 1,31$ mm. Latihan: berapa pergeseran jika panjang lengan $L = 500$ mm untuk backlash yang sama? Jawaban: $\approx 0,44$ mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain profil involut roda gigi (milik Elemen Mesin).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis sumber galat Bab 7.D. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir efek backlash sendi pangkal hanya dalam derajat tanpa mengalikannya dengan panjang reach.</p>
  </details>

  <details>
  <summary><h3>C. Compliance (kelenturan elastis) dan lendutan beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada compliance (kelenturan elastis) dan lendutan beban dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran ujung TCP akibat gaya gravitasi payload atau gaya tekan proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kekakuan ($k = F / \delta$) dan compliance ($C = 1 / k$)</li>
    <li>Pengaruh berat beban dan gaya reaksi pemesinan/pengeboran</li>
    <li>Lendutan berubah saat lengan terentang vs terlipat</li>
    <li>Konsekuensi bagi robot yang melakukan milling/deburring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Compliance adalah kebalikan dari kekakuan: semakin lentur lengan dan sambungan, semakin besar defleksi ujung TCP saat menahan gaya eksternal (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lendutan sederhana $\delta = F / k$ dan bandingkan terhadap toleransi fitur benda kerja yang dikerjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kekakuan efektif ujung robot $k = 200$ N/mm dan gaya tekan pengeboran $F = 100$ N, maka lendutan adalah $\delta = 100 / 200 = 0,5$ mm. Latihan: bila toleransi lubang $\pm 0,1$ mm, apakah robot ini cukup kaku tanpa kompensasi? Jawaban: tidak cukup kaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis elemen hingga (FEA) rangka lengan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan morfologi kaku Bab 5 dan Bab 12. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan robot 6R ringan untuk tugas pemesinan logam keras tanpa memperhitungkan lendutan.</p>
  </details>

  <details>
  <summary><h3>D. Galat termal dan toleransi perakitan rangka</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada galat termal dan toleransi perakitan rangka dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pergeseran bertahap (thermal drift) saat robot memanas dari kondisi dingin ke operasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemuaian termal aluminium/baja pada lengan panjang</li>
    <li>Pergeseran titik nol selama 30-60 menit pemanasan (warm-up)</li>
    <li>Perbedaan panjang link nyata dibanding data CAD nominal</li>
    <li>Praktik pemanasan rutin dan kalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lengan sepanjang $L$ yang mengalami kenaikan suhu $\Delta T$ akan memanjang sebesar $\Delta L = \alpha \cdot L \cdot \Delta T$, dengan $\alpha$ koefisien muai linier material.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\Delta L$ pada suhu dingin pagi vs puncak siang hari; bila melebihi toleransi, jadwalkan siklus warm-up atau kalibrasi suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengan aluminium ($\alpha \approx 23 \times 10^{-6}/^\circ\text{C}$) sepanjang $1.000$ mm yang naik suhunya $20^\circ\text{C}$ memanjang sekitar $0,46$ mm. Latihan: hitung pemuaian lengan baja ($\alpha \approx 12 \times 10^{-6}/^\circ\text{C}$) sepanjang $1.000$ mm untuk kenaikan $20^\circ\text{C}$. Jawaban: $0,24$ mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi termal multi-sensor real-time.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah pemahaman sumber ketidakpastian pada Bab 11.A. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajar titik presisi tepat sesaat setelah mesin dingin menyala di pagi hari.</p>
  </details>

  <details>
  <summary><h3>E. Strategi praktis meningkatkan akurasi posisi di sel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada strategi praktis meningkatkan akurasi posisi di sel dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode berbiaya rendah hingga lanjut untuk menjaga ketepatan kerja robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan satu arah (unidirectional approach) untuk meniadakan efek backlash</li>
    <li>Penggunaan teach pendant di titik aktual (memanfaatkan repetabilitas)</li>
    <li>Kalibrasi kinematik absolut untuk offline programming</li>
    <li>Pemanduan kamera visi di tahap akhir (visual servoing)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mendekati titik target selalu dari arah gerak yang sama membuat celah gigi tertekan ke satu sisi sehingga pengaruh backlash hilang pada operasi berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih solusi bertingkat: 1) ajarkan titik langsung + pendekatan searah, 2) perkuat jig, 3) kalibrasi absolut, 4) tambah kamera visi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot selalu mengambil pin dengan gerak turun dari +20 mm di atas target sehingga arah beban konsisten dan kesalahan balik arah terhindari. Latihan: cara paling murah mengompensasi backlash saat mengajar titik? Jawaban: selalu mendekati titik target dari arah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma visual servoing.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka perbandingan seri vs paralel Bab 12. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran besar untuk kalibrasi absolut padahal masalahnya hanya jig yang kendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Struktur Rantai Seri versus Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pertukaran fisik fundamental antara arsitektur seri dan paralel sebagai landasan memilih topologi mekanis.</p>

  <details>
  <summary><h3>A. Distribusi massa, inersia, dan lokasi aktuator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada distribusi massa, inersia, dan lokasi aktuator dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan beban yang harus diangkut oleh motor pangkal pada robot seri dan paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri: motor tiap sendi sering ikut terbawa oleh sendi di belakangnya</li>
    <li>Paralel: sebagian besar motor diam di rangka tetap (base)</li>
    <li>Efek kuadratik jarak massa terhadap momen inersia $I = m r^2$</li>
    <li>Implikasi langsung terhadap akselerasi dan konsumsi daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada struktur paralel, memusatkan motor di base memangkas inersia bergerak secara drastis sehingga memungkinkan akselerasi jauh melampaui robot seri berukuran sama (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa momen inersia beban dan posisi motor ketika merancang target waktu siklus di bawah 0,5 detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan motor seberat 4 kg dari ujung lengan $r=0,8$ m ke dekat base memangkas kontribusi inersia $4 \times 0,8^2 = 2,56\text{ kg}\cdot\text{m}^2$. Latihan: hitung kontribusi inersia massa 2 kg pada jarak 0,5 m. Jawaban: $0,50\text{ kg}\cdot\text{m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan matriks inersia penuh (dinamika robot).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum perbandingan Bab 7 dan Bab 9. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira motor yang lebih besar di ujung lengan selalu membuat robot lebih cepat.</p>
  </details>

  <details>
  <summary><h3>B. Akumulasi galat vs perataan galat posisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada akumulasi galat vs perataan galat posisi dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kesalahan dimensi dan sendi merambat berbeda pada kedua struktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri: galat setiap link/sendi saling menjumlah (kumulatif)</li>
    <li>Paralel: galat dibagi dan dirata-ratakan antar-kaki yang terhubung bersama</li>
    <li>Dampak pada ketelitian tanpa kalibrasi</li>
    <li>Peran kekakuan rangka terhadap beban dinamis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur paralel secara alami bersifat lebih kaku dan tahan terhadap akumulasi lendutan dibanding rantai seri yang berlaku seperti balok kantilever panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan sederhana: rantai seri = menumpuk kantilever; rantai paralel = rangka jembatan tripod.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 3 kaki paralel menahan gaya tekan 300 N bersama-sama, tiap kaki menanggung beban jauh lebih kecil daripada 1 sendi siku kantilever tunggal. Latihan: mengapa akumulasi galat lebih besar di robot seri? Jawaban: karena tiap tautan menumpu dan meneruskan galat tautan sebelumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kekakuan matriks elastis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11.B-C. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai robot seri panjang untuk tugas tekan presisi berat yang ideal bagi struktur paralel.</p>
  </details>

  <details>
  <summary><h3>C. Rasio volume ruang kerja terhadap footprint</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada rasio volume ruang kerja terhadap footprint dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi jangkauan fisik terhadap ruang lantai yang disita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri unggul mutlak pada rasio volume kerja terhadap ukuran base</li>
    <li>Paralel memiliki ruang kerja terbatas akibat saling batas antar-kaki</li>
    <li>Risiko tabrakan internal antar-batang pada robot paralel</li>
    <li>Kebutuhan struktur rangka gantung pada Delta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelemahan utama struktur paralel adalah keterbatasan volume ruang kerja serta kompleksitas batas orientasi akibat rantai tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur apakah ruang kerja dangkal paralel sudah mencukupi seluruh variasi ukuran produk sebelum menolak robot seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot 6R ber-base $0,5 \times 0,5$ m dapat menjangkau bola berdiameter $>3$ m, jauh melampaui Stewart platform seukuran base yang sama. Latihan: dari sisi rasio ruang kerja/footprint, mana yang unggul? Jawaban: robot seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi panjang batang paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan kembali Bab 4.B. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih struktur paralel tanpa memeriksa apakah tingginya mencukupi langkah produk.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas kinematika maju vs mundur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kompleksitas kinematika maju vs mundur dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberi gambaran awal perbedaan beban hitung matematika antara kedua struktur sebelum Buku 27-28.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri: forward kinematics mudah (Buku 27), inverse kinematics lebih sulit (Buku 28)</li>
    <li>Paralel: inverse kinematics mudah, forward kinematics lebih sulit (solusi jamak)</li>
    <li>Implikasi terhadap kontrol posisi titik vs simulasi</li>
    <li>Pengantar posisi buku seri kinematika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri dualitas kinematika adalah ciri klasik robotika: apa yang mudah dihitung pada robot seri justru sulit pada robot paralel, dan sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami intuisi geometrisnya: pada Stewart platform, jika pose platform atas diketahui, panjang tiap kaki mudah dihitung dengan jarak 3D Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung panjang 6 kaki Stewart platform dari posisi platform atas cukup menggunakan jarak vektor lurus; sebaliknya menentukan posisi platform dari 6 panjang kaki membutuhkan metode iteratif. Latihan: mana yang relatif lebih mudah untuk robot seri? Jawaban: forward kinematics.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan DH atau inverse kinematics penuh (milik Buku 27-28).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual menuju Buku 27 dan 28. Rujukan: Craig (2018), Bab 3 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus inverse kinematics robot paralel sama sulitnya dengan forward kinematics robot seri.</p>
  </details>

  <details>
  <summary><h3>E. Robot hibrida (seri-paralel) sebagai solusi tengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada robot hibrida (seri-paralel) sebagai solusi tengah dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal kombinasi keduanya yang mengambil keunggulan beban dan fleksibilitas sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: robot 6R dengan mekanisme jajaran genjang (parallelogram) pada bahu</li>
    <li>Contoh: Delta 3 lengan paralel + pergelangan seri</li>
    <li>Peningkatan kekakuan di sumbu berat tanpa membuang fleksibilitas ujung</li>
    <li>Aplikasi palletizing 4-sumbu modern</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mekanisme hibrida menggabungkan kekakuan tinggi struktur paralel pada bagian dasar dengan kebebasan orientasi struktur seri pada bagian ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan batang paralel tambahan di samping lengan utama robot palletizing 4-sumbu sebagai contoh sukses desain hibrida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot palletizing 4R menggunakan batang jajar genjang paralel untuk menjaga flange selalu datar secara mekanis sambil mempertahankan jangkauan jauh seri. Latihan: sebutkan satu manfaat nyata struktur hibrida pada palletizing. Jawaban: menjaga platform tetap horizontal tanpa beban motor pergelangan berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme eksotis 10+ DOF.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan struktur mekanis sebelum orientasi koordinat Bab 13. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan batang paralel sekunder saat menghitung jumlah sendi aktif robot palletizing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Sistem Koordinat dan Orientasi End-Effector</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi pengantar intuitif terhadap kerangka referensi dunia, base, flange, dan alat (TCP) agar pembaca siap memasuki aljabar matriks pada Buku 27.</p>

  <details>
  <summary><h3>A. Empat kerangka referensi utama dalam sel robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada empat kerangka referensi utama dalam sel robot dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fungsi koordinat World, Base, Tool (TCP), dan Work Object/User.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>World frame: acuan tunggal seluruh sel pabrik</li>
    <li>Base frame: pusat pangkal robot</li>
    <li>Tool frame (TCP): menempel pada ujung alat kerja</li>
    <li>User/Work-object frame: menempel pada meja atau benda kerja miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan User Frame memungkinkan seluruh titik program digeser atau diputar serempak hanya dengan memperbarui satu titik referensi meja kerja (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Biasakan mengajar semua proses di dalam User Frame yang menempel pada jig benda kerja, bukan langsung di koordinat Base.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meja kerja digeser 50 mm ke kanan saat perbaikan sel; cukup kalibrasi ulang User Frame 1 dan seluruh 40 titik las otomatis bergeser benar. Latihan: frame mana yang menempel langsung pada ujung obor las atau pusat capit gripper? Jawaban: Tool frame (TCP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan matriks transformasi 4x4 (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju Buku 27. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajar semua titik di koordinat Base sehingga harus mengajar ulang dari nol setiap kali meja dipindah.</p>
  </details>

  <details>
  <summary><h3>B. Aturan tangan kanan (right-hand rule) sumbu X, Y, Z</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada aturan tangan kanan (right-hand rule) sumbu x, y, z dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keseragaman arah sumbu positif dan arah rotasi positif di lantai pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari telunjuk = +X, jari tengah = +Y, ibu jari = +Z</li>
    <li>Arah rotasi positif mengikuti kaidah sekrup kanan</li>
    <li>Keseragaman definisi di seluruh lembar data robot</li>
    <li>Pencegahan salah arah jog saat komisioning</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tangan kanan menetapkan orientasi sumbu kartesius ortogonal yang konsisten di seluruh standar robotika dan perangkat lunak simulasi (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan ibu jari sepanjang sumbu putar positif; lengkungan keempat jari lain menunjukkan arah rotasi positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sumbu +Z menunjuk ke atas, rotasi +Z berputar berlawanan arah jarum jam bila dilihat dari atas. Latihan: pada aturan tangan kanan, jika +X ke depan dan +Z ke atas, ke arah mana +Y menunjuk? Jawaban: ke kiri (dilihat dari belakang robot menghadap +X).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan perkalian matriks rotasi Euler (milik Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat visual wajib bagi Buku 27. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiasakan menebak arah sumbu Y tanpa memeriksa aturan tangan kanan hingga menabrak jig saat jog.</p>
  </details>

  <details>
  <summary><h3>C. Konsep Tool Center Point (TCP) dan pentingnya kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konsep tool center point (tcp) dan pentingnya kalibrasi dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan pergerakan putar terhadap TCP jauh lebih mudah daripada putar terhadap flange kosong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TCP didefinisikan oleh offset posisi $(x, y, z)$ dan orientasi terhadap flange</li>
    <li>Putar terhadap TCP menjaga ujung alat diam tepat di titik proses</li>
    <li>Dampak offset TCP salah terhadap gerakan melingkar/las</li>
    <li>Pengenalan metode ajar 4-titik secara konseptual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat TCP terkalibrasi tepat, menggerakkan sumbu orientasi akan memutar sudut obor las mengelilingi ujung kawat las tanpa menggeser ujung tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat TCP dengan menaruh ujung alat di puncak jarum referensi lalu putar ±20°; bila ujung jarum bergeser, offset TCP perlu diperbarui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: obor las bengkok 5 mm setelah menabrak jig; cukup kalibrasi ulang TCP (bukan seluruh titik program) agar sudut las kembali presisi. Latihan: apa tanda visual TCP sudah terkalibrasi tepat? Jawaban: ujung alat tetap diam di satu titik ruang ketika orientasi alat diputar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan kuadrat terkecil kalibrasi TCP (Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.D. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi TCP setelah mengganti nozzle atau jari gripper baru.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan gerak Joint (PTP) dan gerak Linear (LIN)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan gerak joint (ptp) dan gerak linear (lin) dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lintasan alami sendi cepat dari lintasan garis lurus TCP di ruang kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak Joint/PTP: semua sendi mulai dan selesai bersamaan, lintasan TCP melengkung</li>
    <li>Gerak Linear/LIN: TCP bergerak lurus presisi, kecepatan sendi berubah-ubah</li>
    <li>Kapan memakai Joint (pindah bebas) vs Linear (masuk ke lubang/las)</li>
    <li>Risiko singularitas saat gerak Linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak Joint umumnya lebih cepat dan bebas singularitas saat berpindah di udara terbuka, sedangkan gerak Linear wajib dipakai saat menyentuh atau memasuki benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gerak Joint untuk mendekati posisi aman di atas jig, lalu beralih ke gerak Linear untuk turun masuk ke titik ambil/pasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan pin ke lubang memakai gerak Joint dapat menyerempet dinding lubang karena lintasan melengkung; gerak Linear menurunkannya tegak lurus dengan aman. Latihan: tipe gerak mana yang paling aman untuk melintasi ruang kosong cepat antar-stasiun? Jawaban: gerak Joint (PTP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi polinomial kubik/trapesium.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung konsep ruang kerja Bab 4. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gerak Linear melintasi dekat pusat pergelangan sehingga robot tersendat singularitas.</p>
  </details>

  <details>
  <summary><h3>E. Transisi intuisi koordinat menuju matriks Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada transisi intuisi koordinat menuju matriks buku 27 dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kebutuhan bahasa matematika matriks untuk menggambarkan hubungan antar-frame secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap frame dapat dinyatakan relatif terhadap frame lain</li>
    <li>Mengapa kata-kata tidak cukup untuk menghitung pose 6 DOF presisi</li>
    <li>Pengantar simbol posisi dan rotasi</li>
    <li>Jembatan ke transformasi homogen 4x4 di Buku 27</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memahami fisik sendi, DOF, dan frame pada Buku 26, langkah berikutnya adalah menyatakan hubungan posisi dan rotasi secara kompak memakai matriks pada Buku 27.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap sambungan sendi dengan sumbu putar lokal (Z) sebagai persiapan langsung untuk tabel Denavit-Hartenberg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai `World -> Base -> Link1 -> ... -> Flange -> TCP` akan ditulis sebagai perkalian matriks transformasi berurutan pada Buku 27. Latihan: mengapa kita memerlukan representasi matriks 4x4 di robotika? Jawaban: menggabungkan rotasi dan translasi dalam satu operasi perkalian matriks rapi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai mengajarkan rumus matriks rotasi penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian konseptual menuju tata letak &amp; studi kasus Bab 14-18. Rujukan: Craig (2018), Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal parameter DH tanpa memahami arti fisik masing-masing sumbu sendi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tata Letak Sel Robot dan Pertimbangan Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan ruang fisik di sekitar robot agar aman, ergonomis, bebas tabrakan, dan mematuhi prinsip ISO 10218:2025.</p>

  <details>
  <summary><h3>A. Pemetaan tiga zona ruang kerja sel robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemetaan tiga zona ruang kerja sel robot dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas fisik pagar pengaman dan pintu akses berdasarkan ruang kerja aktual robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Maximum space: seluruh ruang yang bisa dijangkau tanpa batas lunak</li>
    <li>Restricted space: dibatasi stopper mekanis atau safety zone terpantau</li>
    <li>Operating space: area nyata yang dipakai saat siklus produksi</li>
    <li>Margin jarak aman pagar terhadap sapuan lengan penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pagar pengaman harus diletakkan di luar restricted space dengan memperhitungkan ukuran benda yang dipegang gripper agar operator tidak tersentuh (ISO 10218:2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan jarak aman jangkauan tubuh manusia (reach-through) terhadap celah kawat pagar sesuai standar keselamatan mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot ber-reach 1,8 m membawa pelat sepanjang 0,6 m memiliki radius sapuan aktual 2,4 m sehingga pagar tidak boleh ditaruh pada jarak 2,0 m. Latihan: sebutkan perbedaan maximum space dan operating space. Jawaban: maximum adalah jangkauan fisik penuh; operating adalah bagian yang benar-benar dilalui saat program berjalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan jarak aman penuh ISO 13857.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pengantar keselamatan Bab 1.F. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan pagar hanya berdasarkan radius brosur flange tanpa memperhitungkan benda kerja.</p>
  </details>

  <details>
  <summary><h3>B. Penempatan peralatan bantu: feeder, meja, dan konveyor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penempatan peralatan bantu: feeder, meja, dan konveyor dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan posisi stasiun proses di zona tengah nyaman robot untuk mempercepat siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaruh stasiun ambil dan taruh sedekat mungkin di depan robot (sudut kecil J1)</li>
    <li>Menghindari penempatan stasiun saling berseberangan 180° bila tidak perlu</li>
    <li>Orientasi tinggi meja agar siku robot tidak tertekuk ekstrem</li>
    <li>Jarak aman bagi operator mengisi ulang bahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memangkas sudut putar sendi pangkal J1 dari $120^\circ$ ke $60^\circ$ dapat mengurangi waktu siklus secara signifikan tanpa mengganti motor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun stasiun kerja membentuk busur setengah lingkaran di depan robot dalam rentang 50-80% reach maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan meja tujuan dari samping kiri ($180^\circ$) ke sudut $45^\circ$ di sebelah meja ambil memangkas waktu transfer 0,8 detik per siklus. Latihan: mengapa jarak 50-80% reach ideal untuk proses utama? Jawaban: menghindari zona mati dekat base maupun singularitas batas luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi aliran pabrik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.A-C. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh konveyor jauh di batas terluar sehingga robot selalu bekerja terentang lurus.</p>
  </details>

  <details>
  <summary><h3>C. Proteksi tabrakan, manajemen kabel (dress-pack), dan stopper</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada proteksi tabrakan, manajemen kabel (dress-pack), dan stopper dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kerusakan mekanis robot akibat selang tersangkut atau kesalahan program.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dress-pack pegas/retraktor untuk kabel las dan selang vakum</li>
    <li>Hard stopper mekanis di sumbu J1 untuk membatasi ayunan</li>
    <li>Konsep safety-rated soft axis limiting</li>
    <li>Jarak bebas servis untuk penggantian motor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manajemen kabel dress-pack yang buruk menyebabkan selang tersangkut, tertarik putus, atau melilit lengan saat sendi pergelangan berputar penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji manuver ekstrem seluruh 6 sumbu dengan tangan perlahan (mode manual T1) untuk memastikan kabel masih memiliki kelonggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasang stopper fisik membatasi J1 pada $\pm 90^\circ$ menjaga robot tidak pernah bisa menghantam panel kontrol di belakangnya meskipun perangkat lunak gagal. Latihan: mengapa hard stopper mekanis tetap dibutuhkan di samping batas lunak (soft limit)? Jawaban: sebagai pengaman fisik independen bila sistem kontrol gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi pegas dress-pack.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keamanan fisik Bab 14.A. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel vakum terlalu kencang rapat ke lengan hingga putus saat siku melipat.</p>
  </details>

  <details>
  <summary><h3>D. Keamanan kolaborasi manusia-robot dan pemantauan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keamanan kolaborasi manusia-robot dan pemantauan kecepatan dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal metode mitigasi risiko bila operator bekerja berdekatan dengan sel robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Speed and Separation Monitoring (SSM): memperlambat saat operator mendekat</li>
    <li>Power and Force Limiting (PFL): membatasi gaya kontak (cobot)</li>
    <li>Monitored standstill saat operator mengisi benda manual</li>
    <li>Penggunaan pemindai area laser (safety laser scanner)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 10218-2:2025 mengelompokkan fungsi keselamatan sel secara tegas menjadi Required (wajib seperti E-Stop), Optional, dan Conditional seperti monitored standstill (ISO 10218:2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jarak berhenti minimum berdasarkan kecepatan robot, waktu respons sensor scanner, dan kecepatan jalan manusia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat operator melangkah masuk ke zona kuning (2 m), scanner laser memicu pengurangan kecepatan robot menjadi 250 mm/s; saat masuk zona merah (1 m), robot berhenti terpantau (monitored standstill). Latihan: sebutkan dua contoh metode menjaga keselamatan pada aplikasi kolaboratif. Jawaban: Speed and Separation Monitoring dan Power and Force Limiting.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas tekanan kontak tubuh secara medis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7.E mengenai cobot. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh scanner laser pada ketinggian yang terhalang kaki meja sehingga menciptakan titik buta.</p>
  </details>

  <details>
  <summary><h3>E. Akses pemeliharaan dan ergonomi teach pendant</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada akses pemeliharaan dan ergonomi teach pendant dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan teknisi dapat mengganti modul, melumasi sendi, dan mengajar titik dengan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode T1 kecepatan lambat (<250 mm/s) saat mengajar titik di dalam sel</li>
    <li>Tombol enabling switch (3-posisi dead-man switch) di belakang teach pendant</li>
    <li>Jarak bebas 600-800 mm di sekitar panel kontroler</li>
    <li>Akses aman ke titik pelumasan dan baterai encoder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Enabling switch 3-posisi pada teach pendant mematikan tenaga motor baik saat dilepas sepenuhnya maupun saat ditekan panik terlalu keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan posisi berdiri operator saat mengajar titik memiliki pandangan jelas ke TCP tanpa berada di titik jepit antara robot dan dinding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengajari titik las, teknisi memegang teach pendant di posisi T1 (250 mm/s maksimum) sehingga mampu bereaksi bila arah jog keliru. Latihan: mengapa enabling switch memiliki 3 posisi (lepas, tengah, tekan penuh)? Jawaban: menghentikan robot saat operator kaget melepaskan maupun menggenggam terlalu keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar ergonomi kantor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian sel robot menuju katalog kesalahan Bab 15. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat tombol enabling switch dengan selotip agar tidak pegal saat mengoperasikan robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Katalog Kesalahan Pemilihan Konfigurasi dan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling mahal dalam merancang morfologi dan spesifikasi manipulator agar mudah dihindari sejak tahap konsep.</p>

  <details>
  <summary><h3>A. Salah memperhitungkan payload efektif dan offset CoG</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada salah memperhitungkan payload efektif dan offset cog dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kelebihan torsi sendi pergelangan akibat berat gripper dan benda panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa mengurangi berat EOAT dan braket dari payload rated</li>
    <li>Benda besar memindahkan pusat massa jauh dari flange</li>
    <li>Pengaruh percepatan gerak terhadap torsi dinamis</li>
    <li>Gejala: alarm over-torque atau umur peredam pendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas payload selalu dipasangkan dengan diagram kurva beban-jarak (load curve); beban lebih ringan pun bisa melebihi batas bila terlalu jauh dari flange.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu plot pasangan (massa total termasuk gripper, jarak CoG) ke dalam grafik load curve resmi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot 10 kg sanggup mengangkat 10 kg pada jarak CoG 100 mm, namun mungkin hanya sanggup 6 kg pada jarak 400 mm akibat batas torsi J5. Latihan: mengapa benda panjang ringan tetap bisa memicu alarm torsi pergelangan? Jawaban: karena jarak CoG dan momen inersianya besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tensor inersia penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1.D. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai robot kapasitas 10 kg untuk memegang benda 9 kg plus gripper 3 kg.</p>
  </details>

  <details>
  <summary><h3>B. Memilih DOF berlebih atau kurang dari kebutuhan tugas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada memilih dof berlebih atau kurang dari kebutuhan tugas dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pemborosan biaya investasi maupun kegagalan mencapai orientasi wajib.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekurangan DOF: SCARA dipaksa memiringkan komponen</li>
    <li>Kelebihan DOF: 6R mahal dipakai hanya memindahkan kotak lurus</li>
    <li>Kapan DOF redundan (7R) benar-benar sepadan</li>
    <li>Tinjauan ulang fixture sebelum menambah sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sendi aktif tambahan menambah biaya motor, peredam, kabel, ruang kendali, serta potensi titik kerusakan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan jumlah DOF robot tepat dengan jumlah sumbu kebebasan yang benar-benar diperlukan oleh proses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas mengambil 200 biskuit datar/menit tidak memerlukan 6R; Delta 3-4 DOF jauh lebih cepat dan hemat. Latihan: sebutkan dampak negatif memilih DOF berlebih tanpa alasan. Jawaban: biaya beli dan pemeliharaan naik, kekakuan turun, serta waktu siklus sering lebih lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika invers redundan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10.A. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli robot 6R hanya karena tampak lebih canggih untuk tugas pick-and-place 3 sumbu.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan zona mati, singularitas, dan orientasi kabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengabaikan zona mati, singularitas, dan orientasi kabel dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kegagalan lintasan yang baru ketahuan setelah robot terpasang di lantai pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kerja diletakkan di batas reach 98% sehingga tidak bisa manuver</li>
    <li>Selang vakum tertarik pendek pada gerakan sudut ekstrem</li>
    <li>Lintasan linear memotong dekat wrist singularity</li>
    <li>Pentingnya uji simulasi jangkauan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi sederhana tata letak dan jangkauan sebelum pembelian jauh lebih murah daripada memindahkan pondasi beton robot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga titik kritis (ambil, proses, taruh) berikut pergeseran $\pm 50$ mm untuk memastikan seluruhnya berada nyaman di dalam ruang kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah robot dibaut di lantai, ditemukan bahwa sudut siku membentur dinding mesin saat mengambil palet terbawah; perbaikan menuntut peninggian pedestal 200 mm. Latihan: solusi mudah untuk menghindari wrist singularity saat gerak lurus? Jawaban: miringkan sudut dudukan alat sedikit sehingga J5 tidak melewati $0^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tutorial perangkat lunak simulasi merek tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.C dan 4.E. Rujukan: Craig (2018), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh robot tepat menempel dinding tanpa memeriksa ayunan punggung bahu.</p>
  </details>

  <details>
  <summary><h3>D. Menyamakan repetabilitas dengan akurasi absolut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menyamakan repetabilitas dengan akurasi absolut dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kegagalan proyek pemrograman offline (OLP) akibat salah membaca datasheet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Program OLP dari model CAD meleset 0,5-1,5 mm pada robot 6R belum terkalibrasi</li>
    <li>Galat backlash dan lendutan termal di pagi hari</li>
    <li>Perbedaan kalibrasi pabrik vs di lapangan</li>
    <li>Kapan kamera visi wajib disertakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Brosur robot umumnya menonjolkan angka repetabilitas yang kecil (mis. $\pm 0,03$ mm), bukan akurasi absolut yang bisa puluhan kali lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan biaya kalibrasi absolut atau sensor pencari posisi (laser/visi) jika proses menuntut akurasi koordinat CAD langsung tanpa ajar titik manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel las offline meleset 1,2 mm dari kampuh meskipun repetabilitas robot $\pm 0,04$ mm karena perbedaan dimensi jig nyata dan model CAD. Latihan: spesifikasi mana yang harus diuji bila program robot dibuat 100% dari CAD tanpa teach pendant? Jawaban: akurasi absolut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur koreksi matriks DH kalibrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk ulang pada Bab 11.A. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kontrak toleransi akurasi $\pm 0,05$ mm memakai angka repetabilitas brosur.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan kekakuan sel terhadap gaya proses</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengabaikan kekakuan sel terhadap gaya proses dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hasil pengeboran oval, deburring bergetar, atau gerinda meleset pada robot seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lendutan lengan saat menerima gaya potong >50 N</li>
    <li>Getaran (chatter) akibat frekuensi alami rendah</li>
    <li>Perbandingan kekakuan gantry vs 6R</li>
    <li>Alternatif penguatan mekanis atau pemilihan mesin CNC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator 6R dirancang terutama untuk memposisikan beban dengan cepat dan fleksibel, bukan menahan gaya potong besar secara kaku seperti pusat permesinan CNC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan gaya proses maksimum $F$ dan kekakuan robot $k$; jika $\delta = F/k$ melampaui toleransi, pindah ke gantry atau mesin perkakas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: usaha mengganti mesin milling baja berat dengan robot 6R menghasilkan permukaan bergetar akibat kekakuan ujung robot 10-50 kali lebih rendah daripada rangka besi cor CNC. Latihan: apa alternatif lebih kaku bila tugas hanya melubangi pelat besar secara lurus vertikal? Jawaban: gantry 3 sumbu kaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis getaran modal frekuensi alami.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian kesalahan menuju studi kasus Bab 16-17. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai robot ringan untuk mengebor lubang presisi toleransi ketat pada baja tebal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Pemilihan Konfigurasi Sel (Kasus 1-3)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan memilih morfologi, menghitung DOF, ruang kerja, dan payload pada tiga kasus industri berbeda.</p>

  <details>
  <summary><h3>A. Kasus 1: Lini pengemasan cokelat cepat (pick-and-place)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 1: lini pengemasan cokelat cepat (pick-and-place) dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih konfigurasi ideal untuk memindahkan 140 produk ringan/menit dari konveyor bergerak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: massa produk 80 g, EOAT vakum 300 g, target 140 pick/menit (0,43 s/siklus)</li>
    <li>Gerak: X, Y, Z, dan putar Z untuk meluruskan bungkus</li>
    <li>Lingkungan: area pangan higienis</li>
    <li>Pilihan: robot Delta 4 DOF ber-rating IP67/IP69K</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk sangat ringan (<0,5 kg total) dengan laju siklus tinggi melampaui 120 pick/menit adalah wilayah keunggulan utama robot Delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Payload total $0,08 + 0,30 = 0,38$ kg (aman jauh di bawah rating Delta 3 kg). Sumbu tengah ke-4 memutar bungkus tepat searah nampan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh perbandingan: SCARA mencapai siklus 0,45-0,55 s sehingga berisiko kewalahan saat produksi memuncak, sementara Delta sanggup 0,25-0,35 s dengan margin aman. Latihan: mengapa SCARA kurang optimal dibanding Delta di sini? Jawaban: akselerasi puncak dan laju pick/menit Delta lebih tinggi untuk beban sangat ringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman pelacakan konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 dan Bab 10. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating kebersihan pangan untuk komponen di atas produk terbuka.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Perakitan konektor kamera presisi di meja</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 2: perakitan konektor kamera presisi di meja dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pemilihan konfigurasi untuk penyisipan komponen vertikal dengan toleransi ketat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: massa produk 120 g, gripper 600 g, repetabilitas butuh $\pm 0,02$ mm</li>
    <li>Gerak: penyisipan vertikal tegak lurus di area $500 \times 350$ mm</li>
    <li>Target siklus: 0,8 detik, ruang lantai terbatas</li>
    <li>Pilihan: SCARA 4 DOF reach 500 mm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban di bawah 1 kg, gerak vertikal tegak lurus (peg-in-hole), dan repetabilitas tinggi pada meja ringkas tepat dilayani SCARA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jangkauan: pada $L_1 = 275$ mm dan $L_2 = 225$ mm, $R_{\max} = 500$ mm dan $R_{\min} = 50$ mm sehingga seluruh papan perakitan berada nyaman di tengah cincin kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh evaluasi: payload total 0,72 kg jauh di bawah rating SCARA 3 kg; kepatuhan horizontal alami membantu pin konektor masuk mulus tanpa macet. Latihan: hitung sisa payload jika rating SCARA 3 kg dan massa gripper 0,6 kg. Jawaban: 2,4 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jari gripper presisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dan Bab 11. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh papan perakitan menempel tepat di dekat tiang pangkal di dalam radius $R_{\min}$.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Stasiun pengelasan rangka besi 3D multi-sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 3: stasiun pengelasan rangka besi 3d multi-sisi dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih manipulator untuk mengelas sudut miring rumit di berbagai bidang ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: obor las + feeder kawat 8 kg, orientasi obor berubah 3D bebas</li>
    <li>Reach diperlukan: 1.600 mm melingkupi rangka baja $1,2 \times 0,8$ m</li>
    <li>Repetabilitas $\pm 0,08$ mm, posisi las datar/miring</li>
    <li>Pilihan: articulated 6R ber-reach 1,8-2,0 m + positioner opsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi 3D penuh (roll, pitch, yaw) dan akses ke rongga dalam rangka langsung menyingkirkan Cartesian, SCARA, dan Delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan margin reach 20% ($1.600 \times 1,2 = 1.920$ mm -> pilih 6R reach 2,0 m) serta cek batas payload 8 kg terhadap jarak CoG obor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih 6R dengan hollow wrist melindungi kabel daya las dari lilitan dan percikan terak; pagar interlock dipasang di luar radius sapuan total 2,0 m + panjang obor. Latihan: mengapa SCARA dan Cartesian tidak cocok untuk las 3D ini? Jawaban: keduanya tidak memiliki kebebasan orientasi 3D penuh (pitch/roll).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan arus las MIG/MAG.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 dan Bab 14. Rujukan: Craig (2018), Bab 1 &amp; ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai robot reach pas 1,6 m sehingga tidak mampu memiringkan obor di sudut terjauh.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan ringkas ketiga kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbandingan ringkas ketiga kasus dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan alasan desain antar-industri secara berdampingan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: Delta (kecepatan ringan >120/menit)</li>
    <li>Kasus 2: SCARA (perakitan vertikal presisi ringkas)</li>
    <li>Kasus 3: Articulated 6R (orientasi 3D bebas)</li>
    <li>Faktor penentu utama masing-masing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan perbandingan membuktikan bahwa parameter tugas fisik secara langsung mengunci konfigurasi terbaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan empat kolom: DOF wajib, Payload total, Siklus target, dan Bentuk ruang kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pola: laju sangat cepat &amp; ringan -> Delta; vertikal presisi &amp; kompak -> SCARA; orientasi bebas 3D -> 6R. Latihan: jika Kasus 2 berubah membutuhkan pembalikan komponen $180^\circ$ di udara, ke konfigurasi mana harus beralih? Jawaban: articulated 6R (atau tambah mekanisme pembalik di jig).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi harga proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dua kasus beban berat di Bab 17. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan solusi terbaik satu lini untuk seluruh pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Daftar cek keselamatan cepat ketiga kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada daftar cek keselamatan cepat ketiga kasus dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan setiap skenario memiliki lapisan proteksi fisik sesuai ISO 10218:2025.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: pagar transparan ber-interlock + batas kecepatan</li>
    <li>Kasus 2: penutup pelindung meja + sensor pintu</li>
    <li>Kasus 3: tirai anti-radiasi busur las + interlock + ventilasi asap</li>
    <li>Fungsi wajib E-Stop dan monitored standstill</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap aplikasi membawa risiko unik (luka gerak cepat, jepit kecil, atau radiasi busur las) yang wajib dikelola oleh integrator sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan bahaya utama, pelindung rekayasa, dan posisi tombol E-Stop di luar ruang jangkauan robot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Kasus 3, selain pagar fisik, panel pelindung wajib menyaring sinar UV busur las agar operator di luar tidak mengalami kerusakan mata. Latihan: siapa yang bertanggung jawab atas penilaian risiko sel robot lengkap termasuk EOAT? Jawaban: integrator sistem (ISO 10218-2:2025).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian keselamatan resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 14. Rujukan: ISO (2025), ISO 10218:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pagar pendek yang mudah dilangkahi di sisi stasiun pengelasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Beban Berat, Presisi, dan Akurasi (Kasus 4-5)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi latihan studi kasus dengan fokus pada robot gantry beban berat dan evaluasi akurasi/backlash untuk aplikasi pemrograman offline.</p>

  <details>
  <summary><h3>A. Kasus 4: Gantry pemindah billet baja antar 3 mesin CNC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 4: gantry pemindah billet baja antar 3 mesin cnc dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang struktur PPP jembatan untuk memindahkan benda kerja berat melintasi jarak panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: massa billet 120 kg, gripper hidrolik 45 kg (total 165 kg)</li>
    <li>Rentang gerak: X = 9,0 m, Y = 1,2 m, Z = 1,0 m</li>
    <li>Gerak: murni lurus vertikal dan horizontal</li>
    <li>Pilihan: gantry jembatan 3 DOF (+1 rotasi opsional)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban 165 kg pada bentang panjang 9 meter tidak realistis bagi robot 6R biasa tanpa biaya sangat tinggi, sehingga gantry jembatan menjadi solusi paling kaku dan ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung volume kerja: $9,0 \times 1,2 \times 1,0 = 10,8\text{ m}^3$. Verifikasi beban statis struktur dan lendutan maksimum balok tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gantry dipasang di atas ketiga mesin sehingga seluruh area lantai tetap bebas bagi operator mengganti pahat dan membuang beram. Latihan: berapa payload total yang wajib ditanggung sumbu Z? Jawaban: $120 + 45 = 165$ kg (ditambah margin keselamatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tegangan baja I-beam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.B. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kantilever satu sisi untuk beban 165 kg pada bentang panjang.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 5: Evaluasi backlash dan termal untuk sel milling ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 5: evaluasi backlash dan termal untuk sel milling ringan dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelayakan robot 6R ber-reach 1,6 m saat mengerjakan benda dari file CAD tanpa ajar manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: backlash sendi pangkal $2$ arcmin, $L = 1.600$ mm, suhu naik $15^\circ\text{C}$</li>
    <li>Hitung pergeseran backlash $\Delta x$</li>
    <li>Hitung pemuaian termal lengan aluminium</li>
    <li>Bandingkan terhadap toleransi benda kerja $\pm 0,5$ mm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi numerik awal langsung mengungkap apakah robot standar mampu memenuhi toleransi proses tanpa kompensasi tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua galat terpisah lalu evaluasi jumlah terburuknya terhadap toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: backlash $2$ arcmin $= 0,0333^\circ \approx 0,000582$ rad -> $\Delta x = 1.600 \times 0,000582 \approx 0,93$ mm. Muai termal aluminium ($23 \times 10^{-6} \times 1.600 \times 15) \approx 0,55$ mm. Keduanya sudah melampaui toleransi $\pm 0,5$ mm! Latihan: sebutkan dua solusi agar toleransi tercapai. Jawaban: gunakan mesin gantry/CNC kaku, atau tambah kalibrasi absolut + pengukuran probe/visi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kompensasi kekakuan aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11.B dan 11.D. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli robot 6R berbekal angka repetabilitas $\pm 0,04$ mm pada brosur.</p>
  </details>

  <details>
  <summary><h3>C. Uji dampak pendekatan searah pada titik ajar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada uji dampak pendekatan searah pada titik ajar dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengilustrasikan penurunan sebaran galat saat mekanisme celah dikendalikan oleh urutan gerak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan pendekatan dua arah (bolak-balik) vs satu arah</li>
    <li>Pengurangan variasi celah transmisi</li>
    <li>Penyesuaian titik perantara (via point) di program</li>
    <li>Pengukuran ulang di lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi lintasan pendekatan searah adalah perbaikan gratis dalam perangkat lunak yang efektif menghilangkan setengah dampak backlash pada tugas berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan titik antara 20 mm sebelum titik akhir dari arah yang selalu sama pada seluruh titik presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika mendekat dari kiri dan kanan menghasilkan selisih $0,8$ mm, memaksa robot selalu mendekat dari kiri memangkas sebaran menjadi di bawah $0,05$ mm. Latihan: kapan teknik pendekatan searah tidak cukup? Jawaban: saat ada gaya potong eksternal besar yang membalik arah beban gigi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning servo PID.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11.E. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah arah datang robot hanya untuk menghemat 0,1 detik lalu merusak konsistensi lubang.</p>
  </details>

  <details>
  <summary><h3>D. Analisis transisi dari 4-DOF ke 6-DOF saat produk berubah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada analisis transisi dari 4-dof ke 6-dof saat produk berubah dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi fleksibilitas lini jangka panjang jika variasi bentuk produk meningkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario: lini awal hanya kemasan seragam, namun 3 tahun lagi ada produk miring</li>
    <li>Biaya awal sel SCARA vs sel 6R</li>
    <li>Dampak waktu alih (changeover) dan modifikasi jig</li>
    <li>Keputusan risiko investasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila peta jalan produk masa depan jelas menuntut orientasi 3D baru, memilih 6R sejak awal dapat menghindari penggantian seluruh sel di tahun ke-3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya selisih investasi hari ini dibanding biaya mengganti robot dan jig di masa mendatang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih 6R yang 25% lebih mahal di awal menghemat biaya bongkar-pasang lini senilai dua kali lipat harga robot ketika desain produk baru diluncurkan. Latihan: kapan SCARA tetap lebih bijak dipilih? Jawaban: bila keluarga produk sudah mapan dan volume tinggi tanpa rencana ubah geometri 3D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan NPV penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait evaluasi ekonomi Buku 13 Bab 16. Rujukan: Groover (2019), Bab 1 &amp; 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli robot khusus kaku berjangka pendek tanpa menanyakan peta jalan produk.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aturan emas seleksi morfologi robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan aturan emas seleksi morfologi robot dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum lima prinsip kunci yang dapat dipakai langsung oleh insinyur di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari DOF dan tugas fisik, bukan dari merek</li>
    <li>Hitung payload total termasuk EOAT dan jarak CoG</li>
    <li>Bedakan tegas repetabilitas vs akurasi absolut</li>
    <li>Rancang ruang sel aman sesuai ISO 10218:2025</li>
    <li>Siapkan pemahaman sumbu untuk Buku 27</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan morfologi yang sehat memadukan kelayakan mekanis, kecepatan produksi, akurasi nyata, dan keselamatan operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan kelima butir di atas sebagai halaman pertama setiap kajian konsep sel robot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap dokumen konsep menyebutkan: `[Konfigurasi] | [DOF] | [Payload+EOAT] | [Reach+margin] | [Cycle time] | [Toleransi]`. Latihan: sebutkan komponen yang sering lupa ditambahkan pada perhitungan payload. Jawaban: berat EOAT (gripper/obor) dan kabel/braket.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas matriks rotasi (Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus menuju bank soal Bab 18. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih robot berdasarkan brosur tanpa memverifikasi kurva payload dan ruang kerja nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 27</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan latihan verifikasi menyeluruh atas konsep sendi, mobilitas, ruang kerja, galat mekanis, serta jembatan menuju transformasi homogen di Buku 27.</p>

  <details>
  <summary><h3>A. Latihan hitung mobilitas Kutzbach planar dan spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan hitung mobilitas kutzbach planar dan spasial dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketepatan menghitung DOF dari struktur rantai terbuka dan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme planar 4-batang dan 5-batang</li>
    <li>Manipulator spasial seri RRPR dan 6R</li>
    <li>Identifikasi sendi aktif vs pasif</li>
    <li>Kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus mobilitas membantu memverifikasi secara cepat jumlah aktuator yang benar-benar diperlukan sebuah mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan nilai $n$, $j$, dan $\sum f_i$ sebelum memasukkan ke rumus $M$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai terbuka planar 2 sendi R + 1 sendi P ($n=4, j_1=3$) memiliki $M = 3(3) - 2(3) = 3$ DOF. Mekanisme 5-batang planar ($n=5, j_1=5$) memiliki $M = 3(4) - 2(5) = 2$ DOF. Latihan: hitung $M$ untuk rantai spasial RRRP ($n=5, j=4, \sum f_i=4$). Jawaban: $6(0) + 4 = 4$ DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 2 dan Bab 3. Rujukan: Siciliano et al. (2010), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung rangka tetap (base) sebagai salah satu link $n$.</p>
  </details>

  <details>
  <summary><h3>B. Latihan ruang kerja dan payload efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan ruang kerja dan payload efektif dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan jangkauan SCARA, volume Cartesian, dan batas payload gripper.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $R_{\max}$ dan $R_{\min}$ SCARA</li>
    <li>Hitung volume ruang kerja Cartesian</li>
    <li>Hitung sisa payload benda kerja</li>
    <li>Kunci jawaban eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua angka saringan pertama saat membaca lembar data robot adalah payload efektif dan batas ruang kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kurangi berat EOAT sebelum menilai kapasitas benda kerja dan beri margin reach 15-20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SCARA $L_1=300$ mm, $L_2=200$ mm memiliki $R_{\max}=500$ mm, $R_{\min}=100$ mm. Gantry $1,5 \times 1,0 \times 0,8$ m memiliki volume $1,2\text{ m}^3$. Latihan: robot payload 16 kg memakai gripper 3,5 kg, berapa massa benda maksimum? Jawaban: 12,5 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva inersia dinamis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 1.D, 4.B, dan 6.B. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $R_{\min}$ SCARA selalu sama dengan nol saat $L_1 \ne L_2$.</p>
  </details>

  <details>
  <summary><h3>C. Latihan galat backlash, lendutan, dan muai termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan galat backlash, lendutan, dan muai termal dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan mengubah celah sudut dan kenaikan suhu menjadi kesalahan posisi milimeter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi arcmin ke radian dan $\Delta x = L \cdot \Delta \theta$</li>
    <li>Hitung lendutan $\delta = F/k$</li>
    <li>Hitung muai termal baja dan aluminium</li>
    <li>Kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengestimasi galat mekanis menjaga insinyur dari menjanjikan toleransi mustahil pada robot seri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan semua satuan panjang ke mm dan sudut ke radian sebelum mengalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: backlash $4$ arcmin ($0,001164$ rad) pada lengan $1.000$ mm memberi $\Delta x \approx 1,16$ mm. Lendutan gaya $60$ N pada kekakuan $150$ N/mm adalah $0,40$ mm. Latihan: hitung pemuaian aluminium ($\alpha = 23 \times 10^{-6}/^\circ\text{C}$) sepanjang $500$ mm bila suhu naik $10^\circ\text{C}$. Jawaban: $0,115$ mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kompensasi ISO 9283 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 11. Rujukan: Craig (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan nilai derajat atau arcmin langsung dengan milimeter tanpa diubah ke radian.</p>
  </details>

  <details>
  <summary><h3>D. Latihan pemilihan konfigurasi dari deskripsi kasus singkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan pemilihan konfigurasi dari deskripsi kasus singkat dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketepatan memilih Cartesian, SCARA, 6R, atau Delta dari 4 skenario industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: beban 200 kg gerak lurus 6 m -> gantry</li>
    <li>Skenario 2: 150 pick/menit produk 200 g -> Delta</li>
    <li>Skenario 3: perakitan pin vertikal cepat -> SCARA</li>
    <li>Skenario 4: pengecatan bodi 3D -> 6R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap skenario diuji terhadap DOF wajib, beban, kecepatan, dan bentuk ruang kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu kalimat alasan teknis utama untuk setiap pilihan konfigurasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan 150 kue/menit bermassa 0,1 kg tepat dilayani Delta karena motor tetap di rangka atas meminimalkan inersia. Latihan: konfigurasi apa yang ideal untuk memasukkan sekrup secara vertikal pada papan elektronik secepat mungkin? Jawaban: SCARA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis biaya proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 5-10 dan 16-17. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyarankan robot 6R sebagai jawaban seragam untuk semua skenario.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan morfologi dan jembatan menuju Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan morfologi dan jembatan menuju buku 27 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum capaian akhir Buku 26 dan mempersiapkan pembaca memasuki Bahasa Matriks Gerak di Buku 27.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh jenis sendi, DOF, ruang kerja, dan 5 konfigurasi utama telah dipahami</li>
    <li>Paham beda akurasi vs repetabilitas dan sumber galat mekanis</li>
    <li>Paham kerangka World, Base, TCP, dan User Frame</li>
    <li>Transisi ke Buku 27: matriks rotasi, transformasi homogen 4x4, Denavit-Hartenberg, forward kinematics</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memahami tubuh fisik robot pada Buku 26, Buku 27 akan mengajarkan bahasa matematika matriks yang menggerakkan setiap sendi secara presisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembaca menguasai aturan tangan kanan dan definisi TCP sebelum membuka Buku 27.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh peta lanjut: Buku 26 (sendi, DOF, konfigurasi) -> Buku 27 (matriks rotasi, transformasi homogen, DH, forward kinematics) -> Buku 28 (inverse kinematics). Latihan: sebutkan empat parameter utama pada notasi Denavit-Hartenberg yang akan dipelajari di Buku 27. Jawaban: $a, \alpha, d, \theta$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai menurunkan matriks DH di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 26; pengantar langsung ke Buku 27. Rujukan: Craig (2018), Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai kalkulasi matriks DH sebelum memahami jenis sendi R dan P secara fisik.</p>
  </details>
</details>
