<h1>Bolak-Balik yang Seimbang: Balancing Mesin Resiprokal dan Multi-Silinder</h1>

<h2>Daftar Bab Buku 55</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin | <strong>Buku:</strong> 55</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas gaya inersia translasi dan momen goyang tak seimbang pada mekanisme slider-crank; pemisahan harmonik primer (1x) dan sekunder (2x); model dinamika ekuivalen dua massa batang penghubung; penyeimbangan parsial satu silinder (faktor c); metode direct dan reverse crank; syarat keseimbangan mesin multi-silinder inline (2, 3, 4, 5, dan 6 silinder) dan urutan penyalaan; poros penyeimbang Lanchester 2x RPM; mesin radial; serta penggabungan penyeimbangan massa berputar dan translasi di lapangan. Buku ini secara tegas <strong>tidak</strong> membahas penyeimbangan rotor murni ISO 21940-11 (milik Buku 54), tidak membahas penyeimbangan lengkap engine V-type dan W-type secara detail (milik rumpun Motor Bakar dan Pembakaran), dan tidak membahas analisis vibrasi mesin multi-silinder mendalam (milik rumpun Getaran Mekanik).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. (Bab 12 &amp; 13).</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2016). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. (Bab 14 &amp; 15).</li>
<li>Beer, F. P., Johnston, E. R., Cornwell, P. J., Self, B. P., &amp; Sanghi, S. (2020). <em>Vector Mechanics for Engineers: Dynamics</em> (ed. ke-12, SI Units). McGraw-Hill. (Bab 16).</li>
</ul>


