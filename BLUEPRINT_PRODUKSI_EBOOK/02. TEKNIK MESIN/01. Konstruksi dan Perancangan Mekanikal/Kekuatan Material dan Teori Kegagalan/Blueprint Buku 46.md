<h1>Retakan yang Bicara: Mekanika Patahan dan Hukum Paris</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> Mekanika patahan elastis linear (LEFM): paradoks Inglis, neraca energi Griffith, modifikasi Irwin (G vs K_I), medan tegangan ujung retak, dan filosofi damage tolerance; faktor intensitas tegangan K pada Mode I, II, dan III serta prinsip superposisi dan Delta_K siklik; ketangguhan patah K_Ic (ASTM E399), ukuran retak kritis a_c, dan syarat plane strain; faktor bentuk Y (pelat hingga, semi-eliptis, Bowie lubang baut, poros); kriteria Leak-Before-Break (LBB); pertumbuhan retak lelah Hukum Paris (da/dN vs Delta_K), konstanta C/m (ASTM E647), ambang Delta_K_th, Forman, dan batas retak pendek; input ukuran retak awal NDT (a_90/95), integrasi tertutup dan numerik sisa umur N_p, tegangan sisa las, jadwal inspeksi berkala, material ketangguhan rendah, DPI/MPI lapangan, faktor keamanan parsial, retak lingkungan korosif (K_Iscc, corrosion fatigue, HE), perbaikan sementara stop-drilling/patching, manajemen mesin tua (API 579/FAD), serta batas zona plastis Irwin/Dugdale dan pengantar EPFM (J_Ic, CTOD ASTM E1820). TIDAK membahas kelelahan inisiasi mulus (Buku 42-43), uji Charpy/DBTT (Buku 44), creep suhu tinggi (Buku 45), maupun optimasi biaya RCM penuh.</p>

