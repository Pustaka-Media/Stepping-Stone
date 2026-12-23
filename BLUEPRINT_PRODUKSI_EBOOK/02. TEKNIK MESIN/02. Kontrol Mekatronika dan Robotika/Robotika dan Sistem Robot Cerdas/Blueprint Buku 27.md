<h1>Bahasa Matriks Gerak: Transformasi Homogen dan Denavit-Hartenberg</h1>
<h2>Daftar Bab Buku 27</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas deskripsi posisi dan orientasi dalam ruang 3D: vektor posisi, dot/cross product, matriks rotasi 3x3 (SO(3)), sudut Euler (XYZ/ZYX) dan roll-pitch-yaw, fenomena gimbal lock, pengantar quaternion satuan dan SLERP, transformasi homogen 4x4 (SE(3)) dan invers eksaknya, rantai kinematik terbuka, notasi dan algoritma Denavit-Hartenberg (Standard DH dan perbandingannya dengan Modified DH Craig), forward kinematics manipulator planar 2R/3R, SCARA 4 DOF, silindris/polar, 4-5 DOF, 6 DOF spherical wrist, variasi non-spherical dan 7 DOF, serta verifikasi numerik. TIDAK membahas inverse kinematics (milik Buku 28), tidak membahas kinematika mobile robot (milik Buku 31), dan tidak membahas teori matriks penuh (milik cabang Aljabar di bidang 01 Matematika).</p>
<h2>Daftar Rujukan Utama</h2>
<ol>
  <li><strong>Craig (2018):</strong> Craig, J. J. (2018). <em>Introduction to Robotics: Mechanics and Control</em> (ed. ke-4). Pearson Education. ISBN 978-0-13-348979-8. <a href="https://books.google.com/books/about/Introduction_to_Robotics.html?id=JblZuwAACAAJ">Google Books</a>.</li>
  <li><strong>Siciliano et al. (2010):</strong> Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2010). <em>Robotics: Modelling, Planning and Control</em>. Springer. ISBN 978-1-84628-641-4. <a href="https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC">Google Books</a>.</li>
  <li><strong>Groover (2019):</strong> Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (ed. ke-5). Pearson Education. ISBN 978-0-13-460546-3. <a href="https://books.google.co.id/books?id=utzSswEACAAJ">Google Books</a>.</li>
