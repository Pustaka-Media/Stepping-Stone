<h1>Surya yang Bercahaya: Termal, Fotovoltaik, dan Pembangkit Surya</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN &rsaquo; Cabang 03. Konversi Energi dan Termofluida &rsaquo; Rumpun Pembangkit Daya Termal dan Mesin Energi Terbarukan &rsaquo; Buku 30 (Versi 1 — Blueprint Terverifikasi).</p>
<p><strong>Batas Cakupan:</strong> Energi surya: radiasi — GHI, DNI, DHI; kolektor surya termal (pelat datar dan tabung vakum) untuk pemanas air dan uap proses; PLTS (fotovoltaik): sel silikon kristalin dan thin-film, susunan modul, inverter tingkat sistem; Balance of System (BoS); faktor kapasitas dan Performance Ratio di Indonesia; perbandingan PLTS atap vs skala utilitas; tinjauan Concentrated Solar Power (CSP); orientasi dan kemiringan; karakteristik bayangan (shading) dan pengotoran (soiling). Buku ini TIDAK membahas fisika semikonduktor sel surya mendalam (milik Bidang 04 Kelistrikan dan Bidang 03 Fisika), TIDAK membahas elektronika daya dan topologi inverter internal (milik cabang Elektronika, Semikonduktor, dan Mikroelektronika di Bidang 04 Kelistrikan), serta TIDAK membahas ekonomi proyek lengkap (milik Buku 35 Konversi Energi dan Termofluida).</p>

<h2>Daftar Bab Buku 30</h2>

