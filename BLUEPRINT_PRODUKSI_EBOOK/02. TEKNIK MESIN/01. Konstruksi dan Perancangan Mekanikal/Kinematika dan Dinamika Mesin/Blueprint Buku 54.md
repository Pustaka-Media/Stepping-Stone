<h1>Balancing Massa Berputar: Statik dan Dinamis</h1>

<h2>Daftar Bab Buku 54</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin | <strong>Buku:</strong> 54</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas ketidakseimbangan massa berputar pada rotor kaku (statik, kopel, quasi-statik, dan dinamis), syarat keseimbangan satu dan dua bidang, metode analitik serta poligon vektor, standar kelas mutu ISO 21940-11 (e_per dan U_per), konvensi fase dan tanda acuan, prosedur balancing lapangan dengan metode koefisien pengaruh satu dan dua bidang, teknik koreksi massa (penambahan, pengeboran, weight splitting), desain rotor ramah balancing, mesin balancing bengkel, serta aplikasi pada turbin, pompa, kompresor, roda gila, dan kipas industri. Buku ini secara tegas <strong>tidak</strong> membahas pengukuran getaran lapangan dan evaluasi zona ISO 20816 (milik Buku 33), tidak membahas balancing modal rotor fleksibel penuh (ISO 21940-12), dan tidak membahas analisis kegagalan/lelah rotor (milik rumpun Kekuatan Material dan Teori Kegagalan).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. (Bab 12).</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2016). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. (Bab 14).</li>
<li>ISO 21940-11:2016 (dengan Amd. 1:2022). <em>Mechanical vibration - Rotor balancing - Part 11: Procedures and tolerances for rotors with rigid behaviour</em>.</li>
<li>Beer, F. P., Johnston, E. R., Cornwell, P. J., Self, B. P., &amp; Sanghi, S. (2020). <em>Vector Mechanics for Engineers: Dynamics</em> (ed. ke-12, SI Units). McGraw-Hill. (Bab 16 &amp; 18).</li>
</ul>