</ol>
<h2>Ikhtisar Bab</h2>
<ul>
  <li>Bab 1: Orientasi Kinematika Maju dan Batas Cakupan (6 subbab)</li>
  <li>Bab 2: Vektor Posisi dan Kerangka Referensi (5 subbab)</li>
  <li>Bab 3: Matriks Rotasi 3x3 dan Sifat Grup SO(3) (5 subbab)</li>
  <li>Bab 4: Sudut Euler (XYZ/ZYX), Roll-Pitch-Yaw, dan Gimbal Lock (5 subbab)</li>
  <li>Bab 5: Pengantar Quaternion untuk Orientasi 3D (5 subbab)</li>
  <li>Bab 6: Transformasi Homogen 4x4 (5 subbab)</li>
  <li>Bab 7: Rantai Kinematik Terbuka dan Transformasi Antar-Link (5 subbab)</li>
  <li>Bab 8: Notasi dan Algoritma Denavit-Hartenberg (DH) (5 subbab)</li>
  <li>Bab 9: Forward Kinematics Manipulator Planar (2R dan 3R) &amp; SCARA (5 subbab)</li>
  <li>Bab 10: Forward Kinematics Manipulator Spasial 4-5 DOF (5 subbab)</li>
  <li>Bab 11: Forward Kinematics Manipulator 6 DOF dengan Spherical Wrist (5 subbab)</li>
  <li>Bab 12: Variasi Offset Bahu, Non-Spherical Wrist, dan Robot 7 DOF (5 subbab)</li>
  <li>Bab 13: Verifikasi Numerik dan Debugging Model Kinematika (5 subbab)</li>
  <li>Bab 14: Katalog Kesalahan Umum Transformasi dan DH (5 subbab)</li>
  <li>Bab 15: Transformasi Kecepatan dan Arah Gerak Dasar (Pengantar) (5 subbab)</li>
  <li>Bab 16: Studi Kasus Terpadu: Pemodelan DH Lengkap (Kasus 1-2) (5 subbab)</li>
  <li>Bab 17: Studi Kasus Terpadu: Transformasi Sel, Kamera, dan Quaternion (5 subbab)</li>
  <li>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 28 (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Orientasi Kinematika Maju dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan masalah deskripsi pose benda kaku di ruang 3D, manfaat representasi matriks bagi manipulator berantai terbuka, serta batas cakupan buku ini terhadap Buku 26 dan Buku 28.</p>

  <details>
  <summary><h3>A. Pengertian pose: gabungan posisi dan orientasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengertian pose: gabungan posisi dan orientasi dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan pose sebuah benda kaku secara lengkap di ruang 3D menggunakan enam parameter bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi sebagai vektor 3D $\mathbf{p} = [x, y, z]^T$</li>
    <li>Orientasi sebagai matriks rotasi 3x3 atau sudut/quaternion</li>
    <li>Hubungan 6 DOF pada benda kaku bebas</li>
    <li>Notasi kerangka acuan superskrip dan subskrip</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pose kerangka $\{B\}$ relatif terhadap kerangka acuan $\{A\}$ menyatakan letak titik asal sekaligus arah ketiga sumbu ortogonal $\{B\}$ dilihat dari $\{A\}$ (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap vektor dan transformasi dengan label frame jelas: ${}^A\mathbf{p}$ berarti vektor dinyatakan dalam kerangka $\{A\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah kamera dipasang di koordinat $(0,4, 0,2, 1,1)$ m dengan arah hadap vertikal ke bawah; tanpa matriks rotasi, lokasi titik asal saja belum cukup menentukan arah pandang kamera. Latihan: berapa parameter independen minimum untuk menyatakan pose benda kaku 3D? Jawaban: 6 (3 posisi + 3 orientasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ruang vektor abstrak (milik bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung dari kerangka koordinat Buku 26 Bab 13. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua vektor posisi yang masih dinyatakan dalam kerangka referensi berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan forward kinematics vs inverse kinematics</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan forward kinematics vs inverse kinematics dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan masalah penentuan pose TCP dari sudut sendi (Buku 27) dari masalah sebaliknya (Buku 28).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Forward kinematics (FK): input sudut sendi $q \rightarrow$ output pose TCP $T$</li>
    <li>Inverse kinematics (IK): input pose TCP $T \rightarrow$ output sudut sendi $q$</li>
    <li>Keunikan solusi FK pada rantai terbuka</li>
    <li>Multi-solusi dan potensi tak bersolusi pada IK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai kinematik terbuka seri, pemetaan kinematika maju $T = f(\mathbf{q})$ selalu memiliki tepat satu solusi unik untuk setiap vektor sendi $\mathbf{q}$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan FK untuk simulasi, visualisasi, dan verifikasi solusi yang dihasilkan oleh algoritma IK.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan sudut sendi $(\theta_1=30^\circ, \theta_2=45^\circ)$ ke lengan planar 2R menghasilkan tepat satu posisi $(x, y)$. Latihan: mana yang menjadi fokus utama Buku 27? Jawaban: forward kinematics menggunakan transformasi homogen dan Denavit-Hartenberg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi inverse kinematics tertutup maupun numerik (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas terhadap Buku 28. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu titik $(x, y, z)$ selalu menghasilkan satu himpunan sudut sendi unik.</p>
  </details>

  <details>
  <summary><h3>C. Prasyarat aljabar linier dan trigonometri terapan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada prasyarat aljabar linier dan trigonometri terapan dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyegarkan operasi perkalian matriks, transpos, determinan, dan identitas sudut dasar yang dipakai sepanjang buku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian matriks non-komutatif ($AB \ne BA$)</li>
    <li>Invers matriks ortogonal sama dengan transposnya ($R^{-1} = R^T$)</li>
    <li>Fungsi <code>atan2(y, x)</code> dibanding <code>atan(y/x)</code></li>
    <li>Aturan tanda sudut tangan kanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi dasar yang terus dipakai dalam buku ini adalah perkalian matriks 3x3/4x4, transpos, dan identitas $\cos^2\theta + \sin^2\theta = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memeriksa hasil rotasi numerik di kalkulator atau Python, verifikasi mode sudut (derajat vs radian) dan cek selalu bahwa $R^T R = I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk titik di kuadran II $(-1, 1)$, <code>atan(1/-1)</code> memberi $-45^\circ$ (salah kuadran), sedangkan <code>atan2(1, -1)</code> memberi tepat $135^\circ$. Latihan: apa hasil perkalian matriks rotasi dengan transposnya? Jawaban: matriks identitas $I$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian teorema aljabar linier (milik cabang Aljabar di bidang Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal hitung cepat Bab 2 sampai Bab 18. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan perkalian matriks rotasi $R_1 R_2$ menjadi $R_2 R_1$.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi notasi Craig (Modified DH) vs Standard DH</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konvensi notasi craig (modified dh) vs standard dh dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali adanya dua tradisi penempatan frame Denavit-Hartenberg agar pembaca tidak mencampur rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standard DH (Paul / Siciliano): frame menempel di ujung distal link</li>
    <li>Modified DH (Craig): frame menempel di pangkal proksimal link</li>
    <li>Urutan parameter $(a, \alpha, d, \theta)$ pada kedua konvensi</li>
    <li>Kewajiban konsisten memakai satu konvensi per model robot</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini memaparkan prinsip dasar Standard DH secara utama (serta menjelaskan perbandingannya dengan Modified DH Craig) karena urutan transformasi dasar keduanya berbeda (Siciliano et al., 2010; Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyalin tabel DH dari jurnal atau datasheet, selalu periksa apakah baris tersebut memakai konvensi Standard DH atau Modified DH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Standard DH membentuk transformasi $R_z(\theta) T_z(d) T_x(a) R_x(\alpha)$, sedangkan Modified DH memakai $R_x(\alpha) T_x(a) R_z(\theta) T_z(d)$. Latihan: bolehkah mencampur baris Standard DH dan Modified DH dalam satu tabel robot? Jawaban: tidak boleh karena hasil pose TCP akan salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan lengkap diuraikan di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan lintas buku teks. Rujukan: Craig (2018), Bab 3 &amp; Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tabel parameter DH dari internet tanpa mengetahui konvensi frame-nya.</p>
  </details>

  <details>
  <summary><h3>E. Demarkasi Buku 27 terhadap buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada demarkasi buku 27 terhadap buku tetangga dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan posisi Buku 27 dalam seri robotika serta rumpun terkait.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 26: jenis sendi, DOF, ruang kerja, konfigurasi fisik</li>
    <li>Buku 27: matriks rotasi, quaternion, transformasi homogen, DH, FK 4-6 DOF</li>
    <li>Buku 28: inverse kinematics</li>
    <li>Buku 31: kinematika mobile robot (nonholonomik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 27 berfokus penuh pada rantai kinematik terbuka manipulator stasioner menggunakan transformasi homogen dan DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan: Buku 26 -> Buku 27 (FK) -> Buku 28 (IK).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kinematika roda diferensial mobile robot dialihkan ke Buku 31; pembuktian determinan penuh ada di cabang Aljabar bidang Matematika. Latihan: ke buku mana kajian inverse kinematics dirujuk? Jawaban: Buku 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika mobile robot maupun manipulasi paralel tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas cakupan seluruh bab. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pembahasan panjang roda omni/mecanum ke buku rantai terbuka manipulator.</p>
  </details>

  <details>
  <summary><h3>F. Alur verifikasi numerik menggunakan Python/NumPy</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada alur verifikasi numerik menggunakan python/numpy dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kebiasaan memvalidasi penurunan simbolik dengan contoh angka nyata dan cek batas fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan hasil hitung tangan pada sudut istimewa ($0^\circ, 90^\circ, -90^\circ$)</li>
    <li>Pemeriksaan ortonormalitas $R^T R = I$ dan $\det(R) = +1$</li>
    <li>Pemeriksaan baris bawah transformasi homogen $[0, 0, 0, 1]$</li>
    <li>Deteksi kesalahan tanda sinus/kosinus lebih awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pada sudut istimewa dan inspeksi fisik sumbu adalah cara tercepat menangkap kesalahan tabel DH sebelum kode dijalankan pada robot nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji model FK dengan minimal 3 pose uji: posisi nol (home), satu sendi diputar $90^\circ$, dan satu pose gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat seluruh sudut $\theta_i = 0^\circ$ pada robot planar 2R ($L_1=0,5, L_2=0,3$), posisi ujung wajib $(0,8, 0, 0)$ m. Latihan: berapakah nilai determinan wajib bagi setiap matriks rotasi murni? Jawaban: $+1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi komputasi GPU.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh bab latihan dan studi kasus Bab 13-18. Rujukan: Craig (2018), Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai rumus simbolik panjang tanpa menguji satu pun titik pose nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Vektor Posisi dan Kerangka Referensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas deskripsi posisi titik dalam ruang 3D sebagai vektor, pemetaan antar-kerangka paralel, serta operasi titik dan silang untuk geometri sumbu robot.</p>

  <details>
  <summary><h3>A. Representasi vektor posisi 3D dan satuan konsisten</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada representasi vektor posisi 3d dan satuan konsisten dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan posisi titik relatif terhadap suatu frame lengkap dengan notasi superskrip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen vektor ${}^A\mathbf{p} = [p_x, p_y, p_z]^T$</li>
    <li>Vektor satuan sumbu $\hat{\mathbf{x}}_A, \hat{\mathbf{y}}_A, \hat{\mathbf{z}}_A$</li>
    <li>Norma (panjang) vektor $||\mathbf{p}|| = \sqrt{p_x^2 + p_y^2 + p_z^2}$</li>
    <li>Konsistensi meter (m) vs milimeter (mm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor posisi ${}^A\mathbf{p}$ menunjukkan perpindahan lurus dari titik asal kerangka $\{A\}$ menuju titik $P$ dinyatakan dalam sumbu $\{A\}$ (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh komponen panjang dalam satu tabel memiliki satuan seragam (semua meter atau semua milimeter) sebelum menghitung matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik $P$ pada ${}^A\mathbf{p} = [0,3, 0,4, 0]^T$ m memiliki jarak radial $||\mathbf{p}|| = \sqrt{0,09+0,16} = 0,5$ m. Latihan: hitung panjang vektor $[300, 400, 1200]^T$ mm. Jawaban: $1.300$ mm ($1,3$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tensor umum.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi matriks rotasi di Bab 3. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai panjang link dalam meter dengan offset TCP dalam milimeter.</p>
  </details>

  <details>
  <summary><h3>B. Translasi murni antar-kerangka sejajar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada translasi murni antar-kerangka sejajar dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koordinat suatu titik pada kerangka acuan lain bila kedua kerangka hanya bergeser tanpa rotasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan ${}^A\mathbf{p} = {}^B\mathbf{p} + {}^A\mathbf{p}_{B\text{org}}$</li>
    <li>Penafsiran geometris vektor asal ${}^A\mathbf{p}_{B\text{org}}$</li>
    <li>Sifat invers translasi</li>
    <li>Contoh sederhana sensor di atas meja kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika orientasi $\{B\}$ identik dengan $\{A\}$, konversi posisi cukup menggunakan penjumlahan vektor biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi letak asal $\{B\}$ di dalam $\{A\}$ lalu tambahkan vektor titik lokal yang diukur di $\{B\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: asal meja $\{B\}$ di $[1,0, 0,5, 0,8]^T$ m relatif dunia $\{A\}$. Benda di $[0,2, 0,1, 0]^T$ m pada meja berada di $[1,2, 0,6, 0,8]^T$ m pada dunia. Latihan: bila benda di $[0,5, 0,2, 0]^T$ di meja yang sama, berapa posisinya di dunia? Jawaban: $[1,5, 0,7, 0,8]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila kedua kerangka saling berputar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan penggabungan rotasi+translasi Bab 6. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan alih-alih menjumlahkan vektor posisi asal kerangka.</p>
  </details>

  <details>
  <summary><h3>C. Hasil kali titik (dot product) dan proyeksi sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada hasil kali titik (dot product) dan proyeksi sumbu dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai dot product untuk menghitung proyeksi vektor dan sudut antar-sumbu sendi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\mathbf{a} \cdot \mathbf{b} = a_x b_x + a_y b_y + a_z b_z = ||\mathbf{a}||\,||\mathbf{b}||\cos\theta$</li>
    <li>Uji ortogonalitas ($\mathbf{a} \cdot \mathbf{b} = 0$)</li>
    <li>Proyeksi komponen sepanjang sumbu satuan</li>
    <li>Pembangunan elemen matriks rotasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap elemen matriks rotasi sebenarnya adalah hasil kali titik (kosinus arah) antara pasangan vektor satuan dua kerangka (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi vektor ke panjang 1 terlebih dahulu sebelum menafsirkan dot product langsung sebagai $\cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbf{a} = [1, 0, 0]^T$ dan $\mathbf{b} = [0, 1, 0]^T$ memberi $\mathbf{a}\cdot\mathbf{b} = 0$ (tegak lurus $90^\circ$). Latihan: hitung dot product $[2, 3, -1]^T$ dan $[1, 0, 2]^T$. Jawaban: $2(1) + 3(0) + (-1)(2) = 0$ (tegak lurus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang hasil kali dalam abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari ortonormalitas kolom matriks rotasi Bab 3. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dot product selalu memberi nilai sudut langsung tanpa fungsi <code>acos</code>.</p>
  </details>

  <details>
  <summary><h3>D. Hasil kali silang (cross product) dan sumbu ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada hasil kali silang (cross product) dan sumbu ortogonal dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk sumbu ketiga kerangka tangan kanan dari dua sumbu satuan yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\mathbf{a} \times \mathbf{b}$ memakai determinan 3x3</li>
    <li>Sifat anti-komutatif ($\mathbf{a} \times \mathbf{b} = -\mathbf{b} \times \mathbf{a}$)</li>
    <li>Menjamin aturan tangan kanan $\hat{\mathbf{z}} = \hat{\mathbf{x}} \times \hat{\mathbf{y}}$</li>
    <li>Membangun sumbu Y dalam prosedur Denavit-Hartenberg</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross product menghasilkan vektor yang tegak lurus terhadap bidang kedua vektor masukan dan mematuhi kaidah tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam penetapan frame DH, sesudah sumbu $\hat{\mathbf{z}}$ dan $\hat{\mathbf{x}}$ ditetapkan, selalu hitung $\hat{\mathbf{y}} = \hat{\mathbf{z}} \times \hat{\mathbf{x}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $[1, 0, 0]^T \times [0, 1, 0]^T = [0, 0, 1]^T$. Jika dibalik, $[0, 1, 0]^T \times [1, 0, 0]^T = [0, 0, -1]^T$. Latihan: hitung $\hat{\mathbf{z}} \times \hat{\mathbf{x}}$. Jawaban: $\hat{\mathbf{y}}$ ($[0, 1, 0]^T$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar luar (exterior algebra).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam konstruksi sumbu Bab 8. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\hat{\mathbf{x}} \times \hat{\mathbf{z}}$ saat mencari $\hat{\mathbf{y}}$ sehingga menghasilkan kerangka tangan kiri.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aturan visual kerangka frame lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan aturan visual kerangka frame lokal dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantapkan disiplin menggambar tiga panah warna baku (Merah=X, Hijau=Y, Biru=Z) sebelum menulis matriks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi RGB untuk sumbu XYZ di simulator robot</li>
    <li>Aturan memeriksa keortogonalan dan panjang satuan</li>
    <li>Pemisahan titik asal vs arah sumbu</li>
    <li>Persiapan memasuki matriks rotasi 3x3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi warna standar perangkat lunak robotika (RGB = XYZ) membantu memeriksa keselarasan frame secara visual dalam hitungan detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: arahkan telunjuk kanan ke panah merah (X), jari tengah ke hijau (Y), pastikan ibu jari menunjuk panah biru (Z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika panah biru menunjuk keluar ke bawah sementara merah ke kanan, hijau harus menunjuk masuk menjauh dari pengamat. Latihan: sebutkan warna standar sumbu X, Y, Z pada simulator. Jawaban: merah (X), hijau (Y), biru (Z).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman grafik OpenGL.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 3 mengenai matriks rotasi 3x3. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar panah sumbu Y sembarangan hanya agar tampak rapi di kertas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Matriks Rotasi 3x3 dan Sifat Grup SO(3)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan representasi orientasi 3D menggunakan matriks rotasi ortonormal, tiga rotasi dasar terhadap sumbu X/Y/Z, serta sifat invers dan komposisi rotasi.</p>

  <details>
  <summary><h3>A. Konstruksi matriks rotasi dari vektor satuan kolom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konstruksi matriks rotasi dari vektor satuan kolom dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks ${}^A_B R$ dengan menempatkan sumbu satuan $\{B\}$ sebagai tiga kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti kolom: proyeksi $\hat{\mathbf{x}}_B, \hat{\mathbf{y}}_B, \hat{\mathbf{z}}_B$ di dalam $\{A\}$</li>
    <li>Arti baris: proyeksi $\hat{\mathbf{x}}_A, \hat{\mathbf{y}}_A, \hat{\mathbf{z}}_A$ di dalam $\{B\}$</li>
    <li>Sifat ortonormal: tiap kolom berpanjang 1 dan saling tegak lurus</li>
    <li>Determinan $\det(R) = +1$ (bukan refleksi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks rotasi 3x3 adalah anggota grup ortogonal khusus $SO(3)$: memenuhi $R^T R = I$ dan $\det(R) = +1$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membangun ${}^A_B R$, tulis vektor satuan sumbu X, Y, Z milik $\{B\}$ dalam koordinat $\{A\}$ secara berturut-turut pada kolom 1, 2, dan 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\{B\}$ identik dengan $\{A\}$, ${}^A_B R = I_{3\times 3}$. Bila $\{B\}$ diputar $90^\circ$ mengelilingi Z, kolom 1 menjadi $[0, 1, 0]^T$, kolom 2 $[-1, 0, 0]^T$, kolom 3 $[0, 0, 1]^T$. Latihan: apa makna jika $\det(R) = -1$? Jawaban: refleksi (cermin/tangan kiri), bukan rotasi benda kaku valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori grup Lie $so(3)$ lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C-D menuju rotasi dasar Bab 3.B. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sumbu sebagai baris alih-alih kolom sehingga menghasilkan matriks inversnya.</p>
  </details>

  <details>
  <summary><h3>B. Tiga matriks rotasi dasar: $R_x(\alpha), R_y(\beta), R_z(\gamma)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada tiga matriks rotasi dasar: $r_x(\alpha), r_y(\beta), r_z(\gamma)$ dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis dan menghitung langsung matriks rotasi elementer terhadap masing-masing sumbu kartesius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$R_z(\theta)$ menjaga sumbu Z tetap (`[0,0,1]`)</li>
    <li>$R_x(\alpha)$ menjaga sumbu X tetap (`[1,0,0]`)</li>
    <li>$R_y(\beta)$ menjaga sumbu Y tetap (perhatikan tanda `-sin` di baris 3 kolom 1)</li>
    <li>Evaluasi pada sudut istimewa $0^\circ, \pm 90^\circ, 180^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga rotasi dasar menjadi balok penyusun seluruh komposisi orientasi 3D dan parameter DH (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu baris dan kolom sumbu yang diputar harus berisi `1` di diagonal dan `0` di elemen lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $R_z(90^\circ)$, vektor $[1, 0, 0]^T$ berputar ke $[0, 1, 0]^T$. Pada $R_y(90^\circ)$, $[0, 0, 1]^T$ berputar ke $[1, 0, 0]^T$ dan $[1, 0, 0]^T$ berputar ke $[0, 0, -1]^T$. Latihan: ke mana vektor $[0, 1, 0]^T$ pergi saat dikenai $R_x(90^\circ)$? Jawaban: $[0, 0, 1]^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rotasi Rodrigues sumbu sembarang secara rinci (di Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada transformasi homogen Bab 6. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan tanda minus pada elemen $\sin\beta$ di matriks $R_y(\beta)$.</p>
  </details>

  <details>
  <summary><h3>C. Invers rotasi memakai transpos (${}^B_A R = {}^A_B R^T$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada invers rotasi memakai transpos (${}^b_a r = {}^a_b r^t$) dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membalik arah referensi orientasi secara instan tanpa menghitung invers matriks umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keuntungan komputasi: $R^{-1} = R^T$ selalu eksak untuk $SO(3)$</li>
    <li>Bukti singkat dari sifat ortonormal kolom</li>
    <li>Pemetaan balik vektor ${}^B\mathbf{p} = {}^A_B R^T \, {}^A\mathbf{p}$</li>
    <li>Penggunaan praktis untuk membaca sensor di tool</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua kolom dan baris matriks rotasi saling tegak lurus berpanjang 1, membalik orientasi cukup menukar baris dan kolom (transpos).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang superskrip/subskrip saat melakukan transpos agar mudah melacak arah transformasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ${}^A_B R$ memetakan sumbu X ke Y ($[0,1,0]^T$ di kolom 1), maka transposnya ${}^B_A R$ memetakan Y ke X. Latihan: bila $R = R_z(30^\circ)$, matriks apa yang sama dengan $R^T$? Jawaban: $R_z(-30^\circ)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi matriks penskalaan atau geser umum.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung invers transformasi homogen Bab 6.C. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan algoritma eliminasi Gauss lambat hanya untuk menginvers matriks rotasi.</p>
  </details>

  <details>
  <summary><h3>D. Komposisi rotasi: fixed frame vs current frame</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada komposisi rotasi: fixed frame vs current frame dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan urutan perkalian matriks yang benar (pre-multiplication vs post-multiplication).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rotasi terhadap sumbu tetap (fixed/world): kalikan di kiri (pre-multiply)</li>
    <li>Rotasi terhadap sumbu bergerak (current/body): kalikan di kanan (post-multiply)</li>
    <li>Bukti sifat non-komutatif lewat eksperimen benda nyata</li>
    <li>Aplikasi langsung pada urutan Euler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian $R_1 R_2$ berarti memutar terhadap kerangka bergerak (current frame), sedangkan $R_2 R_1$ berarti memutar terhadap kerangka tetap (fixed frame) (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengalikan, selalu tanyakan: rotasi kedua dilakukan terhadap sumbu ruangan tetap atau terhadap sumbu lokal benda yang baru saja ikut berputar?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar buku $90^\circ$ di Z lalu $90^\circ$ di X lokal menghasilkan orientasi berbeda dari memutar $90^\circ$ di X lokal dulu baru $90^\circ$ di Z. Latihan: bila rotasi berurutan selalu mengikuti sumbu lokal robot (seperti sendi berantai), di sisi mana matriks baru dikalikan? Jawaban: di sebelah kanan (post-multiply).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar operator infinitesimal.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk Bab 4 (Euler/RPY) dan Bab 8 (DH). Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pre/post multiplication sehingga arah alat terputar ke sumbu yang salah.</p>
  </details>

  <details>
  <summary><h3>E. Redundansi 9 elemen untuk 3 derajat kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada redundansi 9 elemen untuk 3 derajat kebebasan dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyadari mengapa 9 angka pada matriks rotasi hanya mewakili 3 kebebasan independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sembilan elemen dibatasi 6 persamaan kendala ortonormal ($3$ panjang satuan + $3$ tegak lurus)</li>
    <li>Sisa derajat kebebasan: $9 - 6 = 3$ DOF</li>
    <li>Keunggulan matriks: tidak ada singularitas representasi</li>
    <li>Kelemahan matriks: boros memori dan sulit dibayangkan operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat ortonormal memaksa matriks rotasi 3x3 menyisakan tepat 3 kebebasan, sekaligus bebas dari masalah gimbal lock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat melakukan integrasi numerik jangka panjang, re-ortogonalisasi matriks secara berkala agar drift pembulatan tidak merusak sifat $R^T R = I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika error pembulatan membuat panjang kolom 1 menjadi $1,002$, jarak titik yang ditransformasikan ikut memanjang 0,2%. Latihan: berapa banyak persamaan kendala pada matriks rotasi 3x3? Jawaban: 6 persamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma dekomposisi polar.</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi untuk mempelajari representasi ringkas Bab 4 (Euler/RPY) dan Bab 5 (quaternion). Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi linier elemen-demi-elemen dua matriks rotasi secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sudut Euler (XYZ/ZYX), Roll-Pitch-Yaw, dan Gimbal Lock</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas representasi orientasi 3 parameter yang akrab dipakai operator teach pendant robot beserta masalah singularitas gimbal lock.</p>

  <details>
  <summary><h3>A. Konvensi Roll-Pitch-Yaw (fixed XYZ) vs Euler ZYX (current)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konvensi roll-pitch-yaw (fixed xyz) vs euler zyx (current) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi matematis antara urutan RPY sumbu tetap dan Euler ZYX sumbu lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RPY: putar X tetap ($\gamma$, roll), lalu Y tetap ($\beta$, pitch), lalu Z tetap ($\alpha$, yaw)</li>
    <li>Hasil perkalian pre-multiply RPY: $R_z(\alpha) R_y(\beta) R_x(\gamma)$</li>
    <li>Euler ZYX: putar Z lokal ($\alpha$), lalu Y lokal ($\beta$), lalu X lokal ($\gamma$)</li>
    <li>Hasil perkalian post-multiply identik: $R_z(\alpha) R_y(\beta) R_x(\gamma)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan rotasi fixed X-Y-Z (RPY) menghasilkan matriks akhir yang persis sama dengan urutan current Z-Y-X (Euler ZYX) (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan secara eksplisit nama konvensi urutan dan satuan (derajat/radian) saat menukar nilai sudut antar-merek robot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merek A menggunakan ZYX, merek B menggunakan XYZ; memasukkan tiga angka sudut yang sama langsung ke kedua robot akan menghasilkan arah obor las berbeda. Latihan: tuliskan urutan perkalian matriks untuk Euler ZYX lokal $(\alpha, \beta, \gamma)$. Jawaban: $R_z(\alpha) R_y(\beta) R_x(\gamma)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seluruh 24 konvensi sudut Euler.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.D. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin angka Rx, Ry, Rz antar-merek robot tanpa menyamakan konvensi urutan Euler.</p>
  </details>

  <details>
  <summary><h3>B. Ekstraksi sudut Euler ZYX dari matriks rotasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ekstraksi sudut euler zyx dari matriks rotasi dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus balik mencari $(\alpha, \beta, \gamma)$ dari elemen-elemen matriks $R$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\beta = \text{atan2}(-r_{31}, \sqrt{r_{11}^2 + r_{21}^2})$</li>
    <li>$\alpha = \text{atan2}(r_{21}/\cos\beta, r_{11}/\cos\beta)$</li>
    <li>$\gamma = \text{atan2}(r_{32}/\cos\beta, r_{33}/\cos\beta)$</li>
    <li>Pilihan dua cabang tanda akar ($\cos\beta > 0$ vs $< 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstraksi sudut memerlukan fungsi <code>atan2</code> agar tanda kuadran tepat di seluruh rentang $(-180^\circ, +180^\circ]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah $\sqrt{r_{11}^2 + r_{21}^2} \approx 0$ (mendekati singularitas $\beta = \pm 90^\circ$) sebelum membagi dengan $\cos\beta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pose identitas $I_{3\times 3}$, $r_{31}=0, r_{11}=1, r_{21}=0, r_{32}=0, r_{33}=1 \Rightarrow (\alpha, \beta, \gamma) = (0^\circ, 0^\circ, 0^\circ)$. Latihan: apa yang terjadi pada penyebut rumus $\alpha$ dan $\gamma$ saat $\beta = 90^\circ$? Jawaban: $\cos 90^\circ = 0$ (pembagian nol / gimbal lock).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi singular numerik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna untuk membaca balik matriks FK ke format teach pendant. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>asin(-r31)</code> saja tanpa memantau cabang $\beta > 90^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena gimbal lock (singularitas representasi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada fenomena gimbal lock (singularitas representasi) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa seluruh representasi 3 sudut pasti mengalami kehilangan 1 DOF di titik tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $\beta = +90^\circ$ pada ZYX, sumbu Z awal dan X akhir berhimpit sejajar</li>
    <li>Hanya jumlah/selisih $(\alpha - \gamma)$ yang dapat ditentukan unik</li>
    <li>Dampak pada interpolasi orientasi robot (putaran tiba-tiba liar)</li>
    <li>Solusi industri: gunakan quaternion atau matriks di dalam kontroler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gimbal lock bukan kerusakan mekanis motor, melainkan singularitas koordinat akibat memaksa ruang orientasi 3D digambarkan oleh hanya 3 angka sudut (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji $\beta = \pm 90^\circ$, tetapkan satu sudut konvensi (mis. $\alpha = 0$) lalu hitung sudut pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $\beta = 90^\circ$ pada ZYX, mengubah $(\alpha=10^\circ, \gamma=20^\circ)$ menjadi $(\alpha=40^\circ, \gamma=50^\circ)$ menghasilkan matriks orientasi fisik yang persis sama. Latihan: mengapa gimbal lock mengganggu interpolasi lintasan? Jawaban: dua sudut melompat besar untuk perubahan orientasi kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme giroskop pesawat.</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi langsung menuju quaternion pada Bab 5. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan motor sendi saat alat berputar aneh melintasi pitch tepat $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi axis-angle (sumbu-sudut) dan rumus Rodrigues</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konvensi axis-angle (sumbu-sudut) dan rumus rodrigues dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami rotasi sebesar sudut $\theta$ mengelilingi satu vektor sumbu satuan sembarang $\hat{\mathbf{k}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema rotasi Euler: setiap orientasi dicapai lewat 1 rotasi sumbu-sudut</li>
    <li>Parameter 4 angka $(\hat{\mathbf{k}}, \theta)$</li>
    <li>Rumus Rodrigues membentuk matriks rotasi $R(\hat{\mathbf{k}}, \theta)$</li>
    <li>Jembatan konseptual langsung menuju quaternion</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi sumbu-sudut ($\hat{\mathbf{k}}, \theta$) bersifat intuitif dan menjadi asal-usul geometris pembentukan quaternion satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan vektor sumbu $\hat{\mathbf{k}}$ selalu berpanjang 1 ($||\hat{\mathbf{k}}||=1$), lalu gunakan rumus Rodrigues: $R(\hat{\mathbf{k}}, \theta) = I + \sin\theta\,[\hat{\mathbf{k}}]_\times + (1 - \cos\theta)\,[\hat{\mathbf{k}}]_\times^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi $90^\circ$ mengelilingi $\hat{\mathbf{k}} = [0, 0, 1]^T$ menghasilkan matriks $R_z(90^\circ)$. Latihan: berapa sudut putar pada matriks rotasi identitas? Jawaban: $\theta = 0^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logaritma matriks $SO(3)$ secara abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju quaternion di Bab 5. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi vektor sumbu $\hat{\mathbf{k}}$ sebelum menghitung matriks rotasi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan konvensi sudut antar-vendor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan perbandingan konvensi sudut antar-vendor dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyadari pentingnya dokumentasi konvensi Euler (ZYX, XYZ, ZYZ) saat bertukar data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ZYX (RPY): lazim pada kontroler industri tertentu dan robot bergerak</li>
    <li>ZYZ: umum pada pergelangan bola klasik (spherical wrist)</li>
    <li>Catatan singkat konversi antar-konvensi selalu lewat matriks $R$ 3x3</li>
    <li>Larangan mengonversi angka langsung tanpa matriks perantara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengubah orientasi dari satu konvensi Euler ke konvensi lain, selalu ubah ke matriks rotasi $R$ terlebih dahulu lalu ekstrak kembali ke konvensi tujuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur: `Euler A -> Matriks R -> Euler B`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data CAD memakai XYZ sedangkan robot memakai ZYX; ubah XYZ ke $R$, lalu ekstrak ZYX dari $R$. Latihan: apa tujuan memakai matriks $R$ sebagai perantara konversi? Jawaban: matriks $R$ unik dan independen dari pilihan urutan sudut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daftar sintaks semua merek robot.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka quaternion Bab 5. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai $(R_x, R_y, R_z)$ tanpa mengecek definisi urutan sumbu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengantar Quaternion untuk Orientasi 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan quaternion satuan (4 angka dengan 1 kendala panjang) sebagai representasi orientasi bebas gimbal lock yang dipakai luas di ROS, simulator, dan kontroler modern.</p>

  <details>
  <summary><h3>A. Definisi quaternion satuan dari sumbu-sudut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada definisi quaternion satuan dari sumbu-sudut dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi $(\hat{\mathbf{k}}, \theta)$ menjadi quaternion satuan $q = [w, x, y, z]$ tanpa salah faktor setengah sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian skalar $w = \cos(\theta/2)$</li>
    <li>Bagian vektor $[x, y, z] = \hat{\mathbf{k}} \sin(\theta/2)$</li>
    <li>Kendala norma satuan: $w^2 + x^2 + y^2 + z^2 = 1$</li>
    <li>Urutan penulisan `[w, x, y, z]` vs `[x, y, z, w]`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quaternion satuan memetakan rotasi sumbu-sudut menggunakan setengah sudut $\theta/2$ sehingga bebas dari singularitas gimbal lock (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah perangkat lunak memakai urutan skalar-di-depan (`w, x, y, z`) atau skalar-di-belakang (`x, y, z, w`) seperti pada beberapa pustaka ROS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi $90^\circ$ pada sumbu Z ($\hat{\mathbf{k}}=[0,0,1]^T$) memiliki $\theta/2 = 45^\circ$, sehingga $w = \cos 45^\circ \approx 0,7071$ dan $z = \sin 45^\circ \approx 0,7071$ (`[0,7071, 0, 0, 0,7071]`). Latihan: hitung quaternion rotasi $180^\circ$ pada sumbu X. Jawaban: $[0, 1, 0, 0]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar bilangan hiperkompleks abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung dari Bab 4.D. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sudut penuh $\theta$ alih-alih $\theta/2$ saat membentuk quaternion.</p>
  </details>

  <details>
  <summary><h3>B. Komposisi dan invers quaternion (konjugat)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada komposisi dan invers quaternion (konjugat) dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan dua rotasi melalui perkalian Hamilton dan membalik rotasi menggunakan konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invers quaternion satuan = konjugat: $q^* = [w, -x, -y, -z]$</li>
    <li>Sifat penutup: $q \otimes q^* = [1, 0, 0, 0]$</li>
    <li>Komposisi non-komutatif $q_1 \otimes q_2$</li>
    <li>Sifat penutup ganda ($q$ dan $-q$ mewakili orientasi fisik yang sama)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $q$ dan $-q$ menghasilkan rotasi 3D identik, saat interpolasi selalu pilih jalur terpendek dengan memeriksa tanda $q_1 \cdot q_2 \ge 0$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung invers rotasi dari quaternion satuan, cukup balik tanda ketiga komponen vektor $(x, y, z)$ dan biarkan skalar $w$ tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invers dari $q = [0,7071, 0, 0, 0,7071]$ adalah $q^* = [0,7071, 0, 0, -0,7071]$ (rotasi $-90^\circ$ di Z). Latihan: orientasi fisik apa yang diwakili oleh $q = [-1, 0, 0, 0]$? Jawaban: sama dengan $[1, 0, 0, 0]$ (tanpa rotasi / identitas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi SIMD perkalian quaternion.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 3.C-D untuk matriks rotasi. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $q$ dan $-q$ adalah dua orientasi berbeda hingga robot berputar memutar $360^\circ$ saat interpolasi.</p>
  </details>

  <details>
  <summary><h3>C. Konversi quaternion ke matriks rotasi 3x3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konversi quaternion ke matriks rotasi 3x3 dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah quaternion satuan menjadi matriks $R$ agar dapat dimasukkan ke transformasi homogen 4x4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus standar elemen matriks dari $(w, x, y, z)$</li>
    <li>Wajib normalisasi $q$ terlebih dahulu bila hasil pembulatan</li>
    <li>Uji hasil pada rotasi identitas dan $90^\circ$</li>
    <li>Konsistensi dengan aturan tangan kanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quaternion menyimpan hanya 4 angka (hemat memori), namun sering diubah kembali ke matriks 3x3 untuk perkalian berantai DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan elemen matriks $R(q)$ dengan diagonal $[1-2(y^2+z^2),\; 1-2(x^2+z^2),\; 1-2(x^2+y^2)]$ serta luar diagonal $r_{12}=2(xy-wz)$, $r_{13}=2(xz+wy)$, $r_{21}=2(xy+wz)$, $r_{23}=2(yz-wx)$, $r_{31}=2(xz-wy)$, $r_{32}=2(yz+wx)$, lalu verifikasi $R^T R = I$ dan $\det(R) = +1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan $q = [0,7071, 0, 0, 0,7071]$ menghasilkan $r_{11} = 1 - 2(0,5) = 0$, $r_{12} = -2(0,5) = -1$, $r_{21} = 2(0,5) = 1$, $r_{22} = 0$, persis matriks $R_z(90^\circ)$. Latihan: apa hasil konversi $q = [1, 0, 0, 0]$? Jawaban: matriks identitas $I_{3\times 3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Shepperd cabang stabil numerik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.A ke Bab 6 (transformasi homogen). Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi quaternion sebelum mengubahnya ke matriks rotasi.</p>
  </details>

  <details>
  <summary><h3>D. Interpolasi halus orientasi (pengantar SLERP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada interpolasi halus orientasi (pengantar slerp) dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami keunggulan Spherical Linear Interpolation dibanding interpolasi sudut Euler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan sudut konstan pada lintasan terpendek di bola satuan</li>
    <li>Menghindari lengkungan aneh dan gimbal lock saat rotasi TCP</li>
    <li>Pemeriksaan tanda dot product agar tidak memutar jalur panjang</li>
    <li>Penggunaan praktis pada lintasan robot industri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLERP menginterpolasi sepanjang busur lingkaran besar pada bola satuan 4D sehingga perubahan orientasi terasa halus dan seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa $q_1 \cdot q_2$: bila negatif, ganti $q_2 \leftarrow -q_2$ agar mengambil busur terpendek; lalu hitung $\text{SLERP}(q_1, q_2; t) = \frac{\sin((1-t)\Omega)}{\sin\Omega}q_1 + \frac{\sin(t\Omega)}{\sin\Omega}q_2$ dengan $\cos\Omega = q_1 \cdot q_2$ ($0 \le t \le 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berpindah dari sudut $+170^\circ$ ke $-170^\circ$ lewat SLERP hanya menempuh busur $20^\circ$, bukan berputar $340^\circ$ memutar balik. Latihan: mengapa interpolasi linier Euler kurang baik untuk gerak robot? Jawaban: kecepatan sudut tidak seragam dan rawan melintasi gimbal lock.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian geometri kuaternion di manifold $S^3$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan praktis Bab 4.C. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak membalik tanda $q_2$ saat dot product negatif hingga robot berputar satu lingkaran penuh.</p>
  </details>

  <details>
  <summary><h3>E. Kapan memakai matriks, Euler, atau quaternion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kapan memakai matriks, euler, atau quaternion dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih representasi orientasi paling tepat sesuai kebutuhan pengguna, hitung, dan penyimpanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks 3x3: paling nyaman untuk perkalian berantai dan aljabar DH</li>
    <li>Euler/RPY: paling ramah dibaca manusia di layar teach pendant</li>
    <li>Quaternion: terbaik untuk penyimpanan ringkas, interpolasi halus, dan ROS</li>
    <li>Konversi aman di batas antarmuka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga representasi mendeskripsikan ruang orientasi $SO(3)$ yang sama; insinyur mahir memilih alat paling sesuai di tiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan quaternion/matriks untuk hitung internal dan tampilkan Euler/RPY hanya pada antarmuka operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ROS mengirim pesan pose sebagai `[x, y, z]` + quaternion `[x, y, z, w]`, lalu diubah ke matriks 4x4 saat menghitung rantai kinematika. Latihan: representasi mana yang paling tahan gimbal lock dan paling hemat angka? Jawaban: quaternion satuan (4 angka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dual quaternion secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian orientasi murni dan membuka transformasi homogen 4x4 di Bab 6. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai representasi Euler untuk menghitung perkalian orientasi berantai puluhan kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Transformasi Homogen 4x4</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan rotasi 3x3 dan translasi 3x1 ke dalam satu matriks tunggal 4x4 agar rantai kinematik manipulator dapat dihitung hanya lewat perkalian matriks.</p>

  <details>
  <summary><h3>A. Struktur matriks transformasi homogen ${}^A_B T$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada struktur matriks transformasi homogen ${}^a_b t$ dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan matriks blok 4x4 dan menjelaskan fungsi keempat sub-blok penyusunnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok rotasi ${}^A_B R$ ($3\times 3$) di kiri atas</li>
    <li>Vektor posisi asal ${}^A\mathbf{p}_{B\text{org}}$ ($3\times 1$) di kanan atas</li>
    <li>Baris perspektif $[0, 0, 0]$ di kiri bawah</li>
    <li>Faktor skala `1` di kanan bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks transformasi homogen $T \in SE(3)$ menyatukan rotasi dan translasi menjadi satu operasi linier tunggal: ${}^A\mathbf{P} = {}^A_B T\, {}^B\mathbf{P}$ dengan vektor posisi homogen $[x, y, z, 1]^T$ (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mentransformasikan vektor arah murni (tanpa pergeseran), gunakan angka `0` di baris keempat (`[vx, vy, vz, 0]^T`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik lokal $[1, 0, 0, 1]^T$ pada $\{B\}$ yang hanya digeser $[2, 3, 4]^T$ ($R=I$) menghasilkan $[3, 3, 4, 1]^T$. Latihan: apa fungsi angka `1` pada posisi kanan bawah matriks homogen? Jawaban: mempertahankan komponen translasi dan skala seragam saat dikalikan titik posisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi proyeksi perspektif kamera.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2 dan Bab 3 dalam satu alat utama. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan vektor translasi di baris bawah alih-alih kolom kanan pada notasi kolom.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi titik dan perkalian berantai (chaining)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada transformasi titik dan perkalian berantai (chaining) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan beberapa transformasi berurutan seperti `World -> Base -> Tool` dalam satu perkalian matriks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pembatalan indeks berdekatan: ${}^A_C T = {}^A_B T\, {}^B_C T$</li>
    <li>Visualisasi grafik kerangka (transform tree)</li>
    <li>Penerapan berantai untuk seluruh sendi robot $T_0^n = T_0^1 T_1^2 \dots T_{n-1}^n$</li>
    <li>Urutan membaca dari kanan ke kiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelebihan utama notasi ${}^A_B T$ adalah pembatalan diagonal otomatis antara subskrip kiri dan superskrip kanan yang sama (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks berurutan dari kerangka paling pangkal di kiri menuju kerangka paling ujung di kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ${}^W_B T$ memposisikan robot di dunia dan ${}^B_E T$ memposisikan flange di base, maka pose flange di dunia adalah ${}^W_E T = {}^W_B T\, {}^B_E T$. Latihan: tuliskan rumus mencari pose TCP di dunia dari ${}^W_B T, {}^B_E T, {}^E_{\text{TCP}} T$. Jawaban: ${}^W_{\text{TCP}} T = {}^W_B T\, {}^B_E T\, {}^E_{\text{TCP}} T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pohon ROS TF2 rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi aljabar bagi seluruh forward kinematics Bab 9-12. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan perkalian menjadi ${}^B_E T\, {}^W_B T$.</p>
  </details>

  <details>
  <summary><h3>C. Invers matriks transformasi homogen tanpa eliminasi Gauss</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada invers matriks transformasi homogen tanpa eliminasi gauss dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ${}^B_A T = ({}^A_B T)^{-1}$ secara cepat dan eksak memanfaatkan struktur blok $SE(3)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok rotasi diinvers menjadi $R^T$</li>
    <li>Blok translasi menjadi $-R^T \mathbf{p}$</li>
    <li>Baris bawah tetap $[0, 0, 0, 1]$</li>
    <li>Verifikasi ${}^A_B T\, {}^B_A T = I_4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus invers eksak: $\begin{bmatrix} R &amp; \mathbf{p} \\ \mathbf{0}^T &amp; 1 \end{bmatrix}^{-1} = \begin{bmatrix} R^T &amp; -R^T \mathbf{p} \\ \mathbf{0}^T &amp; 1 \end{bmatrix}$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menulis $-\mathbf{p}$ begitu saja di blok kanan atas; vektor asal wajib diputar dulu oleh $-R^T$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $R = I$ dan $\mathbf{p} = [2, 3, 0]^T$, maka inversnya memiliki blok translasi $[-2, -3, 0]^T$. Jika $R = R_z(90^\circ)$ dan $\mathbf{p} = [1, 0, 0]^T$, maka $-R^T \mathbf{p} = [0, 1, 0]^T$. Latihan: apakah rumus $-\mathbf{p}$ saja benar saat $R \ne I$? Jawaban: salah, wajib dikalikan $-R^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pseudoinvers Moore-Penrose.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam persamaan rantai tertutup sederhana Bab 6.D. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira invers translasi cukup mengganti tanda $\mathbf{p}$ menjadi $-\mathbf{p}$ ketika ada rotasi.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan persamaan transformasi (mencari frame tak diketahui)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menyelesaikan persamaan transformasi (mencari frame tak diketahui) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan invers homogen untuk menemukan lokasi kamera, meja kerja, atau offset tool.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis persamaan siklus tertutup dua jalur menuju objek sama</li>
    <li>Isolasi matriks yang dicari lewat perkalian invers di kiri/kanan</li>
    <li>Contoh: mencari ${}^B_{\text{obj}} T$ dari data kamera tetap</li>
    <li>Contoh: mencari ${}^E_{\text{TCP}} T$ dari kalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram loop transformasi memungkinkan insinyur menyelesaikan satu transformasi tak diketahui jika semua transformasi lain di siklus tersebut diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis jalur 1 = jalur 2, lalu kalikan invers matriks di kiri atau kanan satu per satu sampai target berdiri sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ${}^W_B T\, {}^B_E T\, {}^E_C T = {}^W_O T$, maka pose kamera relatif flange adalah ${}^E_C T = ({}^B_E T)^{-1} ({}^W_B T)^{-1} {}^W_O T$. Latihan: bila ${}^A_B T\, {}^B_C T = {}^A_C T$, nyatakan ${}^B_C T$. Jawaban: ${}^B_C T = ({}^A_B T)^{-1} {}^A_C T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode hand-eye calibration optimasi AX=XB.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan penting dalam integrasi sel visi. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan invers di sisi yang salah (kiri padahal seharusnya kanan) karena menganggap matriks komutatif.</p>
  </details>

  <details>
  <summary><h3>E. Contoh numerik lengkap perkalian 2 transformasi 4x4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada contoh numerik lengkap perkalian 2 transformasi 4x4 dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih ketelitian hitung tangan untuk transformasi gabungan rotasi dan translasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$T_1 = \text{Rot}_z(90^\circ)\,\text{Trans}_x(2)$</li>
    <li>$T_2 = \text{Trans}_x(3)$</li>
    <li>Perkalian $T_1 T_2$ untuk mendapatkan pose ujung</li>
    <li>Interpretasi geometris hasil posisi $(0, 5, 0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung contoh 4x4 sederhana secara manual membangun ketajaman membaca arti fisik setiap angka di dalam kolom kanan matriks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan sub-blok $R_1 R_2$ dan hitung $\mathbf{p} = R_1 \mathbf{p}_2 + \mathbf{p}_1$ untuk menghemat waktu dibanding mengalikan 16 elemen mentah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T_1 = R_z(90^\circ)$ dengan $\mathbf{p}_1 = [0, 2, 0]^T$ dan $T_2 = I$ dengan $\mathbf{p}_2 = [3, 0, 0]^T$, maka $\mathbf{p} = R_z(90^\circ)[3,0,0]^T + [0,2,0]^T = [0,3,0]^T + [0,2,0]^T = [0, 5, 0]^T$. Latihan: hitung $R_z(90^\circ)[2, 0, 0]^T + [1, 0, 0]^T$. Jawaban: $[1, 2, 0]^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akselerasi matriks GPU.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka rantai kinematik terbuka Bab 7. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $\mathbf{p}_1 + \mathbf{p}_2$ langsung tanpa mengalikan $\mathbf{p}_2$ oleh $R_1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rantai Kinematik Terbuka dan Transformasi Antar-Link</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani matriks homogen umum dengan deskripsi mekanis rantai sendi-tautan seri yang siap dirumuskan memakai konvensi Denavit-Hartenberg.</p>

  <details>
  <summary><h3>A. Penomoran link dan sendi dari 0 sampai n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penomoran link dan sendi dari 0 sampai n dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan penomoran seragam untuk rantai terbuka $n$-DOF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Base tetap disebut Link 0</li>
    <li>Sendi ke-$i$ menghubungkan Link $i-1$ dan Link $i$</li>
    <li>Tautan terakhir (Link $n$) membawa flange/TCP</li>
    <li>Variabel sendi $q_i$: sudut $\theta_i$ untuk R, jarak $d_i$ untuk P</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penomoran baku memastikan setiap sendi memiliki indeks jelas sehingga matriks transformasi ${}^{i-1}_i T$ selalu memetakan Link $i$ relatif ke Link $i-1$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar skema garis sederhana robot, beri lingkaran nomor pada tiap sendi (1 sampai $n$) dan nomor segmen pada tiap link (0 sampai $n$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lengan 6R, sendi 3 menghubungkan link 2 (lengan atas) dan link 3 (lengan bawah). Latihan: sendi ke berapa yang menghubungkan base (link 0) dan link 1? Jawaban: sendi 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai bercabang seperti tangan multi-jari.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi Bab 8 (Denavit-Hartenberg). Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar nomor sendi dari ujung ke pangkal.</p>
  </details>

  <details>
  <summary><h3>B. Konsep garis normal bersama (common normal) antar dua sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konsep garis normal bersama (common normal) antar dua sumbu dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan jarak terpendek dan garis tegak lurus di antara dua sumbu sendi miring (skew lines) dalam ruang 3D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua garis sembarang di 3D umumnya tidak sejajar dan tidak berpotongan</li>
    <li>Common normal tegak lurus terhadap sumbu $Z_{i-1}$ dan sumbu $Z_i$</li>
    <li>Panjang common normal menjadi parameter $a_i$</li>
    <li>Sudut puntir antar sumbu menjadi parameter $\alpha_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua parameter link konstan ($a_i$ dan $\alpha_i$) mendefinisikan geometri fisik kaku sebuah tautan hanya dari jarak dan sudut di antara dua sumbu sendinya (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau tiga kasus geometri sumbu: (1) berpotongan ($a=0$), (2) sejajar ($\alpha=0$, $a=$ jarak antar sumbu), (3) bersilangan/skew (common normal unik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lengan planar 2R, kedua sumbu Z sejajar keluar kertas sehingga $\alpha_i = 0^\circ$ dan $a_i = L_i$. Latihan: berapa nilai panjang link $a_i$ bila dua sumbu sendi saling berpotongan di satu titik? Jawaban: $a_i = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri garis Plücker.</p>
  <h4>Keterkaitan</h4>
  <p>Penjelasan fisik langsung sebelum rumus DH Bab 8. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak diagonal miring antar-pangkal motor alih-alih jarak tegak lurus antar-sumbu.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan parameter mekanis ke empat parameter link-sendi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemetaan parameter mekanis ke empat parameter link-sendi dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua parameter tetap link dan dua parameter relatif antar-link.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang link ($a$): jarak sepanjang common normal $X$</li>
    <li>Puntiran link ($\alpha$): sudut antar sumbu Z mengelilingi $X$</li>
    <li>Offset link ($d$): jarak sepanjang sumbu $Z$</li>
    <li>Sudut sendi ($\theta$): sudut antar sumbu X mengelilingi $Z$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat parameter $(a, \alpha, d, \theta)$ mereduksi transformasi homogen 6-DOF penuh menjadi hanya 4 angka per sendi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat pasangan variabel aktif: untuk sendi revolute (R), $\theta$ adalah variabel; untuk sendi prismatik (P), $d$ adalah variabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada robot SCARA sendi J3 prismatik vertikal, $a=0, \alpha=0, \theta=0$ konstan, sedangkan $d=d_3$ berubah sesuai langkah vertikal. Latihan: parameter mana yang berubah pada sendi revolute (R)? Jawaban: $\theta$ (sudut sendi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan matriks lengkap ada di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kamus istilah utama untuk Bab 8-12. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $d$ selalu sama dengan nol pada sendi revolute yang memiliki offset bahu.</p>
  </details>

  <details>
  <summary><h3>D. Batas kebebasan gerak tiap sendi (joint limits)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada batas kebebasan gerak tiap sendi (joint limits) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan batas sudut fisik dengan rentang variabel DH yang sah dalam model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang kerja $\theta_i \in [\theta_{i,\min}, \theta_{i,\max}]$</li>
    <li>Batas langkah prismatik $d_i \in [d_{i,\min}, d_{i,\max}]$</li>
    <li>Offset posisi nol (home offset $\theta_{i,0}$)</li>
    <li>Perbedaan sudut encoder fisik vs sudut DH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\theta_i$ di dalam tabel DH sering kali berupa $\theta_i = q_i + \theta_{i,0}$ karena posisi nol encoder pabrikan tidak selalu sejajar dengan sumbu $X$ pada konvensi DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tambahkan kolom `Home Offset` di samping tabel DH saat membandingkan model dengan layar teach pendant robot nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada robot 6R tertentu, saat sendi J2 di layar teach pendant terbaca $0^\circ$ (tegak lurus ke atas), sudut DH-nya adalah $+90^\circ$ sehingga ditulis $\theta_2 = q_2 + 90^\circ$. Latihan: mengapa perlu menambahkan offset $+90^\circ$ atau $-90^\circ$ pada sebagian baris DH? Jawaban: menyelaraskan arah sumbu X frame DH dengan definisi nol pabrikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur mastering ulang encoder.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari perbedaan hasil model vs robot nyata Bab 16. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka bacaan teach pendant mentah ke rumus DH tanpa memeriksa offset nol.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kesiapan menuju algoritma Denavit-Hartenberg</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan kesiapan menuju algoritma denavit-hartenberg dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan semua definisi sumbu, nomor link, dan offset telah jelas sebelum memasuki Bab 8.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai terbuka berlabel 0 sampai n</li>
    <li>Sumbu rotasi/translasi tiap sendi tergambar jelas</li>
    <li>Satuan panjang seragam</li>
    <li>Pilihan konvensi Standard DH dikunci</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering pada perhitungan DH tidak terjadi pada perkalian matriks, melainkan pada penetapan awal sumbu Z dan X di gambar skematik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan kertas berpetak atau gambar CAD 2D sederhana sebelum menetapkan seluruh frame DH secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap sendi R atau P diberi panah arah sumbu Z sesuai aturan tangan kanan. Latihan: sebutkan dua langkah geometris awal sebelum mengisi angka tabel DH. Jawaban: tetapkan sumbu Z sepanjang tiap sumbu sendi, lalu tentukan garis normal bersama untuk sumbu X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas DH untuk robot ber-loop tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka penurunan matriks DH Bab 8. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak angka tabel DH tanpa menggambar panah sumbu frame lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Notasi dan Algoritma Denavit-Hartenberg (DH)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan baku penempatan frame lokal, penurunan matriks transformasi elementer ${}^{i-1}_i T$, serta perbandingan Standard DH dan Modified DH.</p>

  <details>
  <summary><h3>A. Empat langkah penempatan frame pada Standard DH</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada empat langkah penempatan frame pada standard dh dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan seluruh kerangka koordinat $\{0\}$ sampai $\{n\}$ secara konsisten mengikuti konvensi Standard DH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: sumbu $Z_{i-1}$ berimpit dengan sumbu gerak sendi $i$</li>
    <li>Langkah 2: asal $O_i$ di perpotongan $Z_i$ dan common normal terhadap $Z_{i-1}$</li>
    <li>Langkah 3: sumbu $X_i$ menunjuk sepanjang common normal dari $Z_{i-1}$ ke $Z_i$</li>
    <li>Langkah 4: sumbu $Y_i$ melengkapi kaidah tangan kanan ($Z_i \times X_i$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Standard DH (Siciliano et al., 2010) menempatkan frame $\{i\}$ di ujung distal tautan ke-$i$ sehingga sumbu $Z_{i-1}$ menjadi sumbu gerak sendi ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan penempatan frame berurutan dari base $\{0\}$ sampai tool/flange $\{n\}$, dan cek setiap langkah apakah dua sumbu berpotongan atau sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $Z_{i-1}$ dan $Z_i$ berpotongan, $a_i = 0$ dan arah $X_i$ dipilih tegak lurus bidang keduanya ($\pm Z_{i-1} \times Z_i$). Latihan: sumbu mana yang selalu sejajar dengan sumbu putar sendi ke-$i$ pada Standard DH? Jawaban: sumbu $Z_{i-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi alternatif selain Modified DH (di Bab 8.D).</p>
  <h4>Keterkaitan</h4>
  <p>Aturan inti yang dipakai pada Bab 9-12. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arah sumbu $X_i$ acak tanpa syarat tegak lurus terhadap $Z_{i-1}$.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan matriks transformasi tunggal ${}^{i-1}_i T$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penurunan matriks transformasi tunggal ${}^{i-1}_i t$ dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk matriks 4x4 standar dari perkalian empat transformasi dasar $(R_z, T_z, T_x, R_x)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>${}^{i-1}_i T = \text{Rot}_z(\theta_i)\,\text{Trans}_z(d_i)\,\text{Trans}_x(a_i)\,\text{Rot}_x(\alpha_i)$</li>
    <li>Penulisan eksplisit ke-16 elemen matriks</li>
    <li>Penyederhanaan cepat untuk $\alpha_i = 0^\circ, +90^\circ, -90^\circ$</li>
    <li>Uji ortonormalitas sub-blok rotasi 3x3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan perkalian tetap pada Standard DH selalu menaruh parameter sumbu Z ($\theta_i, d_i$) di sebelah kiri dan parameter sumbu X ($a_i, \alpha_i$) di sebelah kanan (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan singkatan $c\theta = \cos\theta$, $s\theta = \sin\theta$, $c\alpha = \cos\alpha$, $s\alpha = \sin\alpha$. Matriks Standard DH 4x4 lengkapnya: baris 1 $[c\theta,\; -s\theta c\alpha,\; s\theta s\alpha,\; a c\theta]$; baris 2 $[s\theta,\; c\theta c\alpha,\; -c\theta s\alpha,\; a s\theta]$; baris 3 $[0,\; s\alpha,\; c\alpha,\; d]$; baris 4 $[0,\; 0,\; 0,\; 1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sendi dengan $\alpha=0^\circ$ dan $d=0$, matriks menyederhana menjadi $c\theta, -s\theta, 0, a c\theta$ pada baris 1 dan $s\theta, c\theta, 0, a s\theta$ pada baris 2. Latihan: apa nilai kolom translasi untuk $\theta=0^\circ, d=0,5, a=0,3, \alpha=0^\circ$? Jawaban: $[0,3, 0, 0,5]^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi simbolik komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada seluruh model manipulator Bab 9-12. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan menjadi $\text{Trans}_x(a) \text{Rot}_z(\theta)$ saat memakai konvensi Standard DH.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi tabel parameter DH untuk kasus sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengisi tabel parameter dh untuk kasus sederhana dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi pengisian 4 kolom $(a_i, \alpha_i, d_i, \theta_i)$ untuk sendi revolute dan prismatik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris tabel memuat tepat $n$ baris untuk $n$ sendi</li>
    <li>Tandai jelas variabel sendi dengan tanda bintang (`*`) atau nama `q_i`</li>
    <li>Pencatatan sudut dalam derajat atau radian secara konsisten</li>
    <li>Pemeriksaan satuan panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris ke-$i$ dalam tabel DH merangkum transformasi lengkap dari frame $\{i-1\}$ menuju frame $\{i\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi kolom $\theta$ dan $d$ untuk jarak/sudut sepanjang $Z_{i-1}$, lalu $a$ dan $\alpha$ untuk jarak/sudut sepanjang $X_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tautan planar 1 dengan panjang $L_1$ dan sudut putar $\theta_1$ memiliki baris DH: $(a_1=L_1, \alpha_1=0^\circ, d_1=0, \theta_1=\theta_1^*)$. Latihan: berapa baris tabel DH yang dibutuhkan untuk manipulator 6 DOF? Jawaban: 6 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel DH robot paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk Bab 9 (planar 2R/3R). Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang link $L_i$ ke kolom $d_i$ padahal jaraknya di sepanjang sumbu $X_i$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan tegas Standard DH vs Modified DH (Craig)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbandingan tegas standard dh vs modified dh (craig) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan letak frame dan rumus transformasi kedua standar paling populer di literatur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standard DH: indeks $a_i, \alpha_i$ di frame $i$; matriks $R_z T_z T_x R_x$</li>
    <li>Modified DH: indeks $a_{i-1}, \alpha_{i-1}$ di frame $i-1$; matriks $R_x T_x R_z T_z$</li>
    <li>Keduanya menghasilkan posisi dan orientasi akhir TCP yang sama bila konsisten</li>
    <li>Tips membaca datasheet pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua konvensi sama sah secara matematis; perbedaan utamanya hanya pada penomoran link tempat frame menempel dan urutan perkalian empat elemen dasar (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat label konvensi dengan huruf tebal tepat di atas setiap tabel DH: `Konvensi: Standard DH` atau `Konvensi: Modified DH (Craig)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengutip tabel PUMA 560 dari buku Craig (2018), urutan matriksnya harus $R_x(\alpha_{i-1}) T_x(a_{i-1}) R_z(\theta_i) T_z(d_i)$, bukan urutan Standard DH. Latihan: pada Modified DH, di sumbu mana sendi ke-$i$ berputar? Jawaban: sumbu $Z_i$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi Hayati untuk sumbu sejajar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1.D. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel Craig namun memakai rumus matriks perkalian Siciliano.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan frame tool (flange ke TCP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penanganan frame tool (flange ke tcp) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan satu transformasi tetap ${}^n_{\text{TCP}} T$ setelah rantai DH selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frame terakhir DH $\{n\}$ berakhir di pusat flange robot</li>
    <li>Alat ujung (gripper/obor) menambah offset tetap ${}^n_{\text{TCP}} T$</li>
    <li>Manfaat memisahkan DH robot dari transformasi alat</li>
    <li>Kemudahan mengganti alat tanpa mengubah tabel DH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memisahkan ${}^0_n T(\mathbf{q})$ (tergantung sudut sendi) dari ${}^n_{\text{TCP}} T$ (konstan terhadap alat), penggantian gripper hanya memperbarui satu matriks akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pose akhir melalui ${}^0_{\text{TCP}} T = {}^0_n T(\mathbf{q}) \cdot {}^n_{\text{TCP}} T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah gripper menambah panjang $150$ mm lurus searah sumbu $Z_6$ flange, sehingga ${}^6_{\text{TCP}} T = \text{Trans}_z(0,15)$. Latihan: apakah matriks ${}^6_{\text{TCP}} T$ berubah saat robot bergerak? Jawaban: tidak, selama alat terpasang kaku di flange.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kalibrasi TCP 4-titik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan kembali konsep TCP Buku 26 Bab 13.C. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodifikasi baris terakhir tabel DH setiap kali mengganti jari gripper.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Forward Kinematics Manipulator Planar (2R dan 3R) &amp; SCARA</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan penuh Denavit-Hartenberg pada struktur planar sederhana hingga robot industri SCARA 4 DOF.</p>

  <details>
  <summary><h3>A. Model DH dan FK lengkap lengan planar 2R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada model dh dan fk lengkap lengan planar 2r dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus posisi $(x, y)$ dan orientasi $\phi$ ujung lengan 2R dari perkalian ${}^0_1 T\, {}^1_2 T$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel DH: baris 1 $(L_1, 0, 0, \theta_1)$, baris 2 $(L_2, 0, 0, \theta_2)$</li>
    <li>Hasil FK: $x = L_1 c_1 + L_2 c_{12}$, $y = L_1 s_1 + L_2 s_{12}$</li>
    <li>Sudut orientasi total $\phi = \theta_1 + \theta_2$</li>
    <li>Verifikasi pose nol dan sudut $90^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan $c_{12} = \cos(\theta_1 + \theta_2)$ dan $s_{12} = \sin(\theta_1 + \theta_2)$ muncul alami dari identitas penjumlahan sudut trigonometri saat mengalikan dua matriks $R_z$ (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai numerik $(L_1, L_2, \theta_1, \theta_2)$ untuk memverifikasi apakah jarak ujung sesuai geometri Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L_1=0,5$ m, $L_2=0,5$ m, $\theta_1=0^\circ$, $\theta_2=90^\circ$ memberi $x = 0,5(1) + 0,5(0) = 0,5$ m dan $y = 0,5(0) + 0,5(1) = 0,5$ m. Latihan: hitung $(x, y)$ bila $\theta_1=90^\circ$ dan $\theta_2=0^\circ$. Jawaban: $(0, 1,0)$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi inverse kinematics 2R (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh aplikasi pertama Bab 8. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\cos(\theta_2)$ alih-alih $\cos(\theta_1 + \theta_2)$ pada suku $L_2$.</p>
  </details>

  <details>
  <summary><h3>B. Model DH lengan planar 3R (redundant posisi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada model dh lengan planar 3r (redundant posisi) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan satu sendi putar ketiga untuk mengendalikan orientasi ujung di bidang datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel DH 3 baris dengan $\alpha = 0, d = 0$</li>
    <li>Posisi $(x, y)$ memuat suku $L_3 c_{123}$ dan $L_3 s_{123}$</li>
    <li>Orientasi bidang datar $\phi = \theta_1 + \theta_2 + \theta_3$</li>
    <li>Pengaruh posisi pergelangan $(x_w, y_w)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sendi ketiga memberi kendali orientasi independen pada bidang 2D sehingga seluruh pose planar $(x, y, \phi)$ dapat dicapai penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa koordinat titik sendi 3 identik dengan solusi 2R sebelumnya sebelum ditambah vektor $L_3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L_1=L_2=L_3=0,3$ m dengan $\theta_1=0^\circ, \theta_2=90^\circ, \theta_3=-90^\circ$ menghasilkan $x = 0,3 + 0 + 0,3 = 0,6$ m, $y = 0 + 0,3 + 0 = 0,3$ m, orientasi $\phi = 0^\circ$. Latihan: berapa orientasi $\phi$ jika $\theta_1=30^\circ, \theta_2=20^\circ, \theta_3=-50^\circ$? Jawaban: $0^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi redundansi 3R.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9.A. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjumlahkan ketiga sudut pada suku trigonometri tautan ketiga.</p>
  </details>

  <details>
  <summary><h3>C. Model DH robot industri SCARA (4 DOF: RRPR)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada model dh robot industri scara (4 dof: rrpr) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel parameter DH lengkap untuk manipulator SCARA standar beserta variabel prismatik vertikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu J1 dan J2 putar sejajar Z, J3 prismatik vertikal berlawanan arah Z, J4 putar ujung</li>
    <li>Baris 1: $(a_1, 0, d_1, \theta_1^*)$; Baris 2: $(a_2, 180^\circ, 0, \theta_2^*)$</li>
    <li>Baris 3: $(0, 0, d_3^*, 0)$; Baris 4: $(0, 0, d_4, \theta_4^*)$</li>
    <li>Hasil FK posisi $(x, y, z)$ dan orientasi yaw</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\alpha_2 = 180^\circ$ membalik sumbu $Z_2$ menghadap ke bawah sehingga langkah positif $d_3^*$ menggerakkan ujung SCARA turun mendekati meja kerja (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan keempat matriks ${}^0_1 T {}^1_2 T {}^2_3 T {}^3_4 T$ dan periksa tanda sumbu Z pada posisi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $d_1=0,4$ m, $d_4=0,1$ m, $d_3=0,15$ m (dengan $\alpha_2=180^\circ$), ketinggian TCP adalah $z = d_1 - d_3 - d_4 = 0,15$ m. Latihan: jika $d_3$ naik menjadi $0,25$ m, berapa ketinggian $z$? Jawaban: $0,05$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil kecepatan SCARA.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan morfologi Buku 26 Bab 6 ke persamaan matematis. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda $d_3$ saat sumbu $Z_2$ diarahkan ke bawah.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi numerik SCARA pada dua pose berbeda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada verifikasi numerik scara pada dua pose berbeda dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kebenaran persamaan FK SCARA dengan angka nyata dan cek arah rotasi ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pose 1: $\theta_1=0^\circ, \theta_2=0^\circ, d_3=0,1$ m, $\theta_4=0^\circ$</li>
    <li>Pose 2: $\theta_1=90^\circ, \theta_2=-90^\circ, d_3=0,2$ m, $\theta_4=45^\circ$</li>
    <li>Cek konsistensi orientasi $\phi = \theta_1 + \theta_2 - \theta_4$</li>
    <li>Pengecekan jarak horizontal dari tiang base</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pada dua pose berbeda memastikan tidak ada kesalahan tanda pada sudut puntir $\alpha_2 = 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil posisi $(x, y, z)$ dari perkalian matriks 4x4 terhadap hitungan langsung sketsa tampak atas dan samping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $a_1=0,35, a_2=0,25$ m dengan $\theta_1=90^\circ, \theta_2=-90^\circ$, diperoleh $x = 0 + 0,25\cos(0^\circ) = 0,25$ m dan $y = 0,35 + 0,25\sin(0^\circ) = 0,35$ m. Latihan: berapa jarak radial TCP dari sumbu base pada pose tersebut? Jawaban: $\sqrt{0,25^2 + 0,35^2} \approx 0,430$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode ROS MoveIt.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi Bab 1.F. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada $\theta_4$ akibat sumbu $Z_3$ menghadap ke bawah.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pola umum transformasi sendi sejajar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan pola umum transformasi sendi sejajar dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola penyederhanaan saat beberapa sendi berurutan memiliki $\alpha = 0^\circ$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dua rotasi sumbu Z langsung menjumlahkan sudut</li>
    <li>Penyederhanaan suku trigonometri sebelum dipakai di program</li>
    <li>Penghematan operasi komputasi kontroler</li>
    <li>Transisi ke sendi 3D bersilangan (6 DOF) di Bab 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sumbu sejajar, blok rotasi tetap berbentuk matriks $R_z$ sederhana sehingga ekspresi akhir dapat dihitung sangat cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua sendi sejajar dalam satu blok analisis sebelum mengalikan ke sendi tegak lurus ($\alpha = \pm 90^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lengan 3R planar, perkalian ketiga matriks $R_z$ cukup diwakili satu sudut total $\theta_{123}$. Latihan: apakah penyederhanaan ini berlaku bila ada $\alpha_i = 90^\circ$ di antaranya? Jawaban: tidak, harus dikalikan matriks penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan aljabar komputer CAS.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan lompatan ke manipulator 3D Bab 10. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sudut dua sendi yang sumbu putarnya saling tegak lurus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Forward Kinematics Manipulator Spasial 4-5 DOF</h2></summary>
<p><strong>Catatan:</strong> Bab ini meningkatkan kompleksitas ke rantai terbuka tiga dimensi yang memiliki puntiran link $\alpha = \pm 90^\circ$, seperti manipulator silindris, polar, dan lengan 5 DOF.</p>

  <details>
  <summary><h3>A. Manipulator silindris (RPP) dan polar (RRP) dalam DH</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada manipulator silindris (rpp) dan polar (rrp) dalam dh dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel DH dan matriks FK lengkap untuk dua arsitektur koordinat klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RPP: $\theta_1^*$ (putar Z), $d_2^*$ (tinggi Z), $d_3^*$ (radial setelah $\alpha_2 = -90^\circ$)</li>
    <li>RRP: $\theta_1^*$, $\theta_2^*$ (elevasi setelah $\alpha_1 = -90^\circ$), $d_3^*$ (ekstensi)</li>
    <li>Verifikasi tanda sumbu radial keluar</li>
    <li>Keselarasan dengan koordinat silinder dan bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada manipulator spasial pertama, sudut puntir $\alpha = \pm 90^\circ$ membelokkan sumbu $Z$ sehingga gerak prismatik dapat menjangkau arah horizontal radial (Groover, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji posisi nol: saat $\theta_1=0, \theta_2=0$, periksa ke arah mana sumbu ekstensi $d_3$ menunjuk pada gambar fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada RPP dengan $d_2=0,5$ m, $d_3=0,8$ m, $\theta_1=30^\circ$, posisi adalah $x = 0,8\cos 30^\circ \approx 0,693$ m, $y = 0,8\sin 30^\circ = 0,400$ m, $z = 0,5$ m. Latihan: hitung $(x, y, z)$ bila $\theta_1=90^\circ$. Jawaban: $(0, 0,8, 0,5)$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inverse kinematics RPP/RRP.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 26 Bab 8 ke persamaan DH. Rujukan: Groover (2019), Bab 8 &amp; Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda $\alpha = +90^\circ$ vs $-90^\circ$ sehingga lengan bergerak terbalik ke bawah lantai.</p>
  </details>

  <details>
  <summary><h3>B. Lengan antropomorfik 3R (bahu-siku spasial)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada lengan antropomorfik 3r (bahu-siku spasial) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan FK tiga sendi utama pembentuk posisi pergelangan pada manipulator 6R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>J1 berputar vertikal ($\alpha_1 = 90^\circ$)</li>
    <li>J2 dan J3 sejajar horizontal ($a_2 = L_2, a_3 = L_3, \alpha_2 = \alpha_3 = 0^\circ$)</li>
    <li>Koordinat radial $r = L_2 c_2 + L_3 c_{23}$</li>
    <li>Posisi akhir: $x = r c_1, y = r s_1, z = d_1 + L_2 s_2 + L_3 s_{23}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur bahu-siku 3R adalah kerangka posisi dasar yang dipakai oleh hampir semua robot industri articulated 6R (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu koordinat radial $r$ dan tinggi $z$ di bidang lengan 2D, lalu putar oleh $\theta_1$ untuk mendapat $(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $d_1=0,4, L_2=0,5, L_3=0,4$ m pada $\theta_1=0^\circ, \theta_2=0^\circ, \theta_3=90^\circ$ memberi $r=0,5$ m, $z=0,4+0+0,4=0,8$ m, sehingga $(x,y,z) = (0,5, 0, 0,8)$ m. Latihan: hitung $(x,y,z)$ bila $\theta_1=90^\circ$ dengan sudut lain tetap. Jawaban: $(0, 0,5, 0,8)$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas offset bahu lateral (dibahas di Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Blok pembangun utama Bab 11 (robot 6R). Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $z$ hanya bergantung pada $L_2 s_2$ dan lupa menambahkan tinggi base $d_1$.</p>
  </details>

  <details>
  <summary><h3>C. Manipulator 4 DOF palletizing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada manipulator 4 dof palletizing dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan lengan 3R dengan sumbu ke-4 menjaga flange tetap menghadap lurus ke bawah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan sendi 4 ($\theta_4$) yang terkoordinasi: $\theta_2 + \theta_3 + \theta_4 = -90^\circ$</li>
    <li>Keuntungan perhitungan orientasi sederhana</li>
    <li>Offset vertikal flange menuju gripper</li>
    <li>Cek konsistensi matriks rotasi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator palletizing menjaga sumbu $Z_4$ selalu menunjuk lurus ke bawah sehingga kotak tidak pernah miring selama pemindahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $\theta_4 = -90^\circ - \theta_2 - \theta_3$ ke hasil FK 4 DOF dan verifikasi kolom ketiga matriks $R$ selalu $[0, 0, -1]^T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\theta_2=30^\circ$ dan $\theta_3=10^\circ$, maka agar tetap lurus ke bawah $\theta_4 = -130^\circ$ (memakai konvensi tunggal $\theta_2 + \theta_3 + \theta_4 = -90^\circ$). Latihan: berapa elemen $r_{33}$ jika sumbu Z tool sejajar namun berlawanan arah sumbu Z base? Jawaban: $-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis batang paralel penyeimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi palletizing Buku 26 Bab 12.E. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan arah sumbu Z tool menghadap atas vs menghadap bawah.</p>
  </details>

  <details>
  <summary><h3>D. Manipulator 5 DOF (lengan edukasi dan meja kerja)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada manipulator 5 dof (lengan edukasi dan meja kerja) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel DH 5 baris yang memiliki pitch dan roll ujung namun tanpa yaw pergelangan independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur: J1 (base), J2 (shoulder), J3 (elbow), J4 (wrist pitch), J5 (wrist roll)</li>
    <li>Penempatan frame di ujung flange</li>
    <li>Analisis pose yang dapat dicapai vs yang tidak dapat dicapai</li>
    <li>Verifikasi numerik satu pose gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Robot 5 DOF kehilangan satu kebebasan orientasi (umumnya tidak dapat memiringkan samping bebas), sehingga orientasi tool terkait erat dengan arah bidang J1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai apakah tugas ujung bersifat simetris sumbu (seperti bor atau nozzle lem) karena simetri sumbu tidak membutuhkan rotasi ke-6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengan 5 DOF dengan $L_2=0,25$ m, $L_3=0,20$ m, dan panjang *tool* $d_5=0,10$ m pada pose lurus horizontal ($\theta_1=0^\circ, \theta_2=0^\circ, \theta_3=0^\circ, \theta_4=0^\circ$) menempatkan ujung TCP pada jangkauan radial $x = 0,25 + 0,20 + 0,10 = 0,55$ m; konfigurasi ini memadai untuk mengebor atau menaruh lem lurus, namun sulit mengelas celah menyamping di sudut sempit. Latihan: mengapa lengan 5 DOF sudah cukup untuk ujung obor simetris putar? Jawaban: karena rotasi terhadap sumbu simetri alat sendiri tidak mengubah hasil proses.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas robot 6 DOF (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan terakhir sebelum robot 6R penuh Bab 11. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua robot 5 DOF mampu mencapai orientasi 3D penuh sembarang.</p>
  </details>

  <details>
  <summary><h3>E. Strategi memecah perkalian panjang menjadi sub-matriks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada strategi memecah perkalian panjang menjadi sub-matriks dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan tangan 4-5 DOF dengan membagi rantai menjadi lengan pangkal dan ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $T_0^2 = T_0^1 T_1^2$ dan $T_2^4 = T_2^3 T_3^4$ terpisah</li>
    <li>Kalikan hasil akhir $T_0^4 = T_0^2 T_2^4$</li>
    <li>Pengurangan peluang salah tanda aritmetika</li>
    <li>Pemeriksaan cepat determinan tiap blok antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memecah rantai perkalian panjang menjadi dua blok kecil memudahkan pemeriksaan kebenaran di tengah jalan (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu nilai ortonormalitas dan masuk-akalnya posisi setiap sub-matriks antara sebelum melakukan perkalian terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sub-matriks $T_0^3$ sudah menunjukkan posisi pergelangan melampaui panjang total lengan, hentikan dan koreksi dulu sebelum mengalikan ke $T_3^6$. Latihan: apakah $(T_0^2 T_2^3) T_3^6$ sama dengan $T_0^2 (T_2^3 T_3^6)$? Jawaban: ya, karena perkalian matriks bersifat asosiatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi otomatis compiler.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan penuh pada robot 6R di Bab 11. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 6 matriks sekaligus dari kiri ke kanan tanpa memeriksa hasil sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Forward Kinematics Manipulator 6 DOF dengan Spherical Wrist</h2></summary>
<p><strong>Catatan:</strong> Bab ini adalah puncak analisis kinematika maju: memodelkan manipulator industri 6R lengkap melalui pemisahan 3 sumbu lengan dan 3 sumbu pergelangan bola.</p>

  <details>
  <summary><h3>A. Anatomi kinematik spherical wrist (ZYZ Euler internal)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anatomi kinematik spherical wrist (zyz euler internal) dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana tiga sumbu berpotongan (J4, J5, J6) bertindak murni sebagai pengatur orientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sumbu J4, J5, J6 berpotongan tepat di satu titik (wrist center $O_w$)</li>
    <li>Parameter link $a_4 = a_5 = 0$ dan $d_5 = 0$</li>
    <li>Pergelangan bola ekuivalen dengan rotasi Euler ZYZ</li>
    <li>Offset jarak $d_6$ dari pusat pergelangan ke flange</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada spherical wrist, matriks ${}^3_6 R$ hanya bergantung pada sudut $(\theta_4, \theta_5, \theta_6)$, sementara posisi titik pusat pergelangan $O_w$ hanya bergantung pada $(\theta_1, \theta_2, \theta_3)$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $a_4=0, a_5=0, d_5=0$ di tabel DH; bila ya, robot memiliki spherical wrist sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar sendi J4, J5, atau J6 memiringkan obor las tanpa menggeser sedikit pun posisi titik pusat pergelangan $O_w$. Latihan: sebutkan syarat geometris utama agar sebuah pergelangan disebut spherical wrist. Jawaban: ketiga sumbu putar pergelangan (J4, J5, J6) berpotongan pada satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas robot cobot ber-offset pergelangan non-spherical (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah konsep Buku 26 Bab 1.C menjadi persamaan matriks. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan jarak $d_6$ dari pusat pergelangan menuju permukaan flange saat menghitung TCP.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel DH lengkap robot 6R standar (tipe PUMA/antropomorfik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menyusun tabel dh lengkap robot 6r standar (tipe puma/antropomorfik) dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan keenam baris parameter $(a, \alpha, d, \theta)$ beserta tanda puntir $\alpha$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: $(0, -90^\circ, d_1, \theta_1^*)$ (atau dengan offset $a_1$)</li>
    <li>Baris 2: $(a_2, 0^\circ, 0, \theta_2^*)$</li>
    <li>Baris 3: $(a_3, -90^\circ, 0, \theta_3^*)$</li>
    <li>Baris 4-6 (wrist): $(0, 90^\circ, d_4, \theta_4^*)$, $(0, -90^\circ, 0, \theta_5^*)$, $(0, 0^\circ, d_6, \theta_6^*)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak robot industri modern, offset $d_4$ cukup panjang karena merepresentasikan seluruh panjang lengan bawah (forearm) dari siku hingga pusat pergelangan (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan jumlah parameter tak-nol pada tiap baris terhadap sketsa mekanis robot sebelum memulai perkalian matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah robot 6R memiliki $d_1=0,4$ m, $a_2=0,5$ m, $d_4=0,6$ m, dan $d_6=0,1$ m. Nilai $a_3=0$ dan $a_4=a_5=d_5=0$ menandakan pergelangan simetris segaris. Latihan: parameter mana yang biasanya menyimpan panjang lengan bawah (forearm) menuju pergelangan? Jawaban: $d_4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter kalibrasi deviasi kecil pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Model standar yang dipakai sampai Bab 16. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang lengan bawah ke $a_3$ sekaligus $d_4$ sehingga terhitung ganda.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan perkalian: ${}^0_3 T$ dan ${}^3_6 T$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemisahan perkalian: ${}^0_3 t$ dan ${}^3_6 t$ dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pose lengkap flange lewat ${}^0_6 T = {}^0_3 T \cdot {}^3_6 T$ secara terstruktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung posisi dan orientasi pergelangan dari ${}^0_3 T$</li>
    <li>Hitung matriks orientasi pergelangan dari ${}^3_6 R$</li>
    <li>Gabungkan orientasi akhir ${}^0_6 R = {}^0_3 R \cdot {}^3_6 R$</li>
    <li>Hitung posisi flange: $\mathbf{p}_6 = \mathbf{p}_w + d_6 \cdot \hat{\mathbf{z}}_6$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus posisi flange $\mathbf{p}_6 = \mathbf{p}_w + d_6 \hat{\mathbf{z}}_6$ adalah jembatan paling penting yang nantinya dipakai langsung untuk membuka kinematika invers di Buku 28 (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung vektor $\mathbf{p}_w$ (posisi titik potong 4-5-6), lalu geser sejauh $d_6$ searah kolom ketiga matriks rotasi akhir $\hat{\mathbf{z}}_6$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pusat pergelangan berada di $[0,8, 0, 0,9]^T$ m, $d_6=0,1$ m, dan arah flange $\hat{\mathbf{z}}_6 = [1, 0, 0]^T$ (maju horizontal), maka posisi flange adalah $[0,9, 0, 0,9]^T$ m. Latihan: bila $\hat{\mathbf{z}}_6 = [0, 0, -1]^T$ (menghadap bawah), di mana posisi flange? Jawaban: $[0,8, 0, 0,8]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan persamaan balik mencari sudut sendi (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan persamaan penentu bagi Buku 28. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $d_6$ selalu pada sumbu Z dunia tanpa memutarnya mengikuti arah $\hat{\mathbf{z}}_6$.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi pose nol (home position) robot 6R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada verifikasi pose nol (home position) robot 6r dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji tabel DH 6R lengkap pada konfigurasi nol untuk membuktikan semua dimensi tersusun benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukkan seluruh $\theta_i = 0$ (sesuai definisi DH)</li>
    <li>Cek koordinat X, Y, Z secara geometris langsung dari gambar</li>
    <li>Cek arah ketiga sumbu flange (X6, Y6, Z6)</li>
    <li>Deteksi cepat kesalahan tanda $90^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji pose nol adalah pemeriksaan kesehatan paling ampuh karena pada $\theta_i=0$ semua nilai $\cos=1$ dan $\sin=0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan keluaran perkalian 6 matriks numerik dengan penjumlahan tinggi dan panjang manual di atas kertas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika semua link membentang maju di bidang X-Z dengan total panjang $0,5+0,6+0,1 = 1,2$ m, maka pose nol harus mengembalikan $x=1,2$ m dan $y=0$. Latihan: apa tujuan mengecek arah kolom ketiga $\hat{\mathbf{z}}_6$ pada pose nol? Jawaban: memastikan arah maju sumbu alat sesuai orientasi fisik flange.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pose nol pabrikan spesifik tanpa tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 1.F pada model penuh 6 DOF. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan simulasi lintasan tanpa memeriksa kecocokan pose nol.</p>
  </details>

  <details>
  <summary><h3>E. Contoh numerik lengkap satu pose miring robot 6R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada contoh numerik lengkap satu pose miring robot 6r dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penghitungan pose flange dan TCP dari vektor 6 sudut sendi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan dimensi: $d_1=0,4, a_2=0,5, d_4=0,6, d_6=0,1$ m</li>
    <li>Uji pose $\theta = [90^\circ, 0^\circ, 0^\circ, 0^\circ, 90^\circ, 0^\circ]$</li>
    <li>Lacak perubahan arah sumbu $\hat{\mathbf{z}}_6$</li>
    <li>Verifikasi panjang proyeksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengikuti satu pose non-nol secara manual menyingkap bagaimana putaran di pangkal J1 mengayunkan seluruh hasil orientasi pergelangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalkulasi blok: cari dulu posisi di bidang X-Z saat $\theta_1=0$, putar $90^\circ$ ke sumbu Y, lalu tambahkan offset $d_6$ sepanjang arah akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat J1 = $90^\circ$ dan lengan bawah lurus horizontal sepanjang Y sejauh $0,5+0,6=1,1$ m pada tinggi $0,4$ m, memutar wrist J5 $90^\circ$ mengarahkan $\hat{\mathbf{z}}_6$ ke $+Z$ sehingga pergeseran $d_6=0,1$ m menaikkan tinggi menjadi $z = 0,4 + 0,1 = 0,5$ m dengan koordinat akhir TCP $[0,\; 1,1,\; 0,5]^T$ m (pada konvensi tanda yang mengarah ke $-Z$, tingginya menjadi $0,3$ m). Latihan: sebutkan syarat agar titik TCP tetap bisa dihitung dari flange. Jawaban: kalikan ${}^0_6 T$ dengan ${}^6_{\text{TCP}} T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika invers.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup model 6R klasik dan membuka variasi non-spherical Bab 12. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan J5 hanya memengaruhi orientasi tanpa menggeser titik flange sejauh $d_6$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Variasi Offset Bahu, Non-Spherical Wrist, dan Robot 7 DOF</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model DH pada robot modern yang tidak mengikuti pola PUMA klasik, seperti cobot offset pergelangan (seri UR) dan lengan 7 DOF redundan.</p>

  <details>
  <summary><h3>A. Offset lateral bahu dan pergelangan pada cobot 6R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada offset lateral bahu dan pergelangan pada cobot 6r dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan desain cobot menempatkan parameter $d_2, d_3, d_4, d_5$ tak nol tanpa spherical wrist.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sumbu ujung tidak berpotongan di satu titik</li>
    <li>Keuntungan mekanis: jalur kabel internal lebih luas dan bebas ruang jepit</li>
    <li>Konsekuensi DH: hampir seluruh baris punya parameter $d$ atau $a$ aktif</li>
    <li>Forward kinematics tetap tunggal dan mudah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desain cobot seperti tipe offset-wrist menukar kemudahan solusi tertutup inverse kinematics demi bentuk mekanis kompak dan kabel internal terlindungi (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel DH dengan mencantumkan seluruh offset $d_1, a_2, a_3, d_4, d_5, d_6$ sesuai gambar dimensi resmi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai $d_4$ dan $d_5$ yang keduanya tidak nol membuat titik pusat pergelangan tidak lagi tunggal, sehingga posisi flange ikut berubah saat J4 dan J5 diputar. Latihan: apakah forward kinematics cobot non-spherical masih mudah dan unik? Jawaban: ya, tetap cukup perkalian 6 matriks DH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi IK numerik cobot (milik Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11 untuk variasi robot modern. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai rumus tertutup PUMA untuk cobot offset-wrist non-spherical.</p>
  </details>

  <details>
  <summary><h3>B. Penambahan sumbu ke-7 (rel linier eksternal)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penambahan sumbu ke-7 (rel linier eksternal) dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan satu baris sendi prismatik di awal tabel DH untuk memodelkan robot di atas rel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisipkan baris 1 bertipe prismatik $(a=0, \alpha=0, d=d_{\text{rail}}^*, \theta=0)$</li>
    <li>Geser indeks seluruh sendi robot menjadi 2 sampai 7</li>
    <li>Hasil posisi TCP bertambah offset linier rel</li>
    <li>Koordinat gabungan World -> Rail -> Base -> Flange</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan rel linier cukup dimodelkan sebagai satu transformasi homogen ${}^W_B T(d_{\text{rail}})$ yang dikalikan di sebelah kiri model 6R eksisting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lebih praktis mempertahankan tabel 6R tetap 6 baris lalu mengalikan ${}^W_B T(d_{\text{rail}}) \cdot {}^B_6 T(\mathbf{q})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika rel menggeser robot sepanjang sumbu X dunia sebesar $1,5$ m, maka komponen $x$ pose akhir langsung bertambah $+1,5$ m (bila sumbu base sejajar dunia). Latihan: di sisi mana matriks rel dikalikan terhadap ${}^B_6 T$? Jawaban: di sebelah kiri (pre-multiply).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi distribusi gerak rel vs sendi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 26 Bab 7.C ke perhitungan matriks. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan matriks translasi rel di sebelah kanan flange seolah rel berada di ujung alat.</p>
  </details>

  <details>
  <summary><h3>C. Lengan antropomorfik 7 DOF redundan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada lengan antropomorfik 7 dof redundan dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur 7 baris DH (biasanya tipe bahu-siku-pergelangan dengan 1 putaran bahu tambahan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur S-R-S (Spherical-Revolute-Spherical: 3+1+3)</li>
    <li>Kebebasan putar siku (swivel angle) untuk menghindari rintangan</li>
    <li>Forward kinematics tetap mengalikan 7 matriks DH berurutan</li>
    <li>Pengantar sekilas konsep ruang nol (null space)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sendi ke-7 memungkinkan posisi dan orientasi TCP dipertahankan diam sambil posisi siku mengitari rintangan di dalam sel (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun 7 baris DH dengan aturan yang persis sama seperti 6R dan periksa kecocokan orientasi flange akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada robot 7R di antara dua mesin, sudut putar siku dapat digeser $30^\circ$ ke atas agar terhindar dari pagar sementara ujung obor tetap diam di titik las. Latihan: berapa matriks transformasi yang dikalikan dalam FK robot 7 DOF? Jawaban: 7 matriks ${}^{i-1}_i T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol null-space Jacobian.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan skalabilitas metode DH untuk berapa pun jumlah DOF. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode Denavit-Hartenberg hanya dapat digunakan sampai 6 DOF.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi frame meja putar (positioner) sebagai rantai ganda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada integrasi frame meja putar (positioner) sebagai rantai ganda dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara menghubungkan rantai robot dan rantai benda kerja melalui satu frame World bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai A: World -> Base Robot -> Flange -> TCP</li>
    <li>Rantai B: World -> Positioner -> Benda Kerja -> Target</li>
    <li>Menghitung pose TCP relatif benda kerja: ${}^{\text{obj}}_{\text{TCP}} T = ({}^W_{\text{obj}} T)^{-1} {}^W_{\text{TCP}} T$</li>
    <li>Aplikasi pada pengelasan tangki berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel multi-sumbu terkoordinasi dimodelkan dengan menyamakan kedua rantai transformasi pada kerangka World yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua rantai terpisah, lalu inverskan rantai benda kerja untuk mendapatkan posisi obor terhadap permukaan las.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun meja putar berputar $45^\circ$, nilai ${}^{\text{obj}}_{\text{TCP}} T$ dijaga tetap sehingga sudut obor terhadap kampuh las selalu konstan. Latihan: transformasi mana yang menjadi jangkar tunggal bagi dua rantai tersebut? Jawaban: World frame.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi kinematic loop dua robot.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.D pada aplikasi pabrik nyata. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rotasi meja putar saat menghitung kecepatan relatif obor las.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas metode DH untuk rantai non-seri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan batas metode dh untuk rantai non-seri dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan kembali kapan metode DH tidak lagi cukup dan butuh pemodelan loop tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DH ideal untuk rantai terbuka seri dengan jumlah sumbu berapa pun</li>
    <li>Tidak praktis untuk robot paralel murni (Delta/Stewart)</li>
    <li>Beralih ke kendala jarak vektor untuk mekanisme paralel</li>
    <li>Persiapan memasuki verifikasi numerik Bab 13</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memahami batas sebuah metode sama pentingnya dengan menguasai cara pakainya agar tidak dipaksakan ke mekanisme paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan DH untuk seri/hibrida cabang terbuka; gunakan persamaan loop geometri vektor untuk rantai tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung FK robot Delta lebih mudah menggunakan perpotongan tiga bola ruang dibanding memaksakan 9 baris DH berputar. Latihan: sebutkan jenis mekanisme utama yang menjadi wilayah kuat notasi DH. Jawaban: rantai kinematik terbuka seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika Delta penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian pemodelan DH sebelum verifikasi numerik Bab 13-18. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menulis tabel DH berantai tunggal untuk mekanisme Stewart platform 6 kaki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Verifikasi Numerik dan Debugging Model Kinematika</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan prosedur praktis menguji model FK buatan sendiri agar bebas kesalahan tanda, urutan matriks, atau offset sebelum diintegrasikan ke perangkat lunak kontrol.</p>

  <details>
  <summary><h3>A. Lima uji sanitasi wajib bagi setiap matriks transformasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada lima uji sanitasi wajib bagi setiap matriks transformasi dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar cek otomatis untuk mendeteksi kesalahan matematis seketika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: baris bawah wajib `[0, 0, 0, 1]`</li>
    <li>Cek 2: $||R^T R - I|| < 10^{-6}$</li>
    <li>Cek 3: $\det(R) = +1$ (toleransi $10^{-6}$)</li>
    <li>Cek 4: jarak radial TCP $\le$ jumlah seluruh panjang link</li>
    <li>Cek 5: uji kontinuitas saat sudut berubah $1^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima uji numerik sederhana sanggup menangkap sebagian besar bug ketik rumus trigonometri dalam waktu kurang dari satu detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan fungsi validasi otomatis tersebut pada setiap keluaran fungsi FK di skrip uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jarak ujung dari asal bernilai 1,8 m sementara jumlah semua link fisik hanya 1,5 m, pasti ada kesalahan parameter atau pengandaan panjang. Latihan: apa artinya jika $\det(R) = -1$ saat uji? Jawaban: salah tanda pada salah satu kolom atau baris (bukan rotasi kanan sah).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi formal teorema komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 1.F. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil koordinat akhir tanpa memeriksa sifat ortonormal matriks rotasi.</p>
  </details>

  <details>
  <summary><h3>B. Uji titik sudut istimewa satu sendi per satu waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada uji titik sudut istimewa satu sendi per satu waktu dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisolasi sumber kesalahan dengan memutar hanya satu sendi sementara sendi lain ditahan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari semua $\theta_i = 0$ (pose home)</li>
    <li>Putar J1 saja $+90^\circ$, amati apakah lengan berbelok sesuai aturan tangan kanan</li>
    <li>Lanjut satu per satu ke J2, J3, J4, J5, J6</li>
    <li>Tandai segera sendi pertama yang arahnya meleset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memutar satu sendi per langkah mencegah dua kesalahan tanda saling menutupi secara kebetulan pada pose gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perubahan tanda $(x, y, z)$ dan kolom rotasi $R$ dengan gerakan fisik robot atau model CAD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat J2 diputar naik $+30^\circ$, tinggi $z$ harus bertambah dan jangkauan $x$ berkurang; jika $z$ malah turun, tanda $\alpha_1$ atau arah $\theta_2$ terbalik. Latihan: mengapa menguji langsung pose acak 6 sendi buruk untuk debugging? Jawaban: sulit melacak sendi mana yang menyebabkan posisi meleset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik debugging perangkat lunak IDE.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur wajib sebelum membandingkan dengan simulator. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menguji sudut acak sehingga bingung mencari letak kesalahan tanda.</p>
  </details>

  <details>
  <summary><h3>C. Pembandingan silang dengan nilai model CAD atau simulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pembandingan silang dengan nilai model cad atau simulator dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kesamaan hasil hingga toleransi sub-milimeter menggunakan tolok ukur independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyiapkan 5-10 pose uji acak dari layar robot atau simulator</li>
    <li>Menghitung selisih posisi $||\mathbf{p}_{\text{FK}} - \mathbf{p}_{\text{ref}}||$</li>
    <li>Menghitung selisih orientasi menggunakan sudut jejak $\text{tr}(R^T R_{\text{ref}})$</li>
    <li>Toleransi kecocokan numerik (mis. $< 0,1$ mm dan $< 0,05^\circ$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kesalahan orientasi antara dua matriks rotasi dapat dihitung langsung dari $\Delta \theta = \arccos\left(\frac{\text{tr}(R^T R_{\text{ref}}) - 1}{2}\right)$ (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan (m vs mm) dan posisi titik nol encoder sudah diselaraskan persis dengan simulator referensi sebelum membandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $R = R_{\text{ref}}$, maka $R^T R_{\text{ref}} = I_3$, $\text{tr}(I_3) = 3$, sehingga $\arccos((3-1)/2) = \arccos(1) = 0^\circ$. Latihan: berapa nilai jejak (trace) jika dua matriks rotasi identik? Jawaban: 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi plugin CAD spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan verifikasi kasus studi Bab 16-17. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kecocokan posisi $(x, y, z)$ tanpa memeriksa kesamaan matriks orientasi.</p>
  </details>

  <details>
  <summary><h3>D. Menangani error pembulatan titik-ambang (floating point)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menangani error pembulatan titik-ambang (floating point) dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga stabilitas numerik saat nilai $\cos/\sin$ menghasilkan angka sangat kecil seperti `6.12e-17`.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab `6.12e-17` pada `math.cos(pi/2)` di komputer</li>
    <li>Mengunci argumen `acos` pada rentang `[-1, 1]` agar tidak muncul `NaN`</li>
    <li>Membulatkan tampilan keluaran untuk laporan manusia</li>
    <li>Mempertahankan presisi penuh `float64` di perhitungan internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa pembatasan rentang (clamping), angka seperti `1.0000000000000002` akan membuat fungsi `acos()` gagal dengan galat domain atau `NaN`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pakai <code>max(-1.0, min(1.0, val))</code> sebelum memanggil <code>acos</code> atau <code>asin</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat dua matriks sangat dekat, `((tr) - 1)/2` bisa bernilai `1.0000000000000002`; clamping mengembalikannya ke `1.0` sehingga hasil tepat `0.0°`. Latihan: tipe data apa yang disarankan untuk hitungan matriks robotika? Jawaban: double precision (`float64`).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika presisi tak terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keandalan implementasi skrip FK. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai `== 0` langsung pada perbandingan bilangan floating-point.</p>
  </details>

  <details>
  <summary><h3>E. Merapikan pustaka fungsi FK siap pakai untuk Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada merapikan pustaka fungsi fk siap pakai untuk buku 28 dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun antarmuka fungsi bersih yang menerima array sudut sendi dan mengembalikan matriks 4x4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi dasar: `dh_transform(a, alpha, d, theta)`</li>
    <li>Fungsi perangkai: `fk_chain(dh_table, q, T_tool)`</li>
    <li>Penyisipan 5 uji sanitasi opsional</li>
    <li>Kesiapan dipakai memverifikasi hasil IK di Buku 28</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi modular membuat satu fungsi `dh_transform` dapat dipakai kembali untuk robot 2R, SCARA, 6R, hingga 7R hanya dengan mengganti isi tabel DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan data (tabel DH) dari logika perhitungan (fungsi perkalian matriks) agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpan tabel DH dalam struktur daftar baris `[a, alpha, d, theta_offset, type]` memungkinkan pergantian model robot tanpa menyentuh fungsi inti. Latihan: sebutkan input dan output utama fungsi `fk_chain`. Jawaban: input = tabel DH, vektor sendi `q`, dan `T_tool`; output = matriks homogen 4x4 `${}^0_{\text{TCP}} T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur pustaka C++ real-time.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat uji utama untuk Buku 28. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang rumus DH secara terpisah-pisah di dalam kode setiap kali berganti robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Katalog Kesalahan Umum Transformasi dan DH</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun daftar kesalahan paling sering terjadi dalam pemodelan kinematika maju beserta gejala dan cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Salah urutan perkalian matriks (pre vs post)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada salah urutan perkalian matriks (pre vs post) dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kesalahan klasik saat matriks rotasi atau translasi dikalikan pada sisi terbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: posisi akhir berubah drastis meski sudut sama</li>
    <li>Pre-multiply untuk kerangka tetap, post-multiply untuk kerangka lokal</li>
    <li>Uji perbedaan pada dua rotasi $90^\circ$ sederhana</li>
    <li>Penggunaan notasi pembatalan indeks diagonal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks diagonal ${}^A_B T\, {}^B_C T$ adalah alat pengecek tata bahasa visual yang langsung memperlihatkan jika urutan perkalian terbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis superskrip dan subskrip setiap matriks di atas kertas sebelum mengetikkannya ke dalam program.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis ${}^B_C T\, {}^A_B T$ langsung terlihat salah karena indeks `C` dan `A` di tengah tidak saling cocok. Latihan: pada notasi ${}^0_2 T = {}^0_1 T\, {}^1_2 T$, indeks apa yang harus saling berhadapan dan hilang? Jawaban: indeks `1`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspresi tensor indeks Einstein.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah ulang kesalahan Bab 3.D dan 6.B. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perkalian matriks sama seperti perkalian angka biasa.</p>
  </details>

  <details>
  <summary><h3>B. Salah konversi derajat dan radian di program</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada salah konversi derajat dan radian di program dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari output kacau akibat memasukkan angka `90` ke fungsi `sin()` yang mengharapkan radian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampir semua bahasa pemrograman memakai radian</li>
    <li>Konversi: $\text{rad} = \text{deg} \times \pi / 180$</li>
    <li>Gejala khas: `sin(90) = 0,894` bukan `1,0`</li>
    <li>Praktik menamai variabel dengan akhiran `_deg` atau `_rad`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan satuan derajat-radian sering lolos tanpa error sintaks karena fungsi trigonometri menerima bilangan riil berapa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversi seluruh sudut di batas masuk fungsi memakai `math.radians()` dan tampilkan keluaran memakai `math.degrees()`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seharusnya `sin(90°) = 1,0`, hasil `0,894` adalah penanda instan bahwa angka 90 dibaca sebagai 90 radian. Latihan: berapa radian nilai $180^\circ$ dan $45^\circ$? Jawaban: $\pi$ rad dan $\pi/4$ rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem satuan gradian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin numerik Bab 13. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur variabel sudut berderajat dan beradian di satu tabel tanpa penanda nama.</p>
  </details>

  <details>
  <summary><h3>C. Mencampur konvensi Standard DH dan Modified DH</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mencampur konvensi standard dh dan modified dh dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi gejala ketidakcocokan ketika angka tabel dari satu sumber dimasukkan ke rumus sumber lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan posisi indeks `a_{i-1}` vs `a_i`</li>
    <li>Perbedaan urutan $R_x T_x R_z T_z$ vs $R_z T_z T_x R_x$</li>
    <li>Gejala: pose nol benar tetapi langsung melenceng saat 1 sendi diputar</li>
    <li>Wajib mendokumentasikan sumber tabel DH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan campur konvensi sangat licik karena pada beberapa geometri sederhana posisi nol tetap terlihat kebetulan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi rumus dasar yang dipakai bersama tabelnya dalam satu referensi yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan baris pertama tabel PUMA Modified DH Craig ke rumus Standard DH menyebabkan link pertama bergeser pada sumbu yang salah begitu J2 bergerak. Latihan: sebutkan ciri pembeda paling cepat antara rumus Standard DH dan Modified DH. Jawaban: Standard mulai dari $R_z(\theta) T_z(d)$, Modified mulai dari $R_x(\alpha) T_x(a)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi ketiga non-standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 8.D. Rujukan: Craig (2018), Bab 3 &amp; Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua tutorial blog berbeda tanpa mengecek konvensi DH masing-masing.</p>
  </details>

  <details>
  <summary><h3>D. Salah tanda sudut puntir $\alpha$ atau offset $d$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada salah tanda sudut puntir $\alpha$ atau offset $d$ dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah gambar robot terlipat ke arah berlawanan atau melayang di bawah lantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek tanda $\alpha_i$ memakai kaidah tangan kanan mengelilingi $X_i$</li>
    <li>Mengecek tanda $d_i$ mengikuti arah panah $Z_{i-1}$</li>
    <li>Mengecek tanda $a_i$ mengikuti arah panah $X_i$</li>
    <li>Uji visual di plot 3D sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut $\alpha$ bernilai positif jika $Z_{i-1}$ diputar berlawanan arah jarum jam mengelilingi $+X_i$ menuju $Z_i$ (dilihat dari ujung $+X_i$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pegang pensil sebagai sumbu $+X_i$, arahkan ibu jari sepanjang pensil, dan ikuti lengkungan jari untuk menentukan tanda $+$ atau $-$ dari $\alpha_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada SCARA, memutar sumbu $Z_1$ ke bawah menuju $Z_2$ adalah $180^\circ$ sehingga nilai `d3` positif bergerak turun ke meja. Latihan: apa yang terjadi bila tanda $\alpha = +90^\circ$ tertukar menjadi $-90^\circ$? Jawaban: seluruh sisa lengan sesudahnya terbalik $180^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode estimasi DH otomatis dari cloud titik.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8.A. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi seluruh sudut $\alpha$ dengan nilai positif `$+90^\circ$` tanpa memeriksa arah tangan kanan.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan matriks alat (TCP) dan posisi nol encoder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengabaikan matriks alat (tcp) dan posisi nol encoder dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari selisih konstan sebesar panjang gripper atau $90^\circ$ terhadap layar robot asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih tetap sepanjang sumbu Z flange = lupa ${}^n_{\text{TCP}} T$</li>
    <li>Selisih sudut $90^\circ$ tetap di semua posisi = lupa home offset</li>
    <li>Tanda kesalahan pada koordinat World vs Base</li>
    <li>Prosedur cek cepat dengan menggerakkan 1 sendi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika selisih terhadap robot nyata bernilai sama persis pada banyak pose uji, masalah biasanya bukan kesalahan DH melainkan offset tetap (World-to-Base atau Flange-to-TCP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji posisi flange kosong terlebih dahulu sebelum menambahkan transformasi tool agar kedua sumber offset terpisah jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua pose hasil hitung meleset tepat $+180$ mm searah Z tool -> panjang gripper 180 mm belum dimasukkan ke ${}^6_{\text{TCP}} T$. Latihan: apa dugaan pertama jika sudut lengan selalu tampak miring $90^\circ$ terhadap robot asli? Jawaban: home offset definisi nol encoder belum ditambahkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi kinematic loop.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup katalog kesalahan menuju aplikasi Bab 15-17. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah angka panjang link $a_2$ untuk menutupi offset gripper yang lupa dimasukkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Transformasi Kecepatan dan Arah Gerak Dasar (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberi jembatan konseptual singkat mengenai bagaimana posisi dan orientasi hasil FK dipakai sebagai fondasi gerak lintasan dan estimasi pergeseran kecil.</p>

  <details>
  <summary><h3>A. Penggunaan FK untuk melacak lintasan titik demi titik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penggunaan fk untuk melacak lintasan titik demi titik dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan fungsi FK pada serangkaian sampel sudut sendi untuk memetakan kurva gerak TCP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: deret waktu sudut sendi $\mathbf{q}(t_k)$</li>
    <li>Output: kurva posisi 3D $(x(t_k), y(t_k), z(t_k))$</li>
    <li>Visualisasi lintasan lengkung pada gerak Joint/PTP</li>
    <li>Verifikasi clearance terhadap rintangan statis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun interpolasi di ruang sendi berbentuk garis lurus, keluaran ruang kerja hasil FK umumnya membentuk lintasan melengkung akibat sifat trigonometri sendi putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil 20-50 titik sampel merata antara $\mathbf{q}_{\text{awal}}$ dan $\mathbf{q}_{\text{akhir}}$ lalu evaluasi FK untuk memeriksa apakah TCP melewati zona aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar bahu J1 sebesar $90^\circ$ pada radius tetap 1,0 m menghasilkan busur lingkaran sepanjang $\pi/2 \approx 1,57$ m, bukan garis lurus. Latihan: bagaimana cara memeriksa apakah gerak PTP aman dari menabrak meja di tengah lintasan? Jawaban: sampling banyak titik antara memakai FK dan cek koordinat Z minimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan lintasan spline penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan FK dengan gerak PTP Buku 26 Bab 13.D. Rujukan: Groover (2019), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa titik awal dan titik akhir bebas tabrakan tanpa mengecek kurva di tengahnya.</p>
  </details>

  <details>
  <summary><h3>B. Arah vektor pendekatan (approach) dan orientasi tool</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada arah vektor pendekatan (approach) dan orientasi tool dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan makna fisik ketiga kolom matriks rotasi akhir ${}^0_{\text{TCP}} R = [\mathbf{n}, \mathbf{o}, \mathbf{a}]$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1 ($\mathbf{n}$, normal): arah samping alat</li>
    <li>Kolom 2 ($\mathbf{o}$, orientation): arah buka-tutup jari gripper</li>
    <li>Kolom 3 ($\mathbf{a}$, approach): arah maju mendekat menuju benda kerja</li>
    <li>Menarik mundur alat sebesar $-\delta \cdot \mathbf{a}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom ketiga matriks rotasi akhir ($\hat{\mathbf{z}}_{\text{TCP}}$ atau vektor approach $\mathbf{a}$) langsung menunjukkan arah gerak maju-mundur alat saat masuk/keluar benda kerja (Siciliano et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung titik aman pendekatan (pre-pick / retract) berjarak $h$ di depan target, gunakan $\mathbf{p}_{\text{aman}} = \mathbf{p}_{\text{target}} - h \cdot \mathbf{a}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila obor las berada di $[0,8, 0,2, 0,5]^T$ m dengan $\mathbf{a} = [0, 0, -1]^T$ (menghadap lurus bawah), titik mundur aman $0,1$ m berada di $[0,8, 0,2, 0,6]^T$ m. Latihan: kolom mana pada ${}^0_{\text{TCP}} R$ yang menunjukkan vektor approach alat? Jawaban: kolom ke-3 ($\mathbf{a}$ / sumbu Z lokal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma perencanaan gerak RRT.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung kolom matriks Bab 3.A dan Bab 11.C. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan offset retract selalu pada sumbu Z dunia saat alat sedang menghadap menyamping.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas posisi terhadap perubahan kecil sudut sendi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada sensitivitas posisi terhadap perubahan kecil sudut sendi dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan pergeseran ujung TCP akibat variasi sudut sendi kecil menggunakan aproksimasi diferensial sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep perubahan kecil $\Delta \mathbf{p} \approx J(\mathbf{q})\, \Delta \mathbf{q}$</li>
    <li>Contoh planar 2R: turunan parsial $x$ dan $y$ terhadap $\theta_1, \theta_2$</li>
    <li>Deteksi kondisi mendekati singularitas dari perubahan kecil yang hilang</li>
    <li>Pengantar sekilas menuju Jacobian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan pertama persamaan kinematika maju (FK) terhadap variabel sendi membentuk matriks Jacobian $J(\mathbf{q})$ yang menghubungkan kecepatan sendi dan kecepatan TCP (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan diferensiasi parsial terhadap $\theta_1$ dan $\theta_2$ pada rumus FK planar 2R untuk mengamati arah sensitivitas ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lengan 2R dengan $L_1=0,5, L_2=0,5$ m saat lurus ($\theta_1=\theta_2=0$), perubahan kecil $\Delta \theta_1 = 0,01$ rad menggeser ujung ke arah Y sebesar $1,0 \times 0,01 = 0,01$ m (10 mm), namun hampir 0 mm di arah X. Latihan: ke arah mana lengan lurus penuh tidak dapat bergerak secara instan? Jawaban: arah radial memanjang sepanjang sumbu lengan (sumbu X).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invers Jacobian maupun analisis gaya statis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar ringan menuju kinematika diferensial lanjutan. Rujukan: Craig (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perubahan sudut dalam derajat pada rumus diferensial $\Delta x = r\,\Delta \theta$.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung selisih jarak dan batas toleransi dua pose</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menghitung selisih jarak dan batas toleransi dua pose dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan norma Euclidean dan sudut jejak untuk membandingkan pose aktual vs pose target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat posisi: $e_p = ||\mathbf{p}_{\text{akt}} - \mathbf{p}_{\text{target}}||$</li>
    <li>Galat orientasi: $e_R = \arccos((\text{tr}(R_{\text{akt}}^T R_{\text{target}}) - 1)/2)$</li>
    <li>Menetapkan kriteria lulus uji konvergensi (mis. $e_p < 0,01$ mm)</li>
    <li>Penggunaan langsung untuk verifikasi solver IK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyatukan galat posisi dan galat orientasi menjadi dua angka skalar memudahkan pengecekan kelulusan setiap solusi inverse kinematics.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua galat setelah memasukkan kembali sudut solusi IK ke fungsi FK.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target $[0,5, 0,2, 0,3]^T$ m dan hasil FK $[0,5001, 0,1999, 0,3000]^T$ m memiliki $e_p = \sqrt{0,0001^2 + 0,0001^2} \approx 0,00014$ m (0,14 mm). Latihan: berapa $e_p$ jika selisih hanya pada sumbu Z sebesar 2 mm? Jawaban: 2 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik norma bobot penuh di $SE(3)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi utama saat berpindah ke Buku 28. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan pose robot hanya dari selisih nilai X tanpa memeriksa Y, Z, dan orientasi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan peran FK dalam perangkat lunak kontroler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan peran fk dalam perangkat lunak kontroler dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan fungsi FK di dalam arsitektur kendali robot real-time dan antarmuka teach pendant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan encoder tiap milidetik -> hitung FK -> tampilkan XYZ-RPY di layar</li>
    <li>Pemeriksaan batas ruang kerja lunak (soft limits)</li>
    <li>Uji anti-tabrakan geometri (collision checking)</li>
    <li>Masukan untuk kompensasi gravitasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali layar teach pendant menampilkan angka koordinat TCP saat ini, kontroler sedang menjalankan algoritma forward kinematics dari pembacaan encoder sendi secara real-time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami siklus: `Encoder -> q_i -> Model DH -> FK -> Layar XYZ/RPY`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat teknisi menggerakkan robot secara manual per sendi (mode Joint), layar XYZ tetap berubah mulus mengikuti perhitungan FK kontroler. Latihan: input utama yang dibaca kontroler untuk menampilkan koordinat Cartesian TCP adalah? Jawaban: posisi sudut/langkah semua encoder sendi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol bus EtherCAT motor servo.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori sebelum studi kasus Bab 16-17. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira robot memiliki sensor GPS/X-Y-Z langsung di ujung tangan untuk mengetahui posisinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Pemodelan DH Lengkap (Kasus 1-2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penyusunan tabel DH lengkap, perkalian matriks, dan verifikasi numerik dari awal hingga akhir untuk dua robot industri berbeda.</p>

  <details>
  <summary><h3>A. Kasus 1: Robot SCARA 4 DOF pick-and-place</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 1: robot scara 4 dof pick-and-place dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan memverifikasi pose TCP akhir lengkap dengan offset vakum gripper.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi: $d_1=0,35$ m, $a_1=0,30$ m, $a_2=0,25$ m, $d_4=0,08$ m, gripper $0,07$ m</li>
    <li>Tabel DH 4 baris Standard DH ($\alpha_2 = 180^\circ$)</li>
    <li>Uji pose $\mathbf{q} = [30^\circ, 60^\circ, 0,10\text{ m}, 0^\circ]$</li>
    <li>Verifikasi posisi X, Y, Z dan orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus SCARA menunjukkan bahwa seluruh geometri termasuk tinggi meja dan offset alat ujung dapat dihitung tanpa kesalahan hanya dari empat baris DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut gabungan $\theta_{12} = 90^\circ$, substitusi cos/sin, lalu tambahkan seluruh panjang vertikal dengan tanda konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x = 0,30\cos 30^\circ + 0,25\cos 90^\circ \approx 0,260$ m, $y = 0,30\sin 30^\circ + 0,25\sin 90^\circ = 0,400$ m, dan $z = 0,35 - 0,10 - 0,08 - 0,07 = 0,100$ m. Latihan: berapa tinggi $z$ jika langkah turun $d_3 = 0,05$ m? Jawaban: $0,150$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inverse kinematics SCARA.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis penuh Bab 8-9 dan 13. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan panjang gripper 0,07 m pada perhitungan tinggi akhir TCP.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Robot 6R spherical wrist (las busur)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 2: robot 6r spherical wrist (las busur) dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi posisi pergelangan, flange, dan ujung kawat las untuk satu pose kerja nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi: $d_1=0,45$ m, $a_2=0,60$ m, $d_4=0,55$ m, $d_6=0,10$ m, obor $0,20$ m lurus Z6</li>
    <li>Pose uji: $\theta = [0^\circ, 0^\circ, 0^\circ, 0^\circ, 0^\circ, 0^\circ]$ dan pose terputar</li>
    <li>Pemisahan posisi pusat pergelangan $O_w$ dan TCP</li>
    <li>Verifikasi arah vektor approach $\mathbf{a}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan jarak $d_6$ (flange) dan panjang obor las ($L_{\text{tool}}$) mempermudah kalibrasi ketika panjang kawat las berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung posisi pergelangan $\mathbf{p}_w$, lalu tambahkan $(d_6 + L_{\text{tool}}) \cdot \hat{\mathbf{z}}_6$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\mathbf{p}_w = [1,15, 0, 0,45]^T$ m dan obor menghadap maju horizontal $\hat{\mathbf{z}}_6 = [1, 0, 0]^T$, maka ujung kawat las (TCP) berada di $[1,15 + 0,30, 0, 0,45]^T = [1,45, 0, 0,45]^T$ m. Latihan: bila obor mengarah lurus ke bawah ($[0,0,-1]^T$), di mana posisi TCP? Jawaban: $[1,15, 0, 0,15]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika invers pengelasan.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis penuh Bab 11 dan 15.B. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai $d_4$ saat hanya panjang nozzle obor las yang diganti.</p>
  </details>

  <details>
  <summary><h3>C. Uji pendekatan (retract point) pada Kasus 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada uji pendekatan (retract point) pada kasus 2 dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung titik aman sebelum obor las menyentuh benda kerja menggunakan vektor approach.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target las $\mathbf{p}_{\text{target}}$ dan arah approach $\mathbf{a}$</li>
    <li>Jarak mundur aman $h = 0,08$ m</li>
    <li>Penerapan $\mathbf{p}_{\text{retract}} = \mathbf{p}_{\text{target}} - h \cdot \mathbf{a}$</li>
    <li>Verifikasi arah mundur menjauh dari pelat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menarik mundur sepanjang $-\mathbf{a}$ menjamin obor keluar tepat segaris sumbu nozzle tanpa menyenggol dinding kampuh las.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi koordinat titik TCP dan kolom ketiga matriks rotasi akhir ke rumus retract.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target $[1,15, 0, 0,15]^T$ m dengan $\mathbf{a} = [0, 0, -1]^T$ menghasilkan $\mathbf{p}_{\text{retract}} = [1,15, 0, 0,15]^T - 0,08[0, 0, -1]^T = [1,15, 0, 0,23]^T$ m. Latihan: hitung titik retract 0,10 m untuk arah $\mathbf{a} = [1, 0, 0]^T$ dari titik $[1,45, 0, 0,45]^T$. Jawaban: $[1,35, 0, 0,45]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghindaran tabrakan fixture penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 15.B secara langsung. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi $+h \cdot \mathbf{a}$ sehingga obor justru menabrak masuk lebih dalam ke pelat.</p>
  </details>

  <details>
  <summary><h3>D. Validasi sanitasi kedua kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada validasi sanitasi kedua kasus dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kedua model studi kasus lolos kelima uji sanitasi Bab 13.A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji baris bawah `[0, 0, 0, 1]`</li>
    <li>Uji ortonormalitas $R^T R = I$ dan $\det(R) = +1$</li>
    <li>Uji batas jangkauan maksimum</li>
    <li>Dokumentasi tabel ringkas hasil uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum digunakan di lapangan atau sebagai acuan solver IK, tiap model FK wajib tercatat lulus verifikasi matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel verifikasi: `Model | Pose Uji | det(R) | ||p|| <= sum(L) | Status`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Kasus 2, $\sum L = 0,45+0,60+0,55+0,10+0,20 = 1,90$ m, sehingga pose $[1,45, 0, 0,45]$ ($||\mathbf{p}|| \approx 1,52$ m) valid di dalam batas fisik. Latihan: mengapa cek `||p|| <= sum(L)` tidak mungkin salah? Jawaban: karena jarak garis lurus tidak pernah melebihi jumlah panjang seluruh segmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian dinamis motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 13.A. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah validasi setelah selesai menghitung manual.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pelajaran dari dua studi kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan pelajaran dari dua studi kasus dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menarik kesimpulan umum mengenai konsistensi penulisan tabel DH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara link tetap, variabel sendi, dan matriks tool</li>
    <li>Manfaat pengujian pose nol dan sudut $90^\circ$</li>
    <li>Peran kolom approach $\mathbf{a}$ dalam pemrograman proses</li>
    <li>Persiapan dua kasus lanjutan Bab 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kasus berbeda (SCARA dan 6R) menunjukkan bahwa satu kerangka kerja transformasi homogen sanggup memodelkan segala rantai terbuka industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format dokumentasi yang sama setiap kali membuat model robot baru di proyek nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: template satu halaman berisi gambar sumbu frame, tabel DH berlabel konvensi, dan 2 pose uji terverifikasi. Latihan: sebutkan perbedaan utama sumbu Z2 SCARA vs lengan 6R standar. Jawaban: SCARA sejajar vertikal (berbalik $180^\circ$), 6R membelok $90^\circ$ ke horizontal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan model paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 17 (transformasi sel dan quaternion). Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan tabel DH tanpa gambar skematik penempatan sumbu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Transformasi Sel, Kamera, dan Quaternion</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi latihan studi kasus untuk pemetaan antar-frame sel lengkap (World -> Base -> Tool -> Kamera) dan konversi orientasi quaternion.</p>

  <details>
  <summary><h3>A. Kasus 3: Memetakan posisi robot di dalam koordinat pabrik (World)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 3: memetakan posisi robot di dalam koordinat pabrik (world) dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pose benda di dunia dari posisi lokal yang dibaca robot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Base robot digeser $[2,0, 1,0, 0]^T$ m dan diputar $90^\circ$ di Z relatif dunia</li>
    <li>TCP terbaca di Base pada $[0,5, 0,0, 0,6]^T$ m</li>
    <li>Hitung ${}^W_B T$ dan ${}^W\mathbf{p}_{\text{TCP}}$</li>
    <li>Verifikasi manual tampak atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian ${}^W_B T\, {}^B\mathbf{p}$ secara serentak memutar dan menggeser koordinat lokal robot ke tata letak tunggal pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan $\mathbf{p}_W = R_z(90^\circ) \mathbf{p}_B + \mathbf{p}_{B\text{org}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R_z(90^\circ)[0,5, 0, 0,6]^T = [0, 0,5, 0,6]^T$, lalu ditambah $[2,0, 1,0, 0]^T$ memberi posisi dunia $[2,0, 1,5, 0,6]^T$ m. Latihan: bila base tidak diputar ($R=I$), di mana posisi dunia? Jawaban: $[2,5, 1,0, 0,6]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan GPS geodetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.B. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $[0,5, 0, 0,6]$ ke $[2,0, 1,0, 0]$ tanpa memutar terhadap sudut base $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 4: Mengubah deteksi kamera tetap ke koordinat Base robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 4: mengubah deteksi kamera tetap ke koordinat base robot dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan transformasi untuk sistem ambil-taruh berpemandu kamera.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui ${}^W_B T$ dan ${}^W_C T$ (kamera di atas meja)</li>
    <li>Kamera mendeteksi benda di ${}^C\mathbf{p}_{\text{obj}}$</li>
    <li>Hitung ${}^B\mathbf{p}_{\text{obj}} = ({}^W_B T)^{-1} {}^W_C T\, {}^C\mathbf{p}_{\text{obj}}$</li>
    <li>Verifikasi nilai koordinat akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai invers memungkinkan kamera memberi tahu robot posisi benda meski kamera dan robot memiliki kerangka referensi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu posisi benda di dunia ${}^W\mathbf{p} = {}^W_C T\, {}^C\mathbf{p}$, lalu terapkan invers ${}^B_W T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kamera di $[2,0, 1,5, 1,0]^T$ (menghadap bawah dengan $R_x(180^\circ)$) melihat benda di $[0,1, 0,2, 1,0]^T$ lokal kamera, maka di dunia benda berada di $[2,1, 1,3, 0]^T$ m. Latihan: matriks mana yang diinverskan untuk mengubah koordinat dunia ke base robot? Jawaban: ${}^W_B T$ menjadi $({}^W_B T)^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi intrinsik lensa kamera.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.C-D. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rotasi $180^\circ$ kamera menghadap ke bawah sehingga sumbu Y dan Z terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 5: Konversi orientasi Euler ZYX -> Matriks -> Quaternion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kasus 5: konversi orientasi euler zyx -> matriks -> quaternion dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih alur penuh konversi antar-ketiga representasi orientasi utama tanpa galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: yaw $\alpha = 60^\circ$, pitch $\beta = 0^\circ$, roll $\gamma = 0^\circ$</li>
    <li>Bentuk matriks $R = R_z(60^\circ)$</li>
    <li>Ubah ke quaternion satuan `[w, x, y, z]`</li>
    <li>Uji kembali norma = 1 dan konversi balik ke Euler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai konversi `Euler -> Matriks -> Quaternion` selalu menghasilkan orientasi fisik identik apabila urutan sumbu dan tanda sudut dijaga konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R$, cek $\det(R)=+1$, hitung quaternion, dan periksa $w^2+x^2+y^2+z^2 = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(\alpha=60^\circ, \beta=0^\circ, \gamma=0^\circ)$ -> $R_z(60^\circ)$ -> $q = [\cos 30^\circ, 0, 0, \sin 30^\circ] \approx [0,8660, 0, 0, 0,5000]$. Latihan: cek norma kuadrat $0,8660^2 + 0 + 0 + 0,5000^2$. Jawaban: $\approx 1,0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas singularitas saat pitch $90^\circ$ di sini (sudah di Bab 4.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3, 4, dan 5. Rujukan: Craig (2018), Bab 2 &amp; Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan `x, y, z, w` saat rumus mengharapkan `w, x, y, z`.</p>
  </details>

  <details>
  <summary><h3>D. Menangani dual-frame pada robot di atas rel linier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menangani dual-frame pada robot di atas rel linier dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan translasi rel dinamis dengan model FK lengan 6R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Translasi rel ${}^W_B T(d_{\text{rail}})$ sepanjang sumbu X</li>
    <li>Model lengan ${}^B_6 T(\mathbf{q})$</li>
    <li>Pose akhir ${}^W_6 T = {}^W_B T(d_{\text{rail}}) \cdot {}^B_6 T(\mathbf{q})$</li>
    <li>Dampak pergeseran rel terhadap batas pagar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan pergeseran rel sebagai matriks terpisah memungkinkan insinyur memakai ulang model 6R terverifikasi tanpa mengubah tabel DH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua nilai posisi rel (ujung kiri dan ujung kanan) untuk memastikan kedua posisi TCP tetap berada di dalam ruang kerja aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat rel bergerak dari $d_{\text{rail}}=0$ ke $d_{\text{rail}}=2,5$ m sementara sudut sendi lengan diam, koordinat X dunia TCP ikut bertambah tepat $+2,5$ m. Latihan: apakah orientasi matriks $R$ berubah saat rel bergerak lurus? Jawaban: tidak berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi waktu rel.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12.B. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung posisi rel dengan mengurangkan alih-alih menambahkan ke koordinat X dunia.</p>
  </details>

  <details>
  <summary><h3>E. Daftar cek akhir model transformasi sel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada daftar cek akhir model transformasi sel dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan semua kerangka referensi dalam proyek telah terdokumentasi dan teruji sebelum pemrograman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu World frame jelas untuk seluruh sel</li>
    <li>Label konvensi Standard/Modified DH tertulis eksplisit</li>
    <li>Semua offset TCP dan kamera terpisah dari DH robot</li>
    <li>Lima uji sanitasi lulus di semua pose uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi frame yang jernih menghemat berjam-jam waktu komisioning ketika tim mekanik, visi, dan pemrograman bekerja bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan diagram pohon transformasi (transform tree) pada halaman pertama dokumen perangkat lunak sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pohon `World -> Base -> Flange -> TCP` berdampingan dengan `World -> Camera -> Object`. Latihan: apa manfaat utama menggambar transform tree sebelum menulis kode? Jawaban: memastikan tidak ada frame yatim atau salah arah referensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi ROS TF2 XML.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus menuju bank soal Bab 18. Rujukan: Craig (2018), Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebarkan konstanta offset antar-frame di puluhan baris kode berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 28</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan latihan verifikasi menyeluruh atas matriks rotasi, transformasi homogen, quaternion, dan DH beserta jembatan resmi menuju Inverse Kinematics di Buku 28.</p>

  <details>
  <summary><h3>A. Latihan matriks rotasi dan invers ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan matriks rotasi dan invers ortogonal dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kecepatan evaluasi rotasi dasar, sifat $R^T R = I$, dan transformasi vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi vektor oleh $R_z(90^\circ)$ dan $R_x(90^\circ)$</li>
    <li>Invers rotasi memakai transpos</li>
    <li>Uji determinan $\det(R) = +1$</li>
    <li>Kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kefasihan memutar vektor satuan secara mental mencegah kesalahan tanda fatal saat memeriksa hasil program.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hasil kolom per kolom sesuai bayangan ke mana sumbu X, Y, dan Z lokal pergi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R_z(90^\circ)[0, 1, 0]^T = [-1, 0, 0]^T$. Invers dari $R_y(45^\circ)$ adalah $R_y(-45^\circ)$. Latihan: hitung $R_x(90^\circ)[0, 0, 1]^T$. Jawaban: $[0, -1, 0]^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 3. Rujukan: Craig (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $R_z(90^\circ)$ dan $R_z(-90^\circ)$ menghasilkan tanda sinus yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Latihan transformasi homogen 4x4 dan invers eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan transformasi homogen 4x4 dan invers eksak dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan perkalian berantai dan rumus invers $-R^T \mathbf{p}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dua matriks homogen 4x4</li>
    <li>Invers transformasi eksak</li>
    <li>Penyelesaian satu matriks tak diketahui</li>
    <li>Kunci jawaban eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus invers blok $SE(3)$ wajib dikuasai di luar kepala karena dipakai di hampir seluruh sistem visi dan kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung $-R^T \mathbf{p}$ secara berurutan: transpos $R$ dulu, kalikan $\mathbf{p}$, baru balik tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T$ dengan $R = R_z(90^\circ)$ dan $\mathbf{p} = [0, 2, 0]^T$: $R^T = R_z(-90^\circ)$, $R^T \mathbf{p} = [2, 0, 0]^T$, maka $-R^T \mathbf{p} = [-2, 0, 0]^T$. Latihan: bila $R = I$ dan $\mathbf{p} = [1, -3, 2]^T$, berapa blok translasi $T^{-1}$? Jawaban: $[-1, 3, -2]^T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal matriks umum non-homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 6. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $-R^T$ pada vektor $\mathbf{p}$ saat menghitung invers.</p>
  </details>

  <details>
  <summary><h3>C. Latihan quaternion dan uji sanitasi orientasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan quaternion dan uji sanitasi orientasi dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji konversi sumbu-sudut ke quaternion satuan dan pemeriksaan norma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk quaternion dari sumbu dan sudut</li>
    <li>Konjugat sebagai invers</li>
    <li>Uji norma satuan $= 1$</li>
    <li>Kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian memakai setengah sudut $\theta/2$ memastikan hasil orientasi selalu tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $w = \cos(\theta/2)$ dan kalikan $\hat{\mathbf{k}}$ dengan $\sin(\theta/2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi $60^\circ$ di sumbu Y ($\theta/2 = 30^\circ$) menghasilkan $q = [\cos 30^\circ, 0, \sin 30^\circ, 0] \approx [0,866, 0, 0,5, 0]$. Cek norma: $0,75 + 0,25 = 1,0$. Latihan: tulis konjugat invers dari $q$ tersebut. Jawaban: $[0,866, 0, -0,5, 0]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas SLERP simbolik panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 5. Rujukan: Siciliano et al. (2010), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\cos 60^\circ$ dan $\sin 60^\circ$ alih-alih $30^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Latihan FK planar 2R dan titik retract alat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan fk planar 2r dan titik retract alat dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan posisi TCP dan titik aman pendekatan dari parameter sudut nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>FK lengan 2R dengan sudut sembarang</li>
    <li>Hitung jarak radial dan sudut total</li>
    <li>Hitung titik retract $-h \cdot \mathbf{a}$</li>
    <li>Kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan FK dan vektor approach menuntaskan seluruh keterampilan inti Buku 27.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan posisi X dan Y secara terpisah memakai `c12` dan `s12` sebelum mengecek jarak total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2R $L_1=0,4$ m, $L_2=0,3$ m pada $\theta_1=0^\circ, \theta_2=180^\circ$ menghasilkan $x = 0,4 - 0,3 = 0,1$ m, $y = 0$. Latihan: pada pose tersebut, bila $h = 0,05$ m dan $\mathbf{a} = [-1, 0, 0]^T$, di mana titik retract? Jawaban: $[0,15, 0, 0]^T$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi balik (IK).</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 9 dan Bab 15.B. Rujukan: Craig (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menambahkan jarak mundur terhadap arah approach.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Bahasa Matriks Gerak dan jembatan menuju Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan bahasa matriks gerak dan jembatan menuju buku 28 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum capaian akhir Buku 27 dan membuka jalan menuju Inverse Kinematics di Buku 28.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguasai rotasi 3x3, Euler/RPY, quaternion, dan transformasi homogen 4x4</li>
    <li>Mampu menyusun tabel DH dan menghitung FK 2R hingga 6R</li>
    <li>Mampu memvalidasi model dengan 5 uji sanitasi dan vektor approach</li>
    <li>Transisi ke Buku 28: Inverse Kinematics (solusi analitis, geometris, multi-konfigurasi, dan decoupling)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah mahir menghitung pose TCP dari sudut sendi di Buku 27, Buku 28 akan membalik pertanyaan tersebut: sudut sendi mana yang menghasilkan pose target yang diinginkan?</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan fungsi `fk_chain` yang dibangun di Buku 27 untuk menguji kebenaran setiap solusi IK pada Buku 28.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh peta lanjut: Buku 26 (morfologi &amp; DOF) -> Buku 27 (transformasi homogen &amp; DH / FK) -> Buku 28 (inverse kinematics / IK). Latihan: bagaimana cara paling mudah memverifikasi bahwa solusi sudut sendi $\mathbf{q}^*$ dari Buku 28 benar? Jawaban: masukkan kembali $\mathbf{q}^*$ ke fungsi forward kinematics Buku 27 dan cek $e_p \approx 0, e_R \approx 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai menurunkan rumus inverse kinematics di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 27; pengantar langsung ke Buku 28. Rujukan: Craig (2018), Bab 3 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai Buku 28 sebelum benar-benar menguasai perkalian transformasi homogen dan DH.</p>
  </details>
</details>
