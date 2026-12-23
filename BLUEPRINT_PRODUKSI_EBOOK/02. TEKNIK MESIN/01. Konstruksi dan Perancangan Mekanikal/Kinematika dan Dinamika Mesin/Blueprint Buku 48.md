<h1>Empat Batang, Seribu Gerak: Mekanisme Taut dan Metode Instant Center</h1>

<h2>Daftar Bab Buku 48</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin | <strong>Buku:</strong> 48</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas secara penuh mekanisme taut empat batang planar (R-R-R-R) dan perluasan dasarnya: syarat perakitan dan konfigurasi open/crossed, hukum Grashof dan empat inversi utama, sudut transmisi, posisi ekstrem toggle, time ratio, keuntungan mekanis, metode instant center dan teorema tiga pusat Aronhold-Kennedy beserta diagram lingkaran, analisis posisi Freudenstein, poligon kecepatan dan percepatan grafis beserta image segitiga, rumus kecepatan-percepatan analitik tertutup Norton, coupler curves (Watt, Chebyshev, Roberts, cognates), sintesis grafis dua/tiga posisi, aplikasi industri, toleransi dan celah, pengantar 6-batang Watt/Stephenson, implementasi Python/spreadsheet 360 derajat, serta studi kasus desain wiper. Buku ini <strong>tidak</strong> mengulang fondasi vektor/Coriolis/Kutzbach umum (dirujuk ke Buku 47) dan <strong>tidak</strong> membahas mekanisme slider-crank inline/offset atau mesin torak (diserahkan ke Buku 49).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. (Bab 2-7).</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2016). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. (Bab 1-4).</li>
<li>Hrones, J. A., &amp; Nelson, G. L. (1951). <em>Analysis of the Four-Bar Linkage</em>. MIT Press / Wiley.</li>
<li>Sandor, G. N., &amp; Erdman, A. G. (1984). <em>Advanced Mechanism Design: Analysis and Synthesis</em>. Prentice-Hall.</li>
</ul>