<details>
<summary><h2>Bab 1: Dasar Gaya Inersia pada Mekanisme Slider-Crank</h2></summary>
<p><strong>Catatan:</strong> Membangun model kinematik torak, rasio batang penghubung, serta perbedaan gaya berputar dan bolak-balik.</p>
  <details>
  <summary><h3>A. Pengertian Balancing Mesin Resiprokal vs. Rotor Murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa massa bolak-balik tidak dapat diseimbangkan penuh oleh satu bobot berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat gaya inersia translasi torak dari gaya sentrifugal rotor murni.</p>
  <h4>Poin bahasan</h4><p>Arah tetap gaya bolak-balik vs arah berputar; kemunculan harmonik sekunder 2x RPM.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya bolak-balik F_rec bekerja sepanjang garis langkah silinder; gaya berputar F_rot selalu radial terhadap poros engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pisahkan komponen berputar murni (ujung engkol) dan bolak-balik murni (torak). Langkah 2: seimbangkan bagian berputar penuh. Langkah 3: analisis bagian bolak-balik per harmonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor listrik hanya memiliki F_rot sehingga dapat diseimbangkan sempurna, sedangkan mesin torak 1 silinder menyisakan gaya bolak-balik F_1 dan F_2. Latihan: mengapa satu bobot penyeimbang di engkol tidak pernah cukup untuk 1 silinder (kunci: ia memunculkan gaya tegak lurus sumbu silinder).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur balancing rotor murni ISO 21940-11 (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Membuka rangkaian balancing mesin resiprokal. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira massa bolak-balik torak dapat diseimbangkan 100% hanya dengan menambah bobot penyeimbang di pipi engkol.</p>
  </details>
  <details>
  <summary><h3>B. Kinematika Posisi, Kecepatan, dan Percepatan Torak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan deret harmonik gerak torak slider-crank segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi x, kecepatan v, dan percepatan a torak memakai pendekatan rasio batang penghubung lambda = l/r.</p>
  <h4>Poin bahasan</h4><p>Jari-jari engkol r, panjang batang hubung l, rasio lambda = l/r (umumnya 3,0-4,5), sudut engkol theta = omega t.</p>
  <h4>Definisi &amp; notasi</h4><p>x = r [1 - cos theta + (1/(2 lambda)) sin^2 theta]; v = r omega [sin theta + sin(2 theta)/(2 lambda)]; a = r omega^2 [cos theta + cos(2 theta)/lambda].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung rasio lambda = l/r. Langkah 2: tentukan kecepatan sudut omega (rad/s). Langkah 3: evaluasi suku primer cos(theta) dan sekunder cos(2 theta)/lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r = 45 mm, l = 150 mm (lambda = 3,33) di n = 3.000 rpm (omega = 314,2 rad/s), percepatan puncak di TMA (0 deg) adalah 5.774 m/s^2. Latihan: hitung percepatan di TMB (180 deg) (kunci: -3.109 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pendekatan orde dua yang sangat akurat untuk lambda >= 3.</p>
  <h4>Keterkaitan</h4><p>Dasar kinematik seluruh bab Buku 55. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rpm langsung di rumus percepatan tanpa mengubahnya ke rad/s.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Harmonik Primer (1x) dan Sekunder (2x)</h3></summary>
  <p><strong>Catatan:</strong> Memecah gaya inersia torak menjadi komponen frekuensi dasar dan dua kali putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya inersia primer F_1 dan sekunder F_2 beserta rasio keduanya.</p>
  <h4>Poin bahasan</h4><p>Faktor 1/lambda antara amplitudo sekunder dan primer; dominansi F_2 pada batang penghubung pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = m_rec r omega^2 cos theta; F_2 = (m_rec r omega^2 / lambda) cos(2 theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung amplitudo primer F_1,maks = m_rec r omega^2. Langkah 2: bagi dengan lambda untuk F_2,maks. Langkah 3: jumlahkan sesuai sudut engkol theta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan m_rec = 0,767 kg, r = 0,045 m, l = 0,150 m, n = 3.000 rpm, F_1,maks = 3.405 N dan F_2,maks = 1.022 N; total di TMA = 4.427 N dan di TMB = -2.384 N. Latihan: hitung rasio F_2,maks/F_1,maks bila lambda = 4,0 (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Harmonik orde empat dan seterusnya sangat kecil sehingga diabaikan dalam perhitungan dasar.</p>
  <h4>Keterkaitan</h4><p>Rumus inti seluruh analisis multi-silinder. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada cos(180 deg) sehingga gagal melihat gaya total di TMB lebih kecil daripada di TMA.</p>
  </details>
  <details>
  <summary><h3>D. Model Dinamika Ekuivalen Dua Massa Batang Penghubung</h3></summary>
  <p><strong>Catatan:</strong> Mengganti batang penghubung bermassa kontinu dengan dua massa titik di pena engkol dan pena torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi massa batang penghubung m_rod menjadi bagian berputar m_A dan bagian bolak-balik m_B.</p>
  <h4>Poin bahasan</h4><p>Tiga syarat ekuivalensi: jumlah massa, pusat massa, dan momen inersia; pendekatan praktis dua massa tanpa momen koreksi.</p>
  <h4>Definisi &amp; notasi</h4><p>m_B = m_rod * (l_A / l); m_A = m_rod * (l_B / l), di mana l_A adalah jarak pusat massa ke pena engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: timbang massa total m_rod dan tentukan lokasi pusat massa G. Langkah 2: bagi menjadi m_A (di pena engkol) dan m_B (di pena torak). Langkah 3: gabungkan m_B ke m_p untuk memperoleh m_rec.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang hubung 0,80 kg dengan pusat massa pada 1/3 panjang dari pena engkol memberi m_A = 0,533 kg dan m_B = 0,267 kg; bila torak 0,50 kg maka m_rec = 0,767 kg. Latihan: jika pusat massa tepat di tengah (l_A = l_B), tentukan m_A dan m_B (kunci: 0,40 kg masing-masing).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan statik-massa; koreksi kopel inersia T_c dibahas konseptual di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Standar industri dalam perhitungan balancing mesin torak. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh massa batang penghubung ke m_rec sehingga gaya bolak-balik terhitung jauh lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Gaya Goyang (Shaking Force) dan Momen Goyang (Shaking Moment)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gaya inersia internal berpindah menjadi getaran di dudukan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan resultan gaya goyang terhadap dudukan dan momen goyang akibat lengan jarak antar-silinder.</p>
  <h4>Poin bahasan</h4><p>Jumlah gaya primer/sekunder; jumlah momen primer/sekunder terhadap bidang acuan z = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>F_s = sum F_i; M_s = sum (F_i * z_i) terhadap bidang acuan tengah atau silinder 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis gaya tiap silinder terhadap sudut engkol global theta. Langkah 2: jumlahkan gaya untuk F_s. Langkah 3: kalikan dengan lengan aksial z_i dan jumlahkan untuk M_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 2 silinder segaris 180 deg meniadakan gaya primer F_1, tetapi karena kedua silinder terpisah jarak d muncul momen goyang primer M_1 = F_1 d. Latihan: apakah resultan gaya nol selalu menjamin mesin bebas getaran (kunci: tidak, jika momen goyang tak nol).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis getaran rangka dan peredam karet (milik rumpun Getaran Mekanik).</p>
  <h4>Keterkaitan</h4><p>Jembatan dari satu silinder ke multi-silinder. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin bebas gaya goyang otomatis bebas momen goyang.</p>
  </details>
  <details>
  <summary><h3>F. Peta Urutan Belajar dan Batas Cakupan Buku</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan navigasi 18 bab balancing mesin resiprokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur belajar dari 1 silinder hingga inline multi-silinder, radial, dan poros Lanchester.</p>
  <h4>Poin bahasan</h4><p>Tiga blok: dasar 1 silinder (Bab 1-5), multi-silinder inline & firing order (Bab 6-11), radial, kasus khusus & soal (Bab 12-18).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi baku: F_1 (primer), F_2 (sekunder), M_1 (momen primer), M_2 (momen sekunder), lambda = l/r, c (fraksi penyeimbang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kuasai model satu silinder dan partial balancing. Langkah 2: terapkan diagram fasa engkol pada inline 2-6 silinder. Langkah 3: pelajari metode direct-reverse crank.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4 silinder inline memakai urutan nyala 1-3-4-2 untuk meniadakan gaya dan momen primer sekaligus menyisakan gaya sekunder 4 F_2. Latihan: sebutkan batas cakupan yang tidak dibahas di buku ini (kunci: detail V-type/W-type di Motor Bakar dan vibrasi dalam di Getaran Mekanik).</p>
  <h4>Batas Cakupan</h4><p>Peta belajar buku.</p>
  <h4>Keterkaitan</h4><p>Membuka keseluruhan materi Buku 55. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghafal konfigurasi multi-silinder tanpa memahami vektor primer/sekunder tiap silinder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Koreksi Dinamis Batang Penghubung dan Massa Rotasi</h2></summary>
<p><strong>Catatan:</strong> Menyempurnakan pembagian massa batang penghubung dengan tinjauan momen inersia.</p>
  <details>
  <summary><h3>A. Syarat Ekuivalensi Dinamik Tiga Persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dua massa titik benar-benar setara dengan benda kaku kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan tiga syarat ekuivalensi: massa total, pusat massa, dan momen inersia.</p>
  <h4>Poin bahasan</h4><p>m_A + m_B = m_rod; m_A l_A = m_B l_B; m_A l_A^2 + m_B l_B^2 = I_G.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat jarak ekuivalen: l_A * l_B = k_G^2, dengan k_G jari-jari girasi terhadap pusat massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur m_rod, l_A, dan momen inersia I_G (uji ayunan pendulum). Langkah 2: periksa apakah l_A * l_B sama dengan I_G / m_rod. Langkah 3: bila tidak sama, catat kopel koreksi T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang 0,80 kg dengan I_G = 0,0040 kg.m^2 memiliki k_G^2 = 0,0050 m^2; bila l_A = 0,05 m dan l_B = 0,10 m maka l_A l_B = 0,0050 m^2 tepat setara. Latihan: apa makna jika l_A l_B lebih kecil dari k_G^2 (kunci: perlu kopel koreksi kecil T_c).</p>
  <h4>Batas Cakupan</h4><p>Untuk perancangan awal, pembagian dua titik tetap standar industri.</p>
  <h4>Keterkaitan</h4><p>Landasan teoretis model batang penghubung. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13; Beer, Johnston, Cornwell, Self, &amp; Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat ketiga sehingga tidak sadar adanya sisa kopel inersia kecil pada kecepatan sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Praktis m_A dan m_B dengan Dua Timbangan</h3></summary>
  <p><strong>Catatan:</strong> Metode bengkel cepat tanpa menghitung CAD rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung m_A dan m_B langsung dari hasil penimbangan ujung besar dan ujung kecil batang penghubung.</p>
  <h4>Poin bahasan</h4><p>Penyangga pisau mendatar di kedua lubang pena; pembacaan dua timbangan presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>m_A = bacaan ujung besar (big end); m_B = bacaan ujung kecil (small end); m_A + m_B = m_rod.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gantung ujung kecil mendatar di atas timbangan 1 dan ujung besar di timbangan 2. Langkah 2: pastikan sumbu batang benar-benar horizontal. Langkah 3: catat langsung kedua massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan ujung besar 530 g dan ujung kecil 270 g memberi m_rod = 800 g dengan m_A = 0,53 kg dan m_B = 0,27 kg. Latihan: mengapa kedua lubang pena wajib berada pada ketinggian sama saat ditimbang (kunci: agar garis kerja berat tegak lurus timbangan dan rasio lengan tepat).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pengukuran massa statik ujung batang.</p>
  <h4>Keterkaitan</h4><p>Teknik bengkel balap dan overhaul mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menimbang ujung batang dalam posisi miring sehingga pembagian m_A dan m_B meleset.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Momen Inersia dan Kopel Residu T_c</h3></summary>
  <p><strong>Catatan:</strong> Mengukur galat kecil akibat selisih k_G^2 terhadap l_A l_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar kopel koreksi T_c = (I_G - I_eq) alpha_3 bila presisi tinggi diperlukan.</p>
  <h4>Poin bahasan</h4><p>I_eq = m_rod l_A l_B; percepatan sudut batang alpha_3.</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = m_rod (k_G^2 - l_A l_B) alpha_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung I_eq = m_rod l_A l_B. Langkah 2: kurangkan dari I_G aktual. Langkah 3: kalikan dengan percepatan sudut maksimum batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika I_G = 0,0042 dan I_eq = 0,0040 kg.m^2 pada alpha_3 = 5.000 rad/s^2, kopel koreksi hanya 1,0 N.m. Latihan: apakah T_c bernilai nol jika model tepat setara secara dinamik (kunci: ya, karena I_G = I_eq).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis torsi gas lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa kopel koreksi bertindak murni sebagai torsi osilasi, bukan gaya translasi.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Massa Berputar Murni Ujung Besar</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan seluruh komponen gaya sentrifugal pena engkol dan big end.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa penyeimbang engkol untuk m_rot total (m_crank + m_A).</p>
  <h4>Poin bahasan</h4><p>m_rot = m_pin + m_web_eq + m_A; penempatan 180 deg berlawanan pena engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw,rot * r_cw = m_rot * r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jumlahkan massa pena engkol, bagian tak simetris pipi engkol, dan m_A. Langkah 2: pilih jari-jari penyeimbang r_cw. Langkah 3: hitung m_cw,rot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika m_rot = 0,90 kg di r = 45 mm dan r_cw = 60 mm, dibutuhkan massa penyeimbang 0,675 kg di sisi lawan. Latihan: apakah keseimbangan m_rot berlaku sempurna di segala arah (kunci: ya, karena murni gaya berputar).</p>
  <h4>Batas Cakupan</h4><p>Mencakup satu bidang pipi engkol; dua pipi dibagi merata 50/50.</p>
  <h4>Keterkaitan</h4><p>Langkah wajib sebelum menambahkan penyeimbang parsial. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur bobot penyeimbang rotasi murni dengan bobot parsial bolak-balik saat menghitung ulang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Bobweight untuk Balancing Poros Engkol di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bobot uji (bobweight) yang dipasang pada jurnal pena engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total massa bobweight per jurnal dengan faktor penyeimbang c (umumnya 0,50).</p>
  <h4>Poin bahasan</h4><p>Komponen bobweight = 100% m_rot + 50% m_rec (untuk inline tunggal/standar).</p>
  <h4>Definisi &amp; notasi</h4><p>m_bob = m_A + m_bearing_shell + c * (m_p + m_pin_p + m_ring + m_B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: timbang semua massa berputar dan bolak-balik satu silinder. Langkah 2: tetapkan faktor c = 0,50 (atau sesuai pabrikan). Langkah 3: rakit bobweight pada pena sebelum diputar di mesin balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: m_A = 0,53 kg, bantalan = 0,07 kg, m_rec = 0,77 kg, c = 0,50 menghasilkan m_bob = 0,53 + 0,07 + 0,385 = 0,985 kg. Latihan: mengapa bobweight tidak dipasang saat menyeimbangkan poros engkol inline 4 silinder simetris (kunci: gaya primer silinder saling meniadakan pada poros).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mesin V-8 90 deg detail (milik rumpun Motor Bakar).</p>
  <h4>Keterkaitan</h4><p>Praktik standar industri perbengkelan mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang 100% massa bolak-balik ke bobweight sehingga memicu getaran lateral besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Partial Balancing Mesin Satu Silinder</h2></summary>
<p><strong>Catatan:</strong> Meminimalkan gaya goyang puncak dengan memindahkan sebagian getaran dari arah sumbu silinder ke arah tegak lurus.</p>
  <details>
  <summary><h3>A. Prinsip Penyeimbangan Parsial Primer dengan Faktor c</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi antara gaya vertikal dan gaya horizontal pada mesin satu silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan komponen gaya tak seimbang sejajar dan tegak lurus sumbu silinder sebagai fungsi fraksi c.</p>
  <h4>Poin bahasan</h4><p>Fraksi c antara 0 dan 1; gaya sepanjang sumbu silinder (1-c) F_1; gaya tegak lurus c F_1.</p>
  <h4>Definisi &amp; notasi</h4><p>F_sumbu = (1 - c) m_rec r omega^2 cos theta; F_tegak = c m_rec r omega^2 sin theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih faktor c (lazimnya 0,50 hingga 0,67). Langkah 2: hitung gaya sisa maksimum di sumbu silinder. Langkah 3: hitung gaya baru yang muncul di arah tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada F_1,maks = 3.405 N dengan c = 0,50, gaya sisa sepanjang sumbu turun menjadi 1.703 N dan muncul gaya tegak lurus 1.703 N. Latihan: apa nilai gaya maksimum di kedua arah jika c = 1,0 (kunci: 0 N sejajar silinder, namun 3.405 N tegak lurus).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyeimbangkan komponen primer; sekunder tetap utuh.</p>
  <h4>Keterkaitan</h4><p>Konsep klasik mesin satu silinder. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan c mendekati 1,0 membuat mesin makin halus di semua arah.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Nilai Optimal c = 0,5 untuk Resultan Minimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa 50% adalah kompromi isotropik terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan magnitudo gaya tak seimbang maksimum terhadap sudut engkol.</p>
  <h4>Poin bahasan</h4><p>Ujung vektor gaya membentuk elips dengan sumbu (1-c) dan c; lingkaran sempurna saat c = 0,5.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk c = 0,5: |F_res| = 0,5 F_1,maks konstan sepanjang putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung panjang vektor sqrt([(1-c)cos]^2 + [c sin]^2). Langkah 2: minimum dari max(1-c, c) tercapai pada c = 0,5. Langkah 3: sesuaikan bila dudukan lebih kaku di satu arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila c = 0,5, magnitudo gaya konstan 1.703 N (turun 50% dari puncak awal). Latihan: kapan desainer memilih c = 0,65 alih-alih 0,50 (kunci: saat dudukan mesin jauh lebih kaku secara horizontal dibanding vertikal).</p>
  <h4>Batas Cakupan</h4><p>Abaikan gaya sekunder F_2 dalam optimasi primer sederhana ini.</p>
  <h4>Keterkaitan</h4><p>Aturan emas balancing 1 silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih c = 0,5 padahal mesin terpasang di rangka yang sangat lemah pada arah tegak lurus sumbu silinder.</p>
  </details>
  <details>
  <summary><h3>C. Desain Massa Penyeimbang Total di Pipi Engkol</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bagian rotasi murni dan bagian parsial bolak-balik menjadi satu bobot fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa total m_cw pada jari-jari r_cw tertentu untuk faktor c terpilih.</p>
  <h4>Poin bahasan</h4><p>m_cw r_cw = (m_rot + c m_rec) r; dibagi dua pipi engkol kanan dan kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw = [(m_rot + c m_rec) r] / r_cw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung jumlah massa ekuivalen m_rot + c m_rec. Langkah 2: kalikan dengan jari-jari engkol r. Langkah 3: bagi dengan radius pusat massa bobot penyeimbang r_cw.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila m_rot = 0,90 kg, m_rec = 0,767 kg, c = 0,60, r = 45 mm, dan r_cw = 60 mm, dibutuhkan total m_cw = 1,02 kg (0,51 kg per pipi). Latihan: berapa total massa jika diletakkan di r_cw = 45 mm (kunci: 1,36 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ruang bebas bak engkol (crankcase clearance).</p>
  <h4>Keterkaitan</h4><p>Aplikasi desain poros engkol. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua massa penyeimbang ketika diterapkan pada masing-masing pipi engkol simetris.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan terhadap Harmonik Sekunder F_2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bobot engkol biasa tidak menyentuh gaya 2x RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung magnitudo gaya sekunder sisa yang tidak terpengaruh oleh faktor c.</p>
  <h4>Poin bahasan</h4><p>Frekuensi 2 omega tidak dapat dinetralkan oleh bobot berputar omega.</p>
  <h4>Definisi &amp; notasi</h4><p>F_2,sisa = (m_rec r omega^2 / lambda) cos(2 theta), tetap sama untuk segala nilai c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_2,maks. Langkah 2: bandingkan dengan (1-c) F_1,maks. Langkah 3: putuskan apakah perlu poros penyeimbang 2x (Lanchester).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada c = 0,5, gaya sisa primer adalah 1.703 N sedangkan gaya sekunder tetap 1.022 N (60% dari sisa primer). Latihan: bagaimana cara meredam F_2 tanpa poros ekstra (kunci: perpanjang batang hubung agar lambda lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Untuk penghapusan penuh F_2, lihat Bab 11 (Poros Lanchester).</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju balancing harmonik sekunder. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbesar bobot penyeimbang engkol untuk meredam getaran frekuensi 2x RPM.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kasus Kompresor Piston Satu Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan prosedur 1 silinder dalam satu aplikasi industri non-otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh kecepatan kerja dan rasio lambda pada gaya sisa kompresor.</p>
  <h4>Poin bahasan</h4><p>Kompresor udara kecil 1.450 rpm; pemilihan c = 0,50.</p>
  <h4>Definisi &amp; notasi</h4><p>Terapkan rumus Bab 3.A-3.C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan m_rot dan m_rec. Langkah 2: hitung F_1 dan F_2. Langkah 3: rancang bobot penyeimbang dan periksa gaya dudukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 1 silinder 1.450 rpm memiliki gaya jauh lebih rendah (~1/4) dibanding mesin 3.000 rpm bergeometri sama karena faktor omega^2. Latihan: mengapa kompresor industri sering memiliki l/r besar (kunci: menurunkan gaya sekunder dan beban samping dinding silinder).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluktuasi torsi gas (milik Buku 57).</p>
  <h4>Keterkaitan</h4><p>Penutup bagian satu silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kecepatan kerja kompresor saat membandingkan gaya inersia dengan mesin otomotif berputar cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metode Direct dan Reverse Crank</h2></summary>
<p><strong>Catatan:</strong> Memvisualisasikan gaya bolak-balik primer dan sekunder sebagai pasangan vektor berputar berlawanan arah.</p>
  <details>
  <summary><h3>A. Konsep Vektor Direct dan Reverse Crank Primer</h3></summary>
  <p><strong>Catatan:</strong> Mengganti gerak kosinus 1x menjadi dua vektor berputar sama besar berlawanan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah gaya primer m_rec r omega^2 cos(theta) ke dua massa maya 0,5 m_rec.</p>
  <h4>Poin bahasan</h4><p>Direct crank berputar +omega pada sudut +theta; reverse crank berputar -omega pada sudut -theta.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = (0,5 m_rec r omega^2) [cos(theta) + j sin(theta)] + (0,5 m_rec r omega^2) [cos(-theta) + j sin(-theta)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: letakkan massa 0,5 m_rec pada engkol aktual (direct). Langkah 2: letakkan massa cermin 0,5 m_rec pada sudut -theta (reverse). Langkah 3: jumlahkan komponen sepanjang sumbu silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat theta = 90 deg, kedua vektor berputar berlawanan arah tepat saling meniadakan (total nol), sesuai cos(90) = 0. Latihan: berapa resultan di theta = 0 deg (kunci: m_rec r omega^2 penuh sepanjang sumbu silinder).</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna untuk mesin V dan radial (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Alat analisis geometris ampuh. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan hanya vektor direct crank sambil melupakan kontribusi reverse crank.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Vektor Direct dan Reverse Crank Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Memperluas model cermin ke kecepatan putar dua kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan gaya sekunder sebagai dua massa maya pada sudut +2 theta dan -2 theta.</p>
  <h4>Poin bahasan</h4><p>Massa maya sekunder = m_rec / (4 lambda) pada jari-jari r (atau 0,5 m_rec pada r/(4 lambda)) dengan kecepatan +/- 2 omega.</p>
  <h4>Definisi &amp; notasi</h4><p>F_2 = (0,5 m_rec r omega^2 / lambda) cos(2 theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar sumbu engkol acuan untuk tiap silinder. Langkah 2: gandakan sudut menjadi +/- 2 theta. Langkah 3: periksa penutupan poligon vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 4 silinder inline 0-180-180-0, seluruh sudut 2 theta bernilai 0 deg sehingga keempat vektor sekunder saling menguatkan menjadi 4 F_2. Latihan: apa sudut 2 theta untuk engkol 120 deg (kunci: 240 deg).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rasio lambda >= 3.</p>
  <h4>Keterkaitan</h4><p>Dasar analisis multi-silinder radial dan inline. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggandakan sudut engkol saat menggambar poligon gaya sekunder.</p>
  </details>
  <details>
  <summary><h3>C. Uji Keseimbangan Primer dengan Poligon Direct-Reverse</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keseimbangan mesin radial hanya dari simetri poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah jumlah vektor direct dan reverse bernilai nol sekaligus.</p>
  <h4>Poin bahasan</h4><p>Tutupnya poligon vektor primer menandakan sum F_1 = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mesin radial N silinder seragam (N >= 3), semua vektor reverse membentuk poligon beraturan tertutup sehingga bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: plot semua vektor direct pada sudut engkol. Langkah 2: plot semua vektor reverse pada sudut cermin. Langkah 3: jumlahkan secara vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin radial 3 silinder memiliki resultan reverse = 0, namun vektor direct semuanya berimpit membentuk gaya berputar tetap 1,5 m_rec r omega^2 yang dapat diseimbangkan 100% oleh satu bobot putar! Latihan: mengapa radial 3 silinder bisa diseimbangkan primernya penuh (kunci: karena resultan primernya murni berputar konstan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen aksial offset batang hubung master-rod.</p>
  <h4>Keterkaitan</h4><p>Keunggulan metode direct-reverse. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka mesin radial 3 silinder tetap memiliki gaya primer bolak-balik setelah diberi bobot engkol.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Mesin Radial 3 Silinder Secara Penuh (Primer)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung massa penyeimbang engkol tunggal untuk mesin radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan m_cw untuk meniadakan gaya direct resultan 1,5 m_rec r omega^2.</p>
  <h4>Poin bahasan</h4><p>Gaya resultan = (N/2) m_rec r omega^2 berputar searah engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw r_cw = (N/2) m_rec r + sum(m_rot r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung amplitudo gaya primer resultan (N/2) m_rec r omega^2. Langkah 2: tambahkan bagian rotasi murni. Langkah 3: pasang bobot penyeimbang tepat 180 deg di belakang pena engkol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radial 3 silinder (m_rec = 0,6 kg, r = 0,05 m, n = 2.400 rpm) menghasilkan gaya primer berputar murni 2.842 N, seimbang sempurna oleh massa 0,90 kg di r = 0,05 m. Latihan: berapa gaya primer resultan untuk radial 5 silinder bergeometri sama (kunci: 4.737 N).</p>
  <h4>Batas Cakupan</h4><p>Khusus konfigurasi satu bidang engkol.</p>
  <h4>Keterkaitan</h4><p>Aplikasi elegan Subbab 4.C. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor c = 0,5 seperti mesin 1 silinder padahal mesin radial butuh (N/2) m_rec penuh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Keuntungan Metode Direct-Reverse</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kapan metode ini lebih unggul dibanding penjumlahan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara penjumlahan kosinus langsung (inline) dan direct-reverse (V dan radial).</p>
  <h4>Poin bahasan</h4><p>Inline: cukup tabel cos(theta) dan cos(2 theta). Radial/V: direct-reverse jauh lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa baik jumlah direct maupun reverse sebelum menyatakan primer seimbang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek apakah semua silinder satu bidang sejajar (inline). Langkah 2: jika sejajar gunakan tabel aljabar; jika membentuk sudut gunakan direct-reverse.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 3 silinder inline berjarak 120 deg mudah diselesaikan lewat tabel aljabar; radial 3 silinder lebih intuitif lewat vektor putar. Latihan: manakah yang memiliki gaya primer berputar murni (kunci: radial 3 silinder).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan strategi pemodelan.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian teori dasar. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan metode direct-reverse pada mesin inline sederhana padahal tabel kosinus jauh lebih ringkas dan minim galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Syarat Keseimbangan Mesin Multi-Silinder Inline</h2></summary>
<p><strong>Catatan:</strong> Merumuskan empat kriteria matematis keseimbangan translasi pada deret silinder segaris.</p>
  <details>
  <summary><h3>A. Empat Syarat Keseimbangan Inline (Gaya & Momen 1x/2x)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur kuantitatif kinerja keseimbangan mesin multi-silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan keempat persamaan penjumlahan gaya dan momen primer serta sekunder.</p>
  <h4>Poin bahasan</h4><p>F_1 = sum cos(theta_i) = 0; F_2 = sum cos(2 theta_i) = 0; M_1 = sum z_i cos(theta_i) = 0; M_2 = sum z_i cos(2 theta_i) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Dituliskan dalam bentuk kompleks e^(j theta_i) dan e^(j 2 theta_i) untuk pengecekan otomatis dua arah sumbu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: susun jarak aksial z_i setiap silinder dari titik acuan. Langkah 2: tuliskan sudut engkol theta_i. Langkah 3: evaluasi keempat penjumlahan trigonometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4 silinder inline memenuhi F_1 = 0, M_1 = 0, M_2 = 0, tetapi F_2 != 0. Latihan: konfigurasi inline terkecil yang memenuhi keempat syarat sekaligus adalah (kunci: 6 silinder inline).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk massa torak dan jari-jari engkol identik di tiap silinder.</p>
  <h4>Keterkaitan</h4><p>Kerangka evaluasi Bab 6 hingga Bab 10. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan sumbu sinus (y) ketika menyusun syarat nol gaya atau momen pada engkol tidak simetris.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Cermin (Mirror Symmetry) Poros Engkol</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik geometris untuk meniadakan momen goyang secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bidang tengah mesin sebagai acuan z = 0 untuk membuktikan M_1 = 0 atau M_2 = 0.</p>
  <h4>Poin bahasan</h4><p>Pasangan silinder simetris (mis. 1-4 dan 2-3 pada 4 silinder) memiliki z = -a dan +a.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika theta_i = theta_pasangan untuk pasangan di -a dan +a, maka momennya saling meniadakan tepat nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tempatkan titik acuan z = 0 di tengah mesin. Langkah 2: pasangkan silinder terluar dan terdalam. Langkah 3: cek apakah sudut engkolnya sama atau berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 4 silinder flat-plane (0-180-180-0), silinder 1 dan 4 sama sudutnya sehingga momen saling menghapus; silinder 2 dan 3 juga saling menghapus. Latihan: mengapa momen primer 2 silinder 180 deg tidak nol (kunci: karena kedua silinder berlawanan fase 180 deg pada jarak -d/2 dan +d/2 sehingga momennya menjumlah).</p>
  <h4>Batas Cakupan</h4><p>Asumsi jarak antar-silinder seragam.</p>
  <h4>Keterkaitan</h4><p>Aturan praktis desain poros engkol. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih silinder 1 sebagai acuan z = 0 sehingga melewatkan simetri cermin terhadap tengah mesin.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Fasa Engkol dan Urutan Penyalaan (Firing Order)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sudut fisik pena engkol dari sudut siklus 720 derajat mesin empat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun firing order yang meratakan selang pembakaran dan menjaga keseimbangan.</p>
  <h4>Poin bahasan</h4><p>Selang nyala 4-langkah = 720 / N; selang nyala 2-langkah = 360 / N.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap silinder dalam 4-langkah menyala sekali per dua putaran engkol (720 deg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung interval penyalaan 720/N. Langkah 2: tetapkan susunan engkol agar seimbang gaya/momen. Langkah 3: pilih urutan nyala untuk meratakan torsi dan menghindari nyala bersebelahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 4 silinder 4-langkah memiliki selang nyala 180 deg; susunan 0-180-180-0 memungkinkan firing order 1-3-4-2 atau 1-2-4-3. Latihan: berapa selang penyalaan mesin 6 silinder 4-langkah (kunci: 120 deg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika aliran gas masuk/buang manifold.</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh bab multi-silinder. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan urutan penyalaan dengan urutan fisik sudut pena engkol.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Penjumlahan Vektor Primer dan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format kerja sistematis untuk memeriksa mesin N silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel z_i, theta_i, cos/sin theta_i, dan cos/sin 2 theta_i.</p>
  <h4>Poin bahasan</h4><p>Format rapi mencegah galat tanda positif/negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1x = sum cos theta_i; F_1y = sum sin theta_i; M_1x = sum z_i cos theta_i; M_1y = sum z_i sin theta_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: isi baris untuk setiap silinder 1 sampai N. Langkah 2: hitung kolom komponen. Langkah 3: jumlahkan setiap kolom dan periksa nilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 3 silinder (0, 120, 240 deg), sum cos(theta) = 1 - 0,5 - 0,5 = 0 dan sum sin(theta) = 0 + 0,866 - 0,866 = 0. Latihan: hitung sum cos(2 theta) untuk 0, 120, 240 deg (kunci: 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung torsi pembakaran.</p>
  <h4>Keterkaitan</h4><p>Metode baku seluruh pemeriksaan multi-silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa setelah komponen x bernilai nol padahal komponen y tidak nol.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Mesin Inline 2, 3, 4, dan 6 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan peta besar sebelum membedah tiap konfigurasi satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan status F_1, F_2, M_1, dan M_2 di keempat konfigurasi populer.</p>
  <h4>Poin bahasan</h4><p>Ringkasan biner (Seimbang / Tidak) keempat kriteria.</p>
  <h4>Definisi &amp; notasi</h4><p>Inline-2 (180): F1 ok, F2 tak, M1 tak, M2 ok. Inline-3 (120): F1 ok, F2 ok, M1 tak, M2 tak. Inline-4 (flat): F1 ok, F2 tak, M1 ok, M2 ok. Inline-6: semua ok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi jumlah silinder N. Langkah 2: baca status empat syarat. Langkah 3: rencanakan poros penyeimbang untuk syarat yang gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin inline-3 modern sering menambah satu poros penyeimbang 1x RPM untuk meredam momen primer M_1. Latihan: syarat apa saja yang gagal pada inline-4 flat-plane (kunci: hanya gaya sekunder F_2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk konfigurasi standar tanpa poros penyeimbang tambahan.</p>
  <h4>Keterkaitan</h4><p>Referensi cepat Bab 6 sampai Bab 9. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghafal status tabel tanpa memverifikasi sudut pena engkol aktual karena varian cross-plane memiliki hasil berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Mesin Dua Silinder Inline</h2></summary>
<p><strong>Catatan:</strong> Menganalisis dua varian umum mesin dua silinder: engkol 180 derajat dan 360 derajat.</p>
  <details>
  <summary><h3>A. Konfigurasi Engkol 360 Derajat (Kembar Naik-Turun)</h3></summary>
  <p><strong>Catatan:</strong> Kedua torak bergerak serempak ke TMA dan TMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya primer dan sekunder ganda serta momen goyang nol.</p>
  <h4>Poin bahasan</h4><p>Selang nyala merata 360 deg (4-langkah); torsi halus tetapi getaran tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = 2 F_1,maks cos theta; F_2 = 2 F_2,maks cos(2 theta); M_1 = M_2 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pasang kedua sudut engkol 0 deg. Langkah 2: jumlahkan gaya menjadi dua kali 1 silinder. Langkah 3: pastikan momen nol karena simetri cermin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua silinder identik dengan data Bab 1 menghasilkan F_1 = 6.810 N dan F_2 = 2.043 N, sedangkan M_1 = M_2 = 0. Latihan: mengapa konfigurasi 360 deg tetap disukai motor klasik tertentu (kunci: selang nyala merata 360 deg).</p>
  <h4>Batas Cakupan</h4><p>Tanpa poros penyeimbang.</p>
  <h4>Keterkaitan</h4><p>Kasus dasar 2 silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka karena M_1 = 0 maka mesin 360 deg lebih halus daripada 180 deg.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Engkol 180 Derajat (Berlawanan Fase)</h3></summary>
  <p><strong>Catatan:</strong> Satu torak di TMA saat torak lain di TMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peniadan gaya primer, penguatan gaya sekunder, dan munculnya momen goyang primer.</p>
  <h4>Poin bahasan</h4><p>Selang nyala tidak merata (180 deg dan 540 deg); F_1 saling hapus.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = 0; F_2 = 2 F_2,maks cos(2 theta); M_1 = d * F_1,maks cos theta; M_2 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan theta_1 = 0 dan theta_2 = 180 deg. Langkah 2: jumlahkan gaya primer (0) dan sekunder (2 F_2). Langkah 3: hitung momen primer terhadap tengah mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jarak silinder d = 0,12 m dan F_1,maks = 3.405 N, muncul momen goyang primer M_1 = 408,6 N.m. Latihan: berapa momen sekunder M_2 (kunci: 0 N.m karena kedua torak di 2 theta = 0 deg).</p>
  <h4>Batas Cakupan</h4><p>Hanya memperhitungkan gaya inersia translasi.</p>
  <h4>Keterkaitan</h4><p>Pembanding utama terhadap 360 deg. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen goyang M_1 akibat jarak aksial d antar-silinder.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Engkol 270 Derajat (Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Varian modern untuk meminimalkan torsi inersia dan suara mirip V-twin 90 deg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya primer dan sekunder tersisa dari selisih sudut 270 derajat.</p>
  <h4>Poin bahasan</h4><p>Selang nyala 270/450 deg; efek gaya sekunder teredam sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = sqrt(2) F_1,maks; F_2 = 0 (karena cos(2*270) = cos(540) = -1, meniadakan cos(0) = +1!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: evaluasi cos(0) + cos(270) dan sin(0) + sin(270) untuk F_1. Langkah 2: evaluasi 2 theta (0 dan 540 deg) untuk F_2. Langkah 3: hitung momen primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudut 270 deg secara mengejutkan menolkan gaya sekunder F_2 total (0 N). Latihan: hitung rasio amplitudo F_1 mesin 270 deg dibanding 1 silinder (kunci: akar 2 = 1,414).</p>
  <h4>Batas Cakupan</h4><p>Biasanya dilengkapi poros penyeimbang 1x RPM untuk meredam sisa gaya dan momen primer.</p>
  <h4>Keterkaitan</h4><p>Wawasan desain modern sepeda motor. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya 180 deg yang bisa meredam salah satu harmonik.</p>
  </details>
  <details>
  <summary><h3>D. Poros Penyeimbang Tunggal pada Mesin 2 Silinder 180 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menetralkan momen kopel goyang primer M_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi aksial dan besar bobot poros penyeimbang berputar -omega.</p>
  <h4>Poin bahasan</h4><p>Sepasang massa berlawanan fase di kedua ujung poros penyeimbang untuk menciptakan momen lawan -M_1.</p>
  <h4>Definisi &amp; notasi</h4><p>m_b r_b L_b = 0,5 m_rec r d (untuk setengah kopel dengan putaran balik -omega).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung M_1 dari Subbab 6.B. Langkah 2: pilih jarak L_b antar-bobot poros penyeimbang. Langkah 3: hitung m_b r_b agar menetralkan komponen kopel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika L_b = d = 0,12 m, bobot penyeimbang hanya perlu setengah massa m_rec di radius r yang sama dengan bantuan 50% penyeimbang engkol. Latihan: apa akibatnya bila bobot poros penyeimbang dipasang sefase (kunci: menggandakan gaya primer alih-alih menetralkan momen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas roda gigi penggerak poros penyeimbang.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis mesin kembar modern. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memutar poros penyeimbang berlawanan arah putar poros engkol (-omega).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Evaluasi Tiga Konfigurasi 2 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan dan kekurangan 180, 270, dan 360 deg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi paling tepat berdasarkan prioritas getaran vs. selang penyalaan.</p>
  <h4>Poin bahasan</h4><p>180 deg: F1=0, F2=2. 360 deg: F1=2, F2=2, M=0. 270 deg: F2=0, firing unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan matriks 3x5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek ketersediaan ruang untuk poros penyeimbang. Langkah 2: pilih kompromi getaran dan karakter torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 360 deg cocok untuk kompresor udara 2 silinder dengan bobot penyeimbang besar. Latihan: konfigurasi 2 silinder mana yang gaya primernya paling kecil tanpa poros ekstra (kunci: 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Referensi ringkas mesin 2 silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi 2 silinder hanya dari suara knalpot tanpa mempertimbangkan beban momen goyang dan ruang poros penyeimbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mesin Tiga Silinder Inline</h2></summary>
<p><strong>Catatan:</strong> Menganalisis keseimbangan penuh gaya translasi dan munculnya momen goyang pada engkol 120 derajat.</p>
  <details>
  <summary><h3>A. Susunan Engkol 120 Derajat dan Penghapusan F_1, F_2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keajaiban simetri segitiga sama sisi 0-120-240 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara analitik bahwa gaya primer dan sekunder sama-sama bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Selang nyala merata 240 deg (4-langkah); tidak butuh poros Lanchester 2x.</p>
  <h4>Definisi &amp; notasi</h4><p>sum cos(theta_i) = 0, sum sin(theta_i) = 0, sum cos(2 theta_i) = 0, sum sin(2 theta_i) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: isi sudut 0, 120, 240 deg pada tabel. Langkah 2: evaluasi komponen x dan y untuk 1x dan 2x. Langkah 3: konfirmasi keempat penjumlahan bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sudut engkol 30 deg (30, 150, 270 deg), cos 30 + cos 150 + cos 270 = 0,866 - 0,866 + 0 = 0. Latihan: hitung sum sin(2 theta) untuk 0, 120, 240 deg (kunci: 0 + (-0,866) + 0,866 = 0).</p>
  <h4>Batas Cakupan</h4><p>Asumsi ketiga silinder bermassa dan jarak seragam.</p>
  <h4>Keterkaitan</h4><p>Alasan efisiensi tinggi mesin inline-3 modern. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin 3 silinder memiliki gaya sekunder besar seperti mesin 4 silinder.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Momen Goyang Primer (M_1) dan Arahnya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis momen goyang akibat silinder tengah (z = 0) dan ujung (-d, +d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo momen goyang primer M_1 pada mesin 3 silinder inline.</p>
  <h4>Poin bahasan</h4><p>Titik acuan di silinder 2 (z_1 = -d, z_2 = 0, z_3 = +d).</p>
  <h4>Definisi &amp; notasi</h4><p>M_1,maks = sqrt(3) * d * F_1,maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: letakkan acuan di tengah (silinder 2). Langkah 2: kalikan z_i dengan cos(theta_i) dan sin(theta_i). Langkah 3: hitung magnitudo resultan sqrt(M_1x^2 + M_1y^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk d = 0,10 m dan F_1,maks = 3.405 N, amplitudo momen primer M_1 = 589,8 N.m. Latihan: berapa kontribusi silinder 2 terhadap momen di titik acuan tersebut (kunci: 0 N.m karena z_2 = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk momen torsi pembakaran.</p>
  <h4>Keterkaitan</h4><p>Fokus utama balancing inline-3. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor akar 3 saat menghitung amplitudo resultan momen goyang 3 silinder.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Momen Goyang Sekunder (M_2)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa besaran kopel frekuensi 2x RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo M_2 dan membandingkannya dengan M_1.</p>
  <h4>Poin bahasan</h4><p>Sudut ganda 0, 240, 480 (=120) deg menghasilkan pola simetri serupa dengan amplitudo dibagi lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>M_2,maks = sqrt(3) * d * F_2,maks = M_1,maks / lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung M_1,maks. Langkah 2: bagi dengan rasio batang hubung lambda. Langkah 3: evaluasi apakah perlu peredaman tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lambda = 3,33, M_2,maks = 176,9 N.m (30% dari M_1,maks). Latihan: bagaimana arah putar momen M_2 relatif terhadap M_1 (kunci: berlawanan arah, pada kecepatan 2 omega).</p>
  <h4>Batas Cakupan</h4><p>Biasanya diredam melalui dudukan mesin elastis tanpa poros 2x.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profil beban dinamis inline-3. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan M_2 = 0 hanya karena gaya sekunder F_2 = 0.</p>
  </details>
  <details>
  <summary><h3>D. Poros Penyeimbang Tunggal untuk Meredam M_1</h3></summary>
  <p><strong>Catatan:</strong> Menghapus komponen kopel primer dengan satu poros berputar -omega.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan momen lawan yang dibutuhkan pada poros penyeimbang 1x RPM.</p>
  <h4>Poin bahasan</h4><p>Massa tak seimbang 180 deg di kedua ujung poros penyeimbang; meredam 100% momen goyang primer.</p>
  <h4>Definisi &amp; notasi</h4><p>m_b r_b L_b = (sqrt(3)/2) m_rec r d (dengan separuh kopel dikoreksi di pipi engkol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi dua beban kopel M_1 (50% di pipi engkol, 50% di poros penyeimbang). Langkah 2: pilih jarak L_b bobot. Langkah 3: hitung m_b r_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak mobil kota 3 silinder memakai satu poros penyeimbang kecil untuk menghilangkan goyangan maju-mundur (rocking) saat idle. Latihan: mengapa poros penyeimbang tidak perlu berputar 2x RPM pada inline-3 (kunci: karena gangguan dominannya adalah M_1, bukan F_2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain roda gigi heliks senyap.</p>
  <h4>Keterkaitan</h4><p>Aplikasi industri otomotif kompak. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang kedua bobot poros penyeimbang pada sudut 0 deg yang sama alih-alih 180 deg berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Inline-3 vs. Inline-4</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off kesederhanaan, gesekan, dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan inline-3 dengan 1 poros penyeimbang lebih baik dari inline-4.</p>
  <h4>Poin bahasan</h4><p>Gesekan mekanis lebih rendah, panjang blok pendek, getaran M_1 terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; evaluasi kualitatif berbasis data Bab 7 dan 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bandingkan kebutuhan torsi dan ruang mesin. Langkah 2: periksa apakah biaya 1 poros penyeimbang 1x lebih ekonomis dari dua poros Lanchester 2x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kapasitas mesin di bawah 1,2 liter, inline-3 populer karena menghemat gesekan satu silinder penuh. Latihan: sebutkan dua besaran yang nol murni pada inline-3 tanpa poros tambahan (kunci: F_1 dan F_2).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Penghubung ke mesin 4 silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya ruang dan kompleksitas dudukan elastis saat membandingkan getaran inline-3 dan inline-4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mesin Empat Silinder Inline (Flat-Plane)</h2></summary>
<p><strong>Catatan:</strong> Membedah arsitektur paling populer di dunia otomotif: susunan engkol 0-180-180-0 derajat.</p>
  <details>
  <summary><h3>A. Pembuktian F_1 = 0, M_1 = 0, dan M_2 = 0</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan simetri pasangan luar (1-4) dan pasangan dalam (2-3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan tiga dari empat syarat keseimbangan otomatis terpenuhi pada flat-plane inline-4.</p>
  <h4>Poin bahasan</h4><p>Pena 1 & 4 di 0 deg; pena 2 & 3 di 180 deg; z = -1,5d, -0,5d, +0,5d, +1,5d.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = 2 F_1,maks cos theta + 2 F_1,maks cos(theta+180) = 0; M_1 = 0 dan M_2 = 0 oleh simetri cermin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: evaluasi jumlah gaya primer. Langkah 2: hitung momen terhadap titik tengah mesin (antara silinder 2 dan 3). Langkah 3: konfirmasi M_1 dan M_2 tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada theta = 0 deg, silinder 1 dan 4 mendorong ke atas (+2 F_1) sementara 2 dan 3 mendorong ke bawah (-2 F_1). Latihan: berapa total momen M_1 pada sudut engkol 45 deg (kunci: tetap 0 N.m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi komponen keempat silinder identik massa dan panjangnya.</p>
  <h4>Keterkaitan</h4><p>Alasan dominasi konfigurasi inline-4. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua mesin 4 silinder otomatis bebas getaran sekunder.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Gaya Sekunder 4 F_2 pada Inline-4</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sumber dengungan kasar pada mesin 4 silinder kapasitas besar (> 2,0 L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya inersia sekunder total dan frekuensinya (2x RPM).</p>
  <h4>Poin bahasan</h4><p>Keempat sudut 2 theta bernilai 0 atau 360 deg sehingga seluruh F_2 saling menjumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>F_2,total = 4 * (m_rec r omega^2 / lambda) cos(2 theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_2,maks satu silinder. Langkah 2: kalikan empat. Langkah 3: catat frekuensi gangguan adalah 2 * (n/60) Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 4 silinder dengan data Bab 1, F_2,total mencapai 4.086 N pada frekuensi 100 Hz (di 3.000 rpm). Latihan: berapa gaya sekunder total bila rasio lambda diperpanjang dari 3,33 menjadi 4,0 (kunci: turun menjadi 3.405 N).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen vertikal sepanjang sumbu silinder.</p>
  <h4>Keterkaitan</h4><p>Penyebab utama kebutuhan poros Lanchester. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengurangan putaran setengahnya hanya memotong gaya sekunder menjadi separuh (sebenarnya seperempat).</p>
  </details>
  <details>
  <summary><h3>C. Urutan Penyalaan 1-3-4-2 vs. 1-2-4-3</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh firing order pada beban bantalan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa 1-3-4-2 memberikan distribusi pembakaran merata tanpa mengubah keseimbangan luar.</p>
  <h4>Poin bahasan</h4><p>Dua urutan penyalaan valid untuk flat-plane; penghindaran nyala berurutan pada dua silinder bersebelahan di ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak nyala tetap 180 deg untuk kedua urutan; gaya dan momen luar identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: petakan silinder yang sedang berada di TMA tiap 180 deg. Langkah 2: pilih salah satu dari pasangan (1 atau 4) lalu (2 atau 3). Langkah 3: evaluasi urutan pulsa aliran masuk/buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1-3-4-2 memisahkan nyala 1-2 dan 3-4 agar tekanan gas manifold merata. Latihan: mengapa urutan 1-4-2-3 tidak mungkin pada engkol 0-180-180-0 (kunci: silinder 1 dan 4 sefase sehingga tidak bisa menyala berurutan 180 deg terpisah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika torsi lentur poros engkol.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan mesin inline-4. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan penyalaan dengan harapan dapat menurunkan gaya sekunder 4 F_2.</p>
  </details>
  <details>
  <summary><h3>D. Poros Penyeimbang Ganda Lanchester (2x RPM)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus 100% gaya sekunder 4 F_2 tanpa menciptakan gaya samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa dan radius bobot untuk dua poros berputar berlawanan arah pada 2 omega.</p>
  <h4>Poin bahasan</h4><p>Dua poros sejajar simetris terhadap bidang silinder, berputar +2 omega dan -2 omega; komponen horizontal saling hapus.</p>
  <h4>Definisi &amp; notasi</h4><p>2 * m_lan * r_lan * (2 omega)^2 = 4 F_2,maks -> m_lan r_lan = m_rec r / (2 lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 4 F_2,maks. Langkah 2: pilih radius bobot r_lan yang muat di bak engkol. Langkah 3: hitung m_lan dengan kecepatan sudut 2 omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r_lan = 25 mm dan data Bab 1, masing-masing poros Lanchester hanya butuh massa m_lan = 207,0 g (karena faktor (2 omega)^2 = 4 omega^2). Latihan: mengapa wajib dipakai dua poros berlawanan arah (kunci: satu poros saja akan menciptakan gaya horizontal sebesar 4 F_2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rantai atau roda gigi penggerak poros.</p>
  <h4>Keterkaitan</h4><p>Solusi klasik mesin 4 silinder besar (mis. 2,4 L). Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan angka 2 pada (2 omega)^2 sehingga massa Lanchester terhitung 4 kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Inline-4 Cross-Plane (Opsional) vs. Flat-Plane</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat efek sudut engkol 90 deg pada inline-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan mengapa cross-plane jarang dipakai pada mobil meski F_2 = 0.</p>
  <h4>Poin bahasan</h4><p>Flat-plane: F_2 = 4 F_2, M = 0. Cross-plane (0-90-270-180): F_1 = 0, F_2 = 0, tetapi muncul M_1 besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi matriks empat syarat seperti Bab 5.A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung momen primer pada susunan 0-90-270-180. Langkah 2: bandingkan dengan F_2 pada flat-plane.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebagian motor sport memakai inline-4 cross-plane untuk traksi pulsa torsi dan menanggung momen primer dengan poros penyeimbang 1x. Latihan: syarat apa yang menjadi nol pada cross-plane dibanding flat-plane (kunci: F_2 menjadi nol).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual singkat.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 8. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira inline-4 cross-plane otomatis seimbang penuh tanpa menyadari munculnya momen goyang primer besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mesin Enam Silinder Inline: Keseimbangan Sempurna</h2></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa konfigurasi 6 silinder segaris mencapai keseimbangan intrinsik penuh tanpa poros tambahan.</p>
  <details>
  <summary><h3>A. Susunan Engkol 0-120-240-240-120-0 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan dua blok 3 silinder inline secara cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip penggabungan cermin pasangan (1-6, 2-5, 3-4).</p>
  <h4>Poin bahasan</h4><p>Simetri cermin penuh terhadap bidang antara silinder 3 dan 4; selang nyala 120 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_1 = theta_6 = 0; theta_2 = theta_5 = 120; theta_3 = theta_4 = 240 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tempatkan z = 0 di tengah mesin. Langkah 2: cek kesamaan sudut pasangan cermin. Langkah 3: konfirmasi jarak simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap gaya pada silinder 1 di z = -2,5d selalu diimbangi persis oleh silinder 6 di z = +2,5d. Latihan: berapa derajat interval penyalaan mesin inline-6 4-langkah (kunci: 120 deg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas getaran puntir (torsional vibration) poros panjang.</p>
  <h4>Keterkaitan</h4><p>Standar emas kehalusan mesin segaris. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira keseimbangan gaya/momen luar sempurna berarti poros engkol bebas getaran puntir.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Nolnya F_1, F_2, M_1, dan M_2</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi aljabar menyeluruh terhadap keempat kriteria Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara tegas keempat penjumlahan sama dengan nol untuk segala sudut engkol.</p>
  <h4>Poin bahasan</h4><p>Dua grup 3 silinder menghasilkan F_1 = 0 dan F_2 = 0; cerminan menghasilkan M_1 = 0 dan M_2 = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 = F_2 = M_1 = M_2 = 0 secara identik pada seluruh rentang 0-360 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: buktikan gaya total adalah 2 kali grup inline-3 (yang sudah nol). Langkah 2: buktikan momen tiap pasangan cermin nol. Langkah 3: simpulkan keseimbangan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahkan harmonik orde 4 masih tereliminasi momennya oleh simetri cermin (meski gaya 4x masih ada secara teoretis sangat kecil). Latihan: mengapa inline-6 tidak membutuhkan poros Lanchester sama sekali (kunci: gaya dan momen primer serta sekunder sudah tepat nol).</p>
  <h4>Batas Cakupan</h4><p>Asumsi keenam silinder identik.</p>
  <h4>Keterkaitan</h4><p>Pencapaian tertinggi mesin resiprokal segaris. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inline-6 tidak memerlukan counterweight pipi engkol sama sekali (masih butuh untuk menekan beban bantalan internal).</p>
  </details>
  <details>
  <summary><h3>C. Urutan Penyalaan Klasik 1-5-3-6-2-4</h3></summary>
  <p><strong>Catatan:</strong> Memilih urutan nyala yang menyebar merata antara paruh depan dan belakang blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi selang nyala 120 deg bergantian antara depan (1,2,3) dan belakang (4,5,6).</p>
  <h4>Poin bahasan</h4><p>Alternasi depan-belakang; distribusi termal dan aliran udara seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada dua silinder bersebelahan yang menyala berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kelompokkan pasangan cermin (1-6, 2-5, 3-4). Langkah 2: susun urutan bergantian paruh depan dan belakang. Langkah 3: cek urutan balik 1-4-2-6-3-5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 1-5-3-6-2-4, lokasi nyala melompat depan-belakang-depan-belakang-depan-belakang sepanjang 720 deg. Latihan: sebutkan satu keunggulan mekanis dari urutan nyala berselang (kunci: mengurangi lendutan lokal dan beban puncak pada bantalan tengah).</p>
  <h4>Batas Cakupan</h4><p>Aspek manifold gas hanya konseptual.</p>
  <h4>Keterkaitan</h4><p>Praktik klasik industri otomotif dan kelautan. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan penyalaan memengaruhi keseimbangan inersia luar inline-6 (tidak, selama sudut engkol tetap).</p>
  </details>
  <details>
  <summary><h3>D. Peran Bobot Penyeimbang Lokal terhadap Beban Bantalan Utama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keseimbangan luar (eksternal) dari beban internal poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa poros inline-6 modern tetap memiliki counterweight lokal.</p>
  <h4>Poin bahasan</h4><p>Beban tekuk internal poros engkol antara dua silinder bertetangga; pengurangan gaya bantalan tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen lentur internal paling besar terjadi di bantalan utama tengah antara silinder 3 dan 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung beban sentrifugal tiap pena engkol secara terpisah. Langkah 2: tambahkan counterweight lokal pada tiap pipi untuk meringankan jurnal bantalan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa counterweight lokal, jurnal bantalan tengah inline-6 menerima beban lentur berat dari pasangan 3 dan 4 yang sefase di 240 deg. Latihan: apakah counterweight lokal mengubah keseimbangan luar total (kunci: tidak, asalkan pasangan cermin tetap simetris).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur bantalan (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Wawasan desain mekanikal lanjut. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan seluruh counterweight pada inline-6 demi menghemat berat lalu memicu keausan bantalan utama tengah.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Inline-6 vs. V6 dan Inline-4</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan inline dengan perbandingan ruang dan keseimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off panjang blok mesin terhadap kemudahan balancing.</p>
  <h4>Poin bahasan</h4><p>Inline-6 paling halus tetapi panjang; inline-4 pendek tetapi perlu Lanchester.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi kualitatif ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tinjau panjang ruang mesin yang tersedia. Langkah 2: tinjau target kehalusan dan kapasitas silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin diesel truk berat hampir selalu memilih inline-6 karena tidak membutuhkan poros penyeimbang dan memiliki getaran sangat rendah. Latihan: sebutkan satu kelemahan geometris utama inline-6 (kunci: panjang blok mesin sehingga sulit dipasang melintang pada mobil kecil).</p>
  <h4>Batas Cakupan</h4><p>Detail V6 berada di luar cakupan (milik rumpun Motor Bakar).</p>
  <h4>Keterkaitan</h4><p>Penutup seri mesin inline. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keunggulan keseimbangan inline-6 dengan kebutuhan ruang pemasangan tanpa menghitung panjang blok mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mesin Lima Silinder Inline dan Variasi Khusus</h2></summary>
<p><strong>Catatan:</strong> Melengkapi cakupan inline dengan konfigurasi ganjil 5 silinder.</p>
  <details>
  <summary><h3>A. Susunan Engkol 72 Derajat dan Penghapusan F_1, F_2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bintang lima titik sudut 0-72-144-216-288 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa gaya primer dan sekunder tepat bernilai nol pada inline-5.</p>
  <h4>Poin bahasan</h4><p>Selang nyala merata 144 deg (4-langkah); pola suara khas.</p>
  <h4>Definisi &amp; notasi</h4><p>sum cos(k * 72i) = 0 dan sum sin(k * 72i) = 0 untuk k = 1 dan 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: susun lima sudut kelipatan 72 deg. Langkah 2: hitung jumlah komponen untuk 1x dan 2x. Langkah 3: konfirmasi nol murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya primer dan sekunder inline-5 seimbang penuh seperti inline-3 dan inline-6. Latihan: berapa interval penyalaan 4-langkah pada 5 silinder (kunci: 144 deg).</p>
  <h4>Batas Cakupan</h4><p>Hanya tinjauan gaya eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seri inline ganjil. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua mesin berjumlah silinder ganjil memiliki gaya primer tak seimbang.</p>
  </details>
  <details>
  <summary><h3>B. Momen Goyang Primer dan Sekunder pada Inline-5</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa kopel goyang akibat ketiadaan simetri cermin penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan urutan penyalaan optimal untuk meminimalkan M_1 dan M_2.</p>
  <h4>Poin bahasan</h4><p>Pilihan klasik 1-2-4-5-3 untuk meminimalkan momen primer.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi M_1 = sum z_i e^(j theta_i) dengan z = -2d, -d, 0, +d, +2d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: susun jarak aksial relatif terhadap silinder 3 (z=0). Langkah 2: uji beberapa permutasi penempatan sudut 72 deg. Langkah 3: pilih urutan dengan amplitudo M_1 terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: susunan klasik 1-2-4-5-3 dipilih karena menempatkan momen kopel pada tingkat paling rendah dibanding alternatif lain. Latihan: apakah M_1 pada inline-5 bernilai nol (kunci: tidak, seperti halnya inline-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan detail terhadap V10.</p>
  <h4>Keterkaitan</h4><p>Aplikasi lanjutan Bab 5. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan pena engkol sembarangan sehingga amplitudo momen goyang melonjak drastis.</p>
  </details>
  <details>
  <summary><h3>C. Mesin Boxer (Flat-4) sebagai Pembanding Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua pasang silinder berhadapan 180 deg seimbang penuh gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keseimbangan Boxer-4 terhadap inline-4 flat-plane.</p>
  <h4>Poin bahasan</h4><p>Torak berhadapan saling menghapus gaya primer dan sekunder sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada flat-4, F_1 = 0 dan F_2 = 0; hanya tersisa sedikit momen kopel offset aksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa posisi dua torak berlawanan. Langkah 2: jumlahkan gaya sepanjang sumbu mendatar. Langkah 3: hitung momen kecil akibat offset pena engkol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kedua silinder benar-benar segaris (tanpa offset), baik gaya maupun momen sekunder tepat nol. Latihan: besaran apa yang tidak nol pada inline-4 tetapi nol pada Boxer-4 (kunci: gaya sekunder F_2).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pembanding singkat; detail konfigurasi boxer lanjutan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan arsitektur mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira Boxer-4 memiliki momen kopel nol murni padahal ada sedikit offset pena engkol.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Ringkas Inline 1 hingga 6 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat satu halaman bagi seluruh mesin inline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca status F_1, F_2, M_1, M_2, dan kebutuhan poros penyeimbang dari N = 1 sampai 6.</p>
  <h4>Poin bahasan</h4><p>Konsolidasi data Bab 3, 6, 7, 8, 9, dan 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; format referensi biner dan catatan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cari jumlah silinder N. Langkah 2: periksa kriteria yang belum nol. Langkah 3: identifikasi poros penyeimbang yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari tabel tampak hanya inline-6 yang memenuhi keempat syarat tanpa satu pun poros penyeimbang tambahan. Latihan: mesin inline mana yang F_1 dan F_2 nol namun M_1 tak nol (kunci: inline-3 dan inline-5).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan seri inline.</p>
  <h4>Keterkaitan</h4><p>Penutup tinjauan konfigurasi inline. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ingatan kasar alih-alih mengecek tabel atau hitungan komponen x-y.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Rasio l/r pada Desain Baru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak panjang batang penghubung terhadap gaya sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan F_2 bila l/r dinaikkan tanpa menambah massa berlebih.</p>
  <h4>Poin bahasan</h4><p>Rasio lambda lazim 3,2 hingga 4,0; trade-off tinggi blok mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>F_2 sebanding dengan 1/lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung persen kenaikan lambda. Langkah 2: hitung penurunan relatif F_2. Langkah 3: bandingkan terhadap tambahan tinggi blok mesin dan berat batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan lambda dari 3,2 ke 4,0 (+25%) langsung menurunkan gaya sekunder sebesar 20%. Latihan: berapa persen penurunan F_2 jika lambda naik dari 3,0 ke 4,5 (kunci: 33,3%).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri inersia.</p>
  <h4>Keterkaitan</h4><p>Pilihan optimasi desain sebelum menambah poros penyeimbang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang batang penghubung secara ekstrem tanpa meninjau kenaikan massa bolak-balik dan tinggi blok mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Poros Penyeimbang Lanchester dan Harmonik Sekunder</h2></summary>
<p><strong>Catatan:</strong> Merancang sistem poros penyeimbang berputar 2x RPM secara rinci.</p>
  <details>
  <summary><h3>A. Prinsip Pembatalan Gaya Horizontal pada Dua Poros</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pasangan poros berputar berlawanan arah menghasilkan gaya vertikal murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa sudut fase kedua poros wajib cermin satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Poros 1 berputar +2 omega; poros 2 berputar -2 omega; komponen sin saling hapus.</p>
  <h4>Definisi &amp; notasi</h4><p>F_y = 2 m_lan r_lan (2 omega)^2 cos(2 theta); F_x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: letakkan kedua poros simetris di kiri dan kanan sumbu silinder. Langkah 2: pastikan keduanya berputar tepat sama cepat namun berlawanan arah. Langkah 3: setel keduanya menunjuk ke bawah saat silinder 1 di TMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada saat theta = 0 deg, gaya torak total 4 F_2 menunjuk ke atas sementara kedua bobot Lanchester menunjuk ke bawah sehingga total tepat nol. Latihan: ke mana arah bobot Lanchester saat theta = 90 deg (kunci: menunjuk ke atas, karena 2*90 = 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Mencakup posisi pemasangan setinggi pusat massa agar tidak menciptakan momen goyang baru.</p>
  <h4>Keterkaitan</h4><p>Inti desain poros Lanchester. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetel posisi awal (timing) poros penyeimbang 180 deg terbalik sehingga menggandakan getaran 2x RPM.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Massa, Radius, dan Tinggi Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran fisik bobot poros serta dampak posisi vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan m_lan, r_lan, dan menghindari momen guling (roll) akibat tinggi poros berbeda.</p>
  <h4>Poin bahasan</h4><p>Offset tinggi vertikal delta_y memicu kopel torsi guling kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>m_lan r_lan = (F_2,total) / (2 * 4 omega^2) = F_2,total / (8 omega^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan F_2,total dari mesin. Langkah 2: hitung kebutuhan produk m_lan r_lan. Langkah 3: tempatkan poros pada bidang setinggi mungkin mendekati garis aksi pusat massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk F_2,total = 4.000 N pada 3.000 rpm (omega = 314,16 rad/s), m_lan r_lan = 0,00507 kg.m (sekitar 203 g pada r = 25 mm). Latihan: jika jari-jari diperbesar ke 35 mm, berapa massa tiap poros (kunci: 145 g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur bantalan poros penyeimbang.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis perancangan mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen guling (roll) ketika kedua poros dipasang pada ketinggian yang sangat berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Offset Ketinggian Dua Poros (Konfigurasi Mitsubishi Silent Shaft)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan offset ketinggian secara sengaja untuk melawan momen guling torsi pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep penempatan satu poros lebih tinggi dan satu lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Pengurangan torsi goyang samping akibat pulsa pembakaran sekaligus membatalkan F_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya vertikal kedua poros tetap sejajar; selisih tinggi menghasilkan kopel guling terencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pertahankan fase vertikal yang sama untuk meniadakan 4 F_2. Langkah 2: atur offset vertikal untuk memicu momen lawan kecil terhadap pulsa torsi gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penempatan asimetris tinggi mengurangi rasa goyang bodi mesin 4 silinder besar saat akselerasi rendah. Latihan: apakah offset ketinggian mengganggu pembatalan gaya vertikal 4 F_2 (kunci: tidak, selama gaya sejajar vertikal).</p>
  <h4>Batas Cakupan</h4><p>Konsep desain lanjutan secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Studi inovasi industri nyata. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua poros Lanchester selalu harus berada pada ketinggian yang sama persis.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Kritis dan Gesekan Mekanis Poros 2x</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi biaya energi dan tuntutan pelumasan poros berputar dua kali putaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari kerugian daya kecil serta batas putaran maksimum sistem penyeimbang.</p>
  <h4>Poin bahasan</h4><p>Mesin 6.000 rpm memutar poros Lanchester pada 12.000 rpm; kebutuhan presisi bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rugi tumbuh seiring kenaikan kecepatan putar dan viskositas oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung kecepatan puncak poros penyeimbang (2 n_maks). Langkah 2: periksa apakah masih aman terhadap batas RPM bantalan. Langkah 3: nilai manfaat terhadap kenaikan konsumsi daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin 7.000 rpm, poros Lanchester berputar 14.000 rpm sehingga memerlukan pelumasan tertekan yang baik dan roda gigi presisi. Latihan: berapa kecepatan poros penyeimbang saat putaran mesin idle 800 rpm (kunci: 1.600 rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan rinci daya gesek bantalan.</p>
  <h4>Keterkaitan</h4><p>Pertimbangan keandalan jangka panjang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem poros 2x tanpa memeriksa putaran puncak terhadap batas kecepatan bantalan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Timing Poros Penyeimbang</h3></summary>
  <p><strong>Catatan:</strong> Checklist perakitan agar poros bekerja benar saat overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan fase pemasangan tanda timing rantai atau roda gigi.</p>
  <h4>Poin bahasan</h4><p>Penjajaran tanda timing pada TMA silinder 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi getaran 2x turun drastis pasca-rakitan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: putar engkol ke TMA silinder 1. Langkah 2: sejajarkan seluruh tanda timing kedua poros. Langkah 3: putar dua kali penuh secara manual untuk cek ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah satu gigi pada penggerak rantai dapat menggeser fase 15-30 deg dan menimbulkan dengungan 2x berat. Latihan: apa gejala paling jelas jika satu poros salah pasang 180 deg (kunci: getaran horizontal besar disertai sisa gaya vertikal).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Panduan praktis servis mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merakit kembali rantai penggerak poros penyeimbang tanpa memutar engkol tepat ke tanda TMA silinder 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Mesin Radial dan Penggabungan Balancing Berputar-Translasi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan metode direct-reverse crank pada mesin bintang multi-silinder.</p>
  <details>
  <summary><h3>A. Arsitektur Mesin Radial (3, 5, 7, 9 Silinder)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin bintang selalu memiliki jumlah silinder ganjil per baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut antar-silinder dan selang penyalaan merata 720/N.</p>
  <h4>Poin bahasan</h4><p>Satu baris pena engkol; jarak sudut 360/N; nyala berselang ganjil (mis. 1-3-5-2-4).</p>
  <h4>Definisi &amp; notasi</h4><p>Selang nyala 4-langkah = 720/N untuk N ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sudut antar-silinder 360/N. Langkah 2: hitung interval nyala 720/N. Langkah 3: petakan urutan nyala melompati satu silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radial 5 silinder memiliki sudut antar-silinder 72 deg dan selang nyala 144 deg dengan urutan 1-3-5-2-4. Latihan: mengapa mesin radial 4-langkah satu baris tidak memakai 4 silinder (kunci: tidak mungkin mencapai selang penyalaan merata 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada balancing satu baris radial.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik penerbangan dan pompa radial. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyusun urutan nyala berurutan 1-2-3-4-5 yang membuat jarak pembakaran tidak merata.</p>
  </details>
  <details>
  <summary><h3>B. Penghapusan Reverse Crank Primer pada Radial N >= 3</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan simetri penutupan vektor reverse crank untuk setiap N >= 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya primer berputar murni (N/2) m_rec r omega^2.</p>
  <h4>Poin bahasan</h4><p>Semua vektor direct sefase membentuk jumlah N * 0,5 = N/2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_1,radial = (N/2) m_rec r omega^2 (berputar seragam searah engkol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: verifikasi jumlah N vektor reverse (nol karena poligon teratur). Langkah 2: jumlahkan N vektor direct yang berimpit. Langkah 3: seimbangkan dengan satu bobot putar penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radial 5 silinder bergeometri m_rec = 0,5 kg, r = 0,06 m pada 2.000 rpm memiliki gaya primer berputar murni 3.290 N yang dapat dinetralkan penuh. Latihan: berapa amplitudo untuk radial 7 silinder dengan data sama (kunci: 4.606 N).</p>
  <h4>Batas Cakupan</h4><p>Abaikan efek kecil master-and-articulating rod.</p>
  <h4>Keterkaitan</h4><p>Keunggulan mekanis luar biasa mesin radial. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin radial memiliki gaya bolak-balik primer yang tak bisa diseimbangkan.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Sekunder pada Mesin Radial</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah vektor direct dan reverse sekunder juga tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan gaya sekunder tepat nol untuk setiap N >= 3 ganjil (kecuali catatan kecil efek articulated rod).</p>
  <h4>Poin bahasan</h4><p>Kelipatan sudut 2x dan 3x tetap membentuk bintang tertutup bagi N >= 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N = 3, resultan direct 2x = 0 namun reverse 2x != 0; untuk N >= 5 baik direct maupun reverse 2x tepat nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek poligon 2x untuk N = 3 vs N >= 5. Langkah 2: evaluasi sudut selisih untuk reverse 2x. Langkah 3: simpulkan keseimbangan sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radial 5 dan 7 silinder secara ideal memiliki F_2 = 0 penuh. Latihan: berapa resultan gaya sekunder mesin radial 5 silinder ideal (kunci: tepat 0 N).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan ideal tanpa selisih panjang articulated rod.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profil harmonik radial. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sifat sekunder radial 3 silinder dengan radial 5 atau 7 silinder.</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Penyeimbangan Berputar dan Translasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua massa berputar dan bolak-balik dalam satu perhitungan bobot engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung counterweight akhir mesin radial dari m_rot total plus (N/2) m_rec.</p>
  <h4>Poin bahasan</h4><p>Satu pena engkol menanggung master rod dan N-1 articulated rod.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw r_cw = [m_pin + m_web + m_A_tot + (N/2) m_rec] r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung total massa berputar m_rot pada jurnal engkol tunggal. Langkah 2: tambahkan (N/2) m_rec. Langkah 3: bagi dengan jari-jari penyeimbang r_cw.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radial 5 silinder dengan m_rot = 2,0 kg, m_rec = 0,5 kg/silinder, r = 60 mm, r_cw = 80 mm membutuhkan m_cw = (2,0 + 2,5) * 60 / 80 = 3,375 kg. Latihan: berapa persen porsi counterweight yang berasal dari massa bolak-balik (kunci: 55,6%).</p>
  <h4>Batas Cakupan</h4><p>Satu bidang engkol utama.</p>
  <h4>Keterkaitan</h4><p>Penyatuan teori berputar dan translasi. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan massa jurnal pena dan big end master rod dalam perhitungan counterweight total.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Balancing Radial vs. Inline</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi bobot penyeimbang dan kehalusan gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan alasan mengapa mesin radial 5+ silinder seimbang sangat baik dalam panjang pendek.</p>
  <h4>Poin bahasan</h4><p>Ringkas aksial, satu pena engkol, keseimbangan primer penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan kualitatif ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bandingkan kebutuhan panjang poros. Langkah 2: tinjau sisa harmonik sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pesawat klasik, radial 9 silinder mencapai keseimbangan luar hampir sempurna dalam blok sangat pendek. Latihan: konfigurasi radial minimal agar gaya sekunder ideal nol (kunci: 5 silinder).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Rangkuman lintas konfigurasi. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira susunan radial selalu bebas getaran sekunder meski jumlah silindernya hanya tiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kombinasi Massa Berputar dan Bolak-Balik di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Memastikan integrasi antara balancing poros engkol di bengkel dan analisis mesin resiprokal.</p>
  <details>
  <summary><h3>A. Pemisahan Bobot Penyeimbang Rotasi dan Bolak-Balik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kedua jenis koreksi tidak saling mengacaukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek porsi m_rot dan c m_rec pada poros engkol multi-silinder.</p>
  <h4>Poin bahasan</h4><p>m_rot selalu 100%; m_rec memakai faktor c sesuai konfigurasi (0% untuk inline-4/6, 50% untuk tunggal/V90).</p>
  <h4>Definisi &amp; notasi</h4><p>m_total_ek = 1,00 m_rot + c * m_rec.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi apakah mesin seimbang primer internal (inline-4/6) atau tidak. Langkah 2: tetapkan c. Langkah 3: hitung bobot uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk poros engkol inline-4 murni tanpa bobweight, ketidakseimbangan rotasi tetap wajib diseimbangkan ke grade G2,5/G6,3. Latihan: berapakah faktor c bobweight untuk poros engkol inline-6 (kunci: 0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas V-type detail.</p>
  <h4>Keterkaitan</h4><p>Integrasi dengan Buku 54. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang bobweight pada poros engkol inline-4 saat balancing bengkel sehingga merusak keseimbangan asli.</p>
  </details>
  <details>
  <summary><h3>B. Penimbangan Selektif Torak dan Batang Penghubung</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan selisih massa antar-silinder agar F_1 dan M_1 tidak muncul kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas toleransi pencocokan berat antar-silinder (biasanya <= 1-2 gram).</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan sekunder akibat selisih berat torak; penimbangan ujung besar dan kecil seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih massa delta_m menciptakan gaya sisa delta_F = delta_m r omega^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: timbang seluruh torak, pin, ring, dan batang penghubung. Langkah 2: ratakan berat dengan gerinda ringan pada bos resmi hingga selisih < 1 g. Langkah 3: catat pasangan tiap silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih torak 10 g pada r = 45 mm di 6.000 rpm memicu gaya tak seimbang baru sebesar 178 N pada inline-6 yang seharusnya 0 N. Latihan: berapa gaya bila selisih ditekan ke 1 g (kunci: 17,8 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengurangan dinding struktur kritis torak.</p>
  <h4>Keterkaitan</h4><p>Praktik wajib perakitan mesin performa. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan berat total batang penghubung tanpa mencocokkan pembagian ujung besar dan ujung kecil.</p>
  </details>
  <details>
  <summary><h3>C. Balancing Dinamis Poros Engkol Bersama Roda Gila dan Puli</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi akumulasi eksentrisitas dari seluruh rangkaian berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan balancing assembly berurutan setelah komponen tunggal selesai.</p>
  <h4>Poin bahasan</h4><p>Urutan standar: poros engkol sendiri -> pasang puli/damper depan -> pasang roda gila -> pasang pelat kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi residu gabungan tetap mengacu pada grade ISO 21940-11 (Buku 54).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: seimbangkan poros engkol telanjang dulu. Langkah 2: pasang roda gila bertanda posisi tetap, koreksi hanya di roda gila. Langkah 3: ulangi untuk pelat kopling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kelak kopling diganti, keseimbangan poros engkol tidak rusak karena koreksi sebelumnya ditaruh di komponen bersangkutan. Latihan: mengapa koreksi roda gila tidak boleh ditaruh di pipi engkol (kunci: agar komponen tetap bisa diganti secara independen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail mesin balancing (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Prosedur bengkel terbaik. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengeboran koreksi puli depan di badan poros engkol.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Arah Getaran pada Mesin Terpasang</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan frekuensi dominan dengan sumber ketidakseimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala 1x (primer/massa tak seragam) dari 2x (sekunder).</p>
  <h4>Poin bahasan</h4><p>Pengamatan spektrum sederhana: 1x = m_rot/F_1/M_1, 2x = F_2/Lanchester.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; pemetaan frekuensi cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur frekuensi puncak getaran. Langkah 2: bandingkan terhadap RPM mesin (1x atau 2x). Langkah 3: arahkan pemeriksaan ke bagian yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inline-4 yang baru dirakit mendengung keras di 2x RPM mengindikasikan salah timing poros Lanchester. Latihan: inline-6 yang bergetar 1x RPM kemungkinan disebabkan oleh apa (kunci: selisih massa torak/batang atau unbalance roda gila).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi zona ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Jembatan diagnostik praktis. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti dudukan mesin saat getaran 2x melonjak tanpa mengecek timing poros penyeimbang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Prosedur Balancing Resiprokal Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menutup pembahasan praktik dengan alur kerja menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan langkah dari desain awal hingga verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Alur: hitung m_rec/m_rot -> tentukan konfigurasi & faktor c -> rancang counterweight/Lanchester -> timbang selektif -> assembly balance.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekapitulasi notasi utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: validasi secara matematis. Langkah 2: eksekusi toleransi timbangan. Langkah 3: uji dinamis rakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengikuti 5 langkah ini mencegah 90% keluhan getaran pada proyek modifikasi mesin torak. Latihan: sebutkan langkah pertama sebelum memilih poros penyeimbang (kunci: menghitung apakah F_1, F_2, M_1, atau M_2 yang benar-benar tidak nol).</p>
  <h4>Batas Cakupan</h4><p>Penutup bagian praktik.</p>
  <h4>Keterkaitan</h4><p>Referensi alur kerja lengkap. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke balancing assembly di bengkel tanpa menyeimbangkan komponen individual secara terurut terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Katalog Kesalahan Umum dan Tabel Rumus</h2></summary>
<p><strong>Catatan:</strong> Merangkum kesalahan klasik dan persamaan inti untuk rujukan cepat.</p>
  <details>
  <summary><h3>A. Tabel Rumus Inti Mesin Resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua rumus penting dalam satu ringkasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakses rumus percepatan, F_1, F_2, partial balancing, Lanchester, dan radial secara cepat.</p>
  <h4>Poin bahasan</h4><p>Daftar rumus lengkap dengan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = l/r; F_1 = m_rec r omega^2 cos theta; F_2 = F_1,maks cos(2 theta)/lambda; m_lan r_lan = m_rec r / (2 lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: konversi seluruh masukan ke kg, m, rad/s. Langkah 2: pilih rumus sesuai jenis mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cepat cek bahwa jika lambda = 4, F_2 selalu 25% dari F_1. Latihan: sebutkan rumus pembagian massa m_B di pena torak (kunci: m_rod * l_A / l).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rumus V-type detail.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat lintas bab. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai lambda = r/l alih-alih l/r sehingga amplitudo sekunder terhitung jauh lebih besar dari primer.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Klasik: Tertukar l/r dan r/l</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembalikan rasio batang penghubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rasio lambda selalu lebih besar dari 1 (umumnya 3-4,5).</p>
  <h4>Poin bahasan</h4><p>l selalu lebih panjang dari r; F_2 selalu lebih kecil dari F_1.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = l/r > 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan nilai lambda > 1. Langkah 2: pastikan F_2,maks < F_1,maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: r = 40 mm, l = 140 mm memberi lambda = 3,5 (benar), bukan 0,286. Latihan: bila seorang mahasiswa memperoleh F_2 lebih besar dari F_1, apa kesalahan paling mungkin (kunci: membalik rasio menjadi r/l).</p>
  <h4>Batas Cakupan</h4><p>Fokus pencegahan galat hitung.</p>
  <h4>Keterkaitan</h4><p>Kesalahan paling sering ditemukan pada soal ujian. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan F_1,maks dengan lambda alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Klasik: Mengira M_1 Nol pada Inline-3 dan Inline-5</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keseimbangan gaya dari keseimbangan momen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat bahwa simetri bintang ganjil meniadakan gaya tetapi tetap menyisakan momen goyang.</p>
  <h4>Poin bahasan</h4><p>F_1 = F_2 = 0 tetapi M_1 != 0 dan M_2 != 0 pada N ganjil inline.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa M = sum(z_i F_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa keempat syarat secara terpisah. Langkah 2: jangan berhenti di sum F = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin 3 silinder memiliki gaya total 0 N namun tetap mengayun depan-belakang akibat M_1. Latihan: sebutkan dua konfigurasi inline yang M_1 = 0 (kunci: inline-4 flat-plane dan inline-6).</p>
  <h4>Batas Cakupan</h4><p>Fokus pembedaan gaya vs momen.</p>
  <h4>Keterkaitan</h4><p>Koreksi salah paham umum. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sebuah mesin sudah seimbang total hanya karena F_1 dan F_2 bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Klasik: Melupakan Faktor 2 pada Sudut Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan saat mengevaluasi cos(2 theta) dan sin(2 theta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dengan tepat sudut fasa sekunder untuk setiap silinder.</p>
  <h4>Poin bahasan</h4><p>Engkol 180 deg -> 2 theta = 360 deg (sefase!); engkol 90 deg -> 2 theta = 180 deg (berlawanan!).</p>
  <h4>Definisi &amp; notasi</h4><p>F_2 ~ cos(2 theta_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis kolom theta_i. Langkah 2: buat kolom terpisah 2 theta_i modulo 360 deg. Langkah 3: baru evaluasi cos dan sin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada inline-4, pasangan 180 deg justru membuat gaya sekunder saling menjumlah menjadi 4 kali lipat. Latihan: berapa 2 theta mod 360 untuk theta = 240 deg (kunci: 120 deg).</p>
  <h4>Batas Cakupan</h4><p>Fokus akurasi tabel fasa.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat tanda pada tabel multi-silinder. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom F_2 memakai sudut theta_i biasa tanpa mengalikannya dengan dua.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Klasik: Mengabaikan Efek Beban Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas antara balancing eksternal dan umur bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari perlunya counterweight lokal pada mesin inline yang sudah seimbang luar.</p>
  <h4>Poin bahasan</h4><p>Beban lentur internal jurnal poros engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>Balancing eksternal tidak sama dengan beban bantalan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tinjau kekuatan bantalan utama setelah balancing eksternal tercapai. Langkah 2: pasang bobot penyeimbang lokal yang saling meniadakan secara eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua jurnal engkol inline-6 yang saling berhadapan tetap memberi beban tekuk besar di bantalan di antara keduanya jika tanpa bobot lokal. Latihan: mengapa counterweight simetris tidak merusak keseimbangan luar (kunci: karena pasangan cerminnya tetap tepat saling menghapus).</p>
  <h4>Batas Cakupan</h4><p>Penutup katalog kesalahan umum.</p>
  <h4>Keterkaitan</h4><p>Rujukan praktis desain poros engkol. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghapus counterweight pada poros engkol seimbang demi meringankan inersia putar tanpa meninjau beban bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bank Soal Terbimbing: Satu Silinder dan Partial Balancing</h2></summary>
<p><strong>Catatan:</strong> Latihan perhitungan tangan bertahap untuk slider-crank tunggal.</p>
  <details>
  <summary><h3>A. Soal 1: Perhitungan m_rec dan Gaya Puncak TMA/TMB</h3></summary>
  <p><strong>Catatan:</strong> Latihan pembagian massa batang hubung dan gaya inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung m_A, m_B, m_rec, F_1,maks, F_2,maks, serta gaya di TMA dan TMB.</p>
  <h4>Poin bahasan</h4><p>r = 50 mm, l = 180 mm, m_p = 0,40 kg, m_rod = 0,60 kg (l_A = 60 mm), n = 3.600 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>m_B = 0,60*(60/180) = 0,20 kg; m_rec = 0,60 kg; lambda = 3,6; omega = 377,0 rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung m_B dan m_rec. Langkah 2: hitung omega dan lambda. Langkah 3: evaluasi TMA (jumlah) dan TMB (selisih).</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_1,maks = 0,60 * 0,05 * 377,0^2 = 4.264 N; F_2,maks = 4.264 / 3,6 = 1.184 N; F_TMA = 5.448 N; F_TMB = -3.080 N.</p>
  <h4>Batas Cakupan</h4><p>Satu silinder ideal.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 1. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi panjang l_A/l sehingga mengambil rasio terbalik untuk m_B.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Penentuan Bobot Penyeimbang Parsial c = 0,6</h3></summary>
  <p><strong>Catatan:</strong> Latihan mencari massa counterweight dan gaya sisa dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung m_cw pada radius r_cw = 65 mm serta gaya vertikal dan horizontal sisa.</p>
  <h4>Poin bahasan</h4><p>Gunakan data Soal 1 dengan m_rot_total = 0,80 kg dan c = 0,60.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw = (m_rot + c m_rec) * r / r_cw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung massa ekuivalen 0,80 + 0,60*0,60 = 1,16 kg. Langkah 2: sesuaikan radius r/r_cw. Langkah 3: hitung gaya sisa vertikal dan horizontal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: m_cw = 1,16 * 50 / 65 = 0,892 kg total (0,446 kg per pipi). Gaya sisa sumbu silinder = 0,40 * 4.264 = 1.706 N; gaya tegak lurus = 0,60 * 4.264 = 2.558 N.</p>
  <h4>Batas Cakupan</h4><p>Abaikan F_2 untuk bagian counterweight.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan gaya tegak lurus sebesar 1.706 N (tertukar dengan 1 - c).</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Perbandingan F_2 saat Panjang Batang Berubah</h3></summary>
  <p><strong>Catatan:</strong> Mengukur sensitivitas harmonik sekunder terhadap lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen pengurangan F_2 saat l diperpanjang dari 150 mm ke 200 mm.</p>
  <h4>Poin bahasan</h4><p>r = 50 mm tetap; F_1,maks tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen reduksi = (1 - l_lama / l_baru) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung lambda lama (3,0) dan baru (4,0). Langkah 2: hitung rasio F_2,baru / F_2,lama = 3/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_2 turun tepat 25,0% tanpa mengubah gaya primer F_1 sama sekali.</p>
  <h4>Batas Cakupan</h4><p>Abaikan sedikit tambahan massa batang lebih panjang.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 10.E. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan panjang batang 33% juga menurunkan gaya sekunder 33%.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Perhitungan Bobweight Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyiapkan bobweight poros engkol satu silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa bobweight dengan faktor c = 0,50.</p>
  <h4>Poin bahasan</h4><p>m_A = 0,42 kg, cangkang bantalan = 0,08 kg, m_p + pin + ring + m_B = 0,70 kg.</p>
  <h4>Definisi &amp; notasi</h4><p>m_bob = m_A + m_shell + 0,50 * m_rec.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jumlahkan massa berputar murni (0,50 kg). Langkah 2: kalikan massa bolak-balik dengan 0,50 (0,35 kg). Langkah 3: jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: m_bob = 0,50 + 0,35 = 0,85 kg (850 g).</p>
  <h4>Batas Cakupan</h4><p>Satu jurnal pena engkol.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 2.E. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan massa cangkang bantalan dengan 0,50 padahal ia murni berputar.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Evaluasi Rasio F_2 terhadap Sisa Primer</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah gaya sekunder lebih dominan dibanding sisa primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan amplitudo F_2 terhadap (1-c) F_1 pada lambda = 3,2 dan c = 0,7.</p>
  <h4>Poin bahasan</h4><p>F_2 / F_1_sisa = 1 / [lambda * (1 - c)].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika rasio > 1, harmonik sekunder lebih besar dari sisa primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 1/lambda = 0,3125. Langkah 2: hitung 1 - c = 0,30. Langkah 3: bagi keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: rasio = 0,3125 / 0,30 = 1,04 (> 1), sehingga gaya sekunder mulai melampaui sisa gaya primer!</p>
  <h4>Batas Cakupan</h4><p>Khusus mesin 1 silinder dengan c tinggi.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.D. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan F_2 terhadap F_1 awal tanpa memperhitungkan faktor (1 - c).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Bank Soal Terbimbing: Multi-Silinder Inline dan Lanchester</h2></summary>
<p><strong>Catatan:</strong> Latihan perhitungan momen goyang dan perancangan poros penyeimbang 2x RPM.</p>
  <details>
  <summary><h3>A. Soal 1: Momen Goyang Primer Inline-2 (180 Derajat)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung M_1 pada mesin dua silinder berlawanan fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan amplitudo momen primer dan gaya sekunder ganda.</p>
  <h4>Poin bahasan</h4><p>m_rec = 0,35 kg, r = 0,040 m, l = 0,140 m (lambda = 3,5), d = 0,095 m, n = 5.000 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = 523,6 rad/s; F_1,maks = m_rec r omega^2; M_1 = d * F_1,maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_1,maks. Langkah 2: hitung M_1. Langkah 3: hitung 2 F_2,maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_1,maks = 3.838 N; M_1 = 364,6 N.m; F_2,total = 2 * 3.838 / 3,5 = 2.193 N.</p>
  <h4>Batas Cakupan</h4><p>Tanpa poros penyeimbang.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 6.B. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membagi jarak d dengan dua seolah hanya satu silinder yang menimbulkan momen terhadap tengah mesin.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Momen Goyang Primer dan Sekunder Inline-3</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor akar 3 pada mesin tiga silinder 120 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung M_1,maks dan M_2,maks dengan acuan di silinder 2.</p>
  <h4>Poin bahasan</h4><p>m_rec = 0,40 kg, r = 0,042 m, l = 0,147 m (lambda = 3,5), d = 0,090 m, n = 4.000 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>M_1,maks = sqrt(3) * d * F_1,maks; M_2,maks = M_1,maks / lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung omega (418,9 rad/s) dan F_1,maks. Langkah 2: kalikan akar 3 dan d. Langkah 3: bagi dengan lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_1,maks = 2.948 N; M_1,maks = 459,6 N.m; M_2,maks = 131,3 N.m.</p>
  <h4>Batas Cakupan</h4><p>Jarak antar-silinder seragam.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 7.B-7.C. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira M_1 pada inline-3 sama dengan d * F_1,maks seperti inline-2.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Desain Poros Lanchester untuk Inline-4</h3></summary>
  <p><strong>Catatan:</strong> Menghitung massa tiap poros penyeimbang 2x RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan m_lan untuk r_lan = 30 mm pada mesin 4 silinder flat-plane.</p>
  <h4>Poin bahasan</h4><p>m_rec = 0,55 kg, r = 0,048 m, l = 0,160 m (lambda = 3,33), n = 4.500 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>m_lan r_lan = m_rec r / (2 lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa bahwa m_lan tidak bergantung pada omega! Langkah 2: hitung ruas kanan. Langkah 3: bagi dengan r_lan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: m_lan = (0,55 * 48) / (2 * 3,333 * 30) = 0,132 kg (132 g) tiap poros. Gaya 4 F_2 di 4.500 rpm sendiri adalah 7.035 N.</p>
  <h4>Batas Cakupan</h4><p>Dua poros berputar berlawanan pada 2 omega.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 8.D dan 11.B. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka omega ke rumus m_lan lalu keliru saat melakukan penyederhanaan.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Bukti Komponen Sekunder Inline-3 Bernilai Nol</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat evaluasi tabel trigonometri sudut ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sum cos(2 theta) dan sum sin(2 theta) = 0 pada theta = 20, 140, 260 deg.</p>
  <h4>Poin bahasan</h4><p>Sudut ganda: 40, 280, 520 (=160) deg.</p>
  <h4>Definisi &amp; notasi</h4><p>cos(40) + cos(280) + cos(160); sin(40) + sin(280) + sin(160).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 2 theta modulo 360 deg. Langkah 2: evaluasi masing-masing cos dan sin. Langkah 3: jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: cos = 0,766 + 0,174 - 0,940 = 0,000; sin = 0,643 - 0,985 + 0,342 = 0,000. Terbukti nol di sudut sembarang.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada setiap sudut acuan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 7.A. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji di theta = 0 deg lalu mengira kebetulan nol.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Selisih Massa Torak pada Inline-6</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya sisa akibat kesalahan toleransi perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan gaya primer yang timbul bila satu torak inline-6 8 g lebih berat.</p>
  <h4>Poin bahasan</h4><p>delta_m = 0,008 kg, r = 0,045 m, n = 5.500 rpm (omega = 576,0 rad/s).</p>
  <h4>Definisi &amp; notasi</h4><p>delta_F = delta_m * r * omega^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah gram ke kg dan rpm ke rad/s. Langkah 2: hitung gaya sentrifugal selisih massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: delta_F = 0,008 * 0,045 * 576,0^2 = 119,4 N pada frekuensi 1x RPM (91,7 Hz).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan pentingnya penimbangan selektif.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 13.B. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kecil 8 g karena merasa inline-6 selalu seimbang sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Bank Soal Terbimbing: Radial dan Direct-Reverse Crank</h2></summary>
<p><strong>Catatan:</strong> Latihan metode vektor berputar pada mesin bintang 3, 5, dan 7 silinder.</p>
  <details>
  <summary><h3>A. Soal 1: Gaya Primer dan Counterweight Radial 3 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya berputar murni (N/2) m_rec r omega^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa counterweight pada r_cw = 60 mm.</p>
  <h4>Poin bahasan</h4><p>N = 3, m_rec = 0,45 kg, r = 0,050 m, m_rot_tot = 1,20 kg, n = 3.000 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw r_cw = (m_rot + 1,5 m_rec) r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 1,5 m_rec = 0,675 kg. Langkah 2: tambahkan m_rot menjadi 1,875 kg. Langkah 3: konversi ke r_cw.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: gaya primer murni = 3.331 N; massa counterweight m_cw = 1,875 * 50 / 60 = 1,563 kg di 180 deg belakang pena engkol.</p>
  <h4>Batas Cakupan</h4><p>Satu bidang silinder.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4.D. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 0,5 bukan 1,5 untuk mesin radial 3 silinder.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Gaya Primer dan Counterweight Radial 5 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan N/2 = 2,5 pada mesin lima silinder bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung counterweight total dan persentase porsi massa bolak-balik.</p>
  <h4>Poin bahasan</h4><p>N = 5, m_rec = 0,50 kg, r = 0,055 m, m_rot_tot = 1,80 kg, r_cw = 75 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw = (m_rot + 2,5 m_rec) * r / r_cw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 2,5 * 0,50 = 1,25 kg. Langkah 2: jumlahkan dengan m_rot menjadi 3,05 kg. Langkah 3: kalikan 55/75.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: m_cw = 3,05 * 55 / 75 = 2,237 kg; porsi bolak-balik = 1,25 / 3,05 = 41,0%.</p>
  <h4>Batas Cakupan</h4><p>Abaikan efek articulated rod.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 12.D. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa total lima silinder (5 * 0,50 = 2,5 kg) alih-alih separuhnya (N/2).</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Verifikasi Reverse Crank Sekunder Radial 5 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa vektor 2x radial 5 silinder saling menghapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut efektif lima vektor reverse sekunder.</p>
  <h4>Poin bahasan</h4><p>Sudut silinder 0, 72, 144, 216, 288 deg; kelipatan -2 menghasilkan bintang beraturan.</p>
  <h4>Definisi &amp; notasi</h4><p>sum cos(-2 * 72i) = 0; sum sin(-2 * 72i) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sudut reverse ganda tiap silinder modulo 360. Langkah 2: periksa apakah mencakup kelima sudut kelipatan 72 deg tepat sekali.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: sudutnya 0, 216, 72, 288, 144 deg - mencakup kelima posisi beraturan sehingga tepat nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya radial N >= 5 ganjil.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 12.C. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut ganda selalu menghasilkan penguatan seperti inline-4.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Selang Penyalaan Mesin Radial 7 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan nyala merata 720/7 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut antar-silinder, interval nyala, dan urutan nyala melompati satu silinder.</p>
  <h4>Poin bahasan</h4><p>N = 7, sudut fisik 360/7 = 51,43 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval nyala = 720/7 = 102,86 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi 720 dengan 7. Langkah 2: mulai dari 1 lalu tambah 2 modulo 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: urutan nyala adalah 1-3-5-7-2-4-6 dengan interval merata 102,86 deg.</p>
  <h4>Batas Cakupan</h4><p>Mesin 4-langkah satu baris.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 12.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membuat urutan 1-2-3-4-5-6-7 yang melanggar siklus empat langkah.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Perubahan Gaya saat RPM Radial Naik 25%</h3></summary>
  <p><strong>Catatan:</strong> Mengukur sensitivitas gaya berputar murni terhadap kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan persen gaya primer pada mesin radial bila putaran naik 25%.</p>
  <h4>Poin bahasan</h4><p>F2 / F1 = (1,25)^2 = 1,5625.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen kenaikan = (1,25^2 - 1) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kuadratkan rasio kecepatan. Langkah 2: kurangi 1 dan ubah ke persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: gaya naik 56,25%, namun bila counterweight sudah terpasang tepat maka gaya bersih pada bantalan luar tetap nol.</p>
  <h4>Batas Cakupan</h4><p>Menekankan keunggulan keseimbangan penuh radial.</p>
  <h4>Keterkaitan</h4><p>Penutup latihan radial. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan putaran 25% hanya menaikkan gaya sentrifugal internal 25%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Evaluasi dan Balancing Mesin 4 Silinder 2,0 L</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh langkah desain dari data massa komponen hingga verifikasi poros Lanchester.</p>
  <details>
  <summary><h3>A. Spesifikasi Geometri dan Massa Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data dasar mesin 4 silinder segaris kapasitas 2,0 L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio lambda, m_A, m_B, dan m_rec dari data geometri.</p>
  <h4>Poin bahasan</h4><p>Langkah 86 mm (r = 43 mm), l = 146 mm, m_p = 0,42 kg, m_rod = 0,63 kg (l_A = 48,7 mm -> 1/3 l), n_maks = 6.000 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = 146 / 43 = 3,395; m_A = 0,42 kg; m_B = 0,21 kg; m_rec = 0,63 kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung lambda. Langkah 2: bagi massa batang hubung. Langkah 3: hitung m_rec dan omega_maks (628,3 rad/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: setiap silinder memiliki m_rec = 0,63 kg dan F_1,maks = 0,63 * 0,043 * 628,3^2 = 10.696 N di putaran puncak 6.000 rpm. Latihan: berapa F_2,maks per silinder (kunci: 10.696 / 3,395 = 3.150 N).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi flat-plane standar.</p>
  <h4>Keterkaitan</h4><p>Tahap 1 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai langkah penuh (86 mm) alih-alih jari-jari engkol (43 mm) saat menghitung F_1,maks.</p>
  </details>
  <details>
  <summary><h3>B. Audit Empat Syarat Keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa F_1, F_2, M_1, dan M_2 pada flat-plane 0-180-180-0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung magnitudo gangguan total yang masuk ke dudukan mesin.</p>
  <h4>Poin bahasan</h4><p>F_1 = 0, M_1 = 0, M_2 = 0, F_2,total = 4 * 3.150 = 12.600 N.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi gangguan F_2 di 6.000 rpm adalah 200 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan pasangan cermin 1-4 dan 2-3 menghapus F_1, M_1, dan M_2. Langkah 2: kalikan F_2,maks dengan 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: pada 6.000 rpm mesin membangkitkan gaya vertikal murni 12,6 kN (~1,28 ton-gaya!) bolak-balik 200 kali per detik. Latihan: berapa gaya F_2,total pada putaran jelajah 3.000 rpm (kunci: 3.150 N, seperempat dari puncak).</p>
  <h4>Batas Cakupan</h4><p>Abaikan gesekan dan tekanan gas.</p>
  <h4>Keterkaitan</h4><p>Tahap 2 studi kasus. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menyepelekan gaya sekunder 2,0 L hanya karena M_1 dan M_2 bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Sepasang Poros Lanchester 2x RPM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dimensi massa bobot penyeimbang pada ruang bak engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan m_lan tiap poros untuk radius efektif r_lan = 28 mm.</p>
  <h4>Poin bahasan</h4><p>m_lan r_lan = m_rec r / (2 lambda).</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa kecepatan puncak poros = 2 * 6.000 = 12.000 rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung kebutuhan m_lan r_lan = (0,63 * 0,043) / (2 * 3,395) = 0,00399 kg.m. Langkah 2: bagi dengan r_lan = 0,028 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: masing-masing poros memerlukan massa m_lan = 142,5 g pada radius 28 mm, berputar berlawanan arah pada 12.000 rpm di puncak. Latihan: berapa persen massa tiap poros turun bila r_lan diperbesar ke 35 mm (kunci: 20%, menjadi 114 g).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tebal segmen baja setengah lingkaran.</p>
  <h4>Keterkaitan</h4><p>Tahap 3 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merancang bobot poros hanya berdasarkan setengah putaran 6.000 rpm bukan 12.000 rpm.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Toleransi Timbangan dan Assembly Balance</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak muncul gaya 1x baru akibat cacat perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas selisih massa antar-silinder dan urutan balancing poros engkol.</p>
  <h4>Poin bahasan</h4><p>Toleransi torak dan batang <= 1 g; poros engkol + roda gila mengacu ISO 21940-11 (Buku 54).</p>
  <h4>Definisi &amp; notasi</h4><p>delta_F maks untuk 1 g di 6.000 rpm = 0,001 * 0,043 * 628,3^2 = 17,0 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: timbang selektif seluruh komponen resiprokal hingga delta_m <= 1 g. Langkah 2: seimbangkan poros engkol telanjang tanpa bobweight.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: gaya sisa 1x akibat selisih massa ditekan di bawah 17 N (< 0,2% dari gaya primer satu silinder). Latihan: mengapa balancing roda gila dilakukan di langkah terpisah setelah poros engkol selesai (kunci: agar bisa diganti di kemudian hari tanpa mengganggu keseimbangan poros).</p>
  <h4>Batas Cakupan</h4><p>Referensi standar ISO berada di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Tahap 4 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan penimbangan ujung besar dan kecil batang penghubung secara terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir dan Daftar Periksa Kelulusan</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rangkaian studi kasus dan Buku 55.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keempat syarat keseimbangan setelah pemasangan poros Lanchester.</p>
  <h4>Poin bahasan</h4><p>F_1 = 0, F_2 = 0, M_1 = 0, M_2 = 0; timing selaras TMA silinder 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh gaya translasi luar ideal berhasil dihilangkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek ulang posisi kedua bobot Lanchester menghadap ke bawah saat silinder 1 di TMA. Langkah 2: verifikasi putaran manual lancar. Langkah 3: arsipkan spesifikasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: profil getaran eksternal inline-4 2,0 L mendekati kehalusan inline-6 dengan panjang blok jauh lebih ringkas. Latihan: sebutkan dua topik lanjutan yang tidak dibahas di Buku 55 ini (kunci: balancing detail V-type/W-type di Motor Bakar dan analisis vibrasi mendalam di Getaran Mekanik).</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 55.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus terpadu. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14 & 15.</p>
  <h4>Kesalahan umum</h4><p>Menutup proyek tanpa verifikasi tanda timing kedua poros penyeimbang pada TMA silinder 1.</p>
  </details>
</details>