<details>
<summary><h2>Bab 1: Mekanika Patahan Elastis Linear dan Ujung Retak Tajam sebagai Pemusat Tegangan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menjelaskan mengapa teori konsentrasi tegangan elastis (Kt) gagal pada retak tajam dan bagaimana LEFM menyelesaikannya.</p>
  <details>
  <summary><h3>A. Paradoks Konsentrasi Tegangan Inglis saat Jari-Jari Ujung Retak Mendekati Nol</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rumus Kt = 1 + 2*sqrt(a/rho) meledak menuju tak hingga untuk retak alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar batas ketidakberdayaan Kt pada retak tajam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus Inglis untuk lubang elips di pelat lebar.</li>
    <li>Saat rho -> 0, Kt -> tak hingga walau beban sangat kecil.</li>
    <li>Kebutuhan parameter tunggal baru (K) yang bernilai hingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a (m atau mm): setengah panjang retak tembus dalam; rho (m atau mm): jari-jari kelengkungan ujung retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_max / sigma_nom = 1 + 2*sqrt(a / rho).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak sepanjang 2a = 10 mm (a = 5 mm) pada pelat lebar memiliki rho = 0,5 mm -> Kt = 1 + 2*sqrt(5/0,5) = 7,32. Jika ujungnya menajam menjadi rho = 0,005 mm, Kt melonjak ke 64,2! Latihan: berapa Kt jika rho tepat nol? (kunci: tak hingga, sehingga butuh parameter K mekanika patahan).</p>
  <h4>Batas Cakupan</h4><p>Menutup penggunaan rumus Kt Buku 39 untuk retak alami dan memulai domain LEFM.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung dari Buku 39 tentang konsentrasi tegangan takik tumpul. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan Neraca Energi Griffith untuk Perambatan Retak Getas</h3></summary>
  <p><strong>Catatan:</strong> Kriteria bahwa retak merambat jika energi elastis yang dilepaskan melebihi energi permukaan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan kritis patah material getas ideal menurut persamaan Griffith.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Laju pelepasan energi elastis G = pi*sigma^2*a / E (plane stress).</li>
    <li>Energi permukaan baru yang dibutuhkan 2*gamma_s.</li>
    <li>Persamaan tegangan kritis sigma_f = sqrt(2*E*gamma_s / (pi*a)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>gamma_s (J/m^2): energi permukaan spesifik; E (Pa): modulus elastisitas; G (J/m^2): laju pelepasan energi regangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_f = sqrt( 2 * E * gamma_s / (pi * a) ) untuk tegangan bidang (plane stress).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca silika memiliki E = 70 GPa (7,0e10 Pa) dan gamma_s = 0,5 J/m^2. Bila ada retak permukaan a = 0,05 mm (5e-5 m), tegangan patah Griffith adalah sigma_f = sqrt(2*7e10*0,5 / (pi*5e-5)) = 21,1 MPa! Latihan: hitung sigma_f bila panjang retak menjadi 4 kali lipat (a = 0,20 mm) (kunci: separuhnya, 10,6 MPa).</p>
  <h4>Batas Cakupan</h4><p>Untuk logam ulet, tambahkan kerja plastis gamma_p jauh di atas gamma_s (modifikasi Orowan-Irwin).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan fisis konsep G dan hubungannya dengan K di Subbab 1C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Modifikasi Irwin dan Hubungan antara G dengan K_I</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pendekatan energi (Griffith) dan pendekatan medan tegangan (Irwin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai laju pelepasan energi G ke faktor intensitas tegangan K_I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan plane stress: G = K_I^2 / E.</li>
    <li>Hubungan plane strain: G = K_I^2 * (1 - nu^2) / E.</li>
    <li>Penggantian 2*gamma_s dengan G_c = 2*(gamma_s + gamma_p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_I (MPa.m^(1/2)): faktor intensitas tegangan Mode I; nu (-): rasio Poisson.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plane stress: K_I = sqrt(G * E). Plane strain: K_I = sqrt(G * E / (1 - nu^2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (E = 207 GPa = 207.000 MPa, nu = 0,30) memiliki G_Ic = 20 kJ/m^2 = 0,020 MN/m. Dalam regangan bidang (plane strain): K_Ic = sqrt(0,020 * 207.000 / (1 - 0,09)) = 67,4 MPa.m^(1/2). Latihan: hitung K_c bila dalam plane stress (kunci: 64,3 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Satuan wajib konsisten: E dalam MPa, G dalam MN/m (= MJ/m^2), sehingga K dalam MPa.m^(1/2).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke tiga mode pembebanan retak Bab 2. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Medan Tegangan Asimtotik di Depan Ujung Retak (1/sqrt(r))</h3></summary>
  <p><strong>Catatan:</strong> Mengapa seluruh tegangan di sekitar ujung retak tajam sebanding dengan K / sqrt(2*pi*r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan normal sigma_yy tepat pada jarak r di depan ujung retak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Koordinat polar (r, theta) berpusat di ujung retak.</li>
    <li>Pada bidang retak (theta = 0): sigma_xx = sigma_yy = K_I / sqrt(2*pi*r).</li>
    <li>Keabsahan persamaan pada jarak r << a.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r (m): jarak radial dari ujung retak; f_ij(theta): fungsi sudut distribusi tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada theta = 0: sigma_yy(r) = K_I / sqrt(2 * pi * r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja memiliki K_I = 40 MPa.m^(1/2). Pada jarak r = 1 mm (0,001 m) di depan ujung retak, sigma_yy = 40 / sqrt(2*pi*0,001) = 504,6 MPa! Pada r = 4 mm, nilainya turun separuh menjadi 252,3 MPa. Latihan: pada jarak berapa sigma_yy turun menjadi 200 MPa? (kunci: 6,37 mm).</p>
  <h4>Batas Cakupan</h4><p>Tepat di r = 0, persamaan matematis menembus tak hingga tetapi secara fisik dibatasi zona plastis (Bab 22).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung jari-jari zona plastis Irwin pada Bab 22. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Desain Toleransi Cacat (Damage Tolerance vs Safe-Life)</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran paradigma dari 'komponen diasumsikan mulus sempurna' menjadi 'retak pasti ada namun terkendali'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan filosofi safe-life (Buku 42-43) dari damage tolerance (Buku 46).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Safe-life: desain bebas retak hingga umur rencana (S-N, Goodman).</li>
    <li>Fail-safe / Leak-Before-Break: aman meski komponen retak sebagian.</li>
    <li>Damage tolerance: anggap retak awal ada (seukuran batas deteksi NDT) dan pastikan tidak mencapai a_c sebelum inspeksi berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_0 (mm): ukuran retak awal maksimum yang mungkin lolos NDT; a_c (mm): ukuran retak kritis pemicu patah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman damage tolerance: N(a_0 -> a_c) >= N_inspeksi * faktor_keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka pesawat penumpang dirancang dengan damage tolerance: diasumsikan ada retak sudut 1,5 mm pada lubang paku keling (batas deteksi NDT). Jika retak kritis adalah 15 mm dan tumbuh dalam 60.000 penerbangan, inspeksi wajib dilakukan minimal setiap 20.000 penerbangan (faktor aman 3). Latihan: filosofi mana yang dipakai pada komponen tanpa rencana inspeksi ulang? (kunci: safe-life).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kolaborasi erat dengan tim inspeksi NDT (Bab 8 dan Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi benang merah filosofis seluruh Buku 46. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>F. Satuan Resmi K_I (MPa.m^(1/2) vs ksi.in^(1/2))</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal faktor 1,099 saat mengonversi data Amerika Serikat ke SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi K_I dan K_Ic antar kedua sistem satuan tanpa galat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>1 ksi.in^(1/2) = 1,0988 MPa.m^(1/2).</li>
    <li>1 MPa.m^(1/2) = 0,9100 ksi.in^(1/2).</li>
    <li>Rentang nilai K_Ic tipikal: kaca ~0,7; aluminium 7075 ~24; baja paduan ~40-100 MPa.m^(1/2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_I (MPa.m^(1/2)): perhatikan panjang retak a WAJIB dalam METER bila tegangan dalam MPa!</p>
  <h4>Rumus &amp; prosedur</h4><p>K_I(MPa.m^1/2) = Y * sigma(MPa) * sqrt(pi * a_meter). Bila a dalam mm, bagi 1.000 dulu!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: literatur AS menulis K_Ic baja = 50 ksi.in^(1/2). Dalam satuan SI: 50 * 1,0988 = 54,9 MPa.m^(1/2). Bila salah memasukkan a = 10 mm langsung ke sqrt(pi*10) alih-alih sqrt(pi*0,01), hasil K_I membengkak sqrt(1000) = 31,6 kali lipat! Latihan: ubah K_Ic = 80 MPa.m^(1/2) ke ksi.in^(1/2) (kunci: 72,8 ksi.in^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan satuan meter vs milimeter adalah penyebab error nomor satu dalam ujian mekanika patahan.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian numerik seluruh bab buku ini. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang retak a dalam satuan milimeter langsung ke rumus K_I = Y*sigma*sqrt(pi*a) dengan satuan tegangan MPa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Faktor Intensitas Tegangan K pada Mode Bukaan I, Geser II, dan Sobek III</h2></summary>
<p><strong>Catatan:</strong> Membedakan tiga mode perpindahan permukaan retak serta prinsip superposisi aljabar K_I.</p>
  <details>
  <summary><h3>A. Tiga Mode Pembebanan Retak: Mode I, Mode II, dan Mode III</h3></summary>
  <p><strong>Catatan:</strong> Definisi geometris arah gaya terhadap bidang retak dan garis depan retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan pembebanan komponen nyata ke Mode I, II, atau III.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mode I (Opening): tegangan tarik tegak lurus bidang retak (paling umum & berbahaya).</li>
    <li>Mode II (In-plane shear/Sliding): geser sejajar bidang, tegak lurus garis depan retak.</li>
    <li>Mode III (Out-of-plane shear/Tearing): geser sejajar garis depan retak (contoh: torsi poros).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_I, K_II, K_III (MPa.m^(1/2)): faktor intensitas tegangan untuk ketiga mode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagian besar patah struktural didominasi oleh Mode I karena retak alami cenderung membelok tegak lurus tegangan tarik utama maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak melintang pada pelat tarik berada dalam Mode I murni. Retak melingkar pada poros yang hanya memikul torsi murni berada dalam Mode III. Retak miring pada pelat tarik memikul campuran Mode I dan Mode II. Latihan: mode mana yang digunakan dalam standar ASTM E399 untuk mengukur K_Ic? (kunci: Mode I).</p>
  <h4>Batas Cakupan</h4><p>Interaksi mode campuran (mixed-mode) lengkap berada di luar cakupan inti buku.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan medan tegangan Bab 1D. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Umum K_I = Y * sigma * sqrt(pi * a) dan Arti Faktor Geometri Y</h3></summary>
  <p><strong>Catatan:</strong> Persamaan induk mekanika patahan elastis linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung K_I untuk pelat lebar tak hingga dengan retak tembus tengah maupun tepi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak tengah pelat lebar tak hingga: Y = 1,00.</li>
    <li>Retak tepi pelat lebar tak hingga: Y = 1,12 (efek permukaan bebas!).</li>
    <li>Pengaruh peningkatan Y ketika a/W membesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Y atau f(a/W) (-): faktor koreksi geometri tak berdimensi; a (m): setengah panjang retak tengah atau panjang penuh retak tepi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Retak tengah (panjang total 2a): K_I = 1,00 * sigma * sqrt(pi * a). Retak tepi (panjang total a): K_I = 1,12 * sigma * sqrt(pi * a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja sangat lebar memikul tegangan tarik sigma = 150 MPa. Jika ada retak tepi sepanjang a = 6 mm (0,006 m), maka K_I = 1,12 * 150 * sqrt(pi * 0,006) = 23,07 MPa.m^(1/2). Bila retak sepanjang 12 mm berada di tengah (a = 6 mm), K_I = 20,59 MPa.m^(1/2). Latihan: hitung K_I retak tepi 10 mm pada sigma = 120 MPa (kunci: 23,8 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Untuk pelat berlebar hingga (W terbatas), gunakan faktor koreksi pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan paling sering dipakai di seluruh Bab 3 hingga Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Superposisi Faktor Intensitas Tegangan pada Mode yang Sama</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan K_I akibat beban tarik aksial, lentur, dan tegangan sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung K_I,total ketika dua atau lebih beban bekerja serentak pada Mode I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Superposisi hanya sah untuk mode yang sama (K_I + K_I).</li>
    <li>Dilarang menjumlahkan K_I + K_II secara aljabar langsung.</li>
    <li>Penerapan pada beban aksial + lentur + tegangan sisa las.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_I,total = K_I,aksial + K_I,lentur + K_I,residual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi K_I masing-masing beban secara terpisah menggunakan faktor Y sesuai distribusi tegangannya, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak tepi pada pelat mengalami K_I,aksial = 18,5 MPa.m^(1/2) akibat tekanan fluida dan K_I,lentur = 12,0 MPa.m^(1/2) akibat beban angin, serta K_I,res = 8,5 MPa.m^(1/2) akibat tegangan sisa las. Nilai K_I,total = 18,5 + 12,0 + 8,5 = 39,0 MPa.m^(1/2). Latihan: apa yang terjadi bila tegangan sisa bersifat tekan (-8,5)? (kunci: K_I,total turun menjadi 22,0 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku selama material berada dalam kondisi elastis linear (LEFM).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke analisis tegangan sisa las pada Bab 14. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Intensitas Tegangan Rentang Delta_K untuk Beban Siklik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter penggerak pertumbuhan retak lelah Hukum Paris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Delta_K dan rasio R dari tegangan siklik sigma_min dan sigma_max.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Delta_K = K_max - K_min = Y * Delta_sigma * sqrt(pi * a).</li>
    <li>Bagian siklus tekan (sigma < 0) dianggap menutup retak sehingga K_min efektif = 0.</li>
    <li>Rasio R = K_min / K_max = sigma_min / sigma_max (untuk R >= 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_K (MPa.m^(1/2)): rentang faktor intensitas tegangan; Delta_sigma = sigma_max - sigma_min (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sigma_min >= 0: Delta_K = Y * (sigma_max - sigma_min) * sqrt(pi * a). Untuk sigma_min < 0 (konservatif standar): Delta_K = Y * sigma_max * sqrt(pi * a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak tepi (Y = 1,12, a = 4 mm = 0,004 m) memikul siklus sigma_max = 180 MPa dan sigma_min = 60 MPa. Maka Delta_sigma = 120 MPa dan Delta_K = 1,12 * 120 * sqrt(pi*0,004) = 15,07 MPa.m^(1/2). Jika sigma_min = -60 MPa (memotong nol), ambil Delta_sigma,eff = 180 MPa -> Delta_K = 22,60 MPa.m^(1/2). Latihan: hitung R untuk kasus pertama (kunci: R = 0,333).</p>
  <h4>Batas Cakupan</h4><p>Efek penutupan retak plastis rinci (Elber) dibahas sekilas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung Hukum Paris pada Bab 6. <strong>Sumber:</strong> ASTM E647-23, Standard Test Method for Measurement of Fatigue Crack Growth Rates.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tegangan tekan negatif ke dalam rumus Delta_sigma = sigma_max - sigma_min saat menghitung Delta_K sehingga laju tumbuh retak dibesar-besarkan secara tidak tepat.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Mode I vs Mode III pada Poros Torsi Berretak</h3></summary>
  <p><strong>Catatan:</strong> Mengapa poros torsi murni tetap bisa dievaluasi melalui retak 45 derajat Mode I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan rumus K_III vs K_I pada poros bulat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak keliling murni pada poros torsi memikul Mode III.</li>
    <li>Retak heliks 45 derajat memikul tegangan normal tarik sigma_1 = tau (Mode I).</li>
    <li>Dominasi patah Mode I pada poros baja getas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>tau (MPa): tegangan geser nominal torsi poros = 16*T/(pi*d^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk retak melintang dangkal akibat torsi berbolak-balik pada baja getas, cek K_I pada bidang 45 derajat menggunakan sigma = tau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros berdiameter d = 40 mm memikul torsi T = 1.200 N.m -> tau = 16*1.200.000/(pi*40^3) = 95,5 MPa. Tegangan tarik utama pada bidang 45 derajat bernilai sama, yaitu 95,5 MPa. Latihan: mengapa poros baja getas sering patah membentuk permukaan spiral 45 derajat? (kunci: retak mengikuti bidang tarik utama maksimum Mode I).</p>
  <h4>Batas Cakupan</h4><p>Fokus utama Buku 46 tetap pada analisis Mode I sesuai standar industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali bahasan torsi Buku 43 Bab 12D. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ketangguhan Patah K_Ic dan Kondisi Ukuran Retak Kritis</h2></summary>
<p><strong>Catatan:</strong> Menguraikan sifat material K_Ic, syarat ketebalan sah ASTM E399, dan persamaan dasar penentuan retak kritis a_c.</p>
  <details>
  <summary><h3>A. Kondisi Kritis Patah Cepat K_I >= K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Analogi sederhana antara K_I vs K_Ic dengan tegangan kerja sigma vs kuat luluh Sy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan patah FS_K = K_Ic / K_I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>K_I adalah gaya penggerak retak (tergantung beban dan ukuran retak).</li>
    <li>K_Ic adalah sifat ketahanan intrinsik material pada regangan bidang (plane strain).</li>
    <li>Patah cepat terjadi tepat saat K_I mencapai atau melampaui K_Ic.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_Ic (MPa.m^(1/2)): ketangguhan patah regangan bidang; FS_K (-): faktor keamanan terhadap patah getas.</p>
  <h4>Rumus &amp; prosedur</h4><p>FS_K = K_Ic / K_I. Desain aman menuntut K_I <= K_Ic / FS_K_target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja memiliki K_Ic = 65 MPa.m^(1/2) dan beban + retak menghasilkan K_I = 42 MPa.m^(1/2). Faktor keamanan patah adalah FS_K = 65 / 42 = 1,55 (aman jika target >= 1,5). Latihan: hitung FS_K bila K_I meningkat ke 70 MPa.m^(1/2) (kunci: 0,93 < 1,0, PATAH CEPAT!).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila syarat ketebalan plane strain terpenuhi (Subbab 3C).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi K_I dari Bab 2. <strong>Sumber:</strong> ASTM E399-22, Standard Test Method for Linear-Elastic Plane-Strain Fracture Toughness K_Ic of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Ukuran Retak Kritis a_c dan Tegangan Patah Kritis sigma_c</h3></summary>
  <p><strong>Catatan:</strong> Dua rumus paling fundamental bagi insinyur inspeksi dan perancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung a_c dari (K_Ic, sigma, Y) serta sigma_c dari (K_Ic, a, Y).</p>
  <h4>Poin bahasan</h4><ul>
    <li>a_c = (1/pi) * (K_Ic / (Y * sigma))^2 (dalam meter!).</li>
    <li>sigma_c = K_Ic / (Y * sqrt(pi * a)).</li>
    <li>Sensitivitas kuadratik: menaikkan tegangan 2x memangkas a_c menjadi 1/4 kali semula!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_c (m): panjang retak kritis (ubah ke mm dengan kali 1.000); sigma_c (MPa): tegangan patah sisa komponen retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_c = (1 / pi) * ( K_Ic / (Y * sigma) )^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja berkekuatan tinggi (K_Ic = 45 MPa.m^(1/2)) memikul sigma = 300 MPa dengan retak tepi (Y = 1,12). Nilai a_c = (1/pi) * (45 / (1,12*300))^2 = 0,00571 m = 5,71 mm! Latihan: hitung a_c jika tegangan diturunkan menjadi 150 MPa (kunci: 22,84 mm, 4 kali lebih besar!).</p>
  <h4>Batas Cakupan</h4><p>Jika a_c keluar sangat kecil (< batas deteksi NDT), desain tersebut sangat rapuh dan wajib ganti material.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi Bab 13 dan Bab 16. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Validitas Regangan Bidang ASTM E399 (B, a, W-a >= 2,5*(K_Ic/Sy)^2)</h3></summary>
  <p><strong>Catatan:</strong> Kapan sebuah nilai uji K_Q sah disebut sebagai K_Ic yang independen terhadap tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketebalan minimum B_min agar hasil uji K_Ic valid.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Syarat tebal B >= 2,5 * (K_Ic / Sy)^2.</li>
    <li>Syarat panjang retak a >= 2,5 * (K_Ic / Sy)^2 dan ligamen (W-a) >= 2,5 * (K_Ic / Sy)^2.</li>
    <li>Bila B < B_min, komponen berada dalam zona campuran/plane stress dengan ketangguhan tampak K_c lebih tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>B (m): ketebalan spesimen; Sy (MPa): kuat luluh 0,2% offset.</p>
  <h4>Rumus &amp; prosedur</h4><p>B_min = 2,5 * ( K_Ic / Sy )^2 (dalam meter; kali 1.000 untuk mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja paduan memiliki Sy = 1.000 MPa dan K_Ic = 50 MPa.m^(1/2). Nilai B_min = 2,5 * (50/1000)^2 = 2,5 * 0,0025 = 6,25 mm. Bandingkan dengan baja lunak (Sy = 250 MPa, K_Ic = 120 MPa.m^(1/2)): B_min = 2,5 * (120/250)^2 = 576 mm (terlalu tebal untuk diuji E399!). Latihan: metode uji apa yang dipakai jika B_min terlalu besar? (kunci: J_Ic atau CTOD menurut ASTM E1820).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara langsung mengapa baja lunak berketangguhan tinggi dievaluasi memakai E1820, bukan E399.</p>
  <h4>Keterkaitan</h4><p>Menjaga koneksi erat dengan bahasan ketebalan Buku 44 Bab 6. <strong>Sumber:</strong> ASTM E399-22, Standard Test Method for Linear-Elastic Plane-Strain Fracture Toughness K_Ic of Metallic Materials.</p>
  </details>
  <details>
  <summary><h3>D. Diagram Kegagalan Gabungan: Patah Cepat vs Luluh Penampang Bersih</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan garis sigma_c = K_Ic/(Y*sqrt(pi*a)) dan batas luluh sigma = Sy pada satu grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah pelat retak gagal karena patah LEFM atau luluh plastis murni.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak sangat pendek -> luluh penampang penuh mengendalikan.</li>
    <li>Retak panjang -> mekanika patahan LEFM mengendalikan.</li>
    <li>Panjang retak transisi a_trans = (1/pi)*(K_Ic/(Y*Sy))^2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_trans (m): panjang retak di mana tegangan patah LEFM tepat sama dengan kuat luluh Sy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a_trans = (1/pi)*(K_Ic/(Y*Sy))^2. Bila a < a_trans, periksa luluh penampang bersih (sigma_net = P/A_net <= Sy) dan bukan sekadar LEFM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sy = 600 MPa, K_Ic = 80 MPa.m^(1/2), Y = 1,0) memiliki a_trans = (1/pi)*(80/600)^2 = 5,66 mm. Jadi retak < 5,66 mm akan memicu luluh lebih dulu sebelum patah getas! Latihan: hitung a_trans untuk keramik rapuh (Sy = 800 MPa, K_Ic = 3 MPa.m^(1/2)) (kunci: 0,0045 mm = 4,5 mikrometer!).</p>
  <h4>Batas Cakupan</h4><p>Bentuk lanjut diagram ini pada industri migas dikenal sebagai Failure Assessment Diagram (FAD) di API 579/BS 7910.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas elastis ke batas zona plastis Bab 22. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Ketebalan Pelat terhadap Kurva K_c vs K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pelat tipis memiliki ketangguhan tampak K_c yang bisa 2 hingga 3 kali lebih besar dari K_Ic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa menggunakan K_Ic untuk pelat tipis selalu bersifat konservatif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada pelat sangat tipis, tegangan bidang dominan (bibir geser 45 derajat lebar).</li>
    <li>Seiring B membesar, K_c turun asimtotik menuju nilai batas bawah K_Ic.</li>
    <li>Untuk keamanan desain bila ragu, gunakan K_Ic.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_c (MPa.m^(1/2)): ketangguhan patah bergantung tebal (selalu >= K_Ic).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konservatif: gunakan K_Ic sebagai batas bawah bila tebal komponen belum pasti masuk plane stress murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paduan aluminium 7075-T6 memiliki K_Ic ≈ 24 MPa.m^(1/2) pada pelat tebal, tetapi pada kulit pesawat tipis 2 mm nilai K_c terukur dapat mencapai > 60 MPa.m^(1/2). Latihan: apakah aman memakai nilai 24 MPa.m^(1/2) untuk perancangan awal? (kunci: ya, sangat aman/konservatif meski berpotensi terlalu berat).</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah memakai K_c hasil pelat tipis untuk merancang komponen pelat tebal!</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efek penebalan Buku 44 Bab 6A ke parameter K. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perbandingan Cepat Material: Baja Kuat Tinggi vs Paduan Ulet</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa baja dengan Sy 2x lebih besar belum tentu tahan retak lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan ukuran retak kritis dua material pada tegangan kerja sama.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kuat luluh Sy tinggi cenderung menurunkan K_Ic.</li>
    <li>Evaluasi parameter indeks (K_Ic / Sy)^2.</li>
    <li>Trade-off berat vs toleransi retak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks toleransi cacat material: (K_Ic / Sy)^2 (satuan panjang, m atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai (K_Ic / Sy)^2 antar kandidat material pada rasio tegangan desain sigma/Sy yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sigma = 0,5*Sy dan Y = 1,0: Baja A (Sy = 1.600 MPa, K_Ic = 50) memberi a_c = (1/pi)*(50/800)^2 = 1,24 mm. Baja B (Sy = 1.000 MPa, K_Ic = 100) memberi a_c = (1/pi)*(100/500)^2 = 12,73 mm (10 kali lebih toleran retak!). Latihan: apakah retak 1,24 mm mudah terlewat oleh inspeksi visual biasa? (kunci: ya, sangat mudah terlewat!).</p>
  <h4>Batas Cakupan</h4><p>Menjadi landasan pemilihan material tahan retak Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke analisis faktor bentuk retak Bab 4. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bentuk Retak Permukaan, Retak Sudut, dan Retak Tembus serta Faktor Bentuknya</h2></summary>
<p><strong>Catatan:</strong> Menguraikan rumus faktor koreksi geometri Y untuk berbagai konfigurasi cacat nyata selain pelat tak hingga.</p>
  <details>
  <summary><h3>A. Retak Tembus Tengah dan Tepi pada Pelat Berlebar Hingga (W)</h3></summary>
  <p><strong>Catatan:</strong> Koreksi efek batas tepi bebas saat panjang retak tidak lagi jauh lebih kecil dari lebar pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor Y untuk retak tengah (secant formula) dan retak tepi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak tengah (panjang 2a, lebar W): Y = sqrt( sec(pi*a / W) ) (Feddersen).</li>
    <li>Alternatif polinomial Brown-Srawley untuk retak tepi.</li>
    <li>Kenaikan drastis Y saat 2a/W > 0,5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>W (m): lebar pelat; 2a/W atau a/W (-): rasio panjang retak terhadap lebar pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Retak tengah Feddersen: Y = sqrt( 1 / cos(pi*a / W) ), akurat < 0,3% untuk 2a/W <= 0,7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat lebar W = 200 mm memiliki retak tembus tengah 2a = 60 mm (a = 30 mm, pi*a/W = 0,471 rad). Nilai Y = sqrt(1/cos(0,471)) = 1,059. Bila 2a membesar ke 120 mm (a = 60 mm), Y melonjak ke 1,304! Latihan: hitung Y untuk 2a = 20 mm pada W = 200 mm (kunci: 1,006, hampir sama dengan 1,00).</p>
  <h4>Batas Cakupan</h4><p>Saat Y melesat tinggi, pastikan juga memeriksa luluh ligamen bersih (W - 2a).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2B untuk geometri pelat nyata. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Retak Permukaan Semi-Eliptis pada Pelat dan Dinding Pipa</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi cacat paling sering ditemukan pada sambungan las dan dinding bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor Q (elliptic integral) dan K_I pada titik terdalam retak semi-eliptis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kedalaman retak a dan panjang permukaan 2c.</li>
    <li>Rasio aspek a/2c menentukan faktor bentuk elips Q ≈ 1 + 1,464*(a/c)^1,65.</li>
    <li>Rumus Irwin: K_I = 1,12 * sigma * sqrt(pi * a / Q) untuk retak dangkal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a (m): kedalaman retak permukaan; 2c (m): panjang retak di permukaan; Q (-): faktor bentuk elips.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = 1 + 1,464 * (a / c)^1,65 (valid a/c <= 1). Untuk retak dangkal (a/t < 0,5): K_I ≈ 1,12 * sigma * sqrt(pi * a / Q).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak las semi-eliptis memiliki kedalaman a = 4 mm dan panjang permukaan 2c = 20 mm (c = 10 mm, a/c = 0,40). Nilai Q = 1 + 1,464*(0,4)^1,65 = 1,323. Pada sigma = 200 MPa: K_I = 1,12*200*sqrt(pi*0,004/1,323) = 21,83 MPa.m^(1/2). Latihan: berapa nilai Q jika retak berbentuk setengah lingkaran (a = c)? (kunci: Q = 2,464).</p>
  <h4>Batas Cakupan</h4><p>Untuk retak dalam (a/t >= 0,5) atau komponen lentur, gunakan solusi lengkap Newman-Raju.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada analisis Leak-Before-Break Bab 5. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Retak Sudut pada Lubang Baut (Bowie Solution)</h3></summary>
  <p><strong>Catatan:</strong> Kasus paling kritis di rangka pesawat dan jembatan baja akibat gabungan konsentrasi lubang dan retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek pengganda K_I saat retak kecil tumbuh dari tepi lubang bundar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Solusi klasik Bowie untuk satu retak maupun dua retak simetris di tepi lubang.</li>
    <li>Ketika retak sangat pendek (a << R), Y ≈ 1,12 * 3,0 = 3,36!</li>
    <li>Saat retak sudah jauh lebih panjang daripada jari-jari lubang (a >> R), lubang ikut menjadi bagian panjang retak efektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R (m): jari-jari lubang baut; a (m): panjang retak diukur dari tepi lubang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk retak sangat pendek di tepi lubang (a/R < 0,1): K_I ≈ 3,36 * sigma_nom * sqrt(pi * a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang baut (R = 10 mm) memiliki retak tepi kecil a = 0,5 mm (0,0005 m) di pelat tarik sigma_nom = 120 MPa. Karena berada di zona Kt = 3 lubang, K_I ≈ 3,36 * 120 * sqrt(pi*0,0005) = 15,98 MPa.m^(1/2) (jauh lebih besar dari retak tepi biasa 5,33!). Latihan: mengapa retak lubang tumbuh sangat cepat di awal lalu sedikit melambat? (kunci: keluar dari zona konsentrasi tegangan Kt = 3 lubang).</p>
  <h4>Batas Cakupan</h4><p>Digunakan langsung pada studi kasus penutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Kt lubang Buku 39 dengan K_I Buku 46. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Retak Permukaan Setengah Lingkaran pada Poros Bulat Berputar</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan awal retak lelah melintang pada bahu poros transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi K_I retak permukaan dangkal akibat lentur pada poros bulat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Faktor bentuk permukaan melingkar Y ≈ 0,65 hingga 0,75 untuk retak dangkal lentur.</li>
    <li>Tegangan permukaan lentur sigma_b = 32*M / (pi*d^3).</li>
    <li>Cepatnya akselerasi retak saat a/d melewati 0,2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a/d (-): rasio kedalaman retak terhadap diameter poros bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi kasar retak semi-sirkular dangkal (a/d < 0,2) pada poros lentur: K_I ≈ 0,72 * sigma_b * sqrt(pi * a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros d = 50 mm mengalami tegangan lentur permukaan sigma_b = 140 MPa dan memiliki retak setengah lingkaran sedalam a = 3 mm (0,003 m). Taksiran K_I ≈ 0,72 * 140 * sqrt(pi*0,003) = 9,79 MPa.m^(1/2). Latihan: hitung K_I bila a membesar menjadi 6 mm (kunci: 13,85 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Solusi presisi tinggi poros berlubang pasak memakai kurva Raju-Newman atau FEA 3D.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada studi kasus poros Bab 12. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan Buku Pegangan K_I (Tada, Murakami) secara Aman</h3></summary>
  <p><strong>Catatan:</strong> Cara memverifikasi definisi simbol a (setengah vs penuh) dan sigma (nominal vs lokal) sebelum memakai rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari salah baca handbook faktor intensitas tegangan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Periksa apakah gambar handbook memakai 2a atau a.</li>
    <li>Periksa apakah tegangan acuan sigma memakai luas bruto atau luas bersih.</li>
    <li>Uji kasus batas a/W -> 0 (harus kembali ke 1,00 atau 1,12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sumber katalog solusi K_I standar: Tada-Paris-Irwin, Murakami, BS 7910, dan API 579.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung, lakukan cek sanity: pada a/W = 0,01 nilai Y harus mendekati 1,0 (tengah) atau 1,12 (tepi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah rumus polinomial dari internet memberi Y = 0,45 pada a/W = 0,01 untuk retak tepi, rumus tersebut jelas keliru (atau punya definisi a yang berbeda!). Latihan: dua referensi handbook klasik paling terkenal untuk mencari faktor Y adalah? (kunci: Tada-Paris-Irwin dan Murakami).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok rumus K_I sebelum masuk ke aplikasi Leak-Before-Break Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 5. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kebocoran sebelum Patah (Leak-Before-Break) pada Bejana dan Pipa Bertekanan</h2></summary>
<p><strong>Catatan:</strong> Menguraikan konsep keselamatan kritis di mana retak menembus dinding dan membocorkan fluida sebagai alarm sebelum memicu ledakan.</p>
  <details>
  <summary><h3>A. Prinsip Fisik Kriteria Leak-Before-Break (LBB)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sebuah pipa atau bejana tekan lebih baik bocor perlahan daripada meledak berkeping-keping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan syarat matematis sederhana agar LBB tercapai.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak permukaan semi-eliptis tumbuh menembus tebal dinding t.</li>
    <li>Saat menembus (a = t), retak berubah menjadi retak tembus sepanjang 2a_L ≈ 2t.</li>
    <li>LBB terpenuhi bila panjang retak kritis tembus 2a_c > 2t (yaitu a_c > t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t (m): tebal dinding bejana/pipa; a_c (m): setengah panjang retak tembus kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat minimum konservatif Irwin (Y = 1,0): (1/pi) * (K_Ic / sigma_theta)^2 >= t (atau K_Ic >= sigma_theta * sqrt(pi * t)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan bertebalan t = 25 mm (0,025 m) memikul tegangan hoop sigma_theta = 200 MPa. Untuk memenuhi syarat LBB, material wajib memiliki K_Ic >= 200 * sqrt(pi * 0,025) = 56,0 MPa.m^(1/2). Jika baja hanya memiliki K_Ic = 45 MPa.m^(1/2), bejana akan MELEDAK sebelum sempat bocor! Latihan: berapa nilai a_c untuk K_Ic = 45 MPa.m^(1/2) tersebut? (kunci: 16,1 mm < 25 mm).</p>
  <h4>Batas Cakupan</h4><p>Konsep LBB industri nuklir (SRP 3.6.3) menambah koreksi plastis dan margin deteksi kebocoran.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3B (a_c) dengan Bab 4B (retak permukaan). <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan Dinding Maksimum yang Masih Memenuhi LBB</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mempertebal dinding bejana tekan secara sembarangan justru dapat menggagalkan syarat LBB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas tebal dinding t_max untuk LBB pada satu jenis material.</p>
  <h4>Poin bahasan</h4><ul>
    <li>t_max = (1/pi) * (K_Ic / sigma_kerja)^2.</li>
    <li>Trade-off: tekanan yang sama pada dinding lebih tebal menurunkan sigma_kerja sehingga a_c naik kuadratik.</li>
    <li>Pengaruh kenaikan rasio K_Ic/Sy terhadap keberhasilan LBB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_max (m): ketebalan maksimum yang masih menoleransi retak tembus seukuran 2t tanpa pecah cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tebal desain t dengan nilai (1/pi) * (K_Ic / sigma_theta)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bejana tekan dengan tekanan tetap p = 10 MPa dan jari-jari r = 500 mm, tegangan hoop sigma_theta = 5.000/t_mm = 5/t_m (MPa, dengan t_m dalam meter). Untuk K_Ic = 60 MPa.m^(1/2), LBB mensyaratkan 60 >= (5/t)*sqrt(pi*t) = 5*sqrt(pi/t), memberi t >= pi*(5/60)^2 = 21,8 mm! Latihan: bila tegangan kerja tetap 250 MPa, berapa batas atas t agar a_c >= t untuk K_Ic = 75 MPa.m^(1/2)? (kunci: 28,6 mm).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan jika tebal melampaui syarat plane strain, K_Ic adalah batas bawah yang sangat aman.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke filosofi fail-safe Bab 1E. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material untuk Memastikan LBB pada Bejana Bertekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan K_Ic minimum ketika tekanan dan ketebalan sudah dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kandidat baja yang memenuhi syarat LBB dengan margin keselamatan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja kuat sedang-ulet umumnya lebih mudah memenuhi LBB dibanding baja ultra-tinggi.</li>
    <li>Memakai faktor koreksi plastisitas (a_eff = a + r_p) untuk ketelitian lebih tinggi.</li>
    <li>Menyertakan faktor keamanan 1,2 hingga 1,5 pada K_Ic target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_Ic,target = FS * sigma_theta * sqrt(pi * t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih baja dari tabel material yang memenuhi K_Ic aktual >= K_Ic,target pada suhu operasi terendah (Buku 44!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa gas berdiameter 600 mm, t = 20 mm (0,020 m), tegangan hoop = 220 MPa, target FS = 1,4. Dibutuhkan K_Ic,target = 1,4 * 220 * sqrt(pi*0,020) = 77,2 MPa.m^(1/2). Latihan: bagaimana hubungan angka ini dengan DBTT di Buku 44? (kunci: pastikan suhu kerja jauh di atas DBTT agar K_Ic tidak anjlok!).</p>
  <h4>Batas Cakupan</h4><p>Koneksi langsung antara Buku 44 (menjaga K_Ic tinggi) dan Buku 46 (kriteria LBB).</p>
  <h4>Keterkaitan</h4><p>Memperkuat sinergi seluruh rumpun. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Peran Detektor Kebocoran dalam Strategi LBB Industri</h3></summary>
  <p><strong>Catatan:</strong> LBB hanya bekerja jika operator sempat mendeteksi kebocoran dan menghentikan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua syarat operasional LBB: laju bocor terdeteksi dan margin waktu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ukuran celah bocor harus menghasilkan laju aliran jauh di atas kepekaan sensor.</li>
    <li>Selisih waktu dari retak menembus (2a = 2t) hingga retak mencapai 2a_c harus cukup bagi shutdown.</li>
    <li>Peringatan pada fluida beracun atau tak berbau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Leak detection margin: rasio ukuran retak kritis terhadap ukuran retak tembus yang menghasilkan laju bocor minimum terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa sensor kebocoran (tekanan, gas, kelembaban) memiliki ambang deteksi yang jauh lebih kecil dari laju bocor retak kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika retak tembus 2t = 40 mm membocorkan uap 10 gpm (mudah terdeteksi sensor) sedangkan retak kritis adalah 2a_c = 160 mm (4 kali lebih panjang), operator memiliki margin besar untuk melakukan shutdown aman. Latihan: mengapa LBB tidak disarankan sebagai satu-satunya pengaman pada pipa berfluida sangat beracun? (kunci: kebocoran sekecil apa pun sudah membahayakan keselamatan manusia).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan laju aliran fluida melalui celah retak berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ke implementasi keselamatan pabrik. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan LBB vs Proof Test untuk Bejana Tekan</h3></summary>
  <p><strong>Catatan:</strong> Sinergi penyaringan retak awal (Buku 44 Bab 19A) dan syarat ketangguhan LBB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa dua metode ini saling melengkapi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Proof test (1,5x tekanan) membuktikan tak ada retak > a_c,proof pada saat awal.</li>
    <li>LBB memastikan seandainya retak tumbuh di masa depan, ia bocor dulu sebelum pecah.</li>
    <li>Integrasi keduanya pada bejana LPG dan pembangkit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_c,proof = (1/pi)*(K_Ic / (Y * 1,5*sigma_op))^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan a_c,proof jauh lebih kecil dari tebal dinding dan pastikan K_Ic memenuhi LBB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji hidrostatik 1,5x tekanan membuktikan tak ada retak melampaui 1/2,25 = 44,4% ukuran retak kritis saat operasi normal! Latihan: mengapa proof test tidak menjamin keamanan selamanya bila ada beban siklik? (kunci: retak yang lolos di bawah a_c,proof tetap bisa tumbuh melalui Hukum Paris Bab 6).</p>
  <h4>Batas Cakupan</h4><p>Membuka jalan langsung ke Hukum Paris pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan pertumbuhan retak lelah. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pertumbuhan Retak Lelah dan Hukum Paris da/dN terhadap Rentang Delta K</h2></summary>
<p><strong>Catatan:</strong> Menguraikan hukum paling terkenal dalam mekanika patahan siklik untuk mengukur kecepatan tumbuh retak per siklus.</p>
  <details>
  <summary><h3>A. Persamaan Paris-Erdogan dan Tiga Wilayah Kurva log(da/dN) vs log(Delta_K)</h3></summary>
  <p><strong>Catatan:</strong> Membaca grafik berbentuk huruf S terbalik dari ambang hingga patah cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan Hukum Paris dan mengidentifikasi wilayah II tempat rumus berlaku.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Wilayah I (near-threshold): laju sangat lambat mendekati Delta_K_th.</li>
    <li>Wilayah II (Paris regime): garis lurus log-log da/dN = C * (Delta_K)^m.</li>
    <li>Wilayah III (unstable): laju melesat menuju K_max = K_Ic.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>da/dN (m/siklus atau mm/siklus): laju pertumbuhan retak per siklus; C, m: konstanta material Paris (tipikal logam m = 2 hingga 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>da/dN = C * (Delta_K)^m (valid hanya di Wilayah II).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural memiliki C = 1,0e-11 (untuk da/dN dalam m/siklus dan Delta_K dalam MPa.m^(1/2)) dan m = 3,0. Pada Delta_K = 20 MPa.m^(1/2), laju tumbuh retak adalah da/dN = 1,0e-11 * 20^3 = 0,080x10^-6 m/siklus (= 0,080 mikrometer/siklus). Latihan: hitung da/dN jika Delta_K naik 2x lipat menjadi 40 MPa.m^(1/2) (kunci: 8 kali lebih cepat, 0,64 mikrometer/siklus!).</p>
  <h4>Batas Cakupan</h4><p>Persamaan dasar Paris tidak memuat efek rasio R secara eksplisit (dibahas pada Bab 7C).</p>
  <h4>Keterkaitan</h4><p>Mengambil input Delta_K dari Bab 2D. <strong>Sumber:</strong> Paris & Erdogan (1963), A Critical Analysis of Crack Propagation Laws, Journal of Basic Engineering, 85(4), 528-533.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Konsistensi Satuan Konstanta C (m/siklus vs mm/siklus)</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan paling fatal pada perhitungan Hukum Paris: faktor 1.000 pada konstanta C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai C dari satuan mm/siklus ke m/siklus tanpa salah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nilai C dalam mm/siklus tepat 1.000 kali lebih besar daripada C dalam m/siklus!</li>
    <li>Satuan C sejati: (m/siklus) / (MPa.m^(1/2))^m.</li>
    <li>Cek kewajaran orde: baja feritik-perlitik pada m=3 punya C ≈ 6,9e-12 (m/siklus) atau 6,9e-9 (mm/siklus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C_mm = 1.000 * C_m (jika Delta_K tetap dalam MPa.m^(1/2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah tabel literatur menulis da/dN dalam m/siklus atau mm/siklus sebelum menyalin nilai C!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Barsom & Rolfe memberi nilai klasik baja feritik-perlitik C = 6,9e-12 m/siklus (m = 3,0). Dalam mm/siklus nilainya adalah 6,9e-9 mm/siklus. Memakai C = 6,9e-9 dengan integral a dalam meter menghasilkan prediksi umur 1.000 kali lebih pendek! Latihan: ubah C = 2,5e-8 mm/siklus ke m/siklus (kunci: 2,5e-11 m/siklus).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan satuan ini selalu menjadi titik pemeriksaan utama Auditor AI!</p>
  <h4>Keterkaitan</h4><p>Menjamin ketelitian integrasi umur di Bab 9. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai C dalam mm/siklus dari buku teks lalu memasukkannya ke rumus integral dengan batas panjang retak a dalam satuan meter.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Konstanta Tipikal Paris (C dan m) Menurut Barsom-Rolfe</h3></summary>
  <p><strong>Catatan:</strong> Referensi cepat rentang eksponen m dan C untuk baja karbon, martensitik, dan aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai awal C dan m untuk skrining desain konservatif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Baja feritik-perlitik: m = 3,0, C = 6,9e-12 (m/siklus).</li>
    <li>Baja martensitik: m = 2,25, C = 1,35e-10 (m/siklus).</li>
    <li>Baja tahan karat austenitik: m = 3,25, C = 5,6e-12 (m/siklus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Satuan standar Barsom-Rolfe di atas: da/dN dalam m/siklus dan Delta_K dalam MPa.m^(1/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konstanta konservatif batas atas Barsom-Rolfe bila data uji ASTM E647 spesifik material belum tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Delta_K = 25 MPa.m^(1/2), baja feritik-perlitik (C = 6,9e-12, m = 3,0) memberi da/dN = 6,9e-12 * 25^3 = 0,108x10^-6 m/siklus. Dalam 10.000 siklus awal, retak tumbuh kira-kira 1,08 mm! Latihan: hitung da/dN pada Delta_K = 15 MPa.m^(1/2) (kunci: 0,023 mikrometer/siklus).</p>
  <h4>Batas Cakupan</h4><p>Angka ini berlaku di lingkungan udara kering suhu ruang; lingkungan korosif dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai data latihan di Bab 9. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan C dan m dari Dua Titik Uji ASTM E647</h3></summary>
  <p><strong>Catatan:</strong> Linearisasi log-log pada Wilayah II untuk mengekstrak konstanta Paris dari laporan laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung m dan C dari dua pasangan data (Delta_K, da/dN).</p>
  <h4>Poin bahasan</h4><ul>
    <li>m = log10(rate_2/rate_1) / log10(DK_2/DK_1).</li>
    <li>C = rate_1 / (DK_1)^m.</li>
    <li>Uji balik prediksi ke titik data kedua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ASTM E647: standar pengujian laju pertumbuhan retak lelah (compact tension CT atau M(T)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua titik yang jelas berada di garis lurus Wilayah II (hindari ujung bawah dekat Delta_K_th dan ujung atas dekat K_Ic).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian lab menghasilkan da/dN = 1,0e-8 m/siklus pada DK = 10 MPa.m^(1/2) dan 8,0e-8 m/siklus pada DK = 20 MPa.m^(1/2). Nilai m = log(8)/log(2) = 3,00, dan C = 1,0e-8 / 10^3 = 1.0e-11 m/siklus. Latihan: hitung prediksi da/dN pada DK = 30 MPa.m^(1/2) (kunci: 2,7e-7 m/siklus).</p>
  <h4>Batas Cakupan</h4><p>Prosedur laboratorium lengkap dirujuk langsung ke ASTM E647-23.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman asal konstanta Paris. <strong>Sumber:</strong> ASTM E647-23, Standard Test Method for Measurement of Fatigue Crack Growth Rates.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Fisik Hukum Paris vs Kurva S-N (Buku 42)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sebuah komponen berretak tidak bisa lagi dinilai memakai kurva S-N biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peran kedua kurva pada total umur kelelahan komponen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Total umur N_total = N_inisiasi (S-N, Buku 42-43) + N_propagasi (Paris, Buku 46).</li>
    <li>Pada komponen sambungan las besar, retak mikro sudah ada sejak hari pertama sehingga N_total ≈ N_propagasi!</li>
    <li>Mengapa struktur las di Eurocode 3 cenderung memiliki kemiringan m = 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N_inisiasi vs N_propagasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika komponen sudah memiliki retak terukur melalui NDT, langsung gunakan Hukum Paris (abaikan N_inisiasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen poros mulus menghabiskan > 80% umurnya untuk membentuk inti retak (dominan Buku 42-43). Sebaliknya, sambungan las jembatan sudah memiliki takik/cacat awal sehingga > 90% umurnya adalah tahap perambatan retak (dominan Buku 46!). Latihan: jika N_inisiasi = 0, apakah kurva S-N tetap aman dipakai? (kunci: tidak, wajib memakai Hukum Paris).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan keterkaitan harmonis antara Buku 42, 43, dan 46.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh seri kelelahan dalam rumpun ini. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Besar Eksponen m terhadap Sensitivitas Umur terhadap Beban</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menaikkan beban 20% memangkas sisa umur perambatan retak hampir separuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan N_p sebanding (Delta_sigma)^(-m).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Substitusi Delta_K = Y*Delta_sigma*sqrt(pi*a) ke integral Paris.</li>
    <li>Pada m = 3, kenaikan Delta_sigma 20% menurunkan sisa umur menjadi 1/(1,2)^3 = 57,9%.</li>
    <li>Pada aluminium (m ≈ 3 hingga 4), sensitivitasnya lebih tinggi lagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio umur propagasi N_2 / N_1 = (Delta_sigma_1 / Delta_sigma_2)^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio cepat ini untuk menilai dampak kenaikan kapasitas beban pada mesin tua (Bab 21).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja (m = 3,0) dirancang untuk beban siklik 100 MPa (sisa umur 100.000 siklus). Bila beban naik 25% menjadi 125 MPa, sisa umur anjlok menjadi 100.000 / 1,25^3 = 51.200 siklus (hilang 48,8%!). Latihan: hitung sisa umur bila m = 4,0 (kunci: 40.960 siklus).</p>
  <h4>Batas Cakupan</h4><p>Valid selama Delta_K tetap di Wilayah II.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar integrasi penuh di Bab 9. <strong>Sumber:</strong> Paris & Erdogan (1963), A Critical Analysis of Crack Propagation Laws, Journal of Basic Engineering, 85(4), 528-533.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Daerah Ambang Delta K_th dan Daerah Patah Cepat pada Kurva Pertumbuhan Retak</h2></summary>
<p><strong>Catatan:</strong> Menguraikan batas bawah tidak merambat (Wilayah I) dan batas atas patah cepat (Wilayah III) yang membatasi Hukum Paris.</p>
  <details>
  <summary><h3>A. Ambang Pertumbuhan Retak Delta_K_th dan Kriteria Aman Tak Merambat</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kita menghitung panjang retak maksimum yang tidak akan pernah tumbuh pada beban siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung a_th dari Delta_K_th dan rentang tegangan kerja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bila Delta_K < Delta_K_th, laju da/dN ≈ 0 (retak dorman).</li>
    <li>Rumus a_th = (1/pi) * (Delta_K_th / (Y * Delta_sigma))^2.</li>
    <li>Rentang tipikal Delta_K_th baja: 3 hingga 8 MPa.m^(1/2) (menurun saat R naik!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_K_th (MPa.m^(1/2)): ambang faktor intensitas tegangan pertumbuhan retak lelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Retak dianggap tidak tumbuh bila Y * Delta_sigma * sqrt(pi * a) < Delta_K_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Delta_K_th = 6,0 MPa.m^(1/2)) mengalami rentang tegangan Delta_sigma = 80 MPa pada retak tepi (Y = 1,12). Panjang retak ambang a_th = (1/pi)*(6,0 / (1,12*80))^2 = 1,43 mm! Artinya retak tepi < 1,43 mm tidak akan merambat. Latihan: berapa a_th bila Delta_sigma naik ke 160 MPa? (kunci: 0,36 mm).</p>
  <h4>Batas Cakupan</h4><p>Bila ada lonjakan beban sesekali yang melewati Delta_K_th, retak bisa mulai tumbuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas bawah kurva Paris Bab 6A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Wilayah III: Persamaan Forman untuk Menyertakan Akselerasi Menuju K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Mengapa Hukum Paris biasa meremehkan laju tumbuh retak saat K_max mendekati K_Ic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali modifikasi Forman yang menyertakan rasio R dan K_Ic.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk Forman: da/dN = C_F * (Delta_K)^m / [ (1 - R)*K_Ic - Delta_K ].</li>
    <li>Saat K_max = Delta_K/(1-R) mendekati K_Ic, penyebut menuju nol sehingga da/dN menuju tak hingga.</li>
    <li>Menggabungkan Wilayah II dan III dalam satu rumus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C_F: konstanta material Forman; R = K_min / K_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Forman ketika K_max dalam analisis sudah melampaui sekitar 70% dari K_Ic.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika K_Ic = 50 MPa.m^(1/2) dan R = 0,2, maka batas (1-R)*K_Ic = 40 MPa.m^(1/2). Saat Delta_K naik dari 20 menjadi 38, penyebut mengecil dari 20 menjadi hanya 2 (laju melonjak jauh melampaui prediksi Paris!). Latihan: nilai Delta_K berapa yang membuat penyebut Forman bernilai nol? (kunci: 40 MPa.m^(1/2), artinya patah cepat!).</p>
  <h4>Batas Cakupan</h4><p>Persamaan lanjutan seperti NASGRO juga menyertakan Delta_K_th dan crack closure sekaligus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas atas kurva Paris Bab 6A. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Rasio Tegangan R terhadap Delta_K_th dan Laju Tumbuh Retak</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tegangan rata-rata tarik tinggi (R tinggi) mempercepat pertumbuhan retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tren penurunan Delta_K_th seiring kenaikan rasio R.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan aproksimasi Elber / penutupan retak (crack closure).</li>
    <li>Baja karbon: Delta_K_th(R) ≈ 7 * (1 - 0,85*R) MPa.m^(1/2) untuk 0,1 <= R <= 0,8 (BS 7910/Barsom).</li>
    <li>Kenaikan R juga menggeser kurva Paris sedikit ke atas (persamaan Walker).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_op (MPa.m^(1/2)): faktor intensitas tegangan saat permukaan retak mulai terbuka penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Delta_K_th konservatif saat R tidak diketahui atau ada tegangan sisa tarik tinggi, gunakan nilai pada R tinggi (misal R = 0,5 hingga 0,7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aproksimasi BS 7910 memberi Delta_K_th ≈ 7*(1 - 0,85*0,1) = 6,4 MPa.m^(1/2) pada R = 0,1, namun turun drastis ke 7*(1 - 0,85*0,7) = 2,8 MPa.m^(1/2) pada R = 0,7! Latihan: mengapa komponen las as-welded selalu dievaluasi pada R tinggi? (kunci: adanya tegangan sisa tarik las selevel kuat luluh).</p>
  <h4>Batas Cakupan</h4><p>Menjaga koneksi konseptual ke tegangan sisa las Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan rasio R pada Hukum Paris Bab 6A. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Retak Pendek (Short Crack Problem)</h3></summary>
  <p><strong>Catatan:</strong> Peringatan bahwa retak mikro (< 0,1-0,5 mm) bisa tumbuh di bawah Delta_K_th retak panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas bawah ukuran retak agar LEFM tetap sah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kurva ambang Kitagawa-Takahashi yang menghubungkan batas lelah Se dengan Delta_K_th.</li>
    <li>Panjang retak transisi El Haddad a_0 = (1/pi)*(Delta_K_th / (Y * Delta_sigma_e))^2.</li>
    <li>Retak mikro tumbuh lebih cepat karena belum terbentuk crack closure.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram Kitagawa-Takahashi: batas transisi antara kelelahan mulus (Buku 42) dan retak panjang LEFM (Buku 46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk retak di bawah ~0,5 mm, gunakan evaluasi S-N/Goodman (Buku 42-43) atau koreksi El Haddad, jangan memakai Delta_K_th retak panjang mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan Delta_K_th = 6 MPa.m^(1/2) dan batas lelah rentang Delta_sigma_e = 400 MPa (Y = 1,12) memiliki ukuran retak El Haddad a_0 = (1/pi)*(6/(1,12*400))^2 = 0,057 mm (~57 mikrometer). Latihan: model mana yang dipakai untuk cacat 0,02 mm? (kunci: batas lelah S-N Buku 42).</p>
  <h4>Batas Cakupan</h4><p>Mempertegas jembatan teoretis antara Buku 42 dan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas wilayah bawah. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Peta Wilayah Kurva da/dN untuk Pengambilan Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Alur tiga cabang saat mengevaluasi satu retak terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah retak dorman, tumbuh stabil, atau akan langsung patah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cek 1: K_max >= K_Ic -> PATAH SEKETIKA (berhenti/ganti).</li>
    <li>Cek 2: Delta_K < Delta_K_th -> DORMAN (pantau berkala).</li>
    <li>Cek 3: Wilayah II -> integrasikan Hukum Paris (Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan evaluasi retak terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu jalankan Cek 1 (K_max vs K_Ic) sebelum menghitung integrasi siklus Paris!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja (K_Ic = 55, Delta_K_th = 5 MPa.m^(1/2)) memiliki retak dengan K_max = 18 dan K_min = 10 (Delta_K = 8). Cek 1: 18 < 55 (tidak patah cepat). Cek 2: 8 > 5 (retak aktif tumbuh!). Lanjut ke integrasi Paris Bab 9. Latihan: bagaimana keputusannya bila K_max = 58? (kunci: PATAH SEKETIKA, hentikan operasi).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok batas wilayah pertumbuhan retak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan input ukuran retak awal NDT pada Bab 8. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ukuran Retak Awal dari Kemampuan Deteksi Inspeksi Tak Merusak</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan ambang deteksi alat NDT (DPI, MPI, UT, RT) sebagai input wajib a_i dalam integrasi Hukum Paris.</p>
  <details>
  <summary><h3>A. Konsep Probability of Detection (POD) dan Nilai a_90/95</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ukuran retak awal a_i tidak diambil dari retak terkecil yang pernah terlihat di lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti statistik a_90/95 sebagai input konservatif mekanika patahan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>POD: probabilitas alat NDT menemukan retak berukuran a.</li>
    <li>a_90/95: ukuran retak yang terdeteksi 90% waktu dengan tingkat keyakinan 95%.</li>
    <li>Bila tak ada retak ditemukan saat inspeksi, kita asumsikan retak sebesar a_90/95 lolos!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_90/95 (mm): ukuran cacat terbesar yang mungkin terlewat saat inspeksi dinyatakan 'bersih'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan a_i = a_90/95 untuk menetapkan interval inspeksi komponen kritis (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi UT dinyatakan bersih tanpa temuan. Jika kurva POD alat tersebut memberi a_90/95 = 2,5 mm, maka perhitungan umur aman wajib dimulai dari a_i = 2,5 mm (bukan 0 mm!). Latihan: apakah memilih a_i lebih besar memberi interval inspeksi lebih pendek atau lebih panjang? (kunci: lebih pendek dan lebih konservatif).</p>
  <h4>Batas Cakupan</h4><p>Kurva POD resmi bergantung pada geometri komponen, keterampilan operator, dan prosedur NDT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan inspeksi lapangan ke integrasi Paris Bab 9. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Ukuran Deteksi Tipikal: Visual, DPI, MPI, UT, dan RT</h3></summary>
  <p><strong>Catatan:</strong> Rentang kasar kemampuan tiap metode inspeksi standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai asumsi awal a_i yang masuk akal untuk tiap metode inspeksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Visual: kasar (~3-5 mm ke atas, permukaan saja).</li>
    <li>DPI / MPI: sangat peka retak permukaan (~0,5-1,5 mm).</li>
    <li>UT / PAUT: baik untuk retak internal planar (~1,5-3,0 mm).</li>
    <li>RT: kurang peka terhadap retak tipis yang tidak sejajar sinar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cacat permukaan (DPI/MPI) vs cacat internal (UT/PAUT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan lokasi retak yang mungkin terjadi (permukaan vs dalam las) dengan metode NDT yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak sudut lubang baut selalu berawal di permukaan tepi lubang -> pilih DPI/MPI atau Eddy Current (a_i ~ 1,0 mm), bukan RT! Latihan: mengapa retak tipis tegak lurus berkas sinar-X sering lolos dari RT? (kunci: perbedaan tebal lintasan sinar terlalu kecil untuk menciptakan kontras gelap).</p>
  <h4>Batas Cakupan</h4><p>Detail teknis pelaksanaan DPI/MPI dirujuk ke Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data input realistis untuk studi kasus Bab 12. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Penggabungan Dua Retak Berdekatan (Coalescence)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua retak kecil yang sangat dekat diperlakukan sebagai satu retak panjang gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan pendekatan sederhana BS 7910/API 579 untuk cacat kembar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jika jarak celah s antar dua retak lebih kecil dari batas interaksi (misal s <= max(a_1, a_2) atau s <= 2*a_min), gabungkan menjadi 1 retak.</li>
    <li>Panjang gabungan = 2c_1 + s + 2c_2.</li>
    <li>Dampak langsung kenaikan K_I akibat panjang permukaan membesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>s (mm): jarak antara ujung terdekat dua retak segaris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ukuran retak tunggal ekivalen bila kriteria interaksi terpenuhi agar tidak meremehkan K_I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua retak permukaan sepanjang 8 mm dan 6 mm (a = 3 mm) terpisah jarak s = 2 mm. Karena s < a, keduanya digabung menjadi satu retak panjang total 8 + 2 + 6 = 16 mm! Latihan: mengapa retak gabungan lebih berbahaya daripada dua retak terpisah? (kunci: zona tegangan keduanya saling tumpang tindih di jembatan sempit s).</p>
  <h4>Batas Cakupan</h4><p>Aturan interaksi eksak tiga dimensi mengikuti API 579-1 / BS 7910.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian input sebelum integrasi Bab 9. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Cacat Tak-Beraturan menjadi Retak Semi-Eliptis Pembungkus</h3></summary>
  <p><strong>Catatan:</strong> Cara menyederhanakan bentuk cacat las nyata agar cocok dimasukkan ke rumus standar Bab 4B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membungkus profil cacat tak beraturan dalam persegi panjang atau semi-elips.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambil kedalaman maksimum a = a_max.</li>
    <li>Ambil panjang total terluar 2c = L_max.</li>
    <li>Prosedur konservatif menjamin K_I hitung >= K_I aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bounding flaw: bentuk elips/persegi terkecil yang melingkupi seluruh area cacat terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dimensi pembungkus (a_max, 2c_max) dalam perhitungan Bab 4B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta UT menunjukkan cacat las tak beraturan dengan kedalaman terdalam 4,2 mm dan rentang terpanjang 18 mm. Dimensi pembungkus konservatif adalah a = 4,2 mm dan 2c = 18 mm (c = 9 mm). Latihan: mengapa memakai kedalaman rata-rata (misal 2,8 mm) dilarang? (kunci: meremehkan titik lokal paling dalam yang paling cepat merambat).</p>
  <h4>Batas Cakupan</h4><p>Bila cacat sangat kompleks, gunakan FEA 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup bab input retak awal. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Input Sebelum Integrasi Sisa Umur</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kesalahan tanda, satuan meter, atau faktor Y sebelum mengintegrasikan Hukum Paris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan satu lembar input bersih untuk perhitungan Bab 9.</p>
  <h4>Poin bahasan</h4><ul>
    <li>a_i (m) dari NDT atau a_90/95.</li>
    <li>a_c (m) dari K_Ic (Bab 3B).</li>
    <li>C dan m dalam satuan konsisten (Bab 6B).</li>
    <li>Delta_sigma (MPa) dan Y.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lembar parameter integrasi Paris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa a_i < a_c dan Delta_K(a_i) >= Delta_K_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ternyata a_i >= a_c, integrasi tidak perlu dijalankan karena komponen sudah gagal seketika! Latihan: jika a_i = 2 mm dan a_c = 14 mm, berapa rentang perambatan retak yang diintegrasikan? (kunci: 0,002 m hingga 0,014 m).</p>
  <h4>Batas Cakupan</h4><p>Menuju integrasi penuh di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar Bab 9. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Integrasi Hukum Paris untuk Sisa Umur Retak yang Terdeteksi</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menyelesaikan integral tertutup (konstan Y) serta integrasi numerik bertahap (Y berubah) untuk menghitung siklus N_p.</p>
  <details>
  <summary><h3>A. Integrasi Tertutup Hukum Paris untuk Faktor Geometri Y Konstan</h3></summary>
  <p><strong>Catatan:</strong> Rumus analitis paling terkenal untuk menghitung jumlah siklus sisa umur dari a_i hingga a_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_p secara tepat untuk kasus m != 2 (umumnya m = 3).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pisahkan variabel: dN = da / [ C * (Y * Delta_sigma * sqrt(pi*a))^m ].</li>
    <li>Integrasikan dari a_i ke a_f.</li>
    <li>Perhatikan tanda negatif ganda saat m > 2 agar hasil selalu positif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N_p (siklus): jumlah siklus propagasi dari ukuran awal a_i ke ukuran akhir a_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk m != 2: N_p = [ a_f^(1 - m/2) - a_i^(1 - m/2) ] / [ C * (1 - m/2) * (Y * Delta_sigma * sqrt(pi))^m ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (C = 6,9e-12 m/siklus, m = 3,0) memikul Delta_sigma = 100 MPa pada retak tepi (Y = 1,12) dari a_i = 2 mm (0,002 m) hingga a_f = 18 mm (0,018 m). Nilai 1-m/2 = -0,5. Pembilang = (0,018^-0,5 - 0,002^-0,5) = -14,907. Faktor (Y*Delta_sigma*sqrt(pi))^3 = 7.823.100. Penyebut = 6,9e-12*(-0,5)*7.823.100 = -2.6990e-05. Hasil N_p = 552.326 siklus! Latihan: berapa siklus jika a_i diperkecil ke 1 mm? (kunci: sekitar 895.500 siklus).</p>
  <h4>Batas Cakupan</h4><p>Sangat peka terhadap ukuran retak awal a_i (mengurangi a_i separuh memberi umur jauh lebih panjang!).</p>
  <h4>Keterkaitan</h4><p>Mengambil input lengkap dari Bab 6 dan Bab 8. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Khusus m = 2 dengan Integrasi Logaritma Natural</h3></summary>
  <p><strong>Catatan:</strong> Bentuk rumus saat penyebut (1 - m/2) tepat bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_p dengan aman menggunakan fungsi ln(a_f/a_i).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada m = 2, pangkat a menjadi -1 sehingga integralnya menjadi ln(a).</li>
    <li>Rumus: N_p = ln(a_f / a_i) / [ C * (Y * Delta_sigma * sqrt(pi))^2 ].</li>
    <li>Cek agar tak pernah membagi nol di spreadsheet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kasus khusus m = 2 (jarang pada baja umum, kadang muncul pada paduan khusus).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_p = ln(a_f / a_i) / [ pi * C * (Y * Delta_sigma)^2 ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: material hipotetis (C = 2,0e-10 m/siklus, m = 2,0, Y = 1,0, Delta_sigma = 100 MPa) tumbuh dari a_i = 2 mm ke a_f = 20 mm. Nilai N_p = ln(20/2) / [pi * 2e-10 * 10000] = 366.468 siklus. Latihan: berapa kali lebih panjang jika tumbuh dari 2 mm ke 200 mm? (kunci: tepat 2 kali lipat karena ln(100) = 2*ln(10)!).</p>
  <h4>Batas Cakupan</h4><p>Jangan lupa cek satuan C dalam m/siklus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 9A. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3 & 10, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Numerik Bertahap ketika Faktor Geometri Y Berubah</h3></summary>
  <p><strong>Catatan:</strong> Metode tabel sederhana (Euler/midpoint) saat Y bergantung pada rasio a/W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa umur dalam Excel/tabel menggunakan langkah Delta_a.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bagi rentang [a_i, a_f] menjadi beberapa interval Delta_a (misal 1 mm atau 2 mm).</li>
    <li>Di tiap interval, hitung a_mid, Y(a_mid), Delta_K(a_mid), da/dN, lalu Delta_N = Delta_a / (da/dN).</li>
    <li>Jumlahkan seluruh Delta_N.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_a (m): lebar langkah retak; Delta_N (siklus): jumlah siklus untuk menumbuhkan retak sebesar Delta_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_total = sum( Delta_a_j / [ C * (Delta_K_mid,j)^m ] ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak tengah (W = 100 mm, C = 6,9e-12, m = 3, Delta_sigma = 120 MPa) tumbuh dari a = 10 mm ke 12 mm (Delta_a = 0,002 m). Pada a_mid = 11 mm, Y = sqrt(sec(pi*11/100)) = 1,031. Delta_K = 23,00 MPa.m^(1/2). Laju = 8.393e-08 m/siklus, sehingga Delta_N = 23.830 siklus. Latihan: mengapa langkah Delta_a lebih kecil di awal? (kunci: karena sebagian besar umur dihabiskan di ukuran retak kecil!).</p>
  <h4>Batas Cakupan</h4><p>Semakin kecil Delta_a, semakin akurat hasil integrasinya.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk jadwal inspeksi Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Sebagian Besar Siklus Dihabiskan saat Retak Masih Kecil</h3></summary>
  <p><strong>Catatan:</strong> Bukti numerik bahwa menggandakan retak dari 2 ke 4 mm memakan jauh lebih banyak siklus daripada dari 10 ke 18 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan percepatan eksponensial kurva a terhadap N.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung porsi siklus pada paruh pertama vs paruh kedua rentang [a_i, a_c].</li>
    <li>Konsekuensi psikologis berbahaya: retak tampak diam bertahun-tahun lalu tiba-tiba patah!</li>
    <li>Alasan ilmiah mengapa deteksi dini (a_i kecil) amat berharga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva a vs N: sangat landai di awal, melesat vertikal di dekat a_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan N(a_i -> 2*a_i) terhadap N(a_i -> a_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus Subbab 9A (a_i = 2 mm ke a_f = 18 mm, total 552.326 siklus), pertumbuhan hanya dari 2 mm ke 6 mm saja sudah memakan 63,4% dari seluruh sisa umur! Sedangkan dari 12 mm ke 18 mm hanya 11,2% terakhir! Latihan: mengapa retak yang tumbuh dari 10 ke 12 mm jauh lebih mendesak daripada 2 ke 4 mm? (kunci: karena sisa waktu ke patah tinggal sangat sedikit!).</p>
  <h4>Batas Cakupan</h4><p>Menjadi argumen kuat untuk Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bahasan penentuan interval inspeksi Bab 15. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Siklus Sisa Umur N_p Menjadi Bulan atau Tahun Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan N_p menjadi tanggal inspeksi ulang nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kalender berdasarkan frekuensi beban tahunan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tentukan jumlah siklus per hari/tahun f_siklus.</li>
    <li>Umur kalender T_sisa = N_p / f_siklus.</li>
    <li>Bagi dengan faktor keamanan (umumnya 2 atau 3) untuk menetapkan jadwal inspeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>f_siklus (siklus/tahun): frekuensi operasi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interval inspeksi = T_sisa / FS_inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros memiliki sisa umur N_p = 550.000 siklus dan beroperasi 100.000 siklus/tahun. Maka T_sisa = 5,5 tahun. Dengan faktor keamanan inspeksi 2,5, jadwal inspeksi berikutnya ditetapkan setiap 2,2 tahun! Latihan: bagaimana bila frekuensi kerja naik menjadi 200.000 siklus/tahun? (kunci: interval inspeksi memendek menjadi 1,1 tahun).</p>
  <h4>Batas Cakupan</h4><p>Jika komponen mengalami spektrum beban acak, gunakan tegangan ekivalen RMS atau integrasi rainflow.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok integrasi dan masuk ke kesalahan umum Bab 10. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Mengabaikan Retak Kecil pada Komponen Bertegangan Siklik Tinggi</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa retak 1 mm di mesin berputaran tinggi bisa mematahkan poros dalam hitungan jam.</p>
  <details>
  <summary><h3>A. Bahaya Menunda Perbaikan Retak 'Kecil' pada Poros Ber-rpm Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan laju tumbuh retak dengan frekuensi 1.500 hingga 3.000 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kalender sangat singkat yang tersisa ketika retak ditemukan di poros berputar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>1.500 rpm = 90.000 siklus/jam = 2,16 juta siklus/hari!</li>
    <li>Bahkan sisa umur 500.000 siklus habis hanya dalam ~5,5 jam!</li>
    <li>Pentingnya keputusan shutdown seketika.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi putar poros f = rpm * 60 (siklus/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu kalender dalam JAM (bukan tahun!) untuk seluruh mesin berputar cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros pompa berputar 1.800 rpm (108.000 siklus/jam) memiliki retak dengan sisa umur N_p = 400.000 siklus. Waktu hingga patah total hanyalah 400.000 / 108.000 = 3,70 jam (kurang dari setengah shift kerja!). Latihan: berapa jam tersisa jika poros berputar 3.000 rpm? (kunci: 2,22 jam!).</p>
  <h4>Batas Cakupan</h4><p>Komponen statik lambat (misal jembatan) punya waktu bulan/tahun, sedangkan poros cepat hanya punya jam!</p>
  <h4>Keterkaitan</h4><p>Menerapkan Subbab 9E ke konteks mesin industri nyata. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Kesalahan Memakai a_f = a_c tanpa Margin</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mengintegrasikan sampai a_c penuh berisiko tinggi karena sebaran K_Ic dan C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih batas akhir retak aman a_f = min(a_c / FS_a, batas geometri).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebaran K_Ic bisa +-15% dan C bisa bervariasi 2x lipat.</li>
    <li>Karena kurva a-N curam di dekat a_c, memangkas a_f menjadi 0,5*a_c hanya mengurangi sedikit umur total namun menambah keamanan besar.</li>
    <li>Kombinasi dengan batas tebal/lebar komponen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_f (m): panjang retak akhir desain (dipilih lebih kecil dari a_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan a_f = 0,5 * a_c (atau sesuai faktor keamanan kode) sebelum mengintegrasikan Hukum Paris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus Bab 9A (a_i = 2 mm, a_c = 18 mm), memotong batas akhir menjadi a_f = 9 mm (separuh a_c!) masih menyisakan 79,3% siklus total, namun memberi margin keamanan 2x terhadap patah getas! Latihan: mengapa margin a_f begitu murah dalam hal siklus? (kunci: karena laju da/dN di dekat a_c sudah sangat cepat).</p>
  <h4>Batas Cakupan</h4><p>Menguatkan alasan kehati-hatian pada Subbab 9D.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada jadwal inspeksi Bab 15. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Efek Menutup Retak dengan Cat Tebal atau Pengelasan Kosmetik</h3></summary>
  <p><strong>Catatan:</strong> Bahaya fatal menutupi retak permukaan tanpa menghilangkan akar retaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pengelasan tipis di permukaan atas retak tidak menghentikan K_I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Akar retak internal tetap tajam sehingga K_I tetap bekerja.</li>
    <li>Pengelasan kosmetik menambah tegangan sisa tarik baru yang mempercepat tumbuh retak.</li>
    <li>Prosedur benar: gouging hingga dasar retak bersih (verifikasi MPI) baru las ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Weld gouging: penggerindaan/pemotongan seluruh kedalaman retak sebelum dilas ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang keras segala bentuk 'menutup cat' atau 'las permukaan' pada retak lelah aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak sepanjang 12 mm sedalam 5 mm pada rangka alat berat dilas tipis 1 mm di atasnya. Retak tersembunyi di bawah las tetap memiliki kedalaman 5 mm dan menembus lapisan las baru dalam beberapa hari kerja. Latihan: uji apa yang wajib dilakukan setelah retak digerinda sebelum las ulang? (kunci: MPI atau DPI untuk memastikan 0 mm sisa retak).</p>
  <h4>Batas Cakupan</h4><p>Prosedur perbaikan las mengikuti AWS D1.1 / ASME IX.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke teknik perbaikan sementara lubang bor Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Pengurangan Beban 20% Tidak Langsung Menghentikan Retak</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara memperlambat laju tumbuh vs membawa Delta_K ke bawah Delta_K_th.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar penurunan tegangan yang dibutuhkan agar retak benar-benar berhenti.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Turun 20% beban hanya memperpanjang umur ~2x (pada m=3), retak tetap tumbuh!</li>
    <li>Untuk berhenti total, Delta_sigma harus diturunkan sampai Delta_K < Delta_K_th.</li>
    <li>Rumus Delta_sigma_th = Delta_K_th / (Y * sqrt(pi * a)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_sigma_th (MPa): rentang tegangan maksimum agar retak berukuran a berhenti tumbuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio Delta_sigma_th / Delta_sigma_aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak tepi a = 5 mm (Y = 1,12, Delta_K_th = 6 MPa.m^(1/2)) mengalami Delta_sigma = 100 MPa (Delta_K = 14,0 MPa.m^(1/2)). Batas berhenti adalah 6 / (1,12*sqrt(pi*0,005)) = 42,7 MPa. Menurunkan beban 20% (ke 80 MPa) hanya memperlambat, belum menghentikan! Latihan: berapa % beban harus diturunkan agar berhenti? (kunci: 57,3%).</p>
  <h4>Batas Cakupan</h4><p>Membantu manajemen membuat keputusan operasi sementara yang jujur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Subbab 7A dan 6F. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Sinergi Tiga Buku: Kapan Berhenti Mengandalkan Buku 42-43</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan batas disiplin antara inisiasi (S-N/Goodman) dan perambatan (LEFM/Paris).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku tepat dalam seri Kekuatan Material.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 42-43: komponen tanpa retak terukur.</li>
    <li>Buku 44: pencegahan patah getas suhu dingin (DBTT).</li>
    <li>Buku 45: komponen suhu tinggi (creep).</li>
    <li>Buku 46: komponen berretak awal atau berdesain damage tolerance.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sintesis terpadu rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode berdasarkan kondisi fisik awal komponen dan suhu operasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka baja yang sudah terbukti retak 4 mm di temperatur kamar wajib dihitung dengan Buku 46 (K_I dan Paris), bukan Goodman (Buku 43)! Latihan: komponen bejana bertekanan beroperasi pada 450 derajat C di bawah beban statik tinggi dan retak 3 mm terdeteksi. Kombinasi buku apa yang wajib dirujuk? (kunci: Buku 45 untuk evaluasi creep suhu tinggi dan Buku 46 untuk evaluasi retak terdeteksi).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok kesalahan umum.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke Bab 11. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hubungan Mekanika Patahan dengan Kelelahan Buku 42 dan Transisi Getas Buku 44</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh rumpun Kekuatan Material menjadi satu alur kerja desain lengkap.</p>
  <details>
  <summary><h3>A. Menurunkan Kurva S-N dari Integrasi Hukum Paris</h3></summary>
  <p><strong>Catatan:</strong> Bukti teoretis mengapa kemiringan kurva S-N sambungan las (Eurocode 3) bernilai m = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal-usul hubungan N * (Delta_sigma)^m = konstanta.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ambil persamaan N_p Bab 9A dengan a_i tetap dan a_f >> a_i.</li>
    <li>N_p sebanding dengan (Delta_sigma)^(-m).</li>
    <li>Mengapa sambungan las memiliki batas umur lebih sensitif terhadap cacat awal daripada tegangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S-N las: kurva FAT (Detail Category) pada Eurocode 3 EN 1993-1-9 dengan kemiringan m = 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan: konstanta kurva S-N las secara efektif memuat faktor cacat awal a_i^(-0,5)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cacat las awal a_i membesar 4 kali lipat (dari 0,5 mm ke 2 mm), pada m = 3 umur komponen turun menjadi (1/4)^0,5 = 0,5 kali lipat (berkurang 50%!). Latihan: mengapa perbaikan kualitas las (mengecilkan a_i) sangat menaikkan umur lelah? (kunci: langsung menggeser kurva S-N ke kanan).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara ilmiah hubungan Buku 42 dan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran konsep kelelahan. <strong>Sumber:</strong> Paris & Erdogan (1963), A Critical Analysis of Crack Propagation Laws, Journal of Basic Engineering, 85(4), 528-533.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Penurunan K_Ic akibat Suhu Dingin (Buku 44) terhadap a_c</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara angka betapa dahsyatnya efek suhu di bawah DBTT terhadap ukuran retak kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penyusutan a_c ketika K_Ic turun dari rak atas ke rak bawah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada baja struktural, K_Ic dapat turun dari 150 (atas DBTT) ke 30 MPa.m^(1/2) (bawah DBTT).</li>
    <li>Karena a_c sebanding K_Ic^2, penurunan 5x pada K_Ic memangkas a_c menjadi 1/25 kali lipat (hilang 96% toleransi cacat!).</li>
    <li>Hubungan langsung dengan tragedi patah dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penyusutan retak kritis = (K_Ic,dingin / K_Ic,hangat)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a_c pada suhu lingkungan musim dingin terendah (gunakan K_Ic terendah dari korelasi Buku 44 Bab 17!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja memikul sigma = 200 MPa (Y = 1,12). Di suhu hangat (K_Ic = 120), a_c = 91,4 mm (sangat aman!). Saat suhu turun ke bawah DBTT (K_Ic = 30), a_c anjlok menjadi 5,71 mm! Latihan: berapa kali lipat penurunan toleransi cacat tersebut? (kunci: 16 kali lipat lebih kecil!).</p>
  <h4>Batas Cakupan</h4><p>Ini menjelaskan mengapa retak mikro yang diam bertahun-tahun bisa patah mendadak saat malam musim dingin.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara langsung Buku 44 dan Buku 46. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi Siklus Kelelahan + Patah Getas Akhir</h3></summary>
  <p><strong>Catatan:</strong> Skenario kegagalan nyata dua babak: tumbuh perlahan selama bertahun-tahun lalu patah cepat dalam hitungan milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda dua zona (halus beachmarks vs kasar cleavage) pada permukaan patahan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Zona halus bergaris (striations / beachmarks): perambatan Hukum Paris (Buku 46).</li>
    <li>Zona kasar kristalin datar: patah akhir saat a mencapai a_c (K_I = K_Ic).</li>
    <li>Luas zona halus berbanding lurus dengan ketangguhan K_Ic material.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Beachmarks: garis lengkung konsentris makro pada permukaan patah lelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur panjang zona halus dari gambar patahan untuk mengestimasi ukuran retak kritis aktual a_c lalu hitung balik K_Ic atau tegangan puncaknya!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros patah menunjukkan zona halus lelah mencapai kedalaman 12 mm sebelum sisa penampang patah kasar getas. Angka 12 mm tersebut adalah pengukuran fisik langsung dari a_c saat kejadian patah! Latihan: apa makna jika zona halus hanya sedalam 1 mm pada poros 60 mm? (kunci: material sangat rapuh atau tegangan beban sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna untuk investigasi kegagalan forensik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda visual Buku 44 Bab 1C ke Buku 46. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Desain S-N vs Desain Mekanika Patahan pada satu Kasus</h3></summary>
  <p><strong>Catatan:</strong> Contoh paralel pada komponen las dengan cacat terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kapan desain S-N biasa perlu ditingkatkan ke Paris.</p>
  <h4>Poin bahasan</h4><ul>
    <li>S-N hanya menjawab 'berapa siklus hingga retak terlihat'.</li>
    <li>Paris menjawab 'berapa siklus lagi setelah retak terlihat hingga patah'.</li>
    <li>Penggunaan gabungan untuk manajemen aset.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi N_total = N_i + N_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan S-N untuk perancangan baru; gunakan Paris begitu inspeksi menemukan cacat atau pada struktur berisiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bejana tekan baru, tahap desain memakai kurva S-N + Goodman (Buku 42-43). Setelah 15 tahun beroperasi, inspeksi UT menemukan indikasi retak 3 mm -> tim rekayasa langsung berpindah memakai Hukum Paris (Buku 46) untuk menghitung apakah aman menunggu overhaul 2 tahun lagi. Latihan: apakah perlu mengulang seluruh hitungan Goodman? (kunci: tidak, fokus pada K_I dan da/dN).</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis hubungan antar-buku.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke studi kasus penutup Bab 12. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4 & 9, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Peta Urutan Rujukan Seluruh Rumpun (Buku 38 hingga Buku 46)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah sembilan buku dalam rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi sembilan buku secara sistematis dalam praktik desain nyata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>38-41: tegangan statik, konsentrasi Kt, defleksi, dan tekuk kolom.</li>
    <li>42-43: kelelahan S-N, Marin, Goodman, dan Miner.</li>
    <li>44-45: suhu rendah (DBTT/Charpy) dan suhu tinggi (Creep/Larson-Miller).</li>
    <li>46: mekanika patahan LEFM dan Hukum Paris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta induk rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari buku dasar yang sesuai mode kegagalan dominan dan jangan melewatkan cek lintas buku pada batas ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pipa gas luar ruangan berbeban siklik dan berretak memerlukan gabungan cek tekanan statik (Buku 38), kelelahan (Buku 43), ketahanan dingin (Buku 44), dan laju tumbuh retak (Buku 46). Latihan: buku penutup seri ini adalah? (kunci: Buku 46).</p>
  <h4>Batas Cakupan</h4><p>Penghormatan atas struktur penuh rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus Bab 12. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus: Retak Sudut Lubang Baut dan Retak Permukaan Poros</h2></summary>
<p><strong>Catatan:</strong> Dua contoh evaluasi lengkap hulu-ke-hilir dari penemuan retak NDT hingga keputusan jadwal inspeksi atau penggantian.</p>
  <details>
  <summary><h3>A. Kasus 1: Retak Tepi Lubang Baut pada Pelat Tarik Jembatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan faktor Bowie, ukuran kritis a_c, dan integrasi Paris bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa umur pelat berlubang baut yang sudah memiliki retak 1,5 mm.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pelat baja (K_Ic = 75 MPa.m^(1/2), C = 6,9e-12 m/siklus, m = 3,0).</li>
    <li>Beban siklik Delta_sigma = 90 MPa (sigma_max = 135 MPa), R = 0,33.</li>
    <li>Retak tepi lubang awal a_i = 1,5 mm pada lubang R = 10 mm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konservatif Bowie pendek: Y ≈ 3,36 untuk langkah awal, menurun seiring a membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek K_max awal, hitung a_c aman (a_f = 0,5*a_c), lalu integrasikan Paris untuk mendapat N_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada a_i = 1,5 mm (0,0015 m), taksiran konservatif Y = 2,5 (rata-rata di sekitar tepi lubang): K_max = 2,5 * 135 * sqrt(pi*0,0015) = 23,2 MPa.m^(1/2) (< 75, aman!). Jika a tumbuh hingga a_f = 12 mm (rata-rata Y ≈ 1,8), dengan integrasi sederhana (Delta_sigma = 90 MPa, Y_rata = 2,0): N_p = (0,012^-0,5 - 0,0015^-0,5) / [6,9e-12*(-0,5)*(2,0*90*sqrt(pi))^3] = 148.979 siklus! Latihan: mengapa lubang baut wajib diperiksa dengan MPI dibanding visual? (kunci: retak kecil 1,5 mm tertutup cat/washer).</p>
  <h4>Batas Cakupan</h4><p>Untuk presisi tinggi gunakan tabel Bowie penuh sesuai rasio a/R.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4C, 6C, dan 9A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Retak Permukaan Setengah Lingkaran pada Bahu Poros Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keputusan cepat shutdown akibat tingginya putaran poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kalender tersisa pada poros d = 60 mm berputaran 1.200 rpm.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan lentur permukaan bolak-balik penuh (R = -1, sigma_max = 120 MPa, sigma_min = -120 MPa).</li>
    <li>Gunakan Delta_sigma,eff = 120 MPa (bagian tekan menutup retak!).</li>
    <li>Retak awal a_i = 2,0 mm, batas akhir a_f = 12 mm, Y = 0,72.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi poros 1.200 rpm = 72.000 siklus/jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N_p lewat integral tertutup Bab 9A, lalu bagi dengan 72.000 siklus/jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (C = 6,9e-12, m = 3,0, Y = 0,72, Delta_sigma = 120 MPa) dari a_i = 2 mm ke a_f = 12 mm memberi N_p = (0,012^-0,5 - 0,002^-0,5) / [6,9e-12*(-0,5)*(0,72*120*sqrt(pi))^3] = 1.067.922 siklus! Waktu hingga gagal = 14,8 jam (sekitar 0,6 hari!). Latihan: apakah aman menunggu jadwal overhaul 3 bulan lagi? (kunci: TIDAK AMAN, wajib ganti poros segera!).</p>
  <h4>Batas Cakupan</h4><p>Efek lentur berputar penuh pada retak dalam lebih kompleks; analisis ini berfungsi sebagai batas awal cepat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2D, 4D, 9A, dan 10A. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kepekaan Kedua Kasus terhadap Faktor Bentuk Y</h3></summary>
  <p><strong>Catatan:</strong> Mengapa retak lubang baut jauh lebih cepat membesar daripada retak mulus poros pada beban nominal sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio kecepatan tumbuh retak (Y_lubang / Y_poros)^m.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio Y_lubang/Y_poros ≈ 2,5 / 0,72 ≈ 3,47.</li>
    <li>Pada eksponen m = 3, perbandingan laju tumbuh retak mencapai 3,47^3 ≈ 42 kali lipat!</li>
    <li>Pentingnya menjaga kualitas pengerjaan tepi lubang baut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengali geometri Paris = Y^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan Y^m untuk memprioritaskan lokasi inspeksi paling kritis dalam sebuah struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu komponen memiliki retak tepi lubang (Y = 2,5) dan retak permukaan poros (Y = 0,72) pada beban sama, retak lubang tumbuh (2,5/0,72)^3 = 41,9 kali lebih cepat! Latihan: tindakan manufaktur sederhana apa yang menurunkan risiko retak lubang baut? (kunci: reaming halus, deburring tepi lubang, dan cold expansion).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan perlunya inspeksi terfokus pada titik konsentrasi tegangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip Books 39 dan 42. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Hasil Studi Kasus ke Laporan Putusan Teknik</h3></summary>
  <p><strong>Catatan:</strong> Format baku merangkum rekomendasi lanjut operasi, derating, atau stop segera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kesimpulan satu halaman yang jelas untuk manajer pabrik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebutkan ukuran retak terukur (a_i), metode NDT, dan nilai a_c.</li>
    <li>Sebutkan sisa umur dalam siklus dan dalam jam/bulan.</li>
    <li>Nyatakan keputusan eksplisit: Stop / Perbaikan Segera / Pantau tiap X bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keputusan rekayasa berbasis bukti kuantitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan selalu asumsi konservatif (nilai C, m, Y, dan R) agar laporan mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Kasus 2 (poros 1.200 rpm), putusan tertulis jelas: 'STOP OPERASI, sisa umur prediksi ~14,8 jam (~0,6 hari) pada a = 2 mm; ganti poros sebelum retak mencapai 12 mm'. Latihan: mengapa satuan waktu kalender wajib dicantumkan di samping jumlah siklus? (kunci: pengambil keputusan pabrik merencanakan jadwal berdasarkan hari/bulan, bukan siklus).</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan jembatan menuju Bab 13 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memperkuat komunikasi rekayasa praktis. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Pembelajaran Utama dari Kedua Kasus Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga prinsip emas aplikasi LEFM di dunia industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kesalahan tersering saat menghitung kasus nyata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan satuan meter untuk a saat menghitung K_I.</li>
    <li>Periksa satuan C (m/siklus vs mm/siklus).</li>
    <li>Konversi siklus N_p ke jam untuk mesin berputar cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga pemeriksaan anti-error LEFM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ulang ketiganya sebelum mengeluarkan izin operasi peralatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kesalahan konversi mm/siklus ke m/siklus pada Kasus 2 akan menggeser prediksi dari ~14,8 jam menjadi ~0,015 jam (~53 detik) (salah 1.000x!). Latihan: cek tiga parameter wajib sebelum menyetujui angka N_p! (kunci: satuan a, satuan C, dan nilai K_max awal < K_Ic).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok studi kasus inti.</p>
  <h4>Keterkaitan</h4><p>Membuka latihan khusus ukuran retak kritis Bab 13. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Menghitung Ukuran Retak Kritis dari K_IC dan Tegangan Kerja</h2></summary>
<p><strong>Catatan:</strong> Latihan beruntun untuk menguasai perhitungan bolak-balik antara a_c, sigma_c, dan K_Ic di berbagai geometri.</p>
  <details>
  <summary><h3>A. Latihan Geometri Retak Tengah Pelat Lebar (Y = 1,00)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang retak total 2a_c (jangan lupa mengalikan 2!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan setengah panjang a_c dari panjang total 2a_c pada retak tengah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus: a_c = (1/pi)*(K_Ic/sigma)^2.</li>
    <li>Panjang total retak tengah = 2 * a_c.</li>
    <li>Pengecekan batas luluh sigma < Sy.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>2a_c (mm): panjang total retak tengah dari ujung kiri ke ujung kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a_c dalam meter, ubah ke mm, lalu kalikan 2 untuk melaporkan panjang total 2a_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja sangat lebar (K_Ic = 60 MPa.m^(1/2)) memikul tegangan tarik 240 MPa. Nilai a_c = (1/pi)*(60/240)^2 = 19,89 mm. Jadi panjang total retak kritis 2a_c = 39,79 mm! Latihan: hitung 2a_c bila tegangan turun ke 180 MPa (kunci: 70,74 mm).</p>
  <h4>Batas Cakupan</h4><p>Asumsi lebar pelat W >> 2a_c; bila W terbatas gunakan Feddersen Bab 4A.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali rumus Bab 3B. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Geometri Retak Tepi Pelat (Y = 1,12)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa retak tepi 25% lebih kecil batas kritisnya dibanding setengah retak tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung a_c retak tepi dan membandingkannya dengan retak tengah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio a_c,tepi / a_c,tengah = (1,00 / 1,12)^2 = 0,797.</li>
    <li>Artinya retak tepi mencapai kondisi kritis 20% lebih pendek daripada nilai a retak tengah.</li>
    <li>Pentingnya inspeksi tepi bebas balok dan pelat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Y = 1,12 untuk retak tepi sepanjang a_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_c,tepi = (1/pi) * ( K_Ic / (1,12 * sigma) )^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data sama dengan Subbab 13A (K_Ic = 60 MPa.m^(1/2), sigma = 240 MPa). Retak tepi memberi a_c = (1/pi)*(60/(1,12*240))^2 = 15,86 mm (sekitar 20% lebih kecil daripada 19,89 mm!). Latihan: hitung tegangan patah kritis sigma_c jika retak tepi berukuran 10 mm (kunci: 302,2 MPa).</p>
  <h4>Batas Cakupan</h4><p>Jangan mengalikan 2 pada a_c retak tepi karena a sudah mewakili panjang penuh!</p>
  <h4>Keterkaitan</h4><p>Memperkuat pembedaan definisi a di Bab 2B. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Retak Permukaan Semi-Eliptis pada Dinding Bejana Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman kritis a_c dengan faktor bentuk elips Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas kedalaman retak aman pada rasio aspek a/c tertentu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus K_I = 1,12 * sigma * sqrt(pi * a / Q).</li>
    <li>Inversi: a_c = (Q/pi) * (K_Ic / (1,12 * sigma))^2.</li>
    <li>Perbandingan hasil antara retak memanjang (a/c kecil) vs setengah lingkaran (a/c = 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Q = 1 + 1,464*(a/c)^1,65.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Q terlebih dahulu, lalu masukkan ke rumus a_c dan periksa syarat a_c < 0,5*t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak semi-eliptis dengan a/c = 0,25 (memanjang) memiliki Q = 1 + 1,464*(0,25)^1,65 = 1,149. Untuk K_Ic = 65 MPa.m^(1/2) dan sigma = 250 MPa, a_c = (Q/pi)*(65/(1,12*250))^2 = 19,7 mm. Latihan: hitung a_c jika retak berbentuk setengah lingkaran (a/c = 1, Q = 2,464) (kunci: 42,3 mm, jauh lebih aman!).</p>
  <h4>Batas Cakupan</h4><p>Untuk retak dangkal di dinding tipis (a/t > 0,5), koreksi permukaan belakang wajib ditambahkan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Bab 4B. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Mencari Tegangan Kerja Maksimum untuk Retak Terukur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa banyak tekanan operasi harus diturunkan (derating) ketika retak terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sigma_izin baru dengan memasukkan faktor keamanan FS_K.</p>
  <h4>Poin bahasan</h4><ul>
    <li>sigma_c = K_Ic / (Y * sqrt(pi * a)).</li>
    <li>sigma_izin = sigma_c / FS_K.</li>
    <li>Bandingkan terhadap tegangan operasi saat ini.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Derating tekanan: p_baru / p_lama = sigma_izin / sigma_lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membiarkan komponen beroperasi pada sigma >= sigma_c/FS_K walau hanya sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana tekan (K_Ic = 70 MPa.m^(1/2), Y = 1,12) ditemukan memiliki retak tepi sedalam 8 mm (0,008 m). Maka sigma_c = 70 / (1,12*sqrt(pi*0,008)) = 394,2 MPa. Dengan target FS_K = 1,5, tegangan kerja maksimum = 262,8 MPa. Latihan: jika tekanan operasi awal menghasilkan sigma = 280 MPa, berapa % tekanan harus diturunkan? (kunci: sekitar 6,1%).</p>
  <h4>Batas Cakupan</h4><p>Pastikan retak tidak tumbuh lebih lanjut selama periode derating.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan manajemen operasi mesin tua Bab 21. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Seleksi Material: Berapa K_Ic Minimum untuk Menahan Retak 5 mm?</h3></summary>
  <p><strong>Catatan:</strong> Arah balik spesifikasi pengadaan material berdasarkan batas deteksi NDT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai K_Ic minimum yang harus dicantumkan dalam spesifikasi pembelian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>K_Ic,min = FS_K * Y * sigma_kerja * sqrt(pi * a_NDT).</li>
    <li>Memilih grade material yang memenuhi K_Ic,min pada suhu operasi terendah.</li>
    <li>Mengecek ulang biaya vs ketersediaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_NDT (m): batas deteksi terbesar alat inspeksi (a_90/95).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor keamanan FS_K = 1,5 hingga 2,0 saat menetapkan K_Ic minimum spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dirancang pada sigma_kerja = 320 MPa dengan batas deteksi MPI a_NDT = 5 mm (0,005 m, Y = 1,12) dan target FS_K = 1,6. Dibutuhkan K_Ic,min = 1,6 * 1,12 * 320 * sqrt(pi*0,005) = 71,9 MPa.m^(1/2). Latihan: berapa K_Ic,min jika batas deteksi diperketat menjadi 2 mm? (kunci: 45,5 MPa.m^(1/2)).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan nilai ekonomis investasi inspeksi NDT yang lebih peka.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok latihan retak kritis. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tegangan Sisa Las sebagai Penggerak Retak Sekilas</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana tegangan sisa tarik las setinggi kuat luluh ditambahkan ke K_I melalui superposisi.</p>
  <details>
  <summary><h3>A. Superposisi K_I,total = K_I,beban + K_I,residual</h3></summary>
  <p><strong>Catatan:</strong> Mengapa retak pada sambungan las bisa tumbuh meski beban luarnya kecil atau bersifat tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan kontribusi tegangan sisa las ke analisis K_I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan sisa tarik as-welded mencapai 0,5 hingga 1,0 kali kuat luluh Sy.</li>
    <li>Bahkan siklus tekan luar berubah menjadi tarik efektif (R tinggi!) di sekitar las.</li>
    <li>Dampaknya pada penurunan ambang Delta_K_th.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_res (MPa.m^(1/2)): faktor intensitas tegangan akibat tegangan sisa las.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konservatif (BS 7910/API 579), anggap sigma_res = Sy pada sambungan las tanpa PWHT dan tambahkan ke beban primer saat menghitung K_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan las tanpa PWHT (Sy = 350 MPa) memiliki retak tepi a = 3 mm (0,003 m). Bila beban primer memberi K_I,p = 20 MPa.m^(1/2) dan tegangan sisa lokal memberi K_I,res = 32 MPa.m^(1/2), maka K_I,total = 52 MPa.m^(1/2) (> 2,5x beban primer saja!). Latihan: apakah tegangan sisa memengaruhi Delta_K secara langsung atau memengaruhi K_max/R? (kunci: memengaruhi K_max dan menaikkan rasio R menjadi sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan profil tegangan sisa 3D penuh mengikuti API 579-1 Annex 9D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali bahasan tegangan sisa las Buku 44 Bab 15C. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Efek PWHT dalam Memangkas K_I,residual</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perlakuan panas pasca-las meningkatkan ukuran retak kritis sambungan secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan sisa K_I sebelum dan sesudah PWHT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>PWHT menurunkan tegangan sisa tarik dari ~100% Sy menjadi sekitar 15% hingga 30% Sy.</li>
    <li>Kenaikan langsung margin keamanan terhadap patah cepat.</li>
    <li>Bonus pengurangan suhu MDMT pada kode ASME (Buku 44 Bab 12B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor reduksi tegangan sisa PWHT (umumnya tersisa 0,15 - 0,30 Sy).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah PWHT yang memenuhi syarat kode, ganti K_I,res menjadi sekitar 0,20 hingga 0,30 nilai kondisi as-welded.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika K_I,res awal adalah 32 MPa.m^(1/2), setelah PWHT turun menjadi sekitar 0,25*32 = 8,0 MPa.m^(1/2). Maka K_I,total turun dari 52 menjadi hanya 28 MPa.m^(1/2)! Latihan: bagaimana dampaknya terhadap faktor keamanan patah bila K_Ic = 75 MPa.m^(1/2)? (kunci: naik dari 1,44 menjadi 2,68!).</p>
  <h4>Batas Cakupan</h4><p>Pastikan prosedur suhu/waktu PWHT tercatat rapi pada laporan fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Buku 44 Bab 12B. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Retak Lelah Las Tetap Tumbuh di Bawah Beban Tekan Nominal</h3></summary>
  <p><strong>Catatan:</strong> Paradoks mekanika yang sering membingungkan insinyur baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa superposisi sigma_res tarik membuat siklus total tetap positif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jika sigma_res = +300 MPa dan beban luar berayun 0 hingga -150 MPa, tegangan aktualnya adalah +300 hingga +150 MPa!</li>
    <li>Siklus total tetap tarik penuh sehingga retak tetap terbuka dan tumbuh.</li>
    <li>Ini alasan mengapa BS 7910 mengabaikan reduksi beban tekan pada las as-welded.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang efektif las as-welded: selalu gunakan Delta_sigma penuh meski sebagian berupa tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada struktur las tanpa PWHT, jangan memangkas bagian tekan Delta_sigma saat menghitung Delta_K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus nominal luar -100 MPa hingga +50 MPa (rentang 150 MPa). Dengan tegangan sisa tarik +300 MPa, tegangan lokal sesungguhnya adalah +200 hingga +350 MPa (R = 0,57, tarik penuh!). Jadi Delta_sigma,eff = 150 MPa penuh! Latihan: mengapa prinsip 'tekan menutup retak' (Bab 2D) batal pada contoh ini? (kunci: tegangan sisa tarik menahan permukaan retak tetap terbuka).</p>
  <h4>Batas Cakupan</h4><p>Catatan penting untuk evaluasi komponen bertegangan bolak-balik las.</p>
  <h4>Keterkaitan</h4><p>Memperkaya ketepatan penerapan Subbab 2D. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan Sisa Tekan Sengaja (Cold Expansion / Shot Peening)</h3></summary>
  <p><strong>Catatan:</strong> Sisi positif: tegangan sisa tekan buatan memperlambat laju tumbuh retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa cold expansion lubang baut sangat ampuh di industri pesawat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penekanan mandrel melalui lubang baut menciptakan zona tegangan sisa tekan di tepi lubang.</li>
    <li>Menurunkan K_max efektif dan menurunkan rasio R lokal.</li>
    <li>Umur perambatan retak bisa meningkat 3 hingga 5 kali lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cold expansion: proses pembesaran dingin lubang baut sebesar 2-4% untuk menanam tegangan sisa tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip yang sama dengan shot peening pada pegas/poros (Buku 43 Bab 8C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tegangan sisa tekan mengurangi Delta_K efektif sebesar 25%, maka pada Hukum Paris (m = 3), laju da/dN turun menjadi 0,75^3 = 0,42 kali semula (umur naik 2,37 kali lipat!). Latihan: mengapa tegangan sisa tekan sangat efektif menghambat retak dangkal? (kunci: menjaga permukaan retak tetap tertutup/crack closure).</p>
  <h4>Batas Cakupan</h4><p>Efek tegangan sisa dapat berkurang bila terkena beban tarik ekstrem yang melampaui batas luluh.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterkaitan dengan Buku 43 Bab 8C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktis Memperlakukan Tegangan Sisa dalam Perhitungan</h3></summary>
  <p><strong>Catatan:</strong> Dua aturan sederhana saat data pengukuran tegangan sisa tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengambil asumsi konservatif yang diterima kode internasional.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Las as-welded: asumsikan sigma_res = Sy, gunakan Delta_sigma penuh dan Delta_K_th pada R tinggi.</li>
    <li>Las sudah PWHT: asumsikan sigma_res ≈ 0,2-0,3 Sy.</li>
    <li>Komponen ditempa/machined tanpa las: sigma_res umumnya diabaikan kecuali ada proses dingin berat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pedoman praktis API 579 / BS 7910.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu dokumentasikan asumsi status tegangan sisa (as-welded vs PWHT) dalam laporan perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jembatan baja las tanpa PWHT, tim rekayasa wajib memilih kurva laju Paris batas atas R tinggi dan mengabaikan pemotongan siklus tekan. Latihan: kapan asumsi sigma_res = 0 sah digunakan? (kunci: hanya pada komponen mulus yang bebas las dan bebas pengerjaan dingin berat).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab tegangan sisa dan masuk ke jadwal inspeksi Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan Bab 15. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keputusan Inspeksi Berkala berdasarkan Laju Tumbuh Retak Terhitung</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan kurva a-N menjadi jadwal inspeksi hemat biaya yang tetap menjamin keselamatan mutlak.</p>
  <details>
  <summary><h3>A. Menetapkan Interval Inspeksi Pertama dan Ulang dari Kurva a vs N</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alat NDT berkesempatan menemukan retak minimal dua kali sebelum mencapai a_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung interval inspeksi aman I_insp dari N_p(a_NDT -> a_c).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Asumsikan retak sebesar a_NDT lolos saat inspeksi ke-0.</li>
    <li>Hitung sisa umur N_p dari a_NDT hingga a_c (atau a_f).</li>
    <li>Bagi N_p dengan faktor keamanan 2 hingga 3 agar ada minimal 2 peluang deteksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_insp (siklus atau tahun): selang waktu antar inspeksi tak merusak terjadwal.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_insp = N_p(a_NDT -> a_c) / FS_insp (umumnya FS_insp = 2 untuk struktur redundan, 3-4 untuk struktur non-redundan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pelat memiliki a_NDT = 2 mm dan a_c = 18 mm. Integrasi Paris memberi N_p = 450.000 siklus (~9 tahun pada 50.000 siklus/tahun). Untuk struktur non-redundan (FS_insp = 3), interval inspeksi adalah 9 / 3 = 3 tahun! Latihan: mengapa minimal 2 peluang deteksi diinginkan? (kunci: agar jika retak terlewat pada inspeksi pertama, ia tetap tertangkap sebelum patah).</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan: optimasi biaya RCM penuh berada di rumpun Manajemen Perawatan dan RCM.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8A dan Bab 9E. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Biaya: Meningkatkan Kepekaan NDT vs Memperpanjang Interval</h3></summary>
  <p><strong>Catatan:</strong> Bukti numerik bahwa investasi alat NDT lebih tajam memangkas frekuensi inspeksi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua strategi inspeksi berbeda (a_NDT = 4 mm vs a_NDT = 1 mm).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada m = 3, memperkecil a_NDT 4x lipat menaikkan N_p sangat besar!</li>
    <li>Menghitung selisih tahun antar shutdown pabrik.</li>
    <li>Kaitan langsung dengan efisiensi biaya operasional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan interval inspeksi = rasio N_p(a_kecil) / N_p(a_besar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai N_p untuk dua kandidat metode NDT (misal visual 4 mm vs MPI/EC 1 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk a_c = 20 mm (m = 3), menurunkan a_NDT dari 4 mm ke 1 mm mengubah pembilang integral dari (20^-0,5 - 4^-0,5 = -0,276) menjadi (20^-0,5 - 1^-0,5 = -0,776). Umur deteksi melonjak 2,81 kali lipat (interval inspeksi bisa diperpanjang hampir 3x!). Latihan: metode NDT mana yang cocok untuk memperkecil a_NDT retak permukaan? (kunci: MPI/DPI atau Eddy Current).</p>
  <h4>Batas Cakupan</h4><p>Pastikan metode yang lebih peka tetap realistis secara akses fisik di lapangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Subbab 8B. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Perpendekan Interval saat Retak Nyata Sudah Terdeteksi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah jadwal tetap menjadi jadwal adaptif begitu retak mulai terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ulang interval inspeksi kedua setelah retak memanjang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Saat retak terukur a_1 > a_NDT, hitung ulang N_p baru dari a_1 ke a_c.</li>
    <li>Karena kurva a-N makin curam, interval berikutnya pasti lebih pendek.</li>
    <li>Penetapan batas ambang aksi (repair threshold).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Interval adaptif: jadwal inspeksi yang terus dipersempit seiring pertumbuhan retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_insp,baru = N_p(a_1 -> a_c) / FS_insp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak awalnya dipantau tiap 3 tahun. Pada tahun ke-6 ditemukan retak tumbuh menjadi 8 mm (a_c = 18 mm, sisa umur tinggal 120.000 siklus = 2,4 tahun). Maka interval berikutnya harus dipersingkat menjadi 2,4 / 2 = 1,2 tahun (atau segera diperbaiki!). Latihan: mengapa berbahaya mempertahankan interval tetap 3 tahun pada kasus tersebut? (kunci: komponen akan patah sebelum inspeksi berikutnya tiba).</p>
  <h4>Batas Cakupan</h4><p>Sangat relevan pada program inspeksi pesawat dan jembatan tua.</p>
  <h4>Keterkaitan</h4><p>Menegaskan percepatan kurva a-N Bab 9D. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Memasukkan Variabilitas Statistik (Monte Carlo / Batas 95%) secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Pengantar mengapa kode modern memakai konstanta C batas atas (mean + 2 SD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perhitungan rata-rata (50%) dari batas atas konservatif (97,7%).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nilai C Paris pada BS 7910 diberikan versi rata-rata dan versi mean + 2 SD.</li>
    <li>Selisih antara keduanya dapat menggeser jadwal inspeksi 2x lipat.</li>
    <li>Memakai data batas atas untuk struktur keselamatan publik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mean + 2 SD: batas yang melingkupi ~97,7% populasi data uji laju tumbuh retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk desain aman tanpa analisis probabilistik penuh, gunakan kurva Paris mean + 2 SD dari standar BS 7910.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kurva mean memberi interval 6 tahun namun kurva mean + 2 SD memberi 3,2 tahun, perancang konservatif menetapkan jadwal inspeksi setiap 3 tahun. Latihan: mengapa memakai nilai rata-rata C tanpa faktor keamanan berbahaya? (kunci: sekitar separuh komponen nyata bisa tumbuh lebih cepat dari prediksi!).</p>
  <h4>Batas Cakupan</h4><p>Analisis keandalan probabilistik penuh berada di luar cakupan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep sebaran data di seluruh rumpun. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan terhadap Manajemen Perawatan dan RCM</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan di mana peran mekanika patahan selesai dan peran RCM dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kolaborasi antara insinyur mekanika patahan dan tim perawatan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 46 menyediakan batas fisik (a_c, N_p, dan interval maksimum aman I_insp).</li>
    <li>Rumpun RCM mengelola biaya downtime, ketersediaan suku cadang, dan penjadwalan kru.</li>
    <li>Sinergi dua disiplin menjaga keselamatan sekaligus efisiensi pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta batas antar-rumpun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Serahkan angka interval maksimum aman (I_insp) ke tim perencanaan perawatan; tim perawatan tidak boleh memperpanjangnya tanpa persetujuan ulang teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: analisis Buku 46 menetapkan interval maksimum 24 bulan. Tim RCM boleh menjadwalkannya lebih cepat (misal 18 bulan agar serempak dengan turnaround tahunan), tetapi dilarang menggesernya ke 36 bulan tanpa kajian ulang. Latihan: siapa yang berwenang menetapkan batas fisik a_c? (kunci: insinyur struktur/mekanika patahan).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas tegas sesuai Batas Cakupan awal buku.</p>
  <h4>Keterkaitan</h4><p>Menuju pembahasan material ketangguhan rendah Bab 16. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Material dengan Ketangguhan Rendah dan Batas Retak yang Sangat Kecil</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan tantangan ekstrem ketika merancang dengan baja ultra-kuat tinggi, keramik, atau paduan getas.</p>
  <details>
  <summary><h3>A. Paradoks Baja Ultra-Kuat Tinggi (K_Ic Rendah pada Sy > 1.400 MPa)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menaikkan kekuatan tarik terlalu jauh justru membuat komponen jauh lebih rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung betapa kecilnya ukuran retak kritis pada baja perkakas/maraging.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada baja Sy = 1.800 MPa, K_Ic sering turun di bawah 30-45 MPa.m^(1/2).</li>
    <li>Pada tegangan kerja tinggi 900 MPa, a_c turun di bawah 0,5 mm!</li>
    <li>Tidak terdeteksi oleh inspeksi visual dan sangat mudah lolos NDT kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks kerapuhan: kebalikan dari (K_Ic/Sy)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a_c dan bandingkan terhadap a_NDT; jika a_c <= a_NDT, komponen TIDAK LAYAK pakai damage tolerance!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja ultra-kuat (Sy = 1.800 MPa, K_Ic = 35 MPa.m^(1/2)) dioperasikan pada 900 MPa dengan retak tepi (Y = 1,12). Ukuran kritis a_c = (1/pi)*(35/(1,12*900))^2 = 0,38 mm (hanya 0,38 mm, seukuran goresan tipis!). Latihan: bandingkan dengan batas deteksi UT biasa 2,0 mm (kunci: komponen akan meledak jauh sebelum UT bisa mendeteksinya!).</p>
  <h4>Batas Cakupan</h4><p>Ini alasan mengapa banyak baja kekuatan super-tinggi dibatasi hanya untuk komponen berbeban terukur ketat.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan kembali Subbab 3F. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Keramik Teknis (Alumina, Silikon Karbida) dan Cacat Mikro Bawaan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tegangan patah keramik dari pori mikro 20 mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan patah teoritis komponen keramik menggunakan LEFM.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nilai K_Ic alumina ≈ 3-4 MPa.m^(1/2), kaca silika ≈ 0,7 MPa.m^(1/2).</li>
    <li>Cacat pori pemrosesan sebesar 20-50 mikrometer sudah menentukan kekuatan akhir!</li>
    <li>Alasan keramik dihindarkan dari tegangan tarik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cacat intrinsik keramik: pori mikro atau goresan pemesinan di permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_c = K_Ic / (Y * sqrt(pi * a_mikro)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keramik alumina (K_Ic = 3,5 MPa.m^(1/2), Y = 1,12) memiliki pori tepi mikro a = 0,03 mm (3e-5 m). Tegangan patah kritisnya adalah 3,5 / (1,12*sqrt(pi*3e-5)) = 322 MPa. Jika ada goresan 0,3 mm (10x lebih besar), kekuatannya anjlok ke 102 MPa! Latihan: mengapa keramik dipoles sangat halus sebelum dipakai? (kunci: mengecilkan ukuran cacat permukaan a).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan kembali bahasan material getas Buku 44 Bab 18B.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta spektrum ketangguhan material. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Strategi Mendesain dengan Material Berketangguhan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Cara insinyur tetap memanfaatkan material keras tanpa bencana patah getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi strategi beban, finishing, dan uji bukti.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(1) Jaga seluruh beban dalam kondisi tekan (kompresi menutup retak).</li>
    <li>(2) Lakukan poles/gerinda super halus dan hindari sudut tajam.</li>
    <li>(3) Lakukan proof test 100% unit (umum pada komponen keramik/turbomachinery).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Desain komposit atau pelapis: memisahkan fungsi keras (permukaan luar) dari fungsi tangguh (inti dalam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan minimal dua dari tiga strategi di atas untuk setiap bagian struktural dengan K_Ic < 20 MPa.m^(1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pisau potong karbida (K_Ic rendah) dibuat dengan desain inti baja tangguh di bagian pemegang dan ujung karbida tipis di sisi potong yang menerima beban tekan terkendali. Latihan: mengapa 100% unit keramik kritis menjalani proof test? (kunci: menyaring unit yang kebetulan memiliki pori internal terlalu besar).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan probabilistik Weibull rinci berada di buku Material.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi praktis rekayasa. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Laju Tumbuh Retak pada Material Getas (Eksponen m Besar)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa material ber-K_Ic rendah memiliki sedikit peringatan sebelum patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kemiringan m = 3 (baja ulet) vs m = 10+ (keramik/baja sangat rapuh).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada m sangat besar, daerah Wilayah II sangat sempit.</li>
    <li>Hampir tak ada jarak antara mulai merambat (Delta_K_th) dan patah cepat (K_Ic).</li>
    <li>Jendela inspeksi menjadi nyaris nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva da/dN sangat curam pada material rapuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memakai strategi damage tolerance berbasis inspeksi berkala untuk material dengan m > 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja rapuh dengan Delta_K_th = 4 dan K_Ic = 12 MPa.m^(1/2), seluruh proses hidup-hingga-patah terjadi dalam rentang sempit 4 ke 12, sangat sulit dideteksi di tengah operasi. Latihan: strategi desain mana yang lebih cocok bagi material seperti ini? (kunci: safe-life dengan beban jauh di bawah ambang atau proof test).</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis material rapuh.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke teknik inspeksi DPI/MPI Bab 17. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Acuan Rentang K_Ic Cepat untuk Seleksi Awal</h3></summary>
  <p><strong>Catatan:</strong> Angka tipikal K_Ic lintas keluarga material teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir secara cepat apakah sebuah angka K_Ic di laporan masuk akal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kaca / Keramik: 0,7 - 5 MPa.m^(1/2).</li>
    <li>Paduan Al 7075-T6: ~24; Ti-6Al-4V: ~45-75 MPa.m^(1/2).</li>
    <li>Baja karbon/paduan ulet: ~50-150+ MPa.m^(1/2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Orde besaran sifat K_Ic standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengecekan kewajaran angka sebelum menjalankan kalkulasi a_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah datasheet menulis baja karbon lunak memiliki K_Ic = 2,5 MPa.m^(1/2), angka itu hampir pasti salah satuan atau salah ketik! Latihan: material mana di atas yang paling tinggi toleransi retaknya? (kunci: baja karbon/paduan ulet).</p>
  <h4>Batas Cakupan</h4><p>Selalu gunakan data uji resmi bersertifikat untuk desain akhir.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 17. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemeriksaan Retak dengan Dye Penetrant dan Partikel Magnetik Sekilas Lapangan</h2></summary>
<p><strong>Catatan:</strong> Ringkasan operasional dua metode NDT paling populer di bengkel untuk menemukan retak permukaan a_i.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Dye Penetrant Inspection (DPI/PT) untuk Semua Logam</h3></summary>
  <p><strong>Catatan:</strong> Cara cairan penetrasi masuk ke celah retak permukaan via efek kapiler. Standar uji: ASME BPVC Section V Article 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan DPI wajib dipilih (material non-feromagnetik).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Langkah baku: bersihkan -> aplikasikan penetrant -> diamkan (dwell time) -> bersihkan sisa -> semprot developer -> inspeksi.</li>
    <li>Cocok untuk baja tahan karat austenitik, aluminium, titanium, dan keramik.</li>
    <li>Hanya mendeteksi cacat yang membuka ke permukaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>DPI/PT: Dye Penetrant Testing (ASME Section V Article 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan permukaan bebas cat, minyak, dan kerak karena penghalang akan menutup celah kapiler retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan retak permukaan pada pipa baja tahan karat 304L tidak bisa memakai magnet (MPI) karena sifatnya non-feromagnetik, sehingga pilihan utamanya adalah DPI/PT! Latihan: berapa batas ukuran cacat minimum yang realistis diandalkan oleh DPI? (kunci: sekitar 0,5 hingga 1,5 mm panjang permukaan).</p>
  <h4>Batas Cakupan</h4><p>DPI tidak dapat mendeteksi cacat internal di bawah permukaan maupun mengukur kedalaman retak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan NDT Bab 8B. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Magnetic Particle Inspection (MPI/MT) untuk Baja Feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan medan magnet dan kebocoran fluks (flux leakage) untuk menangkap retak permukaan & dekat permukaan. Standar uji: ASME BPVC Section V Article 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan MPI dibanding DPI pada poros dan rangka baja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kebocoran fluks magnet menarik serbuk besi halus membentuk garis indikasi tajam.</li>
    <li>Paling peka terhadap retak yang tegak lurus arah garis gaya magnet.</li>
    <li>Wajib dilakukan dalam dua arah tegak lurus (yoke diputar 90 derajat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MPI/MT: Magnetic Particle Testing (ASME Section V Article 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pencahayaan UV (fluorescent MPI) untuk meningkatkan kepekaan deteksi retak rambut pada komponen kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak lelah pada bahu poros baja sangat ideal diperiksa menggunakan MPI karena bisa menembus lapisan cat tipis dan lebih cepat daripada DPI. Latihan: mengapa yoke magnet wajib diputar 90 derajat saat inspeksi? (kunci: agar retak yang sejajar arah medan pertama tetap terdeteksi pada arah kedua).</p>
  <h4>Batas Cakupan</h4><p>Hanya berfungsi pada material feromagnetik (baja karbon/paduan, bukan aluminium atau austenitik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Kasus 2 poros Bab 12B. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Kedalaman Retak yang Ditemukan (ACFM / Eddy Current / PAUT)</h3></summary>
  <p><strong>Catatan:</strong> Menjawab keterbatasan utama DPI dan MPI: keduanya hanya menunjukkan panjang 2c, bukan kedalaman a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih alat lanjutan untuk mengukur kedalaman a sebelum menghitung K_I.</p>
  <h4>Poin bahasan</h4><ul>
    <li>DPI/MPI memberi indikasi panjang permukaan 2c.</li>
    <li>Untuk analisis semi-eliptis (Bab 4B) dibutuhkan kedalaman a.</li>
    <li>Metode pengukur kedalaman: Eddy Current, ACPD/ACFM, atau PAUT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ACFM: Alternating Current Field Measurement (mampu mengukur panjang dan kedalaman retak permukaan sekaligus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila kedalaman a tak dapat diukur, gunakan asumsi konservatif retak setengah lingkaran (a = c) atau retak panjang menerus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MPI menemukan retak sepanjang 2c = 12 mm di pelat baja. Bila alat ukur kedalaman tak tersedia, asumsi awal konservatif adalah a = c = 6 mm (atau lebih berat: retak tepi menerus!). Latihan: apakah asumsi a = c lebih aman daripada menganggap a = 1 mm? (kunci: ya, jauh lebih aman/konservatif).</p>
  <h4>Batas Cakupan</h4><p>Kualifikasi teknisi NDT mengikuti standar ISO 9712 atau ASNT SNT-TC-1A.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input akurat untuk evaluasi Bab 4B. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Pembersihan Permukaan Pra-NDT dan Risiko Menutup Retak dengan Gerinda</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan lapangan yang menghilangkan bukti retak sebelum inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan persiapan permukaan di bengkel.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan sikat kawat halus atau pembersih kimia, bukan gerinda kasar/shot blast.</li>
    <li>Shot blast dapat memukul-rapat bibir retak sehingga penetrant gagal masuk.</li>
    <li>Pendokumentasian foto skala sebelum perbaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Smearing: penutupan mekanis bibir retak mikro akibat penggerindaan/pengeblasan kasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang proses shot peening atau penggerindaan berat tepat sebelum inspeksi DPI/MPI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen aluminium di-sandblast sebelum DPI sehingga bibir retak 2 mm tertutup debu dan deformasi tipis, menyebabkan inspeksi keliru menyatakan 'bebas retak'. Latihan: bagaimana cara terbaik membersihkan cat sebelum MPI/DPI? (kunci: pengelupas cat kimia atau pengikisan hati-hati).</p>
  <h4>Batas Cakupan</h4><p>Menjamin kualitas input a_i Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman lapangan. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Indikasi NDT dalam Formulir Peta Retak</h3></summary>
  <p><strong>Catatan:</strong> Format dokumentasi agar insinyur mekanika patahan bisa langsung mengolahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan informasi minimum yang wajib ada pada laporan NDT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lokasi tepat (koordinat dari garis referensi/datum).</li>
    <li>Orientasi retak terhadap arah tegangan utama.</li>
    <li>Panjang 2c, kedalaman a (bila ada), serta foto ber-penggaris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta retak (flaw map): catatan visual terukur posisi seluruh indikasi NDT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan datum permanen (misal sambungan las atau tepi flens) agar pengukuran ulang tahun berikutnya dapat dibandingkan secara tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan baik menulis 'Indikasi linear 2c = 9 mm, berjarak 45 mm dari las melingkar W-02, orientasi melintang sumbu pipa (tegak lurus tegangan aksial), metode MT fluorescent'. Latihan: mengapa orientasi retak terhadap tegangan utama wajib dicatat? (kunci: hanya komponen tegangan tegak lurus retak yang membuka Mode I).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab NDT lapangan.</p>
  <h4>Keterkaitan</h4><p>Menuju faktor keamanan parsial Bab 18. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Faktor Keamanan Parsial pada Ukuran Retak dan Ketangguhan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mengapa kode modern (API 579, BS 7910) memakai faktor keamanan terpisah untuk a, sigma, dan K_Ic.</p>
  <details>
  <summary><h3>A. Mengapa Satu Faktor Tunggal FS_K Tidak Selalu Cukup</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan dampak ketidakpastian tegangan, ukuran retak, dan ketangguhan material. Standar acuan: API 579-1 / BS 7910.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep faktor keamanan parsial gamma_a, gamma_sigma, dan gamma_K.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ketidakpastian terbesar pada retak datang dari galat ukuran NDT (gamma_a).</li>
    <li>Ketidakpastian material datang dari sebaran uji (gamma_K).</li>
    <li>Ketidakpastian beban operasi datang dari lonjakan tekanan (gamma_sigma).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>gamma_sigma, gamma_a, gamma_K (>= 1,0): faktor keamanan parsial masing-masing variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi desain aman memakai: gamma_K * [ Y * (gamma_sigma * sigma) * sqrt(pi * gamma_a * a) ] <= K_Ic.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gamma_sigma = 1,2, gamma_a = 1,3, dan gamma_K = 1,15, maka efek pengali total terhadap rasio K_I/K_Ic adalah 1,2 * 1,15 * sqrt(1,3) = 1,57! Latihan: variabel mana yang biasanya diberi faktor parsial paling tinggi pada inspeksi lapangan sulit? (kunci: ukuran retak a akibat ketidakpastian NDT).</p>
  <h4>Batas Cakupan</h4><p>Nilai angka resmi faktor parsial diambil dari BS 7910 / API 579 sesuai kelas konsekuensi kegagalan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pendekatan faktor keamanan tunggal Bab 3A. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Tingkat Konsekuensi Kegagalan (Rendah, Sedang, Tinggi/Katastropik)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan besaran faktor keamanan terhadap dampak keselamatan manusia dan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan tingkat risiko komponen sederhana.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsekuensi rendah (mudah diperbaiki, tanpa bahaya jiwa): faktor moderat.</li>
    <li>Konsekuensi tinggi (bejana tekan, jembatan utama, pesawat): faktor besar.</li>
    <li>Redundansi jalur beban menurunkan tingkat kekritisan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Redundansi struktural: adanya jalur beban cadangan bila satu anggota gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkatkan faktor keamanan parsial dan pendekkan interval inspeksi untuk struktur non-redundan berisiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu tali baja utama pengangkat tunggal (non-redundan, risiko tinggi) memerlukan margin keamanan jauh lebih besar daripada satu baut dari 24 baut flens melingkar. Latihan: apakah jembatan ber-kabel banyak termasuk redundan? (kunci: ya, dibanding rangka tunggal statis tentu).</p>
  <h4>Batas Cakupan</h4><p>Analisis risiko penuh mengikuti kerangka ISO 31000 / API 581.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keselamatan struktur. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Uji Sensitivitas Cepat: Mana yang Lebih Berbahaya, +20% Beban atau +20% a?</h3></summary>
  <p><strong>Catatan:</strong> Bukti aljabar dari bentuk K_I = Y * sigma * sqrt(pi * a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa kesalahan 20% pada tegangan lebih besar dampaknya daripada 20% pada panjang retak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>+20% sigma menaikkan K_I sebesar +20% (linear).</li>
    <li>+20% a hanya menaikkan K_I sebesar sqrt(1,2) - 1 = +9,5%.</li>
    <li>Namun kesalahan NDT sering jauh lebih besar (misal 100% dari 2 mm ke 4 mm -> +41% K_I!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas lokal K_I: linear terhadap sigma, pangkat 0,5 terhadap a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dua skenario terburuk: (1) lonjakan beban +25% dan (2) salah ukur retak +100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk K_I awal = 30 MPa.m^(1/2), kenaikan beban +20% menaikkan K_I ke 36,0 MPa.m^(1/2), sedangkan kenaikan panjang retak +20% hanya menaikkan K_I ke 32,9 MPa.m^(1/2). Latihan: berapa K_I jika alat NDT meleset 2x lipat (a menjadi 2a)? (kunci: 42,4 MPa.m^(1/2), naik 41,4%!).</p>
  <h4>Batas Cakupan</h4><p>Alat bantu prioritas saat mengendalikan kualitas data input.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Bab 8A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Ketidakpastian Nilai K_Ic terhadap Keputusan Go/No-Go</h3></summary>
  <p><strong>Catatan:</strong> Strategi saat K_Ic hanya tersedia dari korelasi empiris Charpy (Buku 44 Bab 17).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan penalti keamanan ekstra bila K_Ic bukan hasil uji langsung E399.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Data uji langsung ASTM E399: gamma_K standar.</li>
    <li>Data korelasi Charpy (Barsom-Rolfe): pita error +-25%, wajib naikkan gamma_K!</li>
    <li>Prioritaskan uji aktual bila keputusan berada di perbatasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penalti ketidakpastian korelasi empiris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila K_Ic berasal dari korelasi CVN dan rasio K_I/K_Ic > 0,65, wajib rekomendasikan uji CTOD/K_Ic langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: korelasi CVN memberi K_Ic ≈ 60 MPa.m^(1/2) (rentang bawah ~45 MPa.m^(1/2)) sementara K_I kerja = 42 MPa.m^(1/2). Margin terlalu tipis terhadap ketidakpastian korelasi sehingga keputusan aman adalah uji ulang atau perbaikan! Latihan: mengapa korelasi CVN tetap dipakai pada tahap skrining? (kunci: cepat, murah, dan data MTC tersedia).</p>
  <h4>Batas Cakupan</h4><p>Menjaga keterkaitan kuat dengan Buku 44 Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas estimasi. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Dokumentasi Asumsi Margin Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Kewajiban transparansi agar pemeriksa berikutnya memahami tingkat konservatisme laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis paragraf asumsi keamanan singkat namun lengkap.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebutkan sumber data K_Ic dan C/m.</li>
    <li>Sebutkan nilai gamma yang dipilih beserta dasarnya.</li>
    <li>Hindari menyembunyikan faktor keamanan ganda yang tak jelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Transparansi margin desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai asli (nominal) dan nilai terfaktor secara terpisah dalam tabel perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan bersih menulis 'K_Ic nominal = 70 MPa.m^(1/2), gamma_K = 1,2 -> K_izin = 58,3 MPa.m^(1/2); K_I terhitung = 41,2 MPa.m^(1/2) -> LULUS'. Latihan: mengapa mencampur faktor keamanan diam-diam tanpa catatan buruk bagi audit? (kunci: memicu kebingungan apakah nilai akhir sudah terfaktor atau masih mentah).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab faktor keamanan parsial.</p>
  <h4>Keterkaitan</h4><p>Menuju bahasan retak lingkungan korosif Bab 19. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Retak pada Lingkungan Korosif dan Pertumbuhan Terbantu Lingkungan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mengapa air laut, H2S, atau uap asam bisa memangkas Delta_K_th dan mempercepat laju Paris berkali-kali lipat.</p>
  <details>
  <summary><h3>A. Ambang Retak Korosi Tegangan K_Iscc</h3></summary>
  <p><strong>Catatan:</strong> Retak dapat tumbuh meski beban statik murni tanpa siklus jika berada di lingkungan agresif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan K_Ic (patah cepat udara) dari K_Iscc (ambang tumbuh lambat lingkungan korosif).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada beban konstan di air laut/H2S, retak tumbuh bila K_I > K_Iscc.</li>
    <li>Nilai K_Iscc baja kuat tinggi bisa kurang dari 25% dari K_Ic!</li>
    <li>Laju pertumbuhan da/dt bersifat bergantung waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_Iscc (MPa.m^(1/2)): ambang faktor intensitas tegangan untuk stress corrosion cracking (SCC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada lingkungan korosif aktif, ganti syarat aman statik K_I < K_Ic menjadi K_I < K_Iscc!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja paduan kuat tinggi memiliki K_Ic = 80 MPa.m^(1/2) di udara, namun di lingkungan asam H2S nilai K_Iscc-nya jatuh menjadi 18 MPa.m^(1/2) (hilang 78% ketahanan!). Latihan: jika retak awal sudah menghasilkan K_I = 25 MPa.m^(1/2), apa yang terjadi meski beban statik? (kunci: retak perlahan merambat akibat SCC hingga mencapai a_c).</p>
  <h4>Batas Cakupan</h4><p>Detail kimia korosi SCC dirujuk ke buku Material dan Metalurgi terkait.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas mekanika patahan dengan lingkungan nyata. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Akselerasi Hukum Paris akibat Korosi Lelah (Corrosion Fatigue)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa air laut menaikkan laju da/dN baja hingga 3 hingga 10 kali lipat pada frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan kurva Paris udara vs air laut.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Korosi melarutkan ujung retak yang baru terbuka dan menginjeksikan atom hidrogen.</li>
    <li>Efek korosi paling parah pada frekuensi siklus sangat rendah (seperti ombak laut ~0,1 Hz).</li>
    <li>Pada frekuensi tinggi, tak ada cukup waktu reaksi kimia terjadi tiap siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Corrosion fatigue: interaksi sinergis antara siklus mekanik dan reaksi kimia di ujung retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk struktur lepas pantai (offshore), gunakan konstanta Paris lingkungan air laut dari standar DNV-RP-C203 / BS 7910.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada frekuensi ombak laut 0,1 Hz, laju da/dN baja struktural di air laut tanpa proteksi katodik bisa mencapai 3 hingga 5 kali lebih cepat dibanding di udara kering! Latihan: mengapa frekuensi uji tinggi (20 Hz) di lab bisa menyamarkan bahaya corrosion fatigue? (kunci: reaksi kimia korosi tidak sempat berlangsung dalam 0,05 detik per siklus).</p>
  <h4>Batas Cakupan</h4><p>Perlindungan katodik atau pelapisan cat epoksi membantu menekan efek tersebut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi catatan lingkungan Hukum Paris Bab 6C. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Perapuhan Hidrogen (Hydrogen Embrittlement) pada Baja Kuat Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Bahaya atom hidrogen mikro yang menurunkan K_Ic secara drastis pada baut dan pipa asam. Standar acuan: NACE MR0175 / ISO 15156.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber hidrogen dan tindakan pencegahannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sumber: pengelasan lembab, proses electroplating asam, atau lingkungan H2S (sour service).</li>
    <li>Baja kekerasan tinggi (> 22 HRC pada standar NACE MR0175) sangat rentan.</li>
    <li>Pencegahan: baking pasca-plating dan pembatasan kekerasan maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>HE: Hydrogen Embrittlement (perapuhan akibat difusi atom hidrogen ke zona tarik depan ujung retak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti batas kekerasan maksimum <= 22 HRC (ISO 15156 / NACE MR0175) untuk seluruh baja di lingkungan H2S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut baja keras 42 HRC yang terpapar lingkungan laut ber-proteksi katodik berlebih dapat patah getas tertunda dalam beberapa hari meski tegangan kerjanya hanya separuh kuat luluh. Latihan: mengapa pemanasan (baking) ~200 C pasca-electroplating efektif? (kunci: mengeluarkan atom hidrogen terperangkap sebelum baut dibebani).</p>
  <h4>Batas Cakupan</h4><p>Standar lengkap sour service dirujuk ke NACE MR0175 / ISO 15156.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pemilihan material Bab 16. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Mitigasi: Proteksi Katodik, Inhibitor, dan Pelapisan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lingkungan agresif dari ujung retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga metode pengendalian lingkungan dasar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pelapisan penghalang (epoxy/coating).</li>
    <li>Proteksi katodik (anoda korban seng/aluminium) yang dijaga agar tidak over-protection.</li>
    <li>Penggunaan baja tahan karat dupleks atau paduan tahan korosi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Over-protection: tegangan katodik terlalu negatif yang justru melepaskan gas hidrogen pada baja kuat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode perlindungan korosi sejalan dengan kelas kekuatan baja dan kondisi layanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: struktur lepas pantai di zona percikan air laut dilindungi kombinasi lapisan cat tebal dan anoda korban aluminium. Latihan: risiko apa yang muncul bila anoda terlalu agresif pada baja berkekuatan sangat tinggi? (kunci: memicu evolusi hidrogen dan perapuhan hidrogen).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas tegas terhadap rekayasa korosi murni.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan perbaikan retak Bab 20. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Kewajiban Mencantumkan Kondisi Lingkungan pada Laporan Paris</h3></summary>
  <p><strong>Catatan:</strong> Satu aturan pelaporan agar konstanta C/m tidak salah pakai antar proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kecocokan lingkungan pengujian terhadap lingkungan layanan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cantumkan udara kering, air laut, H2S, atau suhu tinggi.</li>
    <li>Cantumkan frekuensi uji bila di lingkungan korosif.</li>
    <li>Tolak penggunaan data udara kering untuk pipa bawah laut tanpa perlindungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan metadata kurva da/dN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasangkan C dan m dengan tiga label: (Rasio R, Lingkungan, Suhu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: label yang benar tertulis 'C = 6,9e-12 m/siklus, m = 3,0 (udara kering, suhu ruang, R = 0-0,5, Barsom-Rolfe)'. Latihan: mengapa label lingkungan penting? (kunci: agar insinyur tidak memakai data udara kering untuk struktur bawah laut).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab lingkungan korosif.</p>
  <h4>Keterkaitan</h4><p>Membuka bahasan teknik penghentian retak Bab 20. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Penghentian Retak dengan Lubang Bor dan Perbaikan Sementara Sekilas Lapangan</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan teknik darurat bengkel seperti stop-drilling untuk menghentikan retak sementara sambil menunggu penggantian komponen.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Stop-Drilling (Mengebor Lubang di Ujung Retak)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ujung retak tajam (rho -> 0) menjadi lubang bundar tumpul (rho = D/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran diameter lubang bor yang efektif menurunkan tegangan puncak.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengeboran harus benar-benar menangkap/melampaui ujung retak (verifikasi MPI!).</li>
    <li>Tegangan puncak turun drastis dari tak hingga menjadi sekitar 3x tegangan nominal.</li>
    <li>Berlaku sebagai perbaikan sementara (temporary fix) agar retak tidak langsung melaju.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Stop-drilling: pengeboran lubang melingkar tepat di ujung retak aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus perkiraan tegangan puncak baru (Inglis): sigma_max = sigma_nom * [ 1 + 2*sqrt(a / rho_bor) ]. Pastikan selalu lebih kecil dari batas luluh/lelah!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak sepanjang a = 20 mm di pelat dibor di ujungnya dengan bor diameter D = 10 mm (rho_bor = 5 mm). Nilai Kt turun dari tak hingga menjadi 1 + 2*sqrt(20/5) = 5! Namun perhatikan: jika retak awal sudah sepanjang 80 mm, bor 10 mm hanya memberi Kt = 9 sehingga retak tetap bisa muncul ulang! Latihan: mengapa lubang bor wajib diperiksa dengan DPI/MPI setelah selesai? (kunci: memastikan ujung retak tajam tidak lolos keluar tepi lubang!).</p>
  <h4>Batas Cakupan</h4><p>Stop-drilling bukan perbaikan permanen untuk struktur kritis berbeban siklik berat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali rumus Inglis Bab 1A ke praktik bengkel! <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi Stop-Drilling dengan Cold Expansion atau Baut Prategang</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan keandalan perbaikan sementara dengan menanam tegangan sisa tekan di lubang bor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat pemasangan baut prategang ber-ring lebar pada lubang stop-drill.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemasangan baut berkekuatan tinggi menanam kompresi lokal di sekitar lubang.</li>
    <li>Menurunkan rentang tegangan siklik tepi lubang.</li>
    <li>Memperpanjang waktu tunggu sebelum penggantian komponen permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bolted stop-drill: lubang penghenti retak yang diisi baut prategang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tepi lubang bebas geram (deburred) sebelum memasang baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaikan sementara pada rangka derek/jembatan sering mengebor lubang 16 mm di ujung retak lalu memasang baut M16 prategang penuh sehingga umur layanan aman bertambah ribuan siklus. Latihan: mengapa membiarkan lubang kosong lebih lemah daripada diisi baut prategang? (kunci: tegangan tekan dari baut membantu menutup celah dan mengurangi konsentrasi beban).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail sambungan perbaikan mengikuti panduan AASHTO / DNV.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 14D. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>C. Perbaikan dengan Tambalan Pelat Baut atau Komposit (Crack Patching)</h3></summary>
  <p><strong>Catatan:</strong> Mengalihkan sebagian jalur beban agar tidak melewati retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme load sharing oleh pelat tambal (doubler plate).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pelat tambal baja atau komposit serat karbon (CFRP) ditempel/dibaut melintasi retak.</li>
    <li>Membagi gaya tarik sehingga K_I pada retak turun drastis.</li>
    <li>Banyak digunakan pada kulit pesawat dan rangka jembatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Doubler plate: pelat penguat paralel yang mengurangi tegangan efektif di sekitar retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kekakuan pelat tambal agar mengambil setidaknya 30% hingga 50% beban lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tambalan komposit CFRP yang direkatkan di atas retak rangka pesawat mampu memangkas Delta_K hingga 40%, sehingga laju tumbuh retak (m = 3) anjlok menjadi 0,6^3 = 0,22 kali semula (~5x lebih awet!). Latihan: sebutkan satu keuntungan tambalan perekat komposit dibanding tambalan las (kunci: tidak menimbulkan tegangan sisa las atau lubang baut baru).</p>
  <h4>Batas Cakupan</h4><p>Analisis rekatan komposit memerlukan verifikasi kekuatan geser perekat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi mitigasi lapangan. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>D. Perbaikan Permanen dengan Pengelasan Ulang Penuh</h3></summary>
  <p><strong>Catatan:</strong> Alur lima langkah agar perbaikan las tidak melahirkan retak baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan tahapan perbaikan las retak struktural dengan benar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(1) Gouging seluruh kedalaman retak dengan profil U halus.</li>
    <li>(2) Verifikasi 0 mm sisa retak dengan MPI/DPI.</li>
    <li>(3) Preheating & pengelasan sesuai WPS.</li>
    <li>(4) Gerinda rata (flush) untuk menghilangkan takik.</li>
    <li>(5) Inspeksi akhir NDT (UT/MT) dan PWHT bila diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Flush grinding: penggerindaan tonjolan las sejajar permukaan pelat agar faktor Kt mendekati 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kelima langkah secara disiplin tanpa melewati verifikasi MPI di langkah (2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sambungan balok derek, penggerindaan rata mahkota las (flush) pasca perbaikan terbukti menaikkan umur lelah sambungan karena membuang takik kaki las (weld toe). Latihan: mengapa tahap (2) mutlak sebelum mulai mengelas? (kunci: jika masih ada 1 mm akar retak tertinggal, retak akan segera merambat menembus las baru).</p>
  <h4>Batas Cakupan</h4><p>Menutup bahaya pengelasan kosmetik Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju Bab 21. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Wajib Pasca-Perbaikan Sementara</h3></summary>
  <p><strong>Catatan:</strong> Stop-drilling wajib dicatat dalam buku pemeliharaan dan diperiksa ulang secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan protokol pengawasan komponen bertanda perbaikan sementara.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Beri tanda cat warna mencolok pada lubang stop-drill.</li>
    <li>Jadwalkan inspeksi ulang rutin (mingguan/bulanan sesuai frekuensi).</li>
    <li>Tetapkan batas tanggal wajib penggantian permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Temporary repair register: daftar resmi komponen yang beroperasi dengan perbaikan sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaikan sementara tidak boleh dibiarkan permanen bertahun-tahun tanpa persetujuan analisis rekayasa baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah retak yang di-stop-drill diberi batas maksimum operasi 3 bulan sambil menunggu suku cadang baru tiba dari pabrikan. Latihan: apa tanda bahaya utama saat menginspeksi lubang stop-drill? (kunci: munculnya retak rambut baru di sisi berlawanan lubang bor).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab perbaikan sementara.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke Bab 21. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Buku Retak sebagai Acuan Penentuan Batas Operasi Mesin Tua Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bagaimana mekanika patahan dipakai secara sistematis untuk memperpanjang umur aset tua secara aman dan terukur.</p>
  <details>
  <summary><h3>A. Konsep Life Extension dan Pengelolaan Flaw Growth Register</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data inspeksi tahunan menjadi buku catatan hidup retak tiap aset pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel registrasi retak (flaw register) yang praktis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kolom wajib: ID komponen, lokasi, a_ukur tahun ini, a_prediksi tahun depan, a_c, sisa umur, tanggal inspeksi berikut.</li>
    <li>Membandingkan laju tumbuh aktual vs prediksi Hukum Paris.</li>
    <li>Mengidentifikasi aset yang mulai mempercepat pertumbuhan retak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Life extension: perpanjangan masa pakai terukur di luar umur desain awal dengan kontrol inspeksi ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi ulang prediksi Paris tiap kali ada data ukur NDT baru (minimal dua titik waktu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bejana tekan berusia 25 tahun, retak terukur 4,0 mm di tahun 2024 dan 4,6 mm di tahun 2026 (laju aktual 0,3 mm/tahun). Bila a_c = 16 mm, komponen masih aman bertahun-tahun dengan jadwal inspeksi ulang setiap 2-3 tahun. Latihan: apa keuntungan membandingkan laju aktual terhadap prediksi Paris? (kunci: mendeteksi dini jika ada lonjakan beban atau korosi tak terduga).</p>
  <h4>Batas Cakupan</h4><p>Mengacu ke filosofi Fitness-for-Service (API 579-1 / BS 7910).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh alat Buku 46 dalam manajemen aset. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Batas Tekanan dan Suhu Baru bagi Komponen Tua</h3></summary>
  <p><strong>Catatan:</strong> Kurva operasi P-T (Pressure-Temperature Limit) sederhana berbasis K_Ic(T) dan a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa mesin tua sering diberi batas 'jangan beri beban puncak saat dingin'.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Saat suhu masih dingin, K_Ic rendah sehingga tekanan izin harus rendah.</li>
    <li>Setelah suhu naik melewati DBTT (Buku 44), tekanan boleh dinaikkan ke nominal.</li>
    <li>Kombinasi pengaman di ruang kontrol pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P-T limit curve: kurva batas tekanan maksimum terhadap suhu logam dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_izin(T) <= [ K_Ic(T) / FS_K ] / [ Y * (r/t) * sqrt(pi * a) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila bejana tua saat dingin (K_Ic = 35 MPa.m^(1/2)) hanya diizinkan tekanan 30% nominal, operator memanaskan bejana perlahan terlebih dahulu hingga K_Ic naik melewati 80 MPa.m^(1/2) sebelum membuka tekanan penuh. Latihan: mengapa prinsip ini juga digunakan pada bejana reaktor nuklir? (kunci: mencegah patah getas akibat kenaikan DBTT radiasi!).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara erat Buku 44, Buku 45, dan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi tertinggi ketiga buku mekanisme kegagalan. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Menentukan Akhir Umur Pakai (End-of-Life / Retire)</h3></summary>
  <p><strong>Catatan:</strong> Kriteria teknis dan ekonomi kapan sebuah komponen tua wajib dipensiunkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat rekomendasi pensiun aset yang objektif.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Teknis: interval inspeksi menjadi terlalu pendek/mahal atau a mendekati a_c/2.</li>
    <li>Ekonomi: biaya inspeksi + perbaikan tahunan mendekati biaya unit baru.</li>
    <li>Keselamatan: cacat berada di area kritis tak dapat diinspeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>End-of-Life (EOL): titik ketika risiko atau biaya mempertahankan komponen tidak lagi layak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan operasi permanen saat I_insp <= batas minimum praktis pabrik (misal < 6 bulan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya inspeksi UT khusus tiap 4 bulan plus shutdown produksi mencapai 40% harga poros baru setiap tahun -> keputusan rasional adalah memesan dan mengganti poros baru! Latihan: mengapa keputusan pensiun wajib didukung angka sisa umur? (kunci: mencegah keputusan emosional dan memberi waktu pengadaan suku cadang).</p>
  <h4>Batas Cakupan</h4><p>Menutup sudut pandang manajemen aset.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke batas akhir validitas LEFM Bab 22. <strong>Sumber:</strong> Barsom & Rolfe (1999), Fracture and Fatigue Control in Structures, ed. ke-3, Bab 2-4, 9 & 11, ASTM.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi dengan Standar API 579-1 / BS 7910 untuk Cacat Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan tiga level penilaian kelaikan (Level 1, 2, 3) pada standar industri. Standar acuan: API 579-1 / ASME FFS-1 &amp; BS 7910.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengetahui kapan analisis rumus tangan (Buku 46) harus dinaikkan ke perangkat lunak FEA.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Level 1: kurva skrining cepat sangat konservatif.</li>
    <li>Level 2: Failure Assessment Diagram (FAD) memakai K_r = K_I/K_Ic dan L_r = sigma_ref/Sy.</li>
    <li>Level 3: analisis elastis-plastis FEA penuh (J-integral).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FAD: Failure Assessment Diagram yang menyatukan patah getas (K_r) dan keruntuhan plastis (L_r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila titik (L_r, K_r) berada di dalam kurva FAD, komponen dinyatakan layak beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah retak menghasilkan K_r = 0,55 dan L_r = 0,40. Karena keduanya rendah di kiri-bawah batas kurva FAD, komponen lulus asesmen Level 2 tanpa perlu FEA mahal! Latihan: apa makna jika titik jatuh di L_r > 1,0? (kunci: komponen terancam runtuh plastis/luluh penuh, melampaui domain LEFM).</p>
  <h4>Batas Cakupan</h4><p>Menjadi jembatan langsung ke Bab 22.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan batas zona plastis Bab 22. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Kesimpulan Operasional: Mengubah Retak dari Ancaman Menjadi Data Terukur</h3></summary>
  <p><strong>Catatan:</strong> Merangkum semangat inti buku Retakan yang Bicara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat praktis mekanika patahan bagi keandalan industri.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Retak memiliki laju tumbuh yang dapat dihitung.</li>
    <li>Ukuran retak kritis dapat diprediksi.</li>
    <li>Inspeksi dan desain saling menguatkan menjaga keselamatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pola pikir damage tolerance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur -> Hitung K_I dan a_c -> Integrasikan Paris -> Tetapkan Aksi/Inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa mekanika patahan, setiap goresan kecil memicu kepanikan atau sebaliknya diabaikan hingga meledak. Dengan Buku 46, insinyur dapat memisahkan retak jinak dari retak darurat secara ilmiah. Latihan: sebutkan empat langkah berurutan penanganan retak terdeteksi! (kunci: ukur a dan 2c, hitung K_I vs K_Ic, integrasikan Paris, tetapkan jadwal inspeksi atau perbaikan).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok aplikasi dan menuju bab terakhir batas LEFM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 22. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Batas Mekanika Elastis Linear bila Zona Plastik Ujung Retak Membesar</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menjelaskan batas fisik LEFM, koreksi zona plastis Irwin, serta pengantar transisi ke EPFM (J-integral & CTOD).</p>
  <details>
  <summary><h3>A. Perkiraan Jari-Jari Zona Plastis Irwin (Plane Stress vs Plane Strain)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa selalu ada kantong deformasi plastis kecil tepat di depan ujung retak logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan jari-jari zona plastis r_p pada tegangan bidang dan regangan bidang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Plane stress: r_p ≈ (1 / pi) * (K_I / Sy)^2 (kira-kira 2x jari-jari awal r_y).</li>
    <li>Plane strain: r_p ≈ (1 / (3*pi)) * (K_I / Sy)^2 (jauh lebih kecil akibat kekangan triaksial!).</li>
    <li>Syarat sah LEFM (SSY = Small-Scale Yielding): r_p << a (tipikal a >= 25*r_y atau B >= 2,5*(K_I/Sy)^2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r_p (m): diameter/jari-jari efektif zona plastis ujung retak menurut koreksi Irwin; r_y = r_p/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plane stress: r_y = (1/(2*pi))*(K_I/Sy)^2. Plane strain: r_y = (1/(6*pi))*(K_I/Sy)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sy = 500 MPa) memikul K_I = 45 MPa.m^(1/2). Dalam plane stress: r_y = (1/(2*pi))*(45/500)^2 = 1,29 mm. Dalam plane strain: r_y = 0,43 mm (sepertiganya!). Jika panjang retak hanya a = 2 mm, maka zona plastis sudah sebesar retak -> LEFM TIDAK SAH! Latihan: berapa panjang retak minimum agar r_y plane strain < 0,05*a? (kunci: a > 8,6 mm).</p>
  <h4>Batas Cakupan</h4><p>Saat zona plastis sudah besar dibanding retak atau ligamen, gunakan EPFM (Subbab 22C).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal fisis syarat validitas ASTM E399 Bab 3C. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Panjang Retak Efektif Irwin (a_eff = a + r_y)</h3></summary>
  <p><strong>Catatan:</strong> Cara sederhana memperluas akurasi LEFM saat zona plastis mulai agak besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung iterasi sederhana K_I terkoreksi memakai a_eff.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Zona plastis membuat retak seolah sedikit lebih panjang sebesar r_y.</li>
    <li>Substitusi a_eff = a + r_y ke dalam rumus K_I.</li>
    <li>Kenaikan K_I biasanya berkisar 5% hingga 15% pada batas transisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a_eff (m): panjang retak efektif termasuk pergeseran zona plastis Irwin.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_eff = a + r_y, lalu hitung ulang K_I,eff = Y * sigma * sqrt(pi * a_eff).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak tengah (a = 15 mm, Y = 1,0, sigma = 250 MPa, Sy = 450 MPa, plane stress). Awal: K_I = 250*sqrt(pi*0,015) = 54,3 MPa.m^(1/2). Maka r_y = (1/(2*pi))*(54,3/450)^2 = 2,32 mm. Dengan a_eff = 17,32 mm: K_I,eff = 250*sqrt(pi*0,01732) = 58,3 MPa.m^(1/2) (+7,5%). Latihan: mengapa iterasi tidak konvergen bila sigma mendekati Sy? (kunci: zona plastis meluas melintasi seluruh penampang).</p>
  <h4>Batas Cakupan</h4><p>Valid hanya untuk plastisitas skala kecil hingga sedang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas koreksi elastis linear. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 8 & 11, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Singkat EPFM: J-Integral dan CTOD (ASTM E1820)</h3></summary>
  <p><strong>Catatan:</strong> Dua parameter utama ketika baja ulet modern gagal memenuhi syarat tebal E399.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan hubungan J_Ic dengan K_Ic dan arti fisis bukaan ujung retak CTOD.</p>
  <h4>Poin bahasan</h4><ul>
    <li>J-integral (Rice): perluasan energi G ke domain elastis-plastis.</li>
    <li>Hubungan batas elastis: J_Ic = K_Ic^2 * (1 - nu^2) / E.</li>
    <li>CTOD (delta): jarak bukaan fisik tepat di ujung retak sebelum patah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>J_Ic (kJ/m^2 atau N/mm): ketangguhan patah elastis-plastis; CTOD/delta (mm): Crack Tip Opening Displacement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ekivalen elastis-plastis: K_Jc = sqrt( J_Ic * E / (1 - nu^2) ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural ulet diuji ASTM E1820 menghasilkan J_Ic = 120 kJ/m^2 (0,120 MN/m), E = 207 GPa (207.000 MPa), nu = 0,30. Ekivalen K_Jc = sqrt(0,120 * 207.000 / 0,91) = 165,2 MPa.m^(1/2)! Latihan: berapa tebal B_min E399 seandainya baja Sy = 350 MPa ini diuji dengan E399? (kunci: 2,5*(165/350)^2 = 556 mm, mustahil diuji!).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam EPFM penuh berada di luar cakupan Buku 46 (kandidat buku lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan E399 dari Bab 3C. <strong>Sumber:</strong> ASTM E1820-23, Standard Test Method for Measurement of Fracture Toughness (J_Ic, CTOD).</p>
  </details>
  <details>
  <summary><h3>D. Model Strip-Yield Dugdale sebagai Pembanding Zona Plastis</h3></summary>
  <p><strong>Catatan:</strong> Mengenal perkiraan zona plastis pada pelat logam tipis bertegangan bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas rasio sigma/Sy di atas mana koreksi plastik tidak dapat dihindari.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk zona plastis tipis memanjang seperti pita di depan ujung retak.</li>
    <li>Rasio a / (a + r_p) = cos(pi*sigma / (2*Sy)).</li>
    <li>Perbandingan cepat terhadap r_p Irwin pada sigma/Sy = 0,5 hingga 0,8.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>s_D (m): panjang zona plastis Dugdale.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sigma/Sy <= 0,5, model Dugdale dan Irwin hampir sepakat; di atas sigma/Sy = 0,7, zona plastis melebar jauh lebih cepat daripada prediksi linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sigma/Sy = 0,5, cos(pi/4) = 0,707, sehingga a + s_D = a/0,707 = 1,414*a (s_D = 0,414*a!). Pada sigma/Sy = 0,8, cos(0,4*pi) = 0,309 -> s_D = 2,24*a (LEFM runtuh total!). Latihan: apakah aman memakai rumus K_I sederhana saat tegangan nominal sudah mencapai 85% Sy? (kunci: tidak, wajib memakai EPFM atau FAD).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai alat pembanding konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Subbab 22A. <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validitas LEFM pada Setiap Perhitungan Akhir</h3></summary>
  <p><strong>Catatan:</strong> Tiga syarat wajib sebelum melaporkan hasil K_I atau integrasi Hukum Paris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keabsahan fisika perhitungan mekanika patahan sendiri.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Syarat 1: tegangan nominal sigma < 0,6-0,7 * Sy.</li>
    <li>Syarat 2: panjang retak a dan tebal B memenuhi B, a >> r_y.</li>
    <li>Syarat 3: tidak ada luluh penampang bersih (sigma_net < Sy).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gerbang validitas LEFM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika salah satu dari tiga syarat gagal, laporkan peringatan tegas dan alihkan evaluasi ke FAD Level 2/3 atau EPFM (ASTM E1820).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat tipis ditarik hingga sigma = 0,85*Sy dengan retak 4 mm. Syarat 1 gagal -> jangan mengandalkan K_I LEFM murni melainkan periksa luluh penampang bersih dan FAD! Latihan: sebutkan dua standar utama EPFM untuk uji ketangguhan baja ulet (kunci: ASTM E1820 untuk J_Ic dan CTOD).</p>
  <h4>Batas Cakupan</h4><p>Menutup secara utuh batas cakupan LEFM.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas ilmiah seluruh buku. <strong>Sumber:</strong> ASTM E1820-23, Standard Test Method for Measurement of Fracture Toughness (J_Ic, CTOD).</p>
  </details>
  <details>
  <summary><h3>F. Penutup Resmi Blueprint Buku 46 dan Tuntasnya Rumpun Kekuatan Material</h3></summary>
  <p><strong>Catatan:</strong> Menandai tuntasnya buku penutup (Buku 46) sekaligus seluruh sembilan buku rumpun Kekuatan Material dan Teori Kegagalan (Buku 38-46).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum kontribusi unik Buku 46 dalam melengkapi rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buku 38-41: statik, konsentrasi Kt, defleksi, dan tekuk.</li>
    <li>Buku 42-43: kelelahan S-N, Marin, Goodman-Gerber-Soderberg, dan Miner.</li>
    <li>Buku 44-45: suhu rendah (DBTT/Charpy) dan suhu tinggi (Creep/Larson-Miller).</li>
    <li>Buku 46: mekanika patahan LEFM, K_Ic, LBB, dan Hukum Paris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rumpun tuntas: Kekuatan Material dan Teori Kegagalan (Cabang 01. Konstruksi dan Perancangan Mekanikal, Bidang 02. TEKNIK MESIN).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini bersama delapan buku sebelumnya untuk membangun desain mekanikal yang aman di seluruh spektrum suhu, beban, dan kondisi cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang menguasai Buku 38 hingga Buku 46 mampu merancang sebuah struktur pipa bertekanan lengkap dari perhitungan tegangan dasar (Buku 38), takik (Buku 39), kelelahan (Buku 42-43), keselamatan suhu dingin (Buku 44), creep panas (Buku 45), hingga umur sisa retak terdeteksi (Buku 46). Latihan: ke rumpun mana estafet Bidang 02. TEKNIK MESIN berlanjut setelah Buku 46? (kunci: rumpun Kinematika dan Dinamika Mesin mulai Buku 47).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Blueprint Buku 46 dan penutup rumpun Kekuatan Material dan Teori Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi rumpun berikutnya: Kinematika dan Dinamika Mesin (Buku 47). <strong>Sumber:</strong> Anderson (2017), Fracture Mechanics: Fundamentals and Applications, ed. ke-4, Bab 2-3, 10 & 11, CRC Press.</p>
  </details>
</details>

