<h1>Takik dan Lubang: Konsentrasi Tegangan dan Faktor Kt</h1>
<h2>Daftar Bab Buku 39</h2>
<p><strong>Batas Cakupan:</strong> Faktor konsentrasi tegangan teoretis Kt pada takik, lubang, bahu poros, dan alur pasak; sensitivitas takik q dan hubungan Kt, q, serta Kf; pembacaan tabel dan diagram Kt untuk geometri umum; penerapan praktis pada desain komponen (bahu poros, lubang baut, alur pereda, dan ruang pasang komponen tetangga). Tabel Kt dan faktor Kf dipakai sebagai rujukan oleh Buku 01 dan 04 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas penentuan Kf secara eksperimental mendalam, analisis FEA konsentrasi tegangan (milik rumpun Gambar Teknik, CAD, dan Simulasi), analisis umur kelelahan siklus penuh (milik Buku 42 dan 43), kegagalan creep (Buku 45), maupun mekanika retakan K_I (Buku 46).</p>

<details><summary><h2>Bab 1: Makna Faktor Konsentrasi Tegangan Teoretis Kt pada Perubahan Penampang Mendadak</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi aliran gaya (force flow), perbedaan tegangan nominal terhadap tegangan puncak lokal, dan peran Kt dalam desain elastis linear.</p>
<details><summary><h3>A. Aliran Gaya dan Mekanisme Penumpukan Tegangan di Dekat Diskontinuitas</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan analogi garis aliran gaya untuk mengidentifikasi lokasi puncak tegangan pada komponen bertakik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan zona rawan konsentrasi tegangan pada komponen bertangga, berlubang, dan beralur sebelum melakukan perhitungan numerik.</p>
<h4>Poin bahasan</h4><ul><li>Konsep garis aliran gaya yang memadat di tepi diskontinuitas.</li><li>Perbedaan tegangan rata-rata jauh dari takik (far-field) dengan tegangan puncak lokal.</li><li>Mengapa perubahan penampang mendadak merusak keseragaman distribusi tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsentrasi tegangan adalah kenaikan intensitas tegangan lokal akibat diskontinuitas geometri; Kt = sigma_max / sigma_nom (tak berdimensi).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi daerah penampang seragam jauh dari takik; 2) Gambar lintasan aliran gaya melewati diskontinuitas; 3) Tandai zona kerapatan garis tertinggi sebagai lokasi sigma_max.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat tarik menerima beban P = 100 kN pada penampang bruto 100 mm x 10 mm sehingga sigma_nom = 100,00 MPa. Jika diskontinuitas memberi Kt = 2,50, sigma_max = 250,00 MPa. Latihan: hitung sigma_max bila P = 120 kN dan Kt = 2,20 (kunci: 264,00 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kondisi material isotropik, homogen, dan elastis linear sebelum terjadi luluh lokal. Analisis FEA rinci berada di rumpun CAD dan Simulasi.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual bagi Bab 2 (pelat berlubang) dan Bab 3 (poros bertingkat).</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Peterson's Stress Concentration Factors, 4th ed., Wiley, Bab 1; Budynas & Nisbett (2020), Shigley's MED, 11th ed., Sec. 3-13.</p>
</details>
<details><summary><h3>B. Notasi, Indeks, dan Konvensi Satuan Faktor Konsentrasi Tegangan</h3></summary>
<p><strong>Catatan:</strong> Menyeragamkan simbol tegangan normal, geser, nominal bruto, nominal neto, dan jari-jari akar takik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kerancuan penggunaan Kt, Kts, Ktn, Ktg, dan Kf saat membaca literatur lintas edisi.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan simbol Kt (normal) dan Kts (geser/torsi).</li><li>Perbedaan acuan Ktn (luas neto) terhadap Ktg (luas bruto).</li><li>Satuan konsisten SI (N, mm, MPa) untuk seluruh variabel geometri dan tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kt = faktor konsentrasi tegangan normal; Kts = faktor geser; Ktn = basis luas neto A_net; Ktg = basis luas bruto A_gross; r atau rho = jari-jari akar takik (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan pasangan (Kt, sigma_nom) selalu memakai basis penampang yang sama: sigma_max = Ktn * sigma_net = Ktg * sigma_gross.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat lebar W = 100 mm, tebal t = 10 mm, lubang d = 20 mm (d/W = 0,20; A_net/A_gross = 0,80). Bila Ktn = 2,51 maka Ktg = 2,51 / 0,80 = 3,14. Latihan: jika d/W = 0,40 dan Ktn = 2,23, hitung Ktg (kunci: 3,72).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas notasi faktor intensitas tegangan K_I, K_II, K_III yang menjadi domain mekanika retakan (Buku 46).</p>
<h4>Keterkaitan</h4><p>Dipakai konsisten pada pembacaan diagram di Bab 2, Bab 7, dan Bab 12.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 3-13; Roark's Formulas for Stress and Strain, 9th ed., McGraw-Hill.</p>
</details>
<details><summary><h3>C. Asumsi Elastisitas Linear dan Perilaku Lokal di Atas Batas Luluh</h3></summary>
<p><strong>Catatan:</strong> Menguraikan batas validitas Kt pada material liat yang mampu meluluh lokal dibanding material rapuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan Kt wajib diterapkan penuh pada pembebanan statik berdasarkan daktilitas material.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan respon statik material liat (elasto-plastis) vs material rapuh.</li><li>Mekanisme redistribusi tegangan lokal saat epsilon > epsilon_y pada baja liat.</li><li>Mengapa Kt selalu kritis pada beban siklik (kelelahan) dan beban kejut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Material liat memiliki regangan gagal e_f >= 5%, sedangkan material rapuh e_f < 5% (ASTM E8/E8M).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi statik: material liat dapat meluluh lokal di akar takik lalu meredistribusi tegangan; material rapuh langsung dibandingkan terhadap Sut atau Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Baja karbon rendah (Sy = 250 MPa) dengan Kt = 2,8 dan sigma_nom = 110 MPa menghasilkan prediksi elastis 308 MPa > Sy sehingga terjadi luluh lokal terbatas. Besi cor kelabu (Sut = 210 MPa, rapuh) pada kondisi sama langsung berisiko retak. Latihan: klasifikasikan besi cor nodular dan kaca soda-kapur terhadap pemakaian Kt statik.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis plastisitas siklik atau pertumbuhan retak lelah (domain Buku 42 dan 46).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan teori kegagalan statik Rankine dan von Mises pada Buku 38 serta batas material rapuh pada Bab 22.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Mechanics of Materials, 10th ed., Pearson, Sec. 4.7; Beer et al. (2020), 8th ed., McGraw-Hill.</p>
</details>
<details><summary><h3>D. Prosedur Umum Menentukan Tegangan Puncak Nominal ke Maksimum</h3></summary>
<p><strong>Catatan:</strong> Menyusun alur kerja lima langkah dalam perhitungan konsentrasi tegangan berbasis tabel dan grafik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan perhitungan tegangan puncak secara sistematis dan dapat diaudit ulang.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi tipe pembebanan (aksial, lentur, torsi, atau kombinasi).</li><li>Pengukuran parameter geometri tak berdimensi (d/W, D/d, r/d).</li><li>Pemilihan acuan penampang neto atau bruto dan verifikasi akhir satuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_nom lentur = M*c/I; aksial = F/A; torsi tau_nom = T*r/J.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung parameter tak berdimensi; (2) Pilih grafik/rumus Peterson atau Shigley; (3) Baca Kt sesuai basis penampang; (4) Hitung sigma_nom pada basis sama; (5) Kalikan sigma_max = Kt * sigma_nom.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pejal d = 30 mm menahan torsi T = 200 N*m sehingga tau_nom = 37,73 MPa. Dengan Kts = 1,45, tau_max = 54,70 MPa. Latihan: hitung tau_max untuk d = 25 mm, T = 180 N*m, Kts = 1,50 (kunci: 88,01 MPa).</p>
<h4>Batas Cakupan</h4><p>Untuk beban kombinasi, Kt diterapkan per komponen tegangan sebelum menggabungkannya dengan von Mises atau Mohr.</p>
<h4>Keterkaitan</h4><p>Menjadi templat kerja untuk Bab 3, Bab 4, Bab 7, dan studi penutup Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Appendix A-15; Pilkey, Pilkey & Bi (2020), Bab 2.</p>
</details>
<details><summary><h3>E. Peta Literatur Grafik dan Tabel Standar Faktor Konsentrasi Tegangan</h3></summary>
<p><strong>Catatan:</strong> Memetakan rujukan utama industri untuk data Kt dari tabel analitik, fotoelastisitas, dan kurva empiris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih sumber grafik Kt yang tepat berdasarkan geometri komponen dan toleransi akurasi desain.</p>
<h4>Poin bahasan</h4><ul><li>Cakupan katalog grafik Peterson (Pilkey & Bi, 2020).</li><li>Pemanfaatan Lampiran A-15 pada Shigley's Mechanical Engineering Design.</li><li>Kapan rumus analitik tertutup (Kirsch, Inglis) mengungguli pembacaan visual grafik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva aproksimasi polinomial dan fungsi pangkat (power-law curve fit) untuk implementasi spreadsheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk poros berbahu, periksa rentang validitas r/d dan D/d sebelum menginterpolasi nilai Kt di antara dua kurva.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bahu poros lentur dengan D/d = 1,50 dan r/d = 0,10, Lampiran A-15 Shigley memberi Kt sekitar 1,70. Gunakan kurva terdekat yang lebih konservatif bila D/d berada di antara 1,2 dan 1,5. Latihan: bandingkan tingkat konservatisme saat memilih kurva D/d = 1,5 vs 1,2 untuk rasio aktual 1,35.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuatan kurva baru menggunakan simulasi elemen hingga (rumpun CAD dan Simulasi).</p>
<h4>Keterkaitan</h4><p>Menjadi acuan sumber data bagi seluruh bab geometri spesifik pada Bab 2 hingga Bab 21.</p>
<h4>Kesalahan umum</h4><p>Membaca kurva pada skala logaritmik secara linear sering menimbulkan galat 10 hingga 20 persen.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), 4th ed., Wiley; Young, Budynas & Sadegh (2020), Roark's Formulas, 9th ed.</p>
</details>
</details>

<details><summary><h2>Bab 2: Kt pada Lubang Kecil di Pelat Tarik dan Lebar Pelat Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi analitik Kirsch (1898) untuk pelat tak hingga dan koreksi Howland (1930) pada pelat berlebar hingga dengan basis neto maupun bruto.</p>
<details><summary><h3>A. Solusi Elastisitas Kirsch (1898) untuk Lubang Lingkaran pada Pelat Tak Hingga</h3></summary>
<p><strong>Catatan:</strong> Menurunkan distribusi tegangan melingkar di sekeliling tepi lubang lingkaran akibat tarik uniaksial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tegangan tepi lubang pada sudut sembarang theta dan membuktikan nilai klasik Kt = 3.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan tegangan tangensial sigma_theta pada tepi r = a.</li><li>Posisi puncak tarik (+3*sigma) di theta = 90 derajat dan 270 derajat.</li><li>Posisi tegangan tekan (-1*sigma) di theta = 0 derajat dan 180 derajat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma = tegangan tarik jauh; a = jari-jari lubang; y = jarak radial dari pusat lubang; theta = sudut dari sumbu beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Tepi lubang: sigma_theta = sigma * (1 - 2*cos(2*theta)). Garis melintang (theta = 90 deg): sigma_x = sigma * (1 + 0,5*(a/y)^2 + 1,5*(a/y)^4).</p>
<h4>Contoh &amp; latihan</h4><p>Pada y = 2a dari pusat lubang, sigma_x/sigma = 1 + 0,5*(0,25) + 1,5*(0,0625) = 1,22. Pada y = 3a turun menjadi 1,07. Latihan: hitung rasio tegangan pada y = 4a (kunci: 1,037).</p>
<h4>Batas Cakupan</h4><p>Hanya tepat jika lebar pelat W >= 10d sehingga efek tepi luar dapat diabaikan.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar penurunan pelat berlebar hingga pada Subbab 2B dan lubang elips pada Bab 5.</p>
<p><strong>Sumber:</strong> Kirsch (1898), VDI-Zeitschrift 42(29); Pilkey, Pilkey & Bi (2020), Chart 4.1.</p>
</details>
<details><summary><h3>B. Koreksi Lebar Pelat Hingga: Rumus Polinomial Howland dan Pilkey</h3></summary>
<p><strong>Catatan:</strong> Menerapkan koreksi lebar hingga untuk rasio d/W dari 0 hingga 0,5 berbasis penampang neto.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Ktn dan Ktg secara akurat pada pelat struktural maupun strip uji berlubang.</p>
<h4>Poin bahasan</h4><ul><li>Definisi rasio x = d/W dan penurunan Ktn seiring naiknya d/W.</li><li>Kenaikan tajam Ktg saat d/W membesar akibat berkurangnya luas sisa.</li><li>Perbandingan akurasi polinomial Pilkey terhadap data elemen hingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ktn = 3,000 - 3,140*(d/W) + 3,667*(d/W)^2 - 1,527*(d/W)^3; sigma_net = F / ((W - d)*t).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung x = d/W; (2) Evaluasi Ktn dari polinomial Pilkey; (3) Hitung sigma_net = F/((W-d)*t); (4) Hitung sigma_max = Ktn * sigma_net.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat W = 100 mm, t = 10 mm, d = 20 mm, F = 80 kN. x = 0,20, Ktn = 2,506, sigma_net = 100,00 MPa, sigma_max = 250,65 MPa, Ktg = 3,133. Latihan: W = 100 mm, t = 8 mm, d = 30 mm, F = 56 kN (kunci: Ktn = 2,347, sigma_max = 234,68 MPa).</p>
<h4>Batas Cakupan</h4><p>Polinomial valid untuk d/W <= 0,5 dan lubang terpusat di sumbu simetri pelat.</p>
<h4>Keterkaitan</h4><p>Rujukan langsung bagi kasus lubang baut tunggal pada Bab 10.</p>
<p><strong>Sumber:</strong> Howland (1930), Phil. Trans. R. Soc. Lond. A 229; Pilkey, Pilkey & Bi (2020), Chart 4.1.</p>
</details>
<details><summary><h3>C. Pelat Berlubang di Bawah Tegangan Biaksial dan Geser Murni</h3></summary>
<p><strong>Catatan:</strong> Menggunakan prinsip superposisi untuk memperoleh Kt pada tegangan biaksial dan geser murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan tegangan tepi lubang maksimum pada kulit bejana tekan dan panel pesawat.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi solusi Kirsch untuk sigma_1 dan sigma_2.</li><li>Dinding silinder tipis (sigma_2 = 0,5*sigma_1) memberi Kt = 2,5.</li><li>Biaksial sama memberi Kt = 2,0 dan geser murni memberi Kt = 4,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_theta = sigma_1*(1 - 2*cos(2*theta)) + sigma_2*(1 + 2*cos(2*theta)).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi theta = 90 deg memberi sigma_theta,max = 3*sigma_1 - sigma_2 (bila sigma_1 >= sigma_2).</p>
<h4>Contoh &amp; latihan</h4><p>Pelat dinding silinder menerima sigma_1 = 80 MPa dan sigma_2 = 40 MPa: sigma_max = 3(80) - 40 = 200 MPa (Kt = 2,50). Geser murni tau = 60 MPa memberi puncak 240 MPa (Kt = 4,00). Latihan: hitung puncak untuk sigma_1 = sigma_2 = 90 MPa (kunci: 180 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup efek pelengkungan cangkang silinder berjari-jari kecil.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan kriteria kegagalan bejana tekan di Buku 38.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Sec. 4.3; Timoshenko & Goodier (1970), 3rd ed.</p>
</details>
<details><summary><h3>D. Mode Gagal Dominan di Sekitar Lubang Pelat Tarik</h3></summary>
<p><strong>Catatan:</strong> Membedakan luluh lokal tepi lubang, robekan penampang neto, dan tekuk lokal tekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih modus pemeriksaan kritis berdasarkan jenis beban dan rasio d/W.</p>
<h4>Poin bahasan</h4><ul><li>Inisiasi retak di garis melintang ekuator lubang.</li><li>Pelebaran zona plastis menuju tepi luar pelat.</li><li>Tekuk bibir lubang pada pelat tipis berbeban tekan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi ligamen eta = (W - d) / W.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sigma_net terhadap Sy/n untuk luluh penampang neto, dan sigma_max = Ktn*sigma_net terhadap batas luluh lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada d/W = 0,50, efisiensi ligamen hanya 50% sehingga penampang neto cepat meluluh meskipun Ktn turun menjadi 2,16. Latihan: hitung efisiensi ligamen pelat W = 120 mm dengan lubang d = 30 mm (kunci: 0,75).</p>
<h4>Batas Cakupan</h4><p>Sobek geser ujung (tear-out) akibat pin berbeban dibahas terpisah pada Bab 20.</p>
<h4>Keterkaitan</h4><p>Terkait erat dengan penguatan tepi lubang dan alur pereda di Bab 19.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. J4; Pilkey, Pilkey & Bi (2020), Bab 4.</p>
</details>
<details><summary><h3>E. Lubang Eksentrik Dekat Tepi Pelat</h3></summary>
<p><strong>Catatan:</strong> Menganalisis lonjakan konsentrasi tegangan ketika jarak pusat lubang ke tepi pelat tidak simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi kenaikan Kt akibat kesalahan toleransi pengeboran atau keterbatasan ruang pasang.</p>
<h4>Poin bahasan</h4><ul><li>Definisi jarak tepi e dari pusat lubang ke sisi terdekat pelat.</li><li>Kenaikan eksponensial Kt saat rasio a/e mendekati 1.</li><li>Rekomendasi jarak tepi minimum dalam praktik sambungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>e = jarak pusat lubang ke tepi bebas; a = d/2; ligamen sisi sempit = e - a.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan grafik Peterson untuk lubang dekat tepi semi-tak hingga; jaga e >= 1,5*d.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang d = 20 mm (a = 10 mm) dengan jarak tepi e = 15 mm (a/e = 0,67) menaikkan Kt bruto melampaui 3,5. Latihan: tentukan jarak tepi minimum praktis untuk baut M16 berlubang 18 mm (kunci: e >= 27 mm).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pelat datar tarik, bukan mata pengangkat berbeban pin.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar praktis untuk lubang baut pada Bab 10.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 4.4; Budynas & Nisbett (2020), Bab 8.</p>
</details>
<details><summary><h3>F. Pemeriksaan Silang Antara Rumus Neto dan Bruto pada Pelat Berlubang</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan verifikasi dua jalur agar tidak terjadi kesalahan faktor ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit lembar hitung desain pelat berlubang secara cepat untuk mendeteksi kekeliruan basis luas.</p>
<h4>Poin bahasan</h4><ul><li>Keterkaitan matematis Ktg = Ktn / (1 - d/W).</li><li>Bahaya mengalikan Ktn dengan sigma_gross.</li><li>Bahaya mengalikan Ktg dengan sigma_net.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_gross = F / (W*t); sigma_net = F / ((W - d)*t); Ktg/Ktn = W/(W - d).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu cek identitas: Ktn * sigma_net == Ktg * sigma_gross dalam toleransi 0,5%.</p>
<h4>Contoh &amp; latihan</h4><p>Pada d/W = 0,50, Ktn = 2,156 dan Ktg = 4,312. Untuk F = 1000 N, W = 120 mm, t = 30 mm: puncak = 1,198 MPa dari kedua jalur. Latihan: buktikan kesetaraan puncak pada d/W = 0,25 dan Ktn = 2,42.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk pelat dengan lubang majemuk (Bab 18).</p>
<h4>Keterkaitan</h4><p>Menyiapkan disiplin verifikasi sebelum Bab 12.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 4.1; Howland (1930).</p>
</details>
</details>

<details><summary><h2>Bab 3: Kt pada Bahu Poros Bertingkat dengan Jari-Jari Fillet Berbeda</h2></summary>
<p><strong>Catatan:</strong> Poros bertingkat adalah komponen transmisi daya paling sering gagal di bahu fillet. Bab ini mengupas geometri D, d, r dan pengaruhnya pada lentur, torsi, serta aksial.</p>
<details><summary><h3>A. Geometri Bahu Poros Bertingkat dan Parameter Kontrol D/d serta r/d</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan ukuran kunci bahu poros sebagai dasar pembacaan seluruh grafik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur parameter D, d, h = (D - d)/2, dan r secara tepat dari gambar teknik.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan tinggi bahu h dengan rasio diameter D/d.</li><li>Pengaruh tajamnya jari-jari fillet r/d.</li><li>Basis tegangan nominal selalu diameter kecil d.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D = diameter besar (mm); d = diameter kecil (mm); r = jari-jari fillet (mm); h = (D - d)/2.</p>
<h4>Rumus &amp; prosedur</h4><p>sigma_b,nom = 32*M/(pi*d^3); tau_nom = 16*T/(pi*d^3); sigma_a,nom = 4*F/(pi*d^2).</p>
<h4>Contoh &amp; latihan</h4><p>Poros D = 56 mm, d = 40 mm, r = 4 mm, M = 250 N*m: sigma_b,nom = 39,79 MPa. Dengan Kt = 1,85, sigma_max = 73,61 MPa. Latihan: hitung sigma_b,nom untuk d = 50 mm dan M = 400 N*m (kunci: 32,59 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bahu terpotong alur pasak (Bab 4).</p>
<h4>Keterkaitan</h4><p>Acuan langsung pemilihan jari-jari fillet terhadap bantalan pada Bab 21.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. A-15-8, A-15-9, A-15-15.</p>
</details>
<details><summary><h3>B. Mode Gagal pada Fillet Bahu Poros di Bawah Beban Lentur dan Torsi</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi posisi inisiasi retak di sepanjang lengkung fillet berdasarkan arah beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lokasi retak antara lentur (tegak lurus sumbu) dan torsi (45 derajat).</p>
<h4>Poin bahasan</h4><ul><li>Puncak lentur pada serat terluar transisi fillet dekat d.</li><li>Puncak torsi akibat tegangan geser teramplifikasi menjadi tarik 45 derajat.</li><li>Sensitivitas terhadap cacat permukaan pembubutan kasar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kts = faktor geser torsi; Kt = faktor lentur atau aksial.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika torsi dominan evaluasi Kts; jika lentur dominan evaluasi Kt.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pompa retak melintang di radius r = 1 mm pada d = 40 mm (r/d = 0,025). Kenaikan r ke 3 mm menurunkan Kt dari sekitar 2,4 ke 1,7. Latihan: hitung penurunan persen (kunci: 29,2%).</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung umur siklus patah lelah (Buku 42).</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan langkah reduksi Kt melalui alur pereda di Bab 9.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Bab 3; Collins, Busby & Staab (2010).</p>
</details>
<details><summary><h3>C. Aproksimasi Kurva Power-Law Shigley (Kt = A * (r/d)^b)</h3></summary>
<p><strong>Catatan:</strong> Memakai persamaan pangkat untuk menghitung Kt bahu poros secara cepat pada spreadsheet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Kt numerik tanpa galat paralaks pembacaan grafik kertas.</p>
<h4>Poin bahasan</h4><ul><li>Konstanta A dan b pada Tabel A-15 Shigley.</li><li>Rentang validitas r/d terhadap akurasi regresi.</li><li>Perbandingan dengan interpolasi visual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kt = A * (r/d)^b dengan parameter empiris A > 0 dan b < 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih baris D/d terdekat, ambil A dan b sesuai mode beban, lalu hitung Kt.</p>
<h4>Contoh &amp; latihan</h4><p>Lentur D/d = 1,50 (A = 0,93832; b = -0,25759) pada r/d = 0,10 memberi Kt = 1,70. Latihan: hitung Kt pada r/d = 0,05 (kunci: 2,03).</p>
<h4>Batas Cakupan</h4><p>Ekstrapolasi di luar rentang r/d 0,01–0,30 menghasilkan galat besar.</p>
<h4>Keterkaitan</h4><p>Dimanfaatkan pada latihan optimasi fillet Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-15-9.</p>
</details>
<details><summary><h3>D. Kesalahan Bengkel pada Transisi Bahu dan Jari-Jari Pahat Bubut</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan gambar teknik dengan realitas radius ujung pahat bubut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari ketidaksesuaian antara fillet ideal pada CAD dan sudut tajam aktual.</p>
<h4>Poin bahasan</h4><ul><li>Risiko pahat lancip meninggalkan takik mikro.</li><li>Toleransi radius agar tidak menabrak chamfer bantalan.</li><li>Inspeksi dengan radius gauge.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_max,bearing = chamfer katalog bantalan; r_fillet <= r_max,bearing.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan toleransi radius eksplisit pada gambar kerja, misalnya R 1,5 +0/-0,2 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan 6208 memiliki chamfer r_s,min = 1,1 mm; fillet R 2,0 mm membuat cincin dalam tidak duduk rapat. Gunakan R 0,8 mm atau alur DIN 509. Latihan: cek kecocokan poros R 1,0 mm terhadap r_s,min = 1,5 mm.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CNC CAM (rumpun Manufaktur).</p>
<h4>Keterkaitan</h4><p>Mengarah langsung ke ruang pasang komponen tetangga pada Bab 21.</p>
<p><strong>Sumber:</strong> ISO 582 / SKF Rolling Bearings Catalogue; DIN 509.</p>
</details>
<details><summary><h3>E. Keputusan Desain: Memilih Perbandingan D/d dan r/d secara Ekonomis</h3></summary>
<p><strong>Catatan:</strong> Menyeimbangkan penurunan Kt terhadap massa poros, bantalan, dan biaya pembubutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat keputusan ukuran bahu poros yang layak secara kekuatan dan perakitan.</p>
<h4>Poin bahasan</h4><ul><li>D/d > 1,5 menaikkan Kt tanpa manfaat berarti.</li><li>r/d > 0,15 menunjukkan pelandaian penurunan Kt.</li><li>Pilihan fillet standar vs bahu ber-spacer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik hasil menurun (diminishing returns) untuk r/d > 0,15.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan persen turun Kt per mm tambahan radius.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan r/d dari 0,02 ke 0,06 jauh lebih efektif dibanding 0,16 ke 0,20. Pada d = 40 mm, pilih r = 2,5–4,0 mm bila ruang cukup. Latihan: hitung persen pengurangan tegangan bila Kt turun dari 2,10 ke 1,68 (kunci: 20,0%).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis defleksi poros (Buku 04).</p>
<h4>Keterkaitan</h4><p>Disintesiskan kembali pada studi kasus Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7; Norton (2020), 6th ed.</p>
</details>
</details>

<details><summary><h2>Bab 4: Kt pada Alur Pasak, Alur Reteni, dan Alur Ulir Ujung Poros</h2></summary>
<p><strong>Catatan:</strong> Fitur fungsional poros seperti alur pasak, alur snap ring, dan alur pengunci ulir merupakan penyumbang terbesar kegagalan torsi-lentur.</p>
<details><summary><h3>A. Jenis Alur Pasak: End-Mill (Profile) vs Sled-Runner Menurut DIN 6885</h3></summary>
<p><strong>Catatan:</strong> Membandingkan geometri ujung alur pasak dan implikasinya terhadap Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tipe alur pasak yang tepat untuk menurunkan Kt ujung alur.</p>
<h4>Poin bahasan</h4><ul><li>Ciri profile (frais jari) yang berakhir tegak.</li><li>Ciri sled-runner (frais cakram) yang melandai mulus.</li><li>Nilai tipikal Kt dan Kts dari Shigley dan Pedersen (2010).</li></ul>
<h4>Definisi &amp; notasi</h4><p>b = lebar pasak; t = kedalaman alur; r = radius sudut dasar alur (DIN 6885).</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi awal Shigley Table 7-1: profile Kt ~ 2,14, Kts ~ 3,0; sled-runner Kt ~ 1,6, Kts ~ 2,2.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 40 mm beralur DIN 6885 menahan T = 320 N*m sehingga tau_nom = 25,46 MPa. Dengan Kts = 2,93 (r = 0,6 mm, Pedersen 2010), tau_max = 74,61 MPa. Latihan: hitung tau_nom untuk d = 50 mm dan T = 500 N*m (kunci: 20,37 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk rasio dimensi DIN 6885 standar.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 13 dan 14 saat memeriksa poros beralur pasak.</p>
<p><strong>Sumber:</strong> Pedersen (2010), J. Strain Analysis Vol. 45; DIN 6885-1; Budynas & Nisbett (2020), Table 7-1.</p>
</details>
<details><summary><h3>B. Pengaruh Jari-Jari Sudut Dasar Alur Pasak terhadap Kts Torsi</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan sensitivitas ekstrem sudut dasar alur pasak terhadap perubahan radius r kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan radius sudut minimum pada gambar kerja poros beralur pasak.</p>
<h4>Poin bahasan</h4><ul><li>Puncak torsi tepat di sudut dalam dasar alur.</li><li>Kenaikan Kts saat r turun dari 0,6 mm ke 0,4 mm.</li><li>Batas toleransi radius DIN 6885.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r/d = rasio radius fillet dasar alur pasak terhadap diameter poros.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada d = 100 mm DIN 6885 (b = 28 mm, t = 10 mm), r = 0,4 mm menaikkan Kts dari 2,93 ke 3,32 (+13,3%).</p>
<h4>Contoh &amp; latihan</h4><p>Jika tau_nom = 45 MPa, r = 0,4 mm memberi tau_max = 149,4 MPa vs 131,9 MPa pada r = 0,6 mm. Latihan: hitung selisihnya (kunci: 17,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tegangan tumpu samping pasak (Elemen Mesin).</p>
<h4>Keterkaitan</h4><p>Menyiapkan argumen kontrol pahat end-mill Bab 17.</p>
<p><strong>Sumber:</strong> Pedersen (2010); Pilkey, Pilkey & Bi (2020), Sec. 5.6.</p>
</details>
<details><summary><h3>C. Alur Cincin Penahan (Retaining Ring Groove) DIN 471</h3></summary>
<p><strong>Catatan:</strong> Menganalisis konsentrasi tegangan tinggi akibat alur sempit berjari-jari kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Kt pada alur cincin penahan dan memilih lokasi penempatan aman.</p>
<h4>Poin bahasan</h4><ul><li>Geometri alur sempit (d_2, t_g, r_g).</li><li>Nilai Kt sering melampaui 3,0–5,0.</li><li>Penempatan di zona momen lentur rendah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_2 = diameter dasar alur; t_g = (d_1 - d_2)/2; r_g = radius pojok dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi awal Shigley Table 7-1: Kt ~ 5,0 lentur, Kts ~ 3,0 torsi bila r_g sangat tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ujung poros bebas bermomen rendah, alur retaining ring aman; penempatannya di tengah bentang sangat berbahaya. Latihan: dua alternatif pengganti retaining ring di zona momen tinggi?</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas beban aksial cincin (katalog DIN 471).</p>
<h4>Keterkaitan</h4><p>Melengkapi ruang komponen Bab 21.</p>
<p><strong>Sumber:</strong> DIN 471; Budynas & Nisbett (2020), Sec. 7-4.</p>
</details>
<details><summary><h3>D. Alur Ulir (Thread Relief) dan Ujung Ulir Terpotong</h3></summary>
<p><strong>Catatan:</strong> Mengkaji konsentrasi tegangan pada peralihan batang silindris dan ulir pengunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah patahan di akar ulir pertama melalui undercut terukur.</p>
<h4>Poin bahasan</h4><ul><li>Beban terpusat pada akar ulir pertama.</li><li>Rasio radius akar terhadap kedalaman ulir.</li><li>Keunggulan ulir rol dibanding bubut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_r = diameter inti; sigma_nom berbasis luas tarik A_t atau pi*d_r^2/4.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi awal Kt lentur ulir standar metrik ISO berkisar 2,5–3,5.</p>
<h4>Contoh &amp; latihan</h4><p>Poros M30x2 pada lentur bolak-balik rentan retak di akar ulir pertama; relief groove mulus memindahkan transisi ke radius terkendali. Latihan: bandingkan kekerasan akar ulir rol vs bubut.</p>
<h4>Batas Cakupan</h4><p>Distribusi beban antar-gigi ulir rinci ada di Buku Sambungan Berulir.</p>
<h4>Keterkaitan</h4><p>Terkait akar ulir sekilas Bab 16 dan perlakuan permukaan Bab 17.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 8-11; ISO 898-1.</p>
</details>
<details><summary><h3>E. Prosedur Pemeriksaan Kombinasi Alur pada Satu Poros Transmisi</h3></summary>
<p><strong>Catatan:</strong> Menyusun checklist agar alur pasak, bahu, dan snap ring tidak berhimpitan destruktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi zona paling kritis pada poros dengan beberapa fitur takik.</p>
<h4>Poin bahasan</h4><ul><li>Jarak aksial minimum (prinsip Saint-Venant).</li><li>Menghindari alur pasak menembus kaki fillet.</li><li>Pemisahan pemeriksaan tegangan tiap irisan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip Saint-Venant: gangguan meluruh pada jarak 1–2 kali dimensi diskontinuitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar semua irisan bertakik, hitung M/T/d aktual, tetapkan Kt/Kts terpisah, pilih irisan puncak tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Menghentikan alur pasak minimal 5 mm sebelum awal fillet mencegah superposisi tegangan. Latihan: tentukan jarak aman dua alur pasak berturutan pada poros d = 40 mm.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan FEA 3D jika dua takik sangat berdekatan.</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan pada studi kasus Bab 14.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Bab 3; Mott et al. (2018).</p>
</details>
</details>

<details><summary><h2>Bab 5: Kt pada Takik V, Takik U, dan Lubang Elips pada Batang Tarik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan Inglis (1913) untuk lubang elips sebagai jembatan teoretis menuju takik tajam V dan U serta batas awal retak.</p>
<details><summary><h3>A. Persamaan Inglis (1913) untuk Lubang Elips pada Pelat Tarik</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan rasio sumbu elips (a/b) dan radius ujung rho terhadap Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Kt lubang elips dan memprediksi efek orientasi elips.</p>
<h4>Poin bahasan</h4><ul><li>Rumus Kt = 1 + 2a/b = 1 + 2*sqrt(a/rho).</li><li>Kasus lingkaran (a = b) memulihkan Kt = 3.</li><li>Sumbu panjang sejajar beban menurunkan Kt.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = setengah sumbu melintang beban; b = sejajar beban; rho = b^2/a.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Kt = 1 + 2*(a/b). Bila diputar 90 derajat, tukar a dan b.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang elips a = 12 mm, b = 4 mm memiliki rho = 1,33 mm dan Kt = 7,00. Diputar 90 deg turun menjadi 1,67. Latihan: hitung Kt untuk a = 15 mm, b = 5 mm (kunci: 7,00).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk lubang elips tunggal pelat lebar elastis linear.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa retak tajam (rho -> 0) merusak validitas Kt (Bab 22).</p>
<p><strong>Sumber:</strong> Inglis (1913), Trans. Inst. Naval Architects 55; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>B. Perbandingan Takik V dan Takik U pada Batang Tarik Datar</h3></summary>
<p><strong>Catatan:</strong> Membedakan sudut bukaan takik V terhadap dasar melingkar takik U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih bentuk takik ber-Kt lebih rendah untuk kedalaman sama.</p>
<h4>Poin bahasan</h4><ul><li>Radius akar rho jauh lebih dominan dibanding sudut bukaan.</li><li>Kedalaman takik t dan lebar sisa neto d.</li><li>Grafik Peterson Chart 2.1 dan 2.2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>h = lebar total; d = lebar neto; t = (h - d)/2; r = radius akar.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan t/r atau r/d dan H/d untuk membaca Ktn takik U/V simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 8 mm, takik U (r = 4 mm -> r/t = 0,50) jauh lebih ramah dibanding takik V (r = 0,5 mm -> r/t = 0,0625). Latihan: efek memperbesar sudut V dari 30 deg ke 120 deg pada r konstan?</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup takik impak Charpy.</p>
<h4>Keterkaitan</h4><p>Relevan untuk alur pelepas tegangan Bab 9.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 2.1-2.5; Budynas & Nisbett (2020), Fig. A-15-1.</p>
</details>
<details><summary><h3>C. Takik Keliling Melingkar (Circumferential Groove) pada Batang Silinder</h3></summary>
<p><strong>Catatan:</strong> Menganalisis alur U melingkar simetris pada poros pejal akibat tarik, lentur, dan torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperoleh Kt/Kts untuk alur pelumasan dan alur pelepas poros.</p>
<h4>Poin bahasan</h4><ul><li>Definisi D (luar), d (dasar alur), dan r.</li><li>Perbedaan Kt untuk aksial, lentur, dan torsi.</li><li>Pengaruh r/d kecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_a,nom = 4F/(pi*d^2); sigma_b,nom = 32M/(pi*d^3); tau_nom = 16T/(pi*d^3).</p>
<h4>Rumus &amp; prosedur</h4><p>Baca grafik Shigley Fig. A-15-13 (torsi), A-15-14 (lentur), atau Peterson Chart 3.1.</p>
<h4>Contoh &amp; latihan</h4><p>Alur melingkar d = 30 mm, D = 36 mm, r = 1,5 mm menghasilkan Kt lentur lebih tinggi dari Kts torsi. Latihan: mengapa tegangan nominal selalu memakai d dasar alur?</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk alur keliling penuh; alur pasak di Bab 4.</p>
<h4>Keterkaitan</h4><p>Digunakan saat menghitung alur pereda Bab 9.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Appendix A-15; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>D. Takik Asimetris dan Efek Kelengkungan Tepi Tunggal</h3></summary>
<p><strong>Catatan:</strong> Memahami distribusi tegangan pada takik satu sisi vs simetris dua sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pergeseran sumbu netral akibat takik tunggal pelat tarik.</p>
<h4>Poin bahasan</h4><ul><li>Eksentrisitas garis aksi gaya pada penampang neto.</li><li>Momen lentur sekunder menambah puncak akar takik.</li><li>Koreksi tegangan nominal takik tunggal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>e = pergeseran pusat berat neto; M_sek = F * e.</p>
<h4>Rumus &amp; prosedur</h4><p>Total nominal menggabungkan aksial neto dan lentur sekunder sebelum dikalikan Kt.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat lebar 100 mm bertakik tunggal 20 mm (neto 80 mm) mengalami pergeseran pusat berat 10 mm sehingga timbul momen sekunder 10*F N*mm. Latihan: bandingkan simpangan takik tunggal 20 mm vs takik ganda 10 mm.</p>
<h4>Batas Cakupan</h4><p>Batas elastis tanpa tekuk samping.</p>
<h4>Keterkaitan</h4><p>Melengkapi lubang eksentrik Subbab 2E.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 2.3; Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>E. Kriteria Batas Aman Awal untuk Komponen Bertakik Statik</h3></summary>
<p><strong>Catatan:</strong> Mengatur pemakaian faktor keamanan pada material liat vs rapuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan faktor aman desain awal proporsional terhadap ketidakpastian takik.</p>
<h4>Poin bahasan</h4><ul><li>Faktor keamanan luluh lokal vs patah rapuh.</li><li>Evaluasi batas bawah radius toleransi (r_min).</li><li>Pengecekan ulang untuk beban siklik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_statik = Sy/(Kt*sigma_nom) atau n_patah = Sut/(Kt*sigma_nom).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu evaluasi r_min karena menghasilkan Kt tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar R 2,0 +/- 0,4 mm wajib memakai r_min = 1,6 mm dalam perhitungan. Latihan: mengapa n_statik = 1,5 berbasis luluh lokal tidak otomatis aman terhadap kelelahan?</p>
<h4>Batas Cakupan</h4><p>Perancangan umur kelelahan tak terhingga di Buku 42.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan sensitivitas takik q Bab 6.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 5-2; Juvinall & Marshek (2020).</p>
</details>
</details>

<details><summary><h2>Bab 6: Sensitivitas Takik q dan Hubungan Kt, q, serta Kf</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani faktor geometri murni Kt dengan faktor efektif beban berulang Kf melalui sensitivitas takik q milik material dan radius akar.</p>
<details><summary><h3>A. Pengertian Sensitivitas Takik q dan Rentang Nilainya (0 sampai 1)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa material nyata tidak selalu mengalami penurunan kekuatan penuh sebesar Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan q = 0 dan q = 1 secara fisik.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan struktur mikro butir dan gradien tegangan.</li><li>Baja kuat lebih sensitif (q -> 1) dibanding baja lunak atau besi cor.</li><li>Lubang besar cenderung memiliki q tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q = (Kf - 1) / (Kt - 1), dengan 0 <= q <= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor efektif: Kf = 1 + q * (Kt - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Komponen baja Kt = 2,20 dengan q = 0,850 memberi Kf = 2,020. Latihan: untuk Kt = 2,40 dan q = 0,830, hitung Kf (kunci: 2,163).</p>
<h4>Batas Cakupan</h4><p>Kurva S-N dan diagram Goodman tidak dibahas di sini (Buku 42).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 13.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-32) & (6-33); Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>B. Persamaan Neuber untuk Estimasi q pada Baja dan Paduan Aluminium</h3></summary>
<p><strong>Catatan:</strong> Menyajikan persamaan aproksimasi Neuber berbasis konstanta sqrt(a) dan radius r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung q secara analitik tanpa membaca kurva manual.</p>
<h4>Poin bahasan</h4><ul><li>q = 1 / (1 + sqrt(a) / sqrt(r)).</li><li>Ketergantungan sqrt(a) terhadap Sut.</li><li>Perbedaan sqrt(a) antara lentur dan torsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sqrt(a) = konstanta Neuber (mm^0,5); r = radius takik (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada baja, sqrt(a) turun saat Sut naik sehingga q mendekati 1.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan sqrt(a) = 0,25 dan r = 2,0 mm, q = 0,850; pada r = 0,5 mm turun ke 0,739. Latihan: hitung q bila r = 4,0 mm (kunci: 0,889).</p>
<h4>Batas Cakupan</h4><p>Efektif untuk radius r <= 3,8 mm dan suhu ruang.</p>
<h4>Keterkaitan</h4><p>Mengoreksi anggapan keliru bahwa mengecilkan radius menguntungkan.</p>
<p><strong>Sumber:</strong> Neuber (1946); Budynas & Nisbett (2020), Eq. (6-34) & (6-35).</p>
</details>
<details><summary><h3>C. Kurva Sensitivitas Takik Peterson untuk Baja dan Aluminium</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kurva Peterson terhadap persamaan Neuber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca q dari kurva Fig. 6-26 dan 6-27 Shigley.</p>
<h4>Poin bahasan</h4><ul><li>Kurva keluarga Sut pada sumbu radius r.</li><li>Tren baja lunak vs quenched & tempered.</li><li>Besi cor kelabu q ~ 0–0,2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q_b = lentur/aksial; q_s = torsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan garis Sut terdekat, tarik vertikal dari r, baca q.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja Sut = 560 MPa, r = 2 mm, estimasi q ~ 0,80–0,85; baja Sut = 1400 MPa mendekati 0,95. Latihan: mengapa baja sangat kuat kurang toleran takik?</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pengujian sensitivitas eksperimental.</p>
<h4>Keterkaitan</h4><p>Digunakan kembali pada perlakuan permukaan Bab 17.</p>
<p><strong>Sumber:</strong> Peterson (1959); Budynas & Nisbett (2020), Fig. 6-26 & 6-27.</p>
</details>
<details><summary><h3>D. Pemeriksaan Konservatif Menggunakan q = 1 (Kf = Kt)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kapan perancang boleh memakai jalan pintas Kf = Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyederhanakan estimasi awal saat data Sut belum final.</p>
<h4>Poin bahasan</h4><ul><li>Batas atas Kf dibatasi Kt.</li><li>Konsekuensi bobot berlebih bila dipakai pada baja lunak.</li><li>Sanity check cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kf,max = Kt ketika q = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Kf = Kt di konsep awal; perhalus q setelah material pasti.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Kt = 2,5 dan q aktual 0,72, Kf = 2,08; asumsi Kf = 2,5 konservatif +20,2%. Latihan: hitung selisih persen konservatisme untuk Kt = 3,0, q = 0,80 (kunci: +15,4%).</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan analisis akhir komponen sensitif berat.</p>
<h4>Keterkaitan</h4><p>Memperkuat hubungan estimasi Kt ke Buku 42.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 6; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>E. Kesalahan Membandingkan Kf Dua Material dengan Radius Berbeda</h3></summary>
<p><strong>Catatan:</strong> Mencegah salah tafsir saat mengganti material tanpa menghitung ulang q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi tradeoff kenaikan kekuatan tarik vs kenaikan sensitivitas takik.</p>
<h4>Poin bahasan</h4><ul><li>Material lunak lebih toleran cacat kecil.</li><li>Baja keras sensitif goresan bubut.</li><li>Perbandingan margin desain menyeluruh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio efektif beban sebanding Kf * sigma_nom / S_e.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung paralel kedua kandidat memakai r sama dan Sut masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Ganti baja Sut = 450 MPa (q ~ 0,68) ke 1200 MPa (q ~ 0,94) pada Kt = 2,5 menaikkan Kf dari 2,02 ke 2,41 (+19,3%). Latihan: simulasi bila r ikut diperhalus.</p>
<h4>Batas Cakupan</h4><p>Diagram Goodman penuh di Buku 42.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 17.</p>
<p><strong>Sumber:</strong> Dowling (2013), 4th ed., Pearson.</p>
</details>
</details>

<details><summary><h2>Bab 7: Pembacaan Diagram Kt untuk Lentur, Tarik, dan Torsi Poros Berbahu</h2></summary>
<p><strong>Catatan:</strong> Satu geometri bahu poros menghasilkan tiga nilai Kt yang berbeda tergantung mode pembebanannya. Bab ini menguraikan cara membaca dan memisahkan ketiga diagram.</p>
<details><summary><h3>A. Pemisahan Diagram Aksial, Lentur, dan Torsi untuk Geometri Identik</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan urutan tipikal Kt_aksial > Kt_lentur > Kts_torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih grafik tepat dan mencegah penggunaan grafik lentur untuk torsi.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan gradien tegangan torsi, lentur, dan aksial.</li><li>Pemetaan Lampiran A-15 Shigley.</li><li>Pemeriksaan silang pada r/d = 0,10.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kt_a = aksial; Kt_b = lentur; Kts = torsi geser.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tegangan nominal pada d, lalu kalikan faktor grafik mode beban terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 45 mm: M = 300 N*m (sigma_b = 33,53 MPa), T = 450 N*m (tau = 25,15 MPa), F = 18 kN (sigma_a = 11,32 MPa). Wajib pakai Kt masing-masing. Latihan: urutkan risiko kenaikan tegangan pada D/d = 1,50, r/d = 0,10.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada beban kuasi-statik atau amplitudo terpisah.</p>
<h4>Keterkaitan</h4><p>Prasyarat tegangan von Mises lokal Subbab 7B.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. A-15-7, A-15-8, A-15-9.</p>
</details>
<details><summary><h3>B. Menggabungkan Tegangan Lokal Berbasis von Mises untuk Beban Majemuk</h3></summary>
<p><strong>Catatan:</strong> Menerapkan energi distorsi maksimum (Buku 38) pada tegangan lokal yang dikalikan Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sigma_vm lokal di bahu poros secara konservatif.</p>
<h4>Poin bahasan</h4><ul><li>sigma_x = Kt_a*sigma_a + Kt_b*sigma_b.</li><li>tau_xy = Kts*tau_t.</li><li>sigma_vm = sqrt(sigma_x^2 + 3*tau_xy^2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_vm = tegangan ekivalen von Mises lokal (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan Kt/Kts ke tiap komponen dulu, baru hitung von Mises.</p>
<h4>Contoh &amp; latihan</h4><p>sigma_b,max = 120 MPa, sigma_a,max = 20 MPa, tau_max = 60 MPa memberi sigma_x = 140 MPa dan sigma_vm = 174,36 MPa. Latihan: hitung sigma_vm bila sigma_b,max = 100 MPa, tau_max = 50 MPa (kunci: 132,29 MPa).</p>
<h4>Batas Cakupan</h4><p>Asumsi konservatif: seluruh puncak pada titik keliling sama.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 38 dengan desain poros Buku 04.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-4; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>C. Interpolasi Dua Arah pada Diagram Kurva Keluarga D/d</h3></summary>
<p><strong>Catatan:</strong> Prosedur interpolasi linear pada sumbu r/d dan antar-kurva D/d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendapat estimasi Kt akurat di antara dua kurva tercetak.</p>
<h4>Poin bahasan</h4><ul><li>Kurva rapat pada D/d >= 1,5.</li><li>Membaca kurva lebih tinggi sebagai batas aman cepat.</li><li>Pencatatan galat interpolasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kt_interp = Kt_1 + (Kt_2 - Kt_1)*((x - x_1)/(x_2 - x_1)).</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik garis vertikal pada r/d, baca kurva D/d bawah dan atas, interpolasi linear.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r/d = 0,10 lentur, D/d = 1,2 (1,62) dan 1,5 (1,70) memberi interpolasi D/d = 1,35 sebesar 1,66. Latihan: hitung untuk D/d = 1,40 (kunci: 1,67).</p>
<h4>Batas Cakupan</h4><p>Jangan interpolasi di r/d < 0,02 tanpa rumus pangkat.</p>
<h4>Keterkaitan</h4><p>Mencegah salah baca grafik Bab 12.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Appendix A-15; Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Menghindari Penggunaan Faktor Kt Aksial untuk Lentur (Over-Design)</h3></summary>
<p><strong>Catatan:</strong> Menilai konsekuensi ekonomi salah memakai diagram aksial untuk lentur murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoptimalkan ukuran poros agar tidak boros material.</p>
<h4>Poin bahasan</h4><ul><li>Kelebihan prediksi tegangan saat memakai Kt aksial.</li><li>Konservatif diterima di fase konsep.</li><li>Audit sumber grafik sebelum rilis produksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio konservatisme = Kt_dipakai / Kt_seharusnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek label judul gambar sebelum mengambil nilai.</p>
<h4>Contoh &amp; latihan</h4><p>Kt aksial = 2,15 dipakai keliru untuk lentur (seharusnya 1,75) menaikkan tegangan +22,9% dan diameter +7,1%. Latihan: hitung kenaikan massa poros jika diameter naik 7,1% (kunci: +14,7%).</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan analisis getaran atau defleksi.</p>
<h4>Keterkaitan</h4><p>Terkait dimensi bantalan Bab 21.</p>
<p><strong>Sumber:</strong> Juvinall & Marshek (2020), Bab 4.</p>
</details>
<details><summary><h3>E. Tabel Verifikasi Cepat Parameter Grafik Poros</h3></summary>
<p><strong>Catatan:</strong> Lembar periksa singkat sebelum memasukkan Kt ke dokumen desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin konsistensi satuan, basis diameter, dan rujukan gambar.</p>
<h4>Poin bahasan</h4><ul><li>Kolom wajib: Mode beban, D, d, r, D/d, r/d, Sumber, Kt/Kts.</li><li>Peringatan untuk r/d < 0,02.</li><li>Konfirmasi basis diameter terkecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Template dokumentasi audit tegangan lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan peer review terhadap D/d dan r/d dari gambar teknik.</p>
<h4>Contoh &amp; latihan</h4><p>Poros D = 60, d = 40, r = 2 mm: D/d = 1,50, r/d = 0,05, Shigley Fig. A-15-9. Kesalahan umum r/D = 0,033 harus ditandai. Latihan: susun baris untuk D = 75, d = 50, r = 5 mm.</p>
<h4>Batas Cakupan</h4><p>Khusus pelaporan desain internal.</p>
<h4>Keterkaitan</h4><p>Mendukung studi penutup Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); ASME Y14.5-2018.</p>
</details>
</details>

<details><summary><h2>Bab 8: Pengaruh Perbandingan Diameter dan Jari-Jari Fillet terhadap Kt Bahu Poros</h2></summary>
<p><strong>Catatan:</strong> Analisis parametrik efektivitas menurunkan Kt lewat memperkecil D/d atau memperbesar r/d.</p>
<details><summary><h3>A. Sensitivitas Kt terhadap Perubahan Jari-Jari Fillet (r/d)</h3></summary>
<p><strong>Catatan:</strong> Kurva curam penurunan Kt pada r/d kecil dan pelandaian di r/d besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur penurunan Kt per tambahan 0,5–1,0 mm radius fillet.</p>
<h4>Poin bahasan</h4><ul><li>Turunan paling curam di sudut tajam.</li><li>Efektivitas biaya tertinggi di fillet kecil.</li><li>Keterbatasan ruang fisik di r/d > 0,15.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan persen = (Kt(r1) - Kt(r2))/Kt(r1) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Kt power-law pada tiga ukuran pahat standar.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 32 mm (D/d = 1,50, M = 180 N*m, sigma_nom = 55,95 MPa): r/d = 0,02 memberi Kt = 2,57; 0,05 memberi 2,03; 0,10 memberi 1,70. Latihan: persen turun dari 0,02 ke 0,05 (kunci: 21,0%).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada bahu 90 derajat standar.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai pada alur pereda Bab 9.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-15-9; Pilkey, Pilkey & Bi (2020), Chart 3.1.</p>
</details>
<details><summary><h3>B. Sensitivitas Kt terhadap Perubahan Rasio Diameter (D/d)</h3></summary>
<p><strong>Catatan:</strong> Efek tinggi bahu terhadap pembelokan garis aliran gaya pada r/d konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kapan mengecilkan D efektif menurunkan Kt.</p>
<h4>Poin bahasan</h4><ul><li>Lonjakan terasa dari D/d = 1,01 ke 1,20.</li><li>Di atas 1,50 kurva hampir jenuh.</li><li>Pertimbangan dudukan bantalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tinggi bahu h = (D - d)/2; rasio h/r.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan D/d serendah mungkin yang mencukupi bidang tumpu aksial.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r/d = 0,10, turun D/d dari 1,20 ke 1,05 memangkas Kt signifikan dibanding 2,00 ke 1,50. Latihan: hitung h untuk D = 46 mm, d = 40 mm (kunci: 3,0 mm).</p>
<h4>Batas Cakupan</h4><p>Bahu terlalu pendek gagal menahan gaya aksial.</p>
<h4>Keterkaitan</h4><p>Terkait batasan ruang pasang Bab 21.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Bab 3; SKF Guide.</p>
</details>
<details><summary><h3>C. Tradeoff Antara Menambah Diameter Kecil d vs Memperbesar Radius r</h3></summary>
<p><strong>Catatan:</strong> Membandingkan menaikkan d (+10%) vs menggandakan r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih modifikasi paling murah mengatasi kegagalan bahu poros.</p>
<h4>Poin bahasan</h4><ul><li>Kenaikan d menurunkan sigma_nom sebanding 1/d^3.</li><li>Memperbesar r menurunkan Kt tanpa ganti bantalan.</li><li>Kombinasi bila margin tipis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_max = Kt(r/d, D/d) * 32*M/(pi*d^3).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio sigma_max,baru / sigma_max,lama.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan d dari 40 mm ke 44 mm menurunkan sigma_nom lentur 24,9%. Latihan: hitung penurunan sigma_nom bila d naik 50 mm ke 55 mm (kunci: 24,9%).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup biaya pembesaran rumah gearbox.</p>
<h4>Keterkaitan</h4><p>Diperluas di Bab 9.</p>
<p><strong>Sumber:</strong> Norton (2020), 6th ed.; Mott et al. (2018).</p>
</details>
<details><summary><h3>D. Tabel Parametrik Kombinasi (D/d, r/d) untuk Poros Lentur</h3></summary>
<p><strong>Catatan:</strong> Matriks perbandingan Kt untuk desain cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring kombinasi yang memenuhi target Kt <= 1,80.</p>
<h4>Poin bahasan</h4><ul><li>Tren diagonal matriks.</li><li>Zona aman <= 1,6, sedang 1,6–2,0, tinggi > 2,0.</li><li>Rujukan cepat perancang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas target Kt,target.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan Kt,target lalu saring sel matriks di bawahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada D/d = 1,50, Kt <= 1,80 butuh r/d >= 0,080 atau r >= 3,99 mm pada d = 50 mm. Latihan: r minimum untuk Kt <= 1,60 pada d = 50 mm (kunci: 6,30 mm).</p>
<h4>Batas Cakupan</h4><p>Khusus kurva lentur; verifikasi ulang torsi/aksial.</p>
<h4>Keterkaitan</h4><p>Panduan awal optimasi Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-15-9.</p>
</details>
<details><summary><h3>E. Pengaruh Ketidaktepatan Konsentrisitas Bahu Poros</h3></summary>
<p><strong>Catatan:</strong> Efek tambahan saat sumbu d dan D eksentrik akibat salah cekam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kenaikan lokal tinggi bahu akibat runout.</p>
<h4>Poin bahasan</h4><ul><li>Variasi fillet sepanjang keliling.</li><li>Beban aksial bantalan tidak merata.</li><li>Pentingnya single setup bubut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Toleransi runout radial sesuai ASME Y14.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan toleransi runout antara D dan d.</p>
<h4>Contoh &amp; latihan</h4><p>Runout 0,2 mm pada bahu d = 30 mm menggeser dudukan bantalan. Latihan: mengapa single setup menekan risiko asimetri?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas toleransi statistik penuh.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 3D.</p>
<p><strong>Sumber:</strong> ASME Y14.5-2018; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>F. Batas Bawah Radius Pahat Bubut dan Kegagalan Akibat Sudut Tajam</h3></summary>
<p><strong>Catatan:</strong> Batas fisik minimum radius fillet yang aman diproduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan radius minimum sesuai ketajaman insert pahat.</p>
<h4>Poin bahasan</h4><ul><li>Radius insert standar: 0,4, 0,8, 1,2 mm.</li><li>0,4 mm pada poros besar memberi r/d < 0,01 kritis.</li><li>Cek ketersediaan pahat bengkel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_insert = radius hidung pahat bubut (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah mencantumkan sudut tajam tanpa spesifikasi radius.</p>
<h4>Contoh &amp; latihan</h4><p>Pada d = 80 mm, insert 0,4 mm memberi r/d = 0,005 (Kt > 3,0). Beralih ke r = 4,0 mm menekan Kt < 1,8. Latihan: hitung r/d insert 0,8 mm pada d = 20 mm (kunci: 0,04).</p>
<h4>Batas Cakupan</h4><p>Pertimbangkan grinding untuk permukaan halus.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 17.</p>
<p><strong>Sumber:</strong> Sandvik Coromant Guide; Budynas & Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 9: Menurunkan Kt dengan Fillet Besar, Alur Pereda, dan Bentuk Transisi Halus</h2></summary>
<p><strong>Catatan:</strong> Metode rekayasa nyata untuk melunakkan aliran gaya pada komponen eksisting maupun desain baru.</p>
<details><summary><h3>A. Strategi Memperbesar Fillet tanpa Mengganggu Dudukan Komponen</h3></summary>
<p><strong>Catatan:</strong> Teknik undercut bahu agar bantalan duduk rata sambil memberi radius besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang bahu ramah manufaktur dan rendah tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Alur pereda DIN 509 (tipe E dan F).</li><li>Spacer/collar ber-chamfer besar.</li><li>Perbandingan undercut vs radius penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>t_u = kedalaman undercut; r_u = radius dasar undercut.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan undercut tidak mengurangi momen inersia melebihi keuntungan turun Kt.</p>
<h4>Contoh &amp; latihan</h4><p>Modifikasi Kt = 2,45 ke 1,55 lewat collar menurunkan tegangan puncak 36,7%. Latihan: hitung penurunan persen dari 2,80 ke 1,96 (kunci: 30,0%).</p>
<h4>Batas Cakupan</h4><p>Jangan kurangi bidang tumpu minimum cincin bantalan.</p>
<h4>Keterkaitan</h4><p>Diperdalam pada Bab 21.</p>
<p><strong>Sumber:</strong> DIN 509; Pilkey, Pilkey & Bi (2020), Sec. 3.1.</p>
</details>
<details><summary><h3>B. Profil Fillet Elips dan Streamline sebagai Alternatif Busur Lingkaran</h3></summary>
<p><strong>Catatan:</strong> Keunggulan kelengkungan berubah dibanding busur lingkaran tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kapan fillet elips layak dipilih.</p>
<h4>Poin bahasan</h4><ul><li>Aliran gaya lebih merata.</li><li>Penurunan Kt 15–25% pada ruang aksial sama.</li><li>Tantangan inspeksi dan biaya CNC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a_e, b_e = setengah sumbu elips.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan bila ruang aksial tidak cukup untuk memperbesar r lingkaran.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ruang aksial 6 mm dan tinggi bahu 3 mm, lingkaran maksimum hanya r = 3 mm, sedangkan elips 6x3 mm menekan puncak lebih merata. Latihan: sebutkan dua industri pemakai profil streamline.</p>
<h4>Batas Cakupan</h4><p>Optimasi numerik bentuk ada di rumpun Simulasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi alur pereda Bab 19.</p>
<p><strong>Sumber:</strong> Baud (1934); Pilkey, Pilkey & Bi (2020), Sec. 3.5.</p>
</details>
<details><summary><h3>C. Alur Pereda Tegangan (Stress-Relief Grooves) pada Poros Berbahu</h3></summary>
<p><strong>Catatan:</strong> Membuang sedikit material justru melunakkan aliran gaya dekat bahu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang alur pereda tanpa menciptakan titik kritis baru.</p>
<h4>Poin bahasan</h4><ul><li>Meluruskan aliran gaya sebelum dinding bahu.</li><li>Risiko undercut terlalu dalam menaikkan sigma_nom.</li><li>Alur pereda pada press-fit hub.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_g = diameter dasar alur pereda; h_g = kedalaman.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek ganda: puncak di dasar alur dan di bahu sama-sama aman.</p>
<h4>Contoh &amp; latihan</h4><p>Mengurangi diameter 1 mm di depan bahu d = 50 mm menaikkan sigma_nom +13%, tetapi jika Kt turun 2,6 ke 1,8 (-30,8%), puncak bersih turun ~22%. Latihan: rasio kenaikan sigma_nom bila d_g = 40 mm (kunci: 1,95x).</p>
<h4>Batas Cakupan</h4><p>Alur pereda dekat lubang pelat di Bab 19.</p>
<h4>Keterkaitan</h4><p>Memperkuat keseimbangan Kt dan luas neto.</p>
<p><strong>Sumber:</strong> Peterson (1974); Pilkey, Pilkey & Bi (2020), Bab 3 & 5.</p>
</details>
<details><summary><h3>D. Bahu Bertingkat Ganda (Multiple Steps) dan Transisi Tirus</h3></summary>
<p><strong>Catatan:</strong> Memecah satu lompatan bahu tinggi menjadi dua tangga kecil atau tirus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai transisi bertahap memangkas pembelokan aliran gaya.</p>
<h4>Poin bahasan</h4><ul><li>Pembagian h menjadi dua tingkat.</li><li>Sudut tirus 15–30 derajat.</li><li>Keuntungan pada batang piston dan poros pompa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>alpha = sudut tirus terhadap sumbu poros.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Kt transisi tirus vs bahu 90 derajat.</p>
<h4>Contoh &amp; latihan</h4><p>Bahu D = 80 ke d = 40 mm disisipi tangga 55 mm atau tirus 20 deg menurunkan ketajaman aliran gaya. Latihan: satu kerugian panjang poros bila tirus landai?</p>
<h4>Batas Cakupan</h4><p>Butuh ruang aksial ekstra.</p>
<h4>Keterkaitan</h4><p>Melengkapi optimasi ruang Bab 21.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Sec. 3.3; Norton (2020).</p>
</details>
<details><summary><h3>E. Evaluasi Biaya-Manfaat Teknik Penurunan Kt</h3></summary>
<p><strong>Catatan:</strong> Membandingkan penurunan Kt terhadap biaya pemesinan dan inspeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan strategi reduksi Kt paling efisien.</p>
<h4>Poin bahasan</h4><ul><li>Murah: tambah r standar, pindah lokasi alur, perhalus Ra.</li><li>Menengah: alur pereda, spacer, shot peening.</li><li>Mahal: elips CNC, material eksotis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks efektivitas = (% turun sigma_max) / (% naik biaya).</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari perubahan geometri termurah sebelum naik grade baja.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan radius pahat dari 0,8 ke 2,0 mm hampir tanpa biaya ekstra tetapi memangkas Kt ~20%. Latihan: susun peringkat biaya 3 solusi reduksi Kt.</p>
<h4>Batas Cakupan</h4><p>Biaya relatif terhadap bengkel lokal.</p>
<h4>Keterkaitan</h4><p>Panduan keputusan Bab 14 dan 15.</p>
<p><strong>Sumber:</strong> Boothroyd et al. (2011), PDMA, 3rd ed.</p>
</details>
<details><summary><h3>F. Pemeriksaan Ulang Terhadap Batas Kekakuan dan Frekuensi Alami</h3></summary>
<p><strong>Catatan:</strong> Memastikan alur pereda tidak merusak kekakuan lentur poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga optimasi lokal tidak memicu defleksi atau resonansi baru.</p>
<h4>Poin bahasan</h4><ul><li>Alur pendek berdampak kecil pada defleksi total.</li><li>Pemanjangan poros menurunkan kekakuan sebanding 1/L^3.</li><li>Verifikasi celah gigi dan seal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta_max ~ F*L^3 / (48*E*I).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek ulang defleksi bila bentang L bertambah akibat spacer.</p>
<h4>Contoh &amp; latihan</h4><p>Memanjangkan bentang 5% menaikkan defleksi lentur 15,8%. Latihan: hitung kenaikan bila bentang bertambah 8% (kunci: 26,0%).</p>
<h4>Batas Cakupan</h4><p>Getaran alami berada di Buku 31–35.</p>
<h4>Keterkaitan</h4><p>Menghindari optimasi sempit hanya pada Kt.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
</details>

<details><summary><h2>Bab 10: Konsentrasi Tegangan pada Lubang Baut dan Mata Pengangkat Sekilas</h2></summary>
<p><strong>Catatan:</strong> Tinjauan cepat konsentrasi tegangan pada lubang berbeban pin/baut memadukan tarik neto dan tekanan tumpu dinding.</p>
<details><summary><h3>A. Perbedaan Lubang Kosong Berbeban Jauh vs Lubang Berbeban Pin/Baut</h3></summary>
<p><strong>Catatan:</strong> Beban transfer lewat baut mengubah distribusi dan menaikkan Ktn.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pemakaian Kt = 3 untuk mata pengangkat berbeban pin.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan tumpu mendorong dinding langsung.</li><li>Puncak ekuator jauh melampaui lubang kosong.</li><li>Pentingnya celah pin-lubang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>s_b = F/(d*t); s_net = F/((W-d)*t).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua tegangan nominal terhadap batas luluh; pakai kurva loaded hole.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat W = 80, t = 12, d = 20 mm, F = 24 kN: s_b = 100,00 MPa, s_net = 33,33 MPa. Pembanding lubang kosong Ktn = 2,420. Latihan: hitung s_b bila t = 16 mm (kunci: 75,00 MPa).</p>
<h4>Batas Cakupan</h4><p>Kontak Hertzian dibahas di Bab 20.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan Elemen Mesin.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Sec. 4.4; Roark's Formulas.</p>
</details>
<details><summary><h3>B. Efek Penguatan Bushing dan Baut Preload (Friksi)</h3></summary>
<p><strong>Catatan:</strong> Preload memindahkan beban lewat gesekan sehingga menurunkan puncak tepi lubang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami keunggulan sambungan slip-critical.</p>
<h4>Poin bahasan</h4><ul><li>Beban ditahan gesekan sebelum baut menyentuh dinding.</li><li>Bushing tekan-pasang memperkecil rentang tegangan.</li><li>Risiko kehilangan preload akibat getaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>F_gesek = mu * n_s * F_preload.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung proporsi beban lewat gesekan dibanding tumpu dinding.</p>
<h4>Contoh &amp; latihan</h4><p>Preload 40 kN, mu = 0,25, 2 bidang geser memberi kapasitas 20 kN. Latihan: kapasitas untuk 1 bidang geser (kunci: 10 kN).</p>
<h4>Batas Cakupan</h4><p>Detail torsi baut di rumpun Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menyiapkan tegangan sisa tekan Bab 17.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. J3.8; Budynas & Nisbett (2020), Bab 8.</p>
</details>
<details><summary><h3>C. Bentuk Ujung Mata Pengangkat (Lug): Lingkaran vs Persegi</h3></summary>
<p><strong>Catatan:</strong> Perbandingan efisiensi ujung membulat dibanding ujung potong kotak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rasio R/d untuk mencegah sobek ujung.</p>
<h4>Poin bahasan</h4><ul><li>Ujung persegi menyisakan sudut mati.</li><li>Ujung setengah lingkaran (R = W/2) mengikuti aliran gaya.</li><li>Mode gagal: tarik neto, tear-out, tumpu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>e = jarak pusat lubang ke ujung luar; rasio e/d dan W/d.</p>
<h4>Rumus &amp; prosedur</h4><p>Desain awal umumnya e >= 1,5*d dan W >= 2,5*d.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pin d = 25 mm, gunakan e >= 38 mm dan W >= 63 mm. Latihan: dua pemeriksaan tambahan jika beban miring 45 deg?</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi ASME BTH-1.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Subbab 2E.</p>
<p><strong>Sumber:</strong> ASME BTH-1; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>D. Kesalahan Bengkel pada Pengeboran Lubang Baut</h3></summary>
<p><strong>Catatan:</strong> Dampak burr, goresan spiral bor, dan lubang oval terhadap Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan finishing deburring/chamfer/reaming.</p>
<h4>Poin bahasan</h4><ul><li>Flame cut mengandung takik mikro dan zona getas.</li><li>Reaming memperbaiki silindrisitas.</li><li>Chamfer kecil membuang burr.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ra dan toleransi ISO H7/H11.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan catatan wajib deburring pada lubang struktur utama.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang plasma cut tanpa gerinda memicu retak dini sebelum penampang neto luluh. Latihan: bandingkan punching vs drilling+reaming.</p>
<h4>Batas Cakupan</h4><p>Parameter putaran mesin bor di rumpun Manufaktur.</p>
<h4>Keterkaitan</h4><p>Terkait kontrol mutu Bab 17.</p>
<p><strong>Sumber:</strong> AISC 360-22; ISO 2768.</p>
</details>
<details><summary><h3>E. Pemeriksaan Cepat Beban Geser Ganda dan Sobek Ujung (Tear-Out)</h3></summary>
<p><strong>Catatan:</strong> Rumus sederhana tahanan geser dua bidang ujung mata pengangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan lubang tidak jebol ke depan.</p>
<h4>Poin bahasan</h4><ul><li>Bidang geser sepanjang L_v.</li><li>Luas geser A_v = 2*t*L_v.</li><li>tau_v = F / A_v.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_v = e - d/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tau_v = F/(2*t*(e - d/2)) dan bandingkan batas geser izin.</p>
<h4>Contoh &amp; latihan</h4><p>t = 12, d = 20, e = 35 mm (L_v = 25 mm), F = 24 kN memberi tau_v = 40,00 MPa. Latihan: hitung bila e = 25 mm (kunci: 66,67 MPa).</p>
<h4>Batas Cakupan</h4><p>Pendekatan cepat sebelum kode baja resmi.</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi dinding lubang pin Bab 20.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. J4.2; Mott et al. (2018).</p>
</details>
</details>

<details><summary><h2>Bab 11: Penerapan Kt pada Desain Bahu Poros Buku 04 sebagai Rujukan Silang</h2></summary>
<p><strong>Catatan:</strong> Antarmuka kerja antara perhitungan Kt di Buku 39 dengan penentuan diameter poros pada Buku 04.</p>
<details><summary><h3>A. Alur Kerja Terintegrasi: Beban Poros ke Tegangan Lokal di Bahu</h3></summary>
<p><strong>Catatan:</strong> Urutan data antara diagram momen-geser (Buku 04) dan tabel Kt (Buku 39).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan Kt ke lembar hitung poros transmisi.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi M dan T di tiap bahu.</li><li>Penentuan D/d dan r/d awal.</li><li>Pengembalian Kt/Kts ke cek diameter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>M(x) dan T(x) pada posisi aksial x.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung d_awal, tetapkan bahu/bantalan, ambil Kt Buku 39, cek d_final.</p>
<h4>Contoh &amp; latihan</h4><p>d_awal = 38 mm, bahu D = 50, d = 40, r = 2 mm memakai Kt = 1,85 untuk verifikasi keamanan puncak. Latihan: data wajib serah terima ke tim poros?</p>
<h4>Batas Cakupan</h4><p>Penurunan rumus penuh poros ada di Buku 04.</p>
<h4>Keterkaitan</h4><p>Jembatan eksplisit Buku 39 ke Buku 04.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
<details><summary><h3>B. Penentuan Lokasi Kritis pada Poros dengan Banyak Bahu</h3></summary>
<p><strong>Catatan:</strong> Menghindari salah memilih irisan bermomen terbesar saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan Kt * sigma_nom di seluruh bahu.</p>
<h4>Poin bahasan</h4><ul><li>Bahu tengah bermomen tinggi tapi ber-fillet besar.</li><li>Bahu ujung bermomen kecil tapi ber-alur snap ring.</li><li>Tabel pembandingan irisan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks kritis = sigma_vm,lokal / sigma_izin.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap irisan berdiskontinuitas.</p>
<h4>Contoh &amp; latihan</h4><p>Irisan A (M=400, Kt=1,4 -> 560) vs B (M=320, Kt=2,4 -> 768): B jauh lebih kritis. Latihan: indeks B bila Kt turun 1,6 (kunci: 512).</p>
<h4>Batas Cakupan</h4><p>Asumsi diameter nominal sama pada pembanding.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 14.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 10.</p>
</details>
<details><summary><h3>C. Iterasi Desain ketika Nilai Awal Diameter Tidak Memenuhi Target</h3></summary>
<p><strong>Catatan:</strong> Iterasi dua putaran ketika Kt menyebabkan tegangan melampaui batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur ulang d dan r secara konvergen.</p>
<h4>Poin bahasan</h4><ul><li>Perbesar d dan sesuaikan bantalan.</li><li>Jaga r/d >= 0,08.</li><li>Berhenti di ukuran standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_baru = d_lama * (n_target / n_aktual)^(1/3).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung d_baru, bulatkan ukuran standar ISO, verifikasi ulang Kt.</p>
<h4>Contoh &amp; latihan</h4><p>n_aktual = 1,60, n_target = 2,00, d_lama = 40 mm memberi d_baru = 43,1 mm (-> 45 mm). Latihan: d_lama = 50, n_aktual = 1,40, n_target = 1,90 (kunci: 55,4 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi Kt berubah lambat per iterasi.</p>
<h4>Keterkaitan</h4><p>Memperkuat latihan Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-4.</p>
</details>
<details><summary><h3>D. Dokumentasi Asumsi Kt untuk Tinjauan Lintas Disiplin</h3></summary>
<p><strong>Catatan:</strong> Standarisasi pelaporan Kt untuk manufaktur dan auditor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan rujukan lengkap tanpa angka menggantung.</p>
<h4>Poin bahasan</h4><ul><li>Cantumkan sumber grafik dan edisi.</li><li>Cantumkan basis nominal d kecil.</li><li>Cantumkan radius pahat terburuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jejak audit perhitungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Format: 'Kt = X,XX (basis d = Y mm, D/d = Z, r/d = W, Sumber: ...)'</p>
<h4>Contoh &amp; latihan</h4><p>Contoh baik: 'Kt_b = 1,70 (d = 40, D/d = 1,50, r/d = 0,10, r_min = 3,8 mm, Shigley 11th ed. Table A-15-9).' Latihan: perbaiki 'Kt = 1,7 dari grafik'.</p>
<h4>Batas Cakupan</h4><p>Dokumentasi internal.</p>
<h4>Keterkaitan</h4><p>Mendukung keterlacakan Buku 04 dan 42.</p>
<p><strong>Sumber:</strong> ISO 9001:2015.</p>
</details>
<details><summary><h3>E. Batas Validitas Model Poros Ramping dan Pengaruh Geser Melintang</h3></summary>
<p><strong>Catatan:</strong> Kapan geser melintang V pada bahu pendek tak dapat diabaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas L/d poros.</p>
<h4>Poin bahasan</h4><ul><li>L/d >= 10: V jauh lebih kecil dari M.</li><li>Poros sangat pendek menambah geser lokal.</li><li>tau_V = 4V / (3A).</li></ul>
<h4>Definisi &amp; notasi</h4><p>tau_V,max = 4*V / (3*A) pada sumbu netral.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila tau_V < 5% tau_torsi, V boleh diabaikan pada estimasi awal.</p>
<h4>Contoh &amp; latihan</h4><p>d = 40 mm, V = 5 kN memberi tau_V = 5,31 MPa. Latihan: d = 30 mm, V = 6 kN (kunci: 11,32 MPa).</p>
<h4>Batas Cakupan</h4><p>Bukan balok dalam struktur sipil.</p>
<h4>Keterkaitan</h4><p>Menjaga batas Bab 3 dan 7.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 7.2.</p>
</details>
</details>

<details><summary><h2>Bab 12: Kesalahan Membaca Diagram Kt dengan Rasio Diameter Terbalik</h2></summary>
<p><strong>Catatan:</strong> Membedah kekeliruan pembacaan grafik Kt yang sering mengakibatkan kegagalan atau pemborosan.</p>
<details><summary><h3>A. Tertukar Rasio d/D dengan D/d serta r/D dengan r/d</h3></summary>
<p><strong>Catatan:</strong> Galat fatal membalik pembilang dan penyebut parameter poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kesalahan parameter tak berdimensi seketika.</p>
<h4>Poin bahasan</h4><ul><li>Konvensi memakai D/d >= 1 dan r/d.</li><li>r/D membuat Kt terbaca terlalu tinggi.</li><li>Terbalik sumbu x sangat berbahaya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D/d >= 1,0 selalu; r/d > r/D.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek cepat: bila rasio diameter < 1, Anda membalik D dan d.</p>
<h4>Contoh &amp; latihan</h4><p>D = 60, d = 40, r = 4 mm: benar r/d = 0,10 (Kt = 1,70) vs keliru r/D = 0,067 (Kt = 1,89, +11,2%). Latihan: selisih persen r/d vs r/D untuk D = 80, d = 40 mm.</p>
<h4>Batas Cakupan</h4><p>Katalog lama terkadang memakai d/D < 1.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 7E.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Appendix A-15.</p>
</details>
<details><summary><h3>B. Mencampur Basis Tegangan Nominal Bruto dengan Faktor Neto</h3></summary>
<p><strong>Catatan:</strong> Akibat numerik fatal Ktn dikalikan sigma_gross.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan besarnya under-prediction saat basis luas tertukar.</p>
<h4>Poin bahasan</h4><ul><li>Rasio selisih persis d/W.</li><li>Makin besar lubang makin parah.</li><li>Disiplin subskrip n dan g.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Galat relatif = -d/W.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika memakai Ktn, tegangan wajib memakai luas neto (W - d)*t.</p>
<h4>Contoh &amp; latihan</h4><p>W = 100, d = 40 mm (d/W = 0,40), Ktn = 2,233, F = 40 kN, t = 10 mm: benar 148,87 MPa vs salah 89,32 MPa (-40%). Latihan: under-prediction pada d/W = 0,50 (kunci: -50%).</p>
<h4>Batas Cakupan</h4><p>Berlaku pula untuk pelat bertakik tepi.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab 2F.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Bab 4; Howland (1930).</p>
</details>
<details><summary><h3>C. Menggunakan Kt dari Basis Diameter Besar D pada Bahu Poros</h3></summary>
<p><strong>Catatan:</strong> Bahaya memakai tegangan nominal diameter D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan evaluasi selalu di penampang terkecil d.</p>
<h4>Poin bahasan</h4><ul><li>Rasio lentur berskala (D/d)^3.</li><li>D/d = 1,50 memberi faktor 3,375x.</li><li>Risiko patah cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma(d)/sigma(D) = (D/d)^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan d pada 32*M/(pi*d^3) adalah leher terkecil.</p>
<h4>Contoh &amp; latihan</h4><p>D = 60, d = 40, M = 250 N*m: benar 39,79 MPa vs salah 11,79 MPa (3,375x!). Latihan: rasio torsi D = 50, d = 40 (kunci: 1,953x).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh poros pejal bertingkat.</p>
<h4>Keterkaitan</h4><p>Prasyarat audit Bab 14.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); Beer et al. (2020).</p>
</details>
<details><summary><h3>D. Salah Membaca Skala Grafik Non-Linear atau Ekstrapolasi Liar</h3></summary>
<p><strong>Catatan:</strong> Kesalahan visual grid minor grafik non-linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah galat > 10% memakai perbandingan rumus pangkat.</p>
<h4>Poin bahasan</h4><ul><li>Bahaya menganggap sumbu log linear.</li><li>Ekstrapolasi di luar batas grafik.</li><li>Cek silang rumus pangkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta = |Kt_grafik - Kt_rumus| / Kt_rumus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hentikan pembacaan grafik bila r/d < 0,01.</p>
<h4>Contoh &amp; latihan</h4><p>Membaca r/d = 0,05 sebagai 0,06 menggeser Kt dari 2,03 ke 1,94 (-4,4%). Latihan: batas toleransi wajar pembacaan grafik manual?</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup digitasi otomatis.</p>
<h4>Keterkaitan</h4><p>Mendorong Subbab 3C.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Appendix A-15.</p>
</details>
<details><summary><h3>E. Daftar Periksa Audit Kesalahan Grafik sebelum Pengiriman Desain</h3></summary>
<p><strong>Catatan:</strong> Lima pertanyaan audit diri sebelum angka Kt disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan kesalahan manusia pada lembar hitung.</p>
<h4>Poin bahasan</h4><ul><li>D/d >= 1?</li><li>Basis Kt cocok basis luas?</li><li>Mode beban cocok?</li><li>Satuan konsisten?</li><li>Kt masuk akal (1,2–4,0)?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist QA rekayasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit silang lima poin pada tiap revisi gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Kt = 0,85 maka poin (5) langsung gagal karena Kt wajib >= 1,0. Latihan: penyebab paling mungkin mendapat Kt = 0,85?</p>
<h4>Batas Cakupan</h4><p>Pengecualian Kt < 1 hanya pada normalisasi tak baku.</p>
<h4>Keterkaitan</h4><p>Menutup paruh pertama buku sebelum Bab 13.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020); ISO 9001:2015.</p>
</details>
</details>

<details><summary><h2>Bab 13: Hubungan Kt Statik dengan Kf Kelelahan Buku 42</h2></summary>
<p><strong>Catatan:</strong> Bab jembatan: batas tugas Buku 39 (menyuplai Kt dan Kf awal) dan menyerahkan umur kelelahan siklik kepada Buku 42.</p>
<details><summary><h3>A. Batas Peran Kt Statik vs Kf Kelelahan</h3></summary>
<p><strong>Catatan:</strong> Pemisahan tanggung jawab beban tetap vs berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan Buku 39 berakhir dan Buku 42 dimulai.</p>
<h4>Poin bahasan</h4><ul><li>Kt murni geometri elastis.</li><li>Kf memodifikasi Kt dengan q material.</li><li>Buku 42 menerapkan Kf pada kurva S-N.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kf = 1 + q*(Kt - 1); Kfs = 1 + q_s*(Kts - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan (Kt, Kts, q, Kf, Kfs) terdokumentasi untuk Buku 42.</p>
<h4>Contoh &amp; latihan</h4><p>D/d = 1,40, r/d = 0,10, Kt = 1,70, q = 0,82 menyerahkan Kf = 1,574. Latihan: Kfs bila Kts = 1,40, q_s = 0,86 (kunci: 1,344).</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung faktor Marin maupun kurva S-N.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke Buku 42.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 6.</p>
</details>
<details><summary><h3>B. Konvensi Penerapan Kf pada Tegangan Bolak-Balik vs Tegangan Rata-Rata</h3></summary>
<p><strong>Catatan:</strong> Dua konvensi industri (Shigley vs Dowling) pada beban rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konsistensi konvensi saat serah terima ke tim fatigue.</p>
<h4>Poin bahasan</h4><ul><li>Pada sigma_a, Kf selalu diterapkan.</li><li>Pada sigma_m, industri membedakan Kf penuh vs Kfm.</li><li>Catat konvensi yang dipakai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_a,lokal = Kf * sigma_a,nom.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan catatan apakah q dari Peterson atau Neuber.</p>
<h4>Contoh &amp; latihan</h4><p>Lentur bolak-balik +/- 90 MPa dengan Kf = 1,80 memberi amplitudo efektif 162,0 MPa. Latihan: mengapa q < 1 membuat Kf < Kt?</p>
<h4>Batas Cakupan</h4><p>Langer line berada pada Buku 42.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 6.</p>
<p><strong>Sumber:</strong> Dowling (2013), 4th ed., Bab 10; Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>C. Sensitivitas Takik pada Kekuatan Tarik Tinggi dan Implikasinya</h3></summary>
<p><strong>Catatan:</strong> Paradoks desain baja kuat pada komponen bertakik tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari ekspektasi berlebih dari kenaikan grade baja tanpa perbaikan r.</p>
<h4>Poin bahasan</h4><ul><li>Baja kuat memiliki q -> 1.</li><li>Keunggulan Sut tergerus pada takik tajam.</li><li>Grade sedang + r besar + polishing.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kf/Kt mendekati 1 saat Sut tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kenaikan batas lelah vs kenaikan Kf.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 0,5 mm, baja 1200 MPa (q ~ 0,90) jauh lebih sensitif dibanding 500 MPa (q ~ 0,65). Latihan: tindakan geometri paling efektif selain ganti grade?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas LCF.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan Bab 17.</p>
<p><strong>Sumber:</strong> Juvinall & Marshek (2020), Bab 8.</p>
</details>
<details><summary><h3>D. Kelelahan Geser dan Kfs untuk Poros Transmisi Torsi</h3></summary>
<p><strong>Catatan:</strong> Menyiapkan Kfs bagi poros berfluktuasi torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan q_s geser dari q lentur.</p>
<h4>Poin bahasan</h4><ul><li>q_s umumnya sedikit lebih tinggi dari q.</li><li>Kts bahu umumnya lebih rendah dari Kt lentur.</li><li>Serah terima Kfs bersama tau_a dan tau_m.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kfs = 1 + q_s * (Kts - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil Kts dari grafik torsi, q_s dari kurva torsi, hitung Kfs.</p>
<h4>Contoh &amp; latihan</h4><p>Kts = 1,45, q_s = 0,88 memberi Kfs = 1,396; tau_a,nom = 40 MPa memberi 55,84 MPa lokal. Latihan: Kfs untuk Kts = 1,60, q_s = 0,85 (kunci: 1,510).</p>
<h4>Batas Cakupan</h4><p>Umur siklus torsi cakupan Buku 42.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 7.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. 6-27 & A-15-8.</p>
</details>
<details><summary><h3>E. Format Lembar Serah Terima Data Konsentrasi Tegangan ke Buku 42</h3></summary>
<p><strong>Catatan:</strong> Tabel ringkas output untuk analis kelelahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah informasi geometri hilang saat berpindah buku.</p>
<h4>Poin bahasan</h4><ul><li>D, d, r, Sut, Sy, Kt, Kts, q, q_s, Kf, Kfs.</li><li>Sumber grafik dan r_min.</li><li>Kondisi permukaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dokumen antarmuka statik-ke-kelelahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi seluruh kolom untuk tiap irisan kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bahu-2 | d=40, D=56, r=3 | AISI 4140 | Kt=1,78 | q=0,89 | Kf=1,69 | Shigley Fig A-15-9. Latihan: lengkapi baris alur pasak DIN 6885.</p>
<h4>Batas Cakupan</h4><p>Batas Buku 39 berhenti pada Kf/Kfs terverifikasi.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 14.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020); Budynas & Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 14: Studi Penutup: Poros Berbahu, Berlubang Melintang, dan Beralur Pasak</h2></summary>
<p><strong>Catatan:</strong> Studi kasus terintegrasi pada satu poros transmisi dengan tiga diskontinuitas berbeda.</p>
<details><summary><h3>A. Deskripsi Geometri Poros, Kondisi Beban, dan Batas Material</h3></summary>
<p><strong>Catatan:</strong> Data input lengkap poros gearbox tiga zona kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun model geometri dan beban bebas ambiguitas.</p>
<h4>Poin bahasan</h4><ul><li>Zona 1: Bahu d=40, D=56, r=3 mm.</li><li>Zona 2: Lubang melintang 6 mm pada D=56 mm.</li><li>Zona 3: Alur pasak profile DIN 6885 pada d=40 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>AISI 1045 (Sut=625, Sy=530 MPa); M_max=220 N*m; T=300 N*m.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan tiga irisan independen (Saint-Venant).</p>
<h4>Contoh &amp; latihan</h4><p>Zona 2: d_lub/D = 0,107. Zona 1: D/d = 1,40, r/d = 0,075. Latihan: verifikasi jarak antar-fitur >= 20 mm cukup memisahkan gangguan.</p>
<h4>Batas Cakupan</h4><p>Asumsi elastis linear tanpa kejut ekstrem.</p>
<h4>Keterkaitan</h4><p>Integrasi Bab 2, 3, 4, 7, 11.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
<details><summary><h3>B. Evaluasi Konsentrasi Tegangan Zona 1 (Bahu Poros)</h3></summary>
<p><strong>Catatan:</strong> Menghitung Kt, Kts, dan sigma_vm lokal pada bahu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kurva untuk bahu beban lentur-torsi.</p>
<h4>Poin bahasan</h4><ul><li>sigma_b,nom dan tau_nom pada d=40 mm.</li><li>Estimasi Kt=1,80, Kts=1,42.</li><li>Gabungkan memakai von Mises.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_b,nom = 32*M/(pi*d^3); tau_nom = 16*T/(pi*d^3).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung puncak komponen lalu sigma_vm.</p>
<h4>Contoh &amp; latihan</h4><p>sigma_b,nom = 35,01 MPa; tau_nom = 23,87 MPa; sigma_vm lokal = 86,14 MPa. Latihan: sigma_vm bila Kt=1,60, Kts=1,32 (kunci: 78,22 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak berinteraksi langsung dengan Zona 3.</p>
<h4>Keterkaitan</h4><p>Pembanding terhadap Zona 2 dan 3.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. A-15-8 & A-15-9.</p>
</details>
<details><summary><h3>C. Evaluasi Konsentrasi Tegangan Zona 2 (Lubang Melintang)</h3></summary>
<p><strong>Catatan:</strong> Tegangan nominal neto pada lubang pelumasan melintang poros bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai koreksi penampang neto Peterson Chart 4.24.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan luas akibat lubang 6 mm.</li><li>Kt lubang melintang umumnya 2,2–2,8 (neto).</li><li>Puncak sejajar sumbu poros.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_lub / D = 6 / 56 = 0,107.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nominal neto lalu kalikan Kt.</p>
<h4>Contoh &amp; latihan</h4><p>T = 300 N*m pada D = 56 mm memberi tau_nom tanpa lubang = 8,70 MPa, masih jauh di bawah Zona 1 dan 3. Latihan: mengapa lubang lebih aman di D besar?</p>
<h4>Batas Cakupan</h4><p>Asumsi tepi lubang sudah di-chamfer/deburr.</p>
<h4>Keterkaitan</h4><p>Mengaitkan Bab 2 pada silinder.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 4.24; Shigley Table A-16.</p>
</details>
<details><summary><h3>D. Evaluasi Konsentrasi Tegangan Zona 3 (Alur Pasak Profile)</h3></summary>
<p><strong>Catatan:</strong> Tegangan puncak torsi sudut dasar alur pasak profile DIN 6885.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa alur pasak kritis untuk torsi.</p>
<h4>Poin bahasan</h4><ul><li>Kts = 3,0 end-mill (Shigley Table 7-1).</li><li>tau_nom pada d=40 mm.</li><li>Pembandingan terhadap tau_y = 0,577*Sy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>tau_y = 305,8 MPa untuk AISI 1045.</p>
<h4>Rumus &amp; prosedur</h4><p>tau_max = Kts * tau_nom; bandingkan terhadap tau_y.</p>
<h4>Contoh &amp; latihan</h4><p>tau_nom = 23,87 MPa, tau_max = 71,62 MPa (rasio 4,27). Latihan: sled-runner Kts=2,2 (kunci: 52,52 MPa).</p>
<h4>Batas Cakupan</h4><p>Dianggap tidak ada lentur besar di ujung pasak.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 4 pada poros utuh.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 7-1; Pedersen (2010).</p>
</details>
<details><summary><h3>E. Matriks Keputusan Desain dan Rekomendasi Modifikasi</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ketiga zona untuk prioritas perbaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan modifikasi geometri paling hemat.</p>
<h4>Poin bahasan</h4><ul><li>Zona margin terkecil.</li><li>Sled-runner keyway, r_dasar >= 0,6 mm, fillet >= 4 mm.</li><li>Kelayakan manufaktur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prioritas urut margin lokal terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Usulkan satu modifikasi biaya rendah tiap zona kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Profile ke sled-runner menurunkan puncak Zona 3 sebesar 26,7% tanpa ubah diameter. Latihan: rekomendasi Zona 1 agar von Mises lokal <= 95 MPa.</p>
<h4>Batas Cakupan</h4><p>Wajib lanjut verifikasi kelelahan Buku 42.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus.</p>
<p><strong>Sumber:</strong> Norton (2020); Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>F. Pelajaran Bengkel dari Kasus Nyata Kegagalan Poros Beralur</h3></summary>
<p><strong>Catatan:</strong> Pola gagal umum akibat urutan manufaktur keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kebiasaan inspeksi radius di bengkel.</p>
<h4>Poin bahasan</h4><ul><li>Alur pasak menembus bahu.</li><li>Lubang pelumasan ber-burr.</li><li>Bahu dipahat lancip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist inspeksi radius gauge.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan catatan inspeksi radius dan deburring pada gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Goresan pahat 0,2 mm di dasar fillet mampu memicu retak pada pompa putaran tinggi. Latihan: alat ukur sederhana cek fillet 3 mm?</p>
<h4>Batas Cakupan</h4><p>Forensik metalografi di luar lingkup.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 3 dan 12.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 11.</p>
</details>
</details>

<details><summary><h2>Bab 15: Latihan Memilih Fillet agar Kt Lentur Turun ke Batas Target</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu inverse design: mencari r_min dari target Kt.</p>
<details><summary><h3>A. Merumuskan Masalah Terbalik r/d = (Kt_target / A)^(1/b)</h3></summary>
<p><strong>Catatan:</strong> Membalik persamaan pangkat Shigley.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan r_min tanpa menebak grafik.</p>
<h4>Poin bahasan</h4><ul><li>Transformasi aljabar eksponen.</li><li>Konversi r/d ke mm.</li><li>Pembulatan ke atas ke pahat standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r/d = (Kt_target / A)^(1/b), b < 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan Kt_target, ambil A dan b, hitung r/d, kali d.</p>
<h4>Contoh &amp; latihan</h4><p>D/d=1,50, d=50 mm, Kt=1,75 memberi r/d=0,089, r_min=4,45 mm. Latihan: d=40, Kt=1,80 (kunci: 3,19 mm).</p>
<h4>Batas Cakupan</h4><p>Valid bila r/d di rentang 0,01–0,30.</p>
<h4>Keterkaitan</h4><p>Membalik rumus Subbab 3C.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-15-9.</p>
</details>
<details><summary><h3>B. Menyesuaikan Hasil Hitung dengan Ukuran Standar dan Toleransi Pahat</h3></summary>
<p><strong>Catatan:</strong> Mengonversi r_min desimal ke spesifikasi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Toleransi batas bawah tetap memenuhi Kt_target.</p>
<h4>Poin bahasan</h4><ul><li>Pembulatan selalu ke atas.</li><li>Toleransi asimetris.</li><li>Kecocokan radius insert.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_nominal - tol_bawah >= r_min.</p>
<h4>Rumus &amp; prosedur</h4><p>r_min=4,48 mm dengan tol +/- 0,2 mm butuh minimal R 4,7 mm (misal R 5,0 +/- 0,2 mm).</p>
<h4>Contoh &amp; latihan</h4><p>R 4,5 +/- 0,2 mm gagal karena batas bawah 4,3 < 4,48 mm. Latihan: r_min=2,85 mm, tol +/- 0,25 mm (kunci: min R 3,1 +/- 0,25 mm).</p>
<h4>Batas Cakupan</h4><p>Tetap cek benturan chamfer bantalan.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 21.</p>
<p><strong>Sumber:</strong> ISO 2768; Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>C. Latihan Kasus Batas Ruang Bantalan dengan Alur Pereda</h3></summary>
<p><strong>Catatan:</strong> Dilema saat r_min > r_s,min bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Solusi collar atau undercut.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan r_min vs chamfer bantalan.</li><li>Tebal spacer ber-chamfer besar.</li><li>Cek pemanjangan poros.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_s,min = chamfer cincin dalam bantalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika r_min > r_s,min, sisipkan spacer atau DIN 509.</p>
<h4>Contoh &amp; latihan</h4><p>d=40 mm butuh r_min=3,5 mm, bantalan 6208 hanya r_s,min=1,1 mm; gunakan spacer 5 mm ber-chamfer 4,0 mm. Latihan: dampak bila tanpa spacer?</p>
<h4>Batas Cakupan</h4><p>Umur bantalan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 21.</p>
<p><strong>Sumber:</strong> SKF Catalogue; DIN 509.</p>
</details>
<details><summary><h3>D. Latihan Sensitivitas: Menguji Tiga Target Kt Berbeda</h3></summary>
<p><strong>Catatan:</strong> Lonjakan radius saat target Kt makin ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Batas keekonomian target Kt.</p>
<h4>Poin bahasan</h4><ul><li>2,2 ke 1,9 butuh tambahan kecil.</li><li>1,6 ke 1,4 butuh lonjakan besar.</li><li>Tabel perbandingan tiga target.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_min vs Kt_target sangat non-linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r_min untuk Kt = 2,0, 1,7, dan 1,5.</p>
<h4>Contoh &amp; latihan</h4><p>d=50 mm: Kt=2,0 butuh 2,65 mm; 1,7 butuh 4,98 mm; 1,5 butuh 8,09 mm. Latihan: persen naik 1,7 ke 1,5 (kunci: 62,6%).</p>
<h4>Batas Cakupan</h4><p>Di atas r/d=0,25 melampaui batas empiris.</p>
<h4>Keterkaitan</h4><p>Menguatkan Bab 8.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-15-9.</p>
</details>
<details><summary><h3>E. Verifikasi Akhir Jawaban Menggunakan Grafik Asli</h3></summary>
<p><strong>Catatan:</strong> Cek silang rumus terbalik ke kurva tercetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cegah salah tanda minus pada eksponen 1/b.</p>
<h4>Poin bahasan</h4><ul><li>Substitusi balik r_final/d.</li><li>Pastikan Kt <= Kt_target.</li><li>Catat pembulatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cek: Kt(r_final/d) <= Kt_target.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang Kt = A*(r_final/d)^b.</p>
<h4>Contoh &amp; latihan</h4><p>R 5,0 mm (r/d=0,10) pada d=50 mm memberi Kt=1,70 <= 1,75 (OK). Latihan: cek R 4,0 mm (kunci: 1,80, gagal).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada tiap spreadsheet desain.</p>
<h4>Keterkaitan</h4><p>Menutup latihan analitik poros berbahu.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 3.1.</p>
</details>
</details>

<details><summary><h2>Bab 16: Konsentrasi Tegangan pada Akar Ulir dan Akar Gigi Sekilas Kualitatif</h2></summary>
<p><strong>Catatan:</strong> Pengantar kualitatif mekanisme konsentrasi tegangan pada pengencang berulir dan roda gigi.</p>
<details><summary><h3>A. Distribusi Beban Tak Merata dan Akar Ulir Pertama</h3></summary>
<p><strong>Catatan:</strong> Mayoritas baut gagal pada ulir pertama dekat mur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Identifikasi dua sumber konsentrasi baut: akar dan beban tak merata.</p>
<h4>Poin bahasan</h4><ul><li>30–38% beban diserap gigi ulir pertama.</li><li>Radius akar kecil memperparah puncak.</li><li>Ulir rol lebih unggul dari bubut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Akar ulir; pitch p; tensile stress area A_t.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan baut radius akar terkendali (MJ) untuk dinamis.</p>
<h4>Contoh &amp; latihan</h4><p>Baut rolled punya aliran serat dan tegangan sisa tekan. Latihan: dua cara meratakan beban antar-gigi ulir?</p>
<h4>Batas Cakupan</h4><p>Detail torsi baut di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dan 17.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 8-11; ISO 68-1.</p>
</details>
<details><summary><h3>B. Akar Gigi Roda Gigi sebagai Balok Kantilever Bertakik</h3></summary>
<p><strong>Catatan:</strong> Tegangan lentur tinggi di fillet akar gigi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami asal faktor geometri Y dan K_f Lewis/AGMA.</p>
<h4>Poin bahasan</h4><ul><li>Puncak pada titik singgung parabola 30 deg.</li><li>Risiko undercut jumlah gigi kecil.</li><li>Kekasaran akar gigi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trochoidal root fillet; faktor AGMA J.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek profil full fillet sebelum operasi puncak.</p>
<h4>Contoh &amp; latihan</h4><p>Roda gigi z=12 tanpa pergeseran profil mengalami undercut yang menaikkan Kt. Latihan: bahaya gerinda kasar akar gigi?</p>
<h4>Batas Cakupan</h4><p>Daya penuh roda gigi di AGMA 2001/2101.</p>
<h4>Keterkaitan</h4><p>Melengkapi tinjauan kualitatif.</p>
<p><strong>Sumber:</strong> AGMA 2001-D04; Pilkey, Pilkey & Bi (2020), Sec. 3.6.</p>
</details>
<details><summary><h3>C. Pemilihan Komponen Katalog: Baut Kelas Mutu dan Profil Akar</h3></summary>
<p><strong>Catatan:</strong> Klasifikasi mutu katalog vs sensitivitas takik akar ulir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari risiko baut mutu tinggi akar tajam.</p>
<h4>Poin bahasan</h4><ul><li>Baut 12.9 sensitif goresan dan hidrogen.</li><li>Profil akar UNJ/MJ.</li><li>Verifikasi proses pemasok.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 898-1 (4.6–12.9); profil UNJ/MJ.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah ulir di-rolling pasca heat treatment.</p>
<h4>Contoh &amp; latihan</h4><p>Naik kelas 8.8 ke 12.9 tak otomatis aman bila akar tajam. Latihan: beda profil MJ vs metrik M biasa?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas uji tarik destruktif.</p>
<h4>Keterkaitan</h4><p>Mengarahkan ke Bab 17.</p>
<p><strong>Sumber:</strong> ISO 898-1; NASA RP-1228.</p>
</details>
<details><summary><h3>D. Pemeriksaan Silang Kualitatif terhadap Risiko Takik Manufaktur</h3></summary>
<p><strong>Catatan:</strong> Cacat kecil yang meniadakan desain Kt baik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cacat non-geometris di luar tabel Kt.</p>
<h4>Poin bahasan</h4><ul><li>Laps/seams.</li><li>Grinding burn.</li><li>Dekarburisasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cacat permukaan non-geometris.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji MPI atau penetran cair bila dicurigai cacat.</p>
<h4>Contoh &amp; latihan</h4><p>Grinding burn meninggalkan tegangan sisa tarik dan pelunakan. Latihan: satu metode NDT poros baja feromagnetik?</p>
<h4>Batas Cakupan</h4><p>Standar NDT di rumpun Pengujian.</p>
<h4>Keterkaitan</h4><p>Transisi ke Bab 17.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 17.</p>
</details>
<details><summary><h3>E. Kesalahan Umum Menafsirkan Faktor Kt pada Ulir dan Gigi</h3></summary>
<p><strong>Catatan:</strong> Satu angka Kt tidak berlaku universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari salin Kt mentah lintas profil.</p>
<h4>Poin bahasan</h4><ul><li>Kt berubah mengikuti r_akar/p atau modul.</li><li>Pengaruh ketebalan dinding mur.</li><li>Rujuk AGMA/VDI untuk sertifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modul gigi m; pitch ulir p.</p>
<h4>Rumus &amp; prosedur</h4><p>Kt kualitatif hanya untuk intuisi awal.</p>
<h4>Contoh &amp; latihan</h4><p>Baut M6 halus vs M30 kasar berbeda tajam. Latihan: mengapa VDI 2230 utama untuk sambungan baut?</p>
<h4>Batas Cakupan</h4><p>Pengantar kualitatif.</p>
<h4>Keterkaitan</h4><p>Menutup geometri elemen penggerak.</p>
<p><strong>Sumber:</strong> VDI 2230 Part 1; AGMA 2001-D04.</p>
</details>
</details>

<details><summary><h2>Bab 17: Tegangan Sisa dan Perlakuan Permukaan sebagai Pengurang Bahaya Takik Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bagaimana tegangan sisa tekan permukaan menangkal tegangan tarik lokal yang diperbesar Kt.</p>
<details><summary><h3>A. Mekanisme Superposisi Tegangan Sisa Tekan pada Akar Takik</h3></summary>
<p><strong>Catatan:</strong> Pengurangan tarik efektif melalui tegangan sisa tekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan menurunkan Kt (geometri) vs menangkal sigma_max.</p>
<h4>Poin bahasan</h4><ul><li>Mengurangi puncak tarik permukaan.</li><li>Efektif pada lentur dan torsi.</li><li>Tidak mengubah Kt teoretis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_eff = sigma_beban,max + sigma_sisa.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kedalaman lapisan tekan mencakup puncak gradien akar.</p>
<h4>Contoh &amp; latihan</h4><p>Tarik +280 MPa + sisa -120 MPa memberi +160 MPa efektif. Latihan: bahaya sisa tarik las tanpa stress-relief?</p>
<h4>Batas Cakupan</h4><p>Tanpa simulasi relaksasi suhu tinggi.</p>
<h4>Keterkaitan</h4><p>Jembatan Bab 16 ke kendali mutu.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 5; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>B. Shot Peening dan Fillet Rolling pada Bahu Poros</h3></summary>
<p><strong>Catatan:</strong> Dua metode mekanik utama mengeraskan akar fillet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih metode tepat untuk fillet kecil vs luas.</p>
<h4>Poin bahasan</h4><ul><li>Shot peening peluru baja/keramik.</li><li>Fillet rolling rol keras.</li><li>Risiko over-peening.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Intensitas Almen dan cakupan %.</p>
<h4>Rumus &amp; prosedur</h4><p>Fillet rolling untuk produksi massal bahu poros.</p>
<h4>Contoh &amp; latihan</h4><p>Cakupan minimal 100% mencegah celah tanpa efek tekan. Latihan: syarat diameter peluru shot vs radius fillet?</p>
<h4>Batas Cakupan</h4><p>Prosedur mesin di rumpun Manufaktur.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 9.</p>
<p><strong>Sumber:</strong> SAE J443 / AMS 2430; Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>C. Pengerasan Permukaan: Karburisasi dan Nitridasi</h3></summary>
<p><strong>Catatan:</strong> Efek kimia-termal kulit keras terhadap ketahanan retak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Manfaat tekan sekaligus risiko getas kulit dalam.</p>
<h4>Poin bahasan</h4><ul><li>Ekspansi volume mikro.</li><li>Effective Case Depth (ECD).</li><li>Cegah sudut tajam sebelum quench.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ECD pada 50 HRC / 550 HV.</p>
<h4>Rumus &amp; prosedur</h4><p>Haluskan radius fillet sebelum heat treatment.</p>
<h4>Contoh &amp; latihan</h4><p>Bahu tajam rawan quench crack pasca-karburisasi. Latihan: keunggulan nitridasi dalam hal distorsi?</p>
<h4>Batas Cakupan</h4><p>Kimia tungku di rumpun Metalurgi.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 16.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 4A.</p>
</details>
<details><summary><h3>D. Kekasaran Permukaan dan Efek Polishing pada Dasar Takik</h3></summary>
<p><strong>Catatan:</strong> Goresan mesin sebagai takik mikro dalam takik makro.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan Ra proporsional di area fillet kritis.</p>
<h4>Poin bahasan</h4><ul><li>Goresan melintang lebih bahaya dari sejajar.</li><li>Bubut 3,2 um ke polishing <= 0,4 um.</li><li>Cukup poles zona akar kritis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ra = kekasaran rata-rata aritmetik (um).</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan simbol kekasaran lokal pada radius fillet.</p>
<h4>Contoh &amp; latihan</h4><p>Polishing fillet saja menekan biaya sambil membuang takik mikro. Latihan: bahaya goresan melingkar bubut?</p>
<h4>Batas Cakupan</h4><p>Faktor Marin lengkap di Buku 42.</p>
<h4>Keterkaitan</h4><p>Memperkuat Subbab 3D dan Bab 14.</p>
<p><strong>Sumber:</strong> ISO 21920; Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
<details><summary><h3>E. Risiko Proses yang Menurunkan Kinerja Takik (Grinding Burn &amp; Decarb)</h3></summary>
<p><strong>Catatan:</strong> Perlakuan akhir yang menyuntikkan tegangan sisa tarik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pencegahan agar proses permukaan tak menjadi bumerang.</p>
<h4>Poin bahasan</h4><ul><li>Grinding burn.</li><li>Dekarburisasi.</li><li>Embrittlement hidrogen pelapisan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji etsa nital (temper etch).</p>
<h4>Rumus &amp; prosedur</h4><p>Baking pelepasan hidrogen pasca-electroplating baja kuat.</p>
<h4>Contoh &amp; latihan</h4><p>Baja kuat berlapis krom tanpa stress relief rawan retak spontan. Latihan: dampak utama dekarburisasi?</p>
<h4>Batas Cakupan</h4><p>Wawasan kendali mutu bertakik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 16.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 11; MIL-STD-867.</p>
</details>
</details>

<details><summary><h2>Bab 18: Kt pada Pelat Berlubang Majemuk dan Lubang Berjajar Searah Beban Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memperluas solusi lubang tunggal (Bab 2) ke pelat dengan barisan lubang saling berinteraksi.</p>
<details><summary><h3>A. Interaksi Medan Tegangan Dua Lubang Berjajar Searah Beban (Shielding)</h3></summary>
<p><strong>Catatan:</strong> Stress shielding saat dua lubang berbaris sejajar beban tarik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengapa dua lubang segaris beban punya Kt lebih rendah dari tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Aliran gaya melewati kedua lubang sebagai satu penghalang.</li><li>Penurunan Kt pada c = 1,5d sampai 3d.</li><li>c >= 5d kembali independen (Kt ~ 3).</li></ul>
<h4>Definisi &amp; notasi</h4><p>c = jarak pusat-ke-pusat; d = diameter lubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Peterson Chart 4.20 terhadap Kt = 3,0.</p>
<h4>Contoh &amp; latihan</h4><p>Dua lubang sejajar c/d = 1,5 memberi Kt ~ 2,5–2,7. Latihan: mengapa aliran gaya tidak memadat tajam di antara keduanya?</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk susunan segaris searah tarik.</p>
<h4>Keterkaitan</h4><p>Landasan Bab 19.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Sec. 4.3, Chart 4.20.</p>
</details>
<details><summary><h3>B. Barisan Lubang Melintang Tegak Lurus Arah Beban</h3></summary>
<p><strong>Catatan:</strong> Pengurangan luas neto dan interaksi lubang melintang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efisiensi ligamen dan menghindari rumus tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Pitch p_t dan eta = (p_t - d)/p_t.</li><li>Tegangan neto naik tajam saat rapat.</li><li>Kurva Ktn khusus baris lubang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_net = sigma_gross / eta.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung eta, sigma_net, lalu kalikan Ktn sesuai d/p_t.</p>
<h4>Contoh &amp; latihan</h4><p>d=20, p_t=50 mm (eta=0,60), sigma_gross=60 MPa memberi sigma_net=100 MPa (puncak ~ 215 MPa). Latihan: eta bila p_t=80 mm (kunci: 0,75).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada pelat datar seragam.</p>
<h4>Keterkaitan</h4><p>Terkait tubesheet penukar panas.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Chart 4.21; ASME BPVC Sec. VIII Div. 1.</p>
</details>
<details><summary><h3>C. Pola Lubang Zig-Zag (Staggered) pada Pelat Sambungan</h3></summary>
<p><strong>Catatan:</strong> Jalur patah lurus vs diagonal pada lubang berselang-seling.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Koreksi s^2 / (4g) untuk lebar neto terlemah.</p>
<h4>Poin bahasan</h4><ul><li>Stagger s dan gauge g.</li><li>Luas neto lurus vs zigzag.</li><li>Menurunkan kepadatan lubang satu potongan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>w_net,zigzag = W - n*d + sum(s^2/(4*g)).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi semua jalur kandidat, pakai yang terkecil.</p>
<h4>Contoh &amp; latihan</h4><p>Pola zigzag menambah panjang jalur diagonal sehingga lebih efisien. Latihan: koreksi satu segmen s=30, g=45 mm (kunci: +5,0 mm).</p>
<h4>Batas Cakupan</h4><p>Pendekatan batas baja struktural AISC.</p>
<h4>Keterkaitan</h4><p>Melengkapi sambungan baut multi-baris.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. B4.3.</p>
</details>
<details><summary><h3>D. Jarak Aman Antar-Lubang untuk Mengabaikan Interaksi</h3></summary>
<p><strong>Catatan:</strong> Aturan praktis kapan dua lubang dianggap terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyederhanakan perhitungan awal dengan aman.</p>
<h4>Poin bahasan</h4><ul><li>Aturan c >= 4d sampai 5d.</li><li>Pada >= 5d gangguan Kirsch turun < 3%.</li><li>Menghemat waktu analisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio c/d >= 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila jarak pusat >= 5d, pakai rumus lubang tunggal Bab 2.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang d=16 mm berjarak 80 mm (c/d=5) independen. Latihan: cek d=25 mm berjarak 60 mm (kunci: berinteraksi, c/d=2,4).</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku pada komposit anisotropik.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 2.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Bab 4.</p>
</details>
<details><summary><h3>E. Ringkasan Aplikasi Praktis: Pelat Penukar Panas dan Rangka</h3></summary>
<p><strong>Catatan:</strong> Contoh nyata efisiensi ligamen di industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan teori lubang majemuk ke perangkat nyata.</p>
<h4>Poin bahasan</h4><ul><li>Tubesheet penukar panas.</li><li>Lightening holes rangka kendaraan.</li><li>Cegah sobek ligamen tipis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi ligamen eta.</p>
<h4>Rumus &amp; prosedur</h4><p>Seimbangkan pengurangan berat vs kekuatan ligamen.</p>
<h4>Contoh &amp; latihan</h4><p>Lightening holes berbibir flens menjaga rangka ringan dan kaku. Latihan: keuntungan flanging pada pelat tipis?</p>
<h4>Batas Cakupan</h4><p>Kode tubesheet lengkap di TEMA/ASME BPVC.</p>
<h4>Keterkaitan</h4><p>Transisi ke Bab 19.</p>
<p><strong>Sumber:</strong> ASME BPVC Sec. VIII; TEMA Standards, 10th ed.</p>
</details>
</details>

<details><summary><h2>Bab 19: Alur Pereda Tegangan di Belakang Lubang dan di Kaki Takik Sekilas</h2></summary>
<p><strong>Catatan:</strong> Aplikasi prinsip shielding (Bab 18) untuk melunakkan aliran gaya di sekitar lubang/takik eksisting.</p>
<details><summary><h3>A. Prinsip Lubang Pereda (Stress-Relief Holes) di Sisi Lubang Utama</h3></summary>
<p><strong>Catatan:</strong> Dua lubang kecil segaris beban di kiri dan kanan lubang utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan shielding untuk menurunkan Kt puncak.</p>
<h4>Poin bahasan</h4><ul><li>Mengarahkan aliran gaya lebih landai.</li><li>Turun Kt 10–20% bila ukuran tepat.</li><li>Efektif beban uniaksial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_bantu (0,5–0,8 d_utama), jarak c.</p>
<h4>Rumus &amp; prosedur</h4><p>Letakkan segaris persis dengan arah beban tarik.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang utama 20 mm ditambah dua lubang bantu 12 mm pada c=30 mm melunakkan puncak tepi. Latihan: risiko bila lubang bantu melintang beban?</p>
<h4>Batas Cakupan</h4><p>Tidak efektif beban biaksial sama/acak.</p>
<h4>Keterkaitan</h4><p>Penerapan Bab 18.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), Sec. 4.3; Heywood (1952).</p>
</details>
<details><summary><h3>B. Menahan Perambatan Retak Sementara dengan Stop-Drilling</h3></summary>
<p><strong>Catatan:</strong> Mengebor ujung retak tajam menaikkan radius rho.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penurunan puncak saat ujung retak dibor bulat.</p>
<h4>Poin bahasan</h4><ul><li>Menaikkan rho dari ~0 menjadi r_b.</li><li>Mengulur waktu perbaikan.</li><li>Bukan pengganti permanen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Inglis Kt = 1 + 2*sqrt(a/rho).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan mata bor tepat mencakup ujung terdalam retak.</p>
<h4>Contoh &amp; latihan</h4><p>Retak 2a=40 mm (a=20) dibor 6 mm (rho=3 mm) memberi Kt=6,16. Latihan: bor 10 mm (rho=5 mm) (kunci: 5,00).</p>
<h4>Batas Cakupan</h4><p>Hanya penahan sementara; wajib diganti.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Inglis (Bab 5) ke lapangan.</p>
<p><strong>Sumber:</strong> Dowling (2013); FAA AC 43.13-1B.</p>
</details>
<details><summary><h3>C. Alur Pereda Berbentuk Sabit di Sisi Bahu atau Takik Pelat</h3></summary>
<p><strong>Catatan:</strong> Penggalian alur dangkal di daerah tak berbeban dekat sudut tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuang material zona mati untuk melancarkan aliran gaya.</p>
<h4>Poin bahasan</h4><ul><li>Tidak merusak penampang neto.</li><li>Meredam puncak sudut 90 deg.</li><li>Populer pada rangka tuang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur sabit di hilir diskontinuitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Jaga tebal dinding minimum penampang utama.</p>
<h4>Contoh &amp; latihan</h4><p>Alur dangkal sejajar aliran gaya meredistribusi tegangan dari sudut dalam sempit. Latihan: syarat agar alur pereda tidak jadi titik gagal baru?</p>
<h4>Batas Cakupan</h4><p>Alur non-standar perlu cek numerik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9C.</p>
<p><strong>Sumber:</strong> Mattheck (1998); Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>D. Kriteria Keselamatan dan Batas Penerapan Alur Pereda</h3></summary>
<p><strong>Catatan:</strong> Risiko mengebor lubang bantu pada komponen bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari modifikasi tanpa cek ulang neto dan kebocoran.</p>
<h4>Poin bahasan</h4><ul><li>Dilarang pada bejana tekan.</li><li>Cek perubahan tekuk pelat tipis.</li><li>Catat dalam revisi gambar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan luas neto dan kekakuan tekuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kekuatan neto dan risiko korosi celah.</p>
<h4>Contoh &amp; latihan</h4><p>Diizinkan pada rangka terbuka kering bercat, dilarang pada pipa hidrolik/ketel uap. Latihan: risiko lingkungan lubang bantu luar ruangan?</p>
<h4>Batas Cakupan</h4><p>Kode resmi lebih utama dari heuristik.</p>
<h4>Keterkaitan</h4><p>Menjaga keselamatan lintas buku.</p>
<p><strong>Sumber:</strong> ASME BPVC Sec. VIII; AISC 360-22.</p>
</details>
<details><summary><h3>E. Pemeriksaan Silang Pengaruh Alur Pereda terhadap Massa dan Biaya</h3></summary>
<p><strong>Catatan:</strong> Menilai apakah penambahan lubang pereda sepadan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan layak dibanding naik tebal/radius awal.</p>
<h4>Poin bahasan</h4><ul><li>Hemat untuk retrofit komponen terpasang.</li><li>Desain baru: perbesar fillet sejak awal.</li><li>Estetika dan proteksi korosi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya retrofit vs ganti komponen baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan geometri bersih pada desain baru.</p>
<h4>Contoh &amp; latihan</h4><p>Tambah dua lubang bantu pada pelat lama jauh lebih murah dari bongkar mesin. Latihan: bandingkan pemesinan fillet baru vs lubang pereda.</p>
<h4>Batas Cakupan</h4><p>Analisis biaya ilustratif.</p>
<h4>Keterkaitan</h4><p>Menutup strategi pengurangan Kt.</p>
<p><strong>Sumber:</strong> Boothroyd et al. (2011).</p>
</details>
</details>

<details><summary><h2>Bab 20: Konsentrasi Tegangan Kontak pada Dinding Lubang Pin Berbeban Sekilas</h2></summary>
<p><strong>Catatan:</strong> Pertemuan tegangan kontak lokal (pin-lubang) dan konsentrasi tegangan tarik tepi lubang.</p>
<details><summary><h3>A. Profil Distribusi Tekanan Kontak di Dinding Lubang Pin</h3></summary>
<p><strong>Catatan:</strong> Distribusi kosinus/Hertzian di busur kontak pin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan tumpu rata-rata vs tekanan puncak aktual.</p>
<h4>Poin bahasan</h4><ul><li>Puncak di garis tengah dorongan pin.</li><li>Celah besar mempersempit busur kontak.</li><li>Celah sempit meratakan tekanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>p_avg = F/(d*t); p_max ~ (4/pi)*p_avg.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi tanpa celah: p_max ~ 1,27*p_avg.</p>
<h4>Contoh &amp; latihan</h4><p>d=20, t=12 mm, F=24 kN (p_avg=100 MPa) memberi p_max=127,3 MPa. Latihan: F=30 kN, d=25, t=10 mm (kunci: 152,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Kontak Hertz penuh di rumpun Tribologi.</p>
<h4>Keterkaitan</h4><p>Memperdalam Bab 10.</p>
<p><strong>Sumber:</strong> Johnson (1985); Pilkey, Pilkey & Bi (2020), Sec. 4.4.</p>
</details>
<details><summary><h3>B. Dampak Celah (Clearance) Pin terhadap Kenaikan Ktn Tarik Neto</h3></summary>
<p><strong>Catatan:</strong> Efek gabungan penyempitan kontak dan konsentrasi tarik ekuator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih toleransi suaian pin-lubang optimal.</p>
<h4>Poin bahasan</h4><ul><li>Celah longgar memicu fretting.</li><li>Celah sempit menyulitkan rakit.</li><li>Suaian ISO H7/f6 atau H7/g6.</li></ul>
<h4>Definisi &amp; notasi</h4><p>c_r = (D_lubang - d_pin) / d_pin.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai suaian terkendali, hindari lubang oversize.</p>
<h4>Contoh &amp; latihan</h4><p>Bushing baja/perunggu menjaga celah clevis pin tetap kecil. Latihan: beda bushing pas vs lubang polos?</p>
<h4>Batas Cakupan</h4><p>Umur keausan geser kering tak dibahas.</p>
<h4>Keterkaitan</h4><p>Terkait toleransi Bab 21.</p>
<p><strong>Sumber:</strong> ISO 286-1; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>C. Gesekan Antara Pin dan Dinding Lubang</h3></summary>
<p><strong>Catatan:</strong> Koefisien gesek menggeser lokasi puncak tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Manfaat pelumasan pada sambungan pin bergerak.</p>
<h4>Poin bahasan</h4><ul><li>Gesekan tinggi geser puncak dari 90 deg.</li><li>Pelumasan tekan fretting corrosion.</li><li>Risiko mikro-retak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>mu = koefisien gesek pin-lubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Sediakan grease nipple pada sendi berbeban berulang.</p>
<h4>Contoh &amp; latihan</h4><p>Pin kering berkarat memicu retak fretting jauh sebelum luluh. Latihan: kerugian alur pelumasan di ekuator tarik?</p>
<h4>Batas Cakupan</h4><p>Fretting mendalam di buku Tribologi.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemeliharaan Bab 10.</p>
<p><strong>Sumber:</strong> Waterhouse (1992); Norton (2020).</p>
</details>
<details><summary><h3>D. Perkuatan Dinding Lubang dengan Cold Expansion</h3></summary>
<p><strong>Catatan:</strong> Ekspansi dingin mandrel di industri pesawat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menciptakan tegangan sisa tekan permanen di sekitar lubang.</p>
<h4>Poin bahasan</h4><ul><li>Mandrel lebih besar ditarik lewat lubang.</li><li>Luluh terkendali ciptakan sisa tekan.</li><li>Naikkan umur tahan retak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspansi (%) = ((D_mandrel - D_awal)/D_awal)*100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Kisaran umum 2–4% diakhiri reaming halus.</p>
<h4>Contoh &amp; latihan</h4><p>Standar pada sambungan sayap pesawat aluminium. Latihan: kaitkan dengan superposisi tegangan sisa Bab 17.</p>
<h4>Batas Cakupan</h4><p>Butuh alat khusus kedirgantaraan.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 17.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 5; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>E. Pemeriksaan Silang Ketahanan Tumpu vs Tarik Neto Pin</h3></summary>
<p><strong>Catatan:</strong> Pastikan seluruh mode utama dinding lubang terperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cek ganda cepat sambungan clevis pin/mata rantai.</p>
<h4>Poin bahasan</h4><ul><li>p_avg = F/(d*t).</li><li>s_net = F/((W-d)*t).</li><li>tau_v (Bab 10E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tiga pemeriksaan dasar sambungan pin.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ketiga tegangan, cari margin terkecil.</p>
<h4>Contoh &amp; latihan</h4><p>W=60, d=20, t=10 mm, F=20 kN, e=30 mm: p_avg=100, s_net=50, tau_v=50 MPa. Latihan: mode terdekat batas bila Sy=250 MPa?</p>
<h4>Batas Cakupan</h4><p>Belum memasukkan faktor kejut dinamis.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 10.</p>
<p><strong>Sumber:</strong> ASME BTH-1; Mott et al. (2018).</p>
</details>
</details>

<details><summary><h2>Bab 21: Memilih Jari-Jari Fillet dari Ruang Pasang Komponen Tetangga Poros</h2></summary>
<p><strong>Catatan:</strong> Sinkronisasi antara kebutuhan Kt dan ruang rakit aktual komponen tetangga.</p>
<details><summary><h3>A. Kendala Chamfer Cincin Dalam Bantalan Gelinding</h3></summary>
<p><strong>Catatan:</strong> Perbandingan r_s,min katalog vs r_min hitungan Kt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih radius bahu agar bantalan duduk tegak lurus.</p>
<h4>Poin bahasan</h4><ul><li>Bantalan tak boleh menumpu di fillet.</li><li>Definisi r_a,max katalog.</li><li>Risiko cincin dalam miring.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_a,max = fillet poros maksimum yang diizinkan bantalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil r_a,max dari halaman dimensi katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan 6308 (r_s,min=1,5 mm) butuh relief groove/spacer jika Kt menuntut r=3,0 mm. Latihan: cek 6208 (r_s,min=1,1 mm) vs r=1,2 mm (kunci: tak cocok).</p>
<h4>Batas Cakupan</h4><p>Kapasitas beban bantalan di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menjawab kendala Subbab 3D dan Bab 15.</p>
<p><strong>Sumber:</strong> SKF Catalogue; ISO 582.</p>
</details>
<details><summary><h3>B. Penempatan Hub Roda Gigi, Puli, dan Kopling di Dekat Bahu</h3></summary>
<p><strong>Catatan:</strong> Kecocokan chamfer lubang hub dengan fillet bahu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan chamfer hub untuk menyisipkan fillet lebih besar.</p>
<h4>Poin bahasan</h4><ul><li>Hub umumnya ber-chamfer 2–4 mm.</li><li>Spacer adaptor ruang.</li><li>Cek tumpukan aksial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C_hub > r_fillet.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan chamfer hub > r_fillet + kelonggaran 0,3–0,5 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Chamfer 3x45 deg menampung fillet R 2,5 mm. Latihan: kelonggaran min pada C_hub=4,0 mm bila r=3,0 +/- 0,2 mm (kunci: 0,8 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas gaya press-fit hub.</p>
<h4>Keterkaitan</h4><p>Mendukung Buku 04.</p>
<p><strong>Sumber:</strong> Mott et al. (2018); DIN 509.</p>
</details>
<details><summary><h3>C. Desain Alur Pereda DIN 509 (Tipe E dan Tipe F)</h3></summary>
<p><strong>Catatan:</strong> Dimensi baku alur pereda permukaan gerinda bahu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih Tipe E (silindris) vs Tipe F (silindris dan muka bahu).</p>
<h4>Poin bahasan</h4><ul><li>Dimensi standar menurut d.</li><li>Pengaruh kedalaman t_1.</li><li>Dudukan rapat 100%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DIN 509 Tipe E dan F.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih ukuran dari tabel DIN 509 sesuai d, cek Kt lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d=40 mm dengan gerinda dua bidang memakai Tipe F (kedalaman ~0,3 mm). Latihan: kapan Tipe E cukup?</p>
<h4>Batas Cakupan</h4><p>Cek edisi terbaru DIN 509.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9A.</p>
<p><strong>Sumber:</strong> DIN 509:2006; ISO 10209.</p>
</details>
<details><summary><h3>D. Perhitungan Tumpukan Toleransi Aksial (Stack-Up) di Area Bahu</h3></summary>
<p><strong>Catatan:</strong> Mencegah salah ukur celah aksial komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jarak terburuk (worst-case).</p>
<h4>Poin bahasan</h4><ul><li>Variasi panjang poros, tebal spacer, bahu.</li><li>Alur pasak tak boleh tembus fillet.</li><li>Hindari tekan tak diinginkan pada bantalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Celah_min = L_nom_bahu - L_max_komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh toleransi terburuk aksial.</p>
<h4>Contoh &amp; latihan</h4><p>Jarak alur ke fillet 5,0 mm (+/-0,5 dan +/-0,3) memberi celah terburuk 4,2 mm. Latihan: jika nominal 2,0 mm (kunci: 1,2 mm, sempit).</p>
<h4>Batas Cakupan</h4><p>Pendekatan RSS di rumpun Metrologi.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab 4E.</p>
<p><strong>Sumber:</strong> ASME Y14.5-2018; Drake (1999).</p>
</details>
<details><summary><h3>E. Checklist Keputusan Akhir Jari-Jari Fillet untuk Gambar Produksi</h3></summary>
<p><strong>Catatan:</strong> Daftar periksa menghubungkan Kt, bantalan, dan bengkel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah revisi mendadak di lantai produksi.</p>
<h4>Poin bahasan</h4><ul><li>Cek Kt <= target.</li><li>Cek r_max <= r_a,max.</li><li>Cek pahat dan catatan Ra.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DFM sign-off gambar kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandatangani setelah kekuatan, rakit, dan manufaktur terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Poros gearbox disetujui: R 2,0 mm (Kt=1,82 <= 1,90), cocok spacer chamfer 3,0 mm, pahat standar. Latihan: pihak verifikasi checklist?</p>
<h4>Batas Cakupan</h4><p>Terbatas antarmuka bahu poros.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 22.</p>
<p><strong>Sumber:</strong> Boothroyd et al. (2011); Budynas & Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 22: Batas Pemakaian Diagram Kt untuk Takik Sangat Tajam dan Material Rapuh</h2></summary>
<p><strong>Catatan:</strong> Penegasan di mana teori Kt berhenti berlaku dan disiplin mana yang wajib mengambil alih (mekanika retakan Buku 46).</p>
<details><summary><h3>A. Singularitas Tegangan saat Jari-Jari Akar Mendekati Nol (rho -&gt; 0)</h3></summary>
<p><strong>Catatan:</strong> Persamaan Inglis menunjukkan Kt menuju tak hingga pada retak ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan grafik Kt tak lagi bermakna.</p>
<h4>Poin bahasan</h4><ul><li>lim(rho->0) [1 + 2*sqrt(a/rho)] = tak hingga.</li><li>Alasan retak nyata tak hancur di beban nol.</li><li>Transisi ke faktor intensitas K_I.</li></ul>
<h4>Definisi &amp; notasi</h4><p>K_I = Y * sigma * sqrt(pi*a) (satuan MPa*m^0,5).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila ada retak nyata, hentikan Kt dan beralih ke mekanika retakan (Buku 46).</p>
<h4>Contoh &amp; latihan</h4><p>Retak 2a=10 mm (a=5) dengan rho=0,001 mm memberi Kt Inglis=142,4. Latihan: satuan SI K_I (kunci: MPa*m^0,5).</p>
<h4>Batas Cakupan</h4><p>Pertumbuhan retak Paris dan K_Ic di Buku 46.</p>
<h4>Keterkaitan</h4><p>Menyerahkan domain retakan ke Buku 46.</p>
<p><strong>Sumber:</strong> Anderson (2017), 4th ed.; Inglis (1913).</p>
</details>
<details><summary><h3>B. Sensitivitas Material Rapuh Ekstrem terhadap Cacat Mikro</h3></summary>
<p><strong>Catatan:</strong> Keramik, kaca, dan besi cor kelabu vs baja liat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami patah katastropik material rapuh.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa luluh penumpul takik.</li><li>Sebaran cacat acak Weibull.</li><li>Grafit internal besi cor kelabu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Weibull m.</p>
<h4>Rumus &amp; prosedur</h4><p>Kaca/keramik pakai Kt penuh terhadap Sut; besi cor kelabu statik kurang sensitif takik makro.</p>
<h4>Contoh &amp; latihan</h4><p>Kaca bergores mikro patah jauh di bawah kekuatan ikatan kimia. Latihan: bandingkan AISI 1020 vs kaca.</p>
<h4>Batas Cakupan</h4><p>Weibull mendalam di Ilmu Material Keramik.</p>
<h4>Keterkaitan</h4><p>Terhubung Buku 38.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), 10th ed.; Pilkey, Pilkey & Bi (2020).</p>
</details>
<details><summary><h3>C. Ketidakberlakuan Kt di Zona Plastisitas Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Seluruh grafik Peterson berasumsi elastis linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Deteksi saat puncak > Sy sehingga K_sigma turun.</p>
<h4>Poin bahasan</h4><ul><li>K_sigma turun sementara K_epsilon naik.</li><li>Hukum Neuber K_sigma*K_epsilon = Kt^2.</li><li>Batas elastis murni.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_lokal * epsilon_lokal = (Kt * sigma_nom)^2 / E.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila Kt*sigma_nom > Sy, tafsirkan sebagai indikator redistribusi plastis.</p>
<h4>Contoh &amp; latihan</h4><p>Kt*sigma_nom=400 MPa pada Sy=250 MPa menghasilkan tegangan lokal aktual ~250–265 MPa dengan regangan besar. Latihan: dua konsekuensi zona plastis berulang?</p>
<h4>Batas Cakupan</h4><p>LCF dibahas di Buku 42.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 1C.</p>
<p><strong>Sumber:</strong> Neuber (1961); Dowling (2013), Bab 14.</p>
</details>
<details><summary><h3>D. Batas Penerapan untuk Material Anisotropik dan Komposit</h3></summary>
<p><strong>Catatan:</strong> Asumsi sifat mekanik isotropik homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari Kt = 3 mentah pada CFRP searah.</p>
<h4>Poin bahasan</h4><ul><li>Unidirectional CFRP bisa mencapai Kt 5–8.</li><li>Delaminasi bibir lubang.</li><li>Rumus ortotropik khusus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kekakuan E_1 / E_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tabel klasik khusus logam/polimer isotropik; komposit rujuk Peterson edisi 4.</p>
<h4>Contoh &amp; latihan</h4><p>Kuasi-isotropik mendekati Kt ~ 3, sedangkan searah 0 deg memusatkan tegangan sangat tajam. Latihan: mengapa mata bor khusus wajib untuk CFRP?</p>
<h4>Batas Cakupan</h4><p>Laminat komposit di rumpun Material Maju.</p>
<h4>Keterkaitan</h4><p>Menjaga batas seluruh katalog grafik.</p>
<p><strong>Sumber:</strong> Pilkey, Pilkey & Bi (2020), 4th ed.; Jones (1999).</p>
</details>
<details><summary><h3>E. Peta Lanjut Estafet Pengetahuan: Dari Kt ke Kelelahan, Creep, dan Retakan</h3></summary>
<p><strong>Catatan:</strong> Peta jalan setelah menguasai Buku 39.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan seluruh buku rumpun Kekuatan Material dan Teori Kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Statik tanpa retak: Buku 38 + 39.</li><li>Siklik: Buku 42 dan 43.</li><li>Suhu tinggi lama: Buku 45.</li><li>Sudah retak: Buku 46.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta keputusan mode evaluasi kekuatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih jalur dari kondisi beban, suhu, dan cacat awal.</p>
<h4>Contoh &amp; latihan</h4><p>Poros turbin gas 650 C butuh Buku 39, 42, dan 45. Latihan: rujukan utama untuk retak las 8 mm bejana tekan (kunci: Buku 46).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh cakupan Buku 39.</p>
<h4>Keterkaitan</h4><p>Membuka transisi menuju Buku 40 (Balok yang Melentur).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), 11th ed.; Pilkey, Pilkey & Bi (2020), 4th ed.</p>
</details>
</details>
