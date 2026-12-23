<h1>Torsi yang Menggerakkan: Dinamika Robot dari Newton-Euler ke Lagrange</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Buku 30 membahas pemodelan dinamika manipulator rantai terbuka dari hubungan torsi aktuator terhadap posisi, kecepatan, dan percepatan sendi (M(q) q_ddot + C(q, q_dot) q_dot + G(q) = tau) menggunakan dua pendekatan utama: algoritma rekursif Newton-Euler (lintasan keluar dan masuk) serta formulasi energi Euler-Lagrange beserta simbol Christoffel. Cakupan juga meliputi tensor inersia 3D, teorema sumbu sejajar, sifat struktural (simetri, definit positif, miring-simetri, linearitas parameter), gesekan viskos dan Coulomb, inersia rotor motor terpantul, dinamika ruang tugas, pemilihan aktuator (torsi RMS dan puncak), simulasi numerik RK4, dan pengantar identifikasi parameter. Kinematika posisi dan statika tetap pada Buku 28-29, robot beroda dibahas pada Buku 31, dan perancangan kendali gerak penuh dibahas pada Buku 33.</p>

<details>
<summary><h2>Bab 1: Mengapa Dinamika Robot Diperlukan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menjembatani kinematika dan statika dari Buku 29 menuju dinamika gerak penuh dengan membedakan analisis gaya diam dari gaya percepatan.</p>

  <details>
  <summary><h3>A. Dari statika ke dinamika manipulator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kondisi keseimbangan statis pada manipulator diam dari pengaruh gaya inersia ketika sendi bergerak dipercepat (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas berlakunya persamaan statika torsi sama dengan J transpose F.</li>
    <li>Peran percepatan sendi dan percepatan ujung efektor dalam memunculkan gaya dalam.</li>
    <li>Dampak massa tautan terhadap lonjakan torsi puncak pada start dan stop cepat.</li>
    <li>Alasan pengendali kinematis murni gagal melacak lintasan berkecepatan tinggi.</li>
    <li>Ringkasan peta konsep dari dinamika maju hingga dinamika mundur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statika mengasumsikan kecepatan dan percepatan nol, sedangkan dinamika memperhitungkan hubungan antara torsi aktuator tau, posisi q, kecepatan q_dot, dan percepatan q_ddot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model statis: tau = J(q)^T F. Model dinamis penuh: tau = M(q) q_ddot + C(q, q_dot) q_dot + G(q) + J(q)^T F_ext, dengan M matriks inersia, C istilah Coriolis/sentrifugal, dan G vektor gravitasi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>c</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li>p</li>
    <li> </li>
    <li>k</li>
    <li>u</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>m</li>
    <li>p</li>
    <li>u</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>r</li>
    <li>o</li>
    <li>f</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>w</li>
    <li>a</li>
    <li>k</li>
    <li>t</li>
    <li>u</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi apakah kecepatan dan percepatan operasi dapat diabaikan dibanding gaya gravitasi.', 'Hitung rasio torsi statis terhadap torsi percepatan maksimum pada profil lintasan kerja.', 'Tentukan apakah pemilihan motor membutuhkan model dinamis penuh.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah tautan tunggal bermassa m = 2 kg, panjang L = 0,5 m (pusat massa di L/2) diputar horizontal (tanpa gravitasi) dengan percepatan sudut q_ddot = 10 rad/s^2. Hitung torsi minimum bila I = (1/3) m L^2. Kunci jawaban: I = (1/3)(2)(0,25) = 0,1667 kg m^2; torsi tau = I * q_ddot = 1,667 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya memperkenalkan kebutuhan analisis dinamika tanpa menurunkan persamaan energi atau rekursi Newton-Euler.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan hasil torsi statis Buku 29 dengan kebutuhan kontrol gerak dinamis yang dibahas tuntas pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>B. Dinamika maju dan dinamika mundur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perumusan masalah dinamika maju untuk simulasi dan dinamika mundur untuk pengendalian serta pemilihan aktuator (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan dan keluaran pada dinamika maju (forward dynamics).</li>
    <li>Masukan dan keluaran pada dinamika mundur (inverse dynamics).</li>
    <li>Peran dinamika maju dalam simulator fisika dan uji stabilitas.</li>
    <li>Peran dinamika mundur dalam umpan maju torsi dan penentuan ukuran motor.</li>
    <li>Kompleksitas komputasi kedua masalah untuk manipulator n sendi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinamika maju memetakan (q, q_dot, tau) ke q_ddot, sedangkan dinamika mundur memetakan (q, q_dot, q_ddot) ke torsi tau yang diperlukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dinamika maju: q_ddot = M(q)^(-1) [tau - C(q, q_dot) q_dot - G(q)]. Dinamika mundur: tau = M(q) q_ddot + C(q, q_dot) q_dot + G(q).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>k</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>p</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>o</li>
    <li>u</li>
    <li>t</li>
    <li>p</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>o</li>
    <li>b</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>b</li>
    <li>u</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan variabel yang diketahui dari sensor atau rencana lintasan.', 'Pilih formulasi mundur bila lintasan q(t), q_dot(t), q_ddot(t) sudah dirancang.', 'Pilih formulasi maju bila torsi motor diterapkan dan respons gerak ingin disimulasikan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika M = 0,5 kg m^2, C*q_dot = 0,4 N m, G = 1,6 N m, dan torsi terpasang tau = 3,5 N m, hitung percepatan sudut pada masalah dinamika maju. Kunci jawaban: q_ddot = (3,5 - 0,4 - 1,6) / 0,5 = 3,0 rad/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas algoritma integrasi numerik Runge-Kutta secara rinci.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi kerangka pemakaian bagi metode Newton-Euler (Bab 6-7) dan Lagrange (Bab 8-9).</p>
  </details>

  <details>
  <summary><h3>C. Struktur baku persamaan gerak manipulator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali empat komponen fisik utama dalam persamaan gerak standar manipulator rantai terbuka (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fisik matriks inersia M(q) yang simetris dan definit positif.</li>
    <li>Makna suku sentrifugal (kuadrat kecepatan satu sendi) dan Coriolis (perkalian dua kecepatan sendi).</li>
    <li>Makna vektor torsi gravitasi G(q) sebagai turunan energi potensial.</li>
    <li>Suku tambahan akibat gesekan sendi dan gaya kontak lingkungan.</li>
    <li>Satuan konsisten setiap suku dalam sistem SI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris ke-i persamaan gerak menyatakan keseimbangan torsi/gaya umum pada sendi ke-i dengan satuan N m (sendi revolut) atau N (sendi prismatik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M(q) q_ddot + c(q, q_dot) + g(q) + tau_f(q_dot) = tau - J(q)^T F_ext, dengan M(q) berukuran n x n.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>C</li>
    <li>o</li>
    <li>r</li>
    <li>i</li>
    <li>o</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>u</li>
    <li>n</li>
    <li>c</li>
    <li>u</li>
    <li>l</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>o</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>u</li>
    <li>m</li>
    <li>i</li>
    <li>,</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>u</li>
    <li>l</li>
    <li>t</li>
    <li>i</li>
    <li>-</li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Periksa dimensi setiap matriks dan vektor agar cocok dengan derajat kebebasan n.', 'Verifikasi bahwa M(q) simetris dan seluruh nilai eigennya positif.', 'Pisahkan suku yang bergantung pada percepatan, kecepatan kuadratik, dan posisi saja.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada lengan 2R dengan q_dot_1 = 2 rad/s, q_dot_2 = 0, dan q_ddot = 0, suku kecepatan manakah yang tetap muncul? Kunci jawaban: Suku sentrifugal proportional terhadap q_dot_1^2 pada persamaan sendi 2, bukan suku Coriolis karena q_dot_2 = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Belum menurunkan ekspresi eksplisit elemen M, C, dan G untuk tautan multi-derajat.</p>

  <h4>Kesalahan umum</h4>
  <p>Dipakai sebagai format keluaran seragam sepanjang Bab 8 sampai Bab 16.</p>
  </details>

  <details>
  <summary><h3>D. Sistem satuan dan konsistensi dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konsistensi satuan SI pada massa, panjang, momen inersia, kecepatan sudut, dan torsi dalam seluruh pemodelan dinamika (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi panjang dari mm ke meter dan massa dari gram ke kilogram.</li>
    <li>Konversi momen inersia CAD dari kg mm^2 ke kg m^2.</li>
    <li>Konversi kecepatan sudut dari rpm atau derajat/detik ke rad/s.</li>
    <li>Pengecekan homogenitas dimensi pada setiap suku persamaan Lagrange.</li>
    <li>Kesalahan faktor 10^6 paling umum saat mengimpor data dari perangkat lunak CAD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan standar SI untuk dinamika rotasi adalah kg (massa), m (panjang), s (waktu), rad (sudut), kg m^2 (inersia), N (gaya), dan N m (torsi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 kg m^2 = 10^6 kg mm^2 = 10^4 kg cm^2. 1 rpm = 2*pi/60 rad/s. 1 deg/s = pi/180 rad/s.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>I</li>
    <li>_</li>
    <li>z</li>
    <li>z</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>k</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>m</li>
    <li>^</li>
    <li>2</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>r</li>
    <li>u</li>
    <li>m</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>N</li>
    <li> </li>
    <li>m</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li>u</li>
    <li> </li>
    <li>j</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ubah seluruh dimensi geometri ke meter sebelum menghitung volume atau inersia.', 'Konversi tabel massa dan tensor inersia dari CAD ke kg dan kg m^2.', 'Uji satu angka acak dengan analisis dimensi N m = kg m^2 / s^2.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Data CAD menunjukkan I_zz = 4500 kg mm^2. Hitung nilainya dalam kg m^2. Kunci jawaban: 4500 * 10^(-6) = 0,0045 kg m^2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas standar toleransi manufaktur atau pemilihan material logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi daftar periksa awal sebelum memasukkan angka ke contoh tensor inersia Bab 3 dan perhitungan aktuator Bab 15.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pemetaan kualitatif sumber torsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kondisi gerak mana yang didominasi oleh gravitasi, inersia, atau suku kecepatan kuadratik pada tugas pick-and-place (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase akselerasi awal ketika kecepatan masih rendah.</li>
    <li>Fase jelajah berkecepatan tinggi dengan percepatan nol.</li>
    <li>Fase menahan beban diam pada posisi horizontal.</li>
    <li>Fase deselerasi menuju titik berhenti.</li>
    <li>Interpretasi profil torsi terhadap kurva daya motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dominasi suku dinamika ditentukan oleh perbandingan magnitudo relatif M q_ddot, C q_dot, dan G sepanjang profil waktu t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio dominasi inersia terhadap gravitasi: r_IG = ||M q_ddot|| / ||G||. Jika r_IG >> 1, percepatan mendominasi; jika r_IG << 1, gravitasi mendominasi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>n</li>
    <li>c</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>-</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>b</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>b</li>
    <li>u</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>f</li>
    <li>a</li>
    <li>s</li>
    <li>e</li>
    <li> </li>
    <li>a</li>
    <li>k</li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi q, q_dot, dan q_ddot pada tiap fase lintasan.', 'Bandingkan torsi masing-masing komponen secara terpisah.', 'Tandai momen torsi puncak untuk pemilihan kapasitas aktuator.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Robot menahan beban 5 kg diam horizontal di lengan 0,6 m dengan g = 9,81 m/s^2. Suku mana yang aktif dan berapa besarnya? Kunci jawaban: Hanya gravitasi G = 5 * 9,81 * 0,6 = 29,43 N m; suku inersia dan Coriolis nol.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada estimasi awal satu dimensi tanpa perhitungan tensor inersia penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempersiapkan intuisi fisik sebelum mempelajari kinematika percepatan di Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kecepatan dan Percepatan Benda Tegar</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum perambatan kecepatan dan percepatan linier maupun sudut antar kerangka tautan sebagai bahan baku algoritma Newton-Euler.</p>

  <details>
  <summary><h3>A. Turunan waktu vektor dalam kerangka berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema transport untuk menghitung turunan waktu suatu vektor yang diamati dari kerangka berputar (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan laju perubahan vektor dilihat dari kerangka tetap vs kerangka lokal.</li>
    <li>Asal-usul suku perkalian silang omega x r.</li>
    <li>Penerapan teorema transport dua kali untuk memperoleh percepatan.</li>
    <li>Arti fisik suku percepatan Coriolis dan sentripetal.</li>
    <li>Notasi indeks kerangka {A} dan {B}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap vektor p yang dinyatakan di kerangka {B} yang berputar dengan kecepatan sudut omega relatif terhadap {A}, turunan waktu di {A} mengandung laju lokal ditambah omega x p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(dp/dt)_A = (dp/dt)_B + omega x p. Turunan kedua: (d^2p/dt^2)_A = (d^2p/dt^2)_B + 2 omega x (dp/dt)_B + alpha x p + omega x (omega x p).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>r</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>x</li>
    <li> </li>
    <li>v</li>
    <li>_</li>
    <li>r</li>
    <li>e</li>
    <li>l</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>j</li>
    <li>u</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>u</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>(</li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>r</li>
    <li>i</li>
    <li>s</li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>)</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi vektor posisi p dan kecepatan sudut kerangka omega.', 'Nyatakan seluruh vektor dalam kerangka yang sama sebelum melakukan perkalian silang.', 'Jumlahkan laju lokal dengan suku akibat rotasi kerangka.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah vektor p = (1, 0, 0)^T m diam dalam kerangka yang berputar omega = (0, 0, 2)^T rad/s tanpa percepatan sudut. Hitung kecepatan dan percepatannya. Kunci jawaban: v = omega x p = (0, 2, 0)^T m/s; a = omega x v = (-4, 0, 0)^T m/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas dinamika quaternion atau parameter Euler untuk rotasi umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi dasar penurunan rekursi percepatan maju pada Bab 6.</p>
  </details>

  <details>
  <summary><h3>B. Perambatan kecepatan sudut dan linier antar tautan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan rekursif kecepatan sudut dan kecepatan titik asal kerangka dari tautan i ke tautan i+1 (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan kecepatan sudut pada sendi revolut sepanjang sumbu z.</li>
    <li>Kesamaan kecepatan sudut antar tautan pada sendi prismatik.</li>
    <li>Transformasi kecepatan linier menggunakan matriks rotasi antar kerangka.</li>
    <li>Kontribusi omega_i x P_{i+1} terhadap kecepatan titik asal tautan berikutnya.</li>
    <li>Inisialisasi kondisi dasar kerangka {0} yang diam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai serial terbuka, kecepatan tautan i+1 adalah jumlah kecepatan tautan i yang diproyeksikan ke kerangka {i+1} ditambah kecepatan relatif sendi i+1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sendi revolut: ^{i+1}omega_{i+1} = ^{i+1}_i R ^i omega_i + q_dot_{i+1} ^{i+1}Z_{i+1}; ^{i+1}v_{i+1} = ^{i+1}_i R (^i v_i + ^i omega_i x ^i P_{i+1}).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>^</li>
    <li>i</li>
    <li> </li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan ^0 omega_0 = 0 dan ^0 v_0 = 0 untuk basis diam.', 'Terapkan rotasi ^{i+1}_i R untuk menyamakan basis vektor.', 'Tambahkan suku kecepatan sendi sesuai jenis revolut atau prismatik.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Lengan planar 2R, L1 = 0,5 m, q_dot_1 = 3 rad/s, q_dot_2 = 1 rad/s. Hitung kecepatan sudut tautan 2 terhadap basis. Kunci jawaban: omega_2 = q_dot_1 + q_dot_2 = 4 rad/s searah sumbu z.</p>

  <h4>Keterkaitan</h4>
  <p>Berfokus pada kinematika rantai terbuka serial tanpa loop tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi versi rekursif yang setara dengan Jacobian kecepatan pada Buku 29.</p>
  </details>

  <details>
  <summary><h3>C. Perambatan percepatan sudut dan linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan rekursif percepatan sudut dan linier titik asal kerangka untuk sendi revolut maupun prismatik (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya suku perkalian silang omega_i x (q_dot_{i+1} z) pada percepatan sudut.</li>
    <li>Suku tangensial alpha_i x P_{i+1} dan sentripetal omega_i x (omega_i x P_{i+1}).</li>
    <li>Suku percepatan Coriolis 2 omega_i x (d_dot_{i+1} z) khusus sendi prismatik.</li>
    <li>Trik standar memasukkan percepatan gravitasi sebagai percepatan awal basis ^0 a_0 = -g.</li>
    <li>Efisiensi penyimpanan variabel perantara untuk rekursi dalam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan total setiap kerangka dihitung berurutan dari basis ke ujung efektor menggunakan kecepatan sudut dan linier yang sudah diperoleh sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Revolut: ^{i+1}alpha_{i+1} = R (^i alpha_i) + (R ^i omega_i) x q_dot_{i+1} z + q_ddot_{i+1} z; ^{i+1}a_{i+1} = R (^i alpha_i x ^i P + ^i omega_i x (^i omega_i x ^i P) + ^i a_i).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>a</li>
    <li>w</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>f</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li>k</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Atur ^0 alpha_0 = 0 dan ^0 a_0 = -g (dengan g = (0, 0, -9,81)^T bila z ke atas).', 'Hitung percepatan sudut sebelum percepatan linier pada tiap indeks i.', 'Simpan nilai ^{i+1}alpha_{i+1}, ^{i+1}omega_{i+1}, dan ^{i+1}a_{i+1}.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Bila sumbu z mengarah vertikal ke atas dan g = 9,81 m/s^2 ke bawah, berapa nilai awal ^0 a_0 pada trik Newton-Euler? Kunci jawaban: ^0 a_0 = (0, 0, +9,81)^T m/s^2 untuk meniru gaya berat seolah basis dipercepat ke atas.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas fleksibilitas elastis tautan atau getaran struktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung digunakan sebagai langkah pertama dalam Bab 6.</p>
  </details>

  <details>
  <summary><h3>D. Percepatan pusat massa setiap tautan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung percepatan linier titik pusat massa C_i dari percepatan titik asal kerangka {i} (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor posisi pusat massa ^i P_{C_i} dinyatakan dalam kerangka lokal tautan i.</li>
    <li>Hubungan kinematis titik tetap dalam benda tegar.</li>
    <li>Mengapa percepatan pusat massa selalu dihitung pada kerangka {i}.</li>
    <li>Penyederhanaan bila pusat massa berhimpit dengan sumbu sendi.</li>
    <li>Kaitan langsung dengan hukum kedua Newton F_i = m_i a_{C_i}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan pusat massa tautan i diperoleh dari percepatan titik asal kerangka {i} ditambah percepatan tangensial dan sentripetal akibat jarak offset ^i P_{C_i}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^i a_{C_i} = ^i alpha_i x ^i P_{C_i} + ^i omega_i x (^i omega_i x ^i P_{C_i}) + ^i a_i.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>^</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>^</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>_</li>
    <li>{</li>
    <li>C</li>
    <li>_</li>
    <li>i</li>
    <li>}</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Baca koordinat pusat massa ^i P_{C_i} dari data CAD pada kerangka lokal {i}.', 'Hitung suku tangensial dan sentripetal dengan ^i omega_i dan ^i alpha_i.', 'Jumlahkan dengan ^i a_i untuk memperoleh vektor gaya inersia.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah tautan diam pada pangkal (^i a_i = 0) berputar omega = (0,0,2)^T rad/s, alpha = (0,0,0)^T, pusat massa di P_C = (0,3, 0, 0)^T m. Hitung a_C. Kunci jawaban: a_C = omega x (omega x P_C) = (-1,2, 0, 0)^T m/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada benda tegar dengan pusat massa tetap di kerangka lokal.</p>

  <h4>Kesalahan umum</h4>
  <p>Dipakai langsung untuk membentuk gaya neto F_i = m_i a_{C_i} pada Bab 6.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perambatan kinematika 2R planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh besaran kecepatan dan percepatan rekursif untuk manipulator 2R planar pada satu konfigurasi (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan rotasi ^{1}_0 R dan ^{2}_1 R serta vektor P.</li>
    <li>Menghitung omega_1, omega_2, alpha_1, alpha_2 secara berurutan.</li>
    <li>Menghitung percepatan titik asal a_1 dan a_2 dengan pengaruh gravitasi.</li>
    <li>Memeriksa percepatan pusat massa kedua tautan.</li>
    <li>Memvalidasi hasil terhadap turunan analitis x(t), y(t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manipulator 2R planar menyediakan tolok ukur paling bersih untuk memverifikasi rumus rekursif tanpa kompleksitas tiga dimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada posisi q1 = 0, q2 = 0 (lurus horizontal), dengan z ke atas dan gravitasi ke arah -y: ^0 a_0 = (0, +g, 0)^T.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>m</li>
    <li>b</li>
    <li>u</li>
    <li> </li>
    <li>Y</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>Z</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>p</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li>r</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan nilai L1, L2, P_C1, P_C2, q, q_dot, q_ddot.', 'Jalankan perambatan i = 0 ke 1, lalu i = 1 ke 2.', 'Bandingkan nilai ^2 a_{C2} terhadap proyeksi turunan kedua posisi global.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk L1 = 1 m, P_C1 = (0,5, 0, 0)^T m, q1 = 0, q_dot_1 = 0, q_ddot_1 = 2 rad/s^2, tanpa gravitasi, hitung ^1 a_{C1}. Kunci jawaban: ^1 a_{C1} = (0, 1,0, 0)^T m/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya untuk dua sendi revolut sebidang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi data uji standar sebelum menyelesaikan torsi lengkap di Bab 6 dan Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Distribusi Massa dan Tensor Inersia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara mendeskripsikan massa, pusat massa, dan tensor inersia benda tegar tiga dimensi dalam kerangka lokal tautan.</p>

  <details>
  <summary><h3>A. Momen inersia dan produk inersia 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan sembilan komponen tensor inersia benda tegar dalam suatu kerangka referensi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fisik elemen diagonal I_xx, I_yy, I_zz terhadap hambatan rotasi.</li>
    <li>Makna fisik elemen luar diagonal (produk inersia) I_xy, I_xz, I_yz.</li>
    <li>Sifat simetri matriks tensor inersia I = I^T.</li>
    <li>Pengaruh bidang simetri benda terhadap hilangnya produk inersia.</li>
    <li>Ketidaksamaan segitiga bagi momen inersia utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tensor inersia adalah matriks simetris 3 x 3 yang merangkum distribusi kuadrat jarak massa benda terhadap tiga sumbu ortogonal kerangka lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_xx = integral (y^2 + z^2) dm; I_xy = -integral (x y) dm (konvensi tanda negatif di luar diagonal mengikuti Craig dan Siciliano).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>b</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>g</li>
    <li>o</li>
    <li>n</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>n</li>
    <li>s</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>f</li>
    <li>o</li>
    <li>r</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan kerangka koordinat tepat di pusat massa benda.', 'Evaluasi atau baca dari CAD elemen diagonal dan produk inersia.', 'Periksa konvensi tanda produk inersia perangkat lunak CAD sebelum menyalinnya.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah benda berbentuk balok seragam homogen berdimensi a x b x c dengan pusat massa di asal. Elemen luar diagonal manakah yang tidak nol? Kunci jawaban: Semua produk inersia nol karena ketiga bidang koordinat adalah bidang simetri balok.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas benda lunak atau fluida di dalam wadah.</p>

  <h4>Kesalahan umum</h4>
  <p>Digunakan langsung pada persamaan Euler N_i = I alpha + omega x (I omega) di Bab 5.</p>
  </details>

  <details>
  <summary><h3>B. Teorema sumbu sejajar (Steiner 3D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser tensor inersia dari pusat massa ke titik asal kerangka sendi menggunakan teorema sumbu sejajar versi matriks (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa menggeser sumbu sejajar selalu menambah elemen diagonal.</li>
    <li>Perubahan produk inersia ketika vektor offset memiliki dua komponen tak nol.</li>
    <li>Bentuk matriks padat memakai identitas dan outer product r r^T.</li>
    <li>Verifikasi kasus 1D I = I_c + m d^2 sebagai kejadian khusus.</li>
    <li>Pengecekan apakah tensor inersia hasil tetap definit positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika I_C adalah tensor inersia terhadap pusat massa dan r vektor dari titik baru O ke pusat massa C, maka tensor inersia terhadap O meningkat sebesar m (r^T r I_3 - r r^T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_O = I_C + m [ (r^T r) E_3 - r r^T ], dengan E_3 matriks identitas 3 x 3.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>^</li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pastikan I_C dan vektor offset r dinyatakan pada orientasi kerangka yang sama.', 'Hitung r^T r (kuadrat jarak) dan matriks r r^T.', 'Tambahkan suku translasi m [(r^T r) E_3 - r r^T] ke I_C.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Batang ramping m = 3 kg, L = 1 m, I_zz,C = (1/12) m L^2 = 0,25 kg m^2 digeser r = (0,5, 0, 0)^T m. Hitung I_zz,O. Kunci jawaban: I_zz,O = 0,25 + 3*(0,25 - 0) = 1,0 kg m^2 (sesuai rumus ujung batang (1/3) m L^2).</p>

  <h4>Keterkaitan</h4>
  <p>Hanya berlaku untuk translasi kerangka tanpa rotasi sumbu.</p>

  <h4>Kesalahan umum</h4>
  <p>Sering dipakai saat menggabungkan inersia tautan dan beban ujung efektor di Bab 14.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi rotasi tensor inersia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memutar representasi tensor inersia dari satu orientasi kerangka lokal ke kerangka lainnya (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum transformasi similaritas matriks untuk tensor orde dua.</li>
    <li>Mengapa rotasi tidak mengubah trace (jumlah diagonal) dan determinan tensor.</li>
    <li>Memindahkan tensor dari kerangka utama CAD ke kerangka DH robot.</li>
    <li>Menentukan sumbu utama inersia melalui diagonalisasi nilai eigen.</li>
    <li>Pengaruh konvensi arah matriks rotasi ^A_B R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat orientasi kerangka berubah oleh matriks rotasi R = ^A_B R, tensor inersia berubah mengikuti transformasi similaritas R I_B R^T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^A I = ^A_B R (^B I) (^A_B R)^T.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>e</li>
    <li> </li>
    <li>(</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>R</li>
    <li>^</li>
    <li>T</li>
    <li> </li>
    <li>I</li>
    <li> </li>
    <li>R</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>b</li>
    <li>u</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>R</li>
    <li> </li>
    <li>I</li>
    <li> </li>
    <li>R</li>
    <li>^</li>
    <li>T</li>
    <li>)</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pastikan matriks R adalah rotasi yang memetakan vektor dari kerangka {B} ke {A}.', 'Kalikan R dengan I_B lalu kalikan hasilnya dari kanan dengan R^T.', 'Uji simetri dan nilai trace matriks hasil untuk memastikan tidak ada kesalahan urutan perkalian.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika tensor diagonal I_B = diag(1, 4, 5) diputar 90 derajat mengelilingi sumbu z, tentukan I_A. Kunci jawaban: Sumbu x dan y bertukar peran sehingga I_A = diag(4, 1, 5) kg m^2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas optimasi bentuk mekanik untuk meminimalkan inersia.</p>

  <h4>Kesalahan umum</h4>
  <p>Wajib dikuasai saat menggabungkan model 3D ke tabel parameter dinamika pada Bab 14.</p>
  </details>

  <details>
  <summary><h3>D. Inersia bentuk geometri standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi awal tensor inersia untuk tautan robot berupa batang ramping, silinder pejal, dan balok (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus momen inersia batang tipis terhadap pusat massa.</li>
    <li>Rumus momen inersia silinder pejal dan silinder berongga terhadap sumbu utama.</li>
    <li>Rumus momen inersia balok pejal berdimensi a x b x c.</li>
    <li>Menghitung massa tautan gabungan dari densitas dan volume.</li>
    <li>Kapan pendekatan geometri sederhana sudah memadai dibanding CAD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi benda sederhana berguna untuk estimasi cepat ukuran motor dan verifikasi kewajaran angka keluaran perangkat lunak CAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Silinder pejal (jari-jari r, tinggi h sepanjang z): I_zz = 0,5 m r^2; I_xx = I_yy = (1/12) m (3 r^2 + h^2). Balok (a x b x c): I_xx = (1/12) m (b^2 + c^2).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>-</li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>l</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>1</li>
    <li>2</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>u</li>
    <li>m</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>l</li>
    <li>o</li>
    <li>k</li>
    <li>/</li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ubah setiap tautan kompleks menjadi gabungan primitif balok/silinder.', 'Hitung massa dan tensor lokal setiap komponen.', 'Geser dan jumlahkan semua komponen pada pusat massa gabungan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah silinder aluminium pejal m = 2 kg, jari-jari r = 0,05 m, tinggi h = 0,4 m sepanjang sumbu z. Hitung I_zz dan I_xx terhadap pusat massa. Kunci jawaban: I_zz = 0,5(2)(0,0025) = 0,0025 kg m^2; I_xx = (2/12)(0,0075 + 0,16) = 0,0279 kg m^2.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada benda pejal homogen berdensitas konstan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyediakan data numerik bagi contoh dinamika pada Bab 8 dan Bab 15.</p>
  </details>

  <details>
  <summary><h3>E. Latihan ekstraksi dan validasi tensor dari CAD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur audit untuk data massa, pusat massa, dan tensor inersia yang diekspor dari CAD ke simulator robot (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kesamaan lokasi dan orientasi kerangka ekspor CAD dengan kerangka DH.</li>
    <li>Uji ketidaksamaan segitiga I_1 + I_2 >= I_3 pada nilai eigen.</li>
    <li>Uji definit positif seluruh nilai eigen tensor inersia.</li>
    <li>Memeriksa kelayakan massa total dengan menimbang prototipe atau tabel material.</li>
    <li>Mendokumentasikan lokasi rujukan (pusat massa vs titik asal sendi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi tensor inersia mencegah simulator meledak akibat matriks massa M(q) yang tidak definit positif karena kesalahan ekspor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat fisis wajib tensor utama (I1, I2, I3): I1 > 0, I2 > 0, I3 > 0 serta I1 + I2 >= I3, I2 + I3 >= I1, dan I3 + I1 >= I2.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>C</li>
    <li>A</li>
    <li>D</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>g</li>
    <li>l</li>
    <li>o</li>
    <li>b</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ekspor massa, P_C, dan I_C dalam satuan SI.', 'Hitung nilai eigen I_C dan periksa ketiganya positif.', 'Verifikasi ketidaksamaan segitiga pada ketiga nilai eigen.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Seorang insinyur melaporkan nilai eigen tensor I_C = (0,02, 0,03, 0,08) kg m^2. Apakah tensor ini valid secara fisis? Kunci jawaban: Tidak valid, karena 0,02 + 0,03 = 0,05 < 0,08 melanggar ketidaksamaan segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak mencakup eksperimen identifikasi parameter inersia dari data motor nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi prasyarat kualitas data sebelum membangun model penuh pada Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Energi Kinetik dan Energi Potensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum energi mekanik total rantai manipulator sebagai dasar penurunan persamaan Euler-Lagrange.</p>

  <details>
  <summary><h3>A. Energi kinetik translasi dan rotasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan energi kinetik total satu tautan benda tegar sebagai jumlah energi translasi pusat massa dan energi rotasi (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik translasi (1/2) m v_C^T v_C.</li>
    <li>Energi kinetik rotasi (1/2) omega^T I_C omega.</li>
    <li>Alasan bentuk kuadratik menjamin energi kinetik selalu tidak negatif.</li>
    <li>Sifat invariansi energi terhadap pemilihan kerangka referensi.</li>
    <li>Energi kinetik total rantai sebagai penjumlahan atas semua n tautan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total energi kinetik K(q, q_dot) merupakan fungsi skalar kuadratik terhadap kecepatan sendi q_dot yang menghasilkan matriks inersia manipulator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>K_i = (1/2) m_i v_{C_i}^T v_{C_i} + (1/2) omega_i^T I_{C_i} omega_i; K = sum_{i=1}^n K_i = (1/2) q_dot^T M(q) q_dot.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>l</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>I</li>
    <li>_</li>
    <li>C</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan v_{C_i} dan omega_i memakai Jacobian pusat massa J_{vi} dan J_{wi}.', 'Substitusikan ke ekspresi energi kinetik tiap tautan.', 'Jumlahkan kontribusi seluruh tautan untuk memperoleh K total.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Tautan m = 2 kg memiliki v_C = (1, 0, 0)^T m/s, omega = (0, 0, 3)^T rad/s, dan I_zz,C = 0,1 kg m^2. Hitung K. Kunci jawaban: K = 0,5(2)(1) + 0,5(0,1)(9) = 1,0 + 0,45 = 1,45 J.</p>

  <h4>Keterkaitan</h4>
  <p>Mengabaikan energi kinetik rotor motor kecuali dimodelkan terpisah pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung digunakan untuk menyusun matriks inersia M(q) di Bab 8.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun energi kinetik lewat Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk eksplisit matriks inersia M(q) dari Jacobian linier dan sudut setiap pusat massa (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan v_{C_i} = J_{vi}(q) q_dot dan omega_i = J_{wi}(q) q_dot.</li>
    <li>Transformasi tensor inersia ke kerangka basis R_i I_{C_i} R_i^T.</li>
    <li>Rumus umum M(q) sebagai jumlah n suku matriks simetris.</li>
    <li>Bukti langsung simetri M(q) = M(q)^T.</li>
    <li>Alasan elemen M_ij merepresentasikan kopling inersia antar sendi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menuliskan kecepatan pusat massa melalui Jacobian, matriks inersia manipulator M(q) terbaca langsung tanpa perlu ekspansi manual panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M(q) = sum_{i=1}^n [ m_i J_{vi}(q)^T J_{vi}(q) + J_{wi}(q)^T R_i(q) I_{C_i} R_i(q)^T J_{wi}(q) ].</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>a</li>
    <li>m</li>
    <li>p</li>
    <li>u</li>
    <li>r</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>J</li>
    <li>_</li>
    <li>{</li>
    <li>w</li>
    <li>i</li>
    <li>}</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>I</li>
    <li>_</li>
    <li>{</li>
    <li>C</li>
    <li>_</li>
    <li>i</li>
    <li>}</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>o</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>R</li>
    <li>_</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung Jacobian parsial J_{vi} dan J_{wi} untuk tiap pusat massa (kolom > i bernilai nol).', 'Putar tensor I_{C_i} ke kerangka basis dengan R_i.', 'Evaluasi jumlah kedua suku atas seluruh tautan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Mengapa kolom ke-j pada J_{vi} bernilai nol untuk semua j > i? Kunci jawaban: Karena gerak sendi hilir (j > i) tidak menggerakkan tautan hulu i pada rantai serial terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada rantai serial terbuka dengan tautan tegar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjembatani materi Jacobian Buku 29 langsung ke matriks massa M(q) Bab 8.</p>
  </details>

  <details>
  <summary><h3>C. Energi potensial gravitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan energi potensial gravitasi total rantai manipulator sebagai fungsi posisi sendi q (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi energi potensial U_i = -m_i g^T p_{C_i}.</li>
    <li>Kebebasan memilih datum nol energi potensial.</li>
    <li>Ketergantungan U(q) hanya pada konfigurasi posisi q (tidak bergantung q_dot).</li>
    <li>Hubungan antara energi potensial dan vektor torsi gravitasi G_i = dU/dq_i.</li>
    <li>Kasus khusus manipulator yang bekerja sepenuhnya di bidang horizontal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi potensial gravitasi tiap tautan sebanding dengan ketinggian vertikal pusat massanya relatif terhadap bidang referensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>U(q) = -sum_{i=1}^n m_i g^T p_{C_i}(q). Bila g = (0, 0, -9,81)^T, maka U_i = m_i g z_{C_i}.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>-</li>
    <li>g</li>
    <li>^</li>
    <li>T</li>
    <li> </li>
    <li>p</li>
    <li>_</li>
    <li>C</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>l</li>
    <li>i</li>
    <li>r</li>
    <li>u</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan arah vektor gravitasi g dalam kerangka basis {0}.', 'Tentukan koordinat pusat massa p_{C_i}(q) dalam kerangka basis.', 'Jumlahkan -m_i g^T p_{C_i} untuk seluruh tautan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Lengan 1R m = 2 kg, panjang pusat massa 0,4 m diukur sudut q dari sumbu horizontal (g = 9,81 m/s^2). Hitung U(q) dan dU/dq. Kunci jawaban: U(q) = 2(9,81)(0,4) sin q = 7,848 sin q J; torsi gravitasi G(q) = dU/dq = 7,848 cos q N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak memasukkan energi potensial pegas atau counterbalance elastis kecuali sebagai ekstensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Dipakai pada pembentukan Lagrangian L = K - U di Bab 8.</p>
  </details>

  <details>
  <summary><h3>D. Energi potensial elastis pegas penyeimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kontribusi energi potensial pegas gravitasi atau elemen elastis sendi ke dalam model energi total (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk energi potensial pegas linier (1/2) k x^2 dan pegas torsi (1/2) k_t (q - q0)^2.</li>
    <li>Prinsip penyeimbangan gravitasi (gravity compensation) secara pasif.</li>
    <li>Pengaruh kekakuan pegas terhadap penurunan torsi motor kontinu.</li>
    <li>Superposisi energi potensial gravitasi dan elastis.</li>
    <li>Batas aman ketika beban ujung dilepas tiba-tiba.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi potensial total dapat mencakup pegas penyeimbang pasif yang mengurangi beban torsi motor untuk menopang berat lengan sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>U_total(q) = U_grav(q) + sum (1/2) k_s (q_s - q_{s0})^2.</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>w</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>q</li>
    <li>0</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>i</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi lokasi dan kekakuan setiap pegas terpasang.', 'Nyatakan simpangan pegas dalam variabel sendi q.', 'Tambahkan turunan dU_pegas/dq ke vektor gaya potensial.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pegas torsi k_t = 10 N m/rad disetel q0 = 0. Pada posisi q = 0,5 rad, berapa energi tersimpan dan torsi pegas? Kunci jawaban: U = 0,5(10)(0,25) = 1,25 J; torsi pemulih k_t q = 5 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas dinamika getaran fleksibel frekuensi tinggi pada tautan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendukung perancangan robot hemat energi dan analisis lengan industri berat di Bab 15.</p>
  </details>

  <details>
  <summary><h3>E. Latihan energi total manipulator 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun fungsi Lagrangian L(q, q_dot) lengkap untuk lengan 2R planar bermassa terpusat di ujung atau tersebar (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan posisi pusat massa (x_C1, y_C1) dan (x_C2, y_C2).</li>
    <li>Menurunkan kuadrat kecepatan linier dengan aturan rantai.</li>
    <li>Menambahkan energi rotasi lokal (1/2) I_1 q_dot_1^2 dan (1/2) I_2 (q_dot_1 + q_dot_2)^2.</li>
    <li>Menyusun energi potensial gravitasi dengan arah sumbu y ke atas.</li>
    <li>Menggabungkan K - U menjadi fungsi Lagrangian L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyusunan energi total 2R planar merupakan latihan klasik yang memperlihatkan munculnya kopling sudut cos(q2) pada matriks massa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk massa titik m1, m2 di ujung L1, L2: K = 0,5(m1+m2)L1^2 q_dot_1^2 + 0,5 m2 L2^2 (q_dot_1+q_dot_2)^2 + m2 L1 L2 cos(q2) q_dot_1 (q_dot_1+q_dot_2).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>w</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>a</li>
    <li>b</li>
    <li>s</li>
    <li>o</li>
    <li>l</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>1</li>
    <li> </li>
    <li>+</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>2</li>
    <li>,</li>
    <li> </li>
    <li>b</li>
    <li>u</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tuliskan x1, y1, x2, y2 sebagai fungsi q1 dan q2.', 'Diferensialkan terhadap waktu lalu hitung x_dot^2 + y_dot^2.', 'Sederhanakan dengan identitas cos^2 + sin^2 = 1 dan cos(q1)cos(q1+q2)+sin(q1)sin(q1+q2)=cos(q2).']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Cek nilai K saat q2 = 0 (lengan lurus) dan q_dot_2 = 0, m1 = 0, m2 = 1 kg, L1 = L2 = 1 m, q_dot_1 = 1 rad/s. Kunci jawaban: Jarak massa m2 adalah 2 m sehingga kecepatan 2 m/s dan K = 0,5(1)(4) = 2 J. Rumus memberikan 0,5(1)(1)+0,5(1)(1)+1(1)(1)(1)(1) = 2 J.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan model massa titik terpusat agar aljabar ringkas sebelum ekspansi tautan penuh di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi titik masuk langsung menuju persamaan Euler-Lagrange pada Bab 8 dan Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Hukum Newton dan Euler pada Tautan Tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan keseimbangan gaya dan momen pada satu benda tegar sebagai blok bangunan rekursi Newton-Euler.</p>

  <details>
  <summary><h3>A. Persamaan gaya translasi Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hukum kedua Newton pada pusat massa satu tautan benda tegar yang bergerak bebas (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan gaya neto F_i dengan massa dan percepatan pusat massa.</li>
    <li>Mengapa percepatan wajib diukur di titik pusat massa C_i.</li>
    <li>Pemisahan gaya inersia dari gaya luar akibat kontak dan sambungan.</li>
    <li>Penulisan vektor F_i dalam kerangka lokal {i}.</li>
    <li>Implikasi bila massa tautan mendekati nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya neto F_i yang bekerja pada tautan i sama dengan massa tautan dikalikan percepatan linier pusat massanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_i = m_i a_{C_i}.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>^</li>
    <li>0</li>
    <li> </li>
    <li>a</li>
    <li>_</li>
    <li>0</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Nyatakan percepatan pusat massa ^i a_{C_i} dalam kerangka {i}.', 'Kalikan dengan massa skalar m_i.', 'Gunakan vektor ^i F_i dalam keseimbangan gaya tautan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Tautan m = 4 kg memiliki ^i a_{C_i} = (2, -1, 9,81)^T m/s^2. Hitung gaya neto ^i F_i. Kunci jawaban: ^i F_i = (8, -4, 39,24)^T N.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada benda tegar tunggal bermassa konstan.</p>

  <h4>Kesalahan umum</h4>
  <p>Dipakai pada langkah perambatan dalam Bab 7 untuk menghitung gaya sendi f_i.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan momen rotasi Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan persamaan rotasi Euler untuk menghitung momen neto N_i pada benda tegar tiga dimensi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul suku giroskopik omega x (I omega) dari turunan momentum sudut.</li>
    <li>Mengapa persamaan Euler lebih ringkas ditulis di kerangka lokal benda.</li>
    <li>Kapan suku giroskopik bernilai nol (misalnya gerak planar 2D).</li>
    <li>Sifat non-linier kuadratik kecepatan sudut pada rotasi 3D.</li>
    <li>Konsistensi kerangka antara N_i, I_{C_i}, omega_i, dan alpha_i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Momen neto terhadap pusat massa sama dengan laju perubahan momentum sudut benda tegar yang terdiri atas suku percepatan sudut dan suku giroskopik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^i N_i = ^i I_{C_i} ^i alpha_i + ^i omega_i x (^i I_{C_i} ^i omega_i).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>x</li>
    <li> </li>
    <li>(</li>
    <li>I</li>
    <li> </li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>)</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>3</li>
    <li>D</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>u</li>
    <li>l</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>m</li>
    <li>b</li>
    <li>u</li>
    <li> </li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>b</li>
    <li>i</li>
    <li>h</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pastikan ^i I_{C_i} dinyatakan di kerangka {i} yang menempel pada benda sehingga nilainya konstan.', 'Hitung momentum sudut L = I omega.', 'Evaluasi I alpha + omega x L.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah tautan planar berputar di bidang xy sehingga omega = (0, 0, 5)^T rad/s dan alpha = (0, 0, 2)^T rad/s^2, dengan sumbu z sebagai sumbu utama (I_xz = I_yz = 0). Hitung N_i bila I_zz = 0,4 kg m^2. Kunci jawaban: omega x (I omega) = 0; N_i = (0, 0, 0,8)^T N m.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi I_{C_i} berada di pusat massa agar tidak muncul suku silang tambahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi inti komputasi torsi rotasi pada algoritma Newton-Euler Bab 6.</p>
  </details>

  <details>
  <summary><h3>C. Diagram benda bebas tautan tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar gaya dan momen aksi-reaksi pada sambungan hulu i dan sambungan hilir i+1 untuk satu tautan (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi f_i sebagai gaya dari tautan i-1 ke tautan i.</li>
    <li>Konvensi -f_{i+1} sebagai gaya reaksi dari tautan i+1 ke tautan i.</li>
    <li>Definisi momen n_i dan momen reaksi -n_{i+1}.</li>
    <li>Lengan momen dari titik asal {i} ke pusat massa P_{C_i} dan ke {i+1} yaitu P_{i+1}.</li>
    <li>Pemisahan torsi aktuator sebagai komponen proyeksi sepanjang sumbu sendi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan diagram benda bebas menghubungkan gaya dan momen internal di sambungan hulu dengan gaya-momen eksternal di ujung hilir serta besaran inersia F_i dan N_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_i - f_{i+1} = F_i; n_i - n_{i+1} - P_{C_i} x f_i + (P_{i+1} - P_{C_i}) x f_{i+1} = N_i (terhadap pusat massa), yang disederhanakan terhadap titik asal sendi {i}.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>e</li>
    <li>a</li>
    <li>k</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>f</li>
    <li>_</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>u</li>
    <li>j</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>j</li>
    <li>u</li>
    <li>s</li>
    <li>t</li>
    <li>r</li>
    <li>u</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Gambarkan arah positif f_i dan n_i pada sendi masuk.', 'Gambarkan gaya reaksi berlawanan arah pada sendi keluar.', 'Susun kesetimbangan translasi dan rotasi di kerangka {i}.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada tautan ujung efektor (tautan n) yang menyentuh lingkungan dengan gaya luar f_{n+1} yang menekan balik ujung, bagaimana hubungan f_n? Kunci jawaban: f_n = F_n + R_{n+1} f_{n+1} (gaya dari tautan n-1 harus mengatasi inersia plus gaya kontak).</p>

  <h4>Keterkaitan</h4>
  <p>Berfokus pada sambungan ideal tanpa kelonggaran (backlash).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung dirangkai menjadi rekursi mundur pada Bab 7.</p>
  </details>

  <details>
  <summary><h3>D. Menyatukan torsi terhadap titik asal sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan momen terhadap pusat massa menjadi persamaan terhadap titik asal sendi {i} (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi f_i = F_i + f_{i+1} ke dalam persamaan keseimbangan momen.</li>
    <li>Munculnya suku momen akibat gaya inersia P_{C_i} x F_i.</li>
    <li>Munculnya suku momen akibat gaya tautan hilir P_{i+1} x f_{i+1}.</li>
    <li>Bentuk akhir rekursi momen n_i yang digunakan di seluruh buku teks robotika.</li>
    <li>Konsistensi seluruh vektor pada basis {i}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengalihkan titik acuan momen ke asal sendi {i}, persamaan menjadi rekursif murni dan tidak perlu menyimpan variabel pusat massa pada suku f_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^i n_i = ^i N_i + ^{i}_{i+1} R ^{i+1} n_{i+1} + ^i P_{C_i} x ^i F_i + ^i P_{i+1} x (^{i}_{i+1} R ^{i+1} f_{i+1}).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>^</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>f</li>
    <li>_</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>^</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>n</li>
    <li>_</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>{</li>
    <li>i</li>
    <li>}</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>b</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>m</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>u</li>
    <li>m</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Putar gaya dan momen dari kerangka {i+1} ke kerangka {i} memakai ^{i}_{i+1} R.', 'Hitung momen inersia tambahan ^i P_{C_i} x ^i F_i.', 'Jumlahkan seluruh suku untuk mendapatkan ^i n_i.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Bila P_{C_i} = (0,5, 0, 0)^T m dan F_i = (0, 10, 0)^T N, berapa kontribusi ^i P_{C_i} x ^i F_i? Kunci jawaban: (0, 0, 5)^T N m.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya berlaku bila P_{C_i} dan P_{i+1} diukur dari asal kerangka {i}.</p>

  <h4>Kesalahan umum</h4>
  <p>Rumus inti langkah perambatan dalam Bab 7.</p>
  </details>

  <details>
  <summary><h3>E. Latihan keseimbangan momen dan gaya satu tautan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen dan gaya reaksi pangkal untuk tautan tunggal yang menopang gaya luar di ujungnya (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan F_1 dan N_1 dari percepatan pusat massa dan percepatan sudut.</li>
    <li>Memproyeksikan gaya kontak ujung ke kerangka lokal tautan.</li>
    <li>Menghitung f_1 dan n_1 di sambungan pangkal.</li>
    <li>Memeriksa komponen n_1 pada sumbu z sebagai torsi motor.</li>
    <li>Membandingkan hasil dengan perhitungan analitis langsung I_O * q_ddot.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian pada satu tautan tunggal membuktikan kesetaraan antara rumus rekursif Newton-Euler dan rumus klasik I_O * alpha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Torsi sendi revolut: tau_i = (^i n_i)^T (^i Z_i). Untuk sendi prismatik: tau_i = (^i f_i)^T (^i Z_i).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>N</li>
    <li>_</li>
    <li>1</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>P</li>
    <li>_</li>
    <li>C</li>
    <li> </li>
    <li>x</li>
    <li> </li>
    <li>F</li>
    <li>_</li>
    <li>1</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung F_1 = m a_{C1} dan N_1 = I_C alpha.', 'Evaluasi n_1 = N_1 + P_C x F_1 + P_2 x f_2.', 'Ambil komponen sumbu z sebagai torsi penggerak.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Batang seragam m = 2 kg, L = 1 m (P_C = 0,5 m, I_C = 1/6 kg m^2) berputar q_ddot = 3 rad/s^2 tanpa gaya luar atau gravitasi. Hitung F_1, N_1, dan tau_1. Kunci jawaban: a_C = 1,5 m/s^2 -> F_1 = 3 N; N_1 = 0,5 N m; tau_1 = 0,5 + 0,5*3 = 2,0 N m (cek: I_O * 3 = (2/3)*3 = 2,0 N m).</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada tautan tunggal berbidang datar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi batu loncatan sebelum menerapkan rekursi multi-tautan Bab 6 dan 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Algoritma Rekursif Newton-Euler: Lintasan Keluar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan langkah pertama (forward/outward recursion) algoritma Newton-Euler untuk menghitung kinematika dan beban inersia seluruh tautan.</p>

  <details>
  <summary><h3>A. Arsitektur dua lintasan Newton-Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan struktur algoritmik rekursi keluar diikuti rekursi masuk beserta kompleksitas komputasinya yang linier O(n) (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur informasi keluar dari i = 0 ke n untuk kinematika dan F_i, N_i.</li>
    <li>Alur informasi masuk dari i = n ke 1 untuk gaya f_i, momen n_i, dan torsi tau_i.</li>
    <li>Keunggulan kompleksitas waktu O(n) dibanding metode Lagrange simbolik.</li>
    <li>Penggunaan algoritma dalam pengendalian waktu nyata frekuensi 1 kHz.</li>
    <li>Variabel minimum yang wajib disimpan tiap tautan di memori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Newton-Euler membagi dinamika mundur menjadi dua sapuan berurutan sehingga beban hitung hanya tumbuh linier terhadap jumlah sendi n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lintasan keluar (i = 0..n-1): hitung omega, alpha, a, a_C, F, N. Lintasan masuk (i = n..1): hitung f, n, dan tau.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>r</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>h</li>
    <li>u</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan kondisi awal basis diam (^0 omega_0 = 0, ^0 alpha_0 = 0, ^0 a_0 = -g).', 'Jalankan perulangan luar ke ujung efektor.', 'Tetapkan gaya/momen luar pada ujung efektor lalu jalankan perulangan ke pangkal.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika robot 6 derajat kebebasan membutuhkan sekitar 150 operasi kali-tambah per tautan dalam Newton-Euler, berapa orde total operasinya per siklus kendali? Kunci jawaban: Sekitar 900 operasi per siklus, sangat cepat bagi mikroprosesor modern pada frekuensi 1 kHz.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas varian algoritma Articulate-Body (ABA) untuk dinamika maju.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiapkan gambaran menyeluruh bagi Bab 6 (lintasan keluar) dan Bab 7 (lintasan masuk).</p>
  </details>

  <details>
  <summary><h3>B. Inisialisasi kondisi basis dan gravitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi awal kecepatan sudut, percepatan sudut, dan trik percepatan basis untuk menyertakan gravitasi (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan percepatan basis disetel sama dengan -g.</li>
    <li>Keuntungan tidak perlu menambah suku m_i g secara manual di setiap tautan.</li>
    <li>Pengecekan tanda saat robot dipasang di dinding atau terbalik di langit-langit.</li>
    <li>Penanganan khusus bila robot berada pada wahana bergerak (basis tidak diam).</li>
    <li>Dampak salah arah gravitasi terhadap torsi statis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan percepatan semu ^0 a_0 = -g pada kerangka basis setara secara dinamis dengan gaya berat m_i g yang bekerja pada pusat massa seluruh tautan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sumbu Z_0 menghadap vertikal ke atas, maka g = (0, 0, -9,81)^T m/s^2 dan ^0 a_0 = (0, 0, +9,81)^T m/s^2.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>-</li>
    <li>g</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>F</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>e</li>
    <li>f</li>
    <li>e</li>
    <li>k</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan arah vektor gravitasi nyata relatif terhadap kerangka basis {0}.', 'Balik tandanya untuk memperoleh ^0 a_0.', 'Masukkan ke awal perulangan rekursi keluar.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Robot dipasang terbalik di langit-langit sehingga sumbu Z_0 mengarah ke lantai. Berapa ^0 a_0? Kunci jawaban: Gravitasi searah +Z_0 (0, 0, +9,81)^T, maka ^0 a_0 = (0, 0, -9,81)^T m/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi basis terpasang pada kerangka inersial diam.</p>

  <h4>Kesalahan umum</h4>
  <p>Memastikan nilai G(q) yang diperoleh dari Newton-Euler cocok dengan dU/dq di Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan keluar untuk sendi revolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan rangkaian lengkap persamaan rekursi keluar untuk setiap sendi revolut menggunakan konvensi DH (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan kecepatan sudut ^{i+1}omega_{i+1}.</li>
    <li>Pembaruan percepatan sudut ^{i+1}alpha_{i+1}.</li>
    <li>Pembaruan percepatan linier titik asal ^{i+1}a_{i+1}.</li>
    <li>Pembaruan percepatan pusat massa ^{i+1}a_{C_{i+1}}.</li>
    <li>Perhitungan F_{i+1} dan N_{i+1} di kerangka lokal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sendi revolut, gerak relatif sendi menambah kecepatan sudut dan percepatan sudut sepanjang sumbu z lokal tautan berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^{i+1}omega_{i+1} = R ^i omega_i + q_dot z; ^{i+1}alpha_{i+1} = R ^i alpha_i + (R ^i omega_i) x q_dot z + q_ddot z.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>^</li>
    <li>{</li>
    <li>i</li>
    <li>}</li>
    <li>_</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>R</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>/</li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>^</li>
    <li>{</li>
    <li>i</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>R</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>r</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bangun matriks rotasi ^{i+1}_i R dari sudut sendi dan parameter twist alpha.', 'Evaluasi kecepatan sudut dan percepatan sudut.', 'Hitung percepatan asal, percepatan pusat massa, F, dan N.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada sendi revolut dengan ^i omega_i sejajar sumbu z tautan i+1, apakah suku (R ^i omega_i) x q_dot z bernilai nol? Kunci jawaban: Ya, karena perkalian silang dua vektor sejajar bernilai nol.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti konvensi DH termodifikasi Craig (sumbu i di kerangka i).</p>

  <h4>Kesalahan umum</h4>
  <p>Berpasangan langsung dengan versi sendi prismatik di subbab D.</p>
  </details>

  <details>
  <summary><h3>D. Persamaan keluar untuk sendi prismatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan persamaan lintasan keluar khusus untuk sendi translasi/prismatik (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan dan percepatan sudut hanya berotasi tanpa penambahan sudut sendi.</li>
    <li>Tambahan percepatan linier d_ddot z sepanjang sumbu geser.</li>
    <li>Munculnya suku Coriolis 2 omega_{i+1} x (d_dot z).</li>
    <li>Perubahan panjang efektif vektor posisi saat sendi bergeser.</li>
    <li>Penggunaan pada manipulator SCARA dan robot kartesian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sendi prismatik, sumbu putar tetap sama antara dua tautan, tetapi perpindahan relatif memunculkan suku percepatan Coriolis apabila kerangka ikut berputar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^{i+1}omega_{i+1} = R ^i omega_i; ^{i+1}a_{i+1} = R (alpha x P + omega x (omega x P) + a) + 2 ^{i+1}omega_{i+1} x (d_dot z) + d_ddot z.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>f</li>
    <li>a</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>C</li>
    <li>o</li>
    <li>r</li>
    <li>i</li>
    <li>o</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Perbarui omega dan alpha tanpa penambahan q_dot atau q_ddot.', 'Hitung percepatan asal seperti sendi kaku.', 'Tambahkan suku Coriolis dan percepatan geser d_ddot z.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Lengan berputar omega = (0, 0, 2)^T rad/s sembari sendi prismatik memanjang d_dot = 0,5 m/s ke arah sumbu x lokal (z sendi di x). Hitung percepatan Coriolis. Kunci jawaban: 2 omega x v_rel = 2 (0,0,2)^T x (0,5,0,0)^T = (0, 2,0, 0)^T m/s^2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas gesekan luncur rel pemandu (dibahas pada Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi dukungan untuk robot PRR, RRP (SCARA), dan silindris.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak tabel lintasan keluar 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel numerik hasil lintasan keluar untuk lengan 2R planar lengkap pada satu titik waktu (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan parameter panjang, massa, pusat massa, dan inersia kedua tautan.</li>
    <li>Menuliskan nilai q1, q2, q_dot_1, q_dot_2, q_ddot_1, q_ddot_2.</li>
    <li>Mengisi nilai omega, alpha, a, dan a_C untuk tautan 1 dan tautan 2.</li>
    <li>Menghitung vektor F_1, N_1, F_2, dan N_2.</li>
    <li>Memeriksa satuan semua kolom tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel terstruktur meminimalkan kesalahan aljabar saat mengerjakan rekursi secara manual atau memverifikasi skrip kode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap tautan i = 1, 2 catat: [omega_i, alpha_i, a_i, a_{Ci}, F_i, N_i] dalam kerangka lokal {i}.</p>
  <ul>
    <li>T</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>^</li>
    <li>1</li>
    <li> </li>
    <li>a</li>
    <li>_</li>
    <li>1</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>^</li>
    <li>2</li>
    <li> </li>
    <li>a</li>
    <li>_</li>
    <li>2</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>q</li>
    <li>2</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>n</li>
    <li>o</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Buat kolom tautan 1 dan tautan 2.', 'Hitung secara berurutan dari atas ke bawah untuk tautan 1 terlebih dahulu.', 'Gunakan keluaran tautan 1 sebagai masukan tautan 2.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Bila pada posisi q1 = 0, q2 = 0 semua kecepatan dan percepatan nol dengan g ke arah -y, tentukan arah dan nilai ^1 F_1 untuk m1 = 2 kg. Kunci jawaban: ^0 a_0 = (0, 9,81, 0)^T m/s^2; ^1 F_1 = (0, 19,62, 0)^T N.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada perhitungan satu sampel waktu sesaat.</p>

  <h4>Kesalahan umum</h4>
  <p>Data tabel ini langsung dipakai sebagai masukan lintasan masuk pada Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Algoritma Rekursif Newton-Euler: Lintasan Masuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan langkah kedua (backward/inward recursion) algoritma Newton-Euler untuk memperoleh gaya sendi, momen sendi, dan torsi aktuator.</p>

  <details>
  <summary><h3>A. Kondisi batas ujung efektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan gaya dan momen eksternal pada ujung efektor untuk menginisialisasi perambatan dari tautan n ke pangkal (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus gerak bebas tanpa beban kontak (f_{n+1} = 0, n_{n+1} = 0).</li>
    <li>Kasus menekan benda atau lingkungan dengan gaya f_{ext} dan momen n_{ext}.</li>
    <li>Pemisahan antara beban massa yang digenggam dan gaya kontak eksternal.</li>
    <li>Transformasi gaya dari kerangka alat/sensor ke kerangka tautan terakhir.</li>
    <li>Konvensi tanda aksi-reaksi pada ujung robot.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi batas pada tautan terakhir n menyatakan gaya dan momen yang dikerahkan lingkungan atau beban kerja terhadap ujung efektor robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_{n+1} = gaya yang diberikan robot ke lingkungan (reaksi lingkungan ke robot adalah -f_{n+1}, sudah dimasukkan ke konvensi tanda persamaan masuk).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li>i</li>
    <li> </li>
    <li>f</li>
    <li>_</li>
    <li>{</li>
    <li>n</li>
    <li>+</li>
    <li>1</li>
    <li>}</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>u</li>
    <li>p</li>
    <li>u</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>_</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan apakah ujung efektor bergerak bebas atau berkontak.', 'Nyatakan gaya dan momen kontak dalam kerangka {n+1}.', 'Verifikasi bahwa tanda gaya searah dengan dorongan yang harus dilawan motor.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Robot menggenggam kotak seberat 10 N tanpa akselerasi. Jika dihitung memakai trik gravitasi di basis, berapa f_{n+1}? Kunci jawaban: Cukup tambahkan massa kotak ke massa tautan n (atau setel f_{n+1} = beban ke bawah sebesar 10 N dalam kerangka {n+1} tanpa menambah massa tautan n).</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi beban dipegang kaku tanpa selip di penjepit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup keterkaitan antara gaya kontak statis Buku 29 dan dinamika penuh.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan perambatan gaya dan momen ke pangkal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus rekursif lintasan masuk dari i = n turun hingga i = 1 dalam kerangka lokal {i} (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan gaya inersia ^i F_i dengan gaya terproyeksi dari tautan hilir.</li>
    <li>Penjumlahan momen inersia ^i N_i, momen hilir, dan momen akibat lengan gaya.</li>
    <li>Peran matriks rotasi ^{i}_{i+1} R sebagai transpose dari rotasi lintasan keluar.</li>
    <li>Pola simetri komputasi terhadap indeks menurun.</li>
    <li>Kaitan langsung dengan prinsip kerja virtual saat kecepatan nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan masuk, gaya dan momen ditransmisikan mundur dari tautan paling luar menuju basis sembari menambahkan beban inersia tiap tautan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^i f_i = ^{i}_{i+1} R ^{i+1} f_{i+1} + ^i F_i; ^i n_i = ^i N_i + ^{i}_{i+1} R ^{i+1} n_{i+1} + ^i P_{C_i} x ^i F_i + ^i P_{i+1} x (^{i}_{i+1} R ^{i+1} f_{i+1}).</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>r</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>{</li>
    <li>i</li>
    <li>}</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Mulai dari indeks i = n dan evaluasi f_n serta n_n.', 'Putar hasil ke kerangka i-1 memakai ^{i-1}_i R.', 'Ulangi hingga mencapai sendi pangkal i = 1.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika seluruh kecepatan dan percepatan nol serta g = 0, persamaan masuk tereduksi menjadi apa? Kunci jawaban: f_i = R f_{i+1} dan n_i = R n_{i+1} + P_{i+1} x (R f_{i+1}), identik dengan perambatan gaya statis tau = J^T F dari Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak memasukkan rugi-rugi gesekan bantalan dan transmisi (dibahas pada Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi siklus algoritma dari Bab 6 menjadi torsi terhitung.</p>
  </details>

  <details>
  <summary><h3>C. Proyeksi torsi atau gaya aktuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak torsi motor sendi revolut atau gaya dorong sendi prismatik dari vektor n_i dan f_i (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengambil komponen sepanjang sumbu sendi ^i Z_i untuk menghasilkan tau_i.</li>
    <li>Peran komponen lain dari n_i dan f_i sebagai beban struktur bantalan (bearing).</li>
    <li>Pengaruh sumbu z pada sendi revolut vs sendi prismatik.</li>
    <li>Signifikansi tanda positif atau negatif torsi terhadap arah putar motor.</li>
    <li>Konversi torsi keluaran sendi ke torsi poros motor melalui rasio gir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya komponen momen (revolut) atau gaya (prismatik) sepanjang sumbu gerak sendi yang harus dihasilkan oleh aktuator; komponen tegak lurusnya ditahan struktur mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sendi revolut: tau_i = (^i n_i)^T (^i Z_i). Sendi prismatik: tau_i = (^i f_i)^T (^i Z_i).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>g</li>
    <li>n</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>d</li>
    <li>o</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>|</li>
    <li>|</li>
    <li>n</li>
    <li>_</li>
    <li>i</li>
    <li>|</li>
    <li>|</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>g</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>/</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi vektor ^i n_i dan ^i f_i.', 'Lakukan produk titik (dot product) dengan vektor sumbu sendi (0, 0, 1)^T.', 'Catat komponen tersisa sebagai gaya reaksi untuk analisis kekuatan mekanik.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada suatu sendi revolut diperoleh ^i n_i = (12, -5, 18)^T N m. Berapa torsi yang harus dikeluarkan aktuator? Kunci jawaban: 18 N m; komponen 12 N m dan -5 N m adalah momen lentur yang ditahan bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak memasukkan efisiensi gearbox atau gesekan internal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi data utama untuk pemilihan motor dan peredam di Bab 15.</p>
  </details>

  <details>
  <summary><h3>D. Mengekstrak M(q), C(q,q_dot), dan G(q) secara numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan fungsi kotak hitam Newton-Euler (RNEA) untuk memisahkan komponen matriks inersia, Coriolis, dan gravitasi (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperoleh vektor gravitasi G(q) dengan q_dot = 0 dan q_ddot = 0.</li>
    <li>Memperoleh kolom ke-j matriks inersia M(q) dengan g = 0, q_dot = 0, dan q_ddot = e_j.</li>
    <li>Memperoleh vektor kecepatan C(q, q_dot) q_dot dengan g = 0 dan q_ddot = 0.</li>
    <li>Keunggulan cara numerik untuk pengendali umpan maju dan dinamika maju.</li>
    <li>Biaya komputasi ekstraksi penuh M(q) menggunakan n kali pemanggilan RNEA.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Newton-Euler tidak hanya menghasilkan torsi total, tetapi juga bisa dipanggil dengan masukan terseleksi untuk merekonstruksi matriks M, vektor C, dan vektor G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G(q) = RNEA(q, 0, 0, g); C(q, q_dot) q_dot = RNEA(q, q_dot, 0, 0); M_{:,j}(q) = RNEA(q, 0, e_j, 0).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>k</li>
    <li>s</li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>M</li>
    <li>(</li>
    <li>q</li>
    <li>)</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>i</li>
    <li>k</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Panggil RNEA dengan q_dot = 0, q_ddot = 0, g aktif untuk memperoleh G(q).', 'Matikan g, jalankan dengan q_dot aktif dan q_ddot = 0 untuk memperoleh suku Coriolis/sentrifugal.', 'Matikan g dan q_dot, nyalakan q_ddot = e_j satu per satu untuk mengisi setiap kolom M(q).']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk robot 3 DOF, berapa kali pemanggilan RNEA yang dibutuhkan guna membangun G(q) dan seluruh kolom matriks M(q)? Kunci jawaban: 1 kali untuk G(q) dan 3 kali untuk M(q) (total 4 kali; 5 kali bila termasuk suku C).</p>

  <h4>Keterkaitan</h4>
  <p>Metode ekstraksi numerik untuk evaluasi di satu titik q, bukan ekspresi simbolik tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Sangat praktis untuk memecahkan dinamika maju pada Bab 16.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penyelesaian torsi 2R dan cek silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan perhitungan lintasan masuk lengan 2R planar dari tabel Bab 6 lalu membandingkannya dengan rumus tertutup (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan kondisi akhir f_3 = 0, n_3 = 0.</li>
    <li>Menghitung f_2, n_2, dan tau_2 pada sendi siku.</li>
    <li>Memutar f_2, n_2 ke kerangka 1 dan menghitung f_1, n_1, dan tau_1.</li>
    <li>Memeriksa apakah hasil tau_1 dan tau_2 cocok tepat dengan model statis saat q_dot = q_ddot = 0.</li>
    <li>Menuliskan ringkasan verifikasi numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian lengkap dari pangkal ke ujung lalu kembali ke pangkal membuktikan keakuratan penerapan algoritma pada tangan pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lengan 2R planar di posisi horizontal q1 = q2 = 0, diam, massa m1, m2 di ujung L1, L2: tau_2 = m2 g L2 dan tau_1 = (m1 + m2) g L1 + m2 g L2.</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>r</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>L</li>
    <li>1</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>f</li>
    <li>_</li>
    <li>2</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>1</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Masukkan f_3 = 0 dan n_3 = 0.', 'Hitung ^2 f_2 = ^2 F_2 dan ^2 n_2 = P_{C2} x ^2 F_2; baca tau_2.', 'Hitung ^1 f_1 dan ^1 n_1; baca tau_1 lalu cocokkan dengan statika.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Diberikan m1 = m2 = 1 kg, L1 = L2 = 0,5 m, g = 9,81 m/s^2, posisi horizontal diam. Hitung tau_2 dan tau_1. Kunci jawaban: tau_2 = 1(9,81)(0,5) = 4,905 N m; tau_1 = 2(9,81)(0,5) + 4,905 = 14,715 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji konfigurasi diam atau percepatan tunggal sederhana untuk keterbacaan hitungan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hasil tau_1 dan tau_2 ini akan diuji ulang memakai formulasi Lagrange di Bab 8 dan Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Formulasi Energi: Persamaan Euler-Lagrange</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan gerak manipulator secara sistematis dari fungsi energi skalar Lagrangian L = K - U.</p>

  <details>
  <summary><h3>A. Prinsip Hamilton dan persamaan Euler-Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan prinsip aksi stasioner dan menuliskan persamaan diferensial Euler-Lagrange untuk koordinat umum q (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koordinat umum q dan gaya/torsi umum tau pada rantai manipulator.</li>
    <li>Fungsi Lagrangian L(q, q_dot) = K(q, q_dot) - U(q).</li>
    <li>Dua operator turunan parsial dan satu turunan waktu dalam persamaan Lagrange.</li>
    <li>Mengapa metode berbasis energi meniadakan gaya reaksi internal bantalan.</li>
    <li>Kelebihan bentuk simbolik terbuka untuk analisis sifat matematis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler-Lagrange menurunkan torsi setiap sendi langsung dari selisih energi kinetik dan energi potensial tanpa perlu menguraikan diagram benda bebas internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d/dt (dL / dq_dot_i) - dL / dq_i = tau_i, untuk setiap i = 1, ..., n.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>(</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>+</li>
    <li> </li>
    <li>d</li>
    <li>L</li>
    <li>/</li>
    <li>d</li>
    <li>q</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>-</li>
    <li> </li>
    <li>d</li>
    <li>L</li>
    <li>/</li>
    <li>d</li>
    <li>q</li>
    <li>_</li>
    <li>i</li>
    <li>)</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bentuk fungsi skalar energi kinetik K dan energi potensial U.', 'Hitung L = K - U.', 'Terapkan operator turunan Euler-Lagrange untuk masing-masing koordinat q_i.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk bandul sederhana satu sendi dengan L = (1/2) m l^2 q_dot^2 - m g l (1 - cos q), turunkan persamaan geraknya. Kunci jawaban: d/dt(m l^2 q_dot) - (-m g l sin q) = m l^2 q_ddot + m g l sin q = tau.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak menurunkan kalkulus variasi secara formal dari nol.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi pelengkap analitis yang menghasilkan hasil identik dengan Newton-Euler di Bab 6-7.</p>
  </details>

  <details>
  <summary><h3>B. Menurunkan bentuk matriks M, C, dan G</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah bentuk Euler-Lagrange skalar menjadi bentuk matriks standar manipulator yang rapi (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi K = (1/2) q_dot^T M(q) q_dot ke dalam persamaan Euler-Lagrange.</li>
    <li>Munculnya dM/dt yang memuat turunan parsial terhadap q dikalikan q_dot.</li>
    <li>Pemisahan koefisien q_ddot sebagai matriks massa M(q).</li>
    <li>Pengelompokan seluruh suku kuadrat kecepatan q_dot_j q_dot_k.</li>
    <li>Identifikasi vektor gravitasi G_i = dU/dq_i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika energi kinetik ditulis sebagai bentuk kuadratik, diferensiasi Euler-Lagrange langsung mengurai persamaan gerak menjadi bagian inersia, kecepatan kuadratik, dan gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sum_j M_{ij}(q) q_ddot_j + sum_{j,k} [ dM_{ij}/dq_k - 0,5 dM_{jk}/dq_i ] q_dot_j q_dot_k + dU/dq_i = tau_i.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>d</li>
    <li>/</li>
    <li>d</li>
    <li>t</li>
    <li>(</li>
    <li>M</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>)</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>M</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>M</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung turunan parsial dL/dq_dot_i = sum_j M_{ij} q_dot_j.', 'Ambil turunan waktu d/dt dari suku tersebut.', 'Kurangkan dengan dK/dq_i - dU/dq_i dan kelompokkan suku.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Bila semua elemen matriks M(q) bernilai konstan (tidak bergantung posisi q), apa yang terjadi pada suku Coriolis dan sentrifugal? Kunci jawaban: Semua turunan parsial dM/dq bernilai nol sehingga suku Coriolis dan sentrifugal hilang seluruhnya.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada sistem mekanis tanpa kendala non-holonomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung dirapikan memakai simbol Christoffel pada subbab berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Simbol Christoffel dan matriks C(q, q_dot)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan simbol Christoffel jenis pertama untuk menyusun matriks Coriolis C(q, q_dot) secara simetris (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi simbol Christoffel Gamma_{ijk}(q) dari turunan parsial elemen M(q).</li>
    <li>Pembedaan suku sentrifugal (j = k) dari suku Coriolis (j != k).</li>
    <li>Alasan matriks C(q, q_dot) tidak unik tetapi hasil kali C q_dot unik.</li>
    <li>Konvensi baku Christoffel agar sifat miring-simetri M_dot - 2C terpenuhi.</li>
    <li>Kemudahan pengecekan indeks menggunakan simetri M_{ij} = M_{ji}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol Christoffel memberikan cara baku menyusun matriks C(q, q_dot) sedemikian rupa sehingga energi total terpelihara secara aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>c_{ijk}(q) = (1/2) ( dM_{ij}/dq_k + dM_{ik}/dq_j - dM_{jk}/dq_i ); C_{ij}(q, q_dot) = sum_{k=1}^n c_{ijk}(q) q_dot_k.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>b</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>-</li>
    <li>d</li>
    <li>M</li>
    <li>_</li>
    <li>{</li>
    <li>j</li>
    <li>k</li>
    <li>}</li>
    <li>/</li>
    <li>d</li>
    <li>q</li>
    <li>_</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>f</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>h</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Daftar semua turunan parsial dM_{ij}/dq_k yang tidak nol.', 'Evaluasi koefisien Christoffel c_{ijk} untuk tiap kombinasi indeks.', 'Susun matriks C dengan mengalikan setiap c_{ijk} terhadap q_dot_k.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Diketahui pada lengan 2R, M_{11} = a + 2 b cos q2, M_{12} = d + b cos q2, M_{22} = d. Hitung c_{112}. Kunci jawaban: c_{112} = 0,5 (dM_{11}/dq2 + dM_{12}/dq1 - dM_{12}/dq1) = 0,5 (-2 b sin q2) = -b sin q2.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas geometri diferensial Riemannian di luar simbol Christoffel praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi kunci pembuktian sifat miring-simetri M_dot - 2C di Bab 11.</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan gaya non-konservatif dan luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan gaya gesekan sendi, redaman viskos, dan gaya kontak ujung efektor ke sisi kanan persamaan Lagrange (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi torsi umum dari prinsip kerja virtual delta W = tau^T delta q.</li>
    <li>Penambahan torsi gesekan b_i q_dot_i yang membuang energi.</li>
    <li>Pemetaan gaya ujung F_ext ke sisi kanan memakai -J(q)^T F_ext.</li>
    <li>Penggunaan fungsi disipasi Rayleigh D = (1/2) q_dot^T B q_dot.</li>
    <li>Perbedaan gaya konservatif (masuk U) dan non-konservatif (masuk Q).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya yang tidak berasal dari energi potensial dimasukkan melalui gaya umum Q_i pada sisi kanan persamaan Euler-Lagrange.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M(q) q_ddot + C(q, q_dot) q_dot + G(q) = tau - B q_dot - J(q)^T F_ext.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>j</li>
    <li>u</li>
    <li>s</li>
    <li>t</li>
    <li>r</li>
    <li>u</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>t</li>
    <li>e</li>
    <li>m</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan mana gaya konservatif (gravitasi, pegas) dan masukkan ke U.', 'Evaluasi torsi disipasi dD/dq_dot untuk redaman viskos.', 'Kurangkan proyeksi gaya kontak lingkungan J^T F_ext.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah sendi memiliki koefisien redaman viskos b = 0,2 N m s/rad dan berputar q_dot = 5 rad/s. Berapa torsi tambahan yang harus diatasi motor? Kunci jawaban: tau_d = b q_dot = 0,2 * 5 = 1,0 N m melawan arah gerak.</p>

  <h4>Keterkaitan</h4>
  <p>Model gesekan kering Coulomb dibahas terpisah pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memadukan dinamika internal dengan interaksi lingkungan dari Buku 29.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan Lagrange vs Newton-Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan keterbatasan praktis formulasi Lagrange dan Newton-Euler untuk desain serta kendali (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan Lagrange: bentuk simbolik ringkas, bebas gaya internal, mudah analisis kestabilan.</li>
    <li>Keunggulan Newton-Euler: komputasi O(n) sangat cepat, langsung menghasilkan gaya bantalan.</li>
    <li>Kesetaraan matematis penuh di keluaran torsi tau(t).</li>
    <li>Skenario pemilihan metode pada perancangan robot 2-3 DOF vs 6-7 DOF.</li>
    <li>Penggunaan keduanya saling memvalidasi saat membangun simulator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua formulasi menghasilkan persamaan gerak yang setara secara matematis; pemilihannya didasarkan pada tujuan analisis atau kecepatan komputasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_Lagrange(q, q_dot, q_ddot) === tau_NewtonEuler(q, q_dot, q_ddot) pada semua konfigurasi q.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>o</li>
    <li>d</li>
    <li>e</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>b</li>
    <li>e</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>r</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li> </li>
    <li>j</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>b</li>
    <li>e</li>
    <li>d</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Gunakan Lagrange untuk analisis struktural, pembuktian kestabilan, dan robot berderajat rendah.', 'Gunakan Newton-Euler untuk implementasi waktu nyata di pengendali robot n >= 6.', 'Jalankan pengujian silang numerik pada 10 konfigurasi acak untuk memastikan selisih mendekati nol.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika Anda sedang merancang bantalan bola sendi siku robot 6 DOF, metode mana yang lebih tepat dan mengapa? Kunci jawaban: Newton-Euler, karena secara langsung menghitung gaya reaksi f_i dan momen lentur n_i pada setiap sambungan.</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada rantai manipulator serial tegar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi pengantar sebelum membedah manipulator 2R lengkap di Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Studi Kasus Lengkap: Manipulator 2R Planar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan penurunan tertutup lengkap dari matriks M, C, dan G untuk robot 2R planar serta memvalidasi tiap suku terhadap intuisi fisik.</p>

  <details>
  <summary><h3>A. Matriks inersia tertutup M(q) lengan 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan seluruh elemen matriks inersia 2 x 2 bagi manipulator 2R planar dengan pusat massa dan inersia tautan penuh (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter m1, m2, L1, L2, lc1, lc2, I1, dan I2.</li>
    <li>Bentuk eksplisit M11(q2), M12(q2), M21(q2), dan M22.</li>
    <li>Mengapa matriks inersia tidak bergantung pada sudut pangkal q1.</li>
    <li>Arti fisik suku 2 m2 L1 lc2 cos(q2) saat lengan lurus vs terlipat.</li>
    <li>Uji simetri dan nilai minimum/maksimum elemen diagonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lengan 2R planar, inersia efektif yang dirasakan motor bahu berubah drastis mengikuti posisi siku q2 melalui fungsi cos(q2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M11 = I1 + I2 + m1 lc1^2 + m2 (L1^2 + lc2^2 + 2 L1 lc2 cos q2); M12 = M21 = I2 + m2 (lc2^2 + L1 lc2 cos q2); M22 = I2 + m2 lc2^2.</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>u</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>e</li>
    <li>f</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>1</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>g</li>
    <li>o</li>
    <li>n</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>M</li>
    <li>1</li>
    <li>2</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>M</li>
    <li>2</li>
    <li>1</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Masukkan posisi pusat massa kedua tautan ke energi kinetik.', 'Kelompokkan koefisien q_dot_1^2, q_dot_1 q_dot_2, dan q_dot_2^2.', 'Kalikan koefisien suku silang dengan setengah untuk mendapatkan M12 dan M21.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk lengan dengan m1=m2=1 kg, L1=L2=1 m, lc1=lc2=0,5 m, I1=I2=0,1 kg m^2, hitung M11 saat lengan lurus (q2=0) dan terlipat penuh (q2=pi). Kunci jawaban: M11(0) = 0,2 + 0,25 + 1(1+0,25+1) = 2,7 kg m^2; M11(pi) = 0,2 + 0,25 + 1(1+0,25-1) = 0,7 kg m^2.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya untuk dua tautan planar dalam bidang vertikal atau horizontal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi tolok ukur numerik yang dirujuk oleh bab kontrol pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>B. Suku Coriolis dan sentrifugal lengan 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks C(q, q_dot) dan vektor kecepatan kuadratik dari simbol Christoffel lengan 2R (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan konstanta kopling h = -m2 L1 lc2 sin(q2).</li>
    <li>Suku sentrifugal sendi 1: h q_dot_2^2.</li>
    <li>Suku Coriolis sendi 1: 2 h q_dot_1 q_dot_2.</li>
    <li>Suku sentrifugal sendi 2: -h q_dot_1^2.</li>
    <li>Hilangnya seluruh suku kecepatan ketika lengan lurus (q2 = 0) atau terlipat (q2 = pi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua suku kecepatan kuadratik pada lengan 2R planar sebanding dengan sin(q2), sehingga memuncak ketika siku membentuk sudut siku-siku 90 derajat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan h = -m2 L1 lc2 sin(q2), C = [[h q_dot_2, h (q_dot_1 + q_dot_2)], [-h q_dot_1, 0]].</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>f</li>
    <li>u</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>o</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>i</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>u</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>p</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung turunan parsial dM11/dq2 = -2 m2 L1 lc2 sin(q2) = 2h dan dM12/dq2 = h.', 'Substitusikan ke rumus simbol Christoffel.', 'Evaluasi hasil kali C q_dot.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada q2 = pi/2, m2 = 1 kg, L1 = 1 m, lc2 = 0,5 m, q_dot_1 = 2 rad/s, q_dot_2 = 0, hitung torsi sentrifugal pada sendi 2. Kunci jawaban: h = -0,5; C2 q_dot = -h q_dot_1^2 = +0,5 * 4 = +2,0 N m (cenderung meluruskan siku).</p>

  <h4>Keterkaitan</h4>
  <p>Khusus lengan 2R planar tanpa efek giroskopik luar bidang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi bukti konkret sifat miring-simetri M_dot - 2C di Bab 11.</p>
  </details>

  <details>
  <summary><h3>C. Vektor gravitasi lengan 2R vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ekspresi vektor gravitasi G(q1, q2) saat bidang kerja lengan 2R berdiri vertikal (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur sudut q1 dari sumbu horizontal positif.</li>
    <li>Suku gravitasi sendi 2 hanya bergantung pada sudut absolut q1 + q2.</li>
    <li>Suku gravitasi sendi 1 memuat kontribusi berat tautan 1 sekaligus berat tautan 2.</li>
    <li>Menentukan konfigurasi kesetimbangan tanpa torsi (lurus ke bawah dan ke atas).</li>
    <li>Perubahan menjadi nol jika lengan bekerja di meja horizontal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gravitasi mencerminkan momen berat masing-masing tautan dan seluruh tautan hilir terhadap sumbu sendi bersangkutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G1 = (m1 lc1 + m2 L1) g cos(q1) + m2 g lc2 cos(q1 + q2); G2 = m2 g lc2 cos(q1 + q2).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li>r</li>
    <li> </li>
    <li>q</li>
    <li>1</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>m</li>
    <li>b</li>
    <li>u</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>w</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>f</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>c</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>u</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung ketinggian pusat massa y_C1 dan y_C2 terhadap titik pangkal.', 'Bentuk U(q1, q2) = m1 g y_C1 + m2 g y_C2.', 'Diferensialkan secara parsial terhadap q1 dan q2.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Dengan m1=m2=1 kg, L1=1 m, lc1=lc2=0,5 m, g=9,81 m/s^2, hitung G1 dan G2 saat lengan horizontal lurus (q1=q2=0). Kunci jawaban: G2 = 4,905 N m; G1 = (0,5+1)(9,81) + 4,905 = 19,62 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi vektor gravitasi sejajar sumbu -y bidang gerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung digunakan untuk perancangan kompensasi gravitasi di Buku 33.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi sifat miring-simetri pada 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa matriks M_dot - 2C untuk lengan 2R planar bersifat miring-simetris (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan waktu M_dot dari M11, M12, dan M22.</li>
    <li>Menghitung matriks 2C dari definisi simbol Christoffel Bab 9 B.</li>
    <li>Mengurangkan M_dot - 2C dan memeriksa elemen diagonal.</li>
    <li>Memeriksa elemen luar diagonal saling berlawanan tanda.</li>
    <li>Makna kekekalan energi q_dot^T (M_dot - 2C) q_dot = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat miring-simetri merupakan pemeriksaan kebenaran aljabar paling kuat untuk memastikan tidak ada kesalahan tanda pada M maupun C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M_dot = [[2h q_dot_2, h q_dot_2], [h q_dot_2, 0]]; 2C = [[2h q_dot_2, 2h(q_dot_1+q_dot_2)], [-2h q_dot_1, 0]]; M_dot - 2C = [[0, -2h q_dot_1 - h q_dot_2], [2h q_dot_1 + h q_dot_2, 0]].</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>o</li>
    <li>b</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>j</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>-</li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>C</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>p</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>n</li>
    <li>o</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung turunan waktu setiap elemen matriks M.', 'Kalikan matriks C dengan skalar 2.', 'Kurangkan dan periksa apakah A^T = -A.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Cek apakah entri (1,2) dan (2,1) dari M_dot - 2C saling meniadakan saat dijumlahkan. Kunci jawaban: (-2h q_dot_1 - h q_dot_2) + (2h q_dot_1 + h q_dot_2) = 0, terbukti miring-simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat berlaku pada pilihan C berbasis simbol Christoffel baku.</p>

  <h4>Kesalahan umum</h4>
  <p>Digunakan sebagai dasar pembuktian kestabilan Lyapunov pada Bab 11.</p>
  </details>

  <details>
  <summary><h3>E. Latihan simulasi numerik satu langkah waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung torsi dinamis lengkap dan percepatan maju pada lengan 2R planar untuk satu nilai numerik (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan parameter fisik dan keadaan sesaat (q, q_dot, q_ddot).</li>
    <li>Menghitung M, C q_dot, dan G.</li>
    <li>Menjumlahkan untuk mendapatkan tau_1 dan tau_2.</li>
    <li>Menguji ulang nilai tau dengan membalik rumus menjadi dinamika maju.</li>
    <li>Memeriksa kelayakan fisis terhadap spesifikasi motor lengan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji kedua arah (mundur dan maju) dalam satu langkah numerik memvalidasi konsistensi sistem persamaan sebelum dijalankan di perangkat lunak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau = M q_ddot + C q_dot + G; uji balik: q_ddot_cek = M^(-1) (tau - C q_dot - G).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>m</li>
    <li>i</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>x</li>
    <li> </li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>c</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li>u</li>
    <li>a</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi M, C q_dot, dan G pada konfigurasi uji.', 'Hitung vektor tau.', 'Inversikan M berukuran 2 x 2 lalu hitung kembali q_ddot_cek.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Gunakan M = [[1,5, 0,5], [0,5, 0,35]], C q_dot = [-1, 0,5]^T, G = [10, 4]^T, q_ddot = [2, -1]^T. Hitung tau. Kunci jawaban: M q_ddot = [2,5, 0,65]^T; tau = [11,5, 5,15]^T N m.</p>

  <h4>Keterkaitan</h4>
  <p>Satu langkah aljabar statis waktu sebelum integrasi numerik penuh di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup paruh pertama buku sebelum beralih ke dinamika 3D dan sifat struktural pada Bab 10-18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dinamika Manipulator Tiga Dimensi dan Lengan Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas pemodelan dari lengan planar ke manipulator spasial tiga dimensi termasuk pengaruh torsi gravitasi dan beban pergelangan.</p>

  <details>
  <summary><h3>A. Dinamika manipulator RRR artikulasi 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kemunculan kopling giroskopik antar sendi bahu dan siku ketika sendi basis berputar pada manipulator artikulasi tiga dimensi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kinematika sendi basis vertikal diikuti bahu dan siku.</li>
    <li>Peran sudut elevasi bahu dalam mengubah momen inersia sumbu basis.</li>
    <li>Suku Coriolis saat basis dan lengan berputar serentak.</li>
    <li>Pemisahan torsi gravitasi yang tidak bergantung pada sudut basis q1.</li>
    <li>Perbandingan beban torsi motor basis, bahu, dan siku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada manipulator artikulasi tiga dimensi, rotasi sendi basis q1 mengubah jarak radial massa tautan 2 dan 3 sehingga memunculkan kopling inersia dan Coriolis antar bidang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inersia efektif sumbu basis: M_{11}(q2, q3) = I_{1z} + I_{2eff}(q2) + I_{3eff}(q2, q3) dengan ketergantungan cos^2 pada sudut elevasi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>r</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>m</li>
    <li>b</li>
    <li>u</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi konfigurasi dengan jangkauan horizontal maksimum untuk mencari beban inersia puncak basis.', 'Evaluasi perubahan M_{11} saat lengan memanjang vs mendekat ke tiang basis.', 'Periksa kopling suku dM_{11}/dq2 yang memicu torsi sentrifugal pada motor bahu.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah beban 5 kg digeser menjauh dari sumbu basis dari radius r = 0,3 m menjadi r = 0,9 m. Berapa kali lipat inersia beban terhadap sumbu basis meningkat? Kunci jawaban: I = m r^2 meningkat sebesar (0,9/0,3)^2 = 9 kali lipat (dari 0,45 menjadi 4,05 kg m^2).</p>

  <h4>Keterkaitan</h4>
  <p>Tidak menurunkan seluruh suku tertutup 6 derajat kebebasan secara simbolik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode Newton-Euler Bab 6-7 dan Lagrange Bab 8 pada robot industri nyata.</p>
  </details>

  <details>
  <summary><h3>B. Dinamika manipulator SCARA (RRP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis keuntungan dinamika manipulator SCARA yang memisahkan gerak horizontal berkecepatan tinggi dari gerak vertikal prismatik (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur dua sendi revolut horizontal dan satu sendi prismatik vertikal.</li>
    <li>Hilangnya beban gravitasi pada motor bahu dan siku.</li>
    <li>Konstannya matriks inersia vertikal M_{33} = m3 + m_load.</li>
    <li>Kecepatan siklus pick-and-place sangat tinggi akibat dekoupel gravitasi.</li>
    <li>Interaksi torsi pada sumbu rotasi keempat (pergelangan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur SCARA memisahkan gerakan planar horizontal dari sumbu vertikal sehingga motor planar tidak perlu menopang berat lengan sendiri terhadap gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G1 = 0, G2 = 0, G3 = (m3 + m_load) g; bagian horizontal mengikuti persamaan 2R planar tanpa suku gravitasi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li>u</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>S</li>
    <li>C</li>
    <li>A</li>
    <li>R</li>
    <li>A</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pisahkan variabel posisi horizontal (q1, q2) dari ketinggian vertikal d3.', 'Hitung torsi motor bahu dan siku dari dinamika 2R murni.', 'Hitung gaya dorong motor vertikal dari massa total dan percepatan z.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Robot SCARA mengangkat beban total (termasuk poros z) m = 4 kg dengan percepatan vertikal ke atas a_z = 5 m/s^2 (g = 9,81 m/s^2). Hitung gaya dorong aktuator vertikal. Kunci jawaban: F3 = 4 * (9,81 + 5) = 59,24 N.</p>

  <h4>Keterkaitan</h4>
  <p>Mengabaikan kekakuan lentur kolom vertikal terhadap momen guling.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunjukkan dampak langsung pemilihan arsitektur mekanik terhadap persamaan gerak Bab 9.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh pergelangan sferis dan beban ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai cara pergelangan sferis tiga sumbu mengurangi kompleksitas dinamika antara posisi lengan utama dan orientasi alat (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat perpotongan tiga sumbu pergelangan di satu titik pusat.</li>
    <li>Dominasi inersia motor dan tautan besar pada sendi 1-3 dibanding sendi 4-6.</li>
    <li>Kapan dinamika alat ujung (end-effector) dapat diperlakukan sebagai massa tambahan di tautan 6.</li>
    <li>Pengaruh offset pusat massa alat dari flens pemasangan.</li>
    <li>Saran praktis pemodelan batas aman torsi pergelangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergelangan sferis membuat kontribusi torsi sendi 4-6 relatif kecil terhadap gerak lengan utama, namun beban alat dengan offset besar tetap menghasilkan torsi signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Torsi beban statis pada flens pergelangan: tau_wrist = r_offset x (m_tool g + m_tool a_tool).</p>
  <ul>
    <li>H</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>t</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>o</li>
    <li>f</li>
    <li>f</li>
    <li>s</li>
    <li>e</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>f</li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ukur massa dan koordinat pusat massa alat beserta benda kerja terhadap flens.', 'Hitung tambahan torsi gravitasi dan torsi inersia akibat offset.', 'Bandingkan dengan batas torsi kontinu dan puncak sendi 4-6 pada datasheet robot.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Alat las bermassa 3 kg memiliki pusat massa 0,25 m di depan flens pergelangan. Berapa torsi gravitasi statis maksimum pada sendi pitch pergelangan? Kunci jawaban: 3 * 9,81 * 0,25 = 7,36 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi alat terpasang kaku pada flens tanpa kabel selang elastis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pemodelan beban ujung Buku 29 dengan seleksi motor Bab 15.</p>
  </details>

  <details>
  <summary><h3>D. Beban dinamis dari gaya luar dan percepatan dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan gangguan eksternal pada manipulator yang bekerja pada tugas pemesinan atau terpasang di atas kendaraan bergerak (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi gaya kontak pemotongan/pengamplasan melalui J^T F_ext.</li>
    <li>Injeksi percepatan gerak dasar kendaraan ke kondisi awal ^0 a_0.</li>
    <li>Perbedaan beban tumbukan impuls singkat dari beban kontinu.</li>
    <li>Dampak ketidakpastian gaya luar terhadap margin desain motor.</li>
    <li>Kopling antara struktur lengan dan platform mobile.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika robot tidak hanya memindahkan beban bebas tetapi menekan lingkungan atau dipasang pada basis bergerak, gangguan luar masuk secara aditif ke persamaan gerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau = M(q) q_ddot + C(q, q_dot) q_dot + G(q) + J(q)^T F_ext + tau_base(a_0, omega_0).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>b</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>j</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>t</li>
    <li>r</li>
    <li>o</li>
    <li>l</li>
    <li> </li>
    <li>u</li>
    <li>j</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Nyatakan gaya kontak dalam kerangka yang sama dengan Jacobian J(q).', 'Tambahkan vektor percepatan kendaraan pada inisialisasi Newton-Euler.', 'Hitung amplifikasi torsi di dekat konfigurasi lengan terentang penuh.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Ujung efektor robot menekan dinding dengan gaya 40 N tegak lurus ke bawah; Jacobian posisi memberikan baris J_z = (0,4, 0,2)^T m/rad. Berapa tambahan torsi statis pada kedua sendi? Kunci jawaban: tau_ext = J^T F_ext = (16, 8)^T N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas dinamika stabilitas penuh kendaraan mobile (dibahas pada Buku 31).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi jembatan ke aplikasi pemesinan dan manipulasi bergerak di industri.</p>
  </details>

  <details>
  <summary><h3>E. Latihan audit simplifikasi model 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan penyederhanaan model dinamika 3D dengan membandingkan besar relatif suku inersia, Coriolis, dan gravitasi (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi suku yang besarnya kurang dari 5 persen torsi puncak.</li>
    <li>Situasi ketika suku Coriolis aman diabaikan (operasi kecepatan lambat).</li>
    <li>Situasi ketika efek gravitasi wajib dimodelkan penuh.</li>
    <li>Risiko mengabaikan kopling inersia diagonal luar pada pengendali PID independen.</li>
    <li>Dokumentasi asumsi penyederhanaan bagi tim kontrol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan model yang aman selalu didasarkan pada evaluasi numerik atas selubung kecepatan dan percepatan kerja robot, bukan tebakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat pemodelan relatif: e_rel = ||tau_full - tau_simple|| / ||tau_full||.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>a</li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>C</li>
    <li>o</li>
    <li>r</li>
    <li>i</li>
    <li>o</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>d</li>
    <li>e</li>
    <li>l</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>c</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li>m</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bangun profil uji kecepatan maksimum dan minimum.', 'Hitung nilai torsi dengan model penuh dan model tanpa suku Coriolis.', 'Periksa apakah galat relatif berada di bawah ambang toleransi kendali.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika tau_full = 40 N m dan suku Coriolis menyumbang 1,2 N m, apakah penghilangan suku Coriolis mengubah kebutuhan torsi di atas 5 persen? Kunci jawaban: 1,2 / 40 = 3 persen, sehingga masih di bawah ambang 5 persen untuk estimasi awal motor.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya berlaku pada profil uji yang dievaluasi; kecepatan lebih tinggi membutuhkan uji ulang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan pemilihan kompleksitas pengendali umpan maju pada Buku 33.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sifat Struktural Persamaan Dinamika</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum sifat matematis universal dari M(q), C(q, q_dot), dan G(q) yang mendasari pembuktian kestabilan kendali serta identifikasi parameter.</p>

  <details>
  <summary><h3>A. Simetri dan sifat definit positif matriks M(q)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa matriks inersia M(q) selalu simetris, definit positif, dan memiliki batas nilai eigen seragam (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal sifat simetri dari bentuk kuadratik energi kinetik.</li>
    <li>Alasan energi kinetik selalu positif untuk setiap kecepatan sendi tak nol.</li>
    <li>Keberadaan invers M(q)^(-1) pada seluruh ruang konfigurasi.</li>
    <li>Batas atas dan bawah nilai eigen lambda_min I <= M(q) <= lambda_max I untuk sendi revolut.</li>
    <li>Dampak ketidakpastian data CAD bila sifat definit positif dilanggar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena energi kinetik benda tegar tidak pernah nol saat bergerak, matriks M(q) selalu invertibel dan definit positif di semua titik ruang sendi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>K = (1/2) q_dot^T M(q) q_dot > 0 untuk semua q_dot != 0; oleh karena itu M(q) = M(q)^T > 0.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>M</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>k</li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>s</li>
    <li>;</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>M</li>
    <li>(</li>
    <li>q</li>
    <li>)</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>t</li>
    <li>i</li>
    <li>b</li>
    <li>e</li>
    <li>l</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>h</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Uji simetri dengan memeriksa ||M - M^T|| mendekati nol.', 'Hitung seluruh nilai eigen M(q) pada sampel konfigurasi.', 'Pastikan semua nilai eigen positif dan terbatas.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk M = [[2,0, 0,5], [0,5, 0,4]], apakah matriks ini definit positif menurut kriteria minor utama? Kunci jawaban: M_{11} = 2,0 > 0 dan det(M) = 0,8 - 0,25 = 0,55 > 0; ya, definit positif.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada mekanisme rantai terbuka dengan tautan bermassa positif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi syarat mutlak agar dinamika maju q_ddot = M^(-1)(...) selalu terdefinisi di Bab 16.</p>
  </details>

  <details>
  <summary><h3>B. Sifat miring-simetri M_dot - 2C dan pasivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna fisik sifat miring-simetri M_dot - 2C serta hubungan pasivitas energi mekanik manipulator (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi matriks miring-simetri N(q, q_dot) = M_dot(q) - 2 C(q, q_dot).</li>
    <li>Bukti laju perubahan energi total sama dengan daya mekanis masukan q_dot^T tau.</li>
    <li>Alasan suku Coriolis dan sentrifugal tidak menciptakan maupun membuang energi.</li>
    <li>Kaitan langsung dengan pemilihan fungsi Lyapunov untuk kendali regulasi.</li>
    <li>Syarat penggunaan simbol Christoffel agar N benar-benar miring-simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat miring-simetri memastikan bahwa gaya internal inersia, Coriolis, dan sentrifugal bersifat netral energi: seluruh perubahan energi mekanik berasal murni dari kerja aktuator dan gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d/dt (0,5 q_dot^T M q_dot + U) = q_dot^T tau + 0,5 q_dot^T (M_dot - 2 C) q_dot = q_dot^T tau.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>f</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>-</li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>r</li>
    <li>t</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>C</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>r</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>m</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>-</li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bentuk C menggunakan simbol Christoffel jenis pertama.', 'Hitung N = M_dot - 2C.', 'Verifikasi bahwa N^T + N = 0.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Diketahui matriks A = [[0, -3], [3, 0]]. Hitung nilai q_dot^T A q_dot untuk q_dot = (2, 5)^T. Kunci jawaban: (2, 5) * (-15, 6)^T = -30 + 30 = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat miring-simetri gagal bila C dibangun dari dekomposisi sembarangan di luar Christoffel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi landasan kestabilan global pengendali PD dengan kompensasi gravitasi pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>C. Linearitas terhadap parameter dinamis (Regressor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan gerak manipulator secara linier terhadap vektor parameter inersia phi melalui matriks regressor Y(q, q_dot, q_ddot) (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan persamaan gerak non-linier di posisi q tetapi linier di parameter massa dan inersia.</li>
    <li>Definisi matriks regressor Y dan vektor parameter barysentrik phi.</li>
    <li>Pengelompokan parameter dasar (base parameters) yang dapat diidentifikasi.</li>
    <li>Aplikasi pada estimasi parameter kuadrat terkecil (least squares) dari data uji.</li>
    <li>Manfaat pada kendali adaptif untuk beban kerja tak diketahui.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski hubungan torsi terhadap posisi dan kecepatan sangat non-linier, seluruh persamaan gerak benda tegar dapat difaktorkan menjadi perkalian linier Y phi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M(q) q_ddot + C(q, q_dot) q_dot + G(q) = Y(q, q_dot, q_ddot) phi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>o</li>
    <li>b</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>c</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>c</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>p</li>
    <li>i</li>
    <li>s</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>1</li>
    <li>R</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>u</li>
    <li>n</li>
    <li>c</li>
    <li>u</li>
    <li>l</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li> </li>
    <li>l</li>
    <li>c</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pisahkan fungsi trigonometri (q, q_dot, q_ddot) dari konstanta fisik (m, m lc, I).', 'Susun kolom matriks Y untuk setiap parameter gabungan.', 'Kumpulkan parameter independen ke dalam vektor kolom phi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk lengan 1R dengan tau = I q_ddot + m g lc cos(q), tuliskan bentuk regressor Y phi. Kunci jawaban: Y = [q_ddot, g cos(q)] dan phi = [I, m lc]^T.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas optimasi lintasan eksitasi (exciting trajectory) untuk identifikasi penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiapkan dasar identifikasi parameter di Bab 17.</p>
  </details>

  <details>
  <summary><h3>D. Energi mekanik total dan kekekalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hukum kekekalan energi mekanik E = K + U sebagai uji validasi utama simulator dinamika bebas gesekan (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi E(t) sepanjang simulasi jatuh bebas (tau = 0, gesekan = 0).</li>
    <li>Deteksi dini ketidakstabilan numerik dari penyimpangan energi delta E.</li>
    <li>Perbedaan integrator Euler eksplisit (energi membesar) vs RK4 (energi stabil).</li>
    <li>Dampak ukuran langkah waktu dt terhadap pelestarian energi.</li>
    <li>Verifikasi energi saat beban diubah secara bertahap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah simulator dinamika tanpa torsi dan tanpa gesekan mengalami kenaikan atau penurunan energi total, maka terdapat kesalahan kode atau langkah waktu integrasi terlalu besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E(t) = K(t) + U(t) = konstan bila tau = 0 dan b = 0.</p>
  <ul>
    <li>L</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>u</li>
    <li>j</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>l</li>
    <li>a</li>
    <li>c</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>P</li>
    <li>I</li>
    <li>D</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>e</li>
    <li>b</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>u</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>j</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>t</li>
    <li>e</li>
    <li>m</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>b</li>
    <li>u</li>
    <li>k</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Matikan torsi kontrol dan koefisien gesekan dalam simulator.', 'Jalankan simulasi gerak jatuh bebas selama beberapa detik.', 'Plot E(t) terhadap waktu dan periksa deviasi relatif |E(t) - E(0)| / E(0).']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada uji jatuh bebas 5 detik, energi awal E(0) = 10,0 J dan pada t = 5 s tercatat E(5) = 11,2 J. Apa kesimpulan utama? Kunci jawaban: Terjadi kesalahan numerik atau bug model (misalnya salah tanda C atau langkah waktu dt terlalu besar) karena energi seharusnya tetap 10,0 J.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya berlaku untuk pengujian sistem konservatif (tanpa input energi luar dan tanpa disipasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi uji wajib dalam validasi simulator pada Bab 16.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menuliskan bentuk regressor lengan 2R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memfaktorkan persamaan lengkap lengan 2R planar dari Bab 9 ke bentuk linier Y(q, q_dot, q_ddot) phi (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih lima parameter dasar phi1 sampai phi5 untuk lengan 2R.</li>
    <li>Mengisi baris pertama dan kedua matriks regressor Y berukuran 2 x 5.</li>
    <li>Memeriksa bahwa perkalian Y phi tepat mereproduksi tau_1 dan tau_2.</li>
    <li>Mengidentifikasi parameter mana yang tidak muncul pada gerak horizontal murni.</li>
    <li>Memeriksa dimensi setiap kolom Y dan setiap elemen phi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk regressor 2R memperlihatkan secara nyata bagaimana parameter mekanis rumit diringkas menjadi beberapa kombinasi teridentifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan phi1 = I1 + I2 + m1 lc1^2 + m2(L1^2 + lc2^2), phi2 = m2 L1 lc2, phi3 = I2 + m2 lc2^2, phi4 = m1 lc1 + m2 L1, phi5 = m2 lc2, seluruh persamaan gerak 2R linier terhadap phi.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li>p</li>
    <li>o</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>c</li>
    <li>o</li>
    <li>s</li>
    <li>(</li>
    <li>q</li>
    <li>2</li>
    <li>)</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>h</li>
    <li>i</li>
    <li>2</li>
    <li> </li>
    <li>m</li>
    <li>u</li>
    <li>n</li>
    <li>c</li>
    <li>u</li>
    <li>l</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>p</li>
    <li>i</li>
    <li>s</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>s</li>
    <li>i</li>
    <li>s</li>
    <li>t</li>
    <li>e</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>1</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>2</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ganti seluruh kombinasi massa-inersia pada persamaan Bab 9 dengan simbol phi1..phi5.', 'Pisahkan koefisien setiap phi_k ke kolom k matriks Y.', 'Uji kesamaan nilai numerik Y phi terhadap tau langsung pada satu titik acak.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Bila robot 2R bekerja di bidang horizontal tanpa gravitasi, elemen phi mana saja yang dapat dihilangkan dari identifikasi? Kunci jawaban: phi4 dan phi5 hanya mengalikan faktor gravitasi g, sehingga keduanya tidak muncul di bidang horizontal.</p>

  <h4>Keterkaitan</h4>
  <p>Khusus lengan 2R planar tanpa gesekan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung dipakai untuk eksperimen estimasi parameter di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Gesekan, Redaman, dan Ketidakidealan Sendi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi model benda tegar ideal dengan fenomena disipasi nyata pada bantalan, gearbox, dan sambungan mekanis.</p>

  <details>
  <summary><h3>A. Gesekan viskos linier dan redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan torsi gesekan viskos yang sebanding dengan kecepatan sudut sendi pada model dinamika (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisik gesekan viskos dari pelumas oli dan gemuk di bantalan serta gir.</li>
    <li>Bentuk linier tau_v = b q_dot.</li>
    <li>Pengaruh suhu operasi terhadap perubahan viskositas dan nilai koefisien b.</li>
    <li>Kemudahan memasukkan suku viskos ke analisis stabilitas linier.</li>
    <li>Identifikasi kemiringan kurva torsi terhadap kecepatan putar konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gesekan viskos menghasilkan torsi hambat yang selalu melawan arah gerak dan bertambah linier seiring kenaikan kecepatan sendi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_v = B q_dot, dengan B matriks diagonal koefisien redaman viskos positif.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>b</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>s</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>v</li>
    <li>i</li>
    <li>s</li>
    <li>k</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ukur torsi steady-state pada beberapa kecepatan konstan q_dot.', 'Tentukan kemiringan garis lurus tau terhadap q_dot sebagai estimasi b.', 'Tambahkan B q_dot ke sisi kiri persamaan gerak manipulator.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Motor sendi menunjukkan torsi gesekan 1,2 N m pada kecepatan 2 rad/s dan 2,0 N m pada 6 rad/s. Estimasi nilai b viskos. Kunci jawaban: b = (2,0 - 1,2) / (6 - 2) = 0,2 N m s/rad.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya memodelkan komponen viskos linier tanpa gesekan statis saat mulai bergerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi model ideal dari Bab 8 agar hasil simulasi mendekati robot fisik.</p>
  </details>

  <details>
  <summary><h3>B. Gesekan kering Coulomb dan signum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan komponen gesekan kering Coulomb yang bernilai konstan melawan arah gerak (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk diskontinu tau_c = f_c sign(q_dot).</li>
    <li>Dampak diskontinuitas di dekat kecepatan nol terhadap simulasi numerik (chattering).</li>
    <li>Pendekatan halus tanh(k q_dot) untuk menjaga kestabilan solver.</li>
    <li>Pengaruh gesekan Coulomb terhadap galat posisi diam (deadband).</li>
    <li>Pemisahan f_c dari b menggunakan perpotongan sumbu y grafik torsi-kecepatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gesekan kering Coulomb menimbulkan gaya hambat hampir konstan begitu sendi mulai bergerak, tidak peduli seberapa lambat kecepatannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_c = f_c sgn(q_dot), atau pendekatan mulus tau_c = f_c tanh(q_dot / v_eps).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>f</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>g</li>
    <li>n</li>
    <li>(</li>
    <li>)</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>e</li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>h</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>n</li>
    <li>o</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Jalankan uji kecepatan konstan pada arah positif dan negatif.', 'Ambil titik potong sumbu torsi di q_dot -> 0 sebagai estimasi f_c.', 'Gunakan aproksimasi tanh pada simulator agar solver tidak terjebak osilasi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Dari data latihan sebelumnya (1,2 N m di 2 rad/s; b = 0,2 N m s/rad), berapa nilai gesekan Coulomb f_c? Kunci jawaban: f_c = 1,2 - 0,2(2) = 0,8 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas dinamika micro-slip kompleks seperti model LuGre.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung digunakan untuk analisis kapasitas motor Bab 15 dan identifikasi Bab 17.</p>
  </details>

  <details>
  <summary><h3>C. Gesekan statis (stiction) dan efek Stribeck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena lonjakan torsi awal saat berpindah dari diam ke gerak serta efek Stribeck pada kecepatan sangat rendah (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan torsi breakaway (statis) tau_s dari gesekan kinetik Coulomb tau_c.</li>
    <li>Penurunan torsi sesaat pada kecepatan sangat rendah (efek Stribeck).</li>
    <li>Munculnya gerakan tersendat-sendat (stick-slip) pada pelacakan lambat.</li>
    <li>Tantangan kompensasi umpan maju ketika tanda kecepatan tidak pasti di sekitar nol.</li>
    <li>Peran pelumasan tepat dan beban awal bantalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gesekan statis membuat sendi membutuhkan torsi awal lebih besar untuk mulai bergerak dibandingkan torsi untuk mempertahankan gerak lambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model Stribeck: tau_f(v) = [f_c + (f_s - f_c) exp(-(v / v_s)^2)] sgn(v) + b v.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>l</li>
    <li> </li>
    <li>u</li>
    <li>m</li>
    <li>p</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>j</li>
    <li>u</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>f</li>
    <li>_</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>u</li>
    <li>s</li>
    <li>-</li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>j</li>
    <li>u</li>
    <li>s</li>
    <li>t</li>
    <li>r</li>
    <li>u</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>e</li>
    <li>b</li>
    <li>i</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>k</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Amati torsi minimum tepat sebelum sendi mulai bergeser dari posisi diam.', 'Bandingkan nilai puncak tersebut dengan f_c pada kecepatan sedang.', 'Periksa risiko stick-slip pada tugas penyusunan presisi rendah kecepatan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah sendi membutuhkan 1,5 N m untuk mulai berputar, lalu turun menjadi 0,9 N m saat bergerak stabil pelan. Berapa lonjakan stiction (f_s - f_c)? Kunci jawaban: 1,5 - 0,9 = 0,6 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Berfokus pada pengenalan fenomenologis dan model statis kecepatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan penyebab praktis mengapa pelacakan lintasan sangat lambat sering mengalami lonjakan posisi.</p>
  </details>

  <details>
  <summary><h3>D. Inersia rotor motor dan efek rasio transmisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kontribusi inersia rotor motor I_m yang dipantulkan melalui kuadrat rasio reduksi gir N^2 ke sisi sendi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan inersia rotor motor diperbesar oleh faktor N^2 pada sisi beban.</li>
    <li>Rasio N umum pada harmonic drive dan planetary gearbox (N = 50 sampai 120).</li>
    <li>Dampak penguatan N^2 dalam mendominasi matriks inersia M(q).</li>
    <li>Pelemehan kopling Coriolis dan gravitasi relatif terhadap inersia rotor.</li>
    <li>Hitung efisiensi mekanis transmisi eta saat menuruni atau menahan beban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada robot industri berasio gir tinggi, inersia rotor motor yang dipantulkan N^2 I_m sering lebih besar daripada inersia tautan logam itu sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inersia efektif di sisi sendi: M_eff,ii = M_link,ii(q) + N_i^2 I_{m,i}.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>I</li>
    <li>_</li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>N</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>N</li>
    <li>^</li>
    <li>2</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>b</li>
    <li>u</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Ambil nilai inersia rotor I_m dari datasheet motor dan rasio gir N.', 'Hitung suku pantulan N^2 I_m.', 'Tambahkan langsung ke elemen diagonal M_{ii}(q) dan periksa rasio beban terhadap rotor.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Motor memiliki inersia rotor I_m = 5e-5 kg m^2 dengan gearbox rasio N = 100. Hitung inersia rotor terpantul di sisi sendi. Kunci jawaban: N^2 I_m = 10.000 * 5e-5 = 0,5 kg m^2.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi gearbox kaku tanpa kelonggaran (backlash) dan torsi elastis puntir.</p>

  <h4>Kesalahan umum</h4>
  <p>Sangat penting dalam mencocokkan model dinamika dengan perhitungan pemilihan motor di Bab 15.</p>
  </details>

  <details>
  <summary><h3>E. Elastisitas sendi dan backlash secara konseptual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali batasan asumsi benda tegar ketika kelonggaran roda gigi dan kelenturan harmonic drive mulai memengaruhi dinamika (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep backlash sebagai zona mati sudut antara poros motor dan poros keluaran.</li>
    <li>Konsep kekakuan puntir sendi k_j dan frekuensi resonansi alami.</li>
    <li>Mengapa robot dengan rasio gir besar rentan bergetar saat dipercepat mendadak.</li>
    <li>Peran pembatasan jerk pada perancangan lintasan untuk meredam getaran.</li>
    <li>Kriteria kapan perlu beralih ke model dua-massa (motor + beban).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika frekuensi kendali mendekati frekuensi alami mekanis sendi elastis, asumsi benda tegar tidak lagi akurat dan getaran torsi dapat merusak gearbox.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi frekuensi resonansi torsional dasar: omega_n = sqrt(k_j / I_load) (dalam rad/s).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>t</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>t</li>
    <li>r</li>
    <li>o</li>
    <li>l</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>c</li>
    <li>u</li>
    <li> </li>
    <li>r</li>
    <li>e</li>
    <li>s</li>
    <li>o</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>t</li>
    <li>r</li>
    <li>u</li>
    <li>k</li>
    <li>t</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>a</li>
    <li>r</li>
    <li>b</li>
    <li>o</li>
    <li>x</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Periksa data kekakuan puntir k_j dari katalog gearbox.', 'Hitung estimasi frekuensi alami f_n = omega_n / (2 pi).', 'Jaga bandwidth kendali di bawah sepertiga hingga seperempat frekuensi alami mekanis.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Sebuah gearbox memiliki kekakuan k_j = 10.000 N m/rad dengan inersia beban I_load = 1,0 kg m^2. Hitung frekuensi resonansi f_n dalam Hz. Kunci jawaban: omega_n = sqrt(10.000) = 100 rad/s; f_n = 100 / (2 pi) = 15,92 Hz.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya pengenalan tingkat konseptual dan estimasi resonansi tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan batas berlakunya model dinamika benda tegar sepanjang Buku 30.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Dinamika dalam Ruang Tugas (Task-Space Dynamics)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan persamaan gerak dari koordinat sendi ke koordinat ujung efektor x untuk mendukung kendali gaya dan impedansi.</p>

  <details>
  <summary><h3>A. Hubungan percepatan ruang sendi dan ruang tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan diferensial orde dua antara percepatan ujung efektor x_ddot dan percepatan sendi q_ddot melalui Jacobian dan turunannya J_dot (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi waktu dari x_dot = J(q) q_dot menghasilkan J q_ddot + J_dot q_dot.</li>
    <li>Makna fisik suku drift percepatan J_dot q_dot.</li>
    <li>Cara membalik hubungan untuk manipulator non-redundant persegi.</li>
    <li>Penggunaan pseudoinvers Jacobian untuk manipulator redundant.</li>
    <li>Bahaya singularitas saat menginversikan J dalam percepatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan ujung efektor tidak hanya dipicu oleh percepatan sendi, melainkan juga oleh perubahan geometri Jacobian selama sendi sedang bergerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_ddot = J(q) q_ddot + J_dot(q, q_dot) q_dot; sehingga q_ddot = J^(-1) (x_ddot - J_dot q_dot).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>J</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Turunkan setiap elemen matriks Jacobian J(q) terhadap waktu memakai aturan rantai.', 'Kalikan J_dot dengan vektor kecepatan sendi q_dot.', 'Substitusikan q_ddot ke dalam persamaan gerak sendi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada lengan 1R panjang L = 1 m, posisi x = L cos q, kecepatan x_dot = -L sin(q) q_dot. Tentukan J dan J_dot. Kunci jawaban: J = -L sin q; J_dot = -L cos(q) q_dot (suku J_dot q_dot adalah komponen percepatan sentripetal -L cos q q_dot^2).</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada konfigurasi di luar singularitas kinematis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan Jacobian kecepatan Buku 29 dengan percepatan dinamis Buku 30.</p>
  </details>

  <details>
  <summary><h3>B. Matriks inersia operasional Lambda(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan matriks massa ruang tugas Lambda(q) yang mengukur inersia efektif yang dirasakan langsung di ujung efektor (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus invers matriks massa operasional Lambda^(-1) = J M^(-1) J^T.</li>
    <li>Bentuk langsung Lambda = J^(-T) M J^(-1) untuk robot non-redundant.</li>
    <li>Interpretasi fisik inersia efektif ketika ujung robot didorong dari luar.</li>
    <li>Anisotropi inersia: robot terasa lebih berat di satu arah dan lebih ringan di arah lain.</li>
    <li>Hubungan antara singularitas kinematis dan lonjakan inersia operasional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks inersia operasional Lambda memetakan percepatan ujung efektor langsung ke gaya ujung efektor setara pada ruang tugas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lambda(q) = ( J(q) M(q)^(-1) J(q)^T )^(-1); untuk J persegi tak singular: Lambda = J^(-T) M J^(-1).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>J</li>
    <li> </li>
    <li>M</li>
    <li> </li>
    <li>J</li>
    <li>^</li>
    <li>T</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>(</li>
    <li>J</li>
    <li> </li>
    <li>M</li>
    <li>^</li>
    <li>(</li>
    <li>-</li>
    <li>1</li>
    <li>)</li>
    <li> </li>
    <li>J</li>
    <li>^</li>
    <li>T</li>
    <li>)</li>
    <li>^</li>
    <li>(</li>
    <li>-</li>
    <li>1</li>
    <li>)</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>u</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>u</li>
    <li>g</li>
    <li>a</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi M(q) dan J(q) pada konfigurasi saat ini.', 'Hitung J M^(-1) J^T lalu inversikan untuk mendapatkan Lambda.', 'Periksa sifat simetri dan nilai eigen Lambda.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika pada suatu konfigurasi 1D diketahui M = 2 kg m^2 dan J = 0,5 m/rad, berapa inersia linier efektif Lambda di ujung efektor? Kunci jawaban: Lambda = M / J^2 = 2 / 0,25 = 8 kg.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk langsung non-redundant berlaku selama J memiliki rank penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi fondasi formulasi operasional Khatib untuk kendali gaya dan impedansi.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan gerak ruang operasional penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk lengkap persamaan gerak dalam ruang tugas F = Lambda x_ddot + mu + p (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi gaya Coriolis/sentrifugal ruang tugas mu(q, q_dot).</li>
    <li>Definisi vektor gravitasi ruang tugas p(q) = J^(-T) G(q).</li>
    <li>Kaitan torsi sendi tau = J^T F dengan gaya ujung ruang tugas F.</li>
    <li>Verifikasi bahwa bentuk ruang tugas tetap memenuhi sifat miring-simetri.</li>
    <li>Keuntungan memisahkan gerak ujung dari koordinat sendi internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan gerak ruang operasional menggambarkan manipulator seolah sebuah benda kaku berinersia Lambda yang bergerak langsung di bawah aksi gaya ujung F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lambda x_ddot + mu(q, q_dot) + p(q) = F, dengan mu = J^(-T) C q_dot - Lambda J_dot q_dot dan p = J^(-T) G.</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>L</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>J</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>u</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Kalikan persamaan gerak sendi dengan J^(-T) dari kiri.', 'Substitusikan q_ddot = J^(-1)(x_ddot - J_dot q_dot).', 'Kelompokkan koefisien x_ddot sebagai Lambda dan sisa suku sebagai mu dan p.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika robot diam tanpa kecepatan (q_dot = 0) dan percepatan (x_ddot = 0), berapa gaya statis p yang diperlukan di ujung? Kunci jawaban: p = J^(-T) G(q), identik dengan pemetaan statika G = J^T p pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Mengasumsikan manipulator persegi non-singular.</p>

  <h4>Kesalahan umum</h4>
  <p>Digunakan langsung dalam rancangan kendali gaya/impedansi pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>D. Elipsoid inersia dan tumbukan di ujung efektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan arah paling berat dan paling ringan ujung efektor menggunakan elipsoid massa operasional serta menghitung massa efektif tumbukan (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen dan vektor eigen matriks Lambda sebagai sumbu elipsoid massa.</li>
    <li>Hubungan antara sumbu elipsoid massa dan keselamatan kolaborasi manusia-robot (cobot).</li>
    <li>Menghitung massa efektif sepanjang vektor arah satuan u.</li>
    <li>Alasan arah mendekati singularitas terasa sangat kaku/berat saat tertabrak.</li>
    <li>Perbandingan elipsoid manipulabilitas Buku 29 dengan elipsoid inersia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa efektif robot sepanjang suatu arah tumbukan menentukan besar gaya impuls saat robot bersentuhan tak terduga dengan manusia atau benda kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Massa efektif sepanjang vektor satuan u: m_eff(u) = (u^T Lambda^(-1) u)^(-1) = (u^T J M^(-1) J^T u)^(-1).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>e</li>
    <li>f</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>t</li>
    <li>u</li>
    <li>m</li>
    <li>b</li>
    <li>u</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>t</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan vektor arah satuan u di ruang tugas.', 'Hitung nilai u^T J M^(-1) J^T u.', 'Ambil kebalikannya untuk mendapatkan massa efektif m_eff.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada arah gerak yang memiliki Lambda = diag(4, 9) kg, hitung massa efektif searah sumbu x dan sumbu y. Kunci jawaban: Searah x: 4 kg; searah y: 9 kg.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya mengevaluasi komponen linier 3D tanpa rotasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Penting bagi standar keselamatan robot kolaboratif (ISO/TS 15066).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memetakan dinamika 2R ke ruang tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara numerik matriks Lambda dan gaya ruang tugas F pada satu titik kerja lengan 2R planar (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi J(q) dan M(q) pada posisi siku q2 = 90 derajat.</li>
    <li>Menghitung J M^(-1) J^T lalu membaliknya menjadi Lambda.</li>
    <li>Memeriksa rasio arah inersia maksimum terhadap minimum.</li>
    <li>Menghitung gaya ujung F untuk percepatan target x_ddot tertentu.</li>
    <li>Mengonversi balik gaya F menjadi torsi sendi tau = J^T F.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan numerik dua arah memastikan konsistensi pemetaan ruang sendi dan ruang tugas tanpa kesalahan matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang: tau = J^T F harus identik dengan M J^(-1)(x_ddot - J_dot q_dot) + C q_dot + G.</p>
  <ul>
    <li>S</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>s</li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>e</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>J</li>
    <li> </li>
    <li>M</li>
    <li>^</li>
    <li>(</li>
    <li>-</li>
    <li>1</li>
    <li>)</li>
    <li> </li>
    <li>J</li>
    <li>^</li>
    <li>T</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung M dan J pada konfigurasi uji.', 'Evaluasi Lambda dan gaya F yang dibutuhkan saat diam dipercepat.', 'Kalikan J^T F dan bandingkan dengan perhitungan langsung ruang sendi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika M = diag(1, 0,5) dan J = [[0, -1], [1, 0]] (rotasi 90 derajat), hitung Lambda. Kunci jawaban: Lambda = J^(-T) M J^(-1) = diag(0,5, 1,0) kg.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian dilakukan pada konfigurasi jauh dari singularitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi jembatan langsung ke materi kendali operasional pada Buku 33.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Merakit Data Parameter dari CAD ke Model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan alur kerja rekayasa nyata untuk menyiapkan tabel parameter dinamika dari berkas CAD hingga siap disimulasikan.</p>

  <details>
  <summary><h3>A. Pemetaan kerangka lokal CAD ke kerangka DH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan posisi dan orientasi kerangka lokal ekspor CAD agar sesuai penuh dengan definisi kerangka sendi DH robot (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan kerangka pengukuran ekspor di perangkat lunak CAD.</li>
    <li>Menghitung translasi r dan rotasi R antara asal CAD dan asal DH.</li>
    <li>Memindahkan pusat massa dan memutar tensor inersia ke kerangka DH.</li>
    <li>Memverifikasi sumbu putar sendi tepat berhimpit dengan sumbu Z lokal.</li>
    <li>Mengelola konvensi nama tautan dan nomor indeks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering dalam simulasi robotika adalah memakai angka inersia CAD yang benar namun diekspor terhadap kerangka koordinat yang salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>^DH P_C = ^DH_CAD R (^CAD P_C) + ^DH p_CAD_origin; ^DH I_C = R (^CAD I_C) R^T.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>b</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>b</li>
    <li>e</li>
    <li>d</li>
    <li>a</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>n</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>r</li>
    <li>o</li>
    <li>d</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>o</li>
    <li>s</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>v</li>
    <li>s</li>
    <li> </li>
    <li>n</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>e</li>
    <li>k</li>
    <li>s</li>
    <li>p</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>C</li>
    <li>A</li>
    <li>D</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Buat sistem koordinat bantu (mate frame) tepat pada sumbu tiap sendi DH di CAD.', 'Ekspor massa, pusat massa, dan tensor inersia terhadap sistem koordinat bantu tersebut.', 'Lakukan transformasi rotasi/translasi tambahan bila kerangka masih berbeda.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pusat massa di CAD berada di (0, 200, 0) mm dan sumbu DH diputar +90 derajat sekitar z relatif terhadap CAD. Ubah ke meter di kerangka DH. Kunci jawaban: P_C_CAD = (0, 0,2, 0)^T m; diputar balik -90 derajat menjadi (0,2, 0, 0)^T m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas instruksi klik antarmuka spesifik satu merek perangkat lunak CAD.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaplikasikan teorema Steiner dan rotasi tensor dari Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Format parameter standar (URDF dan tabel inersia)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun elemen massa, origin, dan tensor inersia dalam format standar robotika seperti URDF/SDF agar bebas kesalahan parsing (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tag inertial pada URDF: mass, origin xyz/rpy, dan inertia ixx..izz.</li>
    <li>Aturan URDF: matriks inersia selalu dinyatakan terhadap pusat massa tautan.</li>
    <li>Pengecekan konvensi tanda produk inersia (ixy, ixz, iyz).</li>
    <li>Menangani komponen kecil seperti baut, kabel, dan sensor tambahan.</li>
    <li>Menyusun tabel verifikasi lintas berkas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format URDF mewajibkan enam angka independen tensor inersia dinyatakan di titik pusat massa dalam satuan SI murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ixx = integral(y^2 + z^2) dm, ..., ixy = -integral(x y) dm (sebagian alat ekspor otomatis tidak membalik tanda sehingga wajib diverifikasi).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>i</li>
    <li>x</li>
    <li>x</li>
    <li>,</li>
    <li> </li>
    <li>i</li>
    <li>y</li>
    <li>y</li>
    <li>,</li>
    <li> </li>
    <li>i</li>
    <li>z</li>
    <li>z</li>
    <li> </li>
    <li>n</li>
    <li>o</li>
    <li>l</li>
    <li> </li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>(</li>
    <li>d</li>
    <li>u</li>
    <li>m</li>
    <li>m</li>
    <li>y</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>k</li>
    <li>)</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>s</li>
    <li>t</li>
    <li>a</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>o</li>
    <li>l</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Konversi semua nilai ke kg, m, dan kg m^2.', 'Pastikan origin tag inertial menunjuk ke pusat massa, bukan ujung tautan.', 'Jalankan skrip pemeriksa definit positif dan ketidaksamaan segitiga.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika sebuah tautan memiliki massa 0,0 kg akibat lupa diisi di URDF, apa yang terjadi pada simulator dinamika maju? Kunci jawaban: Matriks M(q) menjadi singular atau tidak definit positif sehingga invers M^(-1) gagal (muncul NaN).</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada spesifikasi parameter inersia, tidak membahas tag collision atau visual mesh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi sumber data terstandar bagi simulator pada Bab 16.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan massa komponen internal dan kabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa total dan tensor gabungan untuk tautan yang berisi motor, kabel, baut, dan braket internal (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip aditivitas massa total m_tot = sum m_k.</li>
    <li>Rumus pusat massa gabungan rata-rata berbobot massa.</li>
    <li>Penerapan teorema sumbu sejajar ke pusat massa gabungan baru.</li>
    <li>Estimasi margin massa untuk kabel dan penutup plastik yang belum dimodelkan.</li>
    <li>Menimbang komponen fisik untuk validasi akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memodelkan satu tautan secara realistis, massa dan inersia seluruh sub-komponen di dalamnya digabung terhadap pusat massa bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_C_tot = (sum m_k P_Ck) / m_tot; I_C_tot = sum [ I_Ck + m_k ( (d_k^T d_k) E_3 - d_k d_k^T ) ], dengan d_k = P_Ck - P_C_tot.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>u</li>
    <li>m</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>n</li>
    <li>s</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>I</li>
    <li>_</li>
    <li>C</li>
    <li>k</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>c</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>r</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>b</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>e</li>
    <li>b</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>u</li>
    <li>l</li>
    <li>u</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Daftar massa dan posisi pusat massa tiap sub-komponen.', 'Hitung massa total dan titik pusat massa gabungan.', 'Geser tensor tiap sub-komponen ke pusat massa gabungan lalu jumlahkan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Tautan alumunium 1,5 kg berpusat massa di x = 0,2 m dipasangi motor 0,5 kg di x = 0,0 m. Hitung pusat massa gabungan. Kunci jawaban: (1,5*0,2 + 0,5*0,0) / 2,0 = 0,15 m.</p>

  <h4>Keterkaitan</h4>
  <p>Mengasumsikan kabel tidak memberikan torsi pegas signifikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki akurasi model CAD sebelum masuk tahap pemilihan aktuator Bab 15.</p>
  </details>

  <details>
  <summary><h3>D. Validasi statis model melalui uji timbang dan torsi diam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran parameter massa dan pusat massa model terhadap pengukuran fisik torsi tahanan diam robot nyata (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur torsi/arus motor pada beberapa konfigurasi diam yang berbeda.</li>
    <li>Membandingkan kurva prediksi G(q) terhadap data pengukuran.</li>
    <li>Menghilangkan bias gesekan statis dengan merata-ratakan arah pendekatan naik dan turun.</li>
    <li>Menyesuaikan estimasi massa kabel dan selimut pelindung.</li>
    <li>Menyusun laporan penyimpangan model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian statis pada beberapa sudut memberikan pemeriksaan paling mudah dan akurat atas nilai vektor gravitasi G(q).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_grav_ukur = 0,5 (tau_naik + tau_turun) pada posisi diam yang sama.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>m</li>
    <li>i</li>
    <li>n</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>o</li>
    <li>l</li>
    <li>e</li>
    <li>h</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Gerakkan sendi perlahan ke sudut uji dari bawah, catat torsi tahanan.', 'Ulangi dari arah atas, catat torsi tahanan.', 'Reratakan kedua nilai untuk menghilangkan gesekan statis lalu bandingkan dengan G(q).']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada sudut horizontal tercatat torsi motor naik 18,4 N m dan turun 15,6 N m. Berapa estimasi torsi gravitasi murni dan gesekan statis? Kunci jawaban: G = 0,5(18,4 + 15,6) = 17,0 N m; gesekan = 0,5(18,4 - 15,6) = 1,4 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya memvalidasi parameter gravitasi (m dan lc), bukan momen inersia I.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi validasi sebelum identifikasi dinamis penuh pada Bab 17.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pra-simulasi parameter dinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan daftar audit akhir atas seluruh tabel parameter sebelum digunakan pada skrip dinamika maju maupun mundur (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua satuan seragam dalam SI (kg, m, s, rad, kg m^2).</li>
    <li>Seluruh massa > 0 dan seluruh tensor I_C simetris, definit positif, memenuhi ketidaksamaan segitiga.</li>
    <li>Massa total seluruh tautan cocok dengan spesifikasi berat katalog robot.</li>
    <li>Arah sumbu gravitasi selaras dengan instalasi fisik robot.</li>
    <li>Inersia rotor motor terpantul N^2 I_m sudah dipisahkan atau ditandai jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu audit lima menit atas tabel parameter mampu mencegah berjam-jam pencarian bug pada tahap simulasi dan kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lolos: 100 persen tautan memenuhi lambda(I_C) > 0 dan I1 + I2 >= I3.</p>
  <ul>
    <li>L</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>o</li>
    <li>p</li>
    <li>t</li>
    <li>i</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>C</li>
    <li>A</li>
    <li>D</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>m</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>v</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>a</li>
    <li>k</li>
    <li>t</li>
    <li>u</li>
    <li>a</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Cetak ringkasan massa total dan lokasi pusat massa tiap tautan.', 'Jalankan skrip pemeriksa otomatis nilai eigen tensor inersia.', 'Simpan salinan tabel yang sudah tervalidasi dalam kontrol versi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Spesifikasi katalog robot menyatakan berat total 25 kg. Jumlah massa tautan dalam tabel Anda 18,5 kg. Apa langkah yang harus dilakukan? Kunci jawaban: Cari komponen hilang (misalnya basis, motor internal, girboks, kabel) sebelum melanjutkan perhitungan torsi.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar periksa prasimulasi perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi gerbang masuk ke perancangan aktuator (Bab 15) dan simulator (Bab 16).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pemilihan Aktuator dan Profil Torsi-Kecepatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan dinamika mundur untuk menentukan ukuran motor, rasio reduksi gir, dan daya puncak sepanjang lintasan kerja.</p>

  <details>
  <summary><h3>A. Membangun profil torsi dan kecepatan sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi dinamika mundur pada setiap titik waktu lintasan gerak terberat (worst-case trajectory) guna memperoleh kurva tau(t) dan omega(t) (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih profil kecepatan trapesium atau S-curve dengan waktu siklus target.</li>
    <li>Menghitung posisi, kecepatan, dan percepatan tiap sendi pada tiap titik sampel.</li>
    <li>Mengevaluasi torsi sendi tau_j(t) termasuk gravitasi, inersia, Coriolis, dan beban ujung.</li>
    <li>Mengonversi torsi dan kecepatan ke sisi poros motor memakai rasio N dan efisiensi eta.</li>
    <li>Menandai torsi puncak (peak) dan kecepatan maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan motor tidak cukup memakai torsi statis; motor wajib memenuhi seluruh lintasan dinamis tercepat dengan beban terberat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>omega_motor(t) = N q_dot(t); tau_motor(t) = tau_joint(t) / (N eta) + I_m N q_ddot(t).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>c</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>u</li>
    <li>n</li>
    <li>c</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>s</li>
    <li>t</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>b</li>
    <li>u</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>k</li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan lintasan siklus kerja terberat beserta beban ujung maksimum.', 'Jalankan algoritma Newton-Euler di seluruh titik waktu t_k.', 'Transformasikan keluaran ke poros motor.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika torsi sendi puncak 45 N m, rasio gir N = 50, efisiensi eta = 0,8, dan abaikan I_m sementara, hitung torsi motor minimum. Kunci jawaban: tau_motor = 45 / (50 * 0,8) = 1,125 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas pemilihan jenis kabel daya atau sirkuit driver inverter.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanfaatkan langsung algoritma Newton-Euler dari Bab 6 dan 7.</p>
  </details>

  <details>
  <summary><h3>B. Torsi RMS dan batas pemanasan kontinu motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung torsi efektif akar kuadrat rata-rata (RMS) untuk memastikan motor tidak mengalami panas berlebih pada operasi siklus berulang (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan rugi tembaga I^2 R sebanding dengan kuadrat torsi motor.</li>
    <li>Rumus torsi RMS termasuk waktu istirahat (dwell time).</li>
    <li>Perbandingan torsi RMS terhadap torsi rated kontinu katalog motor.</li>
    <li>Perbandingan torsi puncak terhadap batas torsi puncak motor.</li>
    <li>Menambahkan faktor keamanan desain (umumnya 1,2 sampai 1,5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Motor boleh bekerja di atas torsi kontinu secara sesaat saat akselerasi, asalkan nilai torsi RMS seluruh siklus kerja tetap di bawah batas rating kontinu motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_RMS = sqrt( (1 / T_cycle) * integral_0^{T_cycle} tau_motor(t)^2 dt ).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>-</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>t</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>i</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>R</li>
    <li>M</li>
    <li>S</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>u</li>
    <li>m</li>
    <li>p</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bagi siklus kerja menjadi segmen akselerasi, jelajah, deselerasi, dan istirahat.', 'Hitung jumlah integral kuadrat torsi kali durasi tiap segmen.', 'Bagi dengan total durasi siklus lalu tarik akar kuadrat.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Motor menghasilkan 4 N m selama 1 s (akselerasi), 1 N m selama 2 s (jelajah), 3 N m selama 1 s (deselerasi), dan 0 N m selama 1 s (diam). Hitung tau_RMS. Kunci jawaban: sqrt((16 + 2 + 9 + 0) / 5) = sqrt(5,4) = 2,32 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi suhu lingkungan standar katalog (biasanya 25 atau 40 derajat C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi tolok ukur kelayakan termal dari profil dinamika subbab A.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan rasio reduksi gir optimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rasio reduksi gearbox optimal yang meminimalkan torsi motor dengan mencocokkan inersia beban terhadap inersia rotor (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pencocokan inersia (inertia matching): N_opt = sqrt(I_load / I_m).</li>
    <li>Kompromi antara kecepatan maksimum motor dan rasio gir tinggi.</li>
    <li>Pemeriksaan torsi puncak di sisi keluaran gearbox (bukan hanya motor).</li>
    <li>Batas rasio maksimum agar motor tidak melebihi RPM rated.</li>
    <li>Pengaruh efisiensi gearbox yang berbeda tiap teknologi (planetary vs harmonic vs worm).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio reduksi gir optimal menyeimbangkan kebutuhan pengurangan beban torsi di satu sisi dan peningkatan kecepatan serta inersia rotor terpantul di sisi lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pencocokan inersia ideal untuk beban percepatan murni: N_opt = sqrt(I_load / I_m).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>o</li>
    <li> </li>
    <li>g</li>
    <li>i</li>
    <li>r</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>s</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>a</li>
    <li>k</li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>b</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>u</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li>r</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung inersia beban efektif I_load terhadap sumbu sendi.', 'Hitung estimasi rasio optimal N_opt = sqrt(I_load / I_m).', 'Periksa apakah omega_motor_max = N * q_dot_max masih di bawah batas kecepatan motor.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Inersia beban I_load = 0,2 kg m^2 dan inersia rotor motor I_m = 5e-5 kg m^2. Hitung rasio pencocokan inersia ideal. Kunci jawaban: N_opt = sqrt(0,2 / 5e-5) = sqrt(4000) = 63,2 (pilih rasio standar terdekat seperti 50 atau 64).</p>

  <h4>Keterkaitan</h4>
  <p>Pendekatan ideal berlaku bila gesekan dan gravitasi tidak mendominasi penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan konsep inersia pantul N^2 I_m dari Bab 12 D.</p>
  </details>

  <details>
  <summary><h3>D. Kebutuhan daya mekanis puncak dan regenerasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya mekanis sesaat P(t) = tau(t) omega(t) termasuk fase pengereman ketika energi kembali ke catu daya (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna tanda positif daya (motor bekerja sebagai penggerak).</li>
    <li>Makna tanda negatif daya (pengereman/regenerasi energi).</li>
    <li>Menghitung daya puncak untuk memilih ukuran catu daya dan inverter.</li>
    <li>Kebutuhan resistor pembuang (braking resistor) saat beban berat diturunkan.</li>
    <li>Kurva operasi 4 kuadran pada lembar data motor servo.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya mekanis sesaat menunjukkan aliran energi antara penggerak listrik dan mekanisme robot di setiap titik waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P(t) = tau_motor(t) * omega_motor(t) (dalam Watt).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li>u</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>R</li>
    <li>P</li>
    <li>M</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>b</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>d</li>
    <li>/</li>
    <li>s</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>N</li>
    <li> </li>
    <li>m</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>W</li>
    <li>a</li>
    <li>t</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Kalikan kurva torsi motor dengan kecepatan sudut motor (dalam rad/s).', 'Tandai nilai positif maksimum sebagai daya penggerak puncak.', 'Tandai nilai negatif maksimum untuk merancang penyerapan energi regeneratif.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Saat menurunkan beban berat, motor berputar -100 rad/s sambil menahan torsi +2,5 N m. Berapa daya mekanisnya dan apa artinya? Kunci jawaban: P = -250 W (daya negatif artinya robot mengembalikan 250 W energi regeneratif ke driver).</p>

  <h4>Keterkaitan</h4>
  <p>Tidak menghitung rugi daya elektronik switching pada inverter.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi verifikasi kelayakan elektrikal dari pemilihan torsi Bab 15 A-C.</p>
  </details>

  <details>
  <summary><h3>E. Latihan audit spesifikasi motor dari datasheet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan lengkap apakah sebuah kandidat motor servo dan girboks lolos seluruh batasan torsi, kecepatan, termal, dan inersia (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan torsi puncak motor >= faktor_keamanan * tau_motor_peak.</li>
    <li>Pemeriksaan torsi RMS motor <= torsi kontinu rated.</li>
    <li>Pemeriksaan kecepatan maksimum <= kecepatan rated motor.</li>
    <li>Pemeriksaan rasio inersia beban terhadap rotor (biasanya <= 10:1 untuk kontrol responsif).</li>
    <li>Pemeriksaan batas torsi maksimum mekanis gearbox.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kandidat penggerak dinyatakan lolos hanya bila seluruh kriteria elektrikal, termal, dan mekanis terpenuhi serentak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio mismatch inersia: r_I = (I_load / N^2) / I_m.</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>a</li>
    <li>r</li>
    <li>b</li>
    <li>o</li>
    <li>x</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>k</li>
    <li>u</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>u</li>
    <li>n</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>g</li>
    <li>i</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>r</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Bandingkan empat angka proyeksi terhadap kolom spesifikasi datasheet.', 'Tandai setiap kriteria yang berada dekat batas aman.', 'Catat keputusan lolos atau perlunya naik satu ukuran frame motor.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Kandidat motor memiliki rated 2,0 N m, peak 6,0 N m, N = 50, I_m = 1e-4 kg m^2. Hasil proyeksi: tau_RMS = 1,8 N m, tau_peak = 5,5 N m, I_load = 0,4 kg m^2. Kriteria mana yang rawan? Kunci jawaban: Margin torsi puncak hanya 6,0/5,5 = 1,09 (kurang dari 1,2), dan rasio inersia = (0,4/2500)/1e-4 = 1,6 (aman).</p>

  <h4>Keterkaitan</h4>
  <p>Studi kasus pemilihan satu sumbu sendi independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi keluaran rekayasa praktis utama dari seluruh perhitungan dinamika buku ini.</p>
  </details>

  <details>
  <summary><h3>F. Margin keamanan untuk beban dan percepatan puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan faktor keamanan terukur terhadap variasi beban, gesekan suhu dingin, dan lonjakan tegangan saat memilih motor (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber ketidakpastian: toleransi massa benda kerja dan pelumas dingin.</li>
    <li>Perbedaan margin desain untuk torsi kontinu (termal) vs torsi puncak (sesaat).</li>
    <li>Dampak faktor keamanan terlalu besar terhadap bobot lengan hulu.</li>
    <li>Risiko efek bola salju inersia (motor bahu membesar karena motor siku berat).</li>
    <li>Dokumentasi asumsi margin dalam lembar perhitungan teknis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor keamanan dirancang secukupnya untuk menyerap variasi operasional nyata tanpa membuat massa lengan meningkat berlebihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_design = k_s * tau_nominal, dengan k_s lazim bernilai 1,25 sampai 1,5 untuk robot industri.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>f</li>
    <li>a</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>(</li>
    <li>m</li>
    <li>i</li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>s</li>
    <li>a</li>
    <li>,</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>,</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li>)</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi parameter paling tidak pasti pada siklus kerja.', 'Terapkan margin konservatif di sendi ujung terlebih dahulu lalu hitung ulang massa ke pangkal.', 'Uji sensitivitas torsi puncak terhadap perubahan massa beban plus 15 persen.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Torsi nominal kontinu sebuah sendi adalah 1,6 N m. Dengan faktor keamanan 1,25, berapa torsi kontinu minimum motor yang dipilih? Kunci jawaban: 1,6 * 1,25 = 2,0 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Pedoman rekayasa awal sebelum pengujian prototipe.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi penentuan spesifikasi akhir motor pada subbab E.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Simulasi Numerik dan Dinamika Maju</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyelesaikan persamaan diferensial gerak maju terhadap waktu untuk menguji kendali dan perilaku dinamis robot.</p>

  <details>
  <summary><h3>A. Mengubah persamaan gerak menjadi ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan persamaan diferensial orde dua manipulator menjadi sistem persamaan orde satu yang siap dimasukkan ke solver ODE (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi vektor keadaan x = [q^T, q_dot^T]^T berukuran 2n.</li>
    <li>Pemisahan turunan x_dot = [q_dot^T, q_ddot^T]^T.</li>
    <li>Penggunaan q_ddot = M(q)^(-1) [tau - C q_dot - G - tau_f].</li>
    <li>Alasan tidak perlu menginversikan M secara simbolik (pakai solusi sistem linier).</li>
    <li>Inisialisasi kondisi awal posisi dan kecepatan x(0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh solver numerik standar bekerja pada bentuk ruang keadaan orde satu sehingga dinamika robot selalu diformulasikan sebagai x_dot = f(t, x, tau).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_1 = q, x_2 = q_dot; x_1_dot = x_2, x_2_dot = M(x_1)^(-1) [tau(t) - C(x_1, x_2) x_2 - G(x_1)].</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>i</li>
    <li>t</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li> </li>
    <li>e</li>
    <li>k</li>
    <li>s</li>
    <li>p</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li>t</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>v</li>
    <li>(</li>
    <li>M</li>
    <li>)</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li> </li>
    <li>l</li>
    <li>o</li>
    <li>o</li>
    <li>p</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>o</li>
    <li>l</li>
    <li>u</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>i</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>l</li>
    <li>e</li>
    <li>b</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>t</li>
    <li>a</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>c</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>u</li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Definisikan vektor keadaan x berdimensi 2n.', 'Di dalam fungsi f(t, x), evaluasi M, C q_dot, dan G.', 'Selesaikan sistem linier M q_ddot = rhs menggunakan dekomposisi Cholesky atau LU.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk robot manipulator 6 derajat kebebasan, berapa dimensi vektor keadaan ruang gerak orde satunya? Kunci jawaban: 2 * 6 = 12 elemen (6 posisi sendi dan 6 kecepatan sendi).</p>

  <h4>Keterkaitan</h4>
  <p>Terbatas pada model benda tegar tanpa keadaan fleksibel atau dinamika elektrikal motor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi struktur kode standar simulator robot pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma integrasi Euler vs Runge-Kutta (RK4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi, stabilitas, dan biaya komputasi integrator Euler eksplisit dengan Runge-Kutta orde empat (RK4) (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan Euler eksplisit yang menyuntikkan energi palsu pada sistem osilasi.</li>
    <li>Struktur empat evaluasi kemiringan (k1, k2, k3, k4) pada RK4.</li>
    <li>Orde galat lokal dan global Euler (O(dt)) vs RK4 (O(dt^4)).</li>
    <li>Pemilihan langkah waktu dt sesuai frekuensi dinamika tercepat.</li>
    <li>Pengantar solver langkah adaptif (RK45).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Runge-Kutta orde empat menjadi pilihan standar bagi simulasi robotika karena menawarkan ketelitian tinggi dan kestabilan baik pada langkah waktu yang masuk akal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_{k+1} = x_k + (dt / 6) (k1 + 2 k2 + 2 k3 + k4).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>w</li>
    <li>a</li>
    <li>k</li>
    <li>t</li>
    <li>u</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>s</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>r</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tentukan langkah waktu simulasi dt (misalnya 0,001 s untuk sistem kendali 1 kHz).', 'Evaluasi empat turunan ruang keadaan k1 sampai k4.', 'Perbarui keadaan x_{k+1} dan simpan riwayat waktu.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika Anda memperkecil langkah waktu dt menjadi setengahnya, kira-kira seberapa besar galat global metode RK4 berkurang? Kunci jawaban: Karena orde empat, galat turun sekitar (1/2)^4 = 1/16 kali semula.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas metode implisit untuk sistem kaku ekstrem (stiff ODE).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyediakan mesin simulasi untuk menguji sifat kekekalan energi Bab 11.</p>
  </details>

  <details>
  <summary><h3>C. Dinamika maju memakai ekstraksi M dari RNEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur lengkap dinamika maju praktis dengan memanggil fungsi Newton-Euler berulang kali untuk membangun M(q) dan bias b(q, q_dot) (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung vektor bias b = C q_dot + G = RNEA(q, q_dot, 0, g).</li>
    <li>Langkah 2: hitung tiap kolom M(q) memakai RNEA(q, 0, e_j, 0).</li>
    <li>Langkah 3: selesaikan M q_ddot = tau - b.</li>
    <li>Keunggulan bebas penurunan rumus simbolik yang rawan salah.</li>
    <li>Kesesuaian hingga n sekitar 10 derajat kebebasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan RNEA dengan pemecahan sistem linier M q_ddot = tau - b adalah metode termudah dan teraman untuk membangun simulator manipulator multi-sendi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>b = RNEA(q, q_dot, 0, g); M_{:,j} = RNEA(q, 0, e_j, 0); q_ddot = solve(M, tau - b).</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>s</li>
    <li>a</li>
    <li>h</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>v</li>
    <li>e</li>
    <li>k</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>b</li>
    <li>i</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>b</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li> </li>
    <li>g</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li> </li>
    <li>M</li>
    <li>(</li>
    <li>q</li>
    <li>)</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Implementasikan satu fungsi RNEA teruji dari Bab 6-7.', 'Gunakan untuk mengekstrak b dan kolom-kolom M.', 'Simetri-paksa 0,5*(M + M^T) bila perlu untuk mengatasi galat pembulatan mesin.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada satu langkah RK4 untuk robot 4 DOF, berapa kali pemanggilan fungsi RNEA dilakukan (1 untuk b + 4 untuk M)? Kunci jawaban: 5 kali per evaluasi turunan, sehingga 20 kali pemanggilan RNEA untuk satu langkah penuh RK4.</p>

  <h4>Keterkaitan</h4>
  <p>Untuk robot bercabang sangat besar (n > 20), metode ABA O(n) lebih efisien.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memanfaatkan hasil Bab 7 D di dalam simulator nyata.</p>
  </details>

  <details>
  <summary><h3>D. Validasi simulator terhadap solusi analitis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tiga pengujian standar guna memastikan simulator dinamika maju tidak memuat bug tersembunyi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: kekekalan energi total pada simulasi jatuh bebas tanpa gesekan.</li>
    <li>Uji 2: keseimbangan statis pada konfigurasi lurus bawah dengan tau = 0.</li>
    <li>Uji 3: kesesuaian periode bandul kecil T = 2 pi sqrt(I / (m g lc)).</li>
    <li>Uji 4: konsistensi silang antara dinamika maju dan mundur pada lintasan acak.</li>
    <li>Verifikasi bahwa M(q) tetap definit positif selama simulasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji validasi berlapis memastikan kesalahan kecil dalam tanda rotasi atau parameter inersia terdeteksi sebelum simulator dipakai merancang kendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periode osilasi sudut kecil 1R: T = 2 pi sqrt(I_O / (m g lc)).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li>p</li>
    <li> </li>
    <li>a</li>
    <li>n</li>
    <li>i</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>w</li>
    <li>a</li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>c</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li>p</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Jalankan skenario tanpa torsi dan periksa selisih energi E(t) - E(0).', 'Berikan simpangan awal kecil (5 derajat) dan cocokkan periode osilasi hasil simulasi.', 'Catat hasil validasi sebagai dasar pengujian model kontrol.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Lengan tunggal m = 1 kg, L = 1 m (lc = 0,5 m, I_O = 1/3 kg m^2) berayun kecil di bawah g = 9,81 m/s^2. Hitung periode teoritis T. Kunci jawaban: T = 2 pi sqrt((1/3) / 4,905) = 2 pi sqrt(0,06796) = 1,638 s.</p>

  <h4>Keterkaitan</h4>
  <p>Khusus pengujian model kinematika dan dinamika internal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi prasyarat kualitas sebelum simulator dipakai pada Buku 33.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak satu langkah RK4 untuk bandul 1R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung manual empat koefisien RK4 (k1 sampai k4) pada satu langkah waktu untuk bandul tunggal (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan x_1_dot = x_2 dan x_2_dot = -(g/L) sin(x_1).</li>
    <li>Mengevaluasi k1 di titik awal (t, x).</li>
    <li>Mengevaluasi k2 dan k3 di titik tengah langkah waktu (t + dt/2).</li>
    <li>Mengevaluasi k4 di akhir langkah (t + dt).</li>
    <li>Menggabungkan hasil untuk memperoleh keadaan baru x(t + dt).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan satu langkah penuh RK4 secara manual menghilangkan sifat kotak hitam dari fungsi solver ODE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f([q, q_dot]) = [q_dot, -(g/L) sin q].</p>
  <ul>
    <li>L</li>
    <li>u</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>0</li>
    <li>,</li>
    <li>5</li>
    <li>*</li>
    <li>d</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>b</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>e</li>
    <li>v</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>2</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>3</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tetapkan g/L = 10 s^(-2), q(0) = 0,1 rad, q_dot(0) = 0, dan dt = 0,1 s.', 'Hitung vektor k1, k2, k3, k4 berturut-turut.', 'Hitung nilai posisi dan kecepatan baru.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Dengan data di atas (sin 0,1 = 0,09983), hitung nilai k1. Kunci jawaban: k1 = [0, -10 * 0,09983]^T = [0, -0,9983]^T.</p>

  <h4>Keterkaitan</h4>
  <p>Satu langkah ilustratif menggunakan kalkulator biasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup pembahasan numerik sebelum beralih ke identifikasi eksperimental di Bab 17.</p>
  </details>

  <details>
  <summary><h3>F. Penanganan kontak dan batas sendi dalam simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan pendekatan pegas-peredam lunak (penalty method) untuk memodelkan batas sudut sendi dan kontak ujung efektor di simulator (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan berhenti kaku (hard stop) menimbulkan lonjakan percepatan tak hingga.</li>
    <li>Model pegas-peredam satu arah saat sudut melewati batas q_max atau q_min.</li>
    <li>Pengaruh kekakuan kontak k_c terhadap perlunya memperkecil langkah waktu dt.</li>
    <li>Menjaga sifat pasif agar tumbukan tidak memantul melampaui energi awal.</li>
    <li>Kapan menggunakan metode impuls atau LCP untuk kontak kaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode penalti pegas-peredam menyederhanakan simulasi kontak dengan mengubah dinding kaku menjadi permukaan elastis sangat kaku beredam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila q > q_max: tau_limit = -k_c (q - q_max) - c_c q_dot (diambil hanya saat mendorong kembali).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>k</li>
    <li>_</li>
    <li>c</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>s</li>
    <li>u</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>d</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>y</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Deteksi apakah posisi melewati batas q_max atau q_min.', 'Terapkan gaya/torsi pemulih elastis beredam.', 'Perkecil langkah waktu dt jika osilasi kontak muncul.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Batas sendi q_max = 1,50 rad dilanggar ke q = 1,52 rad saat q_dot = 0. Dengan k_c = 500 N m/rad, berapa torsi pemulih? Kunci jawaban: -500 * 0,02 = -10 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Pengenalan praktis metode penalti tanpa detail solver komplemen linier.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi stabilitas simulasi pada skenario operasi penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pengantar Identifikasi Parameter Dinamika</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan alur ringkas mengestimasi parameter inersia dan gesekan robot fisik langsung dari data gerak dan torsi motor.</p>

  <details>
  <summary><h3>A. Pengukuran data gerak dan torsi sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan besaran sensor yang wajib direkam secara sinkron serta kebutuhan penyaringan derau untuk estimasi parameter dinamika (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data wajib: posisi q(t) dari encoder dan arus/torsi motor tau(t).</li>
    <li>Menghindari diferensiasi mentah q(t) yang memperkuat derau frekuensi tinggi.</li>
    <li>Penggunaan filter digital nol-fase (zero-phase filtering) saat offline.</li>
    <li>Konversi arus motor ke torsi menggunakan konstanta torsi k_t dan rasio N.</li>
    <li>Sinkronisasi stempel waktu antar sendi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas identifikasi parameter sangat bergantung pada kebersihan estimasi kecepatan dan percepatan sendi dari sinyal encoder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_joint = N * k_t * i_motor (sebelum dikoreksi efisiensi gearbox).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>i</li>
    <li>s</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>j</li>
    <li>u</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>o</li>
    <li>d</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>b</li>
    <li>a</li>
    <li>g</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>d</li>
    <li>o</li>
    <li>m</li>
    <li>i</li>
    <li>n</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>u</li>
    <li>a</li>
    <li>n</li>
    <li>t</li>
    <li>i</li>
    <li>s</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Rekam data pada laju sampel seragam (misalnya 500 Hz atau 1 kHz).', 'Saring posisi q(t) memakai filter lolos rendah dua arah (filtfilt).', 'Hitung estimasi kecepatan dan percepatan dari sinyal tersaring.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Motor servo memiliki konstanta torsi k_t = 0,4 N m/A, rasio gir N = 40, dan arus rata-rata 1,5 A. Estimasi torsi di sisi sendi sebelum gesekan. Kunci jawaban: 40 * 0,4 * 1,5 = 24,0 N m.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas identifikasi konstanta k_t motor secara terpisah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempersiapkan data masukan untuk regresi linier kuadrat terkecil di subbab B.</p>
  </details>

  <details>
  <summary><h3>B. Estimasi kuadrat terkecil (Ordinary Least Squares)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan estimasi vektor parameter dasar phi dari tumpukan persamaan regressor Y phi = tau menggunakan kuadrat terkecil (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menumpuk M titik sampel waktu ke dalam matriks besar W berukuran (n*M) x p.</li>
    <li>Rumus solusi normal phi_hat = (W^T W)^(-1) W^T T.</li>
    <li>Penggunaan dekomposisi QR atau SVD untuk kestabilan numerik.</li>
    <li>Peran bilangan kondisi cond(W) sebagai indikator kualitas data uji.</li>
    <li>Validasi silang terhadap lintasan uji terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkat sifat linieritas parameter Bab 11, seluruh parameter dinamika robot dapat dicari dalam satu langkah aljabar linier kuadrat terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>phi_hat = argmin ||W phi - T||_2^2 = (W^T W)^(-1) W^T T, dengan T tumpukan vektor torsi.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>j</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>k</li>
    <li>u</li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>m</li>
    <li>o</li>
    <li>d</li>
    <li>e</li>
    <li>l</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>t</li>
    <li>i</li>
    <li>d</li>
    <li>a</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>k</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>o</li>
    <li>v</li>
    <li>e</li>
    <li>r</li>
    <li>f</li>
    <li>i</li>
    <li>t</li>
    <li>t</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Susun matriks W dengan menumpuk Y(q_k, q_dot_k, q_ddot_k) pada tiap sampel k.', 'Hitung bilangan kondisi matriks W untuk memastikan semua kolom tereksitasi.', 'Selesaikan sistem linier dan bandingkan hasil prediksi dengan data validasi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika Anda menguji robot 2R dengan 5 parameter dasar dan merekam 1000 titik sampel waktu, berapa ukuran matriks W? Kunci jawaban: (2 * 1000) x 5 = 2000 x 5.</p>

  <h4>Keterkaitan</h4>
  <p>Fokus pada kuadrat terkecil dasar tanpa pembobotan kovarians derau kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanfaatkan langsung bentuk regressor Y phi yang diturunkan pada Bab 11.</p>
  </details>

  <details>
  <summary><h3>C. Desain lintasan eksitasi yang memadai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pola gerakan uji yang cukup kaya agar seluruh parameter massa, inersia, gravitasi, dan gesekan dapat dipisahkan dengan jelas (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan gerak terlalu lambat gagal mengeksitasi parameter inersia.</li>
    <li>Alasan gerak posisi tetap gagal mengeksitasi parameter gravitasi.</li>
    <li>Pemanfaatan jumlah sinusoid (Fourier series) dengan frekuensi berbeda tiap sendi.</li>
    <li>Menghormati batas posisi, kecepatan, dan torsi aman selama uji.</li>
    <li>Memantau nilai singular terkecil dan bilangan kondisi W.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identifikasi yang akurat memerlukan lintasan uji yang menggerakkan setiap sendi secara bervariasi dalam posisi, kecepatan, dan percepatan tanpa melanggar batas aman mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_i(t) = q_{i0} + sum_{l=1}^L [ (a_{il} / omega l) sin(omega l t) - (b_{il} / omega l) cos(omega l t) ].</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>t</li>
    <li>u</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>r</li>
    <li>i</li>
    <li>s</li>
    <li> </li>
    <li>l</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>o</li>
    <li>b</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>t</li>
    <li>i</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>l</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li>n</li>
    <li>a</li>
    <li>m</li>
    <li>i</li>
    <li>k</li>
    <li>a</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Kombinasikan gerak rendah, sedang, dan cepat agar G, C, M, dan gesekan terpisah.', 'Simulasikan terlebih dahulu untuk memastikan torsi puncak masih aman.', 'Evaluasi bilangan kondisi matriks W sebelum menjalankan di robot fisik.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Mengapa uji pergerakan satu sendi pada kecepatan konstan saja tidak mampu mengidentifikasi momen inersia I? Kunci jawaban: Karena q_ddot = 0 sehingga kolom pengali percepatan pada matriks regressor bernilai nol.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas algoritma optimasi non-linier penuh untuk perancangan lintasan Fourier.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadi panduan eksperimen bagi tahap validasi parameter nyata.</p>
  </details>

  <details>
  <summary><h3>D. Validasi silang dan residual model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keandalan parameter hasil estimasi menggunakan data lintasan baru serta memeriksa sisa galat (residual) (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan dataset identifikasi dari dataset validasi.</li>
    <li>Menghitung RMSE dan galat relatif antara torsi terukur dan prediksi W phi_hat.</li>
    <li>Memeriksa apakah residual masih mengandung pola sistematis atau hanya derau acak.</li>
    <li>Mengidentifikasi parameter yang bernilai tidak masuk akal secara fisis (misalnya massa negatif).</li>
    <li>Langkah perbaikan bila residual besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter hasil estimasi dianggap layak dipakai apabila mampu memprediksi torsi pada lintasan yang belum pernah dilihat saat proses pencocokan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>RMSE = sqrt( (1/N) sum (tau_ukur - tau_pred)^2 ).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>i</li>
    <li>m</li>
    <li>a</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>e</li>
    <li>s</li>
    <li>t</li>
    <li>i</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li>i</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>i</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>a</li>
    <li> </li>
    <li>n</li>
    <li>e</li>
    <li>g</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>f</li>
    <li> </li>
    <li>h</li>
    <li>a</li>
    <li>n</li>
    <li>y</li>
    <li>a</li>
    <li> </li>
    <li>k</li>
    <li>a</li>
    <li>r</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li> </li>
    <li>R</li>
    <li>M</li>
    <li>S</li>
    <li>E</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>i</li>
    <li>l</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi prediksi torsi memakai phi_hat pada lintasan uji berbeda.', 'Hitung RMSE dan bandingkan dengan torsi puncak sendi.', 'Plot selisih residual terhadap waktu, posisi, dan kecepatan untuk mencari efek gesekan belum termodelkan.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika residual torsi berpola gelombang kotak yang selalu berganti tanda tiap kecepatan melintasi nol, efek fisik apa yang kemungkinan belum masuk model? Kunci jawaban: Gesekan kering Coulomb f_c sgn(q_dot).</p>

  <h4>Keterkaitan</h4>
  <p>Berfokus pada diagnostik residual praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melengkapi siklus verifikasi data dari Bab 14 dan 17.</p>
  </details>

  <details>
  <summary><h3>E. Latihan estimasi parameter 1R dari data uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan estimasi parameter momen inersia dan gravitasi pada lengan 1R menggunakan beberapa titik data numerik (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan model tau = I q_ddot + m g lc cos(q) + b q_dot.</li>
    <li>Mengisi matriks W dari minimal tiga titik sampel independen.</li>
    <li>Menyelesaikan persamaan normal untuk memperoleh [I, m lc, b].</li>
    <li>Menguji prediksi pada titik keempat.</li>
    <li>Memeriksa kewajaran fisis ketiga parameter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan manual kecil dengan 3-4 sampel menunjukkan mekanisme aljabar identifikasi parameter secara transparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baris k matriks W: [q_ddot_k, g cos(q_k), q_dot_k].</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>d</li>
    <li>u</li>
    <li>t</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>i</li>
    <li>d</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>a</li>
    <li>t</li>
    <li>r</li>
    <li>i</li>
    <li>k</li>
    <li>s</li>
    <li> </li>
    <li>W</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>l</li>
    <li>a</li>
    <li>r</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Susun baris untuk tiap pengamatan.', 'Gunakan eliminasi atau invers matriks kecil 3 x 3.', 'Periksa hasil seluruh nilai parameter bernilai positif.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Tiga data pengamatan (g = 10 m/s^2): (1) q=0, q_dot=0, q_ddot=2, tau=11; (2) q=pi/2, q_dot=0, q_ddot=1, tau=0,5; (3) q=pi/2, q_dot=2, q_ddot=0, tau=0,4. Hitung I, m lc, dan b. Kunci jawaban: Dari (2) I = 0,5 kg m^2; dari (3) b = 0,2 N m s/rad; dari (1) 0,5(2) + 10(m lc) = 11 sehingga m lc = 1,0 kg m.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh bersih tanpa derau pengukuran.</p>

  <h4>Kesalahan umum</h4>
  <p>Meringkas seluruh konsep identifikasi parameter buku ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Menuju Kendali Gerak dan Perbandingan Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menghubungkan model dinamika yang sudah dibangun dengan strategi pengendalian gerak lanjutan pada Buku 33 dan aplikasi robot modern.</p>

  <details>
  <summary><h3>A. Mengapa PID murni kesulitan pada dinamika cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan pengendali PID sendi independen ketika menghadapi kopling inersia, Coriolis, dan gravitasi yang berubah terhadap posisi (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi PID sederhana menganggap setiap sendi adalah sistem linier konstan.</li>
    <li>Perubahan inersia M(q) menyebabkan sistem terlalu lamban di satu posisi dan berosilasi di posisi lain.</li>
    <li>Torsi gravitasi menimbulkan galat posisi diam bila tidak dikompensasi.</li>
    <li>Pengaruh gangguan kopling saat sendi lain berakselerasi tajam.</li>
    <li>Peran umpan maju torsi berbasis model dinamika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengendali PID tanpa model bekerja reaktif menunggu galat muncul, sedangkan dinamika robot berubah terus seiring posisi dan kecepatan seluruh sendi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_PID = K_p e + K_d e_dot + K_i integral(e dt) tidak mengompensasi variasi M(q) maupun kopling C(q, q_dot).</p>
  <ul>
    <li>T</li>
    <li>e</li>
    <li>r</li>
    <li>u</li>
    <li>s</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>i</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>u</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>r</li>
    <li>o</li>
    <li>p</li>
    <li>o</li>
    <li>r</li>
    <li>s</li>
    <li>i</li>
    <li>o</li>
    <li>n</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>K</li>
    <li>_</li>
    <li>p</li>
    <li> </li>
    <li>u</li>
    <li>n</li>
    <li>t</li>
    <li>u</li>
    <li>k</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li>j</li>
    <li>a</li>
    <li>r</li>
    <li> </li>
    <li>g</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>v</li>
    <li>i</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>c</li>
    <li>u</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>a</li>
    <li>r</li>
    <li>b</li>
    <li>o</li>
    <li>x</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Identifikasi situasi ketika variasi rasio M_max / M_min melampaui 2 kali lipat.', 'Amati munculnya overshoot atau kelambanan di ujung ruang kerja.', 'Siapkan strategi penambahan kompensasi gravitasi dan umpan maju dinamika.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada lengan 2R di Bab 9, M_{11} berubah dari 0,7 menjadi 2,7 kg m^2. Berapa kali lipat variasi inersia yang dirasakan motor bahu? Kunci jawaban: 2,7 / 0,7 = 3,86 kali lipat, membuat satu setel gain PID tunggal sulit optimal di kedua posisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani ke pembahasan kontrol lengkap di Buku 33 tanpa menurunkan desain PID.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan secara langsung seluruh hasil Bab 1-17 dengan kebutuhan kontrol gerak.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip kompensasi gravitasi dan umpan maju torsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan dua arsitektur kendali berbasis model paling populer: PD dengan kompensasi gravitasi serta computed torque control (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PD + G(q) untuk regulasi titik-ke-titik bebas galat diam.</li>
    <li>Umpan maju torsi: tau = tau_model(q_d, q_dot_d, q_ddot_d) + PD(e).</li>
    <li>Computed torque (linearisasi umpan balik) menggunakan M(q) saat ini.</li>
    <li>Mengapa umpan maju sangat meringankan beban kerja bagian umpan balik PID.</li>
    <li>Ketergantungan performa terhadap ketepatan parameter M, C, dan G.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menambahkan prediksi torsi dari algoritma Newton-Euler atau Lagrange sebagai sinyal umpan maju, pengendali umpan balik hanya bertugas menangani galat kecil dan gangguan tak terduga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Computed torque: tau = M(q) (q_ddot_d + K_d e_dot + K_p e) + C(q, q_dot) q_dot + G(q).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>n</li>
    <li>i</li>
    <li>l</li>
    <li>a</li>
    <li>i</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>n</li>
    <li>s</li>
    <li>o</li>
    <li>r</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>h</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>b</li>
    <li>e</li>
    <li>r</li>
    <li>d</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>h</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li>m</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>n</li>
    <li>d</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li>-</li>
    <li>a</li>
    <li>l</li>
    <li>i</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>c</li>
    <li>e</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>l</li>
    <li>i</li>
    <li>n</li>
    <li>t</li>
    <li>a</li>
    <li>s</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>e</li>
    <li>n</li>
    <li>c</li>
    <li>a</li>
    <li>n</li>
    <li>a</li>
    <li> </li>
    <li>q</li>
    <li>_</li>
    <li>d</li>
    <li>d</li>
    <li>o</li>
    <li>t</li>
    <li>_</li>
    <li>d</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Hitung torsi lintasan ideal memakai dinamika mundur.', 'Tambahkan suku koreksi kesalahan posisi dan kecepatan PD.', 'Pantau stabilitas sistem bila model memiliki sedikit ketidakpastian parameter.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada sistem computed torque ideal tanpa galat model, persamaan galat e = q_d - q tereduksi menjadi apa? Kunci jawaban: e_ddot + K_d e_dot + K_p e = 0, sebuah sistem pegas-peredam linier terdekoupel di semua sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Hanya pengenalan konseptual; penalaan gain dan analisis ketahanan dibahas di Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunjukkan nilai guna praktis utama dari seluruh buku dinamika ini.</p>
  </details>

  <details>
  <summary><h3>C. Dinamika dalam perancangan robot ringan dan cobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas bagaimana pemahaman dinamika memandu perancangan mekanik robot ringan dan deteksi tumbukan tanpa sensor gaya luar (Lynch & Park, 2017, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meminimalkan massa di ujung lengan untuk menekan torsi pangkal.</li>
    <li>Menempatkan motor berat sedekat mungkin ke basis dengan sabuk atau transmisi.</li>
    <li>Konsep observer momentum untuk deteksi tabrakan dari selisih torsi model vs arus.</li>
    <li>Pemanfaatan torsi pengimbang gravitasi pasif untuk efisiensi daya.</li>
    <li>Trade-off antara rasio gir tinggi (torsi besar) dan backdrivability (aman tersentuh).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot modern dirancang bersama antara mekanika dan algoritma: semakin akurat model dinamika, semakin cepat dan aman robot dapat bergerak berdekatan dengan manusia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal deteksi tumbukan sederhana: r_col = tau_ukur - tau_model(q, q_dot, q_ddot).</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>t</li>
    <li>a</li>
    <li>p</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>m</li>
    <li>b</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>d</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>k</li>
    <li>s</li>
    <li>i</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>b</li>
    <li>r</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li>l</li>
    <li>a</li>
    <li>l</li>
    <li>u</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>c</li>
    <li>i</li>
    <li>l</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>l</li>
    <li>o</li>
    <li>n</li>
    <li>j</li>
    <li>a</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>g</li>
    <li>e</li>
    <li>s</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>a</li>
    <li>w</li>
    <li>a</li>
    <li>l</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>m</li>
    <li>i</li>
    <li>c</li>
    <li>u</li>
    <li> </li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>r</li>
    <li>m</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>l</li>
    <li>s</li>
    <li>u</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Evaluasi prediksi torsi dari model terkalibrasi secara waktu nyata.', 'Bandingkan dengan torsi terukur dari arus atau sensor torsi sendi.', 'Picu penghentian aman bila selisih melampaui ambang toleransi.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Jika torsi model memprediksi 12 N m tetapi motor menarik arus setara 20 N m dengan ambang batas 5 N m, apa tindakan sistem keselamatan? Kunci jawaban: Selisih 8 N m melampaui ambang 5 N m sehingga sistem memicu deteksi tumbukan/hambatan.</p>

  <h4>Keterkaitan</h4>
  <p>Tidak membahas implementasi perangkat lunak sertifikasi keselamatan industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan penerapan dinamika ke desain mekanik generasi baru.</p>
  </details>

  <details>
  <summary><h3>D. Ringkasan perbandingan Newton-Euler vs Lagrange vs Ruang Tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan peta keputusan memilih formulasi dinamika sesuai tujuan rekayasa: simulasi, kontrol waktu nyata, analisis, atau interaksi gaya (Craig, 2022, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Newton-Euler (RNEA): unggulan kontrol waktu nyata, gaya bantalan, robot n besar.</li>
    <li>Euler-Lagrange: unggulan analisis matematis, regressor, pembuktian kestabilan.</li>
    <li>Ruang Tugas (Operational Space): unggulan kendali gaya, impedansi, keselamatan tumbukan.</li>
    <li>Kombinasi penggunaan ketiganya dalam satu alur rekayasa utuh.</li>
    <li>Peta konsep ke Buku 31 (robot bergerak) dan Buku 33 (kendali gerak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu formulasi terbaik untuk semua masalah; seorang insinyur robotika memilih representasi sesuai pertanyaan desain atau kontrol yang sedang dipecahkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>RNEA: O(n) | Lagrange: analisis M, C, G eksplisit | Operasional: F = Lambda x_ddot + mu + p.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>m</li>
    <li>a</li>
    <li>k</li>
    <li>s</li>
    <li>a</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>r</li>
    <li>u</li>
    <li>n</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>i</li>
    <li>m</li>
    <li>b</li>
    <li>o</li>
    <li>l</li>
    <li>i</li>
    <li>k</li>
    <li> </li>
    <li>L</li>
    <li>a</li>
    <li>g</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>e</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>u</li>
    <li>h</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>d</li>
    <li>a</li>
    <li> </li>
    <li>r</li>
    <li>o</li>
    <li>b</li>
    <li>o</li>
    <li>t</li>
    <li> </li>
    <li>7</li>
    <li> </li>
    <li>D</li>
    <li>O</li>
    <li>F</li>
    <li> </li>
    <li>s</li>
    <li>e</li>
    <li>h</li>
    <li>i</li>
    <li>n</li>
    <li>g</li>
    <li>g</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>n</li>
    <li>g</li>
    <li>h</li>
    <li>a</li>
    <li>s</li>
    <li>i</li>
    <li>l</li>
    <li>k</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>s</li>
    <li>a</li>
    <li>m</li>
    <li>a</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>r</li>
    <li>i</li>
    <li>b</li>
    <li>u</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>u</li>
    <li>k</li>
    <li>u</li>
    <li> </li>
    <li>y</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>r</li>
    <li>a</li>
    <li>w</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>s</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>h</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Pilih Lagrange saat menurunkan persamaan robot sederhana atau membuktikan pasivitas.', 'Pilih Newton-Euler saat menulis kode umpan maju torsi di pengendali tertanam.', 'Pilih Ruang Tugas saat robot berinteraksi fisik dengan permukaan kerja.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Untuk menghitung beban benturan saat robot kolaboratif menyentuh meja kerja, besaran dari formulasi mana yang paling langsung digunakan? Kunci jawaban: Matriks inersia operasional Lambda(q) dari ruang tugas untuk memperoleh massa efektif tumbukan.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis komparatif atas seluruh Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup Buku 30 dan memandu pembaca menuju Buku 31 dan Buku 33.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi akhir: peta alur proyek dinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist berurutan pelaksanaan proyek pemodelan dinamika manipulator dari berkas CAD hingga siap dipakai tim kendali (Siciliano et al., 2010, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: validasi kinematika DH dan satuan SI dari CAD.</li>
    <li>Tahap 2: audit massa total, tensor definit positif, dan ketidaksamaan segitiga.</li>
    <li>Tahap 3: implementasi RNEA dan verifikasi silang terhadap model statis serta energi.</li>
    <li>Tahap 4: evaluasi torsi puncak, RMS, dan pemilihan rasio gir serta motor.</li>
    <li>Tahap 5: simulasi dinamika maju RK4 dan persiapan validasi eksperimental.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terstruktur memastikan seluruh model matematis dari buku ini bermuara pada prototipe fisik yang handal, hemat daya, dan terkendali presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur lengkap: CAD -> Audit Tensor -> RNEA/Lagrange -> Sizing Motor -> Simulator RK4 -> Identifikasi -> Kontrol.</p>
  <ul>
    <li>M</li>
    <li>e</li>
    <li>l</li>
    <li>o</li>
    <li>m</li>
    <li>p</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>s</li>
    <li>u</li>
    <li>n</li>
    <li>g</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>n</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>k</li>
    <li>o</li>
    <li>n</li>
    <li>t</li>
    <li>r</li>
    <li>o</li>
    <li>l</li>
    <li> </li>
    <li>d</li>
    <li>i</li>
    <li> </li>
    <li>p</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>n</li>
    <li>g</li>
    <li>k</li>
    <li>a</li>
    <li>t</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>r</li>
    <li>a</li>
    <li>s</li>
    <li> </li>
    <li>t</li>
    <li>a</li>
    <li>n</li>
    <li>p</li>
    <li>a</li>
    <li> </li>
    <li>m</li>
    <li>e</li>
    <li>l</li>
    <li>e</li>
    <li>w</li>
    <li>a</li>
    <li>t</li>
    <li>i</li>
    <li> </li>
    <li>a</li>
    <li>u</li>
    <li>d</li>
    <li>i</li>
    <li>t</li>
    <li> </li>
    <li>p</li>
    <li>a</li>
    <li>r</li>
    <li>a</li>
    <li>m</li>
    <li>e</li>
    <li>t</li>
    <li>e</li>
    <li>r</li>
    <li> </li>
    <li>d</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>u</li>
    <li>j</li>
    <li>i</li>
    <li> </li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>e</li>
    <li>k</li>
    <li>a</li>
    <li>l</li>
    <li>a</li>
    <li>n</li>
    <li> </li>
    <li>e</li>
    <li>n</li>
    <li>e</li>
    <li>r</li>
    <li>g</li>
    <li>i</li>
    <li>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>['Tandai keluaran tiap tahap sebagai gerbang kualitas sebelum lanjut.', 'Dokumentasikan seluruh asumsi penyederhanaan model.', 'Serahkan tabel parameter dan fungsi RNEA teruji ke tim kendali gerak.']</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan: Pada tahap mana kesalahan tanda produk inersia CAD paling awal bisa ditangkap? Kunci jawaban: Pada Tahap 2 saat menguji nilai eigen tensor inersia dan ketidaksamaan segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan manajemen teknis ringkas untuk proyek rekayasa robot.</p>

  <h4>Kesalahan umum</h4>
  <p>Penutup menyeluruh Buku 30.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Craig, J. J. (2022). <em>Introduction to Robotics: Mechanics and Control</em> (ed. ke-4, Global Edition). Pearson Education. <a href="https://www.pearson.com/en-gb/subject-catalog/p/Craig-Introduction-to-Robotics-Global-Edition-4th-Edition/P200000003994/9781292765846">https://www.pearson.com/en-gb/subject-catalog/p/Craig-Introduction-to-Robotics-Global-Edition-4th-Edition/P200000003994/9781292765846</a></li>
  <li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em>. Cambridge University Press. <a href="https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6">https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6</a></li>
  <li>Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2010). <em>Robotics: Modelling, Planning and Control</em>. Springer. <a href="https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC">https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC</a></li>
</ul>