<details>
<summary><h2>Bab 1: Dasar Ketidakseimbangan Massa Berputar</h2></summary>
<p><strong>Catatan:</strong> Membangun definisi fisis ketidakseimbangan rotor, perbedaan pusat massa dan sumbu putar, serta dampak gaya sentrifugal terhadap bantalan.</p>
  <details>
  <summary><h3>A. Pengertian Ketidakseimbangan dan Eksentrisitas Rotor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep eksentrisitas massa sebagai sumber utama gaya berputar tak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan ketidakseimbangan massa berputar dan eksentrisitas pusat massa secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Sumber ketidakseimbangan (cacat cor, ketidaksamaan pemesinan, keausan, endapan); hubungan eksentrisitas e terhadap sumbu geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan U = m_r * e dalam g.mm atau kg.m; eksentrisitas spesifik e = U / m_r dalam mikrometer atau mm; kecepatan sudut omega dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan massa rotor m_r. Langkah 2: ukur atau hitung jarak e dari sumbu putar ke pusat massa. Langkah 3: hitung U = m_r * e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor bermassa 50 kg memiliki eksentrisitas e = 0,040 mm; U = 50 * 40 = 2.000 g.mm. Latihan: bila m_r = 25 kg dan U = 750 g.mm, tentukan e (kunci: 30 mikrometer).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi zona getaran mesin terpasang ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Dasar bagi seluruh bab balancing. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pusat massa selalu berimpit dengan sumbu geometris pada benda cor atau las tanpa pengukuran eksentrisitas.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Sentrifugal dan Hubungan Kuadratik terhadap Putaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana gaya tak seimbang tumbuh sebanding dengan kuadrat kecepatan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar gaya sentrifugal akibat ketidakseimbangan massa pada berbagai putaran kerja.</p>
  <h4>Poin bahasan</h4><p>Persamaan gaya sentrifugal F = m e omega^2; konversi rpm ke rad/s; dampak kenaikan putaran dua kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = 2 pi n / 60 (rad/s); F = U omega^2 (N) dengan U dalam kg.m; rasio gaya F2/F1 = (n2/n1)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: konversi n (rpm) ke omega (rad/s). Langkah 2: ubah U ke kg.m. Langkah 3: hitung F = U omega^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa tak seimbang 25 g pada jari-jari 120 mm (U = 0,003 kg.m) di n = 1.500 rpm menghasilkan F = 74,0 N; di n = 3.000 rpm naik empat kali menjadi 296,1 N. Latihan: hitung gaya bila U = 0,002 kg.m di 1.800 rpm (kunci: 71,1 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur lelah bantalan (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1.A tentang magnitudo gaya. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rpm langsung di dalam rumus omega^2 tanpa mengonversinya dulu ke rad/s.</p>
  </details>
  <details>
  <summary><h3>C. Rotor Kaku vs. Rotor Fleksibel dalam Konteks Balancing</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas keberlakuan metode penyeimbangan rotor kaku pada buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku rotor kaku dan rotor fleksibel terhadap kecepatan kritis lentur pertamanya.</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan kritis pertama omega_cr1; lendutan elastis poros; kriteria kerja jauh di bawah omega_cr1.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotor kaku: n_kerja < 0,7 n_cr1 sehingga deformasi lentur dapat diabaikan; keseimbangan dipertahankan di seluruh rentang kerja kaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bandingkan putaran operasi terhadap n_cr1. Langkah 2: bila n_kerja < 0,7 n_cr1, gunakan balancing dua bidang rotor kaku. Langkah 3: bila mendekati atau di atas n_cr1, catat kebutuhan balancing modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan n_cr1 = 4.200 rpm beroperasi di 1.500 rpm (rasio 0,36 < 0,70), sah diseimbangkan sebagai rotor kaku. Latihan: klasifikasikan turbin dengan n_cr1 = 2.800 rpm yang bekerja di 3.000 rpm (kunci: rotor fleksibel).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas balancing modal rotor fleksibel ISO 21940-12 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat validitas metode Bab 3 sampai Bab 10. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus balancing dua bidang rotor kaku pada poros turbin yang bekerja di atas kecepatan kritis lenturnya.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Ketidakseimbangan dengan Sinyal Getaran 1x RPM</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan gaya sentrifugal berputar dengan frekuensi dasar getaran sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketidakseimbangan massa menghasilkan respons getaran dominan pada frekuensi 1x RPM.</p>
  <h4>Poin bahasan</h4><p>Proyeksi gaya berputar F cos(omega t) dan F sin(omega t); beda fasa 90 derajat antara arah horizontal dan vertikal; identifikasi singkat sinyal 1x.</p>
  <h4>Definisi &amp; notasi</h4><p>f_1x = n / 60 (Hz); gaya arah X dan Y bersifat sinusoidal murni dengan periode T = 60 / n (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung frekuensi dasar f_1x = n / 60. Langkah 2: amati komponen spektrum dominan pada f_1x. Langkah 3: verifikasi kestabilan fase sebelum koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor pada 1.500 rpm menghasilkan eksitasi sinkron f_1x = 25 Hz (periode 0,040 s). Latihan: tentukan f_1x untuk motor 2.940 rpm (kunci: 49 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis cacat non-unbalance maupun batas zona ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dinamika dengan pengukuran lapangan Bab 8. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi 1x RPM (Hz) dengan rpm tanpa membaginya dengan 60.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Gaya Tak Seimbang terhadap Bantalan dan Rangka</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsekuensi mekanis gaya berputar pada sistem penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian beban radial dinamis dari gaya sentrifugal ke dua tumpuan bantalan.</p>
  <h4>Poin bahasan</h4><p>Reaksi tumpuan R_A dan R_B; efek posisi aksial bidang ketidakseimbangan terhadap rasio beban bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ketidakseimbangan pada jarak z dari bantalan A dan rentang tumpuan L: R_B = F (z/L), R_A = F (1 - z/L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F = U omega^2. Langkah 2: tentukan jarak z dan bentang L. Langkah 3: hitung R_A dan R_B dari kesetimbangan momen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika F = 400 N bekerja pada z = 0,15 m dari A dengan L = 0,60 m, maka R_B = 100 N dan R_A = 300 N. Latihan: jika z = 0,30 m dan F = 500 N, hitung R_A dan R_B (kunci: 250 N masing-masing).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan jenis atau ukuran bantalan (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis gaya dengan desain elemen mesin. Sumber: Beer, Johnston, Cornwell, Self, & Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16 & 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan beban bantalan selalu terbagi rata 50/50 padahal posisi aksial bidang unbalance asimetris.</p>
  </details>
  <details>
  <summary><h3>F. Peta Urutan Belajar dan Istilah Baku Balancing</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta navigasi 18 bab serta standar notasi yang konsisten di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur belajar dari ketidakseimbangan statik menuju balancing dinamis, lapangan, dan aplikasi industri.</p>
  <h4>Poin bahasan</h4><p>Tiga fase buku: teori dasar (Bab 1-6), standar dan prosedur lapangan (Bab 7-11), latihan serta studi kasus industri (Bab 12-18).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi konsisten: U untuk ketidakseimbangan, m_c untuk massa koreksi, r_c untuk jari-jari koreksi, theta untuk sudut fase dari tanda acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pelajari keseimbangan statik dan kopel. Langkah 2: kuasai persamaan dua bidang. Langkah 3: terapkan ISO 21940-11 dan metode koefisien pengaruh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sebuah kipas sentrifugal 1.450 rpm, alur buku dimulai dari penentuan grade G6,3, perhitungan U_per, hingga verifikasi massa koreksi. Latihan: sebutkan dua buku batas luar yang tidak dibahas di sini (kunci: ISO 20816 di Buku 33 dan kegagalan rotor di rumpun Kekuatan Material).</p>
  <h4>Batas Cakupan</h4><p>Peta konseptual buku; tidak memuat penurunan rumus baru.</p>
  <h4>Keterkaitan</h4><p>Membuka rangkaian keseluruhan materi Buku 54. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke koefisien pengaruh lapangan tanpa menguasai perbedaan balancing statik dan kopel terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ketidakseimbangan Statik dan Syarat Keseimbangan Satu Bidang</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kondisi pusat massa bergeser sejajar sumbu putar pada rotor tipis atau cakram sempit.</p>
  <details>
  <summary><h3>A. Definisi Ketidakseimbangan Statik dan Uji Rol Pisau</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ciri fisis ketidakseimbangan statik pada rotor diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi keseimbangan statik serta prinsip kerja pengujian gravitasi di atas rel pisau sejajar.</p>
  <h4>Poin bahasan</h4><p>Titik berat selalu berhenti di posisi terendah; kesetimbangan gaya resultan sama dengan nol; keterbatasan uji statik.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat keseimbangan statik: jumlah vektor m_i r_i = 0, sehingga R_G = 0 terhadap sumbu putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: letakkan poros rotor pada rel mendatar berfriksi sangat kecil. Langkah 2: biarkan berputar hingga diam; titik terberat ada di bawah. Langkah 3: tambahkan atau kurangi massa pada sisi berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gila diameternya besar dan tipis diletakkan pada rel pisau; bila diam di sudut sembarang, pusat massa telah berimpit dengan sumbu putar. Latihan: mengapa uji statik gagal mendeteksi kopel murni (kunci: resultan gaya nol sehingga tidak ada torsi gravitasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakseimbangan kopel dua bidang (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Pondasi keseimbangan satu bidang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rotor bebas ketidakseimbangan kopel hanya karena diam seimbang di atas rel pisau statik.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan Vektor Ketidakseimbangan pada Satu Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mengubah beberapa massa eksentrik sebidang menjadi satu vektor resultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah ketidakseimbangan resultan serta massa koreksi satu bidang secara analitik.</p>
  <h4>Poin bahasan</h4><p>Penguraian komponen x dan y; aturan tanda sudut; sudut koreksi 180 derajat berlawanan dari resultan.</p>
  <h4>Definisi &amp; notasi</h4><p>U_x = sum(m_i r_i cos theta_i); U_y = sum(m_i r_i sin theta_i); U_R = hypot(U_x, U_y); theta_c = atan2(U_y, U_x) + 180 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: buat tabel m_i, r_i, theta_i. Langkah 2: hitung m_i r_i cos theta_i dan sin theta_i. Langkah 3: jumlahkan untuk memperoleh U_R dan sudut lawan theta_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: m1 = 80 g (r = 150 mm, 30 deg) dan m2 = 60 g (r = 120 mm, 140 deg) menghasilkan U_R = 11,69 g.m pada 65,4 deg; koreksi di r_c = 180 mm butuh m_c = 65,0 g pada 245,4 deg. Latihan: verifikasi apakah U_x + m_c r_c cos theta_c mendekati nol (kunci: ya, sekitar 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk massa yang terletak pada satu bidang transversal atau cakram sangat tipis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode komponen pada satu bidang. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda kuadran atan2 sehingga sudut koreksi meleset 180 deg ke sisi berat.</p>
  </details>
  <details>
  <summary><h3>C. Metode Poligon Vektor untuk Tiga Massa atau Lebih</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alternatif grafis cepat untuk memeriksa perhitungan analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan balancing satu bidang dengan tiga massa tak seimbang menggunakan poligon vektor tertutup.</p>
  <h4>Poin bahasan</h4><p>Penyusunan vektor ujung ke pangkal; vektor penutup sebagai koreksi; pengecekan konsistensi sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat poligon tertutup: U_A + U_B + U_C + U_K = 0, sehingga U_K = -(U_A + U_B + U_C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar U_A, U_B, dan U_C sesuai skala dan arah. Langkah 2: hubungkan pangkal U_A ke ujung U_C untuk resultan. Langkah 3: balik arah vektor tersebut sebagai koreksi U_K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga massa A (2,0 kg, 0,10 m, 0 deg), B (1,5 kg, 0,12 m, 110 deg), dan C (2,2 kg, 0,08 m, 230 deg) menghasilkan resultan U_R = 0,043 kg.m pada 53,6 deg; koreksi pada 233,6 deg. Latihan: hitung m_K jika r_K = 0,15 m (kunci: 0,28 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan ketelitian analitik untuk toleransi ISO presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Pengecekan silang visual bagi Subbab 2.B. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggambar vektor ketiga dari pusat polar alih-alih ujung ke pangkal saat menyusun poligon tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Rasio Diameter terhadap Lebar (D/b) untuk Satu Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis kapan balancing statik saja masih memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan apakah suatu rotor cukup diseimbangkan satu bidang atau wajib dua bidang.</p>
  <h4>Poin bahasan</h4><p>Rasio geometri D/b; pengaruh lengan aksial terhadap kopel tak seimbang; aturan praktis kecepatan kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria umum industri: balancing satu bidang umumnya memadai bila D/b >= 6 dan putaran kerja rendah hingga sedang (sekitar <= 1.000 rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur diameter luar D dan lebar aksial b rotor. Langkah 2: hitung rasio D/b. Langkah 3: bila D/b < 6 atau putaran tinggi, beralih ke balancing dinamis dua bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gila berdiameter D = 600 mm dan tebal b = 70 mm memiliki D/b = 8,57 >= 6 pada 750 rpm sehingga balancing satu bidang cukup. Latihan: nilai drum konveyor D = 300 mm, b = 900 mm (kunci: D/b = 0,33 < 6, wajib dua bidang).</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis ini tidak berlaku bagi rotor berkecepatan tinggi kelas G2,5 atau G1,0.</p>
  <h4>Keterkaitan</h4><p>Panduan transisi menuju Bab 3. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memakai balancing satu bidang pada drum panjang yang memiliki rasio D/b jauh di bawah 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Balancing Statik dan Pengecekan Kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Mengikat kembali konsep satu bidang sebelum beralih ke ketidakseimbangan kopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil koreksi statik dengan memeriksa kembali residu gaya pada sumbu X dan Y.</p>
  <h4>Poin bahasan</h4><p>Verifikasi dua arah ortogonal; perhitungan sisa eksentrisitas pasca-koreksi; pencatatan sudut acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu U_res = hypot(sum U_x + m_c r_c cos theta_c, sum U_y + m_c r_c sin theta_c); dinyatakan lulus bila U_res <= U_per.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: masukkan kembali massa koreksi ke tabel awal. Langkah 2: hitung residu X dan Y. Langkah 3: bandingkan U_res terhadap batas U_per.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika U_per = 120 g.mm dan pembulatan lubang koreksi menyisakan U_res = 65 g.mm, rotor lulus uji statik. Latihan: hitung persen margin aman untuk kasus tersebut (kunci: 45,8%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian momen kopel dinamis.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian keseimbangan satu bidang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan rotor lulus uji statik tanpa menghitung ulang residu vektor U_res setelah pembulatan gram.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ketidakseimbangan Kopel dan Dinamis</h2></summary>
<p><strong>Catatan:</strong> Memperluas analisis dari satu bidang ke efek aksial yang menimbulkan momen goyang pada bantalan.</p>
  <details>
  <summary><h3>A. Konsep Ketidakseimbangan Kopel Murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi dua massa sama besar berlawanan arah yang terpisah jarak aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung momen kopel tak seimbang dan reaksi berlawanan fase pada dua bantalan.</p>
  <h4>Poin bahasan</h4><p>Resultan gaya sama dengan nol namun resultan momen tidak nol; sifat goyang (wobble) saat berputar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua massa m sama besar di jari-jari r, beda fase 180 deg, jarak aksial d: M_c = m r d omega^2; reaksi bantalan R = M_c / L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan jumlah gaya statik nol. Langkah 2: hitung kopel M_c = m r d omega^2. Langkah 3: bagi dengan bentang bantalan L untuk reaksi R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua massa 50 g pada r = 100 mm berjarak aksial d = 0,50 m (beda fase 180 deg) di 3.000 rpm menghasilkan M_c = 246,7 N.m; pada bantalan L = 0,80 m muncul R = 308,4 N berlawanan fase. Latihan: hitung M_c jika d diubah menjadi 0,25 m (kunci: 123,4 N.m).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas rotor kaku; lendutan poros akibat kopel berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar perbedaan statik dan dinamis. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor jarak aksial d saat menghitung momen kopel atau salah membagi L untuk reaksi bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakseimbangan Quasi-Statik</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan kasus khusus gabungan statik dan kopel yang dapat diatasi satu massa bila posisinya tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi quasi-statik ketika sumbu utama inersia memotong sumbu putar bukan di pusat massa.</p>
  <h4>Poin bahasan</h4><p>Geometri sumbu utama inersia miring; perpotongan pada salah satu bidang ujung; bedanya dengan ketidakseimbangan dinamis umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada quasi-statik, satu massa koreksi pada bidang yang memotong sumbu putar sekaligus menghilangkan gaya dan momen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek lokasi bidang perpotongan sumbu utama inersia dan sumbu putar. Langkah 2: bila perpotongan tepat di pusat massa, ia statik murni; bila di tempat lain, ia quasi-statik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas gantung (overhung) bermassa tak seimbang di satu bidang ujung sering mendekati quasi-statik bila ketidakseimbangan terkonsentrasi di cakram impeler. Latihan: jelaskan mengapa dua bidang tetap dipakai bila cakram tebal (kunci: ada distribusi massa sepanjang sumbu aksial).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konseptual dan pemodelan awal rotor gantung.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi empat tipe ketidakseimbangan. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua ketidakseimbangan kipas gantung dapat diselesaikan selamanya hanya dengan satu bidang koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakseimbangan Dinamis Umum dan Sumbu Utama Inersia</h3></summary>
  <p><strong>Catatan:</strong> Memadukan pergeseran paralel dan kemiringan sumbu utama inersia secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat perlu dan cukup keseimbangan dinamis penuh suatu benda kaku berputar.</p>
  <h4>Poin bahasan</h4><p>Gaya resultan tak nol plus momen kopel tak nol; kedua syarat sum F = 0 dan sum M = 0; tensor inersia dan produk inersia I_xz, I_yz.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan dinamis penuh tercapai bila I_xz = 0, I_yz = 0, dan pusat massa terletak tepat pada sumbu putar (x_G = y_G = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa apakah sumbu putar melalui pusat massa (sum m r = 0). Langkah 2: periksa apakah sum m r z = 0. Langkah 3: koreksi pada dua bidang berbeda untuk memenuhi keduanya sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros silinder berlubang tidak simetris memiliki I_xz tak nol meski pusat massanya di sumbu; saat berputar muncul gaya goyang 1x RPM. Latihan: sebutkan dua syarat skalar agar rotor kaku seimbang dinamis (kunci: jumlah gaya = 0 dan jumlah momen = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap tensor inersia 3D umum di luar sumbu putar tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis Bab 4. Sumber: Beer, Johnston, Cornwell, Self, & Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16 & 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan syarat sum F = 0 sebagai bukti cukup bahwa produk inersia I_xz dan I_yz sudah nol.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Empat Jenis Ketidakseimbangan Rotor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum beda gejala, fase bantalan, dan jumlah bidang koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketidakseimbangan statik, kopel, quasi-statik, dan dinamis dari perilaku fase antar-bantalan.</p>
  <h4>Poin bahasan</h4><p>Statik: sefase (0 deg) di dua bantalan. Kopel: berlawanan fase (180 deg). Dinamis: beda fase sembarang antara 0 dan 180 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>U_statik = U_A + U_B; U_kopel = (U_A - U_B) / 2 pada rotor simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur amplitudo dan fase getaran 1x di bantalan kiri dan kanan. Langkah 2: hitung selisih fase. Langkah 3: klasifikasikan tipe ketidakseimbangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila bantalan kiri 4 mm/s @ 30 deg dan kanan 4 mm/s @ 210 deg (selisih 180 deg), dominan kopel murni. Latihan: klasifikasikan pembacaan kiri 3 mm/s @ 60 deg dan kanan 3 mm/s @ 60 deg (kunci: statik murni).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi sederhana untuk rotor simetris di antara dua tumpuan.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju diagnostik lapangan. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membaca beda fase 180 deg antar-bantalan sebagai ketidakseimbangan statik murni.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Keseimbangan Statik Tidak Menjamin Keseimbangan Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kasus industri ketika rotor lolos uji statik tetapi tetap bergetar hebat saat diputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis bahwa sum F = 0 masih memungkinkan reaksi bantalan besar.</p>
  <h4>Poin bahasan</h4><p>Lengan momen aksial z pada drum panjang; ketergantungan M terhadap omega^2; konsekuensi pada turbin dan rol kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U_1 = -U_2 pada jarak d != 0, maka U_1 + U_2 = 0 tetapi reaksi bantalan R = |U_1| d omega^2 / L != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek rasio D/b dan putaran kerja. Langkah 2: hitung momen kopel potensial dari toleransi penempatan massa. Langkah 3: terapkan balancing dua bidang untuk menolkan kopel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor 80 kg dengan U_sisa 40 g pada 50 mm (2,0 g.m) di n = 1.800 rpm menimbulkan gaya F = 71,1 N bila tidak dikoreksi. Latihan: hitung gaya bila putaran turun separuh ke 900 rpm (kunci: 17,8 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas resonansi struktural rumah bantalan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perlunya Bab 4 (dua bidang). Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira keseimbangan statik otomatis menghilangkan gaya goyang ketika putaran dinaikkan dua kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metode Balancing Dinamis Dua Bidang</h2></summary>
<p><strong>Catatan:</strong> Menyajikan prosedur analitik dan grafis untuk menyeimbangkan rotor kaku pada dua bidang koreksi sembarang.</p>
  <details>
  <summary><h3>A. Pemilihan Dua Bidang Koreksi dan Bidang Acuan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sistem koordinat silinder dan titik acuan momen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lokasi aksial dua bidang koreksi yang aman secara mekanis dan memaksimalkan lengan pemisah.</p>
  <h4>Poin bahasan</h4><p>Pemisahan aksial L_AB yang cukup besar agar massa koreksi kecil; penentuan bidang acuan di A (z = 0); tanda positif sumbu z.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas koreksi berbanding terbalik dengan jarak L_AB: semakin kecil L_AB, semakin besar massa koreksi yang dibutuhkan untuk menolkan kopel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan bidang koreksi A sebagai z = 0. Langkah 2: ukur jarak z_i setiap massa tak seimbang dan jarak L_AB ke bidang B. Langkah 3: pilih jari-jari koreksi r_A dan r_B yang bebas benturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rotor generator panjang 1,2 m, pemilihan bidang koreksi terpisah 0,80 m membutuhkan setengah massa koreksi dibanding pemisahan 0,40 m. Latihan: mengapa kedua bidang koreksi tidak boleh berimpit (kunci: L_AB = 0 menyebabkan pembagian nol, kopel tak dapat dinetralkan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometris flensa atau cincin koreksi.</p>
  <h4>Keterkaitan</h4><p>Persiapan wajib sebelum menyusun persamaan dua bidang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih dua bidang koreksi terlalu berdekatan sehingga lengan L_AB kecil dan massa koreksi membengkak tajam.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Kesetimbangan Gaya dan Momen Dua Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem dua persamaan vektor linear untuk U_A dan U_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan besar dan sudut vektor koreksi U_A dan U_B secara analitik dari data beberapa massa tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Persamaan momen terhadap bidang A untuk mengeliminasi U_A; persamaan gaya untuk mencari U_A; penguraian x dan y.</p>
  <h4>Definisi &amp; notasi</h4><p>U_B = -(1 / L_AB) sum(U_i z_i); U_A = -sum(U_i) - U_B; massa koreksi m_A = |U_A| / r_A dan m_B = |U_B| / r_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: susun tabel m_i, r_i, z_i, theta_i, serta hasil kali U_i z_i. Langkah 2: hitung komponen x dan y dari momen untuk mencari U_B. Langkah 3: substitusi balik ke persamaan gaya untuk U_A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: u1 = 100 g at 150 mm, z=0,10 m, 20 deg dan u2 = 120 g at 120 mm, z=0,30 m, 150 deg dengan L_AB = 0,40 m menghasilkan U_B = 8,87 g.m @ 311,1 deg (m_B = 59,1 g di r=150 mm) dan U_A = 9,35 g.m @ 217,2 deg (m_A = 62,3 g di r=150 mm). Latihan: verifikasi bahwa momen di B terhadap semua vektor sama dengan nol (kunci: selisih pembulatan ~0).</p>
  <h4>Batas Cakupan</h4><p>Berlaku bagi rotor kaku dengan kecepatan jauh di bawah frekuensi kritis.</p>
  <h4>Keterkaitan</h4><p>Inti matematis balancing dua bidang. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan U_i z_i tanpa memperhatikan tanda positif/negatif koordinat aksial z terhadap bidang acuan A.</p>
  </details>
  <details>
  <summary><h3>C. Metode Grafis Poligon Momen dan Gaya (Dalby)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan penyelesaian dua bidang menggunakan diagram kopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil analitik dua bidang dengan konstruksi poligon momen dan poligon gaya.</p>
  <h4>Poin bahasan</h4><p>Poligon momen di bidang acuan A; aturan vektor positif/negatif untuk z negatif; penutupan poligon gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang setiap sisi poligon momen sebanding dengan U_i z_i (kg.m^2); vektor penutupnya mewakili U_B L_AB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambarkan poligon momen terhadap A menurut skala. Langkah 2: ukur vektor penutup untuk menentukan U_B dan sudutnya. Langkah 3: gambarkan poligon gaya termasuk U_B untuk menemukan U_A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus Subbab 4.B, vektor penutup poligon momen memiliki panjang proporsional dengan 3,547 g.m^2 pada arah 311,1 deg. Latihan: bagaimana arah momen bila suatu massa terletak di kiri bidang acuan A (z < 0) (kunci: arah vektor momen dibalik 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Metode grafis kini lebih tepat untuk pengecekan cepat terhadap hitungan komputer.</p>
  <h4>Keterkaitan</h4><p>Pengecekan silang visual bagi Subbab 4.B. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembalikan arah 180 deg pada vektor momen untuk massa yang terletak di belakang bidang acuan (z < 0).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Matriks untuk Perhitungan Spreadsheet dan Python</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan dua bidang agar mudah diotomatisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan sistem kesetimbangan dua bidang ke dalam persamaan matriks 2x2 komponen x dan y.</p>
  <h4>Poin bahasan</h4><p>Format matriks A x = b untuk koordinat x dan y terpisah; pengecekan determinan L_AB tak nol; validasi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>[1, 1; 0, L_AB] [U_Ax; U_Bx] = [-sum U_ix; -sum U_ix z_i], dan identik untuk komponen y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: masukkan daftar massa dalam array atau tabel. Langkah 2: bentuk vektor ruas kanan. Langkah 3: selesaikan matriks dan konversi kembali ke bentuk polar (m, theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan matriks 2x2 di atas, jika z_A = 0,05 m dan z_B = 0,45 m (tidak mulai dari nol), baris kedua menjadi [z_A, z_B]. Latihan: hitung determinan matriks umum untuk bidang di z_A dan z_B (kunci: z_B - z_A).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka perangkat lunak mesin balancing komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dengan otomasi hitung. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Tertukar baris dan kolom saat menyusun matriks 2x2 komponen x dan y untuk koordinat bidang yang tidak mulai dari nol.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kasus Rotor Gantung (Overhung)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika kedua massa atau bidang koreksi berada di luar rentang tumpuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tanda positif dan negatif koordinat aksial z dengan benar pada rotor gantung.</p>
  <h4>Poin bahasan</h4><p>Koordinat z negatif di sisi luar bidang acuan; pembesaran reaksi bantalan akibat efek tuas; kewaspadaan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila bidang koreksi di luar bantalan, rasio (z / L) > 1 sehingga beban bantalan terdekat lebih besar daripada gaya ketidakseimbangan sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan arah +z secara tegas. Langkah 2: beri tanda negatif pada semua posisi di belakang bidang acuan. Langkah 3: jalankan persamaan Subbab 4.B tanpa mengubah rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: impeler kipas gantung berada 0,20 m di luar bantalan kanan sementara jarak antar-bantalan 0,50 m; gaya F = 300 N di impeler menghasilkan reaksi 420 N di bantalan kanan dan 120 N arah balik di bantalan kiri. Latihan: periksa apakah 420 - 120 = 300 N (kunci: ya, seimbang).</p>
  <h4>Batas Cakupan</h4><p>Asumsi poros dan tumpuan tetap kaku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi variasi geometri rotor industri. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan reaksi bantalan rotor gantung selalu lebih kecil dari gaya ketidakseimbangan tanpa memeriksa rasio z/L.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Standar Kualitas Balancing ISO 21940-11</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan kode mutu G menjadi batas ketidakseimbangan residu yang diizinkan (U_per) dalam satuan g.mm.</p>
  <details>
  <summary><h3>A. Arti Fisis Kelas Mutu G (G0,4 hingga G4000)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kecepatan eksentrisitas pusat massa e_per omega.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan nilai G dalam ISO 21940-11 dan membedakannya dari kecepatan getaran casing ISO 20816.</p>
  <h4>Poin bahasan</h4><p>Skala logaritmik rasio 2,5 per tingkat; makna fisis mm/s sebagai kecepatan orbit titik berat; pembaruan dari ISO 1940-1.</p>
  <h4>Definisi &amp; notasi</h4><p>G = e_per * omega (mm/s), dengan e_per dalam mm dan omega dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi jenis mesin dan putaran kerja maksimum. Langkah 2: pilih grade G yang disarankan standar. Langkah 3: catat bahwa G bersifat konstan untuk jenis mesin serupa tanpa bergantung ukuran rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grade G6,3 berarti batas kecepatan pusat massa adalah 6,3 mm/s, sekitar 2,5 kali lebih longgar dari G2,5. Latihan: sebutkan mengapa menuntut G1,0 untuk penghancur batu G16 tidak ekonomis (kunci: biaya dan waktu presisi meningkat tajam tanpa manfaat operasional nyata).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas getaran rumah bantalan ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Standar penerimaan hasil balancing rotor kaku. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan grade G (mm/s kecepatan titik berat) dengan batas getaran casing RMS pada ISO 20816.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung e_per dan U_per dari Massa dan Putaran</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus utama konversi grade G ke toleransi praktis g.mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung eksentrisitas spesifik izin e_per dan ketidakseimbangan residu izin U_per secara presisi.</p>
  <h4>Poin bahasan</h4><p>Konstanta konversi 60.000 / (2 pi) = 9.549,3 (sering dibulatkan 9.550); satuan mikrometer dan g.mm.</p>
  <h4>Definisi &amp; notasi</h4><p>e_per (mikrometer) = (G * 9.549,3) / n (rpm); U_per (g.mm) = e_per * m_kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung e_per dari G dan n_maks. Langkah 2: kalikan dengan massa total rotor m_kg untuk U_per total. Langkah 3: bagi ke bidang koreksi sesuai geometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 45 kg pada 1.500 rpm (G6,3) memiliki e_per = 40,11 mikrometer dan U_per = 1.804,8 g.mm. Turbin 120 kg pada 3.000 rpm (G2,5) memiliki e_per = 7,96 mikrometer dan U_per = 954,9 g.mm. Latihan: hitung U_per untuk penghancur 200 kg pada 600 rpm, G16 (kunci: 50.930 g.mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rotor kaku; rotor fleksibel mengacu ke ISO 21940-12.</p>
  <h4>Keterkaitan</h4><p>Perhitungan wajib pada setiap laporan balancing. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan putaran kerja maksimum n_maks sehingga toleransi U_per terlalu longgar atau terlalu ketat.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Grade G Berdasarkan Jenis Mesin Industri</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aplikasi umum ke kelas mutu yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih grade ISO 21940-11 yang tepat untuk pompa, kipas, motor listrik, turbin, dan spindel presisi.</p>
  <h4>Poin bahasan</h4><p>G16: penghancur dan poros kardanan; G6,3: pompa, kipas, motor umum; G2,5: turbin gas/uap, kompresor; G1,0/G0,4: spindel presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan; pemilihan mengikuti tabel rekomendasi jenis rotor ISO 21940-11.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: klasifikasikan jenis mesin. Langkah 2: periksa apakah ada spesifikasi pabrikan OEM yang lebih ketat (mis. API 610). Langkah 3: tetapkan grade G pada gambar teknik lengkap dengan n_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spindel mesin perkakas 5 kg pada 6.000 rpm (G1,0) hanya mengizinkan e_per = 1,59 mikrometer dan U_per = 7,96 g.mm. Latihan: grade apa yang lazim untuk kipas sentrifugal komersial (kunci: G6,3).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan ketentuan kontrak khusus industri migas (API 610/612).</p>
  <h4>Keterkaitan</h4><p>Panduan praktis spesifikasi gambar teknik. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menuntut kelas presisi G1,0 pada mesin kasar kelas G16 tanpa alasan teknis yang sepadan.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi U_per ke Dua Bidang Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Membagi toleransi total secara proporsional terhadap lokasi pusat massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ketidakseimbangan residu per bidang pada rotor simetris maupun asimetris.</p>
  <h4>Poin bahasan</h4><p>Pembagian 50/50 untuk rotor simetris; pembagian proporsional untuk rotor asimetris berdasarkan jarak ke masing-masing bidang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bidang A dan B dengan jarak masing-masing d_A dan d_B dari pusat massa: U_per,A = U_per * (d_B / L_AB), U_per,B = U_per * (d_A / L_AB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung U_per total. Langkah 2: ukur posisi pusat massa terhadap bidang koreksi. Langkah 3: terapkan proporsi lengan terbalik agar toleransi tetap adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kipas 28 kg, 1.450 rpm (G6,3), U_per total = 1.161,7 g.mm; bila simetris, masing-masing bidang memperoleh 580,9 g.mm. Latihan: jika pusat massa lebih dekat ke A (d_A = 0,2 m, d_B = 0,6 m), hitung persen U_per untuk bidang A (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rotor kaku dua bidang di antara tumpuan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5.B untuk implementasi dua bidang. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membagi U_per selalu 50/50 pada rotor asimetris yang pusat massanya jauh lebih dekat ke salah satu bidang.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah U_per Menjadi Batas Massa pada Jari-Jari Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan target timbangan kerja bagi teknisi bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa berat sisa maksimum yang diizinkan pada radius koreksi r_c tertentu.</p>
  <h4>Poin bahasan</h4><p>Hubungan m_per = U_per / r_c; dampak jari-jari besar pada kemudahan pencapaian toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>m_per (gram) = U_per (g.mm) / r_c (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil U_per per bidang. Langkah 2: ukur radius koreksi r_c sebenarnya. Langkah 3: bagi U_per dengan r_c untuk memperoleh gram batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa G6,3 dengan U_per per bidang = 902,4 g.mm dan r_c = 120 mm, batas massa residu adalah 7,52 g. Latihan: berapa batas massa bila r_c diperbesar menjadi 240 mm (kunci: 3,76 g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengikatan bobot sementara atau permanen (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjembatani standar ISO dengan eksekusi bengkel. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memakai radius nominal luar rotor saat menghitung m_per padahal lubang koreksi berada di radius lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengukuran Fase, Amplitudo, dan Referensi Sudut</h2></summary>
<p><strong>Catatan:</strong> Memastikan konvensi pengukuran sudut fase yang konsisten sebelum memulai balancing lapangan.</p>
  <details>
  <summary><h3>A. Pengertian Sudut Fase dan Tanda Acuan (Tachometer/Keyphasor)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hubungan waktu antara pulsa satu kali per putaran dan puncak getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan memplot sudut fase getaran 1x RPM secara konsisten pada diagram polar.</p>
  <h4>Poin bahasan</h4><p>Sinyal 1x referensi (pita reflektif atau alur pasak); arah putaran rotor; perbedaan konvensi phase lag dan phase lead.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fase phi adalah selisih waktu delta_t antara pulsa referensi dan puncak gelombang 1x dikalikan 360/T derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pasang pita reflektif pada poros. Langkah 2: catat arah putaran dari sisi pandang tetap. Langkah 3: tetapkan satu konvensi sudut (selalu berlawanan arah putaran untuk pelacak berat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika periode putaran 40 ms dan puncak getaran tertinggal 10 ms setelah pulsa, sudut lag adalah 90 deg. Latihan: berapa sudut lag jika keterlambatan 5 ms pada 1.500 rpm (kunci: 45 deg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail instalasi perangkat keras sensor akselerometer.</p>
  <h4>Keterkaitan</h4><p>Kunci mencegah kesalahan pemasangan bobot koreksi. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan posisi pita reflektif atau sudut pandang pengamat di tengah-tengah rangkaian run uji.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Sudut Berlawanan Arah Putaran</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembalikan lokasi koreksi 180 derajat atau pencerminan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi sudut fisik pada rotor berdasarkan pembacaan alat ukur fase lag.</p>
  <h4>Poin bahasan</h4><p>Aturan tangan dan pandang satu arah (mis. dari sisi penggerak ke yang digerakkan); penomoran sudut 0, 90, 180, 270 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konvensi phase lag, angka sudut pada rotor bertambah berlawanan arah putaran dari pita reflektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: beri tanda 0 deg di pita reflektif. Langkah 2: tandai kelipatan 45 atau 90 deg berlawanan arah putar. Langkah 3: jaga posisi pengamat tetap sama sepanjang uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor berputar searah jarum jam saat dilihat dari depan; tanda 90 deg berada 90 deg berlawanan jarum jam dari titik 0 deg. Latihan: ke mana arah penomoran bila rotor berputar berlawanan jarum jam (kunci: searah jarum jam).</p>
  <h4>Batas Cakupan</h4><p>Konvensi dapat berbeda antar merek alat, wajib dicek manual masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan galat paling sering di lapangan. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menandai sudut rotor searah putaran padahal alat ukur memakai konvensi phase lag berlawanan arah putaran.</p>
  </details>
  <details>
  <summary><h3>C. Filter Sinkron 1x RPM dan Syarat Kestabilan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan data amplitudo dan fase benar-benar berasal dari ketidakseimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan pembacaan getaran layak dipakai untuk menghitung massa uji dan koreksi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan komponen 1x dari derau harmonik lain; syarat kestabilan fase (+/- 5 deg) dan pengulangan amplitudo.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas data baik jika fluktuasi fase kecil selama beberapa siklus rata-rata dan kecepatan putar konstan (variasi < 1%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tunggu suhu dan putaran mesin stabil. Langkah 2: ambil rata-rata beberapa siklus pada filter 1x. Langkah 3: bila fase melompat-lompat liar, hentikan balancing dan periksa kelonggaran mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan 6,2; 6,3; dan 6,2 mm/s dengan fase 41, 40, dan 42 deg dinyatakan stabil. Latihan: bolehkah balancing diteruskan bila fase berubah dari 30 deg ke 140 deg tanpa mengubah bobot (kunci: tidak, periksa kelonggaran atau resonansi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis diagnosis kerusakan bantalan atau misalignment (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Gerbang mutu data sebelum masuk Bab 7. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mencatat data fase ketika kecepatan putar masih berubah-ubah atau terdapat kelonggaran mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Heavy Spot dan High Spot</h3></summary>
  <p><strong>Catatan:</strong> Membedakan posisi massa berat aktual dari posisi simpangan getaran puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa fase lag bergeser saat putaran mendekati atau melewati kecepatan kritis.</p>
  <h4>Poin bahasan</h4><p>Heavy spot (massa berat); high spot (puncak getaran sensor); pengaruh rasio frekuensi omega/omega_n dan redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Jauh di bawah kritis: lag mendekati 0 deg; tepat di kritis: lag sekitar 90 deg; jauh di atas kritis: lag mendekati 180 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ketahui apakah mesin di bawah atau di atas kecepatan kritis. Langkah 2: gunakan bobot uji (trial weight) untuk mengukur sudut lag aktual sistem tanpa menebak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa kaku berkerja jauh di bawah kritis biasanya memiliki sudut lag kecil antara heavy spot dan high spot akibat redaman struktur. Latihan: mengapa kita tetap wajib melakukan trial run meski teori memprediksi lag 0 deg (kunci: redaman dan elastisitas fondasi selalu menggeser fase sistem nyata).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan fungsi transfer getaran orde dua secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Dasar fisis metode koefisien pengaruh. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menebak sudut koreksi langsung 180 deg dari high spot tanpa memperhitungkan pergeseran fase akibat redaman.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kopling, Pasak, dan Setengah Pasak (Half-Key)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi massa saat rotor dilepas dan dipasang kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konvensi setengah pasak ISO 21940-32 saat menyeimbangkan rotor berpasak di bengkel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan full-key, no-key, dan half-key; menghindari ketidakseimbangan baru akibat kesalahan pasak.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa setengah pasak kira-kira mengisi tepat separuh tinggi alur pasak di poros tanpa menonjol ke hub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek dokumen rotor apakah diseimbangkan dengan half-key (standar ISO). Langkah 2: gunakan kunci setengah terukur selama spin di mesin balancing. Langkah 3: catat konvensi pasak pada laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasak baja 10x8x50 mm bermassa sekitar 31 g; bila rotor diseimbangkan tanpa pasak lalu dipasang pasak penuh, muncul ketidakseimbangan baru ~15 g di radius poros. Latihan: mengapa sebagian besar pabrik modern memilih half-key (kunci: agar poros dan hub dapat dipertukarkan secara independen).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan praktis mekanis tanpa uji kekuatan pasak.</p>
  <h4>Keterkaitan</h4><p>Mencegah ketidakseimbangan rakitan di lokasi. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menyeimbangkan poros dengan pasak penuh padahal kopling terpasang dirancang untuk konvensi setengah pasak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Balancing Lapangan Satu Bidang: Metode Koefisien Pengaruh</h2></summary>
<p><strong>Catatan:</strong> Melakukan penyeimbangan langsung pada mesin terpasang menggunakan vektor kompleks dan bobot uji.</p>
  <details>
  <summary><h3>A. Pemilihan Besar dan Lokasi Massa Uji (Trial Weight)</h3></summary>
  <p><strong>Catatan:</strong> Memilih massa uji yang cukup mengubah getaran tanpa membahayakan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perkiraan massa uji awal yang aman dan efektif menghasilkan pergeseran vektor minimal 30 persen.</p>
  <h4>Poin bahasan</h4><p>Aturan 30% perubahan amplitudo atau 30 deg perubahan fase; perkiraan dari gaya 0,1 kali berat rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan praktis aman: m_T (gram) <= (0,1 * W_rotor * g) / (r_c * omega^2) yang menghasilkan gaya uji <= 10% berat rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur berat rotor dan radius koreksi. Langkah 2: hitung batas aman gaya uji (5-10% berat rotor). Langkah 3: pastikan pemasangan mekanis kuat sebelum menghidupkan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kipas ringan 30 kg pada 1.500 rpm (omega = 157,1 rad/s) dan r = 0,20 m, batas 10% berat (29,4 N) memberi m_T maks sekitar 6 g. Latihan: apa akibatnya jika m_T terlalu kecil (kunci: perubahan vektor tenggelam oleh derau pengukuran).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan keselamatan penguncian bobot putar.</p>
  <h4>Keterkaitan</h4><p>Langkah kritis sebelum eksekusi run kedua. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang massa uji terlalu besar hingga gaya uji membahayakan bantalan, atau terlalu kecil hingga tertutup derau.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Koefisien Pengaruh Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hubungan linear antara massa pada rotor dan getaran di bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor koefisien pengaruh alpha dan vektor koreksi W dari data run awal dan run uji.</p>
  <h4>Poin bahasan</h4><p>Vektor awal O, vektor gabungan O+T, vektor efek T = (O+T) - O; persamaan linear kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha = ((O+T) - O) / T; W = -O / alpha = -O * T / ((O+T) - O).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: rekam vektor O (amplitudo dan fase awal). Langkah 2: pasang bobot uji T dan rekam O+T pada kecepatan sama. Langkah 3: hitung efek T_eff = (O+T) - O, lalu bagi -O oleh alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: O = 8,0 mm/s @ 40 deg, T = 12 g @ 0 deg, dan O+T = 10,5 mm/s @ 95 deg memberi W = 10,88 g pada sudut 77,1 deg. Latihan: bila arah rotasi pengukuran sama, apakah bobot uji dilepas sebelum memasang W (kunci: ya, bila W dihitung terhadap kondisi awal tanpa T).</p>
  <h4>Batas Cakupan</h4><p>Asumsi sistem linear dan berulang pada kecepatan uji tetap.</p>
  <h4>Keterkaitan</h4><p>Algoritma inti balancing lapangan satu bidang. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Lupa melepas bobot uji T sebelum memasang bobot koreksi W yang dihitung terhadap baseline awal O.</p>
  </details>
  <details>
  <summary><h3>C. Penyelesaian Grafis Lingkaran dan Segitiga Vektor</h3></summary>
  <p><strong>Catatan:</strong> Memberi pemahaman visual untuk verifikasi hitungan bilangan kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan koreksi satu bidang di kertas polar tanpa kalkulator bilangan kompleks.</p>
  <h4>Poin bahasan</h4><p>Plot vektor O dan O+T dari titik asal; tarik vektor T_eff; skala rasio panjang dan putar sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa |W| / |T| = |O| / |T_eff|; sudut geser beta adalah sudut dari vektor T_eff menuju vektor -O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar O dan O+T dari pusat polar. Langkah 2: tarik garis dari ujung O ke ujung O+T (itulah T_eff). Langkah 3: ukur panjang dan sudut putarnya terhadap -O untuk menentukan W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data Subbab 7.B, panjang O adalah 8,0, rasio |O|/|T_eff| dikali 12 g memberi 10,88 g. Latihan: mengapa vektor koreksi diputar searah sudut dari T_eff ke -O (kunci: agar pengaruh massa koreksi tepat meniadakan vektor O).</p>
  <h4>Batas Cakupan</h4><p>Ketelitian terbatas oleh skala gambar manual.</p>
  <h4>Keterkaitan</h4><p>Pengecekan cepat terhadap galat tanda kalkulator. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Salah mengukur arah sudut putar antara vektor efek T_eff dan vektor lawan -O pada diagram polar.</p>
  </details>
  <details>
  <summary><h3>D. Run Pemangkasan (Trim Run) dan Verifikasi Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menangani residu kecil akibat non-linearitas atau pembulatan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi lanjutan (trim) bila getaran pasca-koreksi pertama masih sedikit di atas target.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ulang koefisien pengaruh alpha yang sudah diketahui; penjumlahan massa akhir; kriteria berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>W_trim = -O_residu / alpha; massa akhir merupakan jumlah vektor W_1 + W_trim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan mesin dengan W_1 terpasang dan rekam O_residu. Langkah 2: jika sudah cukup rendah, selesai. Langkah 3: jika belum, hitung W_trim dengan alpha sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan data O2 = 6,0 @ 120 deg, T2 = 15 g @ 30 deg, dan O2+T2 = 4,5 @ 175 deg diperoleh W2 = 17,90 g @ 77,2 deg. Latihan: berapa putaran ekstra dibutuhkan bila koefisien pengaruh sudah tersimpan (kunci: cukup 1 trim run tambahan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria zona getaran penerimaan ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Prosedur penyempurnaan di lapangan. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Melakukan trim run dengan mengubah RPM uji sehingga koefisien pengaruh alpha lama menjadi tidak sah.</p>
  </details>
  <details>
  <summary><h3>E. Pemecahan Masalah Data Run Uji yang Buruk</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa hasil koreksi justru memperbesar getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penyebab kegagalan metode koefisien pengaruh seperti salah tanda sudut atau kelonggaran.</p>
  <h4>Poin bahasan</h4><p>Tanda fase terbalik; bobot uji terlalu kecil; perubahan kecepatan antar-run; pengaruh termal poros melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika getaran justru naik dengan sudut berlawanan, periksa apakah sudut koreksi dipasang 180 deg terbalik atau arah putar terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa konsistensi RPM di semua run. Langkah 2: cek ulang tanda sudut dan posisi pita reflektif. Langkah 3: pastikan tidak ada benda lepas atau baut fondasi kendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas yang dibersihkan setengah bagian menempel debu kembali selama uji akan membuat O berubah sendiri. Latihan: sebutkan dua syarat wajib sebelum percaya hasil perhitungan alpha (kunci: perubahan amplitudo/fase signifikan dan putaran tetap stabil).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis getaran non-linear kompleks.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kegagalan operasional di lapangan. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah iterasi koreksi padahal fase run awal melompat liar akibat baut fondasi kendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Balancing Lapangan Dua Bidang: Matriks Koefisien Pengaruh</h2></summary>
<p><strong>Catatan:</strong> Memperluas metode koefisien pengaruh ke rotor panjang dengan efek silang (cross-effect) antar-bidang.</p>
  <details>
  <summary><h3>A. Konsep Pengaruh Langsung dan Pengaruh Silang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bobot di bidang 1 turut mengubah getaran di bantalan 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model linear 2x2 yang menghubungkan dua vektor massa koreksi dengan dua pembacaan bantalan.</p>
  <h4>Poin bahasan</h4><p>Koefisien pengaruh langsung (alpha_11, alpha_22) dan silang (alpha_12, alpha_21); tiga kali putaran pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor hasil: V_1 = O_1 + alpha_11 W_1 + alpha_12 W_2; V_2 = O_2 + alpha_21 W_1 + alpha_22 W_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur O_1 dan O_2 secara simultan. Langkah 2: pasang bobot uji T_1 di bidang 1, ukur V_1A dan V_2A. Langkah 3: lepas T_1, pasang T_2 di bidang 2, ukur V_1B dan V_2B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika memasang T_1 di kiri membuat getaran kiri berubah 3 mm/s dan kanan berubah 1,2 mm/s, terdapat efek silang 40% yang wajib dimasukkan matriks. Latihan: berapa kali minimal mesin dijalankan untuk balancing dua bidang koefisien pengaruh penuh (kunci: 3 run uji plus 1 run verifikasi).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila respons kedua bantalan linear dan stabil.</p>
  <h4>Keterkaitan</h4><p>Fondasi balancing rotor panjang di lokasi. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh silang (cross-effect) antar-bantalan pada rotor panjang dengan dua bidang terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Keempat Elemen Matriks [alpha]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksplisit tiap elemen koefisien pengaruh kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung alpha_11, alpha_21, alpha_12, dan alpha_22 dari tiga set pembacaan getaran lapangan.</p>
  <h4>Poin bahasan</h4><p>Selisih vektor terhadap kondisi awal O_1 dan O_2; konversi ke satuan (mm/s)/g pada sudut tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_11 = (V_1A - O_1)/T_1; alpha_21 = (V_2A - O_2)/T_1; alpha_12 = (V_1B - O_1)/T_2; alpha_22 = (V_2B - O_2)/T_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kurangkan O_1 dan O_2 dari data uji 1 lalu bagi dengan T_1. Langkah 2: kurangkan O_1 dan O_2 dari data uji 2 lalu bagi dengan T_2. Langkah 3: susun ke dalam matriks kompleks 2x2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila T_1 = 20 g @ 0 deg mengubah bantalan 1 sebesar 4,0 @ 60 deg, maka alpha_11 = 0,20 (mm/s)/g @ 60 deg. Latihan: mengapa T_1 harus dilepas sebelum memasang T_2 pada prosedur standar ini (kunci: agar efek T_2 terisolasi langsung terhadap baseline awal).</p>
  <h4>Batas Cakupan</h4><p>Prosedur penjumlahan bobot (tanpa melepas T_1) memakai rumus modifikasi selisih run berurutan.</p>
  <h4>Keterkaitan</h4><p>Langkah komputasi inti dua bidang lapangan. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan T_1 terpasang saat mengukur uji T_2 ketika memakai rumus selisih langsung terhadap baseline awal.</p>
  </details>
  <details>
  <summary><h3>C. Inversi Matriks 2x2 untuk Menemukan W_1 dan W_2</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem linear kompleks dengan aturan Cramer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bobot koreksi W_1 dan W_2 yang menolkan V_1 dan V_2 secara simultan.</p>
  <h4>Poin bahasan</h4><p>Determinan kompleks D = alpha_11 alpha_22 - alpha_12 alpha_21; kondisi pengkondisian matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>W_1 = (alpha_12 O_2 - alpha_22 O_1) / D; W_2 = (alpha_21 O_1 - alpha_11 O_2) / D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung determinan D. Langkah 2: pastikan |D| tidak mendekati nol (tidak singular). Langkah 3: hitung W_1 dan W_2 lalu ubah ke bentuk polar (gram dan derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada matriks diagonal (alpha_12 = alpha_21 = 0), rumus di atas otomatis tereduksi menjadi W_1 = -O_1/alpha_11 dan W_2 = -O_2/alpha_22. Latihan: apa artinya bila determinan D mendekati nol (kunci: kedua bidang koreksi tidak saling bebas secara efektif atau lokasi sensor buruk).</p>
  <h4>Batas Cakupan</h4><p>Pemecahan lebih dari dua bidang (rotor fleksibel) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan solusi tertutup siap pakai di spreadsheet. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan inversi matriks ketika nilai determinan D mendekati nol akibat lokasi sensor buruk.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Dekomposisi Statik-Kopel di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi iterasi pada rotor simetris dengan memisahkan mode sefase dan berlawanan fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan pendekatan vektor rata-rata (statik) dan vektor selisih (kopel) pada dua bantalan.</p>
  <h4>Poin bahasan</h4><p>Vektor statik S = (V_1 + V_2)/2; vektor kopel K = (V_1 - V_2)/2; koreksi terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rotor simetris: koreksi statik dipasang sefase di kedua bidang, koreksi kopel dipasang 180 deg berlawanan di kedua bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pisahkan pembacaan awal menjadi S dan K. Langkah 2: selesaikan komponen dominan lebih dulu dengan sepasang bobot uji. Langkah 3: rapikan komponen tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kiri 6 @ 0 deg dan kanan 6 @ 180 deg, maka S = 0 dan K = 6 @ 0 deg sehingga cukup uji kopel. Latihan: hitung S dan K untuk kiri 4 @ 0 deg dan kanan 2 @ 0 deg (kunci: S = 3 @ 0 deg, K = 1 @ 0 deg).</p>
  <h4>Batas Cakupan</h4><p>Paling efektif pada rotor yang bentuk dan penyangganya simetris.</p>
  <h4>Keterkaitan</h4><p>Alternatif praktis di lapangan selain matriks penuh. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan dekomposisi statik-kopel simetris pada rotor dengan kekakuan penyangga kiri-kanan sangat timpang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi dan Pencatatan Dua Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menutup prosedur lapangan dengan standar dokumentasi yang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun catatan laporan balancing dua bidang mencakup data mentah, matriks koefisien, dan hasil akhir.</p>
  <h4>Poin bahasan</h4><p>Perekaman data RPM, suhu, beban, tanda sudut, bobot terpasang, serta residu akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan nilai matriks [alpha] mesin tersebut; pada perawatan berikutnya koreksi dapat dihitung hanya dengan satu run awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: catat nilai O, T, V akhir, dan RPM. Langkah 2: foto atau sketsa posisi sudut bobot permanen. Langkah 3: arsipkan matriks [alpha] di log pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arsip matriks [alpha] kipas ID fan memangkas waktu henti (downtime) balancing tahunan dari 4 jam menjadi di bawah 1 jam. Latihan: sebutkan satu syarat agar matriks arsip tetap sah dipakai (kunci: struktur penyangga dan kekakuan bantalan tidak berubah).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelaporan zona ISO 20816 (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Praktik terbaik teknik perawatan mesin. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat apakah koefisien pengaruh tersimpan diukur pada kondisi suhu dan putaran beban penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teknik Koreksi Massa: Penambahan, Pengurangan, dan Pemecahan Sudut</h2></summary>
<p><strong>Catatan:</strong> Menerapkan hasil hitungan vektor ke modifikasi fisik rotor secara aman dan akurat.</p>
  <details>
  <summary><h3>A. Pemecahan Vektor Koreksi ke Dua Sudut Tetap (Weight Splitting)</h3></summary>
  <p><strong>Catatan:</strong> Membagi satu bobot target pada sudut sembarang ke dua lubang baut atau bilah terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen massa w_1 dan w_2 pada dua sudut tetap yang mengapit sudut target.</p>
  <h4>Poin bahasan</h4><p>Kasus sudu kipas, lubang flensa, atau pelat berindeks; aturan sinus dan komponen x-y.</p>
  <h4>Definisi &amp; notasi</h4><p>w_1 cos theta_1 + w_2 cos theta_2 = W cos theta_t; w_1 sin theta_1 + w_2 sin theta_2 = W sin theta_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih dua posisi tetap terdekat yang mengapit sudut target theta_t. Langkah 2: selesaikan persamaan komponen 2x2. Langkah 3: pastikan w_1 dan w_2 bernilai positif (atau kurangi jika negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target 30 g.cm @ 45 deg dipecah ke sudu 0 deg dan 120 deg memberi w_1 = 33,46 g.cm dan w_2 = 24,49 g.cm. Latihan: cek apakah sudut target wajib berada di antara theta_1 dan theta_2 agar kedua bobot positif (kunci: ya, dengan rentang kurang dari 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kekuatan las atau ulir baut koreksi (milik Buku 06/07).</p>
  <h4>Keterkaitan</h4><p>Sangat sering dipakai pada kipas dan motor listrik. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memilih dua sudut pengapit yang berjarak >= 180 deg sehingga salah satu massa hasil pemecahan bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi dengan Pengurangan Massa (Pengeboran dan Gerinda)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman lubang bor untuk menghilangkan massa tertentu pada sisi berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman pengeboran pada baja atau aluminium untuk mencapai pengurangan massa yang tepat.</p>
  <h4>Poin bahasan</h4><p>Sudut pengurangan = sudut heavy spot (berlawanan 180 deg dari lokasi penambahan); volume silinder lubang bor.</p>
  <h4>Definisi &amp; notasi</h4><p>h = m_kurang / (rho * pi * d^2 / 4); perhatikan koreksi volume ujung mata bor kerucut bila lubang dangkal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan massa yang perlu dibuang pada posisi berat. Langkah 2: pilih diameter bor aman tanpa melemahkan penampang. Langkah 3: hitung kedalaman h dan periksa terhadap ketebalan dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuang 15 g dari cakram baja (rho = 7,85 g/cm^3) memakai bor diameter 10 mm membutuhkan kedalaman h = 24,3 mm. Latihan: berapa kedalaman jika memakai dua lubang 10 mm berdekatan (kunci: 12,2 mm tiap lubang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktor konsentrasi tegangan akibat lubang (milik Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Teknik permanen standar pada roda gila dan cakram rotor. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengebor pada sudut koreksi penambahan (bukan sudut heavy spot 180 deg berlawanan) ketika mengurangi massa.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi dengan Penambahan Massa Permanen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keandalan jangka panjang penempatan bobot tambah pada putaran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penambahan massa (baut, las titik, penjepit, atau dempul epoksi khusus) sesuai jenis rotor.</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal pada bobot koreksi sendiri; pentingnya penimbangan pasca-las; distribusi radius.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika radius berubah dari r_1 ke r_2, massa koreksi disesuaikan m_2 = m_1 * (r_1 / r_2) agar nilai m r tetap sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan permukaan bersih dan bebas kerak. Langkah 2: hitung gaya sentrifugal bobot m_c r_c omega^2 untuk memastikan keamanan ikatan. Langkah 3: verifikasi kembali setelah pengelasan atau pengencangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bobot 10 g pada r = 200 mm di 3.000 rpm mengalami gaya sentrifugal 197 N (~20 kgf) sehingga wajib terikat kuat. Latihan: jika lokasi pindah ke r = 250 mm, berapa massa penggantinya (kunci: 8 g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail prosedur pengelasan struktural (milik Teknik Produksi).</p>
  <h4>Keterkaitan</h4><p>Menjaga keselamatan operasi setelah balancing selesai. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gaya sentrifugal bobot tambah saat memilih jenis perekat atau baut pengunci pada RPM tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Radius dan Toleransi Sudut Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur sensitivitas residu terhadap kesalahan penempatan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar ketidakseimbangan residu yang timbul akibat selisih sudut pemasangan bobot delta_theta.</p>
  <h4>Poin bahasan</h4><p>Rumus jarak tali busur antara vektor target dan vektor aktual; syarat ketelitian busur.</p>
  <h4>Definisi &amp; notasi</h4><p>U_residu = 2 U sin(delta_theta / 2), atau mendekati U * delta_theta (radian) untuk sudut kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bandingkan toleransi residu U_per dengan massa koreksi U. Langkah 2: hitung sudut izin delta_theta_maks = 2 arcsin(U_per / (2 U)). Langkah 3: tandai lokasi dengan akurasi lebih ketat dari batas itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika U = 1.000 g.mm meleset 6 deg (0,1047 rad), muncul residu 104,7 g.mm. Latihan: berapa derajat kesalahan sudut maksimum agar residu <= 50 g.mm untuk U = 1.000 g.mm (kunci: 2,86 deg).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kesalahan sudut murni dengan magnitudo massa tepat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa ketelitian protraktor penting pada G2,5. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengukur lokasi bobot koreksi secara kira-kira tanpa menghitung batas kesalahan sudut delta_theta izin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Keselamatan Fisik Koreksi Rotor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemeriksaan wajib sebelum rotor dikembalikan ke operasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada bahaya mekanis akibat modifikasi massa pada rotor.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan jarak bebas (clearance); penguncian baut; keseimbangan termal; pembersihan geram bor dan percikan las.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan; checklist bersifat biner lulus/tahan sebelum start-up.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: lepas semua bobot uji sementara. Langkah 2: verifikasi torsi baut koreksi dan bersihkan area kerja. Langkah 3: lakukan putaran manual satu siklus penuh untuk cek bebas gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah klip uji sementara yang tertinggal di belakang sudu akan menggandakan getaran setelah start-up. Latihan: sebutkan satu alasan mekanis mengapa bor tidak boleh diletakkan terlalu dekat alur pasak (kunci: dapat memicu retak dan melemahkan kekuatan penampang).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan SOP keselamatan pabrik (LOTO).</p>
  <h4>Keterkaitan</h4><p>Penutup praktik modifikasi fisik rotor. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan klip bobot uji sementara atau geram pengeboran di permukaan rotor sebelum start-up.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Ringkasan dan Katalog Kesalahan Umum</h2></summary>
<p><strong>Catatan:</strong> Merangkum rumus inti, perbandingan metode, dan kesalahan klasik sebagai acuan cepat.</p>
  <details>
  <summary><h3>A. Tabel Perbandingan Balancing Statik vs. Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan syarat, jumlah bidang, dan aplikasi kedua pendekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode balancing secara cepat berdasarkan geometri, kecepatan, dan toleransi rotor.</p>
  <h4>Poin bahasan</h4><p>Ringkasan D/b, jumlah bidang, sensitivitas kopel, biaya mesin, dan tipikal grade G.</p>
  <h4>Definisi &amp; notasi</h4><p>Statik: sum F = 0, satu bidang, D/b >= 6. Dinamis: sum F = 0 dan sum M = 0, dua bidang, D/b < 6 atau putaran tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: baca nilai D/b dan n_maks. Langkah 2: cocokkan dengan kelas G ISO. Langkah 3: tentukan apakah satu bidang atau dua bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gila motor pemotong lambat (D/b = 9, 600 rpm) cukup statik; rotor motor induksi 3.000 rpm (D/b = 0,8) wajib dinamis. Latihan: kategorikan impeller pompa bertingkat (kunci: dinamis dua bidang, bahkan fleksibel bila di atas kritis).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan metode rotor kaku.</p>
  <h4>Keterkaitan</h4><p>Referensi ringkas Bab 2 hingga Bab 5. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memilih balancing statik pada rotor lebar berkecepatan tinggi hanya demi menghemat biaya bengkel.</p>
  </details>
  <details>
  <summary><h3>B. Lembar Rumus Inti Balancing Satu dan Dua Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua persamaan operasional pada satu tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakses rumus gaya, ISO 21940-11, koefisien pengaruh, dan weight splitting tanpa salah satuan.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi satuan wajib: rpm ke rad/s, g.mm ke kg.m, mikrometer ke mm.</p>
  <h4>Definisi &amp; notasi</h4><p>F = U omega^2; e_per = (G * 9549,3)/n; U_per = e_per * m_kg; alpha = ((O+T)-O)/T; W = -O/alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa konsistensi satuan sebelum memasukkan angka. Langkah 2: pilih rumus sesuai konteks bengkel atau lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cepat: U_per untuk 45 kg pada 1.500 rpm G6,3 langsung terverifikasi 1.804,8 g.mm. Latihan: sebutkan konstanta konversi dari mm/s dan rpm ke mikrometer (kunci: 9.549,3).</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat rumus balancing fleksibel modal.</p>
  <h4>Keterkaitan</h4><p>Ringkasan operasional lintas bab. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan cm dan mm dalam rumus e_per = (G * 9549,3)/n sehingga hasil meleset satu orde magnitudo.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Klasik: Tertukarnya Satuan g.mm, g.cm, dan kg.m</h3></summary>
  <p><strong>Catatan:</strong> Mencegah galat faktor sepuluh hingga satu juta pada hitungan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memperbaiki kesalahan satuan sebelum memasang bobot koreksi.</p>
  <h4>Poin bahasan</h4><p>1 kg.m = 1.000.000 g.mm; 1 g.cm = 10 g.mm; 1 mikrometer = 1 g.mm/kg.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu gunakan SI murni (kg, m, rad/s) untuk gaya dalam newton, dan gunakan g.mm untuk toleransi ISO 21940-11.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: beri label satuan pada setiap angka. Langkah 2: lakukan cek dimensi sebelum hasil akhir. Langkah 3: konversi kembali hanya pada tahap pelaporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan 2.000 g.mm sebagai 2.000 kg.m akan membesar satu juta kali. Latihan: konversi 0,0045 kg.m ke satuan g.mm (kunci: 4.500 g.mm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat numerik.</p>
  <h4>Keterkaitan</h4><p>Katalog kesalahan utama. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai U dalam g.mm langsung ke rumus gaya newton F = U omega^2 tanpa dibagi 1.000.000.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Klasik: Arah Sudut dan Lupa Melepas Bobot Uji</h3></summary>
  <p><strong>Catatan:</strong> Mengulas dua sumber kesalahan paling sering terjadi pada teknisi pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala bila bobot uji masih tertinggal atau arah sudut terbalik.</p>
  <h4>Poin bahasan</h4><p>Arah searah vs berlawanan putaran; tanda 180 deg pada pembuangan vs penambahan massa; pencampuran konvensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika bobot uji T dibiarkan terpasang sementara rumus berasumsi dilepas, vektor hasil akan memiliki galat sebesar -T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: beri tanda warna berbeda antara bobot uji dan permanen. Langkah 2: buat catatan eksplisit di lembar kerja apakah T dilepas atau dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan bobot koreksi pada sisi berat (bukan 180 deg berlawanan) menggandakan amplitudo getaran 1x RPM. Latihan: bila ingin membuang massa di sisi berat, apakah sudutnya sama atau berlawanan dengan sisi penambahan (kunci: berlawanan 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan prosedur lapangan.</p>
  <h4>Keterkaitan</h4><p>Menghindari iterasi sia-sia. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan getaran setelah koreksi berarti bobot kurang besar, padahal sudut pemasangan terbalik 180 deg.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Klasik: Mengira Semua Getaran 1x Berasal dari Unbalance</h3></summary>
  <p><strong>Catatan:</strong> Menghindari balancing berulang yang tidak menyentuh akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan gejala non-unbalance yang juga memunculkan komponen frekuensi 1x RPM.</p>
  <h4>Poin bahasan</h4><p>Poros bengkok, eksentrisitas puli/kopling, kelonggaran struktural, resonansi pada kecepatan kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Balancing hanya dapat menghilangkan ketidakseimbangan massa m e; tidak dapat meluruskan poros bengkok atau mengencangkan baut fondasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa runout poros dan keselarasan kopling sebelum balancing lapangan. Langkah 2: pastikan fondasi kokoh. Langkah 3: baru jalankan prosedur uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan runout poros 0,15 mm akan terus bergetar 1x RPM meski diseimbangkan di mesin bengkel. Latihan: sebutkan satu pemeriksaan cepat sebelum balancing lapangan (kunci: periksa kekencangan baut fondasi dan kelonggaran mekanis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur koreksi alignment atau perbaikan poros bengkok (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Penutup katalog kesalahan umum. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan balancing ulang pada pompa yang bergetar 1x RPM akibat poros bengkok atau kopling miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aplikasi pada Rotor Turbin</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip balancing dinamis presisi tinggi pada rotor turbin uap dan gas.</p>
  <details>
  <summary><h3>A. Karakteristik Rotor Turbin dan Kelas Mutu G2,5</h3></summary>
  <p><strong>Catatan:</strong> Memahami tuntutan presisi tinggi pada turbin berkecepatan putar 3.000 hingga 3.600 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi residu rotor turbin kaku dan batas eksentrisitas mikron.</p>
  <h4>Poin bahasan</h4><p>Massa besar, putaran tinggi, sensitivitas gaya kuadratik; tuntutan G2,5 ISO 21940-11.</p>
  <h4>Definisi &amp; notasi</h4><p>U_per = (2,5 * 9.549,3 * m_kg) / n_rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan massa rotor dan putaran kerja maksimum. Langkah 2: hitung e_per dan U_per dengan G2,5. Langkah 3: bagi ke bidang koreksi ujung depan dan belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor turbin uap 1.200 kg pada 3.000 rpm (G2,5) memiliki e_per = 7,96 mikrometer dan U_per = 9.549 g.mm total. Latihan: hitung U_per bila turbin bekerja di 3.600 rpm (kunci: 7.958 g.mm).</p>
  <h4>Batas Cakupan</h4><p>Rotor turbin panjang fleksibel yang melewati kritis merujuk ke ISO 21940-12.</p>
  <h4>Keterkaitan</h4><p>Studi aplikasi energi. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan toleransi G6,3 pompa umum pada rotor turbin uap/gas kecepatan tinggi kelas G2,5.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan Bidang Koreksi pada Cincin Akhir dan Cakram</h3></summary>
  <p><strong>Catatan:</strong> Memilih lokasi modifikasi yang tidak mengganggu profil aerodinamis sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian massa koreksi pada alur cincin keseimbangan standar turbin.</p>
  <h4>Poin bahasan</h4><p>Alur T-slot pada cincin ujung; menghindari pengurangan massa pada akar sudu; simetri termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Weight splitting berlaku sepanjang alur cincin atau deretan baut cakram sesuai Subbab 9.A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi alur cincin penyeimbang resmi OEM. Langkah 2: hitung bobot pada alur tanpa menyentuh sudu kerja. Langkah 3: pastikan bobot terpasang terkunci mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alur cincin berjari-jari 400 mm untuk koreksi 4.000 g.mm hanya membutuhkan massa 10 g. Latihan: mengapa modifikasi sudu langsung dilarang (kunci: merusak geometri aliran fluida dan kekuatan akar sudu).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis aliran termodinamika turbin.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis industri pembangkit. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengebor atau menggerinda langsung permukaan sudu turbin sehingga merusak profil aerodinamis dan kekuatan akar.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Ekspansi Termal dan Busur Termal Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran vektor 1x seiring kenaikan temperatur operasi turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa run uji turbin wajib dilakukan pada kondisi stabil termal (heat-soaked).</p>
  <h4>Poin bahasan</h4><p>Pemanasan tidak merata (thermal bow); perubahan sementara vektor O; stabilisasi suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Balancing dingin di bengkel perlu dikonfirmasi trim-balance saat panas bila muncul selisih termal terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: lakukan pemanasan perlahan dan seragam sebelum mencatat O. Langkah 2: ulangi pembacaan tiap 15 menit hingga vektor 1x berhenti bergeser. Langkah 3: mulai uji koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor turbin yang diam lama dalam posisi melengkung sementara membutuhkan putaran lambat (turning gear) agar lurus sebelum diuji. Latihan: apa akibat balancing saat rotor belum stabil termal (kunci: bobot koreksi melawan lengkungan sementara, bukan unbalance permanen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan termal rotor (milik Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Faktor operasional khas mesin bersuhu tinggi. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengambil data run uji turbin saat poros masih melengkung sementara (thermal bow) sebelum stabil suhu.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Kondisi Setelah Overhaul dan Pergantian Sudu</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan keseimbangan saat komponen berputar diservis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan penimbangan pasangan sudu (moment weighing) sebelum pemasangan ulang.</p>
  <h4>Poin bahasan</h4><p>Distribusi berat sudu secara diametral berlawanan; pencatatan momen m*r tiap sudu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangkan dua sudu dengan momen m r terdekat tepat 180 deg berlawanan untuk meminimalkan ketidakseimbangan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: timbang momen setiap sudu pengganti. Langkah 2: urutkan dan distribusikan pasangan berlawanan di cakram. Langkah 3: lanjutkan dengan balancing dua bidang dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sudu selisih massa 4 g pada r = 500 mm menimbulkan ketidakseimbangan awal 2.000 g.mm bila tak dipasangkan. Latihan: apakah moment weighing menggantikan spin balancing akhir (kunci: tidak, tetap diperlukan verifikasi dinamis akhir).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup aspek massa dan momen putar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan dengan balancing dinamis. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang sudu pengganti secara acak tanpa menimbang momen m*r untuk distribusi pasangan berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Penerimaan Rotor Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menutup kasus turbin dengan verifikasi residual terhadap batas G2,5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh residu di tiap bidang koreksi memenuhi spesifikasi pabrikan dan ISO.</p>
  <h4>Poin bahasan</h4><p>Pengecekan residu terhadap U_per; pencatatan indeks putaran 180 deg pada mandrel.</p>
  <h4>Definisi &amp; notasi</h4><p>Lulus apabila U_res,A <= U_per,A dan U_res,B <= U_per,B pada putaran referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: verifikasi hasil akhir. Langkah 2: uji putar balik bila memakai mandrel uji. Langkah 3: arsipkan sertifikat keseimbangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika U_per per bidang turbin 1.200 kg adalah 4.775 g.mm dan residu A = 2.100 g.mm serta B = 1.950 g.mm, rotor lulus dengan margin aman > 55%. Latihan: hitung margin aman bidang A (kunci: 56,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji overspeed struktur rotor.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus turbin. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan margin residu terhadap U_per masing-masing bidang sebelum menutup rumah turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi pada Kompresor dan Pompa Sentrifugal</h2></summary>
<p><strong>Catatan:</strong> Menerapkan penyeimbangan satu dan dua bidang pada rotor fluida industri.</p>
  <details>
  <summary><h3>A. Pemilihan Grade G6,3 vs. G2,5 pada Impeler Pompa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan toleransi pompa air komersial dan pompa proses kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan grade G dan U_per impeler pompa berdasarkan putaran dan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Standar ISO 21940-11 (G6,3 untuk pompa standar, G2,5 untuk proses kimia cepat/API 610).</p>
  <h4>Definisi &amp; notasi</h4><p>U_per = (G * 9.549,3 * m_kg) / n_rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan massa impeler dan kecepatan nominal. Langkah 2: pilih G6,3 atau G2,5. Langkah 3: tentukan apakah cukup satu bidang (D/b >= 6) atau dua bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: impeler baja 18 kg pada 2.950 rpm (G2,5) memiliki U_per = 145,7 g.mm total. Latihan: berapa U_per bila dipakai G6,3 (kunci: 367,1 g.mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kavitasi atau profil hidraulik sudu pompa.</p>
  <h4>Keterkaitan</h4><p>Aplikasi industri utilitas dan proses. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memakai grade G2,5 pada pompa lumpur komersial yang secara operasional cepat aus dan cukup G6,3.</p>
  </details>
  <details>
  <summary><h3>B. Penyeimbangan Impeler Berpunggung Tertutup (Shrouded)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan teknik pembuangan massa yang aman tanpa merusak aliran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penggerindaan kontur lebar pada selubung belakang impeler.</p>
  <h4>Poin bahasan</h4><p>Menghindari lubang bor tajam yang memicu erosi; menjaga ketebalan dinding minimum selubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa terbuang = rho * luas * tebal rata-rata lapisan gerinda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tandai busur sisi berat pada back shroud luar. Langkah 2: gerinda merata sepanjang busur sesuai massa target. Langkah 3: cek ulang di mesin balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuang 8 g baja pada busur 100 mm x 20 mm membutuhkan kedalaman gerinda rata-rata ~0,51 mm. Latihan: mengapa gerinda kontur lebih baik daripada lubang bor dalam pada pompa lumpur (kunci: menghindari pusaran erosi lokal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis erosi fluida atau kekuatan struktur shroud.</p>
  <h4>Keterkaitan</h4><p>Teknik bengkel khusus pompa. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membuat lubang bor dalam pada selubung impeler yang memicu erosi pusaran fluida lokal.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakseimbangan Akibat Endapan dan Erosi Impeler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran bertahap kondisi keseimbangan pompa selama masa pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kebutuhan pembersihan penuh sebelum melakukan balancing ulang di lapangan.</p>
  <h4>Poin bahasan</h4><p>Kerak garam, endapan padat, erosi tidak simetris; risiko balancing di atas kotoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila endapan tidak merata rontok sesudah balancing, bobot koreksi justru menciptakan ketidakseimbangan baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bersihkan seluruh kerak dan endapan dari saluran sudu. Langkah 2: periksa keausan fisik dinding. Langkah 3: baru jalankan proses penyeimbangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endapan 30 g di satu kantong sudu berjari-jari 150 mm menghasilkan 4.500 g.mm, sering kali jauh melampaui U_per. Latihan: apa tindakan pertama bila pompa limbah tiba-tiba bergetar 1x RPM setelah servis (kunci: periksa dan bersihkan sumbatan pada impeler).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemeliharaan pelapisan tahan korosi.</p>
  <h4>Keterkaitan</h4><p>Pelajaran penting bagi teknisi operasi pabrik. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Melakukan balancing di atas kerak atau endapan lumpur yang sewaktu-waktu dapat terlepas saat operasi.</p>
  </details>
  <details>
  <summary><h3>D. Kompresor Sentrifugal Bertingkat pada Mandrel Uji</h3></summary>
  <p><strong>Catatan:</strong> Menangani toleransi rakitan dan runout mandrel pada rotor majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi galat mandrel uji menggunakan pemeriksaan indeks 180 derajat.</p>
  <h4>Poin bahasan</h4><p>Aturan runout mandrel <= 0,013 mm; pencabutan dan pemutaran rotor 180 deg di mandrel untuk memisahkan unbalance mandrel.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor rotor murni = (V_0 - V_180) / 2; vektor mandrel = (V_0 + V_180) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: uji rotor pada posisi 0 deg di mandrel, catat V_0. Langkah 2: lepas dan putar rotor 180 deg pada mandrel, catat V_180. Langkah 3: pisahkan vektor rotor asli dari galat mandrel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika V_0 = 50 @ 0 deg dan V_180 = 30 @ 0 deg (efek balik), galat mandrel adalah 40 g.mm dan unbalance rotor asli 10 g.mm. Latihan: bagaimana cara membuktikan mandrel sendiri sudah seimbang (kunci: V_0 tepat berlawanan 180 deg dengan V_180).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian aerodinamika kompresor.</p>
  <h4>Keterkaitan</h4><p>Teknik kontrol kualitas bengkel presisi tinggi. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Tidak melakukan indeks putaran 180 deg pada mandrel sehingga kesalahan mandrel ikut terkompensasi ke impeler.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Balancing Rotor Fluida</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cek akhir sebelum pompa atau kompresor dipasang kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan batas residu dan konsistensi pemasangan kopling serta pasak.</p>
  <h4>Poin bahasan</h4><p>Pengecekan U_res terhadap ISO 21940-11, half-key ISO 21940-32, dan kelonggaran lubang pasak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan rasio clearence hub terhadap poros tidak menyebabkan pergeseran eksentrisitas melebihi e_per.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek ukuran lubang dan poros terhadap e_per. Langkah 2: konfirmasi konvensi pasak. Langkah 3: catat sertifikat akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa G2,5 dengan e_per = 8 mikrometer, celah radial poros longgar 0,05 mm langsung menyumbang 25 mikrometer eksentrisitas rakitan (> 3 kali batas). Latihan: bagaimana mencegah pergeseran eksentrisitas saat pemasangan hub (kunci: gunakan toleransi suaian pas seperti H7/h6 atau selubung tirus konsentris).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi gambar teknik umum (milik CAD/Gambar Teknik).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pompa dan kompresor. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah suaian longgar poros-hub yang dapat menciptakan eksentrisitas melebihi e_per pasca-rakitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi pada Roda Gila dan Kipas Industri</h2></summary>
<p><strong>Catatan:</strong> Menerapkan penyeimbangan satu dan dua bidang pada rotor berdiameter besar dan inersia tinggi.</p>
  <details>
  <summary><h3>A. Karakteristik Roda Gila dan Balancing Statik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rasio D/b besar pada roda gila tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi dan kedalaman pengeboran koreksi pada roda gila besi cor.</p>
  <h4>Poin bahasan</h4><p>Kepadatan besi cor kelabu ~7,2 g/cm^3; penentuan apakah satu bidang memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>h = m_kurang / (rho_cast_iron * pi * d^2 / 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung D/b dan putaran maksimum. Langkah 2: tentukan U_per sesuai grade G6,3 atau G16. Langkah 3: hitung jumlah dan kedalaman lubang bor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gila 40 kg, D = 500 mm, b = 60 mm (D/b = 8,3) pada 1.000 rpm G6,3 memiliki U_per = 2.406 g.mm; di radius 220 mm batas massa adalah 10,9 g. Latihan: berapa kedalaman bor 12 mm pada besi cor (7,2 g/cm^3) untuk membuang 12 g (kunci: ~14,7 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kapasitas energi kinetik roda gila (milik Buku 57).</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik balancing satu bidang. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kerapatan baja (7,85 g/cm^3) untuk menghitung kedalaman bor roda gila besi cor (7,2 g/cm^3).</p>
  </details>
  <details>
  <summary><h3>B. Balancing Kipas Blower Dua Bidang dengan Celah Lebar</h3></summary>
  <p><strong>Catatan:</strong> Menangani impeler blower lebar dengan rasio b/D >= 0,20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan dua bidang dan pembagian koreksi di pelat depan dan belakang.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dua cincin ujung atau pelat samping; penentuan berat uji kecil yang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan matriks koefisien pengaruh 2x2 (Bab 8) karena kedua sisi kipas memiliki pengaruh silang kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi rasio lebar b/D. Langkah 2: siapkan titik pasang bobot di pelat belakang dan depan. Langkah 3: jalankan tiga run lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas blower berdiameter 1.000 mm dan lebar 450 mm (D/b = 2,22 < 6) wajib diseimbangkan dua bidang dinamis. Latihan: bila kipas sudah di-balancing di pabrik tetapi bergetar saat dipasang di poros motor, periksa apa terlebih dulu (kunci: konsentrisitas hub/bore dan kekencangan set-screw).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan aerodinamika kipas.</p>
  <h4>Keterkaitan</h4><p>Aplikasi HVAC dan exhaust industri. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menyeimbangkan impeler blower lebar hanya di satu pelat samping tanpa mengoreksi komponen kopelnya.</p>
  </details>
  <details>
  <summary><h3>C. Weight Splitting pada Bilah Kipas Berjumlah Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan koreksi pada jumlah bilah seperti 7, 9, atau 11 bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi dan massa koreksi pada bilah terdekat untuk sudut antar-bilah bukan pembagi bulat 360 derajat.</p>
  <h4>Poin bahasan</h4><p>Sudut antar-bilah 360/N; aplikasi sistem komponen dua sudut terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N = 9 bilah, jarak antar-bilah tepat 40 deg; setiap target sudut selalu diapit oleh selisih sudut <= 40 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: beri nomor 1 sampai N berlawanan arah putar. Langkah 2: cari dua bilah pengapit sudut target. Langkah 3: hitung bobot w_1 dan w_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas 9 bilah dengan target koreksi 25 g @ 60 deg diapit bilah 2 (40 deg) dan bilah 3 (80 deg), memberi distribusi simetris w_1 = w_2 = 13,3 g. Latihan: cek jumlah 13,3 cos(-20) + 13,3 cos(20) (kunci: 25,0 g tepat).</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila radius pasang koreksi di setiap bilah seragam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9.A pada kipas nyata. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membagi bobot koreksi rata ke dua bilah pengapit tanpa mempertimbangkan jarak sudut target ke masing-masing bilah.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan Kekuatan dan Keselamatan Kipas Putar Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah terlepasnya bobot koreksi akibat gaya sentrifugal tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya radial pada bobot tambah las atau klip penjepit di kipas industri.</p>
  <h4>Poin bahasan</h4><p>F_c = m_c r_c omega^2; bahaya korosi pada klip pegas kipas luar ruangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan faktor keamanan pengikat terhadap gaya sentrifugal jauh di atas beban puncak operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_c bobot koreksi pada kecepatan maksimum (termasuk overspeed). Langkah 2: pilih pengelasan penuh atau baut pengunci positif. Langkah 3: lindungi las dari karat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bobot 40 g di radius 450 mm pada 1.500 rpm mengalami gaya sentrifugal 444 N (~45 kgf). Latihan: berapa gaya bila kecepatan kipas naik 20% saat uji (kunci: 640 N, naik 44%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan las struktural AWS.</p>
  <h4>Keterkaitan</h4><p>Keselamatan operasi kipas besar. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kekuatan klip bobot koreksi kipas hanya dari berat statisnya tanpa gaya sentrifugal overspeed.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Perawatan Kipas dan Roda Gila</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab aplikasi rotor berdiameter besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda perlunya balancing ulang berkala pada kipas berdebu.</p>
  <h4>Poin bahasan</h4><p>Jadwal inspeksi kebersihan sudu; pencegahan ketidakseimbangan mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan pembersihan merata seluruh sudu sebelum memutuskan penambahan bobot koreksi baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: inspeksi visual endapan. Langkah 2: bersihkan bila tak merata. Langkah 3: uji ulang amplitudo 1x sebelum modifikasi massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembersihan rutin bulanan kipas semen menghemat banyak pekerjaan balancing ulang di lapangan. Latihan: mengapa membersihkan hanya separuh bilah berbahaya (kunci: menciptakan ketidakseimbangan besar seketika).</p>
  <h4>Batas Cakupan</h4><p>Panduan perawatan dasar non-spesifik merek.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 13. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan debu hanya pada sisi yang mudah dijangkau sehingga menciptakan ketidakseimbangan baru yang besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Bank Soal Terbimbing: Statik dan ISO 21940-11</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan tangan secara berjenjang untuk keseimbangan satu bidang dan toleransi ISO.</p>
  <details>
  <summary><h3>A. Soal 1: Resultan Ketidakseimbangan Tiga Massa</h3></summary>
  <p><strong>Catatan:</strong> Latihan analitik penjumlahan vektor sebidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung U_R, sudut heavy spot, dan massa koreksi pada radius tertentu.</p>
  <h4>Poin bahasan</h4><p>Penguraian komponen x dan y, penjumlahan, atan2 kuadran penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>U_x = sum(m r cos theta); U_y = sum(m r sin theta); theta_koreksi = atan2(U_y, U_x) + 180 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung komponen tiap massa. Langkah 2: jumlahkan. Langkah 3: konversi ke magnitudo dan sudut koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: m1 = 50 g (r=100 mm, 0 deg), m2 = 40 g (r=120 mm, 90 deg), m3 = 30 g (r=100 mm, 210 deg). Jawab: U_x = 5.000 + 0 - 2.598 = 2.402 g.mm; U_y = 0 + 4.800 - 1.500 = 3.300 g.mm; U_R = 4.082 g.mm @ 53,9 deg. Koreksi di r = 160 mm: 25,5 g @ 233,9 deg.</p>
  <h4>Batas Cakupan</h4><p>Satu bidang rotor kaku saja.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 2. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjumlahkan nilai magnitudo m*r tanpa menguraikannya ke komponen x dan y terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Evaluasi Gaya Sentrifugal Sebelum dan Sesudah Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan beban radial bantalan akibat ketidakseimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan gaya radial setelah residu turun di bawah U_per.</p>
  <h4>Poin bahasan</h4><p>F = U omega^2 dengan satuan SI konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen penurunan gaya sama dengan persen penurunan ketidakseimbangan pada putaran tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_awal. Langkah 2: hitung F_akhir dari U_residu. Langkah 3: hitung persen reduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: cakram dengan U_awal = 4.000 g.mm diseimbangkan menjadi U_residu = 250 g.mm pada 2.400 rpm (omega = 251,3 rad/s). Jawab: F_awal = 0,004 * 251,3^2 = 252,6 N; F_akhir = 15,8 N; reduksi gaya 93,8%.</p>
  <h4>Batas Cakupan</h4><p>Abaikan gaya berat statik rotor.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 1 dan 2. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persen reduksi gaya menggunakan rasio kecepatan yang berbeda antara kondisi awal dan akhir.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Penentuan U_per ISO 21940-11 untuk Motor Listrik</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat konversi grade G ke gram di radius koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung e_per, U_per total, U_per per bidang, dan batas massa pada radius kerja.</p>
  <h4>Poin bahasan</h4><p>ISO 21940-11 grade G2,5 untuk motor listrik >= 950 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>e_per = (G * 9549,3) / n; U_per = e_per * m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung e_per. Langkah 2: hitung U_per. Langkah 3: bagi dua untuk dua bidang simetris dan bagi dengan r_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: rotor motor 60 kg, 2.950 rpm, G2,5, dua bidang simetris, r_c = 95 mm. Jawab: e_per = 8,09 mikrometer; U_per = 485,6 g.mm total (242,8 g.mm/bidang); batas massa per bidang = 2,56 g.</p>
  <h4>Batas Cakupan</h4><p>Rotor kaku.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 5. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi U_per total dengan dua saat menentukan batas toleransi per bidang pada rotor motor simetris.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Pengecekan Galat Sudut Pemasangan Bobot</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas kesalahan sudut pemasangan agar tetap lulus ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan toleransi posisi busur saat memasang bobot koreksi.</p>
  <h4>Poin bahasan</h4><p>U_res = 2 U sin(delta_theta / 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan jarak tali busur atau pendekatan radian untuk sudut kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: substitusi U dan U_per. Langkah 2: pecahkan delta_theta. Langkah 3: ubah ke mm busur pada radius r_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: koreksi 30 g pada r_c = 150 mm (U = 4.500 g.mm) memiliki batas residu U_per = 300 g.mm. Jawab: sin(dt/2) = 300/9000 = 0,0333; dt = 3,82 deg; panjang busur toleransi = 10,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Asumsi massa tepat 30 g tanpa galat timbangan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 9.D. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai sudut derajat langsung dalam pendekatan U_res = U * delta_theta tanpa mengubahnya ke radian.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Kedalaman Bor Koreksi pada Material Aluminium</h3></summary>
  <p><strong>Catatan:</strong> Latihan konversi massa koreksi ke dimensi lubang bor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman bor pada cakram aluminium (rho = 2,70 g/cm^3).</p>
  <h4>Poin bahasan</h4><p>Volume silinder V = pi d^2 h / 4.</p>
  <h4>Definisi &amp; notasi</h4><p>h = m / (rho * A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung luas lingkaran dalam cm^2. Langkah 2: hitung h dalam cm lalu ubah ke mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: membuang 9,0 g pada rotor aluminium dengan bor diameter 12 mm. Jawab: A = pi * 0,6^2 = 1,131 cm^2; h = 9,0 / (2,70 * 1,131) = 2,95 cm = 29,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Lubang buta standar; abaikan ujung kerucut bor.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 9.B. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter bor dalam milimeter ke rumus luas penampang ketika massa jenis memakai satuan g/cm^3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bank Soal Terbimbing: Dinamis Dua Bidang dan Lapangan</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan kesetimbangan momen dua bidang serta vektor kompleks lapangan.</p>
  <details>
  <summary><h3>A. Soal 1: Balancing Dua Bidang dengan Dua Massa Eksentrik</h3></summary>
  <p><strong>Catatan:</strong> Latihan penuh tabel U_i dan U_i z_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan U_A, U_B, dan massa koreksi pada bidang A dan B.</p>
  <h4>Poin bahasan</h4><p>Penggunaan acuan z = 0 di bidang A.</p>
  <h4>Definisi &amp; notasi</h4><p>U_B = -(1/L_AB) sum(U_i z_i); U_A = -sum(U_i) - U_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung komponen U_i z_i. Langkah 2: dapatkan U_B. Langkah 3: dapatkan U_A dari persamaan gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: L_AB = 0,50 m; m1 = 0,20 kg (r=0,10 m, z=0,10 m, 0 deg); m2 = 0,15 kg (r=0,12 m, z=0,35 m, 90 deg). Jawab: U_Bx = -0,004 kg.m, U_By = -0,0126 kg.m -> U_B = 0,0132 kg.m @ 252,4 deg. U_Ax = -0,016 kg.m, U_Ay = -0,0054 kg.m -> U_A = 0,0169 kg.m @ 198,6 deg.</p>
  <h4>Batas Cakupan</h4><p>Rotor kaku.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada ruas kanan persamaan kesetimbangan momen terhadap bidang acuan A.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Reaksi Bantalan dari Kopel Murni</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban dinamis berlawanan fase pada dua bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar dan beda fase gaya reaksi akibat pasangan massa berlawanan.</p>
  <h4>Poin bahasan</h4><p>M_c = m r d omega^2; R = M_c / L.</p>
  <h4>Definisi &amp; notasi</h4><p>Reaksi bantalan selalu sama besar dan berlawanan fase 180 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung omega. Langkah 2: hitung kopel M_c. Langkah 3: bagi dengan jarak bantalan L.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: dua massa 40 g pada r = 150 mm terpisah d = 0,30 m pada 1.800 rpm (omega = 188,5 rad/s), jarak bantalan L = 0,75 m. Jawab: M_c = 0,04 * 0,15 * 0,30 * 188,5^2 = 63,96 N.m; R_A = R_B = 85,3 N (beda fase 180 deg).</p>
  <h4>Batas Cakupan</h4><p>Abaikan massa poros sendiri.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung reaksi bantalan hanya dari satu massa kopel tanpa jarak pemisah aksial d.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Koefisien Pengaruh Satu Bidang</h3></summary>
  <p><strong>Catatan:</strong> Latihan bilangan kompleks lapangan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung alpha dan vektor koreksi W dari dua kali pengukuran getaran.</p>
  <h4>Poin bahasan</h4><p>O, T, O+T -> alpha = ((O+T)-O)/T -> W = -O/alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi pembagian bilangan kompleks dalam bentuk polar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah O dan O+T ke bentuk Kartesius. Langkah 2: kurangkan untuk T_eff. Langkah 3: bagi -O oleh alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: O = 10 @ 30 deg, T = 20 g @ 90 deg, O+T = 12 @ 75 deg. Jawab: T_eff = (3,11-8,66) + j(11,59-5,00) = -5,55 + j6,59 = 8,62 @ 130,1 deg; alpha = 0,431 @ 40,1 deg; W = 23,2 g @ 169,9 deg.</p>
  <h4>Batas Cakupan</h4><p>Satu bidang kecepatan konstan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 7. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan magnitudo O+T dengan O secara skalar tanpa menguraikannya sebagai vektor kompleks.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Weight Splitting pada Enam Lubang Flensa</h3></summary>
  <p><strong>Catatan:</strong> Membagi koreksi ke lubang baut berindeks 60 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa baut koreksi di dua lubang terdekat.</p>
  <h4>Poin bahasan</h4><p>Lubang berjarak 60 deg: 0, 60, 120, 180, 240, 300 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem persamaan komponen dua sudut pengapit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi lubang pengapit sudut target. Langkah 2: hitung w_1 dan w_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: target W = 20 g @ 20 deg di antara lubang 0 deg dan 60 deg. Jawab: w_2 = 20 sin(20)/sin(60) = 7,90 g; w_1 = 20 cos(20) - 7,90 cos(60) = 14,84 g.</p>
  <h4>Batas Cakupan</h4><p>Radius semua lubang sama.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 9.A. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengambil dua lubang flensa yang tidak mengapit sudut target sehingga memerlukan pengurangan massa di salah satu lubang.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Dekomposisi Vektor Statik dan Kopel Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber getaran utama pada rotor simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan komponen statik (S) dan kopel (K) dari pembacaan kiri-kanan.</p>
  <h4>Poin bahasan</h4><p>S = (V_1 + V_2)/2; K = (V_1 - V_2)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi penjumlahan dan pengurangan vektor dua bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah V_1 dan V_2 ke komponen x-y. Langkah 2: hitung S dan K. Langkah 3: bandingkan magnitudonya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: V_1 = 5,0 @ 0 deg dan V_2 = 3,0 @ 180 deg. Jawab: S = (5 - 3)/2 = 1,0 @ 0 deg; K = (5 - (-3))/2 = 4,0 @ 0 deg; ketidakseimbangan didominasi kopel (4:1).</p>
  <h4>Batas Cakupan</h4><p>Rotor simetris di antara dua tumpuan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 8.D. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dominansi ketidakseimbangan statik padahal komponen kopel (V_1 - V_2)/2 jauh lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Desain Rotor Awal untuk Meminimalkan Ketidakseimbangan</h2></summary>
<p><strong>Catatan:</strong> Merancang geometri, toleransi pemesinan, dan fitur koreksi sejak tahap gambar teknik.</p>
  <details>
  <summary><h3>A. Pengaruh Toleransi Konsentrisitas dan Runout Hub</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gambar teknik mekanis dengan batas e_per ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas eksentrisitas geometris maksimum agar perakitan tidak melanggar G-grade.</p>
  <h4>Poin bahasan</h4><p>Radial clearance vs eksentrisitas pusat massa; nilai TIR (Total Indicator Reading).</p>
  <h4>Definisi &amp; notasi</h4><p>TIR maksimum sekitar 2 kali eksentrisitas pusat massa e_maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung e_per dari G dan n_maks. Langkah 2: tetapkan alokasi sebagian e_per untuk suaian poros-hub. Langkah 3: tentukan toleransi H7/h6 atau selubung tirus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila e_per = 15 mikrometer, celah radial poros 0,04 mm dapat menghabiskan seluruh anggaran toleransi tanpa ada unbalance rotor sendiri. Latihan: mengapa TIR lebih mudah diukur di bengkel dibanding e (kunci: dapat dibaca langsung dengan dial indicator).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas GD&T menyeluruh (milik Gambar Teknik).</p>
  <h4>Keterkaitan</h4><p>Menghindari masalah balancing dari hulu desain. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi balancing hanya 'G2.5' pada gambar teknik tanpa mencantumkan putaran kerja maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Geometris dan Pemrosesan Pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi ketidakseimbangan bawaan dari bahan mentah cor atau tempa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi permukaan yang wajib dibubut penuh (fully machined) pada rotor cepat.</p>
  <h4>Poin bahasan</h4><p>Poros berlubang pasak ganda, sirip pendingin genap/simetris, pemusatan pusat berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap fitur asimetris yang tidak terhindarkan harus diimbangi fitur lawan atau kantong koreksi terencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa semua fitur yang tidak simetri putar pada model CAD. Langkah 2: tambahkan pembubutan penuh bila putaran tinggi. Langkah 3: cek pusat massa model 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan luar roda gila coran yang tidak dibubut dapat menyimpan ketebalan dinding beda 2 mm, menyumbang ribuan g.mm ketidakseimbangan awal. Latihan: sebutkan satu cara menekan unbalance bawaan pada puli cor (kunci: bubut penuh diameter luar dan muka samping).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur CAD pemodelan 3D.</p>
  <h4>Keterkaitan</h4><p>Best practice manufaktur rotor. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan permukaan luar coran roda gila kecepatan tinggi tidak dibubut sehingga menyimpan ketebalan dinding timpang.</p>
  </details>
  <details>
  <summary><h3>C. Penyediaan Kantong atau Flensa Koreksi Sejak Awal</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan penyeimbangan di bengkel maupun di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang bos, cincin, atau bidang bor khusus yang aman untuk koreksi massa.</p>
  <h4>Poin bahasan</h4><p>Penentuan jari-jari koreksi besar untuk mengurangi massa bobot; akses mudah tanpa membongkar rumah mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>M_c berbanding terbalik dengan r_c; semakin besar r_c yang dirancang, semakin kecil massa koreksi yang dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: sediakan bidang rata dengan ketebalan ekstra untuk pengeboran atau alur baut. Langkah 2: beri tanda referensi sudut 0 deg permanen. Langkah 3: cantumkan spesifikasi G dan n_maks di blok judul gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan alur baut terindeks 12 lubang di sekeliling impeler memotong waktu balancing lapangan lebih dari setengah. Latihan: mengapa keterangan grade G saja di gambar teknik tanpa RPM tidak lengkap (kunci: karena U_per tidak dapat dihitung tanpa n_maks).</p>
  <h4>Batas Cakupan</h4><p>Aspek geometri fungsional dasar saja.</p>
  <h4>Keterkaitan</h4><p>Desain ramah perawatan (Design for Maintainability). Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kantong koreksi terlalu dekat sumbu putar sehingga membutuhkan massa bobot tambah yang sangat besar.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Komponen Secara Terpisah vs. Terakit</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi balancing pada rangkaian poros, kopling, dan impeler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan komponen diseimbangkan sendiri dan kapan wajib dirakit penuh (assembly balance).</p>
  <h4>Poin bahasan</h4><p>Balancing komponen individual memakai half-key; trim balancing akhir pada rakitan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap toleransi komponen menjumlah secara vektor (sering diperkirakan RSS) pada rakitan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: seimbangkan tiap komponen besar secara terpisah dengan standar half-key. Langkah 2: rakit dengan perhatian penuh pada posisi pasak. Langkah 3: lakukan verifikasi atau trim balance pada putaran kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kopling fleksibel G6,3 dan rotor motor G2,5 yang masing-masing bagus tetap dapat menimbulkan getaran bila baut kopling dipasang tidak seragam. Latihan: apa tujuan balancing assembly setelah overhaul penuh (kunci: mengoreksi akumulasi celah rakitan dan pasak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kopling fleksibel.</p>
  <h4>Keterkaitan</h4><p>Strategi manufaktur mesin berputar. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memasang komponen yang diseimbangkan terpisah tanpa menjaga posisi alur pasak setengah (half-key) seragam.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Spesifikasi Gambar Teknik untuk Balancing</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format penulisan standar di blok catatan gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persyaratan balancing lengkap tanpa menimbulkan ambiguitas bagi vendor.</p>
  <h4>Poin bahasan</h4><p>Empat unsur wajib: standar (ISO 21940-11), kelas mutu (G), putaran kerja (n_maks), dan metode (satu/dua bidang + half-key).</p>
  <h4>Definisi &amp; notasi</h4><p>Format ringkas: Dynamic Balance per ISO 21940-11, Grade G6.3 at n_max = 1500 rpm, two-plane, half-key convention.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih grade G. Langkah 2: cantumkan n_maks. Langkah 3: sebutkan satu atau dua bidang dan lokasi bidang koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi di atas langsung memungkinkan vendor menghitung U_per = 6.015 g.mm untuk rotor 150 kg tanpa bolak-balik bertanya. Latihan: unsur wajib apa yang sering lupa dicantumkan pada gambar (kunci: kecepatan kerja maksimum n_maks).</p>
  <h4>Batas Cakupan</h4><p>Standar penulisan catatan produksi saja.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek perancangan rotor. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pencantuman jumlah bidang koreksi pada blok judul sehingga vendor menebak sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Mesin Balancing Bengkel: Hard-Bearing vs. Soft-Bearing</h2></summary>
<p><strong>Catatan:</strong> Memahami prinsip kerja dan pemilihan mesin penyeimbang stasioner di bengkel.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Mesin Soft-Bearing (Sub-Kritis)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penumpu fleksibel dengan frekuensi natural jauh di bawah putaran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa mesin soft-bearing mengukur simpangan getaran secara langsung di atas frekuensi kritis.</p>
  <h4>Poin bahasan</h4><p>Rasio putaran uji terhadap frekuensi natural penumpu > 3; sensitivitas tinggi; perlu kalibrasi per jenis rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Di atas resonansi, gaya tak seimbang berbanding lurus dengan simpangan x dan massa rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: setel kecepatan uji di atas tiga kali frekuensi natural suspensi. Langkah 2: lakukan kalibrasi uji bila bentuk rotor baru. Langkah 3: baca langsung amplitudo dan fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penumpu berfrekuensi natural 3 Hz diuji pada 1.200 rpm (20 Hz), memberi rasio 6,7 > 3 sehingga respon fase stabil. Latihan: sebutkan satu keunggulan mesin soft-bearing (kunci: tahan terhadap derau lantai karena suspensi lunak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian elektronika instrumen internal.</p>
  <h4>Keterkaitan</h4><p>Gambaran umum perangkat keras bengkel. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan mesin soft-bearing di sekitar frekuensi natural suspensinya sehingga fase menjadi tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Mesin Hard-Bearing (Super-Kritis)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penumpu kaku yang mengukur gaya sentrifugal secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan kalibrasi permanen mesin hard-bearing untuk produksi beragam rotor.</p>
  <h4>Poin bahasan</h4><p>Frekuensi natural penumpu jauh di atas putaran uji; sensor gaya piezoelektrik atau strain gauge; cukup input dimensi geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya terukur F = U omega^2 berbanding lurus dengan ketidakseimbangan U tanpa dipengaruhi berat rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: masukkan dimensi A, B, C (jarak bidang koreksi dan bantalan) serta radius koreksi. Langkah 2: putar pada kecepatan uji rendah yang aman. Langkah 3: baca langsung massa koreksi dalam gram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor 50 kg dan rotor 500 kg dapat diseimbangkan bergantian tanpa melakukan trial run kalibrasi ulang. Latihan: mengapa mesin hard-bearing sangat populer di bengkel servis multi-ukuran (kunci: kalibrasi permanen hanya bergantung pada geometri jarak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kalibrasi internal pabrikan mesin.</p>
  <h4>Keterkaitan</h4><p>Pembanding utama terhadap mesin soft-bearing. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dimensi jarak A, B, C yang keliru pada mesin hard-bearing sehingga pembacaan gram per bidang meleset.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Kecepatan Uji dan Penggerak Sabuk (Belt Drive)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kecepatan putar uji yang aman dan presisi di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penggerak sabuk atau poros kardanan tidak menyuntikkan gaya tak seimbang palsu.</p>
  <h4>Poin bahasan</h4><p>Posisi sabuk datar pada diameter silinder bersih; menghindari celah pasak di bawah sabuk; putaran uji lebih rendah dari n_maks.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U terukur benar di kecepatan uji rendah n_uji, ketidakseimbangan tetap sama di n_maks selama rotor masih kaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan tegangan sabuk sedang dan stabil. Langkah 2: jalankan uji pada kecepatan konstan di rentang mesin. Langkah 3: periksa pengulangan pembacaan dua kali berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor kaku 3.000 rpm sah diseimbangkan pada 600 rpm di mesin hard-bearing selama resolusi sensor mencukupi U_per. Latihan: mengapa sabuk penggerak sebaiknya tidak menempel tepat di atas alur pasak (kunci: memicu getaran palsu berulang per putaran).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus bagi rotor kaku.</p>
  <h4>Keterkaitan</h4><p>Praktik standar operasi bengkel balancing. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memasang sabuk penggerak melintasi alur pasak yang menimbulkan getaran palsu sinkron 1x RPM.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Kalibrasi dengan Massa Uji Standar (Proving Rotor)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keakuratan mesin balancing sebelum mengeluarkan sertifikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemeriksaan rasio reduksi ketidakseimbangan (URR) menggunakan uji standar.</p>
  <h4>Poin bahasan</h4><p>Uji penambahan massa diketahui pada rotor uji; verifikasi akurasi sudut (+/- 5 deg) dan pembacaan massa (+/- 10%).</p>
  <h4>Definisi &amp; notasi</h4><p>URR = (U_awal - U_akhir) / U_awal * 100%; digunakan sebagai indikator kinerja mesin balancing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: baca baseline rotor uji. Langkah 2: pasang massa kalibrasi yang diketahui tepat di 0 deg. Langkah 3: periksa apakah mesin membaca magnitudo dan sudut dalam batas toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika massa uji 10 g @ 0 deg terbaca 9,6 g @ 3 deg (selisih massa 4%, sudut 3 deg), mesin memenuhi uji verifikasi harian. Latihan: mengapa uji kalibrasi rutin penting sebelum menerima rotor klien (kunci: menjamin hasil bebas dari pergeseran sensor).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi tahunan resmi ISO 21940-21.</p>
  <h4>Keterkaitan</h4><p>Kendali mutu fasilitas bengkel. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan sertifikat balancing tanpa memverifikasi akurasi mesin dengan massa uji standar harian.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Mesin Bengkel vs. Balancing Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan kapan rotor perlu dibongkar ke bengkel atau cukup dikerjakan di lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi waktu, biaya, dan ketelitian kedua pendekatan.</p>
  <h4>Poin bahasan</h4><p>Bengkel: cocok untuk overhaul, presisi G1,0/G2,5, dan akses bor aman. Lapangan: cepat untuk kipas/pompa terpasang dengan akses bobot mudah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus; keputusan berbasis faktor teknis dan operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek akses bidang koreksi di lokasi. Langkah 2: periksa apakah rotor baru dioverhaul atau sekadar bergeser kecil. Langkah 3: pilih lokasi terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas rooftop yang masih lurus hanya mengalami pergeseran kecil cocok dikerjakan trim balancing lapangan dalam 2 jam tanpa bongkar. Latihan: sebutkan satu keunggulan balancing di lokasi (kunci: memperhitungkan kondisi rakitan kopling dan fondasi aktual).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi praktis tanpa analisis biaya rinci.</p>
  <h4>Keterkaitan</h4><p>Penutup pembahasan perangkat balancing. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Membongkar rotor besar ke bengkel padahal masalah hanya memerlukan trim balancing ringan di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Balancing Dua Bidang Rotor Generator</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh materi buku dalam satu alur penyelesaian lengkap dari standar ISO hingga verifikasi akhir.</p>
  <details>
  <summary><h3>A. Spesifikasi Kasus dan Penetapan Toleransi ISO 21940-11</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data awal rotor generator 300 kg yang bekerja di 1.500 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung e_per, U_per total, dan alokasi toleransi ke dua bidang koreksi simetris.</p>
  <h4>Poin bahasan</h4><p>Data kasus: m = 300 kg, n = 1.500 rpm, G2,5, jarak bidang koreksi L_AB = 0,90 m, radius koreksi r_c = 200 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>e_per = (2,5 * 9.549,3) / 1.500 = 15,92 mikrometer; U_per = 15,92 * 300 = 4.775 g.mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung e_per dan U_per total. Langkah 2: bagi merata ke bidang A dan B (2.387,5 g.mm per bidang). Langkah 3: konversi ke gram pada r_c = 200 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: diperoleh batas massa residu per bidang 2.387,5 / 200 = 11,94 g pada masing-masing cincin koreksi. Latihan: hitung gaya sentrifugal residu maksimum per bidang pada 1.500 rpm (kunci: 0,0023875 * 157,08^2 = 58,9 N).</p>
  <h4>Batas Cakupan</h4><p>Asumsi rotor kaku di bawah kecepatan kritis pertamanya.</p>
  <h4>Keterkaitan</h4><p>Tahap 1 studi kasus terpadu. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memakai radius nominal luar rotor generator untuk membagi U_per alih-alih radius cincin lubang baut sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Data Run Awal dan Penentuan Massa Uji</h3></summary>
  <p><strong>Catatan:</strong> Memilih massa uji aman berdasarkan berat rotor dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan m_T yang menghasilkan perubahan vektor jelas namun jauh di bawah 10% berat rotor.</p>
  <h4>Poin bahasan</h4><p>Berat rotor W_g = 300 * 9,81 = 2.943 N; batas 5% = 147 N; r_c = 0,20 m; omega = 157,08 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>m_T maks (5%) = 147 / (0,20 * 157,08^2) = 0,0298 kg = 29,8 g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan target 5% berat agar sangat aman. Langkah 2: pilih bobot uji bulat 25 g di kedua bidang secara bergantian. Langkah 3: pastikan kunci pengikat tahan gaya ~123 N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: dipilih T_1 = 25 g @ 0 deg (bidang A) dan T_2 = 25 g @ 0 deg (bidang B); data awal terukur O_1 = 6,4 mm/s @ 30 deg dan O_2 = 5,8 mm/s @ 140 deg. Latihan: periksa apakah 25 g memenuhi batas 5% berat (kunci: ya, gaya uji 123,4 N < 147 N).</p>
  <h4>Batas Cakupan</h4><p>Keputusan konservatif untuk mesin besar.</p>
  <h4>Keterkaitan</h4><p>Tahap 2 studi kasus terpadu. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih massa uji di luar batas aman 5-10% berat rotor sehingga membebani bantalan selama run uji.</p>
  </details>
  <details>
  <summary><h3>C. Pembentukan Matriks Koefisien Pengaruh dan Solusi W_1, W_2</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan matriks 2x2 dari hasil tiga kali run lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keempat elemen matriks pengaruh dan massa koreksi akhir di bidang A dan B.</p>
  <h4>Poin bahasan</h4><p>Prosedur matriks lengkap Bab 8.B dan 8.C.</p>
  <h4>Definisi &amp; notasi</h4><p>W_1 = (alpha_12 O_2 - alpha_22 O_1) / D; W_2 = (alpha_21 O_1 - alpha_11 O_2) / D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung selisih run uji terhadap O_1 dan O_2. Langkah 2: bagi dengan T_1 dan T_2. Langkah 3: selesaikan inversi 2x2 dan ubah ke koordinat polar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: hasil simulasi linear bersih menghasilkan target koreksi bidang A sebesar W_1 = 36,2 g @ 205 deg dan bidang B sebesar W_2 = 28,4 g @ 315 deg. Latihan: bila kedua massa ini diubah ke satuan g.mm pada r_c = 200 mm, berapa nilainya (kunci: A = 7.240 g.mm, B = 5.680 g.mm).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan langkah numerik utama.</p>
  <h4>Keterkaitan</h4><p>Tahap 3 studi kasus terpadu. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menukar indeks alpha_12 dan alpha_21 saat menyusun matriks 2x2 koefisien pengaruh kedua bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Weight Splitting ke Cincin 12 Lubang dan Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hasil sudut sembarang ke lubang baut riil tiap 30 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah W_1 dan W_2 ke pasangan lubang baut terdekat pada kedua cincin generator.</p>
  <h4>Poin bahasan</h4><p>Lubang berindeks 0, 30, 60, ..., 330 deg; jarak antar-lubang 30 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>w_kiri = W sin(theta_kanan - theta_t) / sin(30 deg); w_kanan = W sin(theta_t - theta_kiri) / sin(30 deg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: untuk W_1 = 36,2 g @ 205 deg, apit antara 180 deg dan 210 deg. Langkah 2: untuk W_2 = 28,4 g @ 315 deg, apit antara 300 deg dan 330 deg. Langkah 3: pasang bobot permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: W_1 terbagi menjadi 6,31 g @ 180 deg dan 30,60 g @ 210 deg; W_2 terbagi menjadi 14,70 g @ 300 deg dan 14,70 g @ 330 deg. Latihan: verifikasi penjumlahan komponen W_2 (kunci: kedua sisi sama besar karena 315 deg tepat di tengah).</p>
  <h4>Batas Cakupan</h4><p>Radius lubang seragam 200 mm.</p>
  <h4>Keterkaitan</h4><p>Tahap 4 studi kasus terpadu. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Memasang bobot hasil pemecahan ke lubang yang berjarak lebih jauh dari sudut target yang seharusnya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Akhir dan Evaluasi Keberhasilan Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rangkaian studi kasus dengan audit hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan getaran turun drastis dan seluruh prosedur terdokumentasi rapi.</p>
  <h4>Poin bahasan</h4><p>Pelepasan semua bobot uji sementara; pengukuran ulang V_akhir; perbandingan terhadap syarat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan amplitudo = (O_awal - V_akhir) / O_awal * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: lepas T_1 dan T_2. Langkah 2: jalankan pada 1.500 rpm stabil dan catat residu. Langkah 3: arsipkan matriks [alpha] beserta lokasi baut permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus: getaran pasca-koreksi turun menjadi V_1 = 0,7 mm/s dan V_2 = 0,6 mm/s (penurunan 89,1% di bidang A dan 89,7% di bidang B). Latihan: sebutkan dua standar yang tidak dicampuradukkan dalam laporan akhir ini (kunci: ISO 21940-11 untuk residu g.mm dan ISO 20816 di Buku 33 untuk zona getaran casing).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh bahasan Buku 54.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus terpadu. Sumber: ISO 21940-11:2016 (Amd. 1:2022), Mechanical vibration: Rotor balancing.</p>
  <h4>Kesalahan umum</h4><p>Menutup laporan tanpa melepas bobot uji sementara serta tanpa mencantumkan pemisahan standar ISO 21940-11 dan ISO 20816.</p>
  </details>
</details>
