<h1>Membaca Gerak: Posisi, Kecepatan, dan Percepatan dalam Mekanisme</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin | <strong>Buku:</strong> 47</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas fondasi kinematika planar untuk mesin dan mekanisme: klasifikasi gerak benda kaku (translasi, rotasi murni, gerak bidang umum), vektor posisi Kartesius/polar/kompleks Euler, kinematika partikel (lurus, profil trapesium, n-t, r-theta), rotasi murni sumbu tetap, kecepatan dan percepatan relatif satu benda kaku, kerangka berputar dan percepatan Coriolis, pasangan kinematik Reuleaux, rantai kinematik dan kriteria mobilitas Grubler-Kutzbach beserta pengecualian redundannya, kontak gelinding/geser langsung, gerak relatif dua benda terpisah, gerak harmonik scotch yoke, persamaan penutupan loop dasar, serta implementasi spreadsheet/Python. Buku ini secara tegas <strong>tidak</strong> membahas mekanisme empat batang/Grashof/instant center Kennedy/velocity polygon (diserahkan ke Buku 48), slider-crank inline/offset/mesin torak (Buku 49), ataupun analisis gaya dinamis dan kekuatan material (Buku 38-46).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. (Bab 1-2, 4, 6-9).</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2016). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. (Bab 1-4, 6).</li>
<li>Hibbeler, R. C. (2022). <em>Engineering Mechanics: Dynamics</em> (ed. ke-15). Pearson. (Bab 12 &amp; 16).</li>
<li>Meriam, J. L., Kraige, L. G., &amp; Bolton, J. N. (2018). <em>Engineering Mechanics: Dynamics</em> (ed. ke-9). Wiley. (Bab 2 &amp; 5).</li>
<li>Reuleaux, F. (1875). <em>Theoretische Kinematik</em> (terj. A. B. W. Kennedy, 1876: <em>The Kinematics of Machinery</em>). Macmillan.</li>
<li>ISO 286-1:2010. <em>Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes</em>.</li>
</ul>