<details>
<summary><h2>Bab 1: Anatomi Rantai Empat Batang Planar</h2></summary>
<p><strong>Catatan:</strong> Memetakan empat batang utama (ground, crank/input, coupler, rocker/output) serta syarat perakitan fisik sebelum analisis gerak.</p>
  <details>
  <summary><h3>A. Identifikasi Empat Batang dan Notasi Standar O2-A-B-O4</h3></summary>
  <p><strong>Catatan:</strong> Penamaan baku setiap batang dan engsel pada mekanisme empat batang planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menamai seluruh batang dan pin secara konsisten agar persamaan tidak tertukar.</p>
  <h4>Poin bahasan</h4><p>L1 = d (ground), L2 = a (input), L3 = b (coupler), L4 = c (output); engsel tetap O2, O4.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut theta_2, theta_3, theta_4 diukur CCW dari sumbu +X (O2 ke O4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai selalu dari O2 di kiri (0,0), letakkan O4 di kanan (d,0), lalu beri indeks berurutan searah loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme acuan buku ini memiliki d = 0,25 m, a = 0,08 m, b = 0,22 m, c = 0,15 m. Latihan: berapa total derajat kebebasan rantai 4-bar ini menurut Kutzbach? (kunci: 3(4-1) - 2(4) = 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan Kutzbach umum (dirujuk ke Buku 47 Bab 11).</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh analisis Buku 48. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Perakitan Geometris (Closure Inequality)</h3></summary>
  <p><strong>Catatan:</strong> Uji apakah empat panjang batang yang diberikan dapat dirangkai menjadi loop tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Uji apakah empat panjang batang yang diberikan dapat dirangkai menjadi loop tertutup.</p>
  <h4>Poin bahasan</h4><p>Memastikan panjang batang terbesar lebih pendek daripada jumlah tiga batang lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>L_max < S + P + Q (strict closure); bila sama, rantai kolinear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan empat panjang menjadi S <= P <= Q <= L lalu uji ketaksamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (0,08; 0,15; 0,22; 0,25) m memberi L = 0,25 < 0,08 + 0,15 + 0,22 = 0,45 m (dapat dirangkai). Latihan: uji (0,05; 0,08; 0,10; 0,30) m (kunci: tidak bisa dirangkai karena 0,30 > 0,23).</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa geometri nominal tanpa toleransi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib sebelum uji Grashof Bab 2. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Terbuka (Open) versus Menyilang (Crossed)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua cara merangkai empat batang yang sama untuk sudut input theta_2 tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cabang perakitan open dari crossed.</p>
  <h4>Poin bahasan</h4><p>Untuk satu theta_2 terdapat dua solusi sudut (theta_3, theta_4) simetris terhadap diagonal O4-A.</p>
  <h4>Definisi &amp; notasi</h4><p>Sirkuit perakitan tidak berubah kecuali mekanisme dilepas fisiknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik diagonal dari A ke O4 lalu gambarkan dua lingkaran jari-jari b dan c; dua titik potongnya adalah B_open dan B_crossed.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan theta_2 = 90 derajat, konfigurasi open memberi theta_3 = 17,09 derajat dan theta_4 = 105,35 derajat. Latihan: berapa banyak titik potong lingkaran B yang mungkin? (kunci: 0, 1, atau 2 titik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme 6-batang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan tanda plus/minus akar kuadrat di Bab 6. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Gerak Utama: Coupler Curve, Ayun, dan Transfer</h3></summary>
  <p><strong>Catatan:</strong> Memetakan mengapa rantai empat batang menjadi tulang punggung mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penggunaan gerak input-output versus lintasan titik coupler.</p>
  <h4>Poin bahasan</h4><p>Function generation (theta_4 vs theta_2), path generation (lintasan P), motion generation (posisi + sudut coupler).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kategori klasik sintesis dan aplikasi mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan terlebih dahulu apakah target desain berupa sudut ayun output, lintasan titik P, atau orientasi baki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme wiper kaca mobil memakai function generation; lengan pemindah baki memakai motion generation. Latihan: klasifikasikan mekanisme pengait film kamera yang mengikuti lintasan huruf D (kunci: path generation).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas sintesis analitik Freudenstein lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengikat konteks industri di seluruh Bab 2-18. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Rantai Empat Batang dari Mekanisme Slider-Crank</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan terhadap Buku 49 agar tidak terjadi tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa slider-crank adalah kasus khusus L4 menuju tak hingga.</p>
  <h4>Poin bahasan</h4><p>4-bar memiliki 4 sendi R; slider-crank memiliki 3 R dan 1 P.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara kinematik, lintasan lurus slider ekivalen busur berjari-jari tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 48 untuk semua taut empat sendi putar (R-R-R-R) dan rujuk Buku 49 untuk R-R-R-P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gunting pemotong berengsel penuh dianalisis di Buku 48, sedangkan pompa torak dianalisis di Buku 49. Latihan: buku mana untuk mekanisme R-R-R-P? (kunci: Buku 49).</p>
  <h4>Batas Cakupan</h4><p>Menjaga pemisahan seri Kinematika.</p>
  <h4>Keterkaitan</h4><p>Batas cakupan terhadap Blueprint Buku 49.md. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Hukum Grashof dan Empat Inversi Utama</h2></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan kemampuan putar penuh rantai empat batang menggunakan kriteria Grashof S + L <= P + Q.</p>
  <details>
  <summary><h3>A. Kriteria Grashof Kelas I, II, dan III</h3></summary>
  <p><strong>Catatan:</strong> Aturan sederhana penentu apakah setidaknya satu batang dapat berputar 360 derajat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan rantai ke Grashof, non-Grashof, atau change-point.</p>
  <h4>Poin bahasan</h4><p>S = terpendek, L = terpanjang, P &amp; Q = dua lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas I (Grashof): S + L < P + Q; Kelas II (non-Grashof): S + L > P + Q; Kelas III (change-point): S + L = P + Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan empat panjang, jumlahkan S + L dan P + Q, lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan (0,08; 0,15; 0,22; 0,25), S + L = 0,33 < P + Q = 0,37 sehingga Grashof Kelas I! Latihan: klasifikasikan (0,10; 0,14; 0,18; 0,26) m (kunci: S+L = 0,36 > P+Q = 0,32, non-Grashof Kelas II).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan tabrakan fisik ketebalan batang.</p>
  <h4>Keterkaitan</h4><p>Menentukan jenis inversi Subbab 2B-2D. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batang input pasti berputar penuh padahal bukan link terpendek S.</p>
  </details>
  <details>
  <summary><h3>B. Crank-Rocker: Batang Terpendek S sebagai Input</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan gerak ayun berulang dari motor putar kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali syarat crank-rocker (S bersebelahan dengan ground).</p>
  <h4>Poin bahasan</h4><p>Link S berputar 360 derajat; link output berayun bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat: Grashof Kelas I dan link ground bersebelahan dengan S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan S terhubung langsung ke salah satu engsel tetap O2 atau O4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus acuan (d = 0,25 ground, a = 0,08 = S sebagai input) adalah crank-rocker sejati. Latihan: bila d tetap 0,25 dan S = 0,08 dipindah menjadi coupler, apa nama mekanismenya? (kunci: rocker-rocker Grashof).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torsi motor penggerak.</p>
  <h4>Keterkaitan</h4><p>Inversi paling lazim di industri. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Double-Crank (Drag-Link): Batang Terpendek S sebagai Ground</h3></summary>
  <p><strong>Catatan:</strong> Mengubah putaran konstan menjadi putaran tidak seragam pada poros kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali syarat drag-link dan pemakaian utamanya untuk variasi kecepatan.</p>
  <h4>Poin bahasan</h4><p>S = ground; kedua batang samping berputar 360 derajat penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pusat O2-O4 merupakan batang paling pendek dalam rantai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bahwa d = S dan S + L < P + Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memutar kasus acuan sehingga d = 0,08 m menjadi ground mengubahnya menjadi double-crank. Latihan: apakah kedua poros double-crank berputar dengan rasio kecepatan sudut konstan? (kunci: tidak, berubah-ubah setiap sudut).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan torsi puncak.</p>
  <h4>Keterkaitan</h4><p>Dasar mekanisme pembalik cepat drag-link. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Double-Rocker Grashof dan Triple-Rocker Non-Grashof</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme ayun yang memiliki coupler berputar penuh dari yang tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan fisik S sebagai coupler vs Kelas II.</p>
  <h4>Poin bahasan</h4><p>Grashof double-rocker: S berseberangan ground (coupler berputar penuh); non-Grashof: semua batang hanya berayun.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dulu S + L vs P + Q sebelum menguji posisi S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika non-Grashof, pastikan langkah aktuator dibatasi agar tidak menabrak titik mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme pintu garasi umumnya memakai triple-rocker non-Grashof yang digerakkan silinder linier. Latihan: pada Grashof double-rocker, batang mana yang bisa berputar 360 derajat relatif terhadap tetangganya? (kunci: coupler S).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pegas pengimbang.</p>
  <h4>Keterkaitan</h4><p>Menutup klasifikasi dasar Grashof. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Change-Point Mechanism (Paralelogram dan Antiparalelogram)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi singular saat S + L = P + Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya perpindahan cabang saat seluruh batang sejajar garis ground.</p>
  <h4>Poin bahasan</h4><p>Kasus khusus S + L = P + Q termasuk mekanisme paralelogram (L1=L3, L2=L4).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada posisi kolinear, mekanisme dapat berpindah dari paralelogram ke antiparalelogram tanpa pemandu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan pin pengarah atau massa inersia terarah jika memakai paralelogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rantai (0,10; 0,25; 0,10; 0,25) m memenuhi S+L = 0,35 = P+Q sehingga merupakan change-point paralelogram. Latihan: sebutkan satu cara mencegah paralelogram berpindah ke silang X (kunci: gunakan roda gigi/link ke-3 pengunci atau offset).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan redundan (dirujuk ke Buku 47 Bab 12).</p>
  <h4>Keterkaitan</h4><p>Penting untuk keamanan mekanisme angkat sejajar. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Matriks Identifikasi Cepat Grashof (Tabel Keputusan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel keputusan praktis satu halaman untuk menguji rantai empat batang apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jenis inversi dalam kurang dari 30 detik.</p>
  <h4>Poin bahasan</h4><p>Variabel uji: Tanda (S + L - P - Q) dan posisi link S terhadap ground.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua langkah uji: (1) kelas Grashof, (2) peran link S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kombinasi hasil uji terhadap empat kemungkinan nama mekanisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (Kelas I, S = input) = crank-rocker; (Kelas I, S = ground) = double-crank. Latihan: (Kelas I, S = coupler)? (kunci: double-rocker Grashof).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Alat bantu pemilihan awal sebelum Bab 3. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sudut Transmisi, Posisi Ekstrem, dan Time Ratio</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi kualitas dorongan mekanisme empat batang menggunakan sudut transmisi gamma serta menghitung rasio waktu langkah maju-balik.</p>
  <details>
  <summary><h3>A. Definisi Sudut Transmisi gamma dan Batas Aman Desain</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa efektif coupler mendorong rocker tanpa membuat sendi macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut lancip antara coupler dan rocker serta memeriksa batas 40 derajat.</p>
  <h4>Poin bahasan</h4><p>gamma = sudut terkecil antara L3 (b) dan L4 (c); batas umum industri 40 derajat <= gamma <= 140 derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>cos(gamma) = (b^2 + c^2 - d^2 - a^2 + 2 a d cos(theta_2)) / (2 b c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ambil nilai sudut lancip (mu = min(gamma, 180 - gamma)) sebagai ukuran kualitas transmisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gamma = 125 derajat, sudut transmisi efektif mu = 55 derajat (aman karena > 40 derajat). Latihan: apakah mu = 28 derajat layak untuk mesin kecepatan tinggi? (kunci: tidak, rawan macet dan gaya bantalan sangat besar).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gaya tekan bantalan secara penuh.</p>
  <h4>Keterkaitan</h4><p>Kriteria mutu utama sintesis 4-bar. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gamma = 155 derajat aman karena angkanya besar, padahal sudut lancipnya hanya 25 derajat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung gamma_min dan gamma_max pada Crank-Rocker</h3></summary>
  <p><strong>Catatan:</strong> Menemukan sudut transmisi terburuk tanpa perlu mengecek seluruh 360 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan theta_2 = 0 dan theta_2 = 180 derajat untuk menemukan ekstrem gamma.</p>
  <h4>Poin bahasan</h4><p>gamma_min terjadi di theta_2 = 0 (folded); gamma_max terjadi di theta_2 = 180 (extended).</p>
  <h4>Definisi &amp; notasi</h4><p>cos(gamma_min) = (b^2 + c^2 - (d - a)^2)/(2bc); cos(gamma_max) = (b^2 + c^2 - (d + a)^2)/(2bc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua sudut, lalu periksa deviasi terjauh dari 90 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan (d=0,25; a=0,08; b=0,22; c=0,15), gamma_min = 50,48 derajat dan gamma_max = 125,15 derajat (deviasi maks 39,52 derajat, sangat baik!). Latihan: apakah kasus acuan lolos batas >= 40 derajat? (kunci: ya, 50,48 >= 40 dan 180 - 125,15 = 54,85 >= 40).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada crank-rocker Grashof.</p>
  <h4>Keterkaitan</h4><p>Mempercepat evaluasi desain awal. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Ekstrem Ayunan Rocker (Dead Center / Toggle Positions)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut maksimum dan minimum rocker saat crank dan coupler segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar sudut ayun total (rocker swing angle).</p>
  <h4>Poin bahasan</h4><p>Extended: jarak O2-B = b + a; Folded: jarak O2-B = b - a.</p>
  <h4>Definisi &amp; notasi</h4><p>cos(phi_ext) = (d^2 + c^2 - (b+a)^2)/(2dc); cos(phi_fld) = (d^2 + c^2 - (b-a)^2)/(2dc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut ayun total delta_phi = phi_ext - phi_fld.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus acuan memberi phi_ext = 93,82 derajat, phi_fld = 29,31 derajat, sehingga sudut ayun rocker = 64,51 derajat. Latihan: jika diinginkan ayunan lebih besar, apakah panjang crank a diperbesar atau diperkecil? (kunci: diperbesar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis beban kejut pada toggle.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan time ratio Subbab 3D. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Time Ratio (TR) untuk Mekanisme Quick-Return Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan selisih sudut engkol langkah maju dan balik untuk mempercepat siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung TR = alpha / beta = (180 + delta) / (180 - delta).</p>
  <h4>Poin bahasan</h4><p>alpha = sudut engkol langkah kerja (> 180 deg); beta = sudut langkah balik (< 180 deg); alpha + beta = 360 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>TR = alpha / beta; bila TR = 1 berarti langkah maju-balik simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sudut delta antara dua garis posisi ekstrem engkol dari O2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika alpha = 210 derajat dan beta = 150 derajat, maka TR = 210/150 = 1,40 (langkah balik 40% lebih cepat). Latihan: hitung alpha dan beta jika diinginkan TR = 1,25 (kunci: alpha = 200 deg, beta = 160 deg).</p>
  <h4>Batas Cakupan</h4><p>Detail quick-return berbasis slider-crank ada di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Aplikasi utama 4-bar pemotong/penyerut. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Keuntungan Mekanis (Mechanical Advantage) pada Batang Empat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa MA = omega_2 / omega_4 dalam kondisi ideal tanpa gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir amplifikasi torsi di dekat posisi titik mati toggle.</p>
  <h4>Poin bahasan</h4><p>MA = T_out / T_in = |omega_2 / omega_4| (konservasi daya ideal).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat omega_4 mendekati nol di dekat toggle, MA melonjak sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan kecepatan sudut untuk menaksir torsi output sebelum analisis gaya penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan theta_2 = 90 deg, omega_2 = 10 dan omega_4 = 5,10 rad/s sehingga MA = 1,96. Latihan: berapa torsi output ideal jika T_in = 15 Nm? (kunci: 29,4 Nm).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan pin dan inersia.</p>
  <h4>Keterkaitan</h4><p>Jembatan intuitif ke dinamika gaya. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Instant Center of Velocity (Pusat Kecepatan Sesaat)</h2></summary>
<p><strong>Catatan:</strong> Menguasai konsep titik diam sesaat antar dua batang dan cara menghitung total jumlah instant center mekanisme.</p>
  <details>
  <summary><h3>A. Pengertian Instant Center I_ij sebagai Titik Berkecepatan Sama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa dua batang selalu berbagi satu titik relatif diam sesaat pada bidang planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan I_ij sebagai titik bersama berkecepatan absolut identik pada link i dan link j.</p>
  <h4>Poin bahasan</h4><p>v_{I_ij} pada link i sama persis besar dan arahnya dengan pada link j; I_ij = I_ji.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat satu pusat kecepatan sesaat untuk setiap pasangan dua batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila salah satu batang adalah ground (1), maka I_{1j} memiliki kecepatan absolut tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: engsel tetap O2 yang menghubungkan ground (1) dan crank (2) adalah instant center permanen I_12. Latihan: apakah I_23 pada engsel gerak A diam terhadap tanah? (kunci: tidak, hanya kecepatannya sama pada link 2 dan 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pusat percepatan sesaat.</p>
  <h4>Keterkaitan</h4><p>Fondasi teorema Kennedy Bab 5. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Jumlah Total Instant Center N = n(n - 1) / 2</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui tepat berapa banyak pusat yang wajib dicari agar tidak ada yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui tepat berapa banyak pusat yang wajib dicari agar tidak ada yang terlewat.</p>
  <h4>Poin bahasan</h4><p>Menghitung N kombinasi pasangan link untuk mekanisme n batang.</p>
  <h4>Definisi &amp; notasi</h4><p>N = n(n - 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi total jumlah link n termasuk ground.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4-bar memiliki N = 6; 6-bar memiliki N = 15; 8-bar memiliki N = 28 instant center. Latihan: berapa N untuk mekanisme 5-batang? (kunci: 10 instant center).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk mekanisme planar.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama setiap soal instant center. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi Instant Center Primer dari Jenis Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan pusat kecepatan sesaat yang langsung terlihat tanpa konstruksi Kennedy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi I primer untuk sendi R, sendi P, dan kontak rolling.</p>
  <h4>Poin bahasan</h4><p>Sendi R: di pusat pin; sendi P: di tak hingga tegak lurus garis luncur; rolling murni: di titik kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan seluruh I primer sebelum membuat diagram lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 4-bar, empat dari enam pusat langsung terlihat di empat engsel (I_12, I_23, I_34, I_14).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus 4-bar, hanya I_13 dan I_24 yang harus dicari dengan teorema Kennedy. Latihan: di mana letak instant center I_14 untuk slider yang bergerak horizontal? (kunci: di tak hingga pada arah vertikal).</p>
  <h4>Batas Cakupan</h4><p>Kontak rolling-sliding memiliki I di sepanjang garis normal kontak.</p>
  <h4>Keterkaitan</h4><p>Memangkas waktu pengerjaan secara drastis. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Instant Center Tetap, Permanen, dan Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pusat yang selalu di posisi sama dari pusat yang terus berpindah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan keenam pusat pada mekanisme empat batang.</p>
  <h4>Poin bahasan</h4><p>Tetap: I_12 dan I_14; permanen bergerak: I_23 dan I_34; sesaat tak permanen: I_13 dan I_24.</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat tak permanen hanya berlaku pada satu posisi sudut theta_2 tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung ulang I_13 dan I_24 setiap kali sudut engkol berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: I_23 selalu menempel di pin A, sedangkan I_13 berpindah di bidang mengikuti perpotongan garis O2-A dan O4-B. Latihan: apakah I_12 ikut berpindah saat engkol berputar? (kunci: tidak, tetap di O2).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan polodes (centrode) hanya ringkas.</p>
  <h4>Keterkaitan</h4><p>Memperjelas sifat sementara I_13 dan I_24. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Pengertian Centrode (Fixed dan Moving Polode)</h3></summary>
  <p><strong>Catatan:</strong> Memahami kurva jejak yang dilukis oleh I_13 sepanjang satu siklus gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan pasangan centrode dengan gerak coupler murni.</p>
  <h4>Poin bahasan</h4><p>Fixed centrode = jejak I_13 di ground; moving centrode = jejak I_13 di coupler.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerak coupler dapat direproduksi dengan menggelindingkan moving centrode di atas fixed centrode tanpa selip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat koordinat I_13 tiap 15 derajat untuk menggambar kedua kurva jejak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada roda menggelinding murni, fixed centrode adalah lantai lurus dan moving centrode adalah keliling roda. Latihan: apakah ada selip antara kedua centrode? (kunci: tidak pernah, selalu rolling murni).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan analitik panjang busur centrode.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi geometris gerak coupler. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi Instant Center untuk Mencari Kecepatan Titik Coupler P</h3></summary>
  <p><strong>Catatan:</strong> Menghitung v_P seketika dari jarak P ke I_13 tanpa perlu persamaan vektor panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan |v_P| = |omega_3| * r_{P/I13}.</p>
  <h4>Poin bahasan</h4><p>Arah v_P selalu tegak lurus garis hubung dari I_13 menuju P.</p>
  <h4>Definisi &amp; notasi</h4><p>Tentukan omega_3 dari v_A / r_{A/I13}, lalu kalikan omega_3 dengan jarak P ke I_13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: bila |v_A| = 0,80 m/s pada jarak 0,40 m dari I_13, maka |omega_3| = 2,0 rad/s; titik P berjarak 0,55 m dari I_13 memiliki |v_P| = 1,10 m/s. Latihan: di titik manakah kecepatan coupler tepat nol sesaat? (kunci: tepat di I_13).</p>
  <h4>Contoh &amp; latihan</h4><p>Hanya berlaku untuk kecepatan, bukan percepatan.</p>
  <h4>Batas Cakupan</h4><p>Metode tercepat mencari kecepatan titik bebas. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mencoba memakai instant center kecepatan I_13 sebagai pusat nol percepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Kennedy Tiga Pusat dan Diagram Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Menentukan seluruh instant center tersembunyi (seperti I_13 dan I_24) menggunakan garis perpotongan dua segitiga pusat.</p>
  <details>
  <summary><h3>A. Pernyataan dan Bukti Intuitif Teorema Aronhold-Kennedy</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tiga instant center untuk tiga benda bergerak harus segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teorema Kennedy tanpa menghafal buta.</p>
  <h4>Poin bahasan</h4><p>Untuk tiga link i, j, k, titik I_ij, I_jk, dan I_ik wajib terletak pada satu garis lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila tidak segaris, arah kecepatan titik I_jk akan bertentangan antara pengamatan dari link i dan link k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis melalui dua pusat yang sudah diketahui; pusat ketiga pasti terletak di sepanjang garis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk link 1, 2, dan 3, titik I_12, I_23, dan I_13 selalu segaris (sepanjang batang crank O2-A). Latihan: sebutkan tiga pusat untuk link 1, 3, dan 4 (kunci: I_13, I_34, I_14).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada gerak bidang planar 2D.</p>
  <h4>Keterkaitan</h4><p>Inti Bab 5. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Diagram Lingkaran untuk Mencari Pusat Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan poligon lingkaran berpenomoran 1..n untuk melacak seluruh pasangan pusat secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kebingungan pada mekanisme 4-bar dan 6-bar.</p>
  <h4>Poin bahasan</h4><p>Titik pada keliling = link; tali busur penuh = I diketahui; garis putus-putus = I dicari.</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat yang dicari terletak di perpotongan dua garis diagonal dari dua segitiga yang berbagi tali busur target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar lingkaran, tandai nomor link berurutan, tarik semua garis I primer, lalu cari diagonal yang memotong dua segitiga lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 4-bar, garis putus-putus I_13 adalah diagonal bersama segitiga (1-2-3) dan (1-4-3). Latihan: pasangan garis mana yang berpotongan untuk I_24? (kunci: garis I_12-I_14 dan garis I_23-I_34).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme spasial 3D.</p>
  <h4>Keterkaitan</h4><p>Alat kerja standar teknik mesin. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan I_13 dan I_24 pada Empat Batang Secara Grafis dan Analitik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik potong garis ekstensi crank/rocker serta ground/coupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik potong garis ekstensi crank/rocker serta ground/coupler.</p>
  <h4>Poin bahasan</h4><p>Menghitung koordinat tepat (x, y) dari I_13 dan I_24.</p>
  <h4>Definisi &amp; notasi</h4><p>I_13 = perpotongan garis (O2-A) dan (O4-B); I_24 = perpotongan (O2-O4) dan (A-B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun dua persamaan garis lurus y = m x + b lalu cari titik potongnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika garis (O2-A) vertikal x = 0 dan garis (O4-B) punya kemiringan m = -3,64 melalui (0,25; 0), maka I_13 berada di (0; 0,91) m. Latihan: ke mana posisi I_13 jika crank dan rocker tepat sejajar? (kunci: di tak hingga, omega_3 = 0 sesaat).</p>
  <h4>Batas Cakupan</h4><p>Periksa kasus garis sejajar agar tidak membagi nol.</p>
  <h4>Keterkaitan</h4><p>Dasar rasio kecepatan sudut Subbab 5D. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Rasio Kecepatan Sudut Menggunakan I_24</h3></summary>
  <p><strong>Catatan:</strong> Menghitung omega_4 langsung dari perbandingan jarak I_24 ke O2 dan O4 tanpa mencari omega_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung omega_4 langsung dari perbandingan jarak I_24 ke O2 dan O4 tanpa mencari omega_3.</p>
  <h4>Poin bahasan</h4><p>Menerapkan omega_4 / omega_2 = (O2 - I_24) / (O4 - I_24).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I_24 berada di antara O2 dan O4, arah putar omega_4 berlawanan omega_2; jika di luar, searah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak berarah I_24 dari kedua tumpuan tetap I_12 dan I_14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila I_24 terletak di kanan O4 sejauh 0,24 m (dan O2-O4 = 0,25 m), maka omega_4 / omega_2 = 0,49 / 0,24 = 2,04 searah. Latihan: bila I_24 tepat di tengah O2-O4, berapa omega_4 / omega_2? (kunci: -1,0 berlawanan arah).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat bila I_24 dekat, namun rawan galat grafis jika I_24 sangat jauh.</p>
  <h4>Keterkaitan</h4><p>Jalan pintas tercepat analisis kecepatan 4-bar. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Instant Center pada Mekanisme Enam Batang Watt dan Stephenson</h3></summary>
  <p><strong>Catatan:</strong> Memperluas penggunaan diagram lingkaran untuk 15 instant center.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas penggunaan diagram lingkaran untuk 15 instant center.</p>
  <h4>Poin bahasan</h4><p>Menemukan urutan segitiga Kennedy yang tidak buntu pada linkage 6-batang.</p>
  <h4>Definisi &amp; notasi</h4><p>Total 15 pusat; 7 primer dari engsel dan 8 dicari bertahap lewat lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari dahulu pusat yang memiliki dua segitiga lengkap sebelum beralih ke pusat bertingkat kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 6-bar Watt, mulailah mencari I_13 dan I_24 dari loop kiri terlebih dahulu sebelum menyeberang ke loop kanan. Latihan: berapa garis tali busur yang harus tergambar pada akhir diagram 6-bar? (kunci: tepat 15 garis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gaya 6-batang.</p>
  <h4>Keterkaitan</h4><p>Penerapan lanjut teorema Kennedy. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Posisi Analitik Empat Batang (Freudenstein)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menyelesaikan persamaan sudut theta_3 dan theta_4 secara tertutup untuk setiap nilai theta_2.</p>
  <details>
  <summary><h3>A. Persamaan Loop Vektor Tertutup Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan komponen X dan Y dari R2 + R3 - R4 - R1 = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan komponen X dan Y dari R2 + R3 - R4 - R1 = 0.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan dua persamaan trigonometri dasar bagi substitusi setengah sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>a cos th2 + b cos th3 - c cos th4 - d = 0; a sin th2 + b sin th3 - c sin th4 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan suku yang memuat sudut target ke satu sisi sebelum mengkuadratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gunakan d=0,25; a=0,08; b=0,22; c=0,15 untuk seluruh latihan Bab 6 agar konsisten. Latihan: berapa jumlah persamaan skalar dari 1 loop tertutup planar? (kunci: 2 persamaan).</p>
  <h4>Batas Cakupan</h4><p>Lanjutan langsung dari Buku 47 Bab 16.</p>
  <h4>Keterkaitan</h4><p>Dasar persamaan Freudenstein Subbab 6B. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta K1-K5 dan Persamaan Kuadrat Freudenstein</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi theta_3 untuk memperoleh persamaan kuadrat dalam tan(theta_4 / 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeliminasi theta_3 untuk memperoleh persamaan kuadrat dalam tan(theta_4 / 2).</p>
  <h4>Poin bahasan</h4><p>Menghitung kelima rasio panjang K1, K2, K3, K4, K5 secara tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>K1 = d/a, K2 = d/c, K3 = (a^2 - b^2 + c^2 + d^2)/(2ac), K4 = d/b, K5 = (c^2 - d^2 - a^2 - b^2)/(2ab).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi setengah sudut tan(theta/2) = t menghasilkan A t^2 + B t + C = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kasus acuan, K1 = 3,125; K2 = 1,667; K3 = 1,667. Latihan: hitung K4 untuk kasus acuan d = 0,25 dan b = 0,22 (kunci: K4 = 1,136).</p>
  <h4>Batas Cakupan</h4><p>Pastikan tanda plus/minus sesuai definisi sudut.</p>
  <h4>Keterkaitan</h4><p>Persamaan analitik paling terkenal di kinematika. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Akar Open dan Crossed untuk theta_4 dan theta_3</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai eksak sudut output dan coupler untuk kedua cabang perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai eksak sudut output dan coupler untuk kedua cabang perakitan.</p>
  <h4>Poin bahasan</h4><p>Memilih tanda akar negatif (open) atau positif (crossed) secara konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_4 = 2 * arctan((-B +- sqrt(B^2 - 4AC)) / (2A)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu fungsi arctan dengan tanda tepat, lalu uji balik error X dan Y ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan theta_2 = 90 derajat (open), diperoleh theta_3 = 17,09 derajat dan theta_4 = 105,35 derajat dengan galat penutupan 0,000000 m. Latihan: berapa batas toleransi error penutupan numerik yang dianggap sah? (kunci: < 1e-6 m).</p>
  <h4>Batas Cakupan</h4><p>Jangan berpindah cabang akar di tengah siklus 360 derajat.</p>
  <h4>Keterkaitan</h4><p>Verifikasi wajib sebelum analisis kecepatan Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Posisi Titik Coupler P(x_P, y_P)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan titik sembarang P yang menempel pada segitiga coupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lintasan titik sembarang P yang menempel pada segitiga coupler.</p>
  <h4>Poin bahasan</h4><p>Memakai jarak p dan sudut tetap alpha_3 terhadap garis AB.</p>
  <h4>Definisi &amp; notasi</h4><p>x_P = a cos(th2) + p cos(th3 + alpha_3); y_P = a sin(th2) + p sin(th3 + alpha_3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan terlebih dahulu posisi A dan sudut th3, lalu tambahkan vektor lokal AP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila p = 0,11 m dan alpha_3 = 0 (titik tengah AB), pada th2 = 90 deg diperoleh x_P = 0,105 m dan y_P = 0,112 m. Latihan: bila alpha_3 = 90 deg ke atas dari AB, arah vektor AP tegak lurus terhadap batang apa? (kunci: tegak lurus coupler AB).</p>
  <h4>Batas Cakupan</h4><p>Titik P dianggap kaku menyatu dengan coupler.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan data grafik coupler curve Bab 13. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Arti Fisik Diskriminan Negatif (B^2 - 4AC < 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat input non-Grashof dipaksa melewati batas ayunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi saat input non-Grashof dipaksa melewati batas ayunannya.</p>
  <h4>Poin bahasan</h4><p>Menangani posisi tidak mungkin dirangkai secara otomatis dalam kode komputer.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan < 0 berarti kedua lingkaran b dan c tidak saling berpotongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji D >= 0 sebelum memanggil fungsi sqrt(D) di spreadsheet atau Python.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme non-Grashof, memutar theta_2 ke area terlarang memicu error #NUM! di Excel. Latihan: apa makna fisis jika D tepat sama dengan 0? (kunci: posisi titik mati/limit saat engkol dan coupler segaris).</p>
  <h4>Batas Cakupan</h4><p>Penting untuk stabilitas skrip simulasi.</p>
  <h4>Keterkaitan</h4><p>Menghindari crash pada komputasi Bab 17. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
  <details>
  <summary><h3>F. Uji Konsistensi Loop Closure pada 360 Derajat Penuh</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan tabel sudut 0 hingga 360 derajat menggunakan residu posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan tabel sudut 0 hingga 360 derajat menggunakan residu posisi.</p>
  <h4>Poin bahasan</h4><p>Memastikan seluruh titik pada siklus benar-benar menutup loop.</p>
  <h4>Definisi &amp; notasi</h4><p>res_x = a cos th2 + b cos th3 - c cos th4 - d; res_y = a sin th2 + b sin th3 - c sin th4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |res| = hypot(res_x, res_y) di setiap baris; wajib < 1e-6 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan th2 = 90 deg, res_x = 0,000000 dan res_y = 0,000000. Latihan: bila residu mencapai 5 mm, apa penyebab terseringnya? (kunci: mencampur cabang akar open theta_3 dengan crossed theta_4).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Jaminan mutu posisi sebelum kecepatan Bab 7-8. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Diagram Kecepatan Grafis (Velocity Polygon)</h2></summary>
<p><strong>Catatan:</strong> Mengonstruksi poligon kecepatan vektor untuk menentukan kecepatan setiap titik dan kecepatan sudut empat batang secara visual.</p>
  <details>
  <summary><h3>A. Aturan Skala Gambar dan Kutub Nol Kecepatan (Pole O_v)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bidang gambar kecepatan terpisah dengan titik asal nol O_v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan bidang gambar kecepatan terpisah dengan titik asal nol O_v.</p>
  <h4>Poin bahasan</h4><p>Memilih skala gambar kecepatan agar poligon mudah dibaca dan akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala s_v (m/s per mm); seluruh vektor absolut selalu berawal dari O_v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur panjang v_A = a * omega_2, lalu pilih skala sehingga panjang panah v_A sekitar 40-60 mm di kertas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk v_A = 0,80 m/s, skala 1 mm = 0,02 m/s menghasilkan panjang vektor 40 mm. Latihan: berapa panjang garis v_B = 0,765 m/s pada skala yang sama? (kunci: 38,25 mm).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan poligon 4-bar; bukan mengulang aturan segitiga umum Buku 47.</p>
  <h4>Keterkaitan</h4><p>Prasyarat konstruksi poligon Bab 7B-7E. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Vektor v_B dari Persamaan v_B = v_A + v_B/A</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik b di poligon melalui perpotongan dua garis arah tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan titik b di poligon melalui perpotongan dua garis arah tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Menentukan besar |v_B| dan |v_B/A| secara grafis.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah v_B tegak lurus O4-B; arah v_B/A tegak lurus A-B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis melalui ujung a sejajar arah v_B/A, tarik garis melalui O_v sejajar arah v_B; titik potongnya adalah b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan th2 = 90 deg, panjang O_v-b memberi |v_B| = 0,765 m/s. Latihan: ke arah mana vektor v_B/A menunjuk pada poligon? (kunci: dari titik a menuju titik b).</p>
  <h4>Batas Cakupan</h4><p>Presisi grafis tipikal 1-2% dibanding hitungan analitik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode instant center Bab 5. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Kecepatan Sudut omega_3 dan omega_4 dari Poligon</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak besar dan arah putar coupler serta rocker langsung dari panah poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak besar dan arah putar coupler serta rocker langsung dari panah poligon.</p>
  <h4>Poin bahasan</h4><p>Menghitung omega_3 = |v_B/A| / b dan omega_4 = |v_B| / c.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda putar ditentukan dengan membayangkan panah v_B/A dipasang di titik B mengelilingi A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konversi kembali panjang garis milimeter ke m/s dengan skala s_v sebelum membagi panjang batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |v_B| = 0,765 m/s dan c = 0,15 m memberi omega_4 = 5,10 rad/s CCW. Latihan: bila arah panah v_B ke kiri bawah pada O4-B miring kuadran II, ke arah mana rocker berputar? (kunci: CCW).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada satu konfigurasi sudut.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang visual terhadap hasil analitik Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Velocity Image (Bayangan Segitiga Kecepatan Coupler)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kecepatan titik coupler P dengan menggambar segitiga sebangun a-b-p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kecepatan titik coupler P dengan menggambar segitiga sebangun a-b-p.</p>
  <h4>Poin bahasan</h4><p>Menghemat waktu konstruksi vektor ganda untuk titik di luar garis AB.</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga a-b-p pada poligon sebangun dan searah orientasi huruf dengan segitiga A-B-P pada gambar mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik dua busur proporsional dari titik a dan b untuk mendapatkan p; kecepatan absolut adalah garis O_v-p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika titik P berada tepat di tengah AB, maka p tepat di tengah ruas garis a-b pada poligon. Latihan: apakah rasio panjang ap/ab selalu sama dengan AP/AB? (kunci: ya, selalu sebangun).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik yang kaku menempel pada coupler yang sama.</p>
  <h4>Keterkaitan</h4><p>Teknik grafis klasik yang sangat cepat. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Silang Poligon terhadap Instant Center</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil |v_B| dan |omega_4| dari poligon melawan metode I_24 Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil |v_B| dan |omega_4| dari poligon melawan metode I_24 Bab 5.</p>
  <h4>Poin bahasan</h4><p>Menjamin bebas galat arah atau skala pada gambar manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih maksimum yang diterima antara grafis dan instant center ~2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selisih > 5%, periksa ulang arah tegak lurus garis O4-B dan AB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kedua metode pada kasus acuan wajib menghasilkan |v_B| sekitar 0,765 m/s. Latihan: sebutkan satu keunggulan poligon dibanding I_24 ketika I_24 sangat jauh keluar kertas (kunci: poligon tetap kompak di atas kertas).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju solusi kecepatan analitik Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Analisis Kecepatan Analitik Empat Batang</h2></summary>
<p><strong>Catatan:</strong> Menurunkan rumus tertutup omega_3 dan omega_4 langsung dari turunan persamaan loop Freudenstein.</p>
  <details>
  <summary><h3>A. Rumus Tertutup Kecepatan Sudut omega_3 dan omega_4</h3></summary>
  <p><strong>Catatan:</strong> Menghitung omega_3 dan omega_4 tepat tanpa konstruksi gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung omega_3 dan omega_4 tepat tanpa konstruksi gambar.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus Norton untuk kecepatan sudut coupler dan rocker.</p>
  <h4>Definisi &amp; notasi</h4><p>omega_3 = (a omega_2 / b) sin(th4 - th2) / sin(th3 - th4); omega_4 = (a omega_2 / c) sin(th2 - th3) / sin(th4 - th3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan th3 dan th4 sudah dihitung dari cabang yang sama (open atau crossed) di Bab 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan th2=90, th3=17,09, th4=105,35 deg dan omega_2=10 rad/s memberi omega_3 = -0,963 rad/s (CW) dan omega_4 = +5,100 rad/s (CCW). Latihan: berapa omega_3 jika omega_2 dibalik menjadi -10 rad/s? (kunci: +0,963 rad/s CCW).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk input theta_2.</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan percepatan Bab 9. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Komponen Vektor Kecepatan v_A, v_B, dan v_P</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi omega_2, omega_3, dan omega_4 ke komponen (v_x, v_y) absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi omega_2, omega_3, dan omega_4 ke komponen (v_x, v_y) absolut.</p>
  <h4>Poin bahasan</h4><p>Mendapatkan kecepatan linear titik-titik engsel dan titik coupler.</p>
  <h4>Definisi &amp; notasi</h4><p>v_A = a omega_2 (-sin th2 i + cos th2 j); v_B = c omega_4 (-sin th4 i + cos th4 j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v_P = v_A + p omega_3 (-sin(th3+alpha3) i + cos(th3+alpha3) j).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan, |v_A| = 0,800 m/s dan |v_B| = 0,765 m/s. Latihan: bila alpha_2 = 0 dan crank di th2 = 90 deg berputar CCW, ke arah mana vektor v_A menunjuk? (kunci: tepat ke kiri -X).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gaya dinamis.</p>
  <h4>Keterkaitan</h4><p>Siap diteruskan ke tabel komputasi Bab 17. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Posisi Nol Kecepatan Rocker (omega_4 = 0)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa omega_4 = 0 terjadi tepat saat sin(th2 - th3) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa omega_4 = 0 terjadi tepat saat sin(th2 - th3) = 0.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan syarat analitik dengan posisi ekstrem Bab 3C.</p>
  <h4>Definisi &amp; notasi</h4><p>th2 - th3 = 0 atau 180 derajat (crank dan coupler segaris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda omega_4 sebelum dan sesudah melewati titik mati; tandanya selalu berbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik balik ayunan rocker, kecepatan sesaat B tepat nol sehingga energi kinetik rocker nol. Latihan: apakah percepatan B juga nol saat omega_4 = 0? (kunci: tidak, justru mendekati puncak!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torsi kejut.</p>
  <h4>Keterkaitan</h4><p>Konfirmasi analitik dari Bab 3. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Posisi Singularitas Penyebut sin(th3 - th4) = 0</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembagian nol saat coupler dan rocker segaris (toggle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pembagian nol saat coupler dan rocker segaris (toggle).</p>
  <h4>Poin bahasan</h4><p>Memahami bahaya mekanis sudut transmisi gamma = 0 atau 180 derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut kedua rumus kecepatan adalah +-sin(th3 - th4) = +-sin(gamma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin kecil sin(gamma), semakin besar lonjakan omega_3 dan omega_4 serta risiko macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada gamma = 50,48 derajat, sin(gamma) = 0,771 (sangat stabil dan jauh dari nol). Latihan: berapa nilai sin(gamma) jika gamma turun ke 10 derajat? (kunci: 0,174, lonjakan hampir 6x).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi kinematik.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat Bab 3 dan Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Instant Center, Poligon, dan Analitik</h3></summary>
  <p><strong>Catatan:</strong> Panduan memilih metode tercepat dan paling akurat sesuai situasi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Panduan memilih metode tercepat dan paling akurat sesuai situasi kerja.</p>
  <h4>Poin bahasan</h4><p>Mengambil keputusan metodologi analisis yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Instant center (titik tunggal cepat); poligon (intuisi visual); analitik (360 derajat di komputer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan analitik untuk desain akhir dan poligon/IC untuk cek cepat di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa satu posisi wiper di bengkel cukup memakai instant center, sedangkan profil torsi mesin 360 derajat wajib memakai analitik. Latihan: metode mana yang paling kebal galat skala gambar? (kunci: metode analitik).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh topik kecepatan.</p>
  <h4>Keterkaitan</h4><p>Transisi ke percepatan Bab 9. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Analisis Percepatan Analitik Empat Batang</h2></summary>
<p><strong>Catatan:</strong> Menurunkan percepatan sudut alpha_3 dan alpha_4 dari turunan waktu kedua persamaan loop serta menyelesaikan sistem 2x2.</p>
  <details>
  <summary><h3>A. Menurunkan Sistem Linear 2x2 untuk alpha_3 dan alpha_4</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa percepatan sudut tetap linear setelah omega diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa percepatan sudut tetap linear setelah omega diketahui.</p>
  <h4>Poin bahasan</h4><p>Menyusun koefisien matriks A, B, C, D, E, F pada persamaan Norton.</p>
  <h4>Definisi &amp; notasi</h4><p>A alpha_3 + B alpha_4 = C_x dan D alpha_3 + E alpha_4 = F_y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua suku omega_2^2, omega_3^2, omega_4^2, dan alpha_2 masuk ke ruas kanan (diketahui).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persamaan percepatan tetap berbentuk linear 2x2 yang bisa diselesaikan langsung dengan aturan Cramer dari Buku 47 Bab 16E. Latihan: variabel mana yang sudah harus diketahui sebelum menghitung alpha_3 dan alpha_4? (kunci: th3, th4, w3, w4).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rantai 4-bar kaku.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 8. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Tertutup Norton (A sampai F) untuk Percepatan 4-Bar</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan ekspresi lengkap A = c sin th4, B = b sin th3, dan suku sentripetal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspresi lengkap A = c sin th4, B = b sin th3, dan suku sentripetal.</p>
  <h4>Poin bahasan</h4><p>Menghitung alpha_3 dan alpha_4 menggunakan rumus tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_3 = (C D - A F)/(A E - B D); alpha_4 = (C E - B F)/(A E - B D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh sudut dalam radian saat dievaluasi di komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat input berputar konstan (alpha_2 = 0), suku percepatan tangensial crank hilang namun suku -a omega_2^2 tetap ada. Latihan: apakah alpha_3 dan alpha_4 otomatis nol bila alpha_2 = 0? (kunci: tidak pernah, karena omega_2^2 memicu percepatan sentripetal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas poligon percepatan grafis (dibahas pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Inti komputasi percepatan 4-bar. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Percepatan Linear Titik A, B, dan Pusat Massa G</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi alpha_3 dan alpha_4 ke percepatan absolut (a_x, a_y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi alpha_3 dan alpha_4 ke percepatan absolut (a_x, a_y).</p>
  <h4>Poin bahasan</h4><p>Menyediakan data masukan wajib bagi analisis gaya inersia dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>a_A = -a w2^2 e_th2 + j_im a alpha2 e_th2; a_B = -c w4^2 e_th4 + j_im c alpha4 e_th4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a_G = a_A + a_G/A untuk pusat massa coupler G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan r = 0,08 m dan omega_2 = 10 rad/s (alpha_2 = 0), percepatan sentripetal pin A adalah 8,0 m/s^2 menuju O2. Latihan: jika omega_2 digandakan ke 20 rad/s, berapa percepatan pin A? (kunci: 32,0 m/s^2).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan gaya m*a dan torsi I*alpha.</p>
  <h4>Keterkaitan</h4><p>Masukan utama bagi buku dinamika gaya lanjut. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Silang alpha_3 dan alpha_4 dengan Beda Hingga omega</h3></summary>
  <p><strong>Catatan:</strong> Mengecek rumus analitik Bab 9B terhadap turunan numerik omega Bab 8A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek rumus analitik Bab 9B terhadap turunan numerik omega Bab 8A.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan risiko salah tanda pada suku sentripetal.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_num = (w(t + dt) - w(t - dt)) / (2 dt) dengan dt = 1e-5 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji minimal pada tiga sudut engkol acak (misal 45, 90, 210 derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila selisih relatif antara alpha_analitik dan alpha_num < 1e-4, kode percepatan lolos uji mutu. Latihan: mengapa dt terlalu kecil seperti 1e-12 s berbahaya pada komputer? (kunci: galat pembulatan floating-point).</p>
  <h4>Batas Cakupan</h4><p>Alat verifikasi numerik.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug diam pada simulasi. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Lonjakan Percepatan pada Sudut Transmisi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa gamma kecil tidak hanya menaikkan gaya, tetapi juga percepatan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa gamma kecil tidak hanya menaikkan gaya, tetapi juga percepatan puncak.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi kurva |alpha_4| terhadap sudut engkol 360 derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut alpha_3 dan alpha_4 memuat sin(th3 - th4) = sin(gamma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai puncak absolut |alpha_4| sebagai indikator getaran rangka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga gamma_min >= 50 derajat seperti pada kasus acuan menghasilkan kurva percepatan halus tanpa lonjakan tajam. Latihan: apa dampak langsung lonjakan percepatan rocker pada umur bantalan O4? (kunci: beban kejut tinggi mempercepat kelelahan bantalan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke poligon percepatan Bab 10. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Diagram Percepatan Grafis (Acceleration Polygon)</h2></summary>
<p><strong>Catatan:</strong> Mengonstruksi poligon percepatan dengan suku normal dan tangensial untuk memeriksa hasil analitik secara visual.</p>
  <details>
  <summary><h3>A. Aturan Kutub O_a dan Skala Poligon Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan ruang gambar percepatan terpisah dari poligon kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan ruang gambar percepatan terpisah dari poligon kecepatan.</p>
  <h4>Poin bahasan</h4><p>Memilih skala gambar s_a agar seluruh vektor muat rapi di kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pole O_a = percepatan nol; seluruh vektor absolut berawal dari O_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala s_a (m/s^2 per mm); hitung seluruh suku normal terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |a_A| = 8,0 m/s^2, skala 1 mm = 0,2 m/s^2 memberi panah sepanjang 40 mm. Latihan: berapa panjang garis untuk percepatan 14,0 m/s^2 pada skala sama? (kunci: 70 mm).</p>
  <h4>Batas Cakupan</h4><p>Bukan mengulang teori percepatan relatif Buku 47.</p>
  <h4>Keterkaitan</h4><p>Prasyarat konstruksi Subbab 10B-10E. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Suku Normal dan Tangensial pada a_B = a_A + a_B/A</h3></summary>
  <p><strong>Catatan:</strong> Menggambar garis a_n(B/A) menuju A dan a_n(B) menuju O4 sebelum menarik garis tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan titik b pada poligon percepatan empat batang.</p>
  <h4>Poin bahasan</h4><p>a_n(B/A) = w3^2 * b (menuju A); a_n(B) = w4^2 * c (menuju O4).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat segmen vektor: O_a -> a -> x_n -> b <- y_n <- O_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar vektor normal dari kedua titik pangkal, lalu tarik garis tegak lurusnya hingga berpotongan di b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus acuan w3 = -0,963 rad/s dan b = 0,22 m memberi a_n(B/A) = 0,204 m/s^2 menuju A. Latihan: hitung a_n(B) untuk w4 = 5,10 rad/s dan c = 0,15 m (kunci: 3,90 m/s^2 menuju O4).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mekanisme pin-slot Coriolis (Buku 49).</p>
  <h4>Keterkaitan</h4><p>Konfirmasi visual bagi Bab 9. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Mengekstrak alpha_3 dan alpha_4 dari Segmen Tangensial</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar dan tanda percepatan sudut dari panjang segmen tangensial poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar dan tanda percepatan sudut dari panjang segmen tangensial poligon.</p>
  <h4>Poin bahasan</h4><p>Menghitung alpha_3 = |a_t(B/A)| / b dan alpha_4 = |a_t(B)| / c.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda putar ditentukan dengan menempelkan panah tangensial pada titik B terhadap pusat putarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan yang dibagi panjang batang adalah komponen tangensial saja, bukan total |a_B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika a_t(B) = 6,0 m/s^2 searah CCW pada c = 0,15 m, maka alpha_4 = +40,0 rad/s^2 (CCW). Latihan: mengapa salah besar bila membagi |a_B| total dengan c? (kunci: mencampur suku normal w4^2 c ke dalam alpha).</p>
  <h4>Batas Cakupan</h4><p>Presisi grafis 1-3%.</p>
  <h4>Keterkaitan</h4><p>Alat cek cepat di ruang kuliah/bengkel. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Acceleration Image (Bayangan Segitiga Percepatan Coupler)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan percepatan titik coupler P dengan segitiga sebangun a-b-p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan percepatan titik coupler P dengan segitiga sebangun a-b-p.</p>
  <h4>Poin bahasan</h4><p>Menghemat waktu tanpa menghitung ulang suku normal-tangensial P terhadap A.</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga a-b-p sebangun dan searah huruf dengan segitiga A-B-P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi p proporsional sama seperti velocity image di Bab 7D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik tengah coupler G selalu menempati titik tengah garis a-b pada poligon percepatan. Latihan: apakah acceleration image juga sebangun untuk titik di luar garis AB? (kunci: ya, selama kaku pada link 3).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu benda kaku.</p>
  <h4>Keterkaitan</h4><p>Teknik grafis klasik yang hemat waktu. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Menghindari Galat Skala Poligon</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lima kesalahan umum gambar percepatan empat batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lima kesalahan umum gambar percepatan empat batang.</p>
  <h4>Poin bahasan</h4><p>Memastikan arah normal selalu menuju engsel pangkal.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek w3 dan w4 dulu; cek arah masuk a_n; cek urutan huruf a-b-p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mistar siku presisi dan skala besar minimal kertas A4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membalik arah panah a_n(B) menjauhi O4 langsung merusak seluruh hasil alpha_4. Latihan: apakah a_n(B/A) bergantung pada tanda positif/negatif w3? (kunci: tidak, karena w3 dikuadratkan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Transisi ke topik sintesis Bab 11-12. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Coupler Curves dan Atlas Hrones-Nelson</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan kekayaan lintasan titik pada batang coupler (garis lurus, huruf D, oval, simpul angka 8) untuk otomatisasi.</p>
  <details>
  <summary><h3>A. Anatomi Persamaan Kurva Coupler (Derajat Enam)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lintasan titik coupler berbentuk jauh lebih kaya daripada lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan posisi lokal (p, alpha_3) dengan bentuk lintasan.</p>
  <h4>Poin bahasan</h4><p>Kurva coupler mekanisme empat batang adalah kurva aljabar orde 6 (tricircular sextic).</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi jarak p dan sudut alpha_3 mengubah bentuk oval menjadi lintasan D atau lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot (x_P, y_P) dari Bab 6D selama theta_2 = 0 sampai 360 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik P pada engsel A melukis lingkaran murni, sedangkan P di tengah coupler melukis kurva lonjong halus. Latihan: berapa banyak titik potong maksimum sebuah garis lurus dengan kurva coupler 4-bar? (kunci: hingga 6 titik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian geometri aljabar orde 6.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan kurva Bab 11B-11E. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Garis Lurus Pendekatan: Watt, Chebyshev, dan Roberts</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tiga linkage klasik penghasil gerak hampir lurus tanpa rel geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal tiga linkage klasik penghasil gerak hampir lurus tanpa rel geser.</p>
  <h4>Poin bahasan</h4><p>Memilih mekanisme garis lurus bebas pelumasan rel untuk ruang terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Watt (simetris), Chebyshev (rasio 2:2,5:1), Roberts (segitiga sama kaki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan panjang katalog lalu verifikasi simpangan kelurusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme Chebyshev mendekati garis lurus horizontal pada sebagian siklus dengan biaya hanya 4 pin R. Latihan: keuntungan utama linkage garis lurus dibanding rel slider? (kunci: gesekan lebih rendah dan tahan debu).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme eksak Peaucellier 8-batang.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik industri. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Dwell Pendekatan dari Kurva Berjari-Jari Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan jeda diam singkat pada output 6-batang memakai busur lingkaran coupler curve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan jeda diam singkat pada output 6-batang memakai busur lingkaran coupler curve.</p>
  <h4>Poin bahasan</h4><p>Memahami ide dasar coupling dwell 6-bar tanpa memakai cam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika busur coupler curve mendekati lingkaran jari-jari R, dyad link tambahan akan diam sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur deviasi radial maksimum titik P terhadap pusat busur selama sudut dwell.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme penutup botol memakai dwell 6-bar untuk menahan botol selama pengisian. Latihan: kapan cam lebih baik daripada dwell linkage? (kunci: saat menuntut diam eksak 0,000 mm).</p>
  <h4>Batas Cakupan</h4><p>Detail sintesis 6-bar lanjutan di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan aplikasi 4-bar. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Cognates Roberts-Chebyshev: Tiga Empat Batang untuk Kurva Identik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fakta bahwa setiap coupler curve dapat dihasilkan oleh tiga mekanisme berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan fakta bahwa setiap coupler curve dapat dihasilkan oleh tiga mekanisme berbeda.</p>
  <h4>Poin bahasan</h4><p>Menghargai fleksibilitas tata letak ruang saat menghindari tabrakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Roberts-Chebyshev menjamin 3 linkage cognate memiliki lintasan P persis sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berguna ketika posisi tumpuan O2-O4 menabrak komponen mesin lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu 4-bar memiliki sudut transmisi buruk, periksa kedua cognate-nya untuk solusi yang lebih lapang. Latihan: berapa banyak mekanisme 4-bar berbeda yang berbagi satu coupler curve sama? (kunci: 3 mekanisme).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi grafis Cayley hanya diperkenalkan ringkas.</p>
  <h4>Keterkaitan</h4><p>Wawasan penting perancangan tata letak. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Pencarian Cepat Coupler Curve Menggunakan Atlas dan Skrip Sweep</h3></summary>
  <p><strong>Catatan:</strong> Mengganti pencarian manual di buku tebal Hrones-Nelson dengan sapuan parameter Python.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti pencarian manual di buku tebal Hrones-Nelson dengan sapuan parameter Python.</p>
  <h4>Poin bahasan</h4><p>Melakukan grid sweep atas (p, alpha_3) untuk menemukan lintasan sasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan metrik: panjang datar, tinggi kurva, dan kelengkungan sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas ruang kerja lalu saring kurva yang memuat segmen hampir lurus atau bentuk huruf D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyapu p dari 0,05 hingga 0,30 m dan alpha_3 tiap 30 deg menghasilkan puluhan kandidat lintasan dalam 1 detik. Latihan: mengapa equal aspect ratio wajib saat meninjau hasil plot? (kunci: agar bentuk lengkung tidak terdistorsi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi genetika lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori klasik dengan komputasi modern. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sintesis Grafis Dasar Empat Batang</h2></summary>
<p><strong>Catatan:</strong> Merancang panjang empat batang dari posisi sasaran yang diinginkan menggunakan konstruksi garis bagi tegak lurus.</p>
  <details>
  <summary><h3>A. Sintesis Dua Posisi Output (Motion Generation)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan engsel tetap O2 dan O4 dari dua posisi awal-akhir benda kerja P1-Q1 dan P2-Q2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pemindah pintu atau kap mesin secara grafis.</p>
  <h4>Poin bahasan</h4><p>Sumbu bagi tegak lurus (perpendicular bisector) dari segmen P1-P2 dan Q1-Q2.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik engsel tetap dapat dipilih di mana saja sepanjang garis bagi tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar posisi 1 dan 2, tarik garis bagi tegak lurus kedua titik acuan, lalu pilih O2 dan O4 yang rapi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme engsel bagasi mobil dapat dirancang cepat hanya dengan dua posisi buka dan tutup penuh. Latihan: apakah solusi sintesis dua posisi bersifat tunggal? (kunci: tidak, tak hingga pilihan di sepanjang garis bagi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi sudut transmisi otomatis.</p>
  <h4>Keterkaitan</h4><p>Pengenalan praktis sintesis mekanisme. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Sintesis Tiga Posisi Menggunakan Roto-Pole</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi unik engsel tetap O2 dan O4 dari tiga posisi benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi unik engsel tetap O2 dan O4 dari tiga posisi benda kerja.</p>
  <h4>Poin bahasan</h4><p>Menggunakan perpotongan dua garis bagi tegak lurus P1-P2 dan P2-P3.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pasang segmen menghasilkan tepat satu titik pusat lingkaran O2 dan satu O4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika O2 atau O4 jatuh terlalu jauh di luar rangka, geser lokasi titik P dan Q pada benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga posisi panduan baki konveyor menghasilkan satu desain 4-bar eksak yang menyentuh ketiga titik. Latihan: berapa titik posisi presisi maksimum yang selalu memberi engsel tetap tunggal pada satu titik P? (kunci: 3 posisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori Burmester empat-lima posisi.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Subbab 12A. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan Dyad Penggerak Motor (Driver Dyad)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan motor putar kontinu ke mekanisme dua posisi yang sudah dirancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah rocker-rocker hasil sintesis menjadi crank-rocker Grashof.</p>
  <h4>Poin bahasan</h4><p>Tambahkan engkol a dan penghubung b sehingga jarak posisi 1 ke 2 sama dengan 2 a.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang crank driver a = 0,5 * |B2 - B1| (setengah jarak lurus posisi ekstrem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih titik pusat motor O2 di perpanjangan garis B1-B2 agar bebas toggle buruk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila jarak ekstrem B1-B2 = 0,16 m, maka panjang engkol motor adalah 0,08 m. Latihan: uji apa yang wajib dilakukan setelah dyad terpasang? (kunci: uji Grashof dan sudut transmisi minimum).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan daya motor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur sintesis sampai siap digerakkan motor. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Spasi Chebyshev untuk Mengurangi Galat Struktural</h3></summary>
  <p><strong>Catatan:</strong> Memilih titik-titik presisi tidak seragam agar simpangan lintasan di antara titik terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih titik-titik presisi tidak seragam agar simpangan lintasan di antara titik terkecil.</p>
  <h4>Poin bahasan</h4><p>Menghitung posisi titik presisi Chebyshev untuk rentang [a, b].</p>
  <h4>Definisi &amp; notasi</h4><p>x_k = 0,5(a + b) - 0,5(b - a) cos((2k - 1) pi / (2 n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Spasi Chebyshev lebih rapat di ujung rentang dan lebih renggang di tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 3 titik pada rentang [0, 90] derajat diperoleh x_1 = 6,0 deg, x_2 = 45,0 deg, x_3 = 84,0 deg. Latihan: di mana letak titik presisi tengah x_2 untuk rentang simetris [0, 100]? (kunci: 50,0).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar titik presisi.</p>
  <h4>Keterkaitan</h4><p>Persiapan sintesis fungsi Subbab 12E. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Pengenalan Persamaan Freudenstein untuk Sintesis Tiga Titik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tiga rasio panjang (d/a, d/c, dan K3) dari tiga pasangan sudut (th2_i, th4_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tiga rasio panjang (d/a, d/c, dan K3) dari tiga pasangan sudut (th2_i, th4_i).</p>
  <h4>Poin bahasan</h4><p>Memahami cara aljabar menentukan panjang batang dari fungsi sudut target.</p>
  <h4>Definisi &amp; notasi</h4><p>K1 cos th4 - K2 cos th2 + K3 = cos(th2 - th4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun sistem linear 3x3 untuk tiga pasangan sudut presisi lalu selesaikan K1, K2, K3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah K1, K2, K3 ditemukan dan d ditetapkan, panjang a = d/K1 dan c = d/K2 langsung diperoleh. Latihan: berapa banyak titik presisi yang sesuai dengan 3 konstanta K1-K3? (kunci: 3 pasangan sudut).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi numerik kuadrat terkecil.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis dasar. Sumber: Norton (2020), ed. ke-6, Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mekanisme Empat Batang Khusus dan Aplikasi Industri</h2></summary>
<p><strong>Catatan:</strong> Memetakan ragam penerapan nyata empat batang di otomotif, manufaktur, dan alat sehari-hari.</p>
  <details>
  <summary><h3>A. Mekanisme Wiper Kaca dan Suspensi Double-Wishbone</h3></summary>
  <p><strong>Catatan:</strong> Analisis fungsi crank-rocker wiper serta double-rocker suspensi mobil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Analisis fungsi crank-rocker wiper serta double-rocker suspensi mobil.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan bagaimana rasio panjang batang mengendalikan sudut camber roda.</p>
  <h4>Definisi &amp; notasi</h4><p>Double-wishbone adalah 4-bar non-paralel untuk menjaga kontak ban saat membelok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa posisi instant center virtual suspensi (roll center).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme wiper kaca memakai crank-rocker Grashof dengan sudut ayun sekitar 110 derajat. Latihan: mengapa lengan atas suspensi biasanya lebih pendek daripada lengan bawah? (kunci: agar camber sedikit negatif saat roda terkompresi sehingga cengkeraman tikungan baik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika pegas-peredam kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ke otomotif nyata. Sumber: Norton (2020), ed. ke-6, Bab 2-3.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Klem Toggle dan Gunting Pengunci</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lonjakan keuntungan mekanis dekat posisi segaris (toggle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan lonjakan keuntungan mekanis dekat posisi segaris (toggle).</p>
  <h4>Poin bahasan</h4><p>Memahami cara kerja penguncian melewati garis tengah (over-center locking).</p>
  <h4>Definisi &amp; notasi</h4><p>Melewati 180 derajat sekitar 1-3 derajat mengunci klem terhadap gaya balik beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jarak pin terhadap stopper mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klem toggle bengkel mampu menahan gaya jepit ratusan newton hanya dari tekanan ibu jari. Latihan: apa yang terjadi jika klem tidak didorong melewati garis tengah? (kunci: klem akan memantul terbuka saat beban dipasang).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan pin engsel (Buku 38-40).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung efek toggle Bab 3. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pemindah Cepat Drag-Link (Double-Crank)</h3></summary>
  <p><strong>Catatan:</strong> Memakai dua poros sejajar dengan jarak pusat pendek untuk variasi kecepatan putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai dua poros sejajar dengan jarak pusat pendek untuk variasi kecepatan putar.</p>
  <h4>Poin bahasan</h4><p>Menilai profil rasio kecepatan sudut tidak seragam pada mesin cetak dan pemotong.</p>
  <h4>Definisi &amp; notasi</h4><p>S = ground; rasio omega_4/omega_2 berosilasi kuat tiap putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua link memiliki ruang sapuan bebas 360 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: drag-link mempercepat langkah kembali pisau pemotong tanpa memerlukan motor servo mahal. Latihan: syarat utama Grashof untuk drag-link? (kunci: link terpendek S harus menjadi ground).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas flywheel perata torsi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi inversi Bab 2C. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Pantograf untuk Penskalaan Gerak</h3></summary>
  <p><strong>Catatan:</strong> Memakai jajar genjang bersegmen untuk memperbesar atau memperkecil lintasan secara proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai jajar genjang bersegmen untuk memperbesar atau memperkecil lintasan secara proporsional.</p>
  <h4>Poin bahasan</h4><p>Menghitung faktor skala pantograf dari rasio panjang lengan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala pembesaran k = panjang total / panjang segmen penjiplak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan titik engsel tetap O, penjiplak P, dan pena Q selalu segaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pantograf mesin grafir rasio 1:4 membuat gerakan tangan 40 mm terukir menjadi 10 mm. Latihan: apakah pantograf mengubah bentuk geometri huruf? (kunci: tidak, selalu sebangun sempurna).</p>
  <h4>Batas Cakupan</h4><p>Pengantar geometri; bukan mesin CNC.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik paralelogram. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 1.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan Mekanisme Pengangkat Gunting (Scissor Lift Dasar)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal gerak vertikal murni dari pasangan paralelogram bersilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal gerak vertikal murni dari pasangan paralelogram bersilang.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan hubungan sudut batang terhadap tinggi angkat platform.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi H = L * sin(theta) per tingkat; semakin datar sudut, semakin besar beban aksial aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan beberapa tingkat berseri untuk langkah tinggi dalam ruang lipat kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sudut sangat landai 10 derajat, gaya dorong horizontal aktuator membengkak tajam (sin 10 = 0,174). Latihan: berapa tinggi satu tingkat L = 1,0 m pada sudut 30 derajat? (kunci: 0,50 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan tekuk kolom (Buku 41).</p>
  <h4>Keterkaitan</h4><p>Aplikasi umum di pabrik dan gudang. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Keausan Sendi, Celah, dan Toleransi pada 4-Bar</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi dampak toleransi manufaktur panjang batang dan kelonggaran pin terhadap sudut transmisi dan posisi ujung.</p>
  <details>
  <summary><h3>A. Sensitivitas Panjang Batang terhadap Sudut Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan gamma_min akibat toleransi panjang laser-cut atau CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan gamma_min akibat toleransi panjang laser-cut atau CNC.</p>
  <h4>Poin bahasan</h4><p>Memastikan desain tetap lolos Grashof dan >= 40 deg pada kondisi terburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kombinasi terburuk (S + t, L + t) vs (P - t, Q - t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan margin keamanan minimal 2-5 derajat pada gamma_min nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika S + L = 0,330 m dan P + Q = 0,332 m, toleransi +-1 mm pada tiap batang dapat mengubahnya menjadi non-Grashof dan macet! Latihan: berapa batas toleransi per batang agar selisih 0,004 m tidak pernah terlampaui? (kunci: < 0,001 m atau +-1 mm ketat; lebih aman < +-0,5 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis skenario terburuk (worst-case).</p>
  <h4>Keterkaitan</h4><p>Penting untuk DFM 4-bar. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Efek Backlash Pin terhadap Lompatan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya bunyi ketuk (impact) saat gaya pada sendi berbalik arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan munculnya bunyi ketuk (impact) saat gaya pada sendi berbalik arah.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi posisi sudut saat pin berpindah sisi kontak lubang bushing.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak celah radial c_r terjadi saat gaya reaksi melewati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bantalan gelinding ber-preload atau bushing presisi untuk aplikasi berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin longgar 0,1 mm pada kecepatan 1.000 rpm menimbulkan tumbukan berulang 16,7 kali per detik. Latihan: komponen apa yang efektif mengurangi backlash engsel? (kunci: bantalan bola/jarum presisi atau preload pegas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur L10 bantalan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kinematika ideal ke keandalan mesin. Sumber: Norton (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Desain Offset Bidang untuk Menghindari Tabrakan Batang</h3></summary>
  <p><strong>Catatan:</strong> Mengatur susunan lapisan batang (layer stacking) agar crank dan rocker bebas berputar 360 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur susunan lapisan batang (layer stacking) agar crank dan rocker bebas berputar 360 derajat.</p>
  <h4>Poin bahasan</h4><p>Mencegah benturan fisik antar batang yang berada pada satu bidang 2D.</p>
  <h4>Definisi &amp; notasi</h4><p>Susun ground di lapisan 1, crank di lapisan 2, coupler di lapisan 3, rocker di lapisan 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan momen lentur kecil akibat jarak offset sumbu terhadap lebar pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: crank-rocker Grashof hanya dapat berputar penuh jika coupler berada pada bidang sejajar di depan/belakang crank. Latihan: apa kerugian utama jarak offset antar bidang yang terlalu besar? (kunci: timbul momen puntir dan lentur tambahan pada pin).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan lentur pin.</p>
  <h4>Keterkaitan</h4><p>Keputusan tata letak mekanis praktis. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Pusat Massa Coupler Ringan untuk Beban Getaran Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengaruh massa dan posisi G coupler terhadap gaya goyang rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pengaruh massa dan posisi G coupler terhadap gaya goyang rangka.</p>
  <h4>Poin bahasan</h4><p>Mengoptimalkan geometri rangka batang (I-beam atau truss) dari sudut pandang kinematik.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya inersia berbanding lurus dengan massa dan percepatan a_G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pangkas massa di ujung jauh dari tumpuan engsel tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memangkas massa coupler sebesar 30% langsung memangkas gaya inersia sekitar 30% pada percepatan yang sama. Latihan: mengapa aluminium sering dipilih untuk coupler kecepatan tinggi? (kunci: rasio kekakuan terhadap berat yang baik).</p>
  <h4>Batas Cakupan</h4><p>Detail penyeimbangan gaya penuh berada di buku dinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bentuk fisik dengan percepatan. Sumber: Norton (2020), ed. ke-6, Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Manufaktur Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Checklist lima butir sebelum gambar kerja dikirim ke bengkel permesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Checklist lima butir sebelum gambar kerja dikirim ke bengkel permesinan.</p>
  <h4>Poin bahasan</h4><p>Menjamin prototipe bergerak mulus pada perakitan pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek Grashof terburuk; cek gamma >= 40 deg; cek layer offset; cek celah baut; cek stopper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji animasi CAD penuh 360 derajat sebelum memotong pelat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan stopper karet pada batas ayun mencegah kerusakan jika beban mendadak lepas. Latihan: sebutkan dua cek wajib selain Grashof sebelum produksi (kunci: sudut transmisi dan interferensi sapuan batang).</p>
  <h4>Batas Cakupan</h4><p>Menutup topik praktis manufaktur.</p>
  <h4>Keterkaitan</h4><p>Transisi ke studi lanjut Bab 15-18. Sumber: Norton (2020), ed. ke-6, Bab 2-3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar Mekanisme Enam Batang (Watt dan Stephenson)</h2></summary>
<p><strong>Catatan:</strong> Mengenal perluasan rantai empat batang menjadi enam batang untuk lintasan dan waktu diam (dwell) lebih kompleks.</p>
  <details>
  <summary><h3>A. Topologi Watt-I/II versus Stephenson-I/II/III</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara menempatkan dua link terner pada rantai enam batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan posisi relatif link terner terhadap ground.</p>
  <h4>Poin bahasan</h4><p>Watt: kedua link terner bertetangga langsung; Stephenson: kedua link terner dipisah link biner.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima inversi klasik berasal dari dua topologi induk Watt dan Stephenson.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dulu link terner (3 node) lalu cek apakah keduanya berbagi satu engsel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Watt-II sering dipakai sebagai gabungan seri dua 4-bar berurutan. Latihan: berapa total sendi pin ekuivalen pada kedua topologi 6-batang? (kunci: 7 sendi R).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme 8-batang.</p>
  <h4>Keterkaitan</h4><p>Perluasan alami dari 4-bar. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Bertahap Mekanisme Seri Watt-II</h3></summary>
  <p><strong>Catatan:</strong> Memecah 6-batang Watt-II menjadi dua loop 4-bar yang diselesaikan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah 6-batang Watt-II menjadi dua loop 4-bar yang diselesaikan berurutan.</p>
  <h4>Poin bahasan</h4><p>Menerapkan seluruh rumus Bab 6-9 dua kali berturut-turut.</p>
  <h4>Definisi &amp; notasi</h4><p>Output theta_4 dari loop pertama menjadi input theta_2' bagi loop kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sudut transmisi pada kedua loop secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila loop 1 memberi ayunan 65 derajat, loop 2 dapat melipatgandakannya atau membalik arahnya. Latihan: keuntungan utama menganalisis Watt-II dibanding Stephenson-III? (kunci: dapat diselesaikan berurutan tanpa matriks 4x4 simultan).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada topologi seri.</p>
  <h4>Keterkaitan</h4><p>Menghindari perhitungan rumit tak perlu. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Dwell Linkage Enam Batang Menggunakan Coupler Curve</h3></summary>
  <p><strong>Catatan:</strong> Mengulas konsep pemasangan dyad output pada titik busur lingkaran coupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas konsep pemasangan dyad output pada titik busur lingkaran coupler.</p>
  <h4>Poin bahasan</h4><p>Memahami mekanisme jeda diam mekanis tanpa cam.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat dwell: jarak P ke engsel ayun konstan selama rentang sudut kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi simpangan sudut output selama segmen dwell (biasanya < 1 derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin penempel label otomatis memanfaatkan dwell 6-bar untuk menahan kemasan. Latihan: apakah dwell 6-bar membutuhkan pegas penekan seperti cam force-closed? (kunci: tidak, seluruh sendinya form-closed).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi numerik dwell.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 11C. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung 15 Instant Center pada Watt-I</h3></summary>
  <p><strong>Catatan:</strong> Penerapan sistematis diagram lingkaran 6 titik tanpa melompati urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penerapan sistematis diagram lingkaran 6 titik tanpa melompati urutan.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan 8 pusat tersembunyi dari 7 pusat primer.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan tabel pelacakan pasangan (i, j) hingga semua 15 kotak terisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai pusat primer dulu, lalu cari pusat yang diapit dua segitiga lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pusat terhubung dengan ground (I_13, I_15, I_16) dicari paling dulu untuk kecepatan absolut. Latihan: berapa total instant center pada mekanisme 6-batang? (kunci: 15).</p>
  <h4>Batas Cakupan</h4><p>Menutup perluasan instant center.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 5E. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilihan: Empat Batang vs Enam Batang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan kompleksitas dua batang tambahan benar-benar sepadan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan kompleksitas dua batang tambahan benar-benar sepadan.</p>
  <h4>Poin bahasan</h4><p>Menjaga desain tetap sesederhana mungkin (parsimony).</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan 2 batang menambah 3 engsel, gesekan, celah backlash, dan biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih 6-bar hanya jika 4-bar tidak mampu memenuhi syarat dwell atau ayunan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sudut ayun > 120 derajat tidak tercapai oleh satu crank-rocker dengan gamma >= 40 deg, tambahkan 2 batang Watt-II. Latihan: risiko utama menambah jumlah sendi engsel? (kunci: akumulasi backlash dan kerugian gesek naik).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke komputasi Bab 16-17. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Implementasi Python dan Spreadsheet untuk 4-Bar</h2></summary>
<p><strong>Catatan:</strong> Membangun lembar kerja atau skrip simulasi 360 derajat penuh yang memvalidasi posisi, kecepatan, percepatan, dan sudut transmisi.</p>
  <details>
  <summary><h3>A. Struktur Skrip Python Simulasi Empat Batang 360 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsi modular solve_fourbar(d, a, b, c, th2, w2, alpha2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi modular solve_fourbar(d, a, b, c, th2, w2, alpha2).</p>
  <h4>Poin bahasan</h4><p>Mengeksekusi seluruh siklus 0-360 derajat dalam milidetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan fungsi: cek Grashof -> hitung K1-K5 -> th3/th4 -> w3/w4 -> alpha3/alpha4 -> gamma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan array numpy np.linspace(0, 2*np.pi, 361) untuk resolusi 1 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 361 titik sudut, seluruh profil posisi, kecepatan, dan percepatan terhitung lengkap sekaligus. Latihan: parameter apa yang wajib dicek sebelum mengambil sqrt(B^2 - 4AC)? (kunci: nilai diskriminan >= 0).</p>
  <h4>Batas Cakupan</h4><p>Sebatas skrip analitik ringan.</p>
  <h4>Keterkaitan</h4><p>Otomasi penuh Bab 6, 8, dan 9. Sumber: Norton (2020), ed. ke-6, Bab 4, 6, 7.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Loncatan Branch (Angle Wrapping) di Kurva</h3></summary>
  <p><strong>Catatan:</strong> Mencegah garis vertikal palsu pada grafik saat sudut melompati +-180 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah garis vertikal palsu pada grafik saat sudut melompati +-180 derajat.</p>
  <h4>Poin bahasan</h4><p>Menggunakan np.unwrap untuk menghasilkan kurva sudut kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>arctan2 mengembalikan nilai dalam rentang [-pi, pi].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan np.unwrap(theta_array) sebelum memplot atau menghitung turunan numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loncatan dari +179 deg ke -179 deg diubah menjadi +179 deg ke +181 deg agar grafik mulus. Latihan: apakah loncatan +-180 deg merusak perhitungan cos dan sin? (kunci: tidak, hanya merusak grafik dan beda hingga).</p>
  <h4>Batas Cakupan</h4><p>Teknik visualisasi numerik penting.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug plot klasik. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Mengotomatiskan Verifikasi Residu Loop Closure</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan assert error < 1e-9 pada setiap titik siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan assert error < 1e-9 pada setiap titik siklus.</p>
  <h4>Poin bahasan</h4><p>Memastikan seluruh titik pada simulasi benar-benar tertutup rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>err = np.hypot(a*cos(th2)+b*cos(th3)-c*cos(th4)-d, a*sin(th2)+b*sin(th3)-c*sin(th4)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan max(err) di akhir laporan perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai max(err) sekitar 1e-16 m menandakan ketelitian presisi ganda IEEE-754. Latihan: bila max(err) = 0,1 m, apa kesalahan utamanya? (kunci: cabang akar theta_3 dan theta_4 tidak sepasang).</p>
  <h4>Batas Cakupan</h4><p>Menjaga integritas numerik.</p>
  <h4>Keterkaitan</h4><p>Standar mutu simulasi rekayasa. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Mengekspor Tabel Ekstrem Kritis untuk Tim Analisis Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan angka puncak gamma_min, |w4|_max, |alpha4|_max, dan |a_G|_max.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan angka puncak gamma_min, |w4|_max, |alpha4|_max, dan |a_G|_max.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan data masukan langsung untuk perancangan poros dan bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Format tabel CSV atau ringkasan 5 baris parameter kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan sudut theta_2 terjadinya setiap nilai puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan puncak mencakup gamma_min = 50,48 deg pada theta_2 = 0 deg dan gamma_max = 125,15 deg pada 180 deg. Latihan: sudut mana yang biasanya menghasilkan puncak |alpha4|? (kunci: dekat posisi titik mati atau sudut transmisi minimum).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan FEA.</p>
  <h4>Keterkaitan</h4><p>Output siap pakai bagi insinyur struktur. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Animasi Sederhana dan Pemeriksaan Visual Gerak</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi secara visual tidak adanya pembalikan lengan atau perpindahan cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi secara visual tidak adanya pembalikan lengan atau perpindahan cabang.</p>
  <h4>Poin bahasan</h4><p>Menghasilkan plot multi-frame tiap 30 derajat dalam satu gambar (stroboskop).</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpuk 12 rangka batang dengan warna transparan bertahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci aspect ratio 1:1 dan beri batas sumbu seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gambar stroboskop 12 frame langsung memperlihatkan lintasan coupler P dan sapuan ayunan rocker. Latihan: mengapa tampilan stroboskop sering lebih jelas daripada video cepat? (kunci: seluruh posisi kritis dan ruang sapuan tampak serentak).</p>
  <h4>Batas Cakupan</h4><p>Menutup komputasi.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju studi kasus Bab 17-18. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Desain Mekanisme Wiper Presisi</h2></summary>
<p><strong>Catatan:</strong> Mengerjakan satu proyek lengkap empat batang dari spesifikasi sudut ayun hingga verifikasi numerik akhir.</p>
  <details>
  <summary><h3>A. Spesifikasi Target dan Pemilihan Panjang Awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sudut ayun target ~65 derajat, gamma_min >= 45 deg, dan putaran input 60 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan sudut ayun target ~65 derajat, gamma_min >= 45 deg, dan putaran input 60 rpm.</p>
  <h4>Poin bahasan</h4><p>Menyusun kandidat dimensi (d=0,25; a=0,08; b=0,22; c=0,15) m.</p>
  <h4>Definisi &amp; notasi</h4><p>n_in = 60 rpm (omega_2 = 6,283 rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa syarat perakitan dan Grashof sebelum perhitungan lebih lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S+L = 0,33 < P+Q = 0,37 (Grashof Kelas I crank-rocker!). Latihan: konversikan putaran input 60 rpm ke rad/s (kunci: 2*pi = 6,283 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Menyusun data kasus lengkap.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1-2. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Sudut Transmisi dan Sudut Ayun Total</h3></summary>
  <p><strong>Catatan:</strong> Menguji kualitas dorongan dan besar ayunan lengan wiper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kualitas dorongan dan besar ayunan lengan wiper.</p>
  <h4>Poin bahasan</h4><p>Mengonfirmasi nilai gamma_min = 50,48 deg, gamma_max = 125,15 deg, ayun = 64,51 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi terjauh dari 90 deg hanya 39,52 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan terhadap batas aman >= 40 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh siklus memiliki sudut transmisi efektif > 50 derajat sehingga aman dari macet. Latihan: berapa derajat kurangnya ayunan dari target 65 deg? (kunci: 0,49 derajat, dapat diterima).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kekakuan bilah karet wiper.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Audit Kecepatan pada Posisi Kritis theta_2 = 90 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung omega_3, omega_4, |v_A|, dan |v_B| memakai instant center dan analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung omega_3, omega_4, |v_A|, dan |v_B| memakai instant center dan analitik.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi kesesuaian dua metode independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ulang hasil theta_2 = 90 deg dari w2 = 10 ke w2 = 6,283 rad/s (faktor 0,6283).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan selalu berbanding lurus dengan omega_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada w2 = 6,283 rad/s diperoleh omega_3 = -0,605 rad/s, omega_4 = +3,204 rad/s, dan |v_B| = 0,481 m/s. Latihan: berapa |v_A| pada 60 rpm? (kunci: 0,08 * 6,283 = 0,503 m/s).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu sudut evaluasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan 8. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Torsi Output dan Pengecekan Keuntungan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perbandingan torsi ideal pada posisi kerja theta_2 = 90 deg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan torsi ideal pada posisi kerja theta_2 = 90 deg.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan hasil kinematika dengan estimasi daya motor wiper.</p>
  <h4>Definisi &amp; notasi</h4><p>MA = |w2 / w4| = 6,283 / 3,204 = 1,96.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan torsi input aktual harus dibagi efisiensi gesekan bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gesekan kaca menuntut torsi poros wiper 12 Nm, torsi motor ideal minimum 12 / 1,96 = 6,12 Nm. Latihan: jika efisiensi mekanis 85%, berapa torsi motor aktual yang dibutuhkan? (kunci: 7,20 Nm).</p>
  <h4>Batas Cakupan</h4><p>Estimasi kuasi-statik ideal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3E. Sumber: Norton (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Toleransi Perakitan dan Celah Offset</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh komponen tahan variasi pemotongan dan tidak saling bertabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh komponen tahan variasi pemotongan dan tidak saling bertabrakan.</p>
  <h4>Poin bahasan</h4><p>Menetapkan toleransi +-0,5 mm dan susunan 3 lapis batang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground lapis 1; crank &amp; rocker lapis 2; coupler lapis 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa margin S+L terhadap P+Q pada batas terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: margin 0,040 m (0,37 - 0,33) jauh melampaui potensi deviasi +-0,002 m dari 4 batang. Latihan: apakah status Grashof aman terhadap toleransi +-0,5 mm? (kunci: sangat aman).</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14. Sumber: Norton (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup dan Transisi Menuju Buku 49 (Slider-Crank)</h2></summary>
<p><strong>Catatan:</strong> Merangkum kompetensi utama empat batang dan instant center serta mengarahkan pembaca ke mekanisme torak di Buku 49.</p>
  <details>
  <summary><h3>A. Peta Kompetensi Lulusan Buku 48</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar periksa penguasaan Grashof, gamma, Kennedy, poligon, dan Freudenstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan daftar periksa penguasaan Grashof, gamma, Kennedy, poligon, dan Freudenstein.</p>
  <h4>Poin bahasan</h4><p>Menilai kesiapan berpindah ke mekanisme slider-crank.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima pilar: Grashof, sudut transmisi, Kennedy IC, poligon v/a, analitik loop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap pilar dapat dikerjakan dengan contoh numerik terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mampu memvalidasi hasil kecepatan dari dua metode berbeda (IC vs analitik) dalam selisih < 1%. Latihan: rumus cepat menghitung total instant center 6-batang? (kunci: 6*5/2 = 15).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman evaluasi mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup inti Buku 48. Sumber: Norton (2020), ed. ke-6, Bab 1-7.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Paling Umum dalam Analisis Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jebakan sudut tumpul gamma, cabang akar silang, dan pusat I_13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum jebakan sudut tumpul gamma, cabang akar silang, dan pusat I_13.</p>
  <h4>Poin bahasan</h4><p>Menghindarkan kesalahan mahal pada ujian maupun desain industri.</p>
  <h4>Definisi &amp; notasi</h4><p>gamma > 90 deg; campur open/crossed; I_13 dianggap nol percepatan; singularitas toggle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu nilai lancip mu = min(gamma, 180 - gamma).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencampur theta_3 dari cabang open dan theta_4 dari cabang crossed langsung merusak residu posisi. Latihan: mengapa I_13 tidak boleh dipakai mencari percepatan nol? (kunci: titik diam sesaat tetap memiliki percepatan).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pencegahan.</p>
  <h4>Keterkaitan</h4><p>Pelengkap Bab 18A. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 3-4.</p>
  </details>
  <details>
  <summary><h3>C. Dari R-R-R-R ke R-R-R-P: Limit Panjang L4 Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan konseptual antara rocker sangat panjang dan slider lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hubungan konseptual antara rocker sangat panjang dan slider lurus.</p>
  <h4>Poin bahasan</h4><p>Memahami slider-crank sebagai keluarga mekanisme yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat c -> tak hingga, busur lingkaran pin B berubah menjadi garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan loop tetap sama, hanya mengganti sudut konstan dengan jarak geser variabel d(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rocker sangat panjang pada ayunan kecil mendekati gerak lurus. Latihan: berapa jumlah sendi R dan P pada slider-crank standar? (kunci: 3 sendi R dan 1 sendi P).</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual murni.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 48 ke Buku 49. Sumber: Norton (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Apa yang Baru pada Buku 49 (Slider-Crank dan Inversi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan topik spesifik yang akan dikaji mendalam di buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan topik spesifik yang akan dikaji mendalam di buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Mencegah tumpang tindih materi antara Buku 48 dan Buku 49.</p>
  <h4>Definisi &amp; notasi</h4><p>Offset vs inline; rasio L/r; harmonik ke-2; mesin torak; kompresor; Whitworth quick-return.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buku 49 mengkhususkan diri pada semua variasi slider-crank.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: analisis kecepatan dan percepatan torak sebagai fungsi sudut engkol dikupas tuntas di Buku 49. Latihan: sebutkan dua contoh mesin industri berbasis slider-crank (kunci: mesin bakar torak dan kompresor piston).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Blueprint Buku 49.md. Sumber: Uicker, Pennock, &amp; Shigley (2016), ed. ke-5, Bab 2-4.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan Bacaan Lanjut Sintesis Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan buku teks utama bagi pembaca yang ingin mendalami sintesis lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi panduan buku teks utama bagi pembaca yang ingin mendalami sintesis lanjut.</p>
  <h4>Poin bahasan</h4><p>Mengarahkan pembelajaran mandiri ke literatur akademik terpercaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Norton (2020); Uicker, Pennock, &amp; Shigley (2016); Sandor &amp; Erdman (1984).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar literatur rujukan akademik terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk teori Burmester empat dan lima posisi lanjut, rujuk bab lanjut di Norton ed. ke-6 atau Sandor &amp; Erdman. Latihan: buku mana yang menjadi rujukan utama atlas coupler curve klasik? (kunci: Hrones &amp; Nelson, 1951).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh isi Buku 48.</p>
  <h4>Keterkaitan</h4><p>Daftar pustaka akhir Buku 48. Sumber: Norton (2020), ed. ke-6, Bab 3-7.</p>
  </details>
</details>