<details>
<summary><h2>Bab 1: Radiasi Surya Ekstraterestrial dan Geometri Matahari</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi sumber daya surya dari konstanta surya di luar atmosfer hingga sudut datang radiasi pada bidang kolektor dan modul fotovoltaik di lintang tropis Indonesia.</p>
  <details>
  <summary><h3>A. Konstanta Surya dan Variasi Jarak Bumi–Matahari</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fluks radiasi surya ekstraterestrial harian dan variasi musiman akibat eksentrisitas orbit Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung iradiansi normal ekstraterestrial G_on untuk hari ke-n menggunakan rujukan Duffie et al. (2020) ISBN 978-1-119-54028-1.</p>
  <h4>Poin bahasan</h4><p>Spektrum radiasi benda hitam 5.778 K; konstanta surya TSI 1.361 W/m^2; faktor koreksi orbit 1 + 0,033 cos(360n/365); pengaruh perihelion Januari dan aphelion Juli; perbandingan fluks maksimum dan minimum tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>G_sc = 1.361 W/m^2; G_on = iradiansi normal ekstraterestrial (W/m^2); n = nomor urut hari dalam setahun (1–365); r = jarak Bumi–Matahari (AU).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung G_on = G_sc * [1 + 0,033 * cos(360 * n / 365)] untuk n = 1, 81, 172, 264, dan 355. Langkah: (1) tentukan n; (2) ubah argumen kosinus ke derajat; (3) kalikan dengan G_sc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n = 1 (1 Januari), G_on = 1.361 * (1 + 0,033 * cos(0,986 deg)) = 1.405,9 W/m^2; pada n = 172 (21 Juni), G_on = 1.316,8 W/m^2. Latihan: hitung selisih persentase G_on antara n = 81 dan n = 355.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas fluks di atas atmosfer tanpa atenuasi awan atau aerosol (dibahas di Bab 2). Sumber: Duffie, Beckman &amp; Blair (2020), Bab 1, ISBN 978-1-119-54028-1.</p>
  <h4>Keterkaitan</h4><p>Prasyarat fisika radiasi dasar; menjadi masukan perhitungan GHI dan DNI pada Bab 2 dan sudut jatuh pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai lama 1.353 W/m^2 tanpa mencatat pembaruan satelit TSI 1.361 W/m^2 atau menghitung kosinus dalam radian ketika argumen berderajat.</p>
  </details>
  <details>
  <summary><h3>B. Deklinasi Matahari dan Gerak Semu Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kemiringan sumbu rotasi Bumi 23,45 derajat terhadap posisi matahari di belahan utara dan selatan khatulistiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan sudut deklinasi delta untuk penjadwalan lintasan bayangan dan evaluasi ekuinoks-solstis di kota-kota Indonesia.</p>
  <h4>Poin bahasan</h4><p>Persamaan Cooper untuk deklinasi delta; posisi matahari pada 21 Maret, 21 Juni, 23 September, dan 21 Desember; lintasan utara–selatan di atas Aceh (5,5 LU), Jakarta (6,2 LS), dan Kupang (10,2 LS).</p>
  <h4>Definisi &amp; notasi</h4><p>delta = sudut deklinasi matahari (derajat, rentang -23,45 hingga +23,45); phi = lintang geografis (derajat, utara positif, selatan negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan delta = 23,45 * sin(360 * (284 + n) / 365). Langkah: (1) tetapkan n; (2) evaluasi sudut dalam derajat; (3) tafsirkan tanda positif (utara) atau negatif (selatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n = 81, delta = 0,00 deg; n = 172, delta = +23,45 deg; n = 355, delta = -23,45 deg. Latihan: hitung delta untuk 17 Agustus (n = 229) dan tentukan apakah matahari berada di utara atau selatan Jakarta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan persamaan orbit berpresisi tinggi (Spencer/Michalsky) yang dipakai pada pelacak heliostat CSP skala besar. Sumber: Duffie et al. (2020), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan variabel n dari Subbab 1A; dipakai langsung dalam persamaan sudut zenith dan ketinggian surya di Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda lintang selatan Indonesia menjadi positif sehingga menghasilkan prediksi kemiringan panel terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Sudut Zenith, Elevasi, dan Azimuth Matahari</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi tiga dimensi matahari pada langit lokal untuk setiap jam surya dan lintang pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memperoleh sudut elevasi alpha_s dan azimuth gamma_s matahari menggunakan persamaan geometri bola.</p>
  <h4>Poin bahasan</h4><p>Hubungan sudut jam omega (15 deg per jam); sudut zenith theta_z; elevasi alpha_s = 90 - theta_z; azimuth surya gamma_s; waktu terbit dan terbenam matahari omega_s.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_z = sudut zenith (deg); alpha_s = elevasi (deg); omega = sudut jam (deg, negatif pagi, nol tengah hari surya, positif sore); omega_s = arccos(-tan phi * tan delta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung cos(theta_z) = cos(phi)*cos(delta)*cos(omega) + sin(phi)*sin(delta). Langkah: (1) konversi waktu lokal ke waktu surya; (2) hitung omega; (3) selesaikan cos(theta_z) dan peroleh alpha_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ekuator (phi = 0 deg) saat ekuinoks (delta = 0 deg), pukul 10.00 surya (omega = -30 deg) memberi cos(theta_z) = 0,866 sehingga theta_z = 30 deg dan alpha_s = 60 deg. Latihan: hitung durasi siang hari di Banda Aceh (5,5 LU) saat n = 172.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan refraksi atmosfer pada elevasi sangat rendah di bawah 5 derajat. Sumber: Duffie et al. (2020), Bab 1; Masters (2004), ISBN 0-471-28060-7.</p>
  <h4>Keterkaitan</h4><p>Menggunakan deklinasi dari Subbab 1B; mendasari perhitungan sudut datang bidang miring pada Subbab 1D dan analisis bayangan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu jam dinding WIB/WITA/WIT langsung tanpa koreksi bujur lokal dan equation of time.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Datang pada Bidang Miring dan Waktu Surya</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi waktu standar ke waktu surya serta menghitung sudut datang theta pada permukaan kolektor atau panel miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung faktor kosinus sudut datang cos(theta) dan koreksi waktu equation of time E untuk lokasi pemasangan nyata.</p>
  <h4>Poin bahasan</h4><p>Persamaan equation of time B = 360(n-81)/364; koreksi bujur terhadap meridian standar 105 BT (WIB), 120 BT (WITA), 135 BT (WIT); sudut datang bidang ber-tilt beta dan azimuth gamma.</p>
  <h4>Definisi &amp; notasi</h4><p>ST = waktu surya sejati (menit); LT = waktu lokal standar; L_st = meridian standar (deg); L_loc = bujur lokasi (deg); E = equation of time (menit); beta = sudut kemiringan bidang (deg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ST = LT + 4*(L_st - L_loc) + E, lalu terapkan persamaan sudut datang umum cos(theta) untuk bidang menghadap utara/selatan. Langkah: (1) hitung B dan E; (2) tentukan ST; (3) evaluasi cos(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Banda Aceh (95,3 BT, zona WIB 105 BT), selisih bujur 4*(105 - 95,3) = +38,8 menit sebelum koreksi E. Latihan: hitung ST pukul 12.00 WIB di Surabaya (112,7 BT) pada n = 100.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pelacakan astronomis SPA presisi 0,0003 derajat milik NREL untuk CSP. Sumber: Duffie et al. (2020), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup geometri matahari Bab 1; output theta diteruskan ke pemodelan iradiansi bidang miring pada Bab 2 dan optimasi orientasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 4*(L_loc - L_st) dengan tanda terbalik untuk bujur timur sehingga tengah hari surya meleset hampir satu jam.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sumber Daya Surya Indonesia dan Implikasi Desain</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan karakteristik variasi iradiansi tahunan tropis Indonesia dengan rentang musim hujan–kemarau dibandingkan negara empat musim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca data tipikal Peak Sun Hours (PSH) dan indeks kejelasan k_T untuk memilih kapasitas awal sistem termal maupun PLTS.</p>
  <h4>Poin bahasan</h4><p>Distribusi GHI rata-rata Indonesia (4,2–5,8 kWh/m^2/hari); perbedaan kelembapan Sumatra–Kalimantan dengan Nusa Tenggara; peran indeks kejelasan k_T dan fraksi baur tinggi di iklim lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>GHI = Global Horizontal Irradiance (kWh/m^2/hari); PSH = Peak Sun Hours (jam pada 1.000 W/m^2); k_T = H / H_o (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi wilayah: (1) ambil data bulanan GHI dari BMKG/Global Solar Atlas; (2) hitung H_o bulanan; (3) tentukan k_T = H/H_o dan variasi minimum–maksimum untuk margin penyimpanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lokasi dengan GHI 4,8 kWh/m^2/hari setara PSH 4,8 jam/hari; nilai k_T berkisar 0,48 pada musim hujan hingga 0,62 pada kemarau. Latihan: bandingkan deviasi energi bulanan antara lokasi dengan k_T 0,45 dan 0,65.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun bankabilitas P50/P90 proyek skala utilitas (cakupan kelayakan ekonomi Buku 35). Sumber: Duffie et al. (2020), Bab 2; Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menjembatani geometri atmosfer Bab 1 menuju pemisahan komponen DNI/DHI pada Bab 2 dan faktor kapasitas Indonesia pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua wilayah Indonesia memiliki GHI seragam 5,5 kWh/m^2/hari tanpa mempertimbangkan tutupan awan konvektif siang hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Komponen Radiasi Surya — GHI, DNI, dan DHI</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan radiasi matahari yang menembus atmosfer menjadi komponen langsung, baur, dan pantulan tanah, beserta instrumen pengukurannya di lapangan.</p>
  <details>
  <summary><h3>A. Atenuasi Atmosfer dan Massa Udara (Air Mass)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyerapan dan hamburan spektrum surya oleh gas atmosfer, uap air, dan aerosol sebagai fungsi Air Mass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung angka Air Mass (AM) dan mengaitkannya dengan kondisi uji standar AM1,5 untuk modul fotovoltaik.</p>
  <h4>Poin bahasan</h4><p>Hamburan Rayleigh dan Mie; penyerapan O3, H2O, dan CO2; definisi AM0, AM1, dan AM1,5G/AM1,5D; korelasi Kasten–Young untuk elevasi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>AM = massa udara optik relatif; theta_z = sudut zenith (deg); I_0 = spektrum ekstraterestrial; tau_b = transmitansi sinar langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan AM = 1 / cos(theta_z) untuk theta_z &lt; 70 deg. Langkah: (1) hitung theta_z; (2) periksa batas keabsahan sudut; (3) tentukan nilai AM dan kategori spektrum uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat theta_z = 48,2 deg, AM = 1 / cos(48,2 deg) = 1,50 (standar uji STC modul surya); saat matahari tepat di atas kepala (theta_z = 0 deg), AM = 1,00. Latihan: hitung AM ketika alpha_s = 30 deg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permodelan transfer radiatif spektral penuh seperti MODTRAN atau libRadtran. Sumber: Messenger &amp; Ventre (2017), DOI 10.1201/9781315151434.</p>
  <h4>Keterkaitan</h4><p>Menggunakan theta_z dari Bab 1C; menjadi dasar definisi spektrum uji STC pada Bab 8 dan rasio DNI untuk CSP pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 1/cos(theta_z) pada elevasi matahari di bawah 10 derajat sehingga menghasilkan nilai AM tak terhingga.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan GHI, DNI, dan DHI pada Bidang Datar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kesetimbangan radiasi global horizontal dari komponen beam normal dan difus langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengonversi GHI, DNI, dan DHI secara akurat dan memvalidasi konsistensi data pengukuran stasiun cuaca.</p>
  <h4>Poin bahasan</h4><p>Komponen Beam Normal (DNI); Diffuse Horizontal (DHI); Global Horizontal (GHI); proyeksi kosinus sudut zenith; uji kewajaran fisik data pyranometer.</p>
  <h4>Definisi &amp; notasi</h4><p>GHI = DNI * cos(theta_z) + DHI (W/m^2); semua suku dinyatakan dalam satuan iradiansi W/m^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi data lapangan: (1) periksa nilai negatif malam hari; (2) hitung GHI_hitung = DNI*cos(theta_z) + DHI; (3) tandai penyimpangan lebih dari 5% dari GHI terukur sebagai indikasi kalibrasi atau bayangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika DNI = 620 W/m^2, theta_z = 35 deg, dan DHI = 210 W/m^2, maka GHI = 620*cos(35 deg) + 210 = 717,9 W/m^2. Latihan: tentukan DNI jika GHI = 840 W/m^2, DHI = 180 W/m^2, dan theta_z = 25 deg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi sudut respons kosinus instrumen kelas A vs kelas C sesuai ISO 9060 secara rinci. Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Dasar utama dekomposisi radiasi pada Subbab 2C dan model transposisi bidang miring pada Subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan DNI + DHI langsung tanpa mengalikan DNI dengan cos(theta_z) sehingga melebih-lebihkan energi permukaan datar.</p>
  </details>
  <details>
  <summary><h3>C. Model Dekomposisi Radiasi di Iklim Tropis Lembap</h3></summary>
  <p><strong>Catatan:</strong> Memilih dan menerapkan korelasi fraksi baur untuk memisahkan GHI menjadi DNI dan DHI bila sensor pyrheliometer tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung fraksi baur d_f berdasarkan indeks kejelasan k_T menggunakan korelasi Erbs untuk mengevaluasi kelayakan CSP vs PV.</p>
  <h4>Poin bahasan</h4><p>Korelasi Orgill–Hollands, Erbs, dan Reindl; karakteristik tingginya fraksi baur (0,40–0,55) di Indonesia; dampak terhadap kegagalan teknologi konsentrator di area berawan.</p>
  <h4>Definisi &amp; notasi</h4><p>k_T = GHI / G_0 (indeks kejelasan jam-an); k_d = DHI / GHI (fraksi difus); G_0 = G_on * cos(theta_z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan model Erbs untuk k_T &lt;= 0,22: k_d = 1 - 0,09*k_T; untuk 0,22 &lt; k_T &lt;= 0,80: k_d = 0,9511 - 0,1604*k_T + 4,388*k_T^2 - 16,638*k_T^3 + 12,336*k_T^4; untuk k_T &gt; 0,80: k_d = 0,165. Lalu DNI = (GHI - DHI)/cos(theta_z).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GHI = 650 W/m^2 dan G_0 = 1.000 W/m^2 (k_T = 0,65), model Erbs menghasilkan k_d = 0,334 sehingga DHI = 216,8 W/m^2. Latihan: evaluasi mengapa lokasi dengan fraksi difus tahunan 52% lebih cocok untuk PV non-konsentrasi daripada CSP.</p>
  <h4>Batas Cakupan</h4><p>Model Erbs berbasis data lintang menengah; kalibrasi lokal Indonesia diperlukan sebelum keputusan investasi CSP. Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menggunakan k_T dari Bab 1E dan persamaan kesetimbangan Bab 2B; hasil DNI menentukan kelayakan CSP pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korelasi dekomposisi harian untuk data jam-an sehingga meratakan lonjakan awan transien.</p>
  </details>
  <details>
  <summary><h3>D. Transposisi Radiasi ke Bidang Miring (POA)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung iradiansi total pada bidang kolektor atau modul miring (Plane of Array) termasuk pantulan permukaan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan model langit isotropik Liu–Jordan terhadap komponen pantulan albedo tanah rho_g.</p>
  <h4>Poin bahasan</h4><p>Faktor geometrik R_b = cos(theta)/cos(theta_z); model langit isotropik; faktor pandang langit (1+cos beta)/2 dan tanah (1-cos beta)/2; nilai albedo aspal (0,12), rumput (0,20), dan atap logam terang (0,50).</p>
  <h4>Definisi &amp; notasi</h4><p>G_T = G_b*R_b + G_d*(1+cos beta)/2 + GHI*rho_g*(1-cos beta)/2; beta = kemiringan bidang (deg); rho_g = albedo permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung G_b = GHI - DHI; (2) hitung R_b dari sudut datang Bab 1D; (3) jumlahkan komponen langsung, difus langit, dan pantulan tanah sesuai nilai rho_g lokasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk beta = 10 deg, rho_g = 0,20, G_b = 500 W/m^2, R_b = 1,03, G_d = 200 W/m^2, GHI = 700 W/m^2, diperoleh G_T = 515 + 198,5 + 1,1 = 714,6 W/m^2. Latihan: bandingkan G_T jika beta dinaikkan menjadi 30 deg di atas atap putih (rho_g = 0,60).</p>
  <h4>Batas Cakupan</h4><p>Model Perez anisotropik yang lebih akurat tidak diturunkan penuh di buku ini (tersedia di perangkat lunak SAM/PVsyst). Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menggunakan theta dari Bab 1D dan GHI/DHI dari Subbab 2B; menjadi input langsung G_T untuk kolektor Bab 3 dan PV Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor (1 - cos beta)/2 atau memasukkan nilai albedo salju 0,80 untuk proyek tropis Indonesia.</p>
  </details>
  <details>
  <summary><h3>E. Instrumentasi Pengukuran: Pyranometer, Pyrheliometer, dan Albedometer</h3></summary>
  <p><strong>Catatan:</strong> Membedakan prinsip kerja, kelas akurasi, dan kebutuhan perawatan instrumen ukur radiasi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang spesifikasi stasiun pemantauan surya dasar sesuai kebutuhan PLTS maupun pengujian kolektor termal.</p>
  <h4>Poin bahasan</h4><p>Pyranometer termopile vs sel referensi silikon; pyrheliometer dengan pelacak dua sumbu; shadow-ring pyranometer; jadwal pembersihan kubah kaca dan penggantian desikan silika gel.</p>
  <h4>Definisi &amp; notasi</h4><p>S = sensitivitas sensor (mikroV/(W/m^2)); V_out = tegangan keluaran termopile (mikroV); G = V_out / S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengukuran: (1) pastikan level gelembung instrumen horizontal; (2) catat suhu badan sensor dan tegangan V_out; (3) konversi menggunakan koefisien kalibrasi pabrik tahunan dan verifikasi terhadap kurva langit cerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pyranometer dengan sensitivitas 8,5 mikroV/(W/m^2) membaca tegangan 7,225 mV, maka iradiansi terukur G = 7.225 / 8,5 = 850 W/m^2. Latihan: susun daftar periksa pemeliharaan mingguan untuk albedometer proyek PV bifasial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol kalibrasi laboratorium primer World Radiometric Reference di Davos. Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi empiris model Subbab 2B–2D serta pengukuran rasio kinerja (PR) pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sel referensi silikon miring tanpa koreksi spektrum untuk menghitung efisiensi kolektor termal pita lebar.</p>
  </details>
  <details>
  <summary><h3>F. Profil Data TMY dan Evaluasi Ketidakpastian Iklim</h3></summary>
  <p><strong>Catatan:</strong> Memahami penyusunan Typical Meteorological Year (TMY) serta sumber ketidakpastian data satelit dibanding sensor darat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan selisih antar-database radiasi (satelit vs BMKG) untuk menentukan rentang estimasi energi tahunan.</p>
  <h4>Poin bahasan</h4><p>Konsep TMY dari 12 bulan representatif; perbedaan data satelit (resolusi 1–4 km) vs stasiun lapangan; ketidakpastian gabungan sensor, transposisi, dan variasi antartahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_tot = akar(sigma_data^2 + sigma_transposisi^2 + sigma_interannual^2); semua dinyatakan dalam persen (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi ketidakpastian: (1) identifikasi deviasi standar masing-masing sumber data; (2) jumlahkan secara kuadratik bila independen; (3) nyatakan rentang energi tahunan sebagai nilai median +/- ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila sigma_data = 5%, sigma_transposisi = 2,5%, dan sigma_interannual = 3%, maka ketidakpastian total sigma_tot = akar(25 + 6,25 + 9) = 6,34%. Latihan: hitung ulang jika kampanye ukur darat 1 tahun menurunkan sigma_data menjadi 2,5%.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan stokastik Monte Carlo untuk pembiayaan proyek berada di Buku 35. Sumber: Duffie et al. (2020), Bab 2; Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan kepastian data input; diteruskan ke perancangan termal Bab 3–6 dan estimasi produksi PLTS Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data satu tahun tunggal yang kebetulan kemarau panjang sebagai dasar estimasi produksi sepanjang 25 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perpindahan Kalor dan Optik pada Kolektor Surya Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan optika kaca penutup dan penyerap selektif dengan koefisien rugi kalor menyeluruh yang menentukan efisiensi kolektor termal.</p>
  <details>
  <summary><h3>A. Transmisi, Refleksi, dan Absorpsi pada Kaca Penutup</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi radiasi surya yang menembus glazing kaca rendah besi dan mencapai pelat penyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan hukum Snell dan persamaan Fresnel untuk memodelkan transmitansi sebagai fungsi sudut datang.</p>
  <h4>Poin bahasan</h4><p>Indeks bias kaca (n = 1,52); hukum Snell; refleksi polarisasi sejajar dan tegak lurus; absorpsi eksponensial Bouguer; pengaruh ketebalan kaca 3,2–4,0 mm dan kandungan besi rendah (low-iron).</p>
  <h4>Definisi &amp; notasi</h4><p>tau_r = refleksi permukaan; tau_a = exp(-K * L / cos theta_2); K = koefisien ekstingsi (m^-1); L = ketebalan kaca (m); n_1, n_2 = indeks bias.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung sudut bias theta_2 dari sin(theta_2) = sin(theta_1)/n; (2) hitung rugi refleksi Fresnel; (3) kalikan dengan transmitansi absorpsi tau_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kaca low-iron L = 0,004 m dengan K = 4 m^-1 pada datang normal menghasilkan tau_a = exp(-0,016) = 0,984, sedangkan kaca biasa K = 32 m^-1 memberi tau_a = 0,880. Latihan: hitung kehilangan transmisi bila kaca diganti dua lapis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lapisan anti-refleksi nanopartikel secara kimiawi. Sumber: Duffie et al. (2020), Bab 5, ISBN 978-1-119-54028-1.</p>
  <h4>Keterkaitan</h4><p>Menentukan parameter optik untuk produk transmitansi–absorptansi pada Subbab 3B dan kolektor pelat datar Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks bias udara = 1,0 dengan kaca jendela hijau biasa sehingga mengestimasi daya serap terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Produk Transmitansi–Absorptansi (tau*alpha) dan Sudut Datang IAM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penyerapan efektif dengan mempertimbangkan pantulan ganda antara pelat penyerap dan penutup kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan nilai (tau*alpha)_n dan Incidence Angle Modifier (IAM) K_tau_alpha untuk variasi sudut pagi–sore.</p>
  <h4>Poin bahasan</h4><p>Rumus pantulan ganda tak hingga; definisi absorptansi pelat alpha dan reflektansi difus penutup rho_d; faktor koreksi sudut datang b_o (tipikal 0,1 untuk kaca tunggal).</p>
  <h4>Definisi &amp; notasi</h4><p>(tau*alpha) = (tau * alpha) / [1 - (1 - alpha)*rho_d]; K_tau_alpha = 1 - b_o * (1/cos theta - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi IAM: (1) tetapkan (tau*alpha)_n pada datang normal; (2) hitung faktor b_o dari lembar uji kolektor; (3) kalikan (tau*alpha)_n dengan K_tau_alpha untuk sudut theta selain nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk alpha = 0,94, tau = 0,88, rho_d = 0,16, maka (tau*alpha) = 0,8272 / (1 - 0,06*0,16) = 0,835. Pada theta = 60 deg dan b_o = 0,10, K_tau_alpha = 0,90. Latihan: hitung (tau*alpha) efektif pada theta = 45 deg.</p>
  <h4>Batas Cakupan</h4><p>Persamaan K_tau_alpha berlaku untuk theta di bawah 60–70 derajat; di atas itu digunakan data uji biaxial ISO 9806. Sumber: Duffie, Beckman &amp; Blair (2020), Bab 5–6, ISBN 978-1-119-54028-1.</p>
  <h4>Keterkaitan</h4><p>Menggunakan tau dari Subbab 3A; langsung menjadi masukan persamaan Hottel–Whillier–Bliss pada Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tau dan alpha mentah tanpa memperhitungkan pantulan balik ke kaca yang menaikkan absorpsi efektif.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan Penyerap Selektif vs Cat Hitam Biasa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio absorptivitas surya terhadap emisivitas inframerah untuk menekan rugi radiasi suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih jenis pelapisan absorber berdasarkan suhu operasi target (air hangat domestik vs uap proses).</p>
  <h4>Poin bahasan</h4><p>Hukum Kirchhoff untuk radiasi gelombang pendek (0,3–2,5 mikrometer) vs gelombang panjang (&gt;3 mikrometer); cat hitam non-selektif (alpha=0,95, epsilon=0,90) vs lapisan selektif sputtered TiNOx/black chrome (alpha=0,95, epsilon=0,05–0,12).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha = absorptivitas surya; epsilon = emisivitas termal inframerah; selektivitas = alpha / epsilon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rugi radiasi q_rad = epsilon * sigma * (T_p^4 - T_g^4) dengan sigma = 5,67e-8 W/(m^2 K^4). Langkah: (1) konversi suhu ke Kelvin; (2) hitung perbedaan pangkat empat; (3) evaluasi penurunan rugi akibat epsilon rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T_p = 353 K (80 C) dan T_g = 313 K (40 C), cat hitam (epsilon=0,90) melepas 302,6 W/m^2 sedangkan lapisan selektif (epsilon=0,10) hanya melepas 33,6 W/m^2. Latihan: hitung selisih rugi pada T_p = 120 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik deposisi vakum PVD/magnetron sputtering skala pabrik. Sumber: Duffie et al. (2020), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi koefisien rugi U_L pada Subbab 3D dan keunggulan tabung vakum Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan absorptivitas cahaya tampak dengan emisivitas inframerah sehingga gagal mengenali manfaat pelapisan selektif.</p>
  </details>
  <details>
  <summary><h3>D. Jaringan Termal dan Koefisien Rugi Menyeluruh (U_L)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model resistansi termal paralel-seri untuk rugi atas, rugi belakang, dan rugi tepi kolektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung U_t, U_b, U_e, dan total U_L untuk menganalisis kualitas isolasi termal suatu kolektor surya.</p>
  <h4>Poin bahasan</h4><p>Konduksi melalui insulasi wol kaca/poliuretan belakang (U_b = k/L); rugi tepi (U_e); konveksi bebas dan radiasi dalam rongga udara antara pelat dan kaca (U_t); ketergantungan U_t pada kecepatan angin h_w.</p>
  <h4>Definisi &amp; notasi</h4><p>U_L = U_t + U_b + U_e (W/(m^2 K)); U_b = k_ins / L_ins; U_e = (U A)_edge / A_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung U_b dari konduktivitas dan tebal insulasi; (2) estimasi U_e dari keliling bingkai; (3) evaluasi U_t menggunakan iterasi Klein; (4) jumlahkan ketiga komponen menjadi U_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insulasi poliuretan k = 0,025 W/(m K) setebal 50 mm memberi U_b = 0,50 W/(m^2 K). Jika U_t = 3,60 dan U_e = 0,40, maka U_L = 4,50 W/(m^2 K). Latihan: hitung penurunan U_b jika tebal insulasi dinaikkan ke 75 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis CFD rongga miring kolektor berada di ranah buku perpindahan kalor lanjutan. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kunci dalam faktor efisiensi F&#x27; dan F_R pada Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap U_L konstan pada semua suhu pelat dan mengabaikan peningkatan U_t saat angin kencang di atap tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Energi Fluida Kerja dan Angka Nu–Gr–Pr</h3></summary>
  <p><strong>Catatan:</strong> Menilai pengaruh kemiringan kolektor terhadap konveksi alami dalam celah udara kaca–penyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa korelasi Hollands untuk menekan kehilangan konveksi melalui pengaturan jarak celah optimum.</p>
  <h4>Poin bahasan</h4><p>Angka Rayleigh (Ra = Gr * Pr); korelasi Hollands untuk celah udara miring 0–60 deg; jarak celah optimal 20–30 mm; konsekuensi konveksi meningkat jika jarak terlalu sempit (konduksi) atau terlalu lebar (sirkulasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Ra = g * beta_v * (T_p - T_g) * L_gap^3 / (nu * alpha_th); Nu = h_c * L_gap / k_air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: (1) hitung sifat udara pada suhu rata-rata celah; (2) hitung Ra; (3) gunakan korelasi Hollands untuk mendapat Nu dan h_c = Nu * k_air / L_gap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beda suhu 40 K dan jarak celah 25 mm, konveksi alami masih moderat dibandingkan jarak 5 mm yang didominasi konduksi tinggi. Latihan: jelaskan mengapa mengevakuasi udara hingga vakum menghilangkan komponen h_c sepenuhnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada celah udara kering tertutup tanpa kebocoran kelembapan atau kondensasi. Sumber: Duffie et al. (2020), Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa tabung vakum Bab 5 memiliki U_L jauh lebih rendah dibanding pelat datar Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan jarak kaca–pelat menjadi 5 mm dengan harapan isolasi lebih baik, padahal justru memperbesar konduksi udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kolektor Surya Pelat Datar (Flat-Plate Collector)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi, pemodelan kinerja Hottel–Whillier–Bliss, pengujian efisiensi ISO 9806, dan batasan operasi kolektor pelat datar.</p>
  <details>
  <summary><h3>A. Persamaan Hottel–Whillier–Bliss dan Faktor Pemindahan Kalor (F_R)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju energi berguna kolektor pelat datar berdasarkan iradiansi bidang miring dan suhu fluida masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menggunakan faktor F_R dan persamaan energi berguna untuk menilai kinerja termal kolektor pada berbagai titik kerja.</p>
  <h4>Poin bahasan</h4><p>Persamaan dasar Q_u = A_c * F_R * [G_T*(tau*alpha) - U_L*(T_i - T_a)]; arti fisik F_R sebagai perbandingan energi berguna aktual terhadap kondisi seluruh pelat di T_i; suhu stagnasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_u = daya termal berguna (W); A_c = luas apertur kolektor (m^2); F_R = heat removal factor (-); T_i = suhu fluida masuk (C); T_a = suhu ambient (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) siapkan parameter F_R*(tau*alpha) dan F_R*U_L; (2) hitung suku optik minus suku rugi termal; (3) kalikan A_c untuk mendapat Q_u dan efisiensi eta_c = Q_u / (A_c*G_T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk A_c = 2,0 m^2, F_R = 0,82, (tau*alpha) = 0,80, U_L = 4,5 W/(m^2 K), G_T = 850 W/m^2, T_i = 35 C, T_a = 28 C: Q_u = 2,0*0,82*(680 - 31,5) = 1.063,5 W dan eta_c = 62,56%. Latihan: hitung Q_u jika T_i naik menjadi 65 C.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kondisi tunak (steady-state); kapasitas termal transien saat awan lewat tidak dihitung di persamaan dasar. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menggunakan (tau*alpha) dan U_L dari Bab 3; dibandingkan dengan performa tabung vakum pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu fluida keluar T_o atau rata-rata T_m dalam rumus berbasis F_R alih-alih suhu masuk T_i.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Sirip Penyerap (Fin Efficiency) dan Konfigurasi Pipa</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perpindahan panas dari pelat tipis menuju pipa tembaga riser dengan jarak pitch tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung faktor efisiensi sirip F dan efisiensi kolektor F&#x27; untuk mengoptimalkan ketebalan pelat serta jarak antar-pipa.</p>
  <h4>Poin bahasan</h4><p>Model sirip satu dimensi di antara dua pipa sejajar; koefisien kontak las ultrasonik/laser vs klem mekanis; pengaruh diameter pipa D, jarak W, dan konduktivitas termal k pelat tembaga vs aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>F = tanh[m*(W-D)/2] / [m*(W-D)/2]; m = akar(U_L / (k * delta_p)); delta_p = tebal pelat absorber (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: (1) tentukan m dari U_L, k, dan tebal pelat; (2) hitung parameter sirip m*(W-D)/2; (3) peroleh F dan evaluasikan dampaknya pada F&#x27; serta F_R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat tembaga (k = 385 W/m K) tebal 0,4 mm dengan U_L = 4,5 W/(m^2 K) menghasilkan m = 5,41 m^-1; pada W = 120 mm, D = 10 mm, nilai F mendekati 0,97. Latihan: bandingkan F bila pelat diganti aluminium (k = 205 W/m K) tebal 0,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keretakan sambungan akibat ekspansi termal siklik (lihat keandalan Subbab 4E). Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri fisik pelat dengan parameter F_R pada Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi kontak pada pelat yang hanya dijepit paksa tanpa pengelasan kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Susunan Aliran Paralel (Harp) vs Serpentine dan Penurunan Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan distribusi debit, risiko penyumbatan udara, dan kebutuhan daya pompa antara susunan riser sejajar dan pipa zig-zag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih pola aliran berdasarkan laju aliran massa dan kerugian tekan yang diizinkan pada pompa sirkulasi.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi harp/header-riser (pressure drop rendah, cocok termosifon); serpentine (tanpa risiko aliran tak merata, pressure drop lebih tinggi); aturan debit standar uji 0,02 kg/(s m^2).</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot = laju aliran massa (kg/s); Delta_p = rugi tekan gesekan Darcy–Weisbach (Pa); P_pump = m_dot * Delta_p / (rho * eta_pump).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan laju aliran total dari m_dot/A_c; (2) hitung kecepatan dalam pipa riser; (3) hitung rugi tekan dan pastikan tidak memicu kavitasi maupun pompa boros daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kolektor 2 m^2 pada debit uji 0,02 kg/(s m^2) membutuhkan m_dot = 0,04 kg/s (2,4 L/menit). Susunan harp berpipa 8 mm menjaga kecepatan tetap laminar rendah. Latihan: hitung kenaikan Delta_p jika 4 kolektor dirangkai seri bukannya paralel.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lengkap jaringan pipa bangunan multi-lantai merujuk Bab 6 dan buku mekanika fluida terpisah. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi rancangan sirkuit kolektor Bab 6A dan pilihan sistem termosifon vs forced circulation.</p>
  <h4>Kesalahan umum</h4><p>Merangkai terlalu banyak kolektor pelat datar secara seri sehingga suhu akhir tinggi menurunkan F_R kolektor ujung.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Efisiensi Standar ISO 9806 dan Parameter Uji</h3></summary>
  <p><strong>Catatan:</strong> Membaca parameter uji a_0, a_1, dan a_2 dari sertifikat pengujian kolektor termal komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memplot kurva efisiensi kolektor terhadap suhu tereduksi T_m* dan menentukan titik persilangan kinerja.</p>
  <h4>Poin bahasan</h4><p>Parameter optik nol-rugi eta_0 (a_0); koefisien rugi linear a_1 (W/m^2 K) dan kuadratik a_2 (W/m^2 K^2); suhu tereduksi (T_m - T_a)/G_T; perbedaan basis luas kotor (gross) vs apertur.</p>
  <h4>Definisi &amp; notasi</h4><p>eta = eta_0 - a_1 * [(T_m - T_a)/G_T] - a_2 * [(T_m - T_a)^2 / G_T].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan basis luas yang tertera pada lembar uji seragam; (2) hitung suhu tereduksi T_m* = (T_m - T_a)/G_T; (3) substitusikan nilai a_0, a_1, a_2 untuk memperoleh efisiensi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kolektor dengan eta_0 = 0,78, a_1 = 3,8, a_2 = 0,012 pada T_m* = 0,04 K m^2/W dan G_T = 800 W/m^2 memberi eta = 0,78 - 0,152 - 0,015 = 0,613 (61,3%). Latihan: tentukan T_m* stagnasi (eta = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kalibrasi pengujian quasi-dynamic ISO 9806 di laboratorium akreditasi. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk membandingkan pelat datar dengan tabung vakum di Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi basis luas apertur satu merek dengan basis luas kotor (gross) merek lain secara langsung.</p>
  </details>
  <details>
  <summary><h3>E. Stagnasi, Overheating, Pembekuan, dan Ketahanan Material</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi kondisi kegagalan ketika aliran pompa terhenti pada terik matahari penuh atau saat malam bersuhu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung suhu stagnasi maksimum dan memilih fluida serta katup pengaman sesuai batas desain.</p>
  <h4>Poin bahasan</h4><p>Suhu stagnasi 160–210 C pada pelat datar selektif; penguapan fluida kerja dan lonjakan tekanan; degradasi seal EPDM/silikon; risiko pembekuan di dataran tinggi Dieng/Puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>T_stag = T_a + G_T * (tau*alpha) / U_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan kondisi ekstrem G_T = 1.000 W/m^2 dan T_a = 38 C; (2) hitung T_stag; (3) pastikan insulasi, solder pipa, dan katup PRV tahan di atas suhu tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan (tau*alpha) = 0,80 dan U_L = 4,5 W/(m^2 K), T_stag = 38 + 800/4,5 = 215,8 C pada kondisi tanpa aliran. Latihan: identifikasi alasan solder timah biasa tidak aman pada pelat selektif modern.</p>
  <h4>Batas Cakupan</h4><p>Desain detail katup pelepas tekanan uap mengikuti kode bejana tekan terpisah. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi perhatian utama saat memilih sistem tangki tertutup bertekanan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa PVC atau isolasi busa standar di dekat outlet kolektor yang mudah meleleh saat pemadaman listrik memicu stagnasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kolektor Tabung Vakum (Evacuated Tube Collector)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknologi tabung kaca ganda vakum dan heat pipe untuk mencapai suhu kerja 70–150 C dengan rugi termal sangat rendah.</p>
  <details>
  <summary><h3>A. Arsitektur Tabung Kaca Ganda Vakum dan Heat Pipe</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tipe direct-flow (U-tube) dan heat pipe berprinsip kondensasi–evaporasi dalam tabung vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan mekanisme dioda termal pada heat pipe dan cara penggantian tabung rusak tanpa menguras tangki.</p>
  <h4>Poin bahasan</h4><p>Tabung kaca borosilikat ganda dengan ruang vakum &lt; 5x10^-3 Pa; penyerap selektif di dinding luar tabung dalam; getter barium indikator kehilangan vakum; kondensor kering heat pipe.</p>
  <h4>Definisi &amp; notasi</h4><p>p_vac &lt; 5e-3 Pa; T_op = 60–150 C; Q_hp = m_dot_v * h_fg (perpindahan kalor laten dalam heat pipe).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemilihan tipe: (1) periksa kemiringan minimum heat pipe (umumnya &gt;= 15–20 deg agar kondensat kembali turun); (2) pastikan pasta termal diaplikasikan pada soket kondensor kering; (3) verifikasi indikator warna getter putih vs perak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atap datar tropis dengan sudut 10 deg, heat pipe gagal mengembalikan cairan kerja dengan baik sehingga tipe U-tube atau kolektor berpenyangga miring wajib dipilih. Latihan: bandingkan keunggulan perawatan heat pipe pada instalasi hotel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia fluida kerja heat pipe bertekanan tinggi untuk aplikasi di atas 200 C. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koleksi teknologi kolektor termal setelah pelat datar Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang kolektor heat pipe secara mendatar (0 deg) sehingga fluida kerja terkumpul di ujung atas dan memicu dry-out.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kuantitatif Pelat Datar vs Tabung Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suhu silang (crossover point) saat efisiensi tabung vakum melampaui kolektor pelat datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung selisih daya berguna Q_u pada suhu kerja rendah (40 C), menengah (75 C), dan tinggi (110 C).</p>
  <h4>Poin bahasan</h4><p>Trade-off antara eta_0 lebih tinggi pada FPC dan a_1 sangat rendah pada ETC; perbandingan harga per m^2 apertur; performa pada langit berawan dan angin kencang.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_FPC vs eta_ETC pada nilai (T_m - T_a)/G_T yang sama; titik silang T_m*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan persamaan Q_u = A_c*F_R*[G_T*(tau*alpha) - U_L*(T_i - T_a)]; (2) evaluasi kedua kolektor pada kondisi G_T = 850 W/m^2, T_a = 28 C, T_i = 75 C; (3) bandingkan hasil energi per luas apertur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T_i = 75 C, T_a = 28 C, G_T = 850 W/m^2, A_c = 2,0 m^2: ETC (F_R=0,78, tau*alpha=0,76, U_L=1,4) menghasilkan Q_u = 905,1 W (eta 53,24%), mengungguli FPC standar yang anjlok tajam di suhu tersebut. Latihan: hitung titik silang antara FPC (eta_0=0,78, a_1=3,8) dan ETC (eta_0=0,68, a_1=1,4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan umur pakai mekanis kaca borosilikat terhadap hujan es di wilayah subtropis. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kurva ISO 9806 dari Bab 4D; memandu pemilihan teknologi pemanas air proses pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih ETC secara otomatis untuk kolam renang bersuhu 28 C padahal FPC tanpa kaca atau kaca tunggal jauh lebih efisien dan murah.</p>
  </details>
  <details>
  <summary><h3>C. Reflektor CPC dan Penguatan Radiasi Baur pada Tabung</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran reflektor Compound Parabolic Concentrator di bawah deretan tabung vakum untuk menaikkan tangkapan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio penerimaan geometrik dan memantau dampak degradasi reflektor aluminium di luar ruang.</p>
  <h4>Poin bahasan</h4><p>Pola cahaya melengkung pada silinder penyerap; efek IAM transversal &gt; 1,0 akibat refleksi samping; korosi dan kotoran pada cermin CPC; jarak antar-tabung optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>C_g = A_a / A_r (rasio konsentrasi geometrik, biasanya 1,0–1,4 untuk ETC non-pelacak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi sudut IAM transversal dan longitudinal dari kurva uji; (2) periksa pengaruh bayangan antar-tabung pada sudut pagi dan sore; (3) jadwalkan pembersihan reflektor bersama tabung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sudut datang transversal 45 deg, kolektor tabung dengan jarak renggang dapat mencatat K_tau_alpha transversal sekitar 1,10–1,25 berkat tangkapan sisi silinder. Latihan: jelaskan efek penumpukan debu di palung reflektor CPC terhadap penurunan Q_u.</p>
  <h4>Batas Cakupan</h4><p>Optika CPC pelacakan penuh untuk CSP berada di Bab 12. Sumber: Duffie et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri datang Bab 1D dengan kepekaan sudut tabung vakum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus luas proyeksi datar tunggal tanpa memperhitungkan koefisien IAM dua sumbu.</p>
  </details>
  <details>
  <summary><h3>D. Kehilangan Vakum, Thermal Shock, dan Perawatan Manifold</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mode kegagalan khas kolektor tabung vakum di lingkungan tropis lembap dan pesisir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan prosedur diagnosis visual getter dan pengisian fluida aman tanpa memicu keretakan kaca.</p>
  <h4>Poin bahasan</h4><p>Retak akibat thermal shock saat air dingin masuk ke tabung panas kosong; indikasi hilangnya vakum (barium berubah putih susu); korosi pipa header tembaga akibat air keras/garam; penggantian O-ring silikon.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_shock &gt; 150 C (batas kritis kaca borosilikat panas terkena air dingin).</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP pengisian: (1) tutup terpal seluruh tabung sebelum pengisian pertama atau perawatan; (2) lakukan pengisian pagi hari saat suhu kolektor di bawah 50 C; (3) uji tekanan header perlahan sesuai batas pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengisian air 27 C pada pukul 12.00 siang ke manifold kering berpotensi memicu kejutan termal dan pecahnya beberapa tabung sekaligus. Latihan: susun daftar tanda dini hilangnya vakum pada 10 tabung tanpa membongkar sistem.</p>
  <h4>Batas Cakupan</h4><p>Analisis patah mekanis akibat beban angin topan dirujuk ke standar struktur sipil terkait. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan instalasi aman pemanas air pada Bab 6 dan perawatan lapangan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membilas tabung yang sedang menyengat terik siang hari dengan selang air dingin bertekanan.</p>
  </details>
  <details>
  <summary><h3>E. Standar Kinerja dan Pemilihan Header untuk Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menilai kebutuhan isolasi manifold dan sambungan mekanis saat ETC dioperasikan di atas 90 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rugi panas pipa header dan mencegah panas terbuang percuma di luar tabung vakum.</p>
  <h4>Poin bahasan</h4><p>Rugi panas header sebagai penyumbang utama penurunan efisiensi array besar; pemilihan insulasi wol mineral tahan 250 C; sambungan flare/compression logam dibanding karet biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_loss_hdr = U_pipe * pi * D * L * (T_f - T_a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur panjang header terbuka dan sambungan tee; (2) hitung U_pipe insulasi tebal 50 mm; (3) pastikan Q_loss_hdr &lt; 3–5% dari total daya array.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Header sepanjang 6 m berdiameter luar insulasi 120 mm pada T_f = 90 C dan T_a = 30 C dapat melepas ~120 W jika insulasi menipis atau lembap. Latihan: hitung rasio rugi header terhadap daya 5 buah kolektor ETC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perpipaan uap bertekanan ASME B31.1 secara menyeluruh. Sumber: Duffie et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju perancangan sistem pemanas air industri dan uap proses pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan katup penguras dan tee header tanpa pembungkus insulasi sehingga menjadi jembatan termal besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aplikasi Pemanas Air Domestik dan Uap Proses Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kinerja kolektor termal menjadi sistem terpadu dengan tangki penyimpanan berlapis, pompa sirkulasi, penukar kalor, dan uap proses.</p>
  <details>
  <summary><h3>A. Sistem Termosifon vs Sirkulasi Paksa (Forced Circulation)</h3></summary>
  <p><strong>Catatan:</strong> Memilih arsitektur sirkulasi fluida berdasarkan kapasitas tangki, estetika atap, dan kemudahan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung gaya apung termosifon dan membedakannya dengan desain kontrol diferensial pompa.</p>
  <h4>Poin bahasan</h4><p>Prinsip beda densitas air panas–dingin pada termosifon; ketinggian minimum dasar tangki di atas puncak kolektor (300–500 mm); sirkulasi paksa dengan pengontrol delta-T (ON 7 K, OFF 3 K); katup anti-balik malam.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_p_buoy = g * (rho_cold - rho_hot) * H_eff (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek apakah tangki boleh diletakkan di atap; (2) hitung beda tekanan apung untuk termosifon; (3) bila tangki di dalam bangunan, pilih sirkulasi paksa dengan pompa rendah watt dan controller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beda suhu 25 K (rho_cold = 996,5 kg/m^3, rho_hot = 988,0 kg/m^3) dengan tinggi efektif 1,2 m menghasilkan gaya apung Delta_p = 9,81 * 8,5 * 1,2 = 100 Pa. Latihan: jelaskan mengapa pipa riser termosifon harus menanjak kontinu tanpa lekukan U terbalik.</p>
  <h4>Batas Cakupan</h4><p>Desain struktur atap menahan beban tangki penuh air mengikuti standar beban bangunan setempat. Sumber: Duffie et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menggunakan profil aliran kolektor dari Bab 4C dan prinsip ETC Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan tangki termosifon sejajar kolektor sehingga terjadi sirkulasi balik malam hari yang mendinginkan air.</p>
  </details>
  <details>
  <summary><h3>B. Ukuran Tangki Penyimpanan Berstratifikasi dan Beban Air Panas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume tangki dan energi harian untuk memenuhi permintaan air panas domestik atau hotel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan kebutuhan energi MJ/hari serta rasio luas kolektor terhadap volume tangki penyimpanan.</p>
  <h4>Poin bahasan</h4><p>Beban air panas domestik (150–300 L/hari rumah tangga, 40–60 L/kamar hotel); stratifikasi termal dalam tangki vertikal; anoda magnesium anti-korosi; rugi panas tangki standby.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_hw = m_w * c_p * (T_set - T_cold); c_p = 4.186 J/(kg K); rasio umum 50–80 L tangki per m^2 kolektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kebutuhan massa air panas harian; (2) hitung Q_hw dalam MJ dan kWh; (3) tentukan luas kolektor berdasarkan fraksi surya target (60–80%) dan volume tangki vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rumah tangga butuh 150 kg air/hari dari 27 C ke 55 C: Q_hw = 150 * 4.186 * 28 = 17,58 MJ/hari (4,88 kWh/hari). Dengan energi berguna kolektor 2,5 kWh/(m^2 hari), diperlukan ~2,0 m^2 kolektor dan tangki 150 L. Latihan: hitung luas kolektor untuk wisma 12 kamar (600 L/hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan simulasi dinamis tahunan TRNSYS lapis demi lapis. Sumber: Duffie et al. (2020), Bab 8 &amp; 12.</p>
  <h4>Keterkaitan</h4><p>Didasarkan pada Q_u kolektor Bab 4A dan ketersediaan GHI Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Memilih tangki berdiameter lebar dan pendek yang merusak stratifikasi termal akibat pencampuran aliran masuk.</p>
  </details>
  <details>
  <summary><h3>C. Penukar Kalor Tidak Langsung dan Fluida Anti-Beku</h3></summary>
  <p><strong>Catatan:</strong> Merancang koil penukar kalor internal atau plate heat exchanger untuk memisahkan fluida kolektor dari air konsumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung penalti suhu akibat efektivitas penukar kalor serta kebutuhan pemeliharaan anti-kerak.</p>
  <h4>Poin bahasan</h4><p>Sistem terbuka langsung vs tertutup tidak langsung; fluida glikol propilena ramah pangan; penurunan efisiensi kolektor akibat kenaikan T_i sebesar Delta_T_hx; faktor modifikasi penukar kalor F_R&#x27;/F_R.</p>
  <h4>Definisi &amp; notasi</h4><p>epsilon_hx = Q_act / Q_max; F_R&#x27;/F_R = 1 / [1 + (A_c*F_R*U_L / (m_dot*c_p)_c) * ((m_dot*c_p)_c / (epsilon_hx*C_min) - 1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek kesadahan air lokal; (2) bila air keras/asam atau berisiko beku, gunakan sistem tidak langsung; (3) pastikan efektivitas epsilon_hx &gt;= 0,65–0,80.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan penukar kalor dengan epsilon_hx = 0,70 umumnya menurunkan faktor pemindahan kalor sekitar 3–6% dibanding sirkuit langsung, namun mencegah penyumbatan kerak kalsium di pipa kolektor. Latihan: hitung suhu masuk kolektor bila suhu bawah tangki 40 C dan beda dekatan penukar kalor 7 C.</p>
  <h4>Batas Cakupan</h4><p>Desain rinci penukar kalor pelat mengikuti buku perpindahan kalor industri. Sumber: Duffie et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan kolektor Bab 4E dan ETC Bab 5D pada kualitas air buruk.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan etilena glikol beracun pada koil tunggal tanpa perlindungan dinding ganda untuk air minum.</p>
  </details>
  <details>
  <summary><h3>D. Uap Proses Industri Suhu Menengah (SHIP) 80–180 C</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi potensi pemanas surya industri untuk tekstil, makanan–minuman, pengeringan, dan pra-pemanasan boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan titik integrasi panas surya (supply vs process level) dan mengestimasi penghematan bahan bakar fosil.</p>
  <h4>Poin bahasan</h4><p>Kategori suhu Solar Heat for Industrial Processes (SHIP); integrasi ke air umpan boiler (feedwater preheating); tangki flash steam; penghematan solar/gas alam dan penurunan emisi CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>M_fuel_saved = Q_solar_annual / (eta_boiler * LHV_fuel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi beban panas harian industri dan profil jam kerja; (2) pilih titik masuk suhu terendah agar efisiensi kolektor maksimal; (3) hitung penghematan bahan bakar tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem surya memasok 200 MWh_th/tahun ke air umpan boiler (eta = 82%) berbahan bakar gas (LHV = 10,5 kWh/m^3): penghematan gas mencapai 200.000 / (0,82*10,5) = 23.229 m^3/tahun. Latihan: tentukan jenis kolektor (FPC, ETC, atau PTC) untuk proses pencelupan tekstil 110 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan boiler utama dan kontrol pembakaran. Sumber: Duffie et al. (2020), Bab 14.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi dari kolektor statis menuju teknologi konsentrator di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan panas surya langsung ke jalur uap utama 180 C dengan kolektor pelat datar yang efisiensinya mendekati nol.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Legionella, Scalding, dan Metode Fraksi Surya f-Chart</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keamanan kesehatan pengguna air panas serta memperkirakan kontribusi surya tahunan secara sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan batas suhu higienis dan menggunakan konsep dasar fraksi surya f-Chart.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan bakteri Legionella pada 25–45 C dan kebutuhan pemanasan berkala &gt;= 60 C; katup pencampur termostatik (TMV) mencegah luka bakar &gt; 50 C; variabel tak berdimensi X (rugi) dan Y (serapan) f-Chart.</p>
  <h4>Definisi &amp; notasi</h4><p>X = A_c*F_R&#x27;*U_L*(T_ref - T_a)*Delta_t / L; Y = A_c*F_R&#x27;*(tau*alpha)_n*H_T*N / L; T_ref = 100 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) atur pemanas bantu agar tangki mencapai 60 C minimal mingguan; (2) pasang TMV pada distribusi menuju pancuran 40–45 C; (3) hitung X dan Y bulanan untuk menilai fraksi beban surya f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila beban bulanan L = 540 MJ, energi surya diserap menghasilkan Y = 0,85 dan rugi menghasilkan X = 1,40, fraksi surya bulanan umumnya berkisar 65–72% (sisanya dipasok heater bantu). Latihan: jelaskan bahaya mengatur termostat tangki secara permanen di 40 C.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi resmi f-Chart menggunakan tabel atau perangkat lunak EES/SAM. Sumber: Duffie et al. (2020), Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menutup segmen termal non-konsentrasi (Bab 3–6) sebelum beralih ke fotovoltaik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasok air 65 C langsung dari tangki tanpa katup pencampur termostatik ke kamar mandi umum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur Sel dan Modul Fotovoltaik (Silikon Kristalin &amp; Thin-Film)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja makroskopik teknologi modul surya komersial tanpa mendalami fisika semikonduktor teoretis tingkat lanjut.</p>
  <details>
  <summary><h3>A. Klasifikasi Teknologi Modul: Mono-Si, Poly-Si, PERC, TOPCon, dan HJT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi komersial, koefisien suhu, dan tren industri modul silikon kristalin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih teknologi modul yang tepat berdasarkan luas atap terbatas, suhu ambient tropis, dan anggaran.</p>
  <h4>Poin bahasan</h4><p>Silikon monokristalin vs polikristalin; evolusi BSF, PERC (efisiensi 20–21,5%), n-type TOPCon (22–23%), dan HJT (22,5–23,5%); keunggulan degradasi LID/LeTID rendah pada sel tipe-n.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_mod = P_max / (A_mod * 1.000 W/m^2); P_max dalam Wp, A_mod dalam m^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kerapatan daya modul Wp/m^2; (2) periksa koefisien suhu daya gamma_Pmp (%/C); (3) pilih modul dengan koefisien suhu lebih rendah untuk atap tropis panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul 550 Wp berukuran 2,278 m x 1,134 m (luas 2,583 m^2) memiliki efisiensi STC 550 / 2.583 = 21,29%. Pada suhu tinggi, modul HJT (gamma = -0,26%/C) kehilangan daya lebih kecil dibanding PERC (-0,35%/C). Latihan: hitung luas atap yang dibutuhkan untuk 11 kWp memakai modul 400 Wp (1,95 m^2) vs 550 Wp (2,58 m^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan transpor pembawa muatan p-n junction (cakupan Bidang 03 Fisika dan Bidang 04 Kelistrikan). Sumber: Duffie et al. (2020), Bab 23; Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menentukan karakteristik modul untuk pemodelan I–V Bab 8 dan pemilihan sistem atap Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih modul semata-mata dari harga Rp/Wp tanpa memeriksa degradasi tahunan dan koefisien suhu di daerah panas.</p>
  </details>
  <details>
  <summary><h3>B. Teknologi Thin-Film: CdTe, CIGS, dan Amorphous Silicon</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelebihan dan batas penerapan modul lapis tipis pada suhu tinggi, spektrum lembap, dan skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan performa modul CdTe/CIGS terhadap silikon kristalin serta persyaratan daur ulang akhirnya.</p>
  <h4>Poin bahasan</h4><p>Struktur deposisi tipis di atas kaca; koefisien suhu sangat baik (CdTe sekitar -0,21 hingga -0,25%/C); respons spektral kelembapan; isu ketersediaan bahan langka dan pengelolaan limbah akhir masa pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_thin_film ~ 16–19%; efisiensi kebutuhan lahan lebih luas per MWp dibanding mono-Si.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: (1) periksa luas lahan tersedia; (2) bandingkan koefisien suhu di lokasi gurun/tropis sangat panas; (3) pastikan pemasok memiliki program daur ulang modul CdTe resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk proyek 10 MWp, efisiensi 18% membutuhkan ~11% luas bidang modul lebih besar dibanding modul 20%, tetapi dapat menutup kerugian akibat koefisien suhu rendah. Latihan: sebutkan dua kondisi lingkungan saat modul thin-film memberi hasil kWh/kWp lebih tinggi dari mono-Si lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis kimia semikonduktor kadmium atau selenida. Sumber: Messenger &amp; Ventre (2017), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan teknologi modul sebelum perakitan listrik di Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan pelepasan aman dan daur ulang modul kadmium pada akhir masa guna 25 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Modul Bifasial dan Pengaruh Albedo Tanah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan energi sisi belakang (bifacial gain) berdasarkan ketinggian pemasangan dan pantulan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan parameter bifaciality factor dan tata letak rangka bebas bayangan belakang.</p>
  <h4>Poin bahasan</h4><p>Konstruksi kaca–kaca (dual glass); bifaciality factor (70–85%); pengaruh tinggi ground clearance, pitch baris, dan albedo permukaan (kerikil putih, beton terang, atap membran).</p>
  <h4>Definisi &amp; notasi</h4><p>G_rear_eff = G_rear * phi_bifacial; P_total = P_front * (1 + Bifacial_Gain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan tidak ada rel baja tepat menutupi sel belakang; (2) angkat tepi bawah modul &gt;= 0,8–1,0 m dari tanah pada skala utilitas; (3) terapkan albedo terukur untuk menghitung gain 5–12%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tanah berumput (albedo 0,20) dan ketinggian 0,8 m, bifacial gain berkisar 5–8%; di atas permukaan kerikil terang (albedo 0,40), gain bisa naik ke 10–14%. Latihan: jelaskan mengapa modul bifasial di atap seng menempel rapat (flush mount) tidak memberi gain berarti.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ray-tracing 3D bayangan belakang dilakukan di perangkat lunak PVsyst/bifacial_radiance. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep albedo Subbab 2D dan tata letak baris Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bifacial gain 20% pada modul yang dipasang rapat 10 cm di atas atap aspal gelap.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Fisik Modul: Glass, Encapsulant, Backsheet, dan Junction Box</h3></summary>
  <p><strong>Catatan:</strong> Memahami lapisan pelindung mekanis yang menentukan ketahanan modul terhadap korosi garam, kelembapan, dan PID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca spesifikasi sertifikasi lingkungan (IEC 61701, IEC 62716) saat memilih modul untuk wilayah pesisir Indonesia.</p>
  <h4>Poin bahasan</h4><p>Kaca tempered 3,2 mm (atau 2x2,0 mm dual glass); enkapsulan EVA vs POE (tahan lembap/PID lebih baik); backsheet TPT/PVDF; rangka aluminium anodized; konektor MC4 dan rating IP67/IP68 junction box.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 61215 (kualifikasi desain); IEC 61730 (keselamatan listrik); IEC 61701 (korosi kabut garam); IP68.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi jarak lokasi proyek dari pantai (&lt; 500 m wajib kelas korosi berat IEC 61701); (2) pilih enkapsulan POE pada daerah lembap tinggi; (3) periksa sertifikat pencocokan merek konektor MC4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasangan modul di pulau pesisir NTT dengan kelembapan tinggi rentan mengalami delaminasi dan PID jika memakai EVA kualitas rendah serta backsheet yang mudah terhidrolisis. Latihan: sebutkan alasan tidak mencampur konektor MC4 dari dua pabrikan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia polimer enkapsulan tingkat laboratorium. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan dan pemeliharaan lapangan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel DC luar ruang non-UV resistant sehingga isolasi retak dalam 2–3 tahun paparan matahari.</p>
  </details>
  <details>
  <summary><h3>E. Konfigurasi Half-Cut Cell, Multi-Busbar, dan Dioda Bypass</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan penurunan rugi resistansi I^2R dan ketahanan terhadap bayangan parsial melalui desain sel terbelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menganalisis aktivasi dioda bypass ketika satu sel tertutup bayangan dan efek hotspot termal.</p>
  <h4>Poin bahasan</h4><p>Pemotongan sel menjadi setengah arus (rugi I^2R turun seperempat); 3 sub-string paralel dengan 3 dioda bypass; arsitektur twin-half yang mempertahankan 50% daya saat separuh bawah modul terbayang.</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss = I^2 * R; membagi arus I menjadi I/2 menurunkan rugi menjadi 0,25 kali nilai semula per segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan jumlah sel seri per dioda bypass (biasanya 24 sel atau 20 sel); (2) amati apakah bayangan atap memotong sejajar sisi panjang atau pendek modul; (3) pasang modul sesuai arah bayangan dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika bayangan tiang menutupi satu baris sel bawah pada modul full-cell, ketiga bagian bisa terpengaruh; pada modul half-cut vertikal, separuh modul masih dapat memproduksi 50% arus. Latihan: hitung tegangan kerja modul ketika 1 dari 3 dioda bypass aktif pada V_mp = 41 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis termal detail titik panas (hotspot) tingkat wafer di luar cakupan buku ini. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan bayangan dan kehilangan ketidaksesuaian (mismatch) pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira dioda bypass meningkatkan produksi energi bagian yang terbayang, padahal fungsinya hanya melindungi sel dari kerusakan hotspot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Karakteristik Listrik Makroskopik dan Pemodelan Kurva I–V</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku arus–tegangan modul fotovoltaik pada kondisi operasi nyata sebagai dasar perancangan rangkaian string dan pemilihan inverter.</p>
  <details>
  <summary><h3>A. Parameter STC vs NOCT/NMOT dan Kurva I–V / P–V</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan lembar data pabrikan untuk membedakan keluaran laboratorium terhadap kondisi lapangan sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca nilai I_sc, V_oc, I_mp, V_mp, P_max, dan Fill Factor (FF) pada kondisi STC maupun NMOT.</p>
  <h4>Poin bahasan</h4><p>Standar STC (1.000 W/m^2, T_sel = 25 C, AM1,5G); kondisi realistis NMOT/NOCT (800 W/m^2, T_a = 20 C, angin 1 m/s); kurva I–V dan P–V; definisi titik daya maksimum (MPP).</p>
  <h4>Definisi &amp; notasi</h4><p>FF = (V_mp * I_mp) / (V_oc * I_sc); P_max = V_mp * I_mp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca tabel STC dan NMOT pada datasheet; (2) hitung FF untuk mengecek kualitas modul (umumnya 0,76–0,83); (3) gunakan rasio P_NMOT/P_STC sebagai perkiraan awal penurunan daya lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul dengan V_oc = 49,8 V, I_sc = 13,98 A, V_mp = 41,9 V, I_mp = 13,13 A memberi P_max = 550,1 W dan FF = 550,1 / (49,8*13,98) = 0,790. Latihan: hitung efisiensi modul bila luasnya 2,58 m^2.</p>
  <h4>Batas Cakupan</h4><p>Model lima parameter rangkaian setara satu-dioda diselesaikan secara numerik di perangkat lunak, bukan manual. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk koreksi suhu sel pada Subbab 8B dan perancangan string Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya STC langsung untuk mengestimasi produksi kWh di lapangan tanpa penyesuaian suhu sel dan iradiansi.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Suhu Sel dan Iradiansi pada Daya Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu kerja sel fotovoltaik di atap tropis dan penurunan tegangan akibat suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan model NOCT serta koefisien suhu tegangan dan daya untuk mengevaluasi kehilangan panas.</p>
  <h4>Poin bahasan</h4><p>Suhu sel T_c = T_a + [(NOCT-20)/800]*G; tegangan V_oc turun drastis dengan suhu (beta ~ -0,27%/C) sementara arus I_sc naik sangat sedikit (alpha ~ +0,04%/C); efek daya bersih gamma ~ -0,35%/C.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rel = 1 + gamma * (T_c - 25); V_oc_max = V_oc_STC * [1 + beta * (T_min - 25)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) estimasi suhu ambient siang lokasi; (2) hitung T_c dari persamaan NOCT; (3) terapkan koefisien gamma untuk memperoleh daya riil modul; (4) gunakan T_min lokal untuk cek tegangan maksimum pagi dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada G = 900 W/m^2, T_a = 32 C, NOCT = 45 C: T_c = 32 + (25/800)*900 = 60,12 C. Dengan gamma = -0,0035/K, penurunan daya adalah -0,0035*(60,12 - 25) = -12,29% (P_rel = 0,8771). Latihan: hitung T_c jika ventilasi belakang buruk menambah +10 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model perpindahan kalor transien angin berhembus detik demi detik. Sumber: Duffie et al. (2020), Bab 23; Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih besar antara P_STC dan keluaran siang di Indonesia pada perhitungan PR Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ventilasi di bawah atap miring sehingga suhu sel menembus 70 C dan memicu derating daya di atas 15%.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Seri, Paralel, dan Ketidaksesuaian (Mismatch) Modul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan tegangan dan arus total saat modul dihubungkan menjadi string dan array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencegah arus balik dan kehilangan daya akibat perbedaan karakteristik atau orientasi dalam satu string.</p>
  <h4>Poin bahasan</h4><p>Hukum rangkaian seri (tegangan dijumlah, arus mengikuti terlemah) dan paralel (arus dijumlah, tegangan sama); toleransi binning pabrikan (positif +0/+5 W); larangan mencampur modul beda arah dalam satu MPPT.</p>
  <h4>Definisi &amp; notasi</h4><p>V_string = sum(V_i); I_string = min(I_i); I_array = sum(I_string_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kelompokkan modul dengan orientasi dan kemiringan identik dalam satu string; (2) pastikan arus I_sc tiap paralel seimbang; (3) gunakan pengaman sekring string jika ada &gt;= 3 string paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 modul identik (V_mp = 41,9 V, I_mp = 13,13 A) dirangkai seri menghasilkan V_mp_string = 419 V dan I_mp = 13,13 A (5,5 kWp). Jika 1 modul terbayang hingga arusnya turun ke 5 A tanpa bypass, seluruh string melorot ke 5 A. Latihan: hitung arus maksimum string paralel untuk 4 string.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlindungan arus lebih detail menurut NEC/PUIL (cakupan Bidang 04 Kelistrikan). Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Dasar penentuan jumlah modul minimum–maksimum per string pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan modul menghadap timur dan barat secara seri pada satu string sehingga kinerja dibatasi sisi yang kurang cahaya.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi Tahunan, LID, LeTID, dan PID</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi penurunan daya modul dari tahun pertama hingga akhir masa operasi 25–30 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membangun proyeksi energi jangka panjang dengan mempertimbangkan degradasi awal dan linear.</p>
  <h4>Poin bahasan</h4><p>Light-Induced Degradation (LID 1–2% tahun pertama pada p-type boron-doped); LeTID pada suhu tinggi; Potential Induced Degradation (PID) akibat tegangan tinggi ke ground; degradasi linear 0,4–0,55%/tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>P_n = P_0 * (1 - d_1) * (1 - d_lin)^(n-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pisahkan degradasi tahun 1 (d_1) dari laju linear tahunan (d_lin); (2) hitung kapasitas efektif pada tahun ke-10, 20, dan 25; (3) bandingkan garansi linear pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 10 kWp dengan d_1 = 2,0% dan d_lin = 0,45%/tahun menyisakan P_25 = 10 * 0,98 * (0,9955)^24 = 8,79 kWp (87,9%). Latihan: hitung P_25 jika menggunakan modul n-type dengan d_1 = 1,0% dan d_lin = 0,40%/tahun.</p>
  <h4>Batas Cakupan</h4><p>Detail elektrokimia pergerakan ion natrium pada kaca PID dirujuk ke literatur material. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung terhadap analisis hasil energi umur pakai dan pemeliharaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan produksi kWh tahun ke-25 sama persis dengan tahun ke-1 tanpa faktor degradasi.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Kurva I–V Lapangan dan Diagnostik Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan I–V curve tracer dan kamera termografi untuk membedakan masalah soiling, retak mikro, dan dioda rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca tanda khas penurunan kurva I–V guna mengisolasi kerusakan fisik modul di lokasi.</p>
  <h4>Poin bahasan</h4><p>Penurunan sumbu vertikal I_sc (soiling atau bayangan seragam); lekukan tangga (bayangan parsial/dioda bypass aktif); penurunan kemiringan dekat V_oc (kenaikan resistansi seri R_s/konektor longgar); perubahan kemiringan dekat I_sc (R_sh rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>R_s = resistansi seri (ohm); R_sh = resistansi paralel/shunt (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur iradiansi bidang miring dan suhu belakang modul saat uji; (2) rekam kurva I–V string; (3) translasi ke STC dan bandingkan pola penyimpangan dengan kurva acuan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva menunjukkan I_sc tetap normal tetapi kemiringan di sisi V_oc sangat landai (FF turun dari 0,79 ke 0,68) — gejala kuat konektor MC4 teroksidasi atau sambungan kotak hubung kendur. Latihan: identifikasi bentuk kurva saat satu dioda bypass hubung singkat permanen.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan lockout/tagout tegangan tinggi merujuk standar K3 listrik. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Mendukung audit komisioning serta O&amp;M rutin di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kurva I–V siang terik langsung dengan datasheet STC tanpa sensor iradiansi referensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Inverter, MPPT, dan Balance of System (BoS) — Perspektif Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada fungsi sistem, pencocokan daya string ke inverter, rugi kabel mekanis–termal, dan struktur penyangga tanpa masuk ke rangkaian elektronika daya internal.</p>
  <details>
  <summary><h3>A. Jenis Inverter: String, Mikroinverter, Sentral, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Memilih arsitektur inverter sesuai skala proyek, risiko bayangan parsial, dan kebutuhan baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi rasio keandalan, kemudahan penggantian unit, dan fleksibilitas MPPT.</p>
  <h4>Poin bahasan</h4><p>String inverter (umum untuk atap 3–100 kWp); mikroinverter (optimasi per modul, aman tegangan DC rendah); central inverter (skala utilitas &gt; 1 MWp); hybrid inverter dengan porta baterai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio DC/AC (ILR) = P_DC_array / P_AC_inverter (tipikal 1,10–1,30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa kompleksitas bayangan atap; (2) tentukan apakah ada kebutuhan cadangan baterai; (3) pilih kapasitas inverter dengan efisiensi Eropa (eta_EU) &gt;= 97%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array 5,5 kWp dipasangkan dengan string inverter 5,0 kW memberi ILR = 1,10 — menjaga clipping siang hari sangat kecil (&lt; 0,5%/tahun) sambil meningkatkan efisiensi inverter di pagi–sore. Latihan: jelaskan risiko menaikkan ILR di atas 1,45 di lokasi cerah stabil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi sakelar IGBT/MOSFET atau algoritma PWM internal (milik Bidang 04 Kelistrikan). Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menggunakan keluaran string Bab 8C; menjadi elemen penghitungan PR pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang inverter di luar ruang terkena terik matahari langsung sehingga mengalami derating suhu termal pada pukul 11.00–14.00.</p>
  </details>
  <details>
  <summary><h3>B. Pencocokan Tegangan String terhadap Jendela MPPT</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah modul minimum dan maksimum dalam satu string agar aman dan selalu berada pada rentang kerja optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan tegangan maksimum pagi dingin tidak merusak inverter dan tegangan panas siang tetap di atas V_MPPT_min.</p>
  <h4>Poin bahasan</h4><p>Batas V_max_input inverter (600 V / 1.000 V / 1.500 V); rentang tegangan MPPT; pengaruh suhu sel maksimum (+65 C) pada V_mp turun dan suhu minimum pagi (+15 C) pada V_oc naik.</p>
  <h4>Definisi &amp; notasi</h4><p>N_max = floor(V_DC_max / V_oc_cold); N_min = ceil(V_MPPT_min / V_mp_hot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung V_oc_cold pada T_min lokal; (2) hitung V_mp_hot pada T_c = 65 C; (3) peroleh batas jumlah modul seri N_min &lt;= N &lt;= N_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk modul V_oc = 49,8 V (beta = -0,27%/C), T_min = 15 C memberi V_oc_cold = 49,8*(1 + 0,027) = 51,14 V; inverter 1.000 V memberi N_max = floor(1.000/51,14) = 19 modul. Latihan: hitung N_min jika V_MPPT_min = 200 V dan V_mp_hot = 36,9 V.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan proteksi surja (SPD) dan grounding terinci dibahas dalam standar listrik PUIL/IEC 62548. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan koefisien suhu Bab 8B dengan keandalan operasi inverter Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menentukan jumlah modul seri menggunakan V_oc STC tanpa margin suhu dingin sehingga memicu overvoltage fault saat pagi cerah.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Penyangga (Mounting) dan Beban Angin Atap</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur mounting aluminium/baja galvanis yang tahan korosi dan tidak menyebabkan kebocoran atap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih sistem penetrasi rel atap miring vs ballast tanpa tembus untuk atap beton datar.</p>
  <h4>Poin bahasan</h4><p>Profil rel aluminium anodized 6005-T5; clamp tengah/ujung sesuai titik beban modul; kaki L dengan flashing EPDM anti-bocor; jarak bebas ventilasi &gt;= 100 mm di atas genteng/spandek; ballast beton atap datar.</p>
  <h4>Definisi &amp; notasi</h4><p>F_uplift = 0,5 * rho_air * v^2 * C_p * A_mod (gaya angkat angin dasar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi jenis penutup atap (spandek, genteng, beton); (2) pastikan posisi baut mengikat gording baja, bukan hanya pelat tipis; (3) sediakan celah pendinginan udara di bawah modul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan angin kencang 30 m/s (108 km/jam), tekanan dinamis mencapai 0,5 * 1,2 * 900 = 540 Pa; dengan C_p = 1,2 dan luas modul 2,58 m^2, gaya angkat potensial mendekati 1,67 kN per modul. Latihan: identifikasi keuntungan korosi bimetalik bila rel aluminium dipisahkan karet isolator dari rangka baja.</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur rangka baja skala utilitas memerlukan pengesahan insinyur sipil (Bidang 10). Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Memastikan modul tetap stabil pada orientasi dan jarak baris Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membaut penyangga langsung ke lembaran atap seng tipis tanpa menembus gording sehingga rawan tercabut angin puting beliung.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Daya Kabel DC/AC dan Proteksi Lingkungan BoS</h3></summary>
  <p><strong>Catatan:</strong> Menilai kebutuhan penampang kabel tembaga untuk menekan penurunan tegangan dan panas berlebih pada kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi rugi jatuh tegangan di bawah 1,5% sisi DC dan 2,0% sisi AC.</p>
  <h4>Poin bahasan</h4><p>Kabel surya berisolasi XLPE tahan UV ganda (EN 50618); resistivitas tembaga rho_cu = 0,0178 ohm mm^2/m pada 20 C; derating suhu di atap panas; tata kelola jalur kabel rapi dan bebas genangan air.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_V = (2 * L * I * rho) / A_kabel; persen_drop = (Delta_V / V_sys) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur jarak rute kabel dua arah (pulang–pergi); (2) hitung Delta_V pada arus kerja maksimum; (3) naikkan penampang kabel (4 mm^2 → 6 mm^2 → 10 mm^2) bila melebihi batas rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: String 419 V, arus 13,13 A, panjang satu arah 30 m memakai kabel tembaga 4 mm^2: Delta_V = (2*30*13,13*0,0178)/4 = 3,51 V atau 0,84% (memenuhi batas &lt;= 1,5%). Latihan: hitung ulang jika panjang rute 80 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen desain kelistrikan resmi berstandar PUIL 2020. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada efisiensi BoS dan kehilangan energi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kabel DC terbuka di atas lantai atap yang mudah tergenang hujan dan digigit hewan pengerat.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan Penyimpanan Baterai LiFePO4 (Tinjauan Sistem)</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran penyimpanan elektrokimia untuk menggeser beban malam dan menstabilkan jaringan mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kapasitas nominal baterai yang diperlukan berdasarkan kedalaman pelepasan (DoD) dan efisiensi bolak-balik.</p>
  <h4>Poin bahasan</h4><p>Keunggulan keamanan termal LiFePO4 dibanding asam timbal; kapasitas usable vs nominal (DoD 80–90%); efisiensi round-trip (88–94%); masa siklus 4.000–6.000 siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>E_batt_nom = E_load_night / (DoD * eta_rt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan beban malam hari dalam kWh; (2) tetapkan target otonomi hari; (3) bagi dengan DoD dan efisiensi bolak-balik baterai–inverter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban malam 8 kWh dengan baterai LiFePO4 (DoD = 0,85, eta_rt = 0,90) membutuhkan kapasitas nominal 8 / (0,85*0,90) = 10,46 kWh. Latihan: bandingkan kapasitas nominal yang dibutuhkan bila memakai baterai VRLA asam timbal (DoD = 0,50, eta_rt = 0,80).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia elektrolit sel baterai atau sistem manajemen BMS tingkat perangkat keras. Sumber: Masters (2004), ISBN 0-471-28060-7.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi komponen PV sebelum masuk ke perbandingan skala atap vs utilitas pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membeli kapasitas baterai sebesar tepat beban malam tanpa menghitung batas DoD dan rugi efisiensi inverter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan PLTS Atap (Rooftop) vs Skala Utilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kebutuhan lahan, arsitektur integrasi, serta tantangan mekanis antara PLTS rumah tangga/komersial atap dengan ladang surya skala megawatt.</p>
  <details>
  <summary><h3>A. Arsitektur PLTS Atap Rumah Tangga dan Komersial–Industri (C&amp;I)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi desain sistem atap terhubung jaringan untuk mengurangi tagihan puncak siang gedung atau pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio swa-konsumsi dan kapasitas maksimum atap berbasis luas bersih tanpa bayangan.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi on-grid export-limited (zero-export) vs net-billing; profil beban siang pabrik tekstil/dingin yang selaras kurva surya; batas beban mati struktural atap baja ringan (15–20 kg/m^2).</p>
  <h4>Definisi &amp; notasi</h4><p>P_roof_max = (A_eff / A_mod) * P_mod; SCF = E_self_consumed / E_pv_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur luas bersih atap dikurangi jalur jalan perawatan 0,6 m dan bukaan ventilasi; (2) periksa kekuatan struktur atap terhadap beban mati modul+rel; (3) cocokkan kapasitas terhadap beban siang minimum agar curtailment minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atap gudang bersih 500 m^2 dengan modul 550 Wp (2,58 m^2, berat 28 kg) memuat sekitar 150–160 modul (~82–88 kWp) setelah menyisakan akses jalan inspeksi dan beban mati ~14 kg/m^2. Latihan: jelaskan mengapa rumah tanpa beban siang memerlukan baterai atau skema ekspor untuk memaksimalkan pemanfaatan energi.</p>
  <h4>Batas Cakupan</h4><p>Analisis tarif dan keekonomian payback proyek merujuk Buku 35. Sumber: Masters (2004), ISBN 0-471-28060-7.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pemilihan komponen Bab 7–9 ke lingkungan instalasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menutupi 100% luas atap seng tanpa menyisakan jalur akses pembersihan dan pemadam kebakaran.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Lahan PLTS Skala Utilitas (Ground-Mounted)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan lahan kotor, kerapatan daya MWp/hektar, serta tata letak jalan akses dan gardu trafo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan luas lahan proyek fixed-tilt near-equator dan memilih fondasi tiang pancang yang sesuai jenis tanah.</p>
  <h4>Poin bahasan</h4><p>Kerapatan daya fixed-tilt 1,2–1,4 ha/MWp di lintang dekat khatulistiwa; fondasi driven pile baja galvanis vs ballast beton di tanah berbatu/eks-tambang; drainase pencegah erosi dan pagar keliling.</p>
  <h4>Definisi &amp; notasi</h4><p>A_land = P_MWp * (1,2 s.d. 1,4) hektar; GCR = L_mod / pitch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) lakukan survei topografi kemiringan (&lt; 5–8 deg ideal untuk biaya tanah); (2) hitung GCR dan jarak antar-baris bebas bayangan; (3) tambahkan 15–20% lahan untuk jalan akses, substation, dan buffer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTS utilitas 10 MWp fixed-tilt membutuhkan sekitar 13,0 ha lahan kotor (termasuk jalan dan rumah inverter) dan dapat memproduksi sekitar 14.016 MWh/tahun pada PSH 4,8 jam dan PR 0,80. Latihan: bandingkan kebutuhan lahan jika kemiringan dinaikkan dari 10 deg ke 25 deg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geoteknik uji tarik tiang pancang (cakupan Bidang 10 Teknik Sipil). Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan orientasi dan jarak baris Bab 13 dengan skala lahan besar.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas lahan hanya dari penjumlahan luas panel tanpa memperhitungkan jarak bayangan dan ruang manuver truk.</p>
  </details>
  <details>
  <summary><h3>C. PLTS Terapung (Floating PV) di Waduk dan Tambak</h3></summary>
  <p><strong>Catatan:</strong> Menilai keuntungan pendinginan air terhadap efisiensi modul serta tantangan mekanis penambatan (mooring) di perairan Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan peningkatan daya akibat suhu sel lebih rendah terhadap risiko korosi kelembapan tinggi dan fluktuasi muka air.</p>
  <h4>Poin bahasan</h4><p>Pontoon HDPE tahan UV; keuntungan pendinginan mikroklimat (2–5% lebih banyak kWh dibanding darat); pengurangan evaporasi waduk; sistem jangkar tepi/dasar mengikuti pasang surut waduk.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_water ~ -5 hingga -10 C relatif terhadap darat; Gain_cool ~ 2–4%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa fluktuasi elevasi muka air tahunan waduk; (2) pastikan kedalaman dan geologi dasar untuk desain mooring; (3) pilih modul dual-glass tahan kelembapan tinggi dan junction box IP68.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di waduk tropis Indonesia (seperti skema PLTS terapung Cirata), suhu operasi modul yang turun ~8 C dibandingkan darat pada koefisien -0,35%/C memberi tambahan daya sesaat sekitar +2,8%. Latihan: identifikasi dua kendala pemeliharaan kabel DC yang melintang di atas pontoon terapung.</p>
  <h4>Batas Cakupan</h4><p>Hidrodinamika gelombang tinggi laut lepas berada di luar cakupan buku ini. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan adaptasi teknologi PLTS pada keterbatasan lahan pulau padat penduduk.</p>
  <h4>Kesalahan umum</h4><p>Memakai pelampung plastik tipis non-UV stabilized yang rapuh dalam 3 tahun dan memicu pencemaran mikroplastik.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Sistem Mikrogrid Terpencil dan Hibrida Diesel–Surya</h3></summary>
  <p><strong>Catatan:</strong> Mengatur koordinasi daya siang PLTS terhadap generator diesel eksisting di pulau-pulau terluar Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami batas penetrasi surya tanpa baterai untuk menghindari beban rendah diesel (wet stacking).</p>
  <h4>Poin bahasan</h4><p>Masalah fluktuasi awan cepat terhadap kestabilan frekuensi pulau; batas minimum beban diesel (30–40% kapasitas); penghematan liter BBM per kWh surya (0,25–0,28 L/kWh); strategi spinning reserve.</p>
  <h4>Definisi &amp; notasi</h4><p>V_fuel_saved = E_pv_displaced * SFC_diesel (liter/kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi beban siang minimum dan kapasitas genset aktif; (2) batasi output PLTS tanpa baterai agar beban genset tidak turun di bawah 30%; (3) tambahkan baterai smoothing bila penetrasi &gt; 30%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTS menggantikan 100.000 kWh/tahun produksi genset diesel (SFC = 0,27 L/kWh), menghemat 27.000 liter solar/tahun dan memangkas biaya logistik BBM pulau terpencil. Latihan: jelaskan fenomena wet stacking saat genset dijalankan pada beban 15%.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan tegangan dan frekuensi transient AC adalah ranah Bidang 04 Kelistrikan. Sumber: Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem baterai Bab 9E dengan keandalan pasokan energi kepulauan.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitas PLTS terlalu besar pada jaringan diesel kecil tanpa pengendali sehingga menyebabkan trips berulang saat awan lewat.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan Keselamatan Kebakaran dan Akses Darurat Sistem Surya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tata letak jalur pemadam kebakaran, pemutus cepat DC, dan penandaan tegangan tinggi di atap dan lahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang zonasi larangan modul di sekitar skylight, tangga darurat, dan panel utama bangunan.</p>
  <h4>Poin bahasan</h4><p>Risiko busur api DC yang sulit padam sendiri; kebutuhan rapid shutdown atau isolasi dekat array; jarak setback perimeter atap 0,9–1,2 m untuk petugas; label peringatan bahaya ganda AC/DC.</p>
  <h4>Definisi &amp; notasi</h4><p>V_DC_string hingga 1.000–1.500 V (tetap bertegangan selama terkena cahaya siang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) sediakan koridor jalan kaki selebar 1,0 m per setiap bidang array 40 m; (2) tempatkan sakelar isolator DC berpenanda jelas; (3) latih petugas gedung bahwa mematikan MCB AC tidak memutus tegangan kabel DC atap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada atap gudang berukuran 60 m x 30 m, pemisahan array menjadi beberapa blok yang diselingi jalur 1,0 m mencegah penyebaran panas dan memudahkan evakuasi asap. Latihan: sebutkan mengapa air bertekanan tinggi tidak boleh disemprotkan sembarangan ke kabel DC terkelupas saat siang.</p>
  <h4>Batas Cakupan</h4><p>Regulasi teknis kebakaran bangunan mengacu pada peraturan dinas pemadam setempat dan SNI proteksi kebakaran. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar operasi aman sebelum pembahasan pemeliharaan lapangan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memutus inverter otomatis membuat kabel dari modul surya aman disentuh tanpa penutup cahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Performance Ratio (PR) dan Faktor Kapasitas (CF) di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas indikator baku evaluasi kinerja tahunan PLTS agar pemilik proyek dapat membandingkan efisiensi antar-lokasi secara adil.</p>
  <details>
  <summary><h3>A. Definisi Energi Spesifik (Specific Yield) dan Perhitungan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung produksi energi tahunan per kWp terpasang (kWh/kWp/tahun) untuk membandingkan lokasi dan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menggunakan persamaan dasar energi PLTS menggunakan PSH dan Performance Ratio (PR).</p>
  <h4>Poin bahasan</h4><p>Rumus E = P_pv * PSH * PR; rentang tipikal di Indonesia (1.250–1.600 kWh/kWp/tahun); perbedaan kWh/kWp di Sumatra/Jawa Barat vs NTT/Bali timur.</p>
  <h4>Definisi &amp; notasi</h4><p>Y_f = E_AC / P_STC (kWh/kWp); Y_r = H_POA / G_STC (jam = PSH).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ambil data iradiansi bidang miring H_POA tahunan; (2) estimasi PR berdasarkan suhu, kabel, inverter, dan soiling; (3) kalikan kapasitas P_STC dengan H_POA/1.000 dan PR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTS atap 5,5 kWp di Indonesia dengan PSH = 4,5 kWh/(m^2 hari) dan PR = 0,78 menghasilkan E_hari = 5,5*4,5*0,78 = 19,30 kWh/hari atau 7.046,3 kWh/tahun (specific yield 1.281 kWh/kWp/tahun). Latihan: hitung produksi tahunan jika lokasi di Kupang memiliki PSH 5,4 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan belum memisahkan kehilangan daya curtailment PLN atau outage jaringan. Sumber: Duffie et al. (2020), Bab 23; Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menggunakan data PSH Bab 1E dan menuntaskan hubungan ke CF di Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka produksi tahunan dari simulasi Jerman/Eropa tanpa memperhitungkan penalti suhu sel tropis yang lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Performance Ratio (PR) Standar IEC 61724-1</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan faktor-faktor kehilangan yang membentuk nilai PR tipikal 0,75–0,83 pada sistem surya tropis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung PR terukur dari data meter kWh AC dan pyranometer bidang miring serta mendiagnosis penurunan PR.</p>
  <h4>Poin bahasan</h4><p>Rumus PR = Y_f / Y_r; pengaruh suhu sel (-7 hingga -10%), soiling (-2 hingga -8%), kabel (-1 hingga -2%), inverter (-2 hingga -3%), mismatch (-1 hingga -2%), dan clipping.</p>
  <h4>Definisi &amp; notasi</h4><p>PR = E_AC / [P_STC * (H_POA / 1.000)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kumpulkan total energi AC meter selama periode evaluasi; (2) integrasikan iradiansi pyranometer POA dalam kWh/m^2; (3) hitung PR dan bandingkan terhadap PR koreksi suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 10 kWp memproduksi 1.150 kWh selama satu bulan dengan total iradiansi POA 150 kWh/m^2: PR = 1.150 / (10 * 150) = 0,767 (76,7%). Latihan: identifikasi penyebab paling mungkin jika PR mendadak merosot dari 0,80 ke 0,62 dalam dua bulan kemarau kering.</p>
  <h4>Batas Cakupan</h4><p>Formula weather-corrected PR penuh tercantum dalam standar IEC 61724-1:2021. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator utama audit komisioning dan kontrak O&amp;M Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan PR proyek tanpa mengecek apakah sensor iradiansi berada di bidang miring (POA) atau bidang datar (GHI).</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kapasitas (Capacity Factor / CF) di Iklim Tropis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio energi aktual tahunan terhadap energi maksimum teoretis jika pembangkit beroperasi 100% selama 8.760 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan CF PLTS Indonesia (14–18%) dengan pembangkit baseload termal (70–85%).</p>
  <h4>Poin bahasan</h4><p>Persamaan CF = E_tahun / (P_nom * 8.760); alasan fisik batas CF PLTS (ketiadaan matahari malam hari dan variasi awan); perbedaan CF berbasis DC (MWp) vs berbasis AC (MWac).</p>
  <h4>Definisi &amp; notasi</h4><p>CF = E_AC_annual / (P_nom * 8.760).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan basis daya pembagi (DC MWp atau AC MWac) dinyatakan eksplisit; (2) hitung jam ekuivalen beban penuh (E_tahun/P_nom); (3) bagi dengan 8.760 jam/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTS 5,5 kWp dengan produksi 7.046,3 kWh/tahun memiliki CF_DC = 7.046,3 / (5,5 * 8.760) = 14,62%. PLTS utilitas 10 MWp dengan 14.016 MWh/tahun memberi CF_DC = 16,00%. Latihan: hitung CF_AC jika inverter 10 MWp tersebut berkapasitas 8,0 MWac.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas nilai ekonomi kapasitas (capacity credit) dalam perencanaan sistem tenaga PLN. Sumber: Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Melengkapi specific yield Subbab 11A; relevan untuk perbandingan dengan CSP Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampur basis CF_AC dengan CF_DC saat membandingkan performa dua pembangkit yang memiliki ILR berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Waterfall Diagram Rugi Daya dari Iradiansi ke Meter AC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan secara berurutan setiap persen kehilangan energi dari GHI hingga keluaran listrik bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun neraca energi berjenjang untuk mengidentifikasi komponen rugi terbesar yang paling ekonomis diperbaiki.</p>
  <h4>Poin bahasan</h4><p>Tahapan kehilangan: transposisi, bayangan dekat, IAM, soiling, suhu sel, mismatch, kabel DC, efisiensi inverter, clipping, kabel AC, dan ketersediaan jaringan (availability).</p>
  <h4>Definisi &amp; notasi</h4><p>PR_total = prod(1 - L_i) untuk semua faktor rugi L_i independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) mulai dari energi nominal STC; (2) kalikan berurutan dengan (1 - fraksi rugi) tiap tahap; (3) periksa apakah total rugi realistis (umumnya 18–25% di iklim tropis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Faktor sisa berturut-turut: suhu 0,90 * soiling 0,96 * mismatch 0,98 * kabel 0,98 * inverter 0,97 * availability 0,99 = 0,797 (PR = 79,7%). Latihan: hitung kenaikan PR bila pembersihan rutin memangkas rugi soiling dari 8% menjadi 3%.</p>
  <h4>Batas Cakupan</h4><p>Interaksi non-linear antar rugi (misal clipping memengaruhi rasio rugi suhu) dihitung lebih presisi lewat simulasi jam-an. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh sub-model Bab 8, 9, dan 14 menjadi satu angka kinerja menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase rugi secara aritmetika mentah alih-alih mengalikan faktor retensi sehingga menimbulkan galat pembulatan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Clipping Inverter terhadap Hasil Energi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menilai keseimbangan antara biaya tambahan kapasitas inverter vs hilangnya puncak produksi siang cerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan apakah lonjakan daya siang yang terpotong inverter layak dibiarkan demi meningkatkan efisiensi beban parsial.</p>
  <h4>Poin bahasan</h4><p>Kurva distribusi daya surya Indonesia yang jarang menembus &gt; 85% STC karena suhu tinggi dan uap air; perilaku clipping rata pada grafik daya harian; dampak panas terhadap masa pakai kapasitor inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>ILR = P_DC / P_AC; kerugian clipping tipikal &lt; 0,5% pada ILR 1,15 dan 1–3% pada ILR 1,30.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bandingkan profil daya jam-an hasil suhu lapangan terhadap P_AC inverter; (2) hitung total kWh yang melampaui P_AC; (3) evaluasi apakah biaya tambahan inverter sebanding dengan energi yang terselamatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lokasi tropis di mana suhu sel 60 C membatasi daya aktual ke 87,7% STC, array 5,5 kWp menghasilkan puncak sekitar 4,82 kW — bahkan dengan inverter 5,0 kW (ILR 1,10), clipping nyaris nol. Latihan: jelaskan efek penambahan ILR menjadi 1,35 pada modul bifasial di tanah terang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keausan komponen elektronika internal akibat siklus termal arus penuh. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan inverter Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Membeli inverter berdaya AC 20% lebih besar daripada P_DC di iklim tropis panas sehingga inverter bekerja kurang efisien di pagi dan sore.</p>
  </details>
  <details>
  <summary><h3>F. Pemantauan SCADA dan Rekonsiliasi Data Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Merancang pencatatan log daya, suhu, dan iradiansi untuk mendeteksi anomali kinerja sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengaudit laporan bulanan inverter dan mengidentifikasi string yang mati atau sensor yang melenceng.</p>
  <h4>Poin bahasan</h4><p>Perbedaan data logger lokal vs portal awan; parameter pemantauan inti (E_AC, G_POA, T_mod, V_string, I_string); resolusi pencatatan 5–15 menit; peringatan dini penurunan &gt; 5% antar-string identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi_string = (I_string_k - I_mean) / I_mean * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bandingkan arus setiap string identik pada tengah hari cerah; (2) tandai string dengan deviasi &gt; 5%; (3) cocokkan rekaman energi dengan meter utilitas PLN untuk menghitung selisih kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 6 string identik, lima string menghasilkan 12,8 A namun String 4 hanya 6,4 A — mengindikasikan sekring putus pada satu jalur paralel atau satu modul tertutup total oleh kotoran/rusak. Latihan: buat aturan alarm otomatis untuk kehilangan komunikasi sensor POA.</p>
  <h4>Batas Cakupan</h4><p>Protokol keamanan siber SCADA jaringan utilitas berada di luar cakupan buku ini. Sumber: Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pengambilan keputusan pemeliharaan prediktif pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tagihan listrik akhir bulan tanpa memantau grafik harian sehingga kerusakan string tersembunyi berbulan-bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tinjauan Concentrated Solar Power (CSP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan gambaran umum teknologi pembangkit surya terkonsentrasi berbasis panas serta menjelaskan batas penerapannya di iklim tropis Indonesia.</p>
  <details>
  <summary><h3>A. Prinsip Konsentrasi Optik dan Ketergantungan pada DNI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kolektor konsentrator hanya dapat memfokuskan sinar langsung (DNI) dan gagal memanfaatkan cahaya baur (DHI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio konsentrasi geometrik dan menilai ambang kelayakan DNI tahunan untuk proyek CSP.</p>
  <h4>Poin bahasan</h4><p>Hukum batas termodinamika rasio konsentrasi maksimum; kebutuhan pelacak satu/dua sumbu; syarat ambang DNI &gt;= 1.800–2.000 kWh/(m^2 tahun); alasan dominannya PV di daerah tropis berawan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_g = A_aperture / A_receiver; eta_opt = rho_mirror * gamma_intercept * tau_glass * alpha_abs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) evaluasi data DNI tahunan lokasi (bukan GHI); (2) pastikan fraksi awan rendah sepanjang tahun; (3) bandingkan biaya per kWh terhadap alternatif PV + baterai LiFePO4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daerah dengan GHI tinggi 1.850 kWh/m^2/tahun namun fraksi baur 50% hanya menyisakan DNI sekitar 1.100–1.300 kWh/m^2/tahun, jauh di bawah ambang kelayakan ekonomi CSP konvensional. Latihan: jelaskan mengapa cermin parabola tidak dapat memfokuskan cahaya langit mendung.</p>
  <h4>Batas Cakupan</h4><p>Rancangan detail optik cermin presisi dan kontrol motor pelacak berada di literatur spesialis CSP. Sumber: Duffie et al. (2020), Bab 7 &amp; 17.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil dekomposisi DNI/DHI dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta GHI untuk menilai kelayakan pembangkit CSP tanpa memeriksa peta DNI.</p>
  </details>
  <details>
  <summary><h3>B. Parabolic Trough Collector (PTC) dan Perhitungan Daya Termal</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur palung parabola satu sumbu dengan pipa absorber vakum berisi fluida perpindahan panas (minyak termal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung daya termal terserap dan estimasi daya listrik siklus Rankine uap.</p>
  <h4>Poin bahasan</h4><p>Cermin lengkung parabola berpelacak timur–barat/utara–selatan; pipa receiver baja berlapis selektif berselubung kaca vakum; fluida synthetic oil (Therminol VP-1 hingga ~395 C); siklus Rankine uap konvensional.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_abs = DNI * A_p * eta_opt - Q_loss; P_el = Q_abs * eta_Rankine.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kalikan DNI dengan luas apertur total dan efisiensi optik; (2) kurangi rugi panas receiver pada suhu kerja 350–390 C; (3) kalikan dengan efisiensi termal turbin uap (35–38%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Medan cermin PTC seluas A_p = 5.000 m^2 dengan DNI = 800 W/m^2, eta_opt = 0,72, dan Q_loss = 150 kW menghasilkan Q_abs = 2,730 MW_th; pada efisiensi turbin 36%, daya listrik mencapai 0,983 MW_e. Latihan: hitung penurunan P_el saat DNI turun akibat kabut tipis ke 500 W/m^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan turbin uap atau kondensor secara rinci (lihat buku pembangkit uap). Sumber: Duffie et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kolektor termal Bab 4–5 ke skala pembangkitan listrik suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap minyak termal dapat dipanaskan di atas 400 C tanpa memperhitungkan degradasi kimiawi dan risiko kebakaran.</p>
  </details>
  <details>
  <summary><h3>C. Solar Power Tower (Menara Surya) dan Linear Fresnel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan suhu kerja dan efisiensi siklus antara menara heliostat titik fokus dan sistem reflektor datar Fresnel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan keunggulan rasio konsentrasi tinggi menara surya (500–1.000x) dibanding biaya lebih rendah Fresnel.</p>
  <h4>Poin bahasan</h4><p>Medan cermin heliostat pelacak dua sumbu menuju menara receiver; fluida garam cair (molten salt 290–565 C) untuk efisiensi turbin lebih tinggi (40–42%); Linear Fresnel yang mudah dibangun dekat tanah dengan biaya optik lebih murah.</p>
  <h4>Definisi &amp; notasi</h4><p>C_g_trough ~ 70–80; C_g_tower ~ 500–1.000; T_salt hingga 565 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: (1) bandingkan suhu maksimum yang dibutuhkan turbin; (2) evaluasi kemudahan pembersihan cermin dan kerumitan kontrol pelacakan; (3) cek risiko pembekuan garam cair pada suhu di bawah 220 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan suhu fluida kerja dari 390 C (PTC) menjadi 565 C (Power Tower) menaikkan efisiensi siklus daya dari ~36% ke ~42%, menghemat luas cermin per MW listrik. Latihan: identifikasi fungsi sistem pemanas jejak listrik (heat tracing) pada pipa garam cair saat malam.</p>
  <h4>Batas Cakupan</h4><p>Analisis termomekanis menara beton tinggi di luar cakupan buku ini. Sumber: Duffie et al. (2020), Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum teknologi CSP setelah Parabolic Trough Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa garam cair mendingin di bawah titik bekunya (~220 C) yang dapat menyumbat permanen seluruh sirkuit.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpanan Energi Termal (TES) Garam Cair Dua Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menilai keunggulan utama CSP yaitu kemampuan menyimpan panas murah dalam tangki garam cair untuk produksi listrik malam hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung massa garam cair yang dibutuhkan guna mengoperasikan turbin berkapasitas tertentu selama beberapa jam malam.</p>
  <h4>Poin bahasan</h4><p>Campuran solar salt (60% NaNO3 + 40% KNO3); tangki dingin (290 C) dan tangki panas (565 C); durasi penyimpanan 6–12 jam untuk dispatchable power; efisiensi penyimpanan termal &gt; 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_TES = m_salt * c_p_salt * (T_hot - T_cold); c_p_salt ~ 1.500 J/(kg K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan energi termal target dari kapasitas turbin dan durasi jam simpan; (2) bagi dengan kalor spesifik dan rentang beda suhu 275 K; (3) tambahkan margin tangki 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyimpan 100 MWh_th (3,6e11 J) dengan Delta_T = 275 K dan c_p = 1.500 J/(kg K), diperlukan massa garam cair m = 3,6e11 / (1.500*275) = 872.727 kg (~873 ton). Latihan: hitung pengurangan massa garam jika rentang suhu bisa diperlebar 50 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pondasi termal tangki baja tahan karat. Sumber: Duffie et al. (2020), Bab 8 &amp; 17.</p>
  <h4>Keterkaitan</h4><p>Bandingkan fleksibilitas penyimpanan termal ini dengan penyimpanan baterai elektrokimia Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi panas disimpan tanpa rugi panas malam hari pada isolasi dinding dan dasar tangki.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan CSP vs PV + Baterai di Pasar Energi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan alasan turunnya adopsi CSP baru dibandingkan kombinasi PV skala utilitas dan baterai LiFePO4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melakukan penapisan awal teknologi pembangkit surya untuk suatu wilayah berdasarkan data DNI dan skala daya.</p>
  <h4>Poin bahasan</h4><p>Anjloknya biaya modul PV dan baterai LFP sejak 2015; modularitas PV dari 1 kWp hingga GWp vs CSP yang baru ekonomis &gt; 50–100 MWe; kebutuhan air pendingin turbin di daerah gurun.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang skala ekonomis CSP &gt;= 50 MWe; ambang DNI &gt;= 2.000 kWh/(m^2 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek data DNI dan ketersediaan air; (2) cek apakah proyek membutuhkan daya &gt;= 50 MWe; (3) jika salah satu tidak terpenuhi, prioritaskan opsi PV + BESS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kepulauan Indonesia (skala 1–50 MW, DNI sedang, lahan terbatas dan berawan), kombinasi PLTS + baterai lebih modular, minim perawatan komponen bergerak, dan bebas konsumsi air pendingin. Latihan: sebutkan satu aplikasi industri di mana panas surya CSP mini masih kompetitif melawan PV.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya LCOE komprehensif dibahas di Buku 35. Sumber: Duffie et al. (2020), Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pembangkit termal CSP sebelum kembali ke optimasi lapangan PV pada Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan CSP menara skala kecil 2 MW di lokasi berawan tropis hanya karena terkesan berteknologi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Orientasi, Kemiringan (Tilt), dan Tata Letak Baris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan sudut azimuth dan tilt optimal untuk lintang ekuator serta perhitungan jarak antar-baris guna mencegah bayangan mandiri.</p>
  <details>
  <summary><h3>A. Aturan Orientasi Azimuth dan Kemiringan (Tilt) di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sudut kemiringan dan arah hadap panel untuk memaksimalkan produksi tahunan sekaligus memastikan pembersihan hujan alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan arah hadap selatan untuk wilayah utara khatulistiwa dan utara untuk wilayah selatan khatulistiwa.</p>
  <h4>Poin bahasan</h4><p>Kaidah umum tilt mendekati besar lintang geografis |phi|; kebutuhan sudut minimum 10–15 deg di daerah tropis datar agar air hujan mengalirkan debu dan mencegah genangan kotoran tepi bawah (pond effect).</p>
  <h4>Definisi &amp; notasi</h4><p>beta_opt ~ max(|phi|, 10 deg); gamma = 0 deg (menghadap selatan di LU) atau 180 deg (menghadap utara di LS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek koordinat lintang lokasi; (2) tetapkan azimuth menghadap ekuator; (3) gunakan minimal tilt 10 deg bila |phi| &lt; 10 deg untuk self-cleaning alami hujan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Jakarta (6,2 LS), sudut kemiringan optimal astronomis ~6 deg menghadap utara, tetapi praktiknya dipasang 10–12 deg agar air hujan menyapu debu sepanjang musim basah. Di Banda Aceh (5,5 LU), panel diarahkan ke selatan dengan tilt 10 deg. Latihan: tentukan orientasi dan tilt praktis untuk proyek di Kupang (10,2 LS).</p>
  <h4>Batas Cakupan</h4><p>Pemasangan atap miring mengikuti kemiringan eksisting bila deviasi energi tahunan di bawah 3–5%. Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan geometri sudut datang Bab 1D secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Memasang panel surya mendatar 0 deg di iklim tropis sehingga air hujan menggenang dan meninggalkan kerak lumpur di tepi kaca.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Antar-Baris (Pitch) dan Pencegahan Bayangan Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak bersih antar-baris modul pada atap datar atau lahan agar baris depan tidak membayangi baris belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan rasio jarak bebas bayangan pada sudut elevasi matahari kritis pagi–sore.</p>
  <h4>Poin bahasan</h4><p>Hubungan panjang miring array L, sudut tilt beta, tinggi proyeksi H = L*sin(beta), dan panjang bayangan D = H / tan(alpha_crit); pengaruh terhadap Ground Coverage Ratio (GCR).</p>
  <h4>Definisi &amp; notasi</h4><p>pitch = L * cos(beta) + L * sin(beta) / tan(alpha_crit); GCR = L / pitch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur lebar miring modul atau meja array L; (2) pilih elevasi kritis desain (umumnya 20–25 deg di ekuator); (3) hitung jarak bayangan D dan pitch total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meja modul L = 2,28 m dengan beta = 15 deg memiliki H = 0,59 m dan proyeksi datar 2,20 m. Pada sudut matahari kritis 25 deg, jarak bayangan D = 0,59 / tan(25 deg) = 1,27 m sehingga pitch = 3,47 m (GCR = 0,66). Latihan: hitung ulang pitch bila sudut tilt dinaikkan menjadi 25 deg.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lahan miring (slope utara/selatan) memerlukan koreksi trigonometri topografi tambahan. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Dasar tata letak skala utilitas Bab 10B dan penghindaran bayangan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang baris panel berdekatan seperti genteng atap datar tanpa celah bayangan sehingga produksi pagi dan sore anjlok drastis.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi Timur–Barat pada Atap Datar Luas Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan susunan balast timur–barat berprofil rendah terhadap susunan selatan/utara konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi peningkatan kepadatan kWp per m^2 atap dan pemerataan kurva daya sepanjang hari.</p>
  <h4>Poin bahasan</h4><p>Bentuk segitiga aerodinamis (tilt 10 deg saling membelakangi); pengurangan beban ballast angin; kerapatan kWp lebih tinggi 30–50% dibanding baris satu arah; kurva produksi lebih lebar untuk beban kantor.</p>
  <h4>Definisi &amp; notasi</h4><p>E_EW per kWp ~ 2–5% lebih rendah dari optimal, namun total kWh per m^2 atap jauh lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek apakah pemilik lebih mementingkan kWh per m^2 atap atau kWh per kWp modul; (2) pastikan tiap sisi timur dan barat masuk ke saluran MPPT berbeda; (3) periksa jalur jalan pemeliharaan di celah tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atap beton datar pabrik seluas 1.000 m^2 dapat menampung 110 kWp sistem satu arah vs 160 kWp konfigurasi timur–barat, menghasilkan total energi tahunan ~40% lebih besar meski yield per kWp sedikit lebih rendah. Latihan: jelaskan mengapa kedua arah tidak boleh dirangkai seri dalam satu string.</p>
  <h4>Batas Cakupan</h4><p>Uji terowongan angin untuk konfigurasi tanpa baut mengikuti sertifikat pabrikan mounting. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan layout atap Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panel hadap timur dan barat dalam satu MPPT seri yang mematikan potensi puncak kedua sisi.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pelacak Surya Satu Sumbu (Single-Axis Tracker)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan energi 12–20% dari pelacak sumbu horizontal utara–selatan dengan fitur backtracking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mempertimbangkan trade-off tambahan hasil kWh terhadap biaya motor, pemeliharaan mekanis, dan ketahanan angin.</p>
  <h4>Poin bahasan</h4><p>Rotasi timur ke barat mengikuti matahari (+/- 50–60 deg); algoritma backtracking untuk menghilangkan bayangan antar-baris pagi–sore; posisi stow datar saat kecepatan angin melewati ambang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain_SAT ~ 12–20% (tertinggi di daerah DNI tinggi dan berawan sedikit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek fraksi DNI lokasi (bila awan tebal mendominasi, gain bisa turun di bawah 10%); (2) evaluasi biaya O&amp;M motor penggerak selama 25 tahun; (3) pastikan kontur lahan cukup datar bagi poros torque tube.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lokasi kering di Nusa Tenggara dengan iradiansi langsung tinggi, single-axis tracker dapat menaikkan hasil dari 1.550 kWh/kWp menjadi sekitar 1.800 kWh/kWp/tahun. Latihan: identifikasi alasan tracker dua sumbu jarang dipakai pada PLTS skala utilitas modern.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan torsi motor dan dinamika aeroelastik tracker dirujuk ke manual pabrikan. Sumber: Duffie et al. (2020), Bab 1 &amp; 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri gerak semu Bab 1C ke optimasi skala utilitas Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelacak satu sumbu tanpa sensor angin otomatis sehingga rentan rusak parah saat badai mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Estetika, Silau (Glare), dan Jarak Keamanan Bangunan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan orientasi array tidak memantulkan silau berbahaya ke jalan raya, tetangga, atau menara kontrol bandara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi zona potensi pantulan specular berdasarkan sudut elevasi matahari dan arah pandang pengamat.</p>
  <h4>Poin bahasan</h4><p>Hukum pantulan (sudut datang = sudut pantul) pada kaca modul berpelapis anti-refleksi (ARC); studi silau bandara (FAA/ICAO); penyesuaian tilt kecil atau azimuth bila menghadap jendela gedung seberang.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pantulan kaca ARC umumnya &lt; 2–3% pada datang normal namun naik tajam pada sudut datang miring.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan bangunan sensitif, jalan tol, dan lintasan pesawat di sekitar lokasi; (2) periksa jalur pantulan saat matahari rendah pagi dan sore; (3) gunakan kaca bertekstur anti-glare bila berada dekat bandara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel yang menghadap barat dengan tilt 15 deg dekat jalan raya layang dapat memantulkan cahaya matahari pukul 16.30 langsung ke mata pengemudi ke arah timur. Latihan: sarankan dua langkah mitigasi desain untuk mengurangi risiko silau ke rumah tetangga.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan resmi silau penerbangan harus memakai perangkat lunak berstandar otoritas penerbangan. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan perancangan fisik array sebelum analisis kerugian lingkungan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keluhan silau potensial dari bangunan di sebelah barat/timur saat tahap survei awal atap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Karakteristik Shading, Soiling, dan Mitigasi Kehilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik bayangan parsial dan pengotoran permukaan kaca beserta dampaknya terhadap kurva arus–tegangan serta estimasi penurunan daya.</p>
  <details>
  <summary><h3>A. Mekanisme Bayangan Keras (Near Shading) vs Bayangan Jauh (Far Shading)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bayangan tajam dari objek atap dekat (cerobong, tangki air, antena) terhadap bayangan horison (bukit, gedung tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan lintasan bayangan lokal menggunakan diagram lintasan matahari (sun-path diagram) untuk setiap musim.</p>
  <h4>Poin bahasan</h4><p>Efek bayangan keras pada penurunan arus sel seri drastis; efek far shading yang memotong seluruh array secara seragam saat elevasi rendah; peran pemodelan 3D pada tahap desain.</p>
  <h4>Definisi &amp; notasi</h4><p>L_shade = 1 - E_shaded / E_unshaded.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) survei seluruh penghalang di sekitar atap dengan kompas dan klinometer; (2) plot sudut elevasi penghalang ke diagram sun-path lintang lokasi; (3) hindari penempatan modul di zona terbayang pukul 09.00–15.00.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bayangan tiang penangkal petir kecil yang melintas di tengah string dapat memangkas daya string 20–30% meskipun luas bayangan kurang dari 2% total luas modul. Latihan: hitung perbandingan kehilangan energi akibat bayangan pukul 07.00 vs pukul 12.00.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan bayangan ray-tracing 3D memakai perangkat lunak PVsyst/HelioScope. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menggunakan posisi matahari Bab 1C dan arsitektur bypass Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan daya akibat bayangan sebanding lurus dengan persentase luas kaca yang tertutup bayangan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kuantitatif Soiling vs Bayangan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerugian merata akibat lapisan debu halus dengan kerugian ekstrem akibat bayangan lokal yang memicu mismatch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung selisih keluaran harian pada sistem yang mengalami soiling 8% vs bayangan parsial 22%.</p>
  <h4>Poin bahasan</h4><p>Distribusi soiling di lingkungan perkotaan (asap kendaraan, debu konstruksi), industri (serbuk semen/batubara), dan pertanian (polen, abu pembakaran); efek musiman kemarau panjang di Indonesia.</p>
  <h4>Definisi &amp; notasi</h4><p>E_soil = E_clean * (1 - f_soil); E_shade = E_clean * (1 - f_shade).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat produksi acuan sistem bersih (E_clean); (2) terapkan faktor kehilangan f_soil atau f_shade yang terukur; (3) bandingkan apakah penurunan terjadi merata di seluruh string (soiling) atau terkonsentrasi (shading).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem 5,5 kWp bersih E_clean = 19,30 kWh/hari: soiling 8% menurunkan hasil menjadi 17,76 kWh/hari (-1,54 kWh), sedangkan bayangan parsial 22% memangkas hasil menjadi 15,06 kWh/hari (-4,24 kWh). Latihan: hitung kehilangan energi akumulatif selama 60 hari kemarau jika soiling naik 0,2%/hari.</p>
  <h4>Batas Cakupan</h4><p>Model kimia adhesi partikel debu elektrostatis berada di luar cakupan buku ini. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengukuran PR Bab 11B dengan jadwal pembersihan Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan cuaca berawan saat PR merosot bertahap, padahal penyebab sebenarnya adalah kerak debu semen di tepi bawah modul.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Bayangan melalui Orientasi Modul, Optimizer, dan Mikroinverter</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi mitigasi paling ekonomis antara penataan ulang tata letak, pemilihan modul half-cut, dan elektronika tingkat modul (MLPE).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi kapan optimizer DC atau mikroinverter layak menggantikan string inverter standar.</p>
  <h4>Poin bahasan</h4><p>Posisi pemasangan landscape vs portrait terhadap bayangan tepi bawah baris; kinerja modul half-cut; peran DC optimizer menjaga arus string tetap penuh saat satu modul terbayang; biaya tambahan dan risiko kegagalan komponen atap.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tambahan energi MLPE vs biaya tambahan CAPEX dan titik kegagalan ekstra di bawah atap panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) selalu upayakan desain bebas bayangan terlebih dahulu; (2) bila tak terhindarkan, gunakan modul half-cut sesuai arah bayangan; (3) tambahkan optimizer/mikroinverter hanya bila kehilangan bayangan &gt; 5–8%/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bayangan dinding parapet yang selalu menutupi bagian bawah baris panel dapat dikurangi signifikan dengan memasang modul secara landscape sehingga hanya 1 sub-string bawah (1/3 daya) yang di-bypass, bukan 3 sub-string sekaligus. Latihan: evaluasi kapan penggunaan mikroinverter menjadi tidak ekonomis di lahan terbuka bersih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian elektronika konverter buck-boost internal optimizer. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi dioda bypass Bab 7E dan pemilihan inverter Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Memasang optimizer pada proyek bebas bayangan dengan harapan menambah energi melebihi batas fisika matahari.</p>
  </details>
  <details>
  <summary><h3>D. Pengotoran Tepi (Edge Soiling), Kotoran Burung, dan Pertumbuhan Lumut</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pengotoran berat lokal yang tidak tercuci hujan ringan dan memicu titik panas (hotspot) permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menetapkan prosedur inspeksi tepi bingkai aluminium bawah dan penghindaran kerak lumpur.</p>
  <h4>Poin bahasan</h4><p>Akumulasi lumpur di balik bibir bingkai modul sudut rendah (&lt; 10 deg); kotoran burung buram yang memicu suhu lokal &gt; 120 C; pertumbuhan jamur/lumut pada daerah pegunungan lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_T_hotspot &gt; 20 C di atas sel normal (ambang investigasi termografi IEC TS 62446-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa secara visual pita kotoran hitam di tepi bawah modul; (2) gunakan pencucian air bersih bertekanan rendah dan sikat lembut; (3) hindari detergen abrasif yang merusak lapisan anti-refleksi kaca.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul dengan tilt 5 deg di kota berpolusi cepat membentuk garis lumpur 3 cm sepanjang tepi bawah yang memblokir arus seluruh baris sel terbawah meski bagian tengah kaca tampak bersih. Latihan: identifikasi fungsi pemasangan water drainage clip pada tepi bingkai modul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelapisan nano hidrofobik komersial yang membutuhkan uji ketahanan panjang. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menentukan protokol pembersihan lapangan yang efektif pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menaiki atau menginjak permukaan kaca modul saat membersihkan kotoran sehingga menimbulkan retak mikro (micro-crack) tak terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Awan Transien (Cloud Edge Effect) dan Ramp Rate</h3></summary>
  <p><strong>Catatan:</strong> Memahami lonjakan sesaat iradiansi di atas 1.000 W/m^2 akibat pantulan tepi awan dan penurunan daya cepat saat awan melintas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengantisipasi lonjakan arus sementara pada proteksi DC serta fluktuasi output pada jaringan mikro.</p>
  <h4>Poin bahasan</h4><p>Fenomena cloud enhancement hingga 1.150–1.250 W/m^2 selama beberapa detik; ramp rate daya ekstrem 50–70%/menit pada PLTS kecil; risiko tripped sekring atau inverter bila margin arus terlalu sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>I_design_fuse &gt;= 1,25 * 1,25 * I_sc (margin keamanan standar industri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan rating arus input inverter dan kabel memiliki faktor keamanan terhadap lonjakan iradiansi &gt; 1.000 W/m^2; (2) pertimbangkan baterai penyangga untuk meredam ramp rate jaringan lemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di langit berawan sebagian khas Indonesia, pantulan awan putih terang di dekat matahari dapat melambungkan iradiansi sesaat ke 1.200 W/m^2 selama 20 detik sebelum jatuh ke 300 W/m^2. Latihan: jelaskan mengapa efek ini lebih sering menimbulkan alarm tegangan/arus pada PLTS berskala kecil daripada ladang multi-MW.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi ramp rate tingkat transmisi PLN dibahas di standar jaringan (grid code). Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman dinamis profil cuaca Bab 2F dan batas arus BoS Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas sekring tepat sama dengan arus I_sc STC sehingga mudah putus pada lonjakan cloud edge.</p>
  </details>
  <details>
  <summary><h3>F. Estimasi Kerugian Energi Akibat Kabut Asap dan Polusi Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak penurunan visibilitas musiman akibat kebakaran lahan, kabut asap, atau aktivitas gunung berapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan penurunan daya sementara berbasis data PM2,5/PM10 dan indeks kejelasan atmosfer.</p>
  <h4>Poin bahasan</h4><p>Aerosol halus yang menghamburkan DNI dan meningkatkan fraksi baur; penurunan GHI 15–40% selama periode kabut asap berat di Sumatra/Kalimantan; akumulasi abu vulkanik abrasif yang berisiko menggores kaca saat disapu kering.</p>
  <h4>Definisi &amp; notasi</h4><p>L_haze = (GHI_clear - GHI_haze) / GHI_clear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pantau indeks kualitas udara dan tren penurunan output seragam antar-stasiun; (2) bila terjadi hujan abu vulkanik, semprotkan air melimpah terlebih dahulu sebelum menyeka kaca; (3) dokumentasikan kejadian luar biasa dalam klaim garansi performa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hujan abu vulkanik tebal 2 mm dapat memangkas produksi listrik PLTS hingga &gt; 60% dan harus dibilas dengan air tanpa tekanan tinggi agar partikel silika tajam tidak menggores lapisan anti-refleksi. Latihan: jelaskan perbedaan strategi pembersihan abu vulkanik dibanding debu jalanan biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia atmosfer aerosol atau pemodelan dispersi asap. Sumber: Duffie et al. (2020), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis kerugian eksternal sebelum panduan pemeliharaan dan keandalan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyapu abu vulkanik kering dengan sapu keras sehingga merusak permanen lapisan kaca anti-refleksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Operasi, Pemeliharaan (O&amp;M), dan Keandalan Umur Pakai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur pemeliharaan preventif, inspeksi termografi, jadwal pembersihan, dan pengelolaan akhir masa pakai sistem surya termal maupun fotovoltaik.</p>
  <details>
  <summary><h3>A. Prosedur Komisioning Awal (IEC 62446) Sistem PLTS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pengujian wajib sebelum serah terima instalasi guna menjamin keselamatan listrik dan kinerja sesuai desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjalankan checklist verifikasi kontinuitas pentanahan, uji isolasi kabel, polaritas string, dan pengukuran V_oc/I_sc.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan visual kabel/mounting; pengukuran kontinuitas grounding (R &lt; 1 ohm); uji tahanan isolasi DC (Megger 500/1.000 V &gt;= 1 M-ohm); uji polaritas sebelum masuk inverter; uji anti-islanding.</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso &gt;= 1 M-ohm; deviasi V_oc antar-string identik &lt;= 2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) matikan seluruh pemutus sebelum uji isolasi; (2) catat suhu dan iradiansi saat pengukuran V_oc dan I_sc; (3) verifikasi bahwa seluruh string menampilkan arah polaritas positif/negatif yang benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum menyalakan inverter baru, string 10 modul diukur memiliki V_oc = 468 V pada saat sembilan string lainnya berkisar 466–470 V; selisih kecil ini aman dan lulus verifikasi polaritas. Latihan: sebutkan risiko besar bila satu string terpasang dengan polaritas terbalik.</p>
  <h4>Batas Cakupan</h4><p>Dokumen komisioning resmi wajib ditandatangani tenaga teknis bersertifikat kompetensi. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk dari instalasi Bab 9–13 menuju operasi komersial.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan inverter begitu kabel selesai dipasang tanpa melakukan uji tahanan isolasi dan verifikasi polaritas.</p>
  </details>
  <details>
  <summary><h3>B. Jadwal dan Teknik Pembersihan Kolektor serta Modul Surya</h3></summary>
  <p><strong>Catatan:</strong> Menentukan frekuensi pencucian optimum yang menyeimbangkan biaya tenaga kerja/air dengan pendapatan energi yang diselamatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan pencucian manual, sikat berputar air demineralisasi, dan ketergantungan pada hujan alami.</p>
  <h4>Poin bahasan</h4><p>Pencucian pagi/sore saat kaca dingin untuk mencegah thermal shock dan kerak kapur air menguap; penggunaan air ber-TDS rendah (&lt; 100 ppm); larangan air bertekanan tinggi (&gt; 30 bar) yang merusak segel kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tipikal: setiap 3–6 bulan di area perkotaan lembap, setiap 4–6 minggu di area pabrik semen/kemarau berdebu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pantau penurunan PR bersih terhadap titik dasar; (2) jadwalkan pencucian sebelum pukul 09.00 atau sesudah pukul 16.00; (3) gunakan tongkat teleskopik bersikat nilon lembut dan air bersih rendah mineral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PLTS 100 kWp mengalami kehilangan soiling 10% di musim kemarau (~40 kWh/hari), pembersihan seharga setara 120 kWh akan kembali modal hanya dalam 3 hari produksi penuh. Latihan: jelaskan mengapa air sumur berkadar kapur tinggi meninggalkan bercak putih yang justru menurunkan transmisi cahaya.</p>
  <h4>Batas Cakupan</h4><p>Investasi robot pembersih otomatis kering umumnya hanya relevan untuk skala utilitas &gt;= 10 MWp di zona gurun. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pengendalian rugi soiling Bab 14B dan indikator PR Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mencuci panel di bawah terik matahari pukul 12.00 siang dengan air sumur keras bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Termografi Inframerah dan Deteksi Anomali</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kamera termal (genggam atau drone) untuk mendeteksi sel panas, konektor longgar, dan dioda rusak tanpa menghentikan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan pola panas permukaan modul serta membedakan anomali kritis dari pantulan matahari biasa.</p>
  <h4>Poin bahasan</h4><p>Kondisi uji termografi standar (G &gt;= 600 W/m^2, langit cerah, angin rendah); pola khas: satu sel panas (retak/kotoran burung), sepertiga modul panas (dioda bypass terpicu), kotak hubung panas (sambungan kendor).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_T &lt;= 10 C (normal); 10–20 C (pantau); &gt; 20 C (tindakan perbaikan segera).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hindari sudut pandang tepat menghadap pantulan matahari; (2) set emisivitas kamera ke 0,85–0,90 untuk kaca; (3) dokumentasikan koordinat modul dan cocokkan dengan foto tampak biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemindaian menemukan satu sel bersuhu 92 C sementara sel sekitarnya 54 C (Delta_T = 38 C); inspeksi dekat menunjukkan gumpalan kotoran burung tebal yang harus segera dibersihkan agar tidak membakar backsheet. Latihan: jelaskan tanda termal ketika satu konektor MC4 terpasang kurang rapat.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan data termografi drone komersial wajib mengikuti aturan penerbangan sipil setempat. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik kurva I–V Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemindaian termografi saat iradiansi lemah (&lt; 300 W/m^2) sehingga anomali arus rendah tidak terlihat.</p>
  </details>
  <details>
  <summary><h3>D. Pemeliharaan Preventif Sistem Termal Surya dan Pencegahan Korosi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist tahunan untuk kolektor air panas, tangki penyimpanan, anoda magnesium, dan fluida anti-beku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi tanda penurunan pH fluida glikol, penipisan anoda korban, dan kegagalan katup pengaman PRV.</p>
  <h4>Poin bahasan</h4><p>Penggantian anoda magnesium tiap 2–4 tahun untuk mencegah karat tangki baja berlapis enamel; pengecekan keasaman glikol (pH &gt;= 7,0); pengujian fungsi tuas katup PRV; penggantian insulasi luar yang rusak dimakan cuaca.</p>
  <h4>Definisi &amp; notasi</h4><p>pH fluida glikol aman &gt;= 7,0; ketebalan sisa anoda korban &gt;= 30%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa tekanan statis rangkaian tertutup saat pagi dingin; (2) uji sampel fluida bila memakai sistem glikol; (3) inspeksi visual sambungan pipa header dan bersihkan kaca penutup kolektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti batang anoda magnesium senilai kecil tiap 3 tahun dapat memperpanjang usia pakai tangki bertekanan dari 6 tahun menjadi di atas 15 tahun. Latihan: susun daftar empat item perawatan tahunan untuk sistem termosifon rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Perawatan pompa dan bejana tekan industri skala besar mengikuti jadwal pabrikan. Sumber: Duffie et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberlanjutan performa pemanas air Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan katup pengaman PRV berkarat macet sehingga kehilangan fungsi pelepas tekanan saat sistem mengalami stagnasi.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Akhir Masa Pakai (End-of-Life) dan Daur Ulang Modul</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan pembongkaran aman dan daur ulang material berharga pada akhir umur layanan 25–30 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi komposisi berat modul silikon kristalin yang dapat didaur ulang kembali.</p>
  <h4>Poin bahasan</h4><p>Komposisi massa modul c-Si (~76% kaca, ~10% polimer, ~8% aluminium, ~5% silikon, ~1% tembaga dan perak); pemisahan mekanis rangka dan kaca; isu limbah B3 untuk sel CdTe dan timbal solder lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Target pemulihan material daur ulang modern &gt; 85–90% berdasarkan massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi modul yang masih layak pakai untuk pasar sekunder vs rusak permanen; (2) pisahkan rangka aluminium dan kotak hubung tembaga; (3) serahkan kaca/wafer ke fasilitas daur ulang berizin resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 1.000 kg limbah modul silikon kristalin, sekitar 760 kg kaca dan 80 kg aluminium rangka dapat langsung kembali ke jalur daur ulang industri standar. Latihan: sebutkan perbedaan perlakuan limbah modul c-Si dengan modul CdTe.</p>
  <h4>Batas Cakupan</h4><p>Regulasi tanggung jawab produsen diperluas (EPR) untuk limbah panel surya mengikuti kebijakan lingkungan nasional yang berlaku. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup sistem surya sebelum sintesis studi kasus terpadu di Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Membuang panel surya pecah ke tempat pembuangan sampah terbuka tanpa memisahkan kaca, solder timbal, dan kabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Desain Termal Surya Komersial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan teori optika, kolektor, tangki, dan profil beban melalui perancangan langkah demi langkah sistem pemanas air hotel.</p>
  <details>
  <summary><h3>A. Penetapan Profil Beban Air Panas dan Data Iklim Lokasi</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan data hunian kamar, pola jam mandi tamu, suhu air dingin kota, dan radiasi bulanan lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kebutuhan energi termal harian (MJ/hari dan kWh/hari) beserta faktor keamanan puncak.</p>
  <h4>Poin bahasan</h4><p>Konsumsi air panas hotel bintang 3 (50 L/tamu/hari pada 55 C); variasi beban akhir pekan vs hari kerja; data GHI dan suhu ambient bulanan lokasi wisata pegunungan/pesisir.</p>
  <h4>Definisi &amp; notasi</h4><p>L_daily = N_kamar * occ * V_per_kamar * rho * c_p * (T_set - T_cold).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan jumlah kamar dan tingkat hunian rencana; (2) hitung massa air panas harian; (3) evaluasi energi bulanan untuk menghindari oversize pada bulan sepi atau undersize pada puncak liburan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Wisma 20 kamar dengan hunian desain 80% (32 tamu, 50 L/tamu) membutuhkan 1.600 L/hari air panas dari 25 C ke 55 C: Q = 1.600 * 4.186 * 30 = 200,9 MJ/hari (55,8 kWh_th/hari). Latihan: hitung ulang jika hotel berlokasi di Bandung dengan suhu air masuk 20 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan jaringan pipa distribusi gedung bertingkat (plumbing). Sumber: Duffie et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode beban Bab 6B secara utuh pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tingkat hunian 100% sepanjang tahun sebagai dasar luas kolektor sehingga terjadi pemborosan modal dan sering stagnasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Jenis Kolektor dan Penentuan Luas Array</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah kolektor pelat datar vs tabung vakum untuk memenuhi target fraksi surya 70%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung jumlah unit kolektor berdasarkan daya guna bersih harian per m^2 apertur.</p>
  <h4>Poin bahasan</h4><p>Evaluasi suhu operasi 55–60 C; perbandingan FPC tahan lama vs ETC unggul di udara sejuk pegunungan; faktor kehilangan pipa dan tangki (15%).</p>
  <h4>Definisi &amp; notasi</h4><p>A_c_total = (f_target * Q_load) / (eta_sys * H_POA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan fraksi surya target (misal 70%); (2) bagi dengan iradiansi POA dan efisiensi sistem realistis (0,42–0,48); (3) bulatkan ke kelipatan luas 1 unit kolektor standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Q_load = 55,8 kWh/hari, f_target = 0,70 (39,1 kWh/hari), H_POA = 4,8 kWh/(m^2 hari), eta_sys = 0,45: A_c_total = 39,1 / (0,45 * 4,8) = 18,1 m^2 (~9 unit kolektor 2,0 m^2). Latihan: hitung kebutuhan unit bila dipilih kolektor 2,5 m^2.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi harga paket investasi berada di Buku 35. Sumber: Duffie et al. (2020), Bab 6 &amp; 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan FPC vs ETC Bab 5B dengan target beban Subbab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi panas tangki dan pipa sirkulasi saat menghitung luas total kolektor.</p>
  </details>
  <details>
  <summary><h3>C. Sizing Tangki Bertekanan, Pemanas Bantu, dan Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapasitas tangki penyimpanan dan kapasitas backup listrik/gas untuk menjamin kenyamanan tamu saat hujan berhari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan rasio volume tangki/luas kolektor berada di rentang sehat 60–80 L/m^2.</p>
  <h4>Poin bahasan</h4><p>Tangki vertikal terisolasi poliuretan 50–75 mm; pemanas bantu listrik/gas ber-termostat pada zona atas tangki (menjaga stratifikasi); pengontrol pompa diferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>V_tank = (60 s.d. 80) * A_c_total (liter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung volume tangki dari luas kolektor; (2) letakkan elemen backup hanya di sepertiga atas tangki agar dua pertiga bawah tetap dingin untuk diserap surya; (3) pasang TMV di keluaran utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan luas kolektor 18 m^2, volume tangki dipilih 1.200–1.500 L (bisa dibagi dua tangki 750 L paralel). Rasio 1.500/18 = 83 L/m^2 memberi cadangan nyaman saat beban malam. Latihan: jelaskan kerugian menempatkan elemen pemanas listrik di dasar tangki surya.</p>
  <h4>Batas Cakupan</h4><p>Skema proteksi kebakaran ruang mesin boiler mengikuti regulasi gedung terkait. Sumber: Duffie et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi tangki Bab 6B &amp; 6E.</p>
  <h4>Kesalahan umum</h4><p>Memasang pemanas bantu di dasar tangki yang membuat air masuk ke kolektor selalu panas sehingga efisiensi surya anjlok.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Penghematan Energi Tahunan dan Reduksi Emisi CO2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kWh listrik atau liter LPG yang dihemat setiap tahun serta penurunan emisi karbon operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menggunakan faktor emisi grid PLN setempat atau faktor emisi bahan bakar fosil terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Penghematan tahunan E_saved = f_annual * Q_load_annual / eta_backup; emisi terhindar CO2 = E_saved * EF.</p>
  <h4>Definisi &amp; notasi</h4><p>M_CO2 = E_saved * EF_grid (kg CO2/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kebutuhan energi tahunan hotel; (2) kalikan fraksi surya tahunan (0,70); (3) bagi efisiensi pemanas lama dan kalikan faktor emisi (contoh ilustrasi LPG 0,21 kg CO2/kWh atau listrik ~0,8 kg CO2/kWh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penghematan panas 14.270 kWh_th/tahun yang menggantikan heater listrik (eta 0,95) menghemat 15.021 kWh listrik/tahun (~12 ton CO2/tahun pada EF 0,80 kg/kWh). Latihan: hitung ulang penghematan dalam kg LPG/tahun bila memakai water heater gas (LHV 12,8 kWh/kg, eta 0,80).</p>
  <h4>Batas Cakupan</h4><p>Angka faktor emisi resmi grid berubah tiap tahun sesuai rilis Kementerian ESDM. Sumber: Duffie et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak terukur sistem termal surya terhadap target dekarbonisasi bangunan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan tanpa membagi efisiensi pemanas fosil lama yang digantikan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Risiko Operasional dan Rencana Perawatan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan singkat manajemen hotel untuk mengantisipasi hari libur kosong (stagnasi) dan jadwal servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi tiga titik risiko tertinggi beserta prosedur mitigasi operasionalnya.</p>
  <h4>Poin bahasan</h4><p>Skenario stagnasi saat okupansi hotel rendah di terik siang; kebocoran insulasi luar atap; penggantian anoda dan pembersihan kerak air keras; pencatatan suhu masuk/keluar mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Log suhu tangki &gt;= 60 C mingguan untuk kontrol higienitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) siapkan mode sirkulasi pendinginan malam otomatis di controller saat musim sepi; (2) pasang katup PRV dengan pipa buang aman; (3) buat jadwal inspeksi anoda dan kaca setiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada hotel pegunungan yang kosong pada hari kerja cerah, pengontrol diaktifkan dalam fungsi holiday cooling yang membuang panas berlebih tangki melalui kolektor saat malam hari. Latihan: sebutkan dampak membiarkan pipa buang PRV mengarah ke jalur pejalan kaki.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual resmi pabrikan kolektor dan tangki. Sumber: Duffie et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keandalan Bab 4E, 6E, dan 15D dalam studi kasus praktis.</p>
  <h4>Kesalahan umum</h4><p>Tidak memberi pelatihan staf pemeliharaan gedung sehingga alarm pompa mati diabaikan berminggu-minggu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Desain PLTS Atap Komersial–Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan alur teknis menyeluruh perancangan PLTS atap pabrik/gudang mulai dari pencocokan beban siang hingga estimasi hasil tahunan.</p>
  <details>
  <summary><h3>A. Audit Profil Beban Listrik dan Penentuan Kapasitas PLTS</h3></summary>
  <p><strong>Catatan:</strong> Membaca profil daya per 15 menit (load curve) untuk menetapkan kapasitas PLTS yang memaksimalkan konsumsi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencegah ukuran array terlalu besar yang berujung pada curtailment atau ekspor tak bernilai.</p>
  <h4>Poin bahasan</h4><p>Analisis beban dasar siang (08.00–16.00) hari kerja vs akhir pekan; batas kapasitas terhadap luas atap bersih dan regulasi penyambungan setempat.</p>
  <h4>Definisi &amp; notasi</h4><p>P_DC_target ~ P_load_day_min / 0,80 (perkiraan awal tanpa baterai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ekstrak daya aktif minimum siang hari kerja; (2) cek aturan kapasitas izin penyambungan lokal; (3) pilih kapasitas yang tetap sesuai beban hari libur atau gunakan perangkat zero-export.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang berpendingin memiliki beban siang stabil 120 kW; kapasitas PLTS 100 kWp (puncak aktual siang tropis ~85–88 kW) menjamin seluruh energi diserap langsung tanpa ekspor ke jaringan. Latihan: jelaskan peran smart meter zero-export saat pabrik libur Lebaran.</p>
  <h4>Batas Cakupan</h4><p>Detail izin paralel dan ketentuan administrasi utilitas mengikuti regulasi terbaru Kementerian ESDM/PLN. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan prinsip PLTS atap Bab 10A pada skala industri.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kapasitas hanya dari rata-rata tagihan bulanan Rp/bulan tanpa memeriksa profil beban siang vs malam.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Modul, Inverter, dan Konfigurasi String</h3></summary>
  <p><strong>Catatan:</strong> Menyusun konfigurasi jumlah modul per string dan pembagian kanal MPPT inverter tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memvalidasi tegangan maksimum dingin, tegangan panas, serta rasio DC/AC (ILR).</p>
  <h4>Poin bahasan</h4><p>Contoh rancangan ~100 kWp menggunakan modul 550 Wp (182 modul) dan dua string inverter 45 kW (ILR = 1,11); pengelompokan string seimbang 14–16 modul seri per MPPT.</p>
  <h4>Definisi &amp; notasi</h4><p>N_mod_total = P_target / P_mod; ILR = P_DC / P_AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung V_oc_cold (T_min = 18 C) dan V_mp_hot (T_c = 65 C); (2) pastikan string muat pada jendela MPPT inverter 1.000/1.100 V; (3) bagi rata string ke seluruh MPPT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan V_oc = 49,8 V (beta = -0,27%/C) pada 18 C, V_oc_cold = 50,74 V. String 15 modul memberi 761 V (aman &lt; 1.000 V), V_mp_hot ~ 553 V. Sebanyak 12 string x 15 modul = 180 modul (99,0 kWp) pada 2 inverter 45 kW (ILR = 1,10). Latihan: hitung pembagian string jika atap terbagi dua bidang berbeda arah.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan panel proteksi hubung singkat AC merujuk ke perancang listrik bersertifikat. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode pencocokan Bab 8B–C dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menyisakan satu kanal MPPT dengan jumlah modul sangat berbeda sehingga berpotensi menimbulkan ketidakseimbangan tegangan.</p>
  </details>
  <details>
  <summary><h3>C. Tata Letak Mekanis Atap, Jalur Kabel, dan Akses Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Merancang gambar blok panel di atap spandek/beton dengan jalur akses cuci dan pengurangan bayangan skylight.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan tidak ada penetrasi baut berisiko bocor dan rute kabel terlindung dari panas langsung.</p>
  <h4>Poin bahasan</h4><p>Penempatan tray kabel galvanis berpenutup; pemisahan area jalur inspeksi selebar 0,6–1,0 m; jarak aman dari bibir atap terhadap hisapan angin tepi; lokasi inverter di ruang teduh berventilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kabel DC minimum untuk menjaga jatuh tegangan &lt;= 1,5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan skylight, cerobong exhaust, dan tangga akses atap; (2) susun blok modul rapi sejajar gording; (3) tempatkan inverter dekat MDP utama untuk menekan rugi kabel AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggeser lokasi inverter dari tengah atap panas ke dinding sisi luar gudang yang teduh menurunkan suhu kerja ruang inverter 12 C dan mengurangi panjang kabel AC besar secara drastis. Latihan: identifikasi alasan tidak melintaskan kabel DC menempel langsung di atas seng atap.</p>
  <h4>Batas Cakupan</h4><p>Gambar struktur kerja final memerlukan verifikasi insinyur sipil terhadap kekuatan atap eksisting. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip mounting Bab 9C dan keselamatan kebakaran Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Memasang blok modul menutupi panel atap skylight sehingga mengganggu pencahayaan alami pabrik dan memicu bayangan.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Hasil Energi Bulanan dan Analisis Waterfall Rugi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun proyeksi energi tahunan kWh berbasis data radiasi bulanan lokasi dan asumsi PR realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung angka energi tahun pertama beserta proyeksi degradasi hingga tahun ke-25.</p>
  <h4>Poin bahasan</h4><p>Integrasi GHI/POA bulanan, PR 0,79–0,81, dan degradasi tahunan 0,45%; evaluasi selisih musim hujan vs kemarau.</p>
  <h4>Definisi &amp; notasi</h4><p>E_year1 = P_DC * PSH_avg * 365 * PR; E_25 = E_1 * (1 - d_1) * (1 - d_lin)^24.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung E_year1 untuk kapasitas 99,0 kWp; (2) tampilkan rincian rugi suhu, kabel, inverter, dan soiling; (3) hitung output sisa tahun ke-25 untuk penilaian keandalan jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 99,0 kWp dengan PSH rata-rata 4,6 jam/hari dan PR = 0,80 menghasilkan E_year1 = 99,0 * 4,6 * 365 * 0,80 = 132.976,8 kWh/tahun (specific yield 1.343 kWh/kWp). Pada d_1=1,5% dan d_lin=0,45%, tahun ke-25 masih menghasilkan ~117.540 kWh. Latihan: hitung dampak jika soiling pabrik menaikkan rugi dan menurunkan PR menjadi 0,72.</p>
  <h4>Batas Cakupan</h4><p>Simulasi jam-an PVsyst digunakan untuk laporan bankabilitas proyek formal. Sumber: Duffie et al. (2020), Bab 23; Masters (2004).</p>
  <h4>Keterkaitan</h4><p>Menyatukan metode Bab 11A–D dalam kasus industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka PR seragam 0,85 tanpa memperhitungkan suhu atap seng logam tertutup yang sangat panas.</p>
  </details>
  <details>
  <summary><h3>E. Indikator Pemantauan dan Serah Terima ke Tim O&amp;M Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan KPI operasional bulanan, prosedur respons alarm, dan daftar suku cadang kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun ringkasan dokumen operasi agar tim teknik pabrik mampu merawat aset secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Target KPI PR &gt;= 0,78 dan ketersediaan &gt;= 98%; suku cadang kritis (konektor MC4, sekring DC, SPD, modul cadangan 1–2%); jadwal termografi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Availability = (t_total - t_downtime) / t_total * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) serahkan diagram single-line, datasheet, dan hasil uji komisioning IEC 62446; (2) latih tim pabrik membaca portal inverter dan mengisolasi sakelar darurat; (3) jadwalkan pencucian berkala berbasis kondisi debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan 2 modul cadangan identik dan 10 pasang konektor MC4 original di gudang menghindari waktu tunggu berminggu-minggu bila terjadi kerusakan akibat petir atau benturan. Latihan: susun prosedur eskalasi jika satu inverter mati total saat hari kerja cerah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontrak garansi komersial atau asuransi properti. Sumber: Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus industri dengan menghubungkan ke Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan diagram satu garis (SLD) dan peta penomoran string yang membingungkan tim perawatan saat mencari gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Sistem Energi Surya, Batas Teknologi, dan Sintesis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pilihan teknologi termal, fotovoltaik, dan CSP secara menyeluruh beserta keterbatasan fisik serta arah perkembangannya.</p>
  <details>
  <summary><h3>A. Matriks Pemilihan Teknologi Surya Berdasarkan Suhu dan Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan FPC, ETC, CSP, dan PV secara objektif menurut jenis energi yang dibutuhkan dan skala proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih teknologi paling tepat untuk suatu masalah nyata tanpa bias promosi merek.</p>
  <h4>Poin bahasan</h4><p>Panas &lt; 60 C (FPC); panas 60–120 C (ETC); panas 120–400 C DNI tinggi (PTC/Fresnel); listrik segala skala dan lokasi berawan (PV); keterbatasan luas lahan, air, dan sinar langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi konversi: termal 45–65%, PV komersial 20–23,5%, CSP listrik bersih 15–20%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan keluaran akhir yang dibutuhkan (panas vs listrik); (2) cek suhu target dan profil DNI/GHI lokasi; (3) pilih teknologi dengan keandalan dan biaya terendah per kWh berguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pemanas air 55 C di hotel, FPC memiliki efisiensi termal ~60% — jauh lebih efisien per m^2 atap dibanding memakai listrik PV 21% untuk memanaskan elemen resistif. Sebaliknya, untuk listrik pabrik berawan, PV mengalahkan CSP telak. Latihan: tentukan teknologi optimum untuk pengeringan hasil pertanian 75 C di daerah pegunungan.</p>
  <h4>Batas Cakupan</h4><p>Matriks bersifat panduan rekayasa awal dan tidak menggantikan analisis kelayakan finansial Buku 35. Sumber: Duffie et al. (2020), Bab 1–23.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan dari Bab 4, 5, 6, 7, 10, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu teknologi tunggal untuk semua kebutuhan panas maupun listrik tanpa memeriksa suhu kerja dan ketersediaan DNI.</p>
  </details>
  <details>
  <summary><h3>B. Batas Termodinamika, Lahan, dan Tantangan Intermitensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas fisik efisiensi konversi surya serta tantangan alami siklus siang–malam dan musim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan batas teoretis sel silikon dan peran penyimpanan serta jaringan fleksibel.</p>
  <h4>Poin bahasan</h4><p>Batas efisiensi Shockley–Queisser sel tunggal (~33% teoretis, ~29% praktis silikon); ketiadaan produksi malam hari; kebutuhan baterai, hydro pumped storage, atau beban fleksibel; keterbatasan lahan pulau kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_SQ_single ~ 33,1%; CF_PV_tropis ~ 14–18%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bandingkan efisiensi modul komersial (22%) terhadap batas praktis (29%); (2) jelaskan mengapa peningkatan selanjutnya mengarah ke tandem perovskit–silikon; (3) rencanakan sistem energi campuran untuk menjamin keandalan 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meskipun efisiensi modul naik dari 18% ke 23% (menghemat 22% luas lahan), kapasitas produksi listrik malam hari tetap nol sehingga sistem penyimpanan atau jaringan interkoneksi mutlak diperlukan. Latihan: hitung pengurangan luas atap untuk 50 kWp bila efisiensi modul naik dari 17% ke 22%.</p>
  <h4>Batas Cakupan</h4><p>Fisika teoretis sel tandem generasi baru dibahas di literatur riset Bidang 03 Fisika. Sumber: Duffie et al. (2020), Bab 23.</p>
  <h4>Keterkaitan</h4><p>Menempatkan seluruh perhitungan Bab 1–17 dalam kerangka hukum alam yang realistis.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem energi surya mandiri 100% dapat memasok listrik 24 jam terus-menerus tanpa komponen penyimpanan atau cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Sinergi PV–Termal (PVT) dan Integrasi Bangunan (BIPV)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal singkat teknologi hibrida yang memanen listrik sekaligus panas serta integrasi panel sebagai elemen selubung bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan pendinginan sel PV meningkatkan daya listrik sekaligus menghasilkan air hangat.</p>
  <h4>Poin bahasan</h4><p>Kolektor hibrida PVT (pendinginan air belakang menurunkan suhu sel PV sambil memanaskan air 35–50 C); BIPV fasad/kanopi sebagai pengganti bahan bangunan konvensional; tantangan efisiensi vertikal dan pendinginan belakang BIPV.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_total_PVT = eta_el + eta_th (efisiensi gabungan dapat melampaui 65–75%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi apakah bangunan memiliki kebutuhan air hangat konstan bersama kebutuhan listrik; (2) periksa kompromi suhu: menaikkan suhu air terlalu tinggi justru menurunkan efisiensi listrik PV; (3) pertimbangkan estetika dan ventilasi belakang untuk BIPV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di hotel atau rumah sakit berluas atap sempit, panel PVT memanen listrik ~18% sekaligus air hangat pra-pemanasan ~45% dari satu bidang atap yang sama. Latihan: sebutkan dua hambatan teknis utama pemasangan BIPV pada fasad gedung pencakar langit.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci produk BIPV arsitektural berada di luar cakupan buku ini. Sumber: Duffie et al. (2020), Bab 6 &amp; 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jalur termal (Bab 3–6) dan fotovoltaik (Bab 7–11) dalam satu konsep terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat bagian belakang panel BIPV kaca tanpa celah ventilasi sehingga suhu sel menembus 80 C.</p>
  </details>
  <details>
  <summary><h3>D. Checklist Verifikasi Desain Akhir sebelum Eksekusi Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa menyeluruh bagi insinyur muda sebelum menandatangani spesifikasi sistem surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca meninjau kembali konsistensi radiasi, perhitungan suhu, struktur mekanis, keselamatan, dan pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Audit 10 poin: (1) validitas data GHI/DNI/TMY; (2) verifikasi orientasi dan jarak bayangan; (3) batas suhu stagnasi/T_min dingin; (4) kecocokan MPPT/ILR; (5) kekuatan atap/angin; (6) rugi kabel &lt;= 1,5%; (7) proteksi kebakaran/TMV; (8) PR realistis; (9) dokumen komisioning; (10) rencana O&amp;M dan daur ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua angka perhitungan telah diuji ulang dalam satuan SI konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa satu per satu parameter input dan hasil perhitungan lintas bab; (2) pastikan seluruh pengecualian batas cakupan telah diteruskan ke ahli disiplin terkait (listrik, sipil, ekonomi); (3) arsipkan asumsi desain untuk evaluasi pasca-operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan silang sebelum eksekusi menemukan jumlah modul seri 20 buah menghasilkan V_oc_cold = 1.022 V pada suhu pagi 15 C di dataran tinggi, sehingga jumlah dikurangi menjadi 18 modul agar aman di bawah batas inverter 1.000 V. Latihan: terapkan 10 poin checklist pada proyek PLTS rumah tangga 5,5 kWp.</p>
  <h4>Batas Cakupan</h4><p>Checklist ini membantu pengendalian mutu internal dan tidak menggantikan sertifikasi resmi badan inspeksi. Sumber: Duffie et al. (2020); Messenger &amp; Ventre (2017).</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan desain teknis dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan tegangan pagi dingin dan batas akses pemeliharaan karena terburu-buru mengejar jadwal instalasi.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Lanjutan Menuju Disiplin Terkait</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jelas materi yang sengaja tidak dibahas di buku ini dan buku/bidang mana yang melengkapinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui rujukan lanjutan untuk fisika semikonduktor, elektronika daya inverter, struktur sipil, dan ekonomi proyek.</p>
  <h4>Poin bahasan</h4><p>Pembagian disiplin: fisika sel surya mendalam (Bidang 03 Fisika &amp; Bidang 04 Kelistrikan); elektronika daya/grid interconnection (Bidang 04 Kelistrikan); desain geoteknik/struktur baja utilitas (Bidang 10 Teknik Sipil); analisis finansial LCOE/IRR/NPV/bankabilitas P90 (Buku 35 Konversi Energi dan Termofluida).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan kompetensi lintas bidang agar tidak terjadi tumpang tindih materi antar-buku dalam seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi pertanyaan teknis lanjutan setelah desain mekanis-energi selesai; (2) rujuk buku atau insinyur disiplin terkait; (3) integrasikan keluaran lintas disiplin ke dalam dokumen proyek terpadu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah Buku 30 menghasilkan tata letak 10 MWp dan proyeksi 14.016 MWh/tahun, tim melanjutkannya ke Buku 35 untuk menghitung LCOE, NPV, dan skema pendanaan proyek. Latihan: petakan tiga pemangku kepentingan disiplin berbeda yang wajib menandatangani gambar proyek PLTS skala utilitas.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan buku ini menjaga konsistensi seri Stepping Stone agar setiap buku fokus dan mendalam. Sumber: Batas Cakupan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup resmi Buku 30 dan jembatan navigasi ke buku lain dalam cabang Konversi Energi dan Termofluida.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rancangan inverter internal atau kontrak keuangan proyek langsung ke dalam cakupan teknik energi surya dasar.</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
<li>Duffie, J. A., Beckman, W. A., &amp; Blair, N. (2020). <em>Solar Engineering of Thermal Processes, Photovoltaics and Wind</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-1-119-54028-1 (hardcover) / 978-1-119-54030-4 (eBook).</li>
<li>Messenger, R. A., &amp; Ventre, J. (2017). <em>Photovoltaic Systems Engineering</em> (4th ed.). CRC Press. ISBN 978-1-315-15143-4. DOI: 10.1201/9781315151434.</li>
<li>Masters, G. M. (2004). <em>Renewable and Efficient Electric Power Systems</em>. John Wiley &amp; Sons. ISBN 0-471-28060-7.</li>
</ul>