<details>
<summary><h2>Bab 1: Fondasi Kinematika dan Klasifikasi Benda Kaku</h2></summary>
<p><strong>Catatan:</strong> Membedakan kinematika dari kinetika, memodelkan batang mesin sebagai benda kaku ideal, serta memetakan tiga jenis gerak planar dasar.</p>
  <details>
  <summary><h3>A. Posisi Kinematika di antara Kinetika dan Perancangan Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa geometri gerak wajib dihitung sebelum gaya inersia dan tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ruang lingkup kinematika, kinetika, dan sintesis dalam alur perancangan mesin modern.</p>
  <h4>Poin bahasan</h4><p>Urutan kerja rekayasa mekanisme; pemisahan studi gerak murni dari gaya Newton; contoh alur pada lengan pemindah botol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinematika mempelajari posisi r, kecepatan v, dan percepatan a tanpa meninjau massa atau gaya; kinetika menghubungkan percepatan dengan gaya F = m a dan torsi T = I alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan spesifikasi lintasan dan waktu siklus. Langkah 2: selesaikan posisi, kecepatan, dan percepatan. Langkah 3: serahkan nilai a dan alpha ke analisis gaya dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan pemindah bermassa 2,4 kg wajib bergerak 0,30 m dalam 0,25 s; percepatan kinematik dihitung dulu sebelum memilih motor. Latihan: bila percepatan puncak 12 m/s^2 dan massa 2,4 kg, tentukan gaya inersia maksimum (kunci: 28,8 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gaya dinamis d'Alembert ataupun kekuatan material (Buku 38-46).</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh seri Kinematika dan Dinamika Mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas motor atau dimensi poros hanya dari kecepatan rata-rata tanpa memeriksa percepatan puncak.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi Benda Kaku Ideal dan Batas Elastisitas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat jarak tetap antara dua titik pada satu batang mesin selama bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan asumsi benda kaku berlaku pada analisis kinematika awal.</p>
  <h4>Poin bahasan</h4><p>Definisi benda kaku; kriteria perbandingan deformasi elastis terhadap langkah mekanisme; batas pemakaian asumsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik A dan B pada benda kaku, |r_B - r_A| = L konstan untuk semua waktu t; regangan epsilon = delta_L / L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan: hitung defleksi elastis maksimum delta_max dan bandingkan dengan L; bila delta_max / L < 0,001, model benda kaku sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja L = 400 mm memanjang 0,08 mm; rasio epsilon = 0,0002 < 0,001 sehingga sah. Latihan: batang aluminium L = 500 mm melendut 1,2 mm; apakah sah untuk presisi optik? (kunci: rasio 0,0024 > 0,001, tidak cukup kaku).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan lentur atau defleksi balok (dirujuk ke seri Kekuatan Material, Buku 36-40).</p>
  <h4>Keterkaitan</h4><p>Prasyarat persamaan kecepatan dan percepatan relatif Bab 6 dan Bab 7. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Jenis Gerak Planar: Translasi, Rotasi Murni, dan Gerak Bidang Umum</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan pola gerak komponen mesin ke dalam translasi, rotasi sumbu tetap, atau kombinasi keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model kinematika yang tepat berdasarkan pola orientasi garis referensi.</p>
  <h4>Poin bahasan</h4><p>Translasi rektilinear dan kurvilinear; rotasi murni; gerak bidang umum (general plane motion).</p>
  <h4>Definisi &amp; notasi</h4><p>Translasi: theta konstan (omega = 0); rotasi murni: satu titik diam O (v_O = 0); gerak bidang umum: v != 0 dan omega != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma: tarik garis referensi pada benda; jika arah tetap berarti translasi; jika berubah dengan titik diam berarti rotasi murni; selain itu gerak bidang umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi pada poros tetap mengalami rotasi murni; meja xy CNC translasi kurvilinear; batang penghubung gerak bidang umum. Latihan: klasifikasikan kabin bianglala yang selalu tegak (kunci: translasi kurvilinear).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotasi tiga dimensi Euler.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan rumus Bab 4 serta Bab 6-7. Sumber: Hibbeler (2022), Dynamics, ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Panjang Busur Lintasan dan Perpindahan Tali Busur</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan selisih numerik antara jarak tempuh aktual s dan perpindahan vektor lurus c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang busur dan tali busur secara akurat dalam radian.</p>
  <h4>Poin bahasan</h4><p>Panjang busur s = r * theta; tali busur c = 2*r*sin(theta/2); galat sudut kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>r = jari-jari lintasan (m), theta = sudut putar (rad), s = panjang busur (m), c = besar perpindahan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah theta ke radian (theta_deg * pi / 180), lalu hitung s = r * theta_rad dan c = 2 * r * sin(theta_rad / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,25 m berputar 30 derajat (0,5236 rad) memberi s = 0,1309 m dan c = 0,1294 m (selisih 1,14%). Latihan: hitung s dan c untuk r = 0,20 m pada 60 derajat (kunci: s = 0,2094 m, c = 0,2000 m).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan lingkaran; kurva sembarang dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Memperjelas konversi derajat ke radian di seluruh buku. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Kerangka Acuan Global, Lokal, dan Aturan Tangan Kanan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi tanda positif CCW, sumbu X-Y-Z, dan satuan SI yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi tanda positif dan negatif vektor rotasi pada seluruh mekanisme.</p>
  <h4>Poin bahasan</h4><p>Kerangka inersia global (X, Y); kerangka lokal (x, y); aturan tangan kanan vektor omega dan alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>i, j = vektor satuan X dan Y; k = keluar bidang (arah CCW positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan O di tumpuan diam, arahkan +X ke kanan, +Y ke atas, dan ukur sudut theta CCW dari +X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros berputar searah jarum jam 120 rpm ditulis omega = -12,57 k rad/s. Latihan: nyatakan alpha searah jarum jam 8 rad/s^2 dalam vektor k (kunci: -8,0 k rad/s^2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada koordinat planar 2D.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi tanda perkalian silang Bab 6-8. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Vektor Posisi dan Representasi Koordinat Planar</h2></summary>
<p><strong>Catatan:</strong> Menyajikan bahasa vektor Kartesius, polar, dan bilangan kompleks Euler untuk memodelkan posisi setiap titik mekanisme.</p>
  <details>
  <summary><h3>A. Konversi antara Koordinat Polar dan Kartesius pada Batang Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pasangan (r, theta) menjadi (x, y) dan sebaliknya secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi titik ujung batang tanpa kesalahan kuadran sudut.</p>
  <h4>Poin bahasan</h4><p>Proyeksi kosinus dan sinus; pemulihan besar vektor r; fungsi atan2.</p>
  <h4>Definisi &amp; notasi</h4><p>r = panjang batang (m), theta = sudut CCW dari +X, r_vec = r cos(theta) i + r sin(theta) j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ke Kartesius: x = r cos(theta), y = r sin(theta). Balik: r = sqrt(x^2 + y^2), theta = atan2(y, x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,40 m pada 53,13 derajat memberi x = 0,240 m, y = 0,320 m (cek balik r = 0,400 m). Latihan: ubah (-0,30; 0,40) m ke polar (kunci: r = 0,50 m, theta = 126,9 derajat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinat bola 3D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat turunan posisi Bab 3 dan lingkar vektor Bab 17. Sumber: Hibbeler (2022), ed. ke-15, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai arctan(y/x) tanpa memeriksa tanda x sehingga kuadran II/III salah 180 derajat.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Bilangan Kompleks Euler untuk Analisis Planar</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan vektor posisi dalam bentuk r e^(j_im theta) agar rotasi dan turunan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas Euler pada vektor batang planar.</p>
  <h4>Poin bahasan</h4><p>Identitas Euler; operator j_im sebagai rotasi CCW 90 derajat; bentuk eksponensial vektor.</p>
  <h4>Definisi &amp; notasi</h4><p>j_im = sqrt(-1); R = r e^(j_im theta) = r(cos theta + j_im sin theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dengan j_im untuk rotasi 90 derajat CCW; turunan dR/dt = r_dot e^(j_im theta) + j_im omega r e^(j_im theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 0,25 j_im m diputar 90 derajat CCW menjadi -0,25 m. Latihan: nyatakan (0,15; -0,20) m dalam polar Euler (kunci: 0,25 e^(-j_im 53,13 deg) m).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bidang datar 2D.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada persamaan loop vektor kompleks Bab 17. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Vektor Posisi Relatif dan Hukum Penjumlahan Segitiga Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun r_B = r_A + r_B/A untuk melacak posisi ujung batang terhadap tumpuan diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan posisi absolut dan relatif pada rangkaian dua atau lebih batang.</p>
  <h4>Poin bahasan</h4><p>Posisi absolut vs relatif; konvensi indeks r_B/A; hukum segitiga tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>r_A, r_B = posisi absolut (m); r_B/A = posisi B dilihat dari A (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x_B = x_A + x_B/A dan y_B = y_A + y_B/A; pastikan panah dari A menuju B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A di (0,10; 0,15) m dan AB = 0,30 m horizontal ke kanan memberi B di (0,40; 0,15) m. Latihan: jika r_A = (0,20; 0,10) m dan r_B = (-0,10; 0,50) m, hitung panjang r_B/A (kunci: 0,50 m).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan turunan kecepatan relatif (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Membangun intuisi penutupan loop Bab 17. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Perkalian Titik (Dot Product) dan Proyeksi Skalar Posisi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perkalian titik untuk sudut antara dua batang dan proyeksi sejajar sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut antar batang dan menguji ketegaklurusan secara vektorial.</p>
  <h4>Poin bahasan</h4><p>Rumus a dot b = a_x b_x + a_y b_y = |a||b| cos(phi); uji ortogonalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>phi = sudut terkecil antara a dan b; u = vektor satuan arah proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung cos(phi) = (a dot b)/(|a||b|); proyeksi skalar a_u = a dot u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: a = (3, 4) dan b = (4, 0) memberi cos(phi) = 12/20 = 0,6 (phi = 53,13 derajat). Latihan: uji tegak lurus c = (2, -3) dan d = (6, 4) (kunci: c dot d = 0, tegak lurus).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerja mekanis W = F dot dr.</p>
  <h4>Keterkaitan</h4><p>Dipakai menghitung proyeksi kecepatan sejajar batang di Bab 6. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Perkalian Silang (Cross Product) Planar dan Aturan Tanda K</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi operasi omega k x r secara cepat tanpa kesalahan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkalian silang planar 2D secara akurat.</p>
  <h4>Poin bahasan</h4><p>Determinan 2D; sifat anti-komutatif; aturan k x i = j dan k x j = -i.</p>
  <h4>Definisi &amp; notasi</h4><p>omega k x r = -omega_z r_y i + omega_z r_x j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola cepat planar: komponen i = -omega_z r_y, komponen j = +omega_z r_x; cek dengan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (+4 k) x (0,2 i + 0,3 j) = -1,2 i + 0,8 j m/s. Latihan: hitung (-5 k) x (0,4 i - 0,2 j) (kunci: -1,0 i - 2,0 j m/s).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk vektor rotasi tegak lurus bidang XY.</p>
  <h4>Keterkaitan</h4><p>Mesin hitung utama Bab 4, 6, 7, dan 8. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Perpindahan Terbatas dan Pengendalian Galat Pembulatan Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan galat numerik ketika posisi dirangkai dari beberapa batang berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir batas presisi sudut agar posisi ujung mekanisme akurat.</p>
  <h4>Poin bahasan</h4><p>Rambat ketidakpastian sudut dan panjang; perbedaan presisi sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_r = ketidakpastian ujung (m), L = panjang batang (m), delta_theta = galat sudut (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu batang L, galat sudut delta_theta memberi galat ujung sekitar L * delta_theta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan L = 1,0 m, pembulatan sudut 0,5 derajat (0,00873 rad) memberi selisih 8,73 mm. Latihan: berapa ketelitian sudut maksimum agar galat L = 0,60 m <= 1 mm? (kunci: 0,095 derajat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi statistik GD&amp;T (lihat Buku 15-16).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin presisi Bab 17-18. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kinematika Titik pada Lintasan Lurus dan Lengkung</h2></summary>
<p><strong>Catatan:</strong> Menguraikan hubungan diferensial-integral posisi, kecepatan, dan percepatan untuk satu titik pada jalur lurus maupun kurva planar.</p>
  <details>
  <summary><h3>A. Gerak Rektilinear: Hubungan Diferensial dan Percepatan Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi, kecepatan, dan waktu tempuh penggeser lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan diferensial dan rumus percepatan konstan satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Definisi v = ds/dt, a = dv/dt, a ds = v dv; tiga rumus percepatan konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>s = posisi (m), v = kecepatan (m/s), a = percepatan (m/s^2), t = waktu (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika a konstan gunakan v = v0 + a t, s = s0 + v0 t + 0,5 a t^2, v^2 = v0^2 + 2 a delta_s; jika berubah, integralkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja bergerak dari diam dengan a = 2,5 m/s^2 sejauh 0,80 m memberi v = 2,0 m/s dalam 0,80 s. Latihan: hitung jarak henti dari v0 = 6,0 m/s dengan a = -4,0 m/s^2 (kunci: 4,5 m).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada gerak lurus satu sumbu.</p>
  <h4>Keterkaitan</h4><p>Pembanding komponen tangensial lintasan lengkung. Sumber: Hibbeler (2022), ed. ke-15, Bab 12.</p>
  </details>
  <details>
  <summary><h3>B. Profil Gerak Trapesium dan Batas Hentakan (Jerk) pada Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan akselerasi-jelajah-deselerasi agar aktuator linier cepat sekaligus halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu siklus dan percepatan puncak profil trapesium simetris.</p>
  <h4>Poin bahasan</h4><p>Tiga segmen profil trapesium; definisi jerk j = da/dt; efek kejut mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>t_a = waktu akselerasi (s), t_c = waktu jelajah (s), v_max (m/s), j = jerk (m/s^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total langkah s = v_max * (t_c + t_a) untuk profil simetris; pastikan a_max = v_max / t_a aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: langkah 0,60 m dengan v_max = 1,2 m/s dan t_a = 0,15 s memberi t_c = 0,35 s dan waktu total 0,65 s (a_max = 8,0 m/s^2). Latihan: hitung waktu total profil segitiga (t_c = 0) dengan a_max = 8,0 m/s^2 (kunci: 0,548 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang profil cam polinomial orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kinematika dasar ke aktuator otomatis. Sumber: Norton (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Koordinat Normal dan Tangensial (n-t) pada Lintasan Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Memecah percepatan menjadi komponen tangensial dan normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung a_t, a_n, dan percepatan total pada tikungan lengkung.</p>
  <h4>Poin bahasan</h4><p>Vektor satuan u_t dan u_n; jari-jari kelengkungan rho; percepatan sentripetal.</p>
  <h4>Definisi &amp; notasi</h4><p>a_t = dv/dt, a_n = v^2 / rho, |a| = sqrt(a_t^2 + a_n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v di titik tinjau, cari a_t dari laju perubahan kelajuan, lalu hitung a_n = v^2 / rho ke pusat kelengkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: v = 4,0 m/s, a_t = 3,0 m/s^2, rho = 0,80 m memberi a_n = 20,0 m/s^2 dan |a| = 20,22 m/s^2. Latihan: hitung a_n jika v digandakan menjadi 8,0 m/s (kunci: 80,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Euler-Savary.</p>
  <h4>Keterkaitan</h4><p>Dasar konsep a_n pada rotasi Bab 4. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap a = 0 saat laju skalar konstan di lintasan melengkung.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Jari-Jari Kelengkungan Kurva dari Persamaan y(x)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan rho lokal lintasan mekanisme dari rumus kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelengkungan lokal kurva eksplisit y(x).</p>
  <h4>Poin bahasan</h4><p>Turunan dy/dx dan d^2y/dx^2; sifat selalu positif rho.</p>
  <h4>Definisi &amp; notasi</h4><p>rho = [1 + (dy/dx)^2]^(3/2) / |d^2y/dx^2| (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan y terhadap x dua kali, evaluasi pada x tinjau, masukkan ke rumus rho.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 0,5 x^2 pada x = 1,0 m memberi dy/dx = 1, d^2y/dx^2 = 1 sehingga rho = 2,828 m. Latihan: hitung rho parabola di puncak x = 0 (kunci: 1,00 m).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kurva eksplisit y(x).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3C untuk lintasan non-lingkaran. Sumber: Hibbeler (2022), ed. ke-15, Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Koordinat Polar (r-theta) untuk Titik pada Lengan Teleskopik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis partikel yang berputar sekaligus bergeser radial terhadap poros diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen radial dan transversal kecepatan serta percepatan.</p>
  <h4>Poin bahasan</h4><p>Kecepatan radial dan transversal; kemunculan suku Coriolis 2*r_dot*theta_dot.</p>
  <h4>Definisi &amp; notasi</h4><p>v = r_dot u_r + r*theta_dot u_theta; a = (r_ddot - r*theta_dot^2) u_r + (r*theta_ddot + 2*r_dot*theta_dot) u_theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat keenam besaran (r, r_dot, r_ddot, theta, theta_dot, theta_ddot), hitung suku radial dan transversal terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,50 m, r_dot = 1,0 m/s, theta_dot = 4,0 rad/s konstan memberi a_r = -8,0 m/s^2 dan a_theta = +8,0 m/s^2. Latihan: hitung |a| (kunci: 11,31 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan Coriolis kerangka umum dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kinematika partikel ke benda kaku Bab 8. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rotasi Murni Benda Kaku terhadap Sumbu Tetap</h2></summary>
<p><strong>Catatan:</strong> Menghitung posisi sudut, kecepatan linear tepi, serta percepatan normal dan tangensial pada roda gigi, puli, dan poros berputar.</p>
  <details>
  <summary><h3>A. Konversi Putaran Poros rpm ke Kecepatan Sudut Radian per Detik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh rumus memakai rad/s agar v = omega * r sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi satuan rpm, Hz, dan rad/s secara akurat.</p>
  <h4>Poin bahasan</h4><p>Konversi rpm ke rad/s; frekuensi rotasi Hz; ketelitian angka.</p>
  <h4>Definisi &amp; notasi</h4><p>n (rpm), f = n/60 (Hz), omega = 2*pi*n/60 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi selalu rpm ke rad/s sebelum mengalikan r; simpan 4 angka signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 1.800 rpm memberi f = 30 Hz dan omega = 188,50 rad/s. Latihan: konversikan 125,66 rad/s ke rpm (kunci: 1.200 rpm).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas daya torsi P = T*omega.</p>
  <h4>Keterkaitan</h4><p>Digunakan di seluruh analisis rotor Bab 4-8. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rpm langsung ke v = omega * r sehingga hasil meleset 9,55 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Linear Tangensial dan Arah Vektornya pada Benda Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar dan arah kecepatan titik berjarak r dari sumbu tetap O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju tangensial titik berdasarkan jarak radialnya.</p>
  <h4>Poin bahasan</h4><p>Rumus v = omega * r; distribusi segitiga kecepatan radial.</p>
  <h4>Definisi &amp; notasi</h4><p>r = jarak tegak lurus ke sumbu (m); v = kecepatan linear (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |v| = |omega| * r, arahkan tegak lurus garis r sesuai putaran omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepi puli r = 0,12 m pada 1.800 rpm memiliki v = 22,62 m/s. Latihan: hitung v pada r = 0,06 m (kunci: 11,31 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas selip sabuk.</p>
  <h4>Keterkaitan</h4><p>Dasar kecepatan relatif Bab 6. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Percepatan Normal (Sentripetal) pada Putaran Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar percepatan menuju pusat putar O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pertumbuhan kuadratik percepatan sentripetal terhadap kecepatan putar.</p>
  <h4>Poin bahasan</h4><p>Rumus a_n = omega^2 * r = v^2 / r; pertumbuhan kuadratik terhadap rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>a_n = percepatan normal (m/s^2) selalu berlawanan arah vektor r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan omega (rad/s), lalu kalikan dengan r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,12 m, n = 1.800 rpm memberi a_n = 4.263,7 m/s^2 (435 g). Latihan: jika n digandakan menjadi 3.600 rpm, hitung a_n baru (kunci: 17.054,7 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan sentrifugal (lihat Buku 36-38).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahaya getaran rotor kecepatan tinggi. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Percepatan Tangensial Akibat Percepatan Sudut alpha</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan suku alpha x r yang mengubah laju linear tepi rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen percepatan tangensial dari percepatan sudut poros.</p>
  <h4>Poin bahasan</h4><p>Rumus a_t = alpha * r; arah sejajar lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha = percepatan sudut (rad/s^2); a_t = percepatan tangensial (m/s^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanda alpha CCW positif, hitung a_t = alpha * r, gabungkan dengan a_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,12 m, alpha = 15,0 rad/s^2 memberi a_t = 1,80 m/s^2. Latihan: saat start dari diam dengan alpha = 20 rad/s^2 pada r = 0,15 m, hitung a_t dan a_n pada t = 0 (kunci: a_t = 3,0 m/s^2, a_n = 0).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rotasi sumbu tetap.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada suku tangensial Bab 7. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Sudut Percepatan Total terhadap Garis Jari-Jari</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar dan sudut orientasi resultan percepatan pada rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan komponen normal dan tangensial menjadi resultan percepatan.</p>
  <h4>Poin bahasan</h4><p>Superposisi ortogonal a_t dan a_n; sudut phi terhadap garis radial.</p>
  <h4>Definisi &amp; notasi</h4><p>a_tot = sqrt(a_t^2 + a_n^2); tan(phi) = |a_t| / |a_n|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari a_t dan a_n, hitung Pythagoras, lalu tentukan kuadran sesuai tanda alpha dan omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: a_n = 16,0 dan a_t = 12,0 m/s^2 memberi |a| = 20,0 m/s^2 pada phi = 36,9 derajat. Latihan: hitung |a| untuk a_n = 9,0 dan a_t = 12,0 m/s^2 (kunci: 15,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu benda kaku berputar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat verifikasi grafis Bab 7. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Transmisi Rotasi Melalui Roda Gigi Luar dan Sabuk Tanpa Selip</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan omega dua poros melalui rasio jari-jari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kecepatan sudut pada roda gigi luar dan puli sabuk terbuka.</p>
  <h4>Poin bahasan</h4><p>Kondisi tanpa selip v_1 = v_2; tanda berlawanan roda gigi luar vs searah sabuk terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>r_1, r_2 = jari-jari pitch (m); N_1, N_2 = jumlah gigi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan |omega_1 r_1| = |omega_2 r_2|, terapkan tanda arah putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pinion 20 gigi (+600 rpm) menggerakkan roda gigi luar 60 gigi sehingga omega_2 = -200 rpm (-20,94 rad/s). Latihan: sabuk terbuka r_1 = 80 mm (900 rpm CCW) ke r_2 = 160 mm memberi omega_2 berapa? (kunci: +450 rpm atau +47,12 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profil involut atau AGMA.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rotasi murni pada pasangan poros dasar. Sumber: Norton (2020), ed. ke-6, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kinematika Sudut dan Waktu Start-Stop Rotor</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perubahan kecepatan sudut terhadap waktu, jumlah putaran saat start atau pengereman, serta integrasi sudut.</p>
  <details>
  <summary><h3>A. Persamaan Percepatan Sudut Konstan untuk Start-Up dan Pengereman</h3></summary>
  <p><strong>Catatan:</strong> Menentukan waktu akselerasi, perpindahan sudut, dan jumlah putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lama start-stop serta jumlah putaran rotor pada percepatan konstan.</p>
  <h4>Poin bahasan</h4><p>Analogi rotasi: omega = omega_0 + alpha t; theta = omega_0 t + 0,5 alpha t^2.</p>
  <h4>Definisi &amp; notasi</h4><p>theta (rad); putaran N = theta / (2*pi); alpha konstan (rad/s^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah omega ke rad/s, hitung theta, bagi 2*pi untuk jumlah putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flywheel 10,0 ke 50,0 rad/s dalam 4,0 s memberi alpha = 10,0 rad/s^2, theta = 120,0 rad (19,10 putaran). Latihan: waktu henti dari 50,0 rad/s dengan alpha = -12,5 rad/s^2 (kunci: 4,0 s, 15,92 putaran).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika alpha konstan.</p>
  <h4>Keterkaitan</h4><p>Mendukung waktu siklus Bab 3 dan 14. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Percepatan Sudut Berubah sebagai Fungsi Waktu alpha(t)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan profil percepatan motor yang berubah terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi omega(t) dan theta(t) dari alpha(t).</p>
  <h4>Poin bahasan</h4><p>Integral d(omega) = alpha(t) dt; integral d(theta) = omega(t) dt.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha(t) = d(omega)/dt; syarat awal omega_0 dan theta_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan dua kali secara berurutan, lalu periksa dengan turunan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alpha(t) = 6 t dengan omega_0 = 2 rad/s memberi omega(t) = 2 + 3 t^2 dan theta(t) = 2 t + t^3; pada t = 2 s didapat omega = 14 rad/s, theta = 12 rad. Latihan: hitung pada t = 3 s (kunci: omega = 29 rad/s, theta = 33 rad).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan diferensial getaran (Buku 25-35).</p>
  <h4>Keterkaitan</h4><p>Kasus umum dari Subbab 5A. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan alpha terhadap Posisi Sudut theta (alpha dtheta = omega domega)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan gerak rotasi saat alpha hanya diketahui sebagai fungsi sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kecepatan sudut sebagai fungsi posisi sudut.</p>
  <h4>Poin bahasan</h4><p>Bentuk tanpa waktu; integrasi terpisah theta dan omega.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_0, theta_1 (rad); omega_0, omega_1 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan variabel omega domega = alpha(theta) dtheta lalu integralkan kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alpha = 4 theta dari diam memberi omega = 2 theta; pada theta = 2 rad didapat omega = 4,0 rad/s. Latihan: hitung omega saat theta = 3,5 rad (kunci: 7,0 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas energi kinetik rotasi.</p>
  <h4>Keterkaitan</h4><p>Pelengkap analitis Subbab 5B. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Diagram Omega-Waktu untuk Sudut Total dan Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak perpindahan sudut sebagai luas kurva omega(t) dan alpha sebagai kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan grafik kecepatan sudut terhadap waktu untuk evaluasi siklus.</p>
  <h4>Poin bahasan</h4><p>Luas segmen trapesium/segitiga; kemiringan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>theta = luas bertanda kurva omega(t); alpha = d(omega)/dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan luas segmen geometri sederhana di atas/bawah sumbu waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: naik 0 ke 60 rad/s (2 s, 60 rad), tahan (5 s, 300 rad), turun ke 0 (3 s, 90 rad) memberi total 450 rad (71,62 putaran). Latihan: berapa deselerasi sudut saat berhenti? (kunci: -20,0 rad/s^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kurva kinematik.</p>
  <h4>Keterkaitan</h4><p>Praktis untuk membaca log encoder. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Silang Hasil Integrasi Menggunakan Beda Hingga</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi log sudut encoder diskrit menjadi taksiran omega dan alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung turunan numerik beda pusat dari data sudut berwaktu.</p>
  <h4>Poin bahasan</h4><p>Beda pusat omega_i = (theta_{i+1} - theta_{i-1}) / (2 delta_t).</p>
  <h4>Definisi &amp; notasi</h4><p>delta_t = selang pencuplikan (s); theta_i (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun t dan theta radian di tabel, terapkan beda pusat dua kali; hindari delta_t terlalu kecil tanpa filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: theta = 0,00; 0,12; 0,28 rad dengan delta_t = 0,05 s memberi omega tengah 2,80 rad/s. Latihan: jika theta_4 = 0,48 rad, hitung omega_3 (kunci: 3,60 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter FFT lanjut.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke data uji laboratorium. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Kecepatan Relatif pada Satu Benda Kaku</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menerapkan v_B = v_A + omega x r_B/A untuk kecepatan setiap titik pada batang gerak bidang umum.</p>
  <details>
  <summary><h3>A. Superposisi Translasi dan Rotasi dalam Persamaan Kecepatan Relatif</h3></summary>
  <p><strong>Catatan:</strong> Memecah gerak bidang umum menjadi translasi acuan A ditambah rotasi terhadap A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor kecepatan B dari kecepatan A dan putaran batang.</p>
  <h4>Poin bahasan</h4><p>Rumus v_B = v_A + omega x r_B/A; arah tegak lurus r_B/A.</p>
  <h4>Definisi &amp; notasi</h4><p>v_A, v_B (m/s); omega (rad/s); r_B/A (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis v_A, hitung omega k x r_B/A, jumlahkan komponen i dan j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: v_A = 2,0 i, r_B/A = 0,50 i, omega = +6,0 k memberi v_B = 2,0 i + 3,0 j m/s (|v_B| = 3,606 m/s @ 56,3 deg). Latihan: hitung v_B jika omega = -6,0 k (kunci: 2,0 i - 3,0 j m/s).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada satu benda kaku yang sama.</p>
  <h4>Keterkaitan</h4><p>Inti gerak bidang umum; dasar Bab 7. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Kecepatan Titik Tengah dan Pusat Massa G</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan pusat massa G yang diperlukan untuk gaya inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kecepatan titik antara dua engsel batang.</p>
  <h4>Poin bahasan</h4><p>Interpolasi linear kecepatan; v_G = v_A + omega x r_G/A.</p>
  <h4>Definisi &amp; notasi</h4><p>G = pusat massa batang; r_G/A = setengah r_B/A bila simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan omega dulu, lalu hitung v_G dari titik acuan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari kasus 6A, titik tengah G memiliki v_G = 2,0 i + 1,5 j m/s (|v_G| = 2,50 m/s). Latihan: hitung v_C di 1/4 panjang dari A (kunci: 2,0 i + 0,75 j m/s).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik yang kaku menempel pada batang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat gaya inersia buku dinamika lanjut. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketegaran Batang Menggunakan Proyeksi Kecepatan Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil kecepatan dua titik dengan kesamaan komponen searah batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek keabsahan benda kaku melalui perkalian titik kecepatan.</p>
  <h4>Poin bahasan</h4><p>Sifat v_A dot u_AB = v_B dot u_AB.</p>
  <h4>Definisi &amp; notasi</h4><p>u_AB = vektor satuan dari A ke B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proyeksi v_A dan v_B pada u_AB; jika berbeda berarti ada galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 6A (u_AB = i), proyeksi v_A dan v_B sama-sama 2,0 m/s. Latihan: jika v_A = (3, 1) m/s pada batang horizontal, berapa v_Bx? (kunci: 3,0 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis percepatan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Alat cek cepat perhitungan tangan. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Mencari Kecepatan Sudut omega dari Dua Kecepatan Titik</h3></summary>
  <p><strong>Catatan:</strong> Membalik persamaan relatif untuk mengekstrak besar dan arah putar batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan omega dari komponen kecepatan ujung-ujung batang.</p>
  <h4>Poin bahasan</h4><p>Sistem dua persamaan skalar X dan Y.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = (v_B - v_A)_t / L sesuai aturan tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis v_B = v_A + omega k x r_B/A, pisahkan komponen i dan j, selesaikan linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang vertikal AB = 0,40 m, v_A = 0, v_B = +2,0 i m/s memberi omega = -5,0 k rad/s (CW). Latihan: jika v_B = -1,2 i m/s, tentukan omega (kunci: +3,0 k rad/s CCW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instant center Kennedy (Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data omega bagi Bab 7. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Roda Menggelinding Tanpa Selip sebagai Kasus Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi kecepatan pada ban, rol silinder, dan roda kereta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan titik puncak, tepi, dan pusat roda menggelinding.</p>
  <h4>Poin bahasan</h4><p>Titik kontak C diam sesaat (v_C = 0); v_O = omega * r; v_T = 2*omega*r.</p>
  <h4>Definisi &amp; notasi</h4><p>r = jari-jari roda (m); omega = v_O / r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan v_C = 0, hitung omega = v_O / r, lalu v_P = omega x r_P/C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,25 m, v_O = 3,0 m/s ke kanan memberi omega = -12,0 k rad/s dan v_T = 6,0 m/s. Latihan: kecepatan titik depan setinggi pusat? (kunci: 3,0 i - 3,0 j m/s, 4,24 m/s).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa selip.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik sebelum mekanisme taut Buku 48. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Metode Grafis versus Aljabar Vektor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketelitian aljabar vektor dengan intuisi sketsa segitiga kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode yang sesuai antara sketsa cepat dan hitungan presisi.</p>
  <h4>Poin bahasan</h4><p>Galat grafis 1-3% vs galat numerik < 0,001%.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi sketsa bergantung ketelitian skala gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai sketsa segitiga untuk verifikasi arah tanda, lalu hitung eksak dengan komponen i-j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alas 2,0 dan tinggi 3,0 memberi hipotenusa 3,61 m/s yang cocok dengan 6A. Latihan: alas 3,0 dan tinggi 4,0 memberi hipotenusa dan sudut berapa? (kunci: 5,0 m/s pada 53,1 derajat).</p>
  <h4>Batas Cakupan</h4><p>Detail velocity polygon empat batang ada di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 6 menuju Bab 7. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Analisis Percepatan Relatif pada Satu Benda Kaku</h2></summary>
<p><strong>Catatan:</strong> Menguraikan percepatan B terhadap A menjadi suku tangensial dan sentripetal untuk menemukan percepatan total dan percepatan sudut.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan Percepatan Relatif Benda Kaku</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan a_B = a_A + alpha x r_B/A - omega^2 r_B/A dari turunan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor percepatan B lengkap dari gerak A, omega, dan alpha.</p>
  <h4>Poin bahasan</h4><p>Dua suku rotasi: tangensial dan normal menuju A.</p>
  <h4>Definisi &amp; notasi</h4><p>a_A, a_B (m/s^2); alpha (rad/s^2); omega (rad/s); r_B/A (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung omega dulu dari Bab 6, lalu substitusi komponen i-j secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r_B/A = 0,50 i, a_A = 1,5 i, omega = +6,0 k, alpha = -10,0 k memberi a_B = -16,5 i - 5,0 j m/s^2 (|a_B| = 17,24 m/s^2). Latihan: hitung |a_B| bila alpha = 0 (kunci: 16,5 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada satu benda kaku.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 6. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Arah Fisik Suku Normal (-omega^2 r) Tanpa Bergantung Arah Putar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa percepatan sentripetal selalu menuju A baik CCW maupun CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan tanda kuadrat omega^2.</p>
  <h4>Poin bahasan</h4><p>Tanda negatif kuadrat omega^2; pemisahan suku normal dan tangensial.</p>
  <h4>Definisi &amp; notasi</h4><p>a_n(B/A) = -omega^2 * r_B/A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gambarkan panah a_n(B/A) menunjuk masuk ke titik acuan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L = 0,40 m, omega = -5,0 k rad/s tetap memberi a_n = 10,0 m/s^2 menuju A. Latihan: jika omega = +5,0 k, apakah arah a_n berubah? (kunci: tidak, tetap menuju A).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi tanda.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat tanda paling umum pada Bab 7. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda suku sentripetal saat omega bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mencari Percepatan Sudut alpha dari Dua Titik Terkendala</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dua persamaan skalar X-Y saat alpha belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan percepatan sudut batang dari kondisi batas titik ujung.</p>
  <h4>Poin bahasan</h4><p>Pemisahan persamaan i dan j; substitusi nilai omega.</p>
  <h4>Definisi &amp; notasi</h4><p>Maksimum dua variabel tak diketahui per persamaan vektor planar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan koefisien i dan koefisien j secara terpisah dari persamaan percepatan relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: a_A = 0, L = 0,50 m (+X), omega = 4 rad/s, a_By = +6,0 m/s^2 memberi alpha = +12,0 rad/s^2. Latihan: hitung a_Bx (kunci: -8,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu batang tunggal.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada mekanisme taut Buku 48. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Percepatan Titik Kontak pada Roda Menggelinding Tanpa Selip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa v_C = 0 sesaat tidak berarti a_C = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung percepatan titik kontak tanah pada roda menggelinding.</p>
  <h4>Poin bahasan</h4><p>a_O = alpha * r i; a_C = +omega^2 r j (menuju pusat O).</p>
  <h4>Definisi &amp; notasi</h4><p>v_C = 0 namun a_C != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari pusat O, lalu terapkan persamaan percepatan relatif ke titik kontak C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,25 m, omega = -12 rad/s, alpha = 0 memberi a_C = +36,0 j m/s^2. Latihan: jika a_O = +2,0 i m/s^2, berapa komponen a_C? (kunci: a_Cx = 0, a_Cy = +36,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deformasi ban.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan menyamakan diam sesaat dengan nol percepatan. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis a_C = 0 hanya karena v_C = 0 pada titik kontak tanah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Verifikasi Mandiri Hasil Percepatan Planar</h3></summary>
  <p><strong>Catatan:</strong> Membangun audit cepat sebelum hasil percepatan diserahkan ke analisis gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi hasil percepatan melalui pembalikan titik acuan.</p>
  <h4>Poin bahasan</h4><p>Uji satuan; uji kuadrat omega; uji simetri titik acuan A dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 5 langkah: satuan, tanda CCW, nilai omega, pemisahan i-j, uji balik A-B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang dari B ke A; besar |a_A/B| harus sama persis dengan |a_B/A|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan omega dari 6 ke 12 rad/s melipatgandakan suku normal dari 18 ke 72 m/s^2. Latihan: hitung |a_B/A| dari kasus 7A (kunci: sqrt(18^2 + 5^2) = 18,68 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Menutup topik satu benda kaku.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke kerangka berputar Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kerangka Acuan Berputar dan Percepatan Coriolis</h2></summary>
<p><strong>Catatan:</strong> Menganalisis gerak titik yang meluncur pada batang berputar menggunakan lima suku percepatan lengkap termasuk percepatan Coriolis 2 omega x v_rel.</p>
  <details>
  <summary><h3>A. Kapan Wajib Memakai Kerangka Acuan Berputar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua titik pada satu benda kaku dari satu titik yang meluncur di atas benda berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme pin-in-slot dan lengan teleskopik sebagai kasus Coriolis.</p>
  <h4>Poin bahasan</h4><p>Syarat aktif Coriolis: v_rel != 0 dan omega != 0 secara bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>xyz = kerangka lokal ikut berputar bersama batang; XYZ = kerangka diam global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah jarak |r_B/A| berubah terhadap waktu; bila berubah dan batang berputar, wajib gunakan kerangka berputar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok meluncur keluar di alur batang berputar memiliki v_rel != 0 sehingga Coriolis muncul. Latihan: apakah batang tetap panjang butuh Coriolis? (kunci: tidak, v_rel = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika kuasi-statik.</p>
  <h4>Keterkaitan</h4><p>Peralihan dari Bab 7 ke mekanisme luncur-putar. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Kecepatan pada Kerangka Acuan Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan kecepatan absolut untuk pin yang bergerak sepanjang alur berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_B = v_A + Omega x r_B/A + (v_B/A)_xyz.</p>
  <h4>Poin bahasan</h4><p>Superposisi kecepatan titik berimpit dan kecepatan luncur lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Omega = kecepatan sudut kerangka (rad/s); (v_B/A)_xyz = kecepatan relatif terhadap alur (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi titik berimpit B', hitung kecepatannya, lalu tambahkan v_rel sejajar sumbu alur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Omega = +4 k, r = 0,50 i, v_rel = +1,5 i memberi v_B = 1,5 i + 2,0 j m/s (|v_B| = 2,50 m/s). Latihan: hitung v_B jika v_rel = -1,5 i (kunci: -1,5 i + 2,0 j m/s).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk gerak bidang datar 2D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat suku Coriolis pada Subbab 8C. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Lima Suku Percepatan Lengkap dan Percepatan Coriolis</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan seluruh komponen percepatan dalam kerangka berputar tanpa melewatkan satu suku pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelima suku percepatan termasuk 2 Omega x v_rel.</p>
  <h4>Poin bahasan</h4><p>a_A; alpha x r; -Omega^2 r; 2 Omega x v_rel; (a_B/A)_xyz.</p>
  <h4>Definisi &amp; notasi</h4><p>a_cor = 2 * Omega x v_rel (m/s^2), selalu tegak lurus v_rel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kelima suku berurutan dalam komponen i dan j agar tidak ada suku tertinggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Omega = +5 k rad/s, v_rel = +2,0 i m/s memberi a_cor = +20,0 j m/s^2. Latihan: bila v_rel = -2,0 i m/s, tentukan a_cor (kunci: -20,0 j m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya Coriolis atmosferik.</p>
  <h4>Keterkaitan</h4><p>Inti Bab 8; dasar mekanisme pembalik cepat. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali 2 pada suku percepatan Coriolis.</p>
  </details>
  <details>
  <summary><h3>D. Arah Fisik Percepatan Coriolis Menggunakan Aturan Tangan Kanan</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan arah defleksi samping pin terhadap dinding alur batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dinding alur yang menerima gaya reaksi Coriolis.</p>
  <h4>Poin bahasan</h4><p>Arah a_cor berupa v_rel diputar 90 derajat searah putaran Omega.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Omega CCW, putar v_rel 90 derajat CCW; jika CW, putar 90 derajat CW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sisi dinding alur yang menekan pin agar tetap mengikuti putaran alur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan CCW dan pin meluncur +X memberi a_cor ke +Y (dinding bawah mendorong pin). Latihan: lengan CW dan pin meluncur +Y memberi arah a_cor ke mana? (kunci: +X).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bidang datar XY.</p>
  <h4>Keterkaitan</h4><p>Membantu deteksi keausan alur di lapangan. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Alur Lengkung Berputar: Gabungan Normal Lokal dan Coriolis</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan suku v_rel^2 / rho saat alur berbentuk busur lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah (a_B/A)_xyz menjadi komponen tangensial alur dan normal kelengkungan.</p>
  <h4>Poin bahasan</h4><p>(a_B/A)_xyz = a_rel,t u_t + (v_rel^2 / rho) u_n.</p>
  <h4>Definisi &amp; notasi</h4><p>rho = jari-jari kelengkungan alur (m) yang ikut berputar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah suku ke-5 menjadi laju perubahan v_rel dan suku sentripetal lokal v_rel^2 / rho.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alur rho = 0,40 m, v_rel = 2,0 m/s menambah suku normal lokal 10,0 m/s^2. Latihan: hitung untuk v_rel = 1,0 m/s dan rho = 0,25 m (kunci: 4,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu alur busur sederhana.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis cam-slot dasar. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Terpadu: Lengan Ayun dengan Pin Penggeser</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kecepatan dan percepatan lengkap sistem pin-slot dua langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan seluruh prosedur Bab 8 secara utuh.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian kecepatan untuk v_rel dan Omega, lalu percepatan lima suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem dua persamaan dua variabel (X dan Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan kecepatan lebih dulu karena v_rel dan Omega masuk langsung ke percepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin +1,5 i m/s pada r = 0,30 j m memberi Omega = -5,0 k rad/s; saat v_rel = 0, a_cor = 0 dan a_n = -7,5 j m/s^2. Latihan: bila v_rel = +0,8 j m/s saat sama, hitung besar a_cor (kunci: 8,0 m/s^2 ke kanan).</p>
  <h4>Batas Cakupan</h4><p>Analisis slider-crank mesin diserahkan ke Buku 49.</p>
  <h4>Keterkaitan</h4><p>Menutup kinematika vektor sebelum topologi Bab 9. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pasangan Kinematik dan Klasifikasi Reuleaux</h2></summary>
<p><strong>Catatan:</strong> Mengenal enam lower pair, higher pair, penutupan bentuk vs gaya, serta simbol skema standar.</p>
  <details>
  <summary><h3>A. Lower Pair versus Higher Pair Berdasarkan Jenis Kontak</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi dasar sendi menurut luas kontak elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kontak permukaan dari kontak garis atau titik untuk analisis mobilitas.</p>
  <h4>Poin bahasan</h4><p>Enam lower pair Reuleaux: R, P, H (1 DOF); C (2 DOF); S, F (3 DOF).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak bidang = lower pair; kontak garis atau titik = higher pair.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa geometri kontak fisik aktual pada bantalan, slider, cam, dan gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: engsel pintu adalah R (1 DOF); cam-roller adalah higher pair (2 DOF). Latihan: klasifikasikan mur-baut dan bantalan bola (kunci: mur-baut = helical lower pair; bola = higher pair).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan Hertzian (Buku 38-40).</p>
  <h4>Keterkaitan</h4><p>Prasyarat rumus Kutzbach Bab 11. Sumber: Reuleaux (1875) &amp; Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Penutupan Bentuk (Form-Closed) versus Penutupan Gaya (Force-Closed)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme penjagaan kontak antar elemen sendi selama beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penutupan sesuai risiko beban kejut dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Form-closed: ditahan geometri; force-closed: ditahan pegas atau gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan bentuk mengunci fisik; penutupan gaya bergantung pada gaya luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah sambungan tetap tersambung jika pegas dilepas; periksa risiko bounce.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin silindris adalah form-closed; follower cam berpegas adalah force-closed. Latihan: massa 0,5 kg mengalami percepatan lepas -40 m/s^2, gaya pegas minimum? (kunci: > 20,0 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pegas heliks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri sendi ke keandalan. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Orde Sambungan (Joint Order) pada Simpul Banyak Batang</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan sambungan biner ekuivalen pada pin majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung j_eq ketika k batang bertemu di satu pin agar Kutzbach akurat.</p>
  <h4>Poin bahasan</h4><p>Sambungan orde k setara dengan k - 1 sambungan biner.</p>
  <h4>Definisi &amp; notasi</h4><p>j_eq = k - 1 untuk pin penyatu k batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan (k - 1) dari seluruh pin mekanisme sebelum memasukkan ke rumus M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin penyatu 3 batang dihitung j = 2. Latihan: total j dari 2 pin biner dan 2 pin terner? (kunci: 6).</p>
  <h4>Batas Cakupan</h4><p>Hanya topologi ideal tanpa celah.</p>
  <h4>Keterkaitan</h4><p>Menghindari galat utama Bab 11. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pin penyatu 3 batang sebagai 1 sambungan saja.</p>
  </details>
  <details>
  <summary><h3>D. Simbolisasi Diagram Kinematik Planar</h3></summary>
  <p><strong>Catatan:</strong> Konversi gambar CAD padat menjadi kerangka batang dan sendi bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar diagram kinematik standar dari mesin nyata.</p>
  <h4>Poin bahasan</h4><p>Ground berarsir; engsel tetap O_2, O_4; batang L_2, L_3; sendi A, B.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kinematik adalah jarak pusat-ke-pusat pin, bukan panjang luar logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi ground, beri nomor batang, tandai sendi, lalu ukur jarak pusat pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja pres kaki dua disederhanakan menjadi 6 garis batang dan 7 engsel R. Latihan: panjang kinematik batang dengan jarak pin 250 mm dan panjang luar 310 mm? (kunci: 250 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi ISO 128.</p>
  <h4>Keterkaitan</h4><p>Alat wajib sebelum Buku 48-49. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Celah Radial (Clearance) ISO 286 terhadap Ketelitian Gerak</h3></summary>
  <p><strong>Catatan:</strong> Taksiran backlash kinematik dari toleransi suaian lubang-poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung simpangan posisi akibat kelonggaran pin-lubang standar ISO 286.</p>
  <h4>Poin bahasan</h4><p>Celah diametral maksimum = D_max - d_min; akumulasi seri n sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>c_d,max = batas atas lubang dikurangi batas bawah poros (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n sendi seri, akumulasi celah terburuk mendekati jumlah celah diametral tiap sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 20 mm H7/g6 memberi celah diametral maksimum 0,041 mm. Latihan: akumulasi terburuk 4 sendi seri? (kunci: 0,164 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelumasan bushing (Buku 71-73).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori ke manufaktur. Sumber: ISO 286-1:2010 &amp; Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rantai Kinematik, Mekanisme, dan Struktur</h2></summary>
<p><strong>Catatan:</strong> Membedakan struktur kaku, mekanisme terkendali, dan rantai bebas gerak.</p>
  <details>
  <summary><h3>A. Hierarki Elemen: Link, Rantai Kinematik, Mekanisme, dan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Urutan definisi baku mekanika mesin menurut Reuleaux.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keempat istilah dasar dan tipe node batang.</p>
  <h4>Poin bahasan</h4><p>Link -> kinematic chain -> mechanism -> machine; biner/terner/kuaterner.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah node engsel menentukan jenis link (2 = biner, 3 = terner, 4 = kuaterner).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah satu link dikunci ke ground dan apakah daya signifikan diteruskan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka sepeda diam = struktur; wiper kaca = mekanisme; pompa torak = mesin. Latihan: beda link terner dan kuaterner? (kunci: 3 vs 4 node engsel).</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung nilai DOF (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Kosakata baku Bab 11-12. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Terbuka versus Rantai Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kebutuhan aktuator dan kekakuan mekanisme terbuka dan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah loop independen L pada diagram kinematik.</p>
  <h4>Poin bahasan</h4><p>Terbuka: L = 0; tertutup: L >= 1.</p>
  <h4>Definisi &amp; notasi</h4><p>L = j - n + 1 (rumus Euler graf planar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah batang n dan sendi biner ekuivalen j, lalu evaluasi L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6-batang 7-sendi memiliki L = 2 loop. Latihan: jumlah loop 8-batang 10-sendi? (kunci: L = 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika invers robot 6-DOF.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan topologi dengan kontrol. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Uji Biner: Struktur (M <= 0), Mekanisme (M = 1), Multi-DOF (M >= 2)</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi fisik nilai derajat kebebasan rancangan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah penggerak independen yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>M = 0 kaku; M < 0 tak tentu statis; M = 1 satu input; M >= 2 butuh M motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat kebebasan M = jumlah koordinat independen untuk mengunci posisi seluruh mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jumlah aktuator sama tepat dengan M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka segitiga (n=3, j=3) memberi M = 0. Latihan: berapa motor untuk 5-batang 5-sendi? (kunci: 2 motor).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian geometris dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Dasar klasifikasi Bab 11. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Inversi Kinematik: Mengganti Ground pada Rantai yang Sama</h3></summary>
  <p><strong>Catatan:</strong> Cara rantai n batang menghasilkan beberapa mekanisme berbeda fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi prinsip inversi kinematik umum.</p>
  <h4>Poin bahasan</h4><p>Maksimum n inversi sebelum penyederhanaan simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi kinematik diperoleh dengan mengganti batang mana yang difungsikan sebagai rangka diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci tiap batang ke ground secara bergantian dan amati gerak relatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rantai 4-bar berbeda panjang memberi 4 inversi potensial. Latihan: berapa inversi rantai 4-bar umum? (kunci: 4).</p>
  <h4>Batas Cakupan</h4><p>Detail inversi 4-bar di Buku 48 dan slider-crank di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 48 dan 49. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Sintesis Bilangan: Batang Minimum untuk M = 1</h3></summary>
  <p><strong>Catatan:</strong> Alasan matematis mengapa linkage pin tertutup minimum memiliki 4 batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pasangan (n, j) valid bagi mekanisme planar 1-DOF.</p>
  <h4>Poin bahasan</h4><p>Syarat 2j = 3n - 4 sehingga n wajib genap (4, 6, 8, ...).</p>
  <h4>Definisi &amp; notasi</h4><p>n = jumlah link, j = jumlah sendi pin biner ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi n genap ke persamaan Kutzbach planar untuk memperoleh j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n=4 -> j=4; n=6 -> j=7. Latihan: hitung j untuk n=8, M=1? (kunci: j = 10).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis dimensi Freudenstein.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 11. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Derajat Kebebasan dan Kriteria Grubler-Kutzbach</h2></summary>
<p><strong>Catatan:</strong> Menghitung mobilitas planar dan spasial menggunakan persamaan Kutzbach.</p>
  <details>
  <summary><h3>A. Kriteria Kutzbach Planar untuk Lower dan Higher Pair</h3></summary>
  <p><strong>Catatan:</strong> Rumus umum mobilitas bidang datar campuran engsel, slider, dan cam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung M = 3(n - 1) - 2 j_1 - j_2 secara sistematis.</p>
  <h4>Poin bahasan</h4><p>n = total batang termasuk ground; j_1 = 1 DOF; j_2 = 2 DOF.</p>
  <h4>Definisi &amp; notasi</h4><p>M = derajat kebebasan planar; ground tetap dihitung sebagai 1 link.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah ground, j_1 (termasuk orde pin), dan j_2, lalu hitung M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cam-roller (n=3, j_1=2, j_2=1) memberi M = 1. Latihan: 5-batang, 5 R, 1 cam-roller? (kunci: M = 1).</p>
  <h4>Batas Cakupan</h4><p>Anomali geometris dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Alat topologi fundamental. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Mobilitas Mekanisme dengan Slider dan Alur</h3></summary>
  <p><strong>Catatan:</strong> Aturan memperlakukan blok penggeser dan jalur luncur secara benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari salah hitung slider menyatu dengan ground.</p>
  <h4>Poin bahasan</h4><p>Slider kaku = 1 link terpisah; kontak lurus = 1 sendi P (j_1).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kontak prismatik P mengekang 2 DOF planar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar ulang slider sebagai link terpisah bila ragu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: engkol-peluncur sederhana (n=4, 3R+1P) memberi M = 1. Latihan: jika 1 slider diganti rol (j_1=3, j_2=1)? (kunci: M = 2).</p>
  <h4>Batas Cakupan</h4><p>Analisis gerak slider-crank ada di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat pada mekanisme pintu dan pompa. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengurangi Derajat Kebebasan Semu (Idle DOF) pada Rol</h3></summary>
  <p><strong>Catatan:</strong> Penanganan rotasi bebas rol terhadap porosnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung M_eff dengan mengurangkan idle DOF (h).</p>
  <h4>Poin bahasan</h4><p>Rotasi rol murni tidak memengaruhi posisi output mekanisme.</p>
  <h4>Definisi &amp; notasi</h4><p>M_eff = M - h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi elemen simetris berputar bebas terhadap porosnya lalu kurangkan h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: follower cam beroda rol (n=4, j_1=3, j_2=1) memberi M=2, M_eff = 2 - 1 = 1. Latihan: bila 2 rol bebas ditambahkan? (kunci: h = 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gesekan bantalan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih rumus vs kenyataan. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Kutzbach Spasial (3D) untuk Perbandingan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Persamaan mobilitas untuk sambungan bola, silindris, dan ruang 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan mobilitas mekanisme tiga dimensi sederhana.</p>
  <h4>Poin bahasan</h4><p>Benda bebas 3D memiliki 6 DOF; j_1 = R/P/H, j_2 = C, j_3 = S/F.</p>
  <h4>Definisi &amp; notasi</h4><p>M = 6(n - 1) - 5 j_1 - 4 j_2 - 3 j_3 - 2 j_4 - j_5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah tipe sendi spasial dan kurangkan DOF terkekangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme RSSR (n=4, 2R+2S) memberi M = 2 (1 idle spin batang SS). Latihan: M efektif tanpa spin SS? (kunci: M_eff = 1).</p>
  <h4>Batas Cakupan</h4><p>Fokus buku tetap pada mekanisme planar 2D.</p>
  <h4>Keterkaitan</h4><p>Perspektif batas rumus planar. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Grubler untuk Mekanisme Pin Murni</h3></summary>
  <p><strong>Catatan:</strong> Bentuk ringkas Kutzbach untuk pengecekan cepat linkage murni M = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan linkage pin murni secara instan.</p>
  <h4>Poin bahasan</h4><p>Syarat j_2 = 0 dan M = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>3n - 2j - 4 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan n dan j ekuivalen; hasil 0 menandakan M = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6-batang Stephenson (n=6, j=7) memberi 0. Latihan: uji n=6, j=8 (kunci: -2, tak tentu statis).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah jika semua sendi 1-DOF.</p>
  <h4>Keterkaitan</h4><p>Versi cepat Subbab 11A. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus Penghitungan Mobilitas pada Tang Vise-Grip</h3></summary>
  <p><strong>Catatan:</strong> Latihan memetakan perkakas bengkel nyata ke diagram kinematik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kaidah Bab 9-11 pada benda sehari-hari.</p>
  <h4>Poin bahasan</h4><p>Rahang tetap = ground; rahang gerak, tuas, taut = link.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem jepit empat batang saat sekrup penyetel terkunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci sekrup penyetel saat menghitung DOF jepit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan sekrup terkunci, tang Vise-Grip adalah 4-bar linkage (M = 1). Latihan: bila sekrup ikut diputar bebas? (kunci: M = 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis kinematika, bukan gaya jepit.</p>
  <h4>Keterkaitan</h4><p>Validasi teori pada alat nyata. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengecualian Mobilitas dan Kekangan Redundan</h2></summary>
<p><strong>Catatan:</strong> Mengenali kondisi geometris ketika rumus Kutzbach memberi jawaban keliru.</p>
  <details>
  <summary><h3>A. Mekanisme Paralelogram Ganda (Overconstrained Linkage)</h3></summary>
  <p><strong>Catatan:</strong> Paradoks klasik batang sejajar sama panjang pada roda lokomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa linkage paralel 5-batang tetap bergerak walau Kutzbach M = 0.</p>
  <h4>Poin bahasan</h4><p>Dimensi batang sejajar menciptakan 1 kekangan redundan.</p>
  <h4>Definisi &amp; notasi</h4><p>M_aktual = M_Kutzbach + jumlah kekangan redundan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah terdapat dua atau lebih batang sejajar sama panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paralelogram ganda (n=5, j_1=6) memberi M_Kutzbach = 0 tetapi M_aktual = 1. Latihan: risiko deviasi panjang 0,5 mm? (kunci: macet atau tegangan tekuk tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan tak tentu statis.</p>
  <h4>Keterkaitan</h4><p>Mencegah ketergantungan buta pada rumus. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Tiga Engsel Segaris dan Efek Toggle</h3></summary>
  <p><strong>Catatan:</strong> Penguncian gerak sesaat akibat posisi segaris engsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi posisi titik mati (dead center / toggle).</p>
  <h4>Poin bahasan</h4><p>Sudut antar batang tepat 0 atau 180 derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi toggle saat L_2 + L_3 = L_1 + L_4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah jarak antar pin sama persis dengan jumlah panjang dua batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4-bar dengan L_2 + L_3 = L_1 + L_4 terkunci sesaat di garis lurus. Latihan: manfaat toggle pada klem cepat? (kunci: gaya jepit besar dari gaya tangan kecil).</p>
  <h4>Batas Cakupan</h4><p>Detail sudut transmisi 4-bar ada di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Kaitan geometri dengan keselamatan klem. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Manufaktur pada Mekanisme Kekangan Berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Alasan insinyur menghindari redundansi pada produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan toleransi permesinan dengan macetnya sendi.</p>
  <h4>Poin bahasan</h4><p>Deviasi panjang delta_L vs kelonggaran celah c_r.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengikatan mekanis (binding) terjadi bila delta_L > c_r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang agar M_Kutzbach = M_aktual bila tidak ada alasan khusus kekuatan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deviasi 0,2 mm dengan celah pin 0,04 mm memicu binding. Latihan: satu cara mengatasi binding pada roda lokomotif? (kunci: perbesar celah bushing atau hapus link redundan).</p>
  <h4>Batas Cakupan</h4><p>Analisis dasar DFM.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk produksi massal. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Menguji Mobilitas Aktual Menggunakan Sketsa CAD 2D</h3></summary>
  <p><strong>Catatan:</strong> Validasi numerik-visual mobilitas dengan konstrain sketsa CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi hitungan tangan terhadap software CAD.</p>
  <h4>Poin bahasan</h4><p>Status under-defined, fully-defined, dan over-defined.</p>
  <h4>Definisi &amp; notasi</h4><p>Over-defined pada sketsa menandakan kekangan redundan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun segmen garis ber-pin dan seret satu batang untuk melihat kebebasan gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: link paralel ke-3 yang ditandai over-defined membuktikan redundansi. Latihan: jika 4-bar di CAD menyisakan 1 DOF bebas, apakah cocok? (kunci: cocok, M = 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tutorial CAD spesifik.</p>
  <h4>Keterkaitan</h4><p>Validasi modern di meja desain. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Praktis Saat Rumus Kutzbach Gagal</h3></summary>
  <p><strong>Catatan:</strong> Checklist cepat membedakan struktur asli dari paradoks mobilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ambiguitas mobilitas secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Uji simetri, kesejajaran panjang sama, gerak sesaat, dan uji CAD.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist empat langkah verifikasi topologi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari pasangan batang sejajar sama panjang bila M <= 0 namun mesin tetap bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jajar genjang dengan batang ke-3 sejajar selalu redundan. Latihan: M_Kutzbach = 0 tetapi bebas berputar di CAD karena dua sisi sejajar, berapa redundannya? (kunci: minimal 1).</p>
  <h4>Batas Cakupan</h4><p>Menutup topik topologi dan mobilitas.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 13-18. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kinematika Kontak Gelinding dan Geser Langsung</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kondisi tanpa selip dan laju geser relatif pada dua benda yang bersentuhan langsung.</p>
  <details>
  <summary><h3>A. Syarat Kontak Tanpa Memisahkan (Normal Velocity Equality)</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan komponen kecepatan tegak lurus bidang singgung kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan menerapkan v_P2 dot n = v_P3 dot n pada kontak langsung.</p>
  <h4>Poin bahasan</h4><p>n = normal bersama; t = garis singgung bersama titik kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>v_P2,n = v_P3,n agar tidak saling menembus atau terlepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan kecepatan kedua titik berimpit P2 dan P3 ke arah n dan t lalu samakan komponen n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P2 pada cam bergerak 0,40 m/s arah normal sehingga P3 pada follower wajib 0,40 m/s. Latihan: bila v_P3,n > v_P2,n, apa yang terjadi? (kunci: follower terlepas dari permukaan cam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kekakuan kontak Hertzian.</p>
  <h4>Keterkaitan</h4><p>Dasar pemahaman higher pair. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Geser Relatif (Sliding Velocity) di Titik Kontak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan laju geser relatif sebagai indikator panas dan keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_slip = (v_P3 - v_P2) dot t di titik kontak.</p>
  <h4>Poin bahasan</h4><p>v_slip = kecepatan geser relatif (m/s); nol saat rolling murni.</p>
  <h4>Definisi &amp; notasi</h4><p>v_slip = v_P3,t - v_P2,t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan komponen tangensial P2 dari P3 sepanjang bidang singgung kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: v_P2,t = 1,20 m/s dan v_P3,t = 0,85 m/s memberi v_slip = -0,35 m/s. Latihan: berapa v_slip pada roda menggelinding murni? (kunci: 0 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung laju aus Archard (Buku 71-73).</p>
  <h4>Keterkaitan</h4><p>Parameter penting pencegahan aus dini. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Gelinding Murni (Pure Rolling) antar Dua Silinder</h3></summary>
  <p><strong>Catatan:</strong> Rasio putaran tanpa selip pada rol gesek eksternal dan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan omega_2/omega_3 = -r_3/r_2 untuk kontak luar.</p>
  <h4>Poin bahasan</h4><p>Kontak luar berlawanan arah; kontak dalam searah.</p>
  <h4>Definisi &amp; notasi</h4><p>v_P2 = v_P3; jarak pusat luar C = r_2 + r_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah tanpa slip; terapkan tanda berlawanan untuk kontak eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder luar r_2 = 50 mm (+300 rpm) dan r_3 = 150 mm memberi omega_3 = -100 rpm. Latihan: bila kontak internal (r_3 = 150 mm, C = 100 mm)? (kunci: +100 rpm searah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas koefisien traksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan kontak higher pair. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Tekan (Pressure Angle) pada Kontak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Dampak sudut dorong terhadap efisiensi transmisi dan gaya samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut tekan phi serta komponen gaya efektif vs samping.</p>
  <h4>Poin bahasan</h4><p>phi = sudut antara normal kontak n dan arah gerak follower.</p>
  <h4>Definisi &amp; notasi</h4><p>F_eff = F_n cos(phi); F_samping = F_n sin(phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga phi ideal kecil (umumnya <= 30 derajat pada cam translasi) agar tidak macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F_n = 100 N dengan phi = 30 derajat memberi F_eff = 86,6 N dan F_samping = 50,0 N. Latihan: gaya samping jika phi = 60 derajat? (kunci: 86,6 N, tidak efisien).</p>
  <h4>Batas Cakupan</h4><p>Detail sintesis profil cam di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kinematika dengan efisiensi. Sumber: Norton (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Rasio Kecepatan Kontak Langsung versus Taut Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan tepat antara transmisi rasio tetap dan transmisi berpola berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemilihan tepat antara transmisi rasio tetap dan transmisi berpola berhenti.</p>
  <h4>Poin bahasan</h4><p>Menilai kapan memakai roda gigi/cam versus linkage.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tetap vs fungsi sudut input; kemampuan dwell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan gigi/sabuk untuk rasio konstan; cam/linkage untuk gerak berhenti-jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi luar menjaga rasio -1:3 sepanjang 360 derajat, sedangkan cam memberi dwell presisi. Latihan: satu risiko utama cam force-closed pada rpm tinggi? (kunci: bounce bila pegas kurang kuat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya produksi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku ini. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Gerak Relatif Dua Benda Terpisah pada Mesin</h2></summary>
<p><strong>Catatan:</strong> Menganalisis jarak terdekat, kecepatan pendekatan, dan waktu temu dua komponen yang bergerak bebas.</p>
  <details>
  <summary><h3>A. Persamaan Kecepatan dan Percepatan Relatif Dua Partikel Independen</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan tegas antara benda terpisah dan titik pada satu benda kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_B/A = v_B - v_A dan a_B/A = a_B - a_A secara vektor.</p>
  <h4>Poin bahasan</h4><p>Indeks B/A selalu berarti kondisi B dilihat dari A.</p>
  <h4>Definisi &amp; notasi</h4><p>v_B/A = (v_Bx - v_Ax) i + (v_By - v_Ay) j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan komponen vektor A dari B pada masing-masing sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = 2,0 i m/s dan B = 1,0 i + 1,5 j m/s memberi v_B/A = -1,0 i + 1,5 j m/s (1,80 m/s). Latihan: hitung v_A/B (kunci: +1,0 i - 1,5 j m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rotasi kerangka acuan (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Mencegah pencampuran rumus benda kaku vs bebas. Sumber: Hibbeler (2022), ed. ke-15, Bab 12.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Jarak Terdekat (Minimum Clearance) Selama Siklus</h3></summary>
  <p><strong>Catatan:</strong> Minimasi jarak antara dua komponen untuk pencegahan tabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari waktu kritis t* saat d(t) mencapai minimum.</p>
  <h4>Poin bahasan</h4><p>D(t) = dx(t)^2 + dy(t)^2; syarat minimum dD/dt = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>d_min = sqrt(D(t*)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun r_B/A(t), kuadratkan, turunkan terhadap t, samakan nol, substitusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dx_0 = 0,20 m, dy_0 = 0,10 m, v_rel = (-0,40; 0) m/s mencapai d_min = 0,10 m pada t* = 0,50 s. Latihan: jika dy_0 = 0,04 m dan kedua kepala berjari-jari 0,03 m, apakah bertabrakan? (kunci: ya, celah negatif -0,02 m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi lintasan planar 2D.</p>
  <h4>Keterkaitan</h4><p>Aplikasi keselamatan mekanis langsung. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Sinkronisasi dan Penangkapan Objek Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan waktu temu gripper terhadap benda kerja di atas konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan r_gripper(t) = r_objek(t).</p>
  <h4>Poin bahasan</h4><p>t_temu = selang waktu saat x_G = x_O dan y_G = y_O serentak.</p>
  <h4>Definisi &amp; notasi</h4><p>t_temu = (x_O0 - x_G0) / (v_Gx - v_Ox).</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan posisi kedua sumbu lalu uji batas kecepatan aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objek X = 0,50 t, gripper X = -0,20 + 0,90 t bertemu pada t = 0,50 s di X = 0,25 m. Latihan: jika v_Gx = 1,30 m/s, berapa t_temu? (kunci: 0,25 s di X = 0,125 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logika PLC atau sensor kamera.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk mesin pengemasan. Sumber: Norton (2020), ed. ke-6, Bab 1.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Pendekatan Relatif pada Sistem Pengaman dan Buffer</h3></summary>
  <p><strong>Catatan:</strong> Taksiran laju impak awal untuk pemilihan peredam kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan relatif sejajar sumbu tumbukan.</p>
  <h4>Poin bahasan</h4><p>v_impak = |(v_B - v_A) dot u_kontak|.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan hanya komponen normal bidang kontak tumbukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih kecepatan dua kereta searah maupun berlawanan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kereta 1,8 m/s dan -1,2 m/s berlawanan arah memberi v_impak = 3,0 m/s. Latihan: bila keduanya searah 1,8 m/s dan 1,2 m/s? (kunci: 0,6 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koefisien restitusi tumbukan.</p>
  <h4>Keterkaitan</h4><p>Masukan desain damper. Sumber: Hibbeler (2022), ed. ke-15, Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Envelope Sapuan untuk Pencegahan Tabrakan</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa ruang bebas 360 derajat sepanjang siklus mekanisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh permukaan luar komponen bebas interferensi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tiap 15 derajat; tambahkan setengah lebar daging batang ke sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah aktual = jarak sumbu - 0,5*(w_1 + w_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bukan hanya garis sumbu pin, melainkan juga baut menonjol dan sisi luar batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua batang selebar 30 mm berjarak sumbu 25 mm saling bertumpuk 5 mm. Latihan: jarak sumbu minimum agar tersisa celah aman 5 mm? (kunci: 35 mm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri 2D.</p>
  <h4>Keterkaitan</h4><p>Wajib sebelum fabrikasi prototipe. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pendahuluan Gerak Harmonik dan Mekanisme Scotch Yoke</h2></summary>
<p><strong>Catatan:</strong> Memodelkan mekanisme scotch yoke sebagai penghasil gerak harmonik murni dari rotasi konstan.</p>
  <details>
  <summary><h3>A. Geometri dan Persamaan Posisi Scotch Yoke</h3></summary>
  <p><strong>Catatan:</strong> Hubungan sudut engkol dengan simpangan lurus sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi x(theta) dan langkah total S = 2 r.</p>
  <h4>Poin bahasan</h4><p>x = r cos(theta); S = 2 r.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan diukur dari titik tengah langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi jari-jari engkol r dan sudut putar theta ke fungsi kosinus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,08 m memberi S = 0,16 m; pada theta = 60 derajat, x = 0,04 m. Latihan: posisi x pada 180 derajat? (kunci: -0,08 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gaya atau aus alur.</p>
  <h4>Keterkaitan</h4><p>Kontras terhadap slider-crank di Buku 49. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan dan Percepatan Sinusoidal Murni</h3></summary>
  <p><strong>Catatan:</strong> Penurunan v = -r omega sin(theta) dan a = -r omega^2 cos(theta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai puncak kecepatan dan percepatan pada omega konstan.</p>
  <h4>Poin bahasan</h4><p>v_max = r omega; a_max = r omega^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak v terjadi di tengah langkah; puncak a di kedua titik mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah rpm ke rad/s lalu hitung kedua amplitudo harmonik sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,08 m, n = 300 rpm (omega = 31,42 rad/s) memberi v_max = 2,51 m/s dan a_max = 78,96 m/s^2. Latihan: sudut saat |v| puncak? (kunci: 90 dan 270 derajat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas getaran paksa (Buku 25-35).</p>
  <h4>Keterkaitan</h4><p>Contoh diferensiasi kinematik periodik. Sumber: Norton (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Hentakan (Jerk) pada Mekanisme Scotch Yoke</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kehalusan kerja melalui turunan ketiga posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan j = +r omega^3 sin(theta) dan nilai puncaknya.</p>
  <h4>Poin bahasan</h4><p>j_max = r omega^3 (m/s^3).</p>
  <h4>Definisi &amp; notasi</h4><p>Jerk bersifat kontinu tanpa lonjakan diskrit pada scotch yoke.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pertumbuhan kubik j_max terhadap kecepatan putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada r = 0,08 m dan omega = 31,42 rad/s, j_max = 2.480,5 m/s^3. Latihan: bila rpm digandakan, berapa kali lipat j_max naik? (kunci: 8 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk omega konstan.</p>
  <h4>Keterkaitan</h4><p>Penting untuk mesin kecepatan tinggi. Sumber: Norton (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Relatif Pin di dalam Alur Scotch Yoke</h3></summary>
  <p><strong>Catatan:</strong> Laju geser naik-turun pin yang menentukan keausan slot vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_slot = r omega cos(theta).</p>
  <h4>Poin bahasan</h4><p>Maksimum di titik mati kiri dan kanan; nol di tengah langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>v_slot = dy/dt dari koordinat vertikal pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai v_slot terhadap batas kecepatan geser material bushing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,08 m, omega = 31,42 rad/s memberi v_slot puncak 2,51 m/s di 0 dan 180 derajat. Latihan: berapa v_slot di 90 derajat? (kunci: 0 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung daya gesek.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Subbab 13B. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Scotch Yoke versus Slider-Crank</h3></summary>
  <p><strong>Catatan:</strong> Kriteria pemilihan mekanisme harmonik murni vs harmonik majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan simetri percepatan TMA/TMB dan keausan kontak.</p>
  <h4>Poin bahasan</h4><p>Scotch yoke: sinus murni; slider-crank: ada suku harmonik ke-2 r/L.</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan geser pin-alur lebih tinggi daripada bantalan putar batang penghubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih scotch yoke hanya bila gerak harmonik murni mutlak dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja uji getaran sinus memilih scotch yoke untuk bebas harmonik ke-2. Latihan: satu kelemahan utama scotch yoke? (kunci: keausan tinggi kontak geser pin-alur).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap slider-crank ada di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan Buku 47 dan 49. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>F. Grafik Fase Posisi, Kecepatan, dan Percepatan Satu Siklus</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan pergeseran fase 90 derajat dan 180 derajat pada siklus 360 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan grafik ter-normalisasi x, v, dan a terhadap sudut engkol.</p>
  <h4>Poin bahasan</h4><p>Fase v bergeser 90 derajat dari x; fase a berlawanan 180 derajat dari x.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi sumbu dengan membagi masing-masing oleh amplitudo maksimumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ketiga kurva dalam satu rentang 0-360 derajat untuk melihat titik nol dan puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat x = +r, v = 0 dan a = -r omega^2. Latihan: saat v positif maksimum, berapakah x dan a? (kunci: keduanya nol).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk gerak harmonik sederhana.</p>
  <h4>Keterkaitan</h4><p>Melatih pembacaan diagram gerak. Sumber: Meriam, Kraige, &amp; Bolton (2018), ed. ke-9, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Penutupan Loop (Loop-Closure) Dasar</h2></summary>
<p><strong>Catatan:</strong> Menyusun metode analitik vektor tertutup sama dengan nol sebagai dasar analisis komputer.</p>
  <details>
  <summary><h3>A. Aturan Penulisan Persamaan Loop Tertutup R_2 + R_3 - R_4 - R_1 = 0</h3></summary>
  <p><strong>Catatan:</strong> Konversi diagram kinematik tertutup menjadi persamaan aljabar vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tanda positif/negatif vektor mengelilingi loop.</p>
  <h4>Poin bahasan</h4><p>Positif searah lintasan, negatif berlawanan arah lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah vektor satu loop tertutup selalu sama dengan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari tumpuan tetap, kelilingi seluruh batang hingga kembali ke titik awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loop R_2 + R_3 - R_4 - R_1 = 0 menghasilkan 2 persamaan skalar X dan Y. Latihan: maksimum variabel tak diketahui dari 1 loop planar? (kunci: 2 variabel).</p>
  <h4>Batas Cakupan</h4><p>Solusi tertutup 4-bar ada di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Alat analitik utama seri lanjut. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Memisahkan Persamaan Kompleks ke Bagian Riil dan Imajiner</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi komponen X (kosinus) dan Y (sinus) dari bentuk Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dua persamaan skalar siap hitung dari bentuk r e^(j_im theta).</p>
  <h4>Poin bahasan</h4><p>Riil = cos(theta); Imajiner = sin(theta).</p>
  <h4>Definisi &amp; notasi</h4><p>R_k = r_k cos(theta_k) + j_im r_k sin(theta_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan seluruh suku tanpa j_im ke persamaan X dan suku dengan j_im ke persamaan Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r_2 = 0,1 m (90 derajat) dan r_3 = 0,2 m memberi sin(theta_3) = -0,5. Latihan: nilai theta_3 yang memenuhi? (kunci: -30 derajat atau 210 derajat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Newton-Raphson multivariabel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B ke Bab 17. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Turunan Pertama Persamaan Loop untuk Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh sistem persamaan linear kecepatan dari turunan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan r e^(j_im theta) terhadap waktu t.</p>
  <h4>Poin bahasan</h4><p>dR/dt = (r_dot + j_im r omega) e^(j_im theta).</p>
  <h4>Definisi &amp; notasi</h4><p>r_dot = 0 untuk batang tetap; theta_dot = 0 untuk ground.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan tiap suku loop lalu pisahkan bagian riil dan imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r_2 = 0,1 m, omega_2 = 10 rad/s di 0 derajat memberi 1,0 j_im m/s. Latihan: bila r_dot = 0,5 m/s saat sama? (kunci: 0,5 + 1,0 j_im m/s).</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian penuh 4-bar di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat linear persamaan kecepatan. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Turunan Kedua Persamaan Loop untuk Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kecepatan untuk mendapatkan percepatan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi suku normal, tangensial, dan Coriolis langsung dari turunan.</p>
  <h4>Poin bahasan</h4><p>d^2R/dt^2 = (r_ddot - r omega^2 + j_im(r alpha + 2 r_dot omega)) e^(j_im theta).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku 2 r_dot omega muncul otomatis tanpa perlu dihafal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pada r_dot = r_ddot = 0 untuk batang panjang tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 0,2 m, omega = 5 rad/s, r_ddot = 0 memberi bagian riil lokal -5,0 m/s^2. Latihan: kemana arah bagian riil negatif tersebut? (kunci: menuju pangkal batang).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penurunan umum.</p>
  <h4>Keterkaitan</h4><p>Pembuktian terpadu Bab 7 dan Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Menyelesaikan Sistem Linear 2x2 Menggunakan Aturan Cramer</h3></summary>
  <p><strong>Catatan:</strong> Solusi langsung dua variabel kecepatan atau percepatan tanpa eliminasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung x dan y dari determinan matriks 2x2 dan membaca singularitas.</p>
  <h4>Poin bahasan</h4><p>det(A) = a_1 b_2 - a_2 b_1; bila det(A) = 0 terjadi singularitas.</p>
  <h4>Definisi &amp; notasi</h4><p>x = (c_1 b_2 - c_2 b_1)/det; y = (a_1 c_2 - a_2 c_1)/det.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun koefisien ke matriks A lalu evaluasi determinannya terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + y = 7 dan x - y = 2 memberi det = -3, x = 3, y = 1. Latihan: makna fisik det(A) = 0? (kunci: posisi singular/toggle terkunci).</p>
  <h4>Batas Cakupan</h4><p>Hanya matriks 2x2 satu loop.</p>
  <h4>Keterkaitan</h4><p>Siap diterapkan di Bab 17. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Implementasi Kinematika dengan Spreadsheet dan Python</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persamaan vektor menjadi tabel hitungan 360 derajat yang mudah diaudit.</p>
  <details>
  <summary><h3>A. Merancang Kolom Tabel Kinematika 0 sampai 360 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Struktur lembar kerja rapi bebas kesalahan konversi radian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel input sudut hingga percepatan total satu siklus penuh.</p>
  <h4>Poin bahasan</h4><p>Kolom theta_deg, theta_rad, x, y, v_x, v_y, |v|, a_x, a_y, |a|.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan referensi sel absolut ($B$1) untuk panjang batang dan rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan langkah sudut 10 derajat (37 baris) atau 5 derajat (73 baris).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: langkah 10 derajat dari 0 hingga 360 menghasilkan 37 baris data. Latihan: jumlah baris untuk langkah 5 derajat? (kunci: 73 baris).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas makro VBA.</p>
  <h4>Keterkaitan</h4><p>Alat verifikasi seluruh buku. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Fungsi Kinematika Vektor Planar dalam Python (NumPy)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi ringkas perkalian silang dan vektor loop dalam kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi perhitungan satu siklus penuh secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4><p>Fungsi np.cross, np.hypot, np.deg2rad, dan np.arctan2.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu konversi derajat ke radian sebelum memanggil fungsi trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji satu titik sudut tangan terlebih dahulu sebelum menjalankan loop 360 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: np.cross([0,0,6.0], [0.5,0,0]) menghasilkan [0., 3., 0.]. Latihan: fungsi aman untuk kuadran sudut lengkap? (kunci: np.arctan2(y, x)).</p>
  <h4>Batas Cakupan</h4><p>Sebatas skrip perhitungan pendek.</p>
  <h4>Keterkaitan</h4><p>Mempermudah audit angka. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Numerik Turunan Analitik dengan Beda Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menangkap salah tanda atau salah faktor 2 secara otomatis lewat komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus analitik dengan turunan beda pusat dt = 1e-5 s.</p>
  <h4>Poin bahasan</h4><p>v_num = (r(t + dt) - r(t - dt)) / (2 dt).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif < 1e-4 menandakan rumus turunan akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji beda hingga pada minimal 3 sudut engkol berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: scotch yoke r = 0,08 m, omega = 10 rad/s di 90 derajat memberi -0,8000 m/s. Latihan: jika v_num = +0,80 sedangkan analitik = -0,80? (kunci: ada salah tanda negatif).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti pemahaman fisis.</p>
  <h4>Keterkaitan</h4><p>Jaminan mutu hitungan kinematik. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Titik Ekstrem Puncak Kecepatan dan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Mencari sudut engkol kritis tempat beban inersia maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fungsi MAX/MIN dan INDEX/MATCH pada tabel siklus.</p>
  <h4>Poin bahasan</h4><p>Nilai puncak absolut |v|_max dan |a|_max beserta sudut terjadinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung juga rasio puncak terhadap rata-rata untuk menilai kejut mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Soroti baris puncak agar mudah diserahkan ke tim tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada scotch yoke puncak |a| muncul di 0 dan 180 derajat. Latihan: rumus nilai absolut maksimum satu kolom A? (kunci: MAX(MAX(A), -MIN(A))).</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Siap diserahkan ke tim kinetika. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Grafik Orbit Lintasan dan Kurva Kinematik</h3></summary>
  <p><strong>Catatan:</strong> Memplot kurva lintasan tanpa distorsi aspek rasio sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan grafik x-y skala sama serta kurva v(theta) dan a(theta).</p>
  <h4>Poin bahasan</h4><p>Aspect ratio 1:1 pada plot lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci skala sumbu X dan Y agar lingkaran tidak tampak lonjong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan grafik lintasan dari grafik v dan a terhadap sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbit r = 0,25 m tampak elips jika sumbu X dan Y berbeda skala. Latihan: perintah matplotlib pengunci rasio skala? (kunci: plt.axis('equal') atau ax.set_aspect('equal')).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas animasi 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup komputasi menuju Bab 18. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu dan Transisi Kinematika Lanjut</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh fondasi Buku 47 dalam satu alur audit serta memetakan transisi ke Buku 48 dan Buku 49.</p>
  <details>
  <summary><h3>A. Audit Kinematika Lengkap Lengan Pemindah Industri Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Satu contoh ujung-ke-ujung dari gambar skematik sampai percepatan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan seluruh tahap Kutzbach, posisi, kecepatan, dan percepatan.</p>
  <h4>Poin bahasan</h4><p>Skema -> Kutzbach -> posisi -> omega/v -> alpha/a.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat asumsi benda kaku dan tanda positif CCW sejak awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan perhitungan dari ground menuju ujung lengan keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan L = 0,50 m berputar 0 ke 90 derajat dalam 0,50 s (alpha konstan = 12,57 rad/s^2) memberi v puncak 3,14 m/s dan a_n puncak 19,74 m/s^2. Latihan: |a_ujung| tepat saat 90 derajat? (kunci: sqrt(6,28^2 + 19,74^2) = 20,71 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya aspek kinematik tanpa tegangan lentur.</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir Bab 1-17. Sumber: Norton (2020), ed. ke-6, Bab 1-7.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Keselamatan Kecepatan Tepi dan Percepatan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan angka kinematika terhadap batas operasional katalog komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan desain sebelum masuk ke tahap fabrikasi.</p>
  <h4>Poin bahasan</h4><p>Kecepatan tepi aman puli besi cor (~30 m/s) dan satuan percepatan g = 9,81 m/s^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi a ke g untuk perbandingan cepat batas ketahanan sensor/bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kecepatan tepi dan percepatan puncak terhadap lembar data pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: a_n = 4.263,7 m/s^2 setara 434,6 g sehingga rotor wajib diseimbangkan dinamis. Latihan: konversikan 196,2 m/s^2 ke satuan g (kunci: 20,0 g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelelahan material atau getaran kritis.</p>
  <h4>Keterkaitan</h4><p>Menutup loop keselamatan rekayasa. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Kesalahan Kinematika Paling Mahal di Industri</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman enam jebakan utama satuan, tanda silang, dan mobilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah galat fatal sebelum beralih ke mekanisme majemuk.</p>
  <h4>Poin bahasan</h4><p>rpm vs rad/s; arctan vs atan2; tanda -omega^2 r; faktor 2 Coriolis; a_C != 0; orde pin terner.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist enam butir sebelum menyetujui lembar hitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kembali satu per satu setiap kali pindah tahap hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melupakan faktor 2 Coriolis memangkas percepatan alur 50%. Latihan: penyebab salah kuadran 180 derajat? (kunci: memakai arctan(y/x) alih-alih atan2(y, x)).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pencegahan lintas seluruh bab.</p>
  <h4>Keterkaitan</h4><p>Penjaga mutu sepanjang karier teknik mesin. Sumber: Hibbeler (2022), ed. ke-15, Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Peta Transisi ke Buku 48: Mekanisme Empat Batang dan Instant Center</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan topik baru yang dibuka setelah fondasi Buku 47 dikuasai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan loop Buku 47 ke analisis empat batang penuh.</p>
  <h4>Poin bahasan</h4><p>Hukum Grashof; sudut transmisi; teorema Kennedy; velocity polygon.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 47 memberi alat dasar; Buku 48 menerapkan khusus pada 4-bar dan instant center.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk Buku 48 setiap kali mekanisme berupa rantai empat batang tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4-bar memakai loop Bab 16 ditambah syarat Grashof S + L <= P + Q di Buku 48. Latihan: buku rujukan untuk pusat kecepatan sesaat tiga batang? (kunci: Buku 48).</p>
  <h4>Batas Cakupan</h4><p>Batas tegas mencegah overlap antar-buku.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi ke Blueprint Buku 48.md. Sumber: Norton (2020), ed. ke-6, Bab 3 &amp; 6.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi ke Buku 49: Mekanisme Slider-Crank dan Mesin Torak</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan transisi dari gerak relatif umum ke kinematika torak dan engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami posisi Buku 49 terhadap fondasi gerak bidang umum Buku 47.</p>
  <h4>Poin bahasan</h4><p>Slider-crank inline/offset; rasio batang-engkol n = L/r; harmonik kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 49 mengkhususkan pada slider-crank dan seluruh inversinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk Buku 49 untuk pompa, kompresor, dan mesin pembakaran dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suku harmonik ke-2 r omega^2 (r/L) cos(2 theta) dibahas mendalam di Buku 49. Latihan: dampak rasio L/r makin kecil pada percepatan torak? (kunci: puncak makin besar dan makin asimetris).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Buku 47.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi ke Blueprint Buku 49.md. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2-4.</p>
  </details>
</details>
