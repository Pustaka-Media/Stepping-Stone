<h1>Radiasi: Hukum Stefan–Boltzmann dan Pertukaran Radiatif</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan pembahasan pada dasar fisika dan rekayasa perpindahan kalor radiasi termal: spektrum elektromagnetik, intensitas dan sudut ruang, radiasi benda hitam (Planck, Wien, Stefan-Boltzmann, fungsi pita), sifat permukaan nyata (emisivitas, absorptansi, reflektansi, transmitansi, hukum Kirchhoff), faktor pandang dan aljabarnya, jaringan radiasi ruang tertutup (2, 3, hingga N permukaan), pelindung radiasi dan permukaan reradiasi, radiasi gabungan konduksi-konveksi, galat radiasi termokopel, radiasi surya dan atmosfer, pengantar radiasi gas berpartisipasi (CO2 dan H2O), serta metode numerik matriks dan Monte Carlo. Di luar cakupan: mekanisme mendidih dan kondensasi (dibahas di Buku 40), perancangan detail penukar panas LMTD dan NTU-Effectiveness (dibahas di Buku 42), serta radiasi jarak dekat skala nanometer penuh.</p>

<details>
<summary><h2>Bab 1: Hakikat Radiasi Termal dan Spektrum Elektromagnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme perpindahan kalor radiasi sebagai gelombang elektromagnetik yang tidak memerlukan medium perantara serta memetakan pita spektrum termal.</p>

  <details>
  <summary><h3>A. Perbedaan mendasar radiasi terhadap konduksi dan konveksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa radiasi termal tetap berlangsung dalam ruang hampa sedangkan konduksi dan konveksi memerlukan medium materi (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Radiasi termal dipancarkan oleh semua materi pada temperatur di atas nol mutlak (0 K).</li>
    <li>Mekanisme pelepasan energi berasal dari perubahan konfigurasi elektron, rotasi, dan vibrasi atom.</li>
    <li>Perambatan terjadi dengan kecepatan cahaya c = 2,998e8 m/s di ruang hampa tanpa memerlukan gradien suhu medium.</li>
    <li>Konduksi dan konveksi berbanding lurus dengan delta T, sedangkan radiasi berbanding lurus dengan T^4.</li>
    <li>Peran dominan radiasi pada temperatur tinggi, ruang angkasa, dan permukaan bervakum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi radiasi merupakan satu-satunya mode perpindahan kalor yang tidak bergantung pada keberadaan molekul gas, cair, atau padat di antara dua permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>c = lambda * nu, dengan c_0 = 2,998e8 m/s (ruang hampa).</p>
  <ul>
    <li>Konversikan panjang gelombang ke meter (SI).</li>
    <li>Gunakan c_0 = 2,998e8 m/s untuk ruang hampa.</li>
    <li>Hitung frekuensi nu = c_0 / lambda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung frekuensi gelombang radiasi inframerah berpanjang gelombang lambda = 10 mikrometer di ruang hampa. Kunci jawaban: nu = c_0 / lambda = 2,998e8 / 10e-6 = 2,998e13 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media non-dispersif dan temperatur di atas 0 K.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan seluruh analisis emisi permukaan di Bab 2 sampai Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap udara diperlukan agar panas matahari dapat memanaskan bumi.</p>
  </details>

  <details>
  <summary><h3>B. Panjang gelombang, frekuensi, dan spektrum elektromagnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi rentang panjang gelombang radiasi termal (0,1 hingga 100 mikrometer) di dalam spektrum elektromagnetik penuh (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Radiasi termal mencakup sebagian ultraviolet (0,1 hingga 0,4 mikrometer), cahaya tampak (0,4 hingga 0,7 mikrometer), dan inframerah (0,7 hingga 100 mikrometer).</li>
    <li>Sinar gamma dan sinar X memiliki panjang gelombang jauh lebih pendek dan energi foton tinggi.</li>
    <li>Gelombang mikro dan radio memiliki panjang gelombang jauh lebih panjang dari pita termal.</li>
    <li>Energi satu foton dirumuskan e = h * nu = h * c / lambda.</li>
    <li>Implikasi praktis: benda bersuhu kamar memancarkan puncak energi pada pita inframerah, bukan cahaya tampak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh energi panas yang dipertukarkan dalam rekayasa mekanikal berada pada rentang panjang gelombang 0,1 sampai 100 mikrometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>e_foton = h * c / lambda, dengan h = 6,626e-34 J s.</p>
  <ul>
    <li>Tulis nilai panjang gelombang dalam mikrometer.</li>
    <li>Cocokkan posisi terhadap pita UV, tampak, atau inframerah.</li>
    <li>Hitung energi foton bila diminta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bandingkan energi foton cahaya biru (0,45 mikrometer) terhadap radiasi inframerah termal (9,0 mikrometer). Kunci jawaban: rasionya e_biru / e_IR = 9,0 / 0,45 = 20 kali lebih besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai batas 0,1 hingga 100 mikrometer adalah konvensi teknik untuk radiasi termal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari hukum distribusi Planck di Bab 3 dan fungsi pita di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi nanometer (10^-9 m) dengan mikrometer (10^-6 m).</p>
  </details>

  <details>
  <summary><h3>C. Radiasi permukaan vs radiasi volumetrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perlakuan radiasi sebagai fenomena permukaan pada padatan buram versus fenomena volumetrik pada gas dan padatan semitransparan (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada logam dan sebagian besar padatan buram, radiasi yang masuk diserap dalam ketebalan kurang dari 1 mikrometer.</li>
    <li>Cairan dan gas tertentu seperti air, kaca, CO2, dan uap air bersifat semitransparan atau berpartisipasi secara volumetrik.</li>
    <li>Untuk sebagian besar buku ini (Bab 1 hingga Bab 14), radiasi diperlakukan sebagai fenomena permukaan.</li>
    <li>Radiasi volumetrik pada gas pembakaran dan ruang bakar dibahas khusus pada Bab 16.</li>
    <li>Dampak pilihan model: permukaan buram mempermudah neraca energi menjadi sistem persamaan aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memodelkan padatan buram sebagai emitter dan absorber permukaan adalah penyederhanaan yang sangat akurat untuk perancangan termal industri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria buram (opaque): tau = 0 sehingga alpha + rho = 1.</p>
  <ul>
    <li>Identifikasi jenis medium (buram atau semitransparan).</li>
    <li>Jika buram, tetapkan tau = 0.</li>
    <li>Periksa apakah perlu analisis gas volumetrik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat baja tebal memiliki transmitansi tau = 0 dan reflektansi rho = 0,65. Berapa absorptansi pelat tersebut? Kunci jawaban: alpha = 1 - rho = 1 - 0,65 = 0,35.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi buram tidak berlaku untuk kaca jendela tipis atau gas pembakaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan konservasi energi permukaan pada Bab 6 dan jaringan radiasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan permukaan buram murni untuk pelat kaca bening yang meneruskan sinar matahari.</p>
  </details>

  <details>
  <summary><h3>D. Dualisme gelombang-partikel dan sifat arah radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan sifat gelombang elektromagnetik dengan deskripsi kuantum foton serta memperkenalkan ketergantungan arah dan panjang gelombang (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deskripsi gelombang menjelaskan pemantulan, pembiasan, dan interferensi lapisan tipis.</li>
    <li>Deskripsi foton (kuantum Planck) menjelaskan emisi termal dan efek fotolistrik.</li>
    <li>Radiasi riil memiliki dua ketergantungan utama: spektral (fungsi lambda) dan direksional (fungsi theta, phi).</li>
    <li>Notasi teknik: indeks lambda menandakan besaran spektral, tanda aksen tunggal menandakan per satuan sudut ruang atau luas.</li>
    <li>Pengelompokan radiasi menjadi total (terintegrasi semua lambda) dan hemisferis (terintegrasi semua arah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka konseptual foton dan sudut arah menyatukan fisika radiasi modern dengan tabel sifat permukaan yang dipakai insinyur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q'' = integral(0..inf) q''_lambda d(lambda).</p>
  <ul>
    <li>Tentukan apakah analisis memerlukan resolusi spektral atau total.</li>
    <li>Tentukan apakah permukaan dianggap difus (bebas arah) atau direksional.</li>
    <li>Pilih notasi simbol yang konsisten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa insinyur perlu membedakan besaran spektral E_lambda dari besaran total E? Kunci jawaban: Karena sifat permukaan nyata seperti kaca dan cat surya berubah drastis terhadap panjang gelombang lambda, sehingga E_lambda diperlukan untuk integrasi per pita.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skala makroskopik ketika jarak antarpermukaan jauh lebih besar dari lambda.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkenalkan notasi integral arah dan spektral yang langsung dipakai pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek difraksi bila celah mikro jauh lebih kecil daripada panjang gelombang inframerah.</p>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi radiasi dalam teknik mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan lima domain aplikasi utama perpindahan kalor radiasi dalam rekayasa mesin dan energi modern (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tungku industri, ketel uap (boiler), dan ruang bakar turbin gas.</li>
    <li>Kolektor surya termal dan sistem pendingin radiatif pasif.</li>
    <li>Pelindung radiasi kriogenik (MLI) pada tangki LNG dan satelit.</li>
    <li>Termografi inframerah untuk inspeksi perawatan prediktif mesin.</li>
    <li>Perancangan kenyamanan termal bangunan dan kaca emisi rendah (low-E).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum aplikasi radiasi merentang dari suhu kriogenik 77 K hingga suhu ruang bakar di atas 1800 K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio dominasi radiasi terhadap konveksi: q_rad / q_konv = h_r / h_c.</p>
  <ul>
    <li>Identifikasi temperatur kerja permukaan utama.</li>
    <li>Bandingkan nilai estimasi h_r terhadap h_c.</li>
    <li>Putuskan apakah radiasi boleh diabaikan atau wajib dihitung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada dinding ruangan bersuhu 300 K dengan h_r = 5,5 W/m^2 K dan h_c = 4,0 W/m^2 K, berapa persen kalor yang dilepas lewat radiasi? Kunci jawaban: 5,5 / (5,5 + 4,0) = 57,9 persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka h_r pada suhu kamar sekitar 5 sampai 6 W/m^2 K.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan konteks nyata bagi seluruh studi kasus perancangan di Bab 15 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap radiasi hanya penting pada suhu di atas 500 C padahal pada suhu kamar porsinya sering melebihi 50 persen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Intensitas Radiasi dan Fluks Radiatif Hemisferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun geometri sudut ruang (steradian), mendefinisikan intensitas radiasi direksional, serta menurunkan hubungan integral antara intensitas dan fluks hemisferis.</p>

  <details>
  <summary><h3>A. Konsep sudut ruang (solid angle) dan steradian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan sudut ruang diferensial d omega dalam koordinat bola serta menghitung luas proyeksi bola satuan (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sudut ruang d omega = dA_n / r^2 dengan satuan steradian (sr).</li>
    <li>Dalam koordinat bola: d omega = sin(theta) d(theta) d(phi).</li>
    <li>Sudut zenit theta diukur dari normal permukaan (0 sampai pi/2 untuk setengah bola atas).</li>
    <li>Sudut azimut phi mengelilingi normal permukaan (0 sampai 2 pi).</li>
    <li>Total sudut ruang satu belahan bola (hemisfer) adalah 2 pi sr, dan satu bola penuh adalah 4 pi sr.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut ruang memperluas konsep sudut datar radian ke geometri tiga dimensi untuk melacak arah pancaran foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d omega = sin(theta) d(theta) d(phi); integral(hemisfer) d omega = 2 pi sr.</p>
  <ul>
    <li>Tentukan vektor normal permukaan n.</li>
    <li>Proyeksikan luas elemen ke arah tegak lurus garis pandang.</li>
    <li>Bagi luas proyeksi dengan kuadrat jarak r^2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung sudut ruang yang dibentuk oleh sebuah detektor seluas A_n = 0,002 m^2 yang menghadap tegak lurus ke sumber pada jarak r = 0,5 m. Kunci jawaban: omega = A_n / r^2 = 0,002 / 0,25 = 0,008 sr.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan A_n / r^2 akurat bila dimensi linier detektor jauh lebih kecil daripada r.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa geometris wajib bagi definisi intensitas radiasi dan faktor pandang Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis batas atas integral theta untuk hemisfer sebagai pi padahal seharusnya pi/2.</p>
  </details>

  <details>
  <summary><h3>B. Definisi intensitas radiasi spektral I_{lambda,e}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan intensitas radiasi emisi spektral berdasarkan luas proyeksi pemancar dA cos(theta), sudut ruang d omega, dan pita panjang gelombang d lambda (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju energi emisi diferensial dq_e = I_{lambda,e} dA cos(theta) d omega d lambda.</li>
    <li>Satuan SI intensitas spektral adalah W / (m^2 sr mikrometer).</li>
    <li>Faktor cos(theta) muncul karena proyeksi luas permukaan yang tampak dari sudut zenit theta.</li>
    <li>Definisi serupa berlaku untuk radiasi datang (incident intensity) I_{lambda,i}.</li>
    <li>Mengapa intensitas paling fundamental: ia menggambarkan distribusi arah sekaligus spektrum sekaligus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas radiasi adalah besaran dasar radiometri yang menyimpan informasi paling lengkap tentang arah dan panjang gelombang energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_{lambda,e}(lambda, theta, phi) = dq_e / [ dA cos(theta) d omega d lambda ].</p>
  <ul>
    <li>Tentukan sudut zenit theta terhadap normal permukaan.</li>
    <li>Hitung luas proyeksi A cos(theta).</li>
    <li>Bagi daya radiasi dengan A cos(theta) dan omega.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika sebuah permukaan kecil dA = 1e-4 m^2 memancarkan daya 0,05 W ke sudut ruang 0,01 sr pada arah theta = 60 derajat (total, bukan spektral), hitung intensitas total I_e. Kunci jawaban: cos(60) = 0,5; I_e = 0,05 / (1e-4 * 0,5 * 0,01) = 1,0e5 W/(m^2 sr).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media transparan tanpa atenuasi sepanjang lintasan pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan emisi permukaan (subbab C) dengan hukum Lambert (subbab D).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor proyeksi cos(theta) saat menghitung intensitas dari daya terukur pada sudut miring.</p>
  </details>

  <details>
  <summary><h3>C. Daya emisi spektral E_lambda dan daya emisi total E</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan intensitas radiasi ke seluruh belahan bola (hemisfer) untuk memperoleh fluks daya emisi spektral E_lambda dan total E (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya emisi spektral hemisferis E_lambda memiliki satuan W / (m^2 mikrometer).</li>
    <li>Daya emisi total hemisferis E memiliki satuan W / m^2.</li>
    <li>Rumus umum: E_lambda = integral(0..2pi) integral(0..pi/2) I_{lambda,e} cos(theta) sin(theta) d(theta) d(phi).</li>
    <li>Daya emisi total: E = integral(0..inf) E_lambda d lambda.</li>
    <li>Jika emisi bebas arah (difus), integral geometri bernilai tepat pi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya emisi E adalah total fluks panas yang meninggalkan setiap meter persegi permukaan ke segala arah di belahan bola atas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_lambda = integral(phi=0..2pi) integral(theta=0..pi/2) I_{lambda,e} cos(theta) sin(theta) d(theta) d(phi).</p>
  <ul>
    <li>Periksa apakah I_e bergantung pada theta atau phi.</li>
    <li>Selesaikan integral sudut azimut phi terlebih dahulu.</li>
    <li>Integralkan cos(theta) sin(theta) terhadap theta dari 0 hingga pi/2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Evaluasi integral cos(theta) sin(theta) d(theta) dari 0 sampai pi/2 dan kalikan dengan 2 pi. Kunci jawaban: [0,5 sin^2(theta)]_0^{pi/2} = 0,5; dikali 2 pi menghasilkan tepat pi.</p>

  <h4>Batas Cakupan</h4>
  <p>Integral berlaku untuk emisi ke setengah ruang penuh tanpa halangan geometri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus dasar penghubung intensitas benda hitam I_b dan E_b = pi I_b di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor pengali integral hemisfer adalah 2 pi sr alih-alih pi karena lupa faktor cos(theta).</p>
  </details>

  <details>
  <summary><h3>D. Emitter difus dan hukum kosinus Lambert</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penyederhanaan emitter difus ketika intensitas tidak bergantung arah sehingga daya emisi bernilai E = pi I_e (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi emitter difus: I_e(theta, phi) konstan untuk seluruh arah hemisfer.</li>
    <li>Konsekuensi hukum kosinus Lambert: energi yang dipancarkan ke sudut theta sebanding dengan cos(theta).</li>
    <li>Hubungan langsung: E_lambda = pi * I_{lambda,e} dan E = pi * I_e.</li>
    <li>Benda hitam merupakan emitter difus ideal pada semua panjang gelombang.</li>
    <li>Permukaan kasar oksida dan cat matte mendekati perilaku difus, sedangkan logam poles menyimpang pada sudut miring.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi emitter difus memangkas integral lipat dua menjadi perkalian sederhana dengan konstanta pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E = pi * I_e (untuk emitter difus Lambertian).</p>
  <ul>
    <li>Verifikasi apakah permukaan dapat dianggap difus.</li>
    <li>Hitung E_lambda atau E total.</li>
    <li>Bagi nilai tersebut dengan pi (3,1416) untuk memperoleh I.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah tungku benda hitam memancarkan fluks total E_b = 5,67e4 W/m^2. Hitung intensitas total I_b pada arah normal dan pada sudut 45 derajat. Kunci jawaban: Karena difus, I_b = E_b / pi = 1,805e4 W/(m^2 sr) baik pada 0 maupun 45 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat untuk permukaan logam mengilap pada sudut zenit besar (theta mendekati 80 derajat).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh penurunan faktor pandang (Bab 8) dan jaringan radiasi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi daya emisi E dengan 2 pi alih-alih pi saat mencari intensitas emitter difus.</p>
  </details>

  <details>
  <summary><h3>E. Iradiasi G dan radiositas J</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan iradiasi G (fluks datang) dan radiositas J (total fluks keluar) sebagai dua variabel keadaan utama dalam analisis pertukaran radiatif (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Iradiasi G [W/m^2] adalah total laju radiasi yang mengenai satuan luas permukaan dari segala arah.</li>
    <li>Untuk radiasi datang difus: G = pi * I_i.</li>
    <li>Radiositas J [W/m^2] adalah jumlah radiasi yang dipancarkan dan dipantulkan meninggalkan satuan luas permukaan.</li>
    <li>Persamaan dasar permukaan buram: J = E + rho * G = epsilon E_b + (1 - alpha) G.</li>
    <li>Perbedaan bersih fluks radiatif yang meninggalkan permukaan: q''_net = J - G.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep G dan J merapikan pembukuan energi di mana setiap foton yang datang maupun yang pergi terhitung sekali tanpa tumpang tindih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J = E + rho * G ; q''_net = J - G.</p>
  <ul>
    <li>Hitung emisi murni E = epsilon E_b.</li>
    <li>Tambahkan bagian pantulan rho G untuk mendapatkan J.</li>
    <li>Hitung laju bersih q''_net = J - G.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Suatu permukaan buram memancarkan E = 400 W/m^2, menerima iradiasi G = 1000 W/m^2, dan memiliki reflektansi rho = 0,30. Hitung radiositas J dan fluks bersih q''_net. Kunci jawaban: J = 400 + 0,30*1000 = 700 W/m^2; q''_net = 700 - 1000 = -300 W/m^2 (menerima kalor bersih).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan J = E + rho G berlaku pada permukaan buram (tau = 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti pembentukan rangkaian resistor radiasi permukaan dan ruang pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan daya emisi E dengan radiositas J padahal J sudah mencakup bagian yang dipantulkan rho * G.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Radiasi Benda Hitam, Hukum Planck, dan Hukum Wien</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas permukaan ideal benda hitam sebagai standar maksimum emisi radiasi termal beserta distribusi spektral Planck dan hukum pergeseran puncak Wien.</p>

  <details>
  <summary><h3>A. Definisi fisik benda hitam dan rongga isotermal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan empat sifat ideal benda hitam serta mengapa lubang kecil pada rongga isotermal bertindak sebagai benda hitam laboratorium (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda hitam menyerap seluruh radiasi datang pada segala panjang gelombang dan segala arah (alpha = 1).</li>
    <li>Tidak ada permukaan lain pada temperatur yang sama dapat memancarkan lebih banyak energi daripada benda hitam.</li>
    <li>Benda hitam bersifat emitter difus (intensitas independen arah).</li>
    <li>Realisasi laboratorium: bukaan kecil pada rongga dinding dalam isotermal di mana sinar masuk terpantul berkali-kali hingga habis terserap.</li>
    <li>Pentingnya nama: benda hitam tidak selalu tampak hitam secara visual pada temperatur tinggi (misalnya filamen lampu pijar atau matahari).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Benda hitam adalah patokan teoritis sempurna tempat seluruh permukaan teknik nyata dibandingkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>alpha_b = 1 ; rho_b = 0 ; tau_b = 0 ; epsilon_b = 1.</p>
  <ul>
    <li>Periksa sifat penyerapan pada seluruh rentang panjang gelombang.</li>
    <li>Gunakan model rongga isotermal bila merancang sumber kalibrasi.</li>
    <li>Ingat bahwa emisi maksimum tetap ditentukan temperatur mutlak T.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa warna dinding luar sebuah tungku tidak menentukan apakah bukaan intipnya berlaku seperti benda hitam? Kunci jawaban: Perilaku benda hitam bukaan bergantung pada perbandingan kecil antara luas bukaan dan luas rongga dalam serta sifat isotermal rongga, bukan warna dinding luar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan rongga isotermal akurat bila rasio luas lubang terhadap luas permukaan dalam sangat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi langsung bagi definisi emisivitas epsilon pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira benda berwarna hitam pekat di cahaya tampak otomatis merupakan benda hitam ideal pada inframerah jauh.</p>
  </details>

  <details>
  <summary><h3>B. Distribusi spektral Planck untuk benda hitam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya emisi spektral benda hitam E_{lambda,b}(lambda, T) menggunakan hukum radiasi kuantum Planck (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Planck: E_{lambda,b}(lambda, T) = C_1 / [ lambda^5 * (exp(C_2 / (lambda * T)) - 1) ].</li>
    <li>Konstanta radiasi pertama C_1 = 2 pi h c_0^2 = 3,742e8 W mikrometer^4 / m^2.</li>
    <li>Konstanta radiasi kedua C_2 = h c_0 / k_B = 1,439e4 mikrometer K.</li>
    <li>Ciri kurva: kontinu, naik cepat dari nol, mencapai satu puncak maksimum, lalu meluruh perlahan di panjang gelombang panjang.</li>
    <li>Pada setiap lambda, menaikkan temperatur T selalu meningkatkan E_{lambda,b} sehingga kurva suhu tinggi selalu berada di atas kurva suhu rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Planck menggantikan hukum klasik Rayleigh-Jeans yang gagal di panjang gelombang pendek dan mengawali lahirnya fisika kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_{lambda,b} = C_1 / [ lambda^5 (exp(C_2 / (lambda T)) - 1) ].</p>
  <ul>
    <li>Konversikan temperatur ke Kelvin.</li>
    <li>Pastikan panjang gelombang dalam mikrometer.</li>
    <li>Hitung rasio C_2/(lambda*T), eksponensial, lalu substitusi ke persamaan Planck.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung daya emisi spektral benda hitam pada T = 1000 K dan lambda = 3,0 mikrometer. Kunci jawaban: C_2/(lambda*T) = 14390/3000 = 4,797; exp(4,797)-1 = 120,1; lambda^5 = 243; E_{lambda,b} = 3,742e8 / (243 * 120,1) = 1,28e4 W/(m^2 mikrometer).</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan satuan lambda dalam mikrometer dan T dalam Kelvin agar sesuai nilai C_1 dan C_2 di atas.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi kurva Planck di seluruh lambda menghasilkan hukum Stefan-Boltzmann di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan temperatur dalam derajat Celcius ke dalam argumen eksponensial Planck.</p>
  </details>

  <details>
  <summary><h3>C. Hukum pergeseran Wien dan panjang gelombang puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang gelombang puncak emisi maksimum lambda_max menggunakan hukum pergeseran Wien (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan: mencari akar dE_{lambda,b} / d lambda = 0 menghasilkan lambda_max * T = 2897,8 mikrometer K.</li>
    <li>Makin tinggi temperatur benda hitam, makin pendek panjang gelombang puncaknya (bergeser ke kiri).</li>
    <li>Contoh matahari (T ~ 5800 K): lambda_max sekitar 0,50 mikrometer (tengah pita cahaya tampak).</li>
    <li>Contoh tubuh manusia atau dinding kamar (T ~ 300 K): lambda_max sekitar 9,66 mikrometer (inframerah jauh).</li>
    <li>Aplikasi: memilih panjang gelombang sensitivitas kamera termal dan sensor pirometer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Wien secara cepat memperkirakan pita warna atau jenis detektor inframerah yang cocok untuk memantau benda pada suhu tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>lambda_max * T = 2897,8 mikrometer K.</p>
  <ul>
    <li>Konversikan temperatur benda ke Kelvin.</li>
    <li>Bagi 2897,8 dengan T.</li>
    <li>Cocokkan nilai lambda_max terhadap spektrum UV, tampak, atau inframerah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Filamen tungsten lampu pijar bekerja pada T = 2900 K. Di mana letak puncak emisinya? Kunci jawaban: lambda_max = 2897,8 / 2900 = 1,0 mikrometer (tepat di inframerah dekat, sehingga sebagian besar energinya menjadi panas bukan cahaya tampak).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai konstanta berlaku untuk emisi per satuan panjang gelombang E_{lambda,b}.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan awal sebelum menghitung porsi cahaya tampak dengan fungsi pita F_{0-lambda} di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap puncak emisi terjadi di tengah-tengah energi total (sebenarnya hanya 25 persen energi berada di bawah lambda_max).</p>
  </details>

  <details>
  <summary><h3>D. Pendekatan Wien dan Rayleigh-Jeans</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas validitas pendekatan Wien (lambda T kecil) dan pendekatan Rayleigh-Jeans (lambda T besar) terhadap rumus Planck eksak (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan Wien (exp(C_2/(lambda T)) jauh lebih besar dari 1): E_{lambda,b} mendekati C_1 lambda^-5 exp(-C_2/(lambda T)).</li>
    <li>Akurasi pendekatan Wien sangat tinggi pada pirometri optik cahaya tampak.</li>
    <li>Pendekatan Rayleigh-Jeans (lambda T sangat besar): E_{lambda,b} mendekati C_1 T / (C_2 lambda^4).</li>
    <li>Kegagalan Rayleigh-Jeans di panjang gelombang pendek dikenal sebagai bencana ultraviolet.</li>
    <li>Kapan memakai Planck penuh: pada komputasi modern selalu disarankan memakai persamaan Planck eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua pendekatan klasik memperlihatkan perilaku asimtotik kurva Planck pada ujung spektrum sangat pendek dan sangat panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wien: C_2/(lambda T) >> 1 ; Rayleigh-Jeans: C_2/(lambda T) << 1.</p>
  <ul>
    <li>Hitung bilangan tak berdimensi x = C_2 / (lambda T).</li>
    <li>Jika x > 5, pendekatan Wien cukup akurat (<1 persen galat).</li>
    <li>Untuk perhitungan standar rekayasa, tetap gunakan persamaan Planck.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Periksa nilai C_2/(lambda T) untuk lambda = 0,5 mikrometer dan T = 2000 K. Apakah pendekatan Wien akurat? Kunci jawaban: C_2/(lambda T) = 14390 / 1000 = 14,39 sehingga exp(14,39) jauh di atas 1; galat pendekatan Wien kurang dari 1e-6.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk rentang menengah (lambda T sekitar 2000 hingga 20.000 mikrometer K), wajib memakai Planck eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu memahami alasan fisik munculnya konstanta Planck pada pirometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Rayleigh-Jeans untuk menghitung emisi ultraviolet matahari.</p>
  </details>

  <details>
  <summary><h3>E. Porsi energi sebelum puncak dan suhu warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep suhu warna radiasi serta mengapa hanya 25 persen energi benda hitam terletak pada panjang gelombang lebih pendek dari lambda_max (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva Planck tidak simetris; ekor kanan (panjang gelombang panjang) jauh lebih landai daripada sisi kiri.</li>
    <li>Akibat ketidaksimetrian, fraksi energi F_{0 -> lambda_max} hanya sebesar 0,250 (25 persen).</li>
    <li>Sebanyak 75 persen energi berada pada lambda lebih panjang dari lambda_max.</li>
    <li>Perubahan warna benda yang dipanaskan: merah gelap (800 K), jingga (1200 K), kuning-putih (2000 K), putih-kebiruan (>6000 K).</li>
    <li>Aplikasi pada pencahayaan LED dan kalibrasi tungku baja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami bentuk asimetris kurva Planck mencegah kesalahan tafsir saat mengestimasi pita energi dominan suatu sumber panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F(0 -> lambda_max * T = 2897,8 mikrometer K) = 0,250.</p>
  <ul>
    <li>Hitung produk lambda_max * T = 2897,8 mikrometer K.</li>
    <li>Ingat fraksi kumulatifnya adalah 0,250.</li>
    <li>Gunakan tabel F_{0->lambda} bila mencari fraksi pada panjang gelombang selain lambda_max.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk matahari pada T = 5800 K (lambda_max = 0,50 mikrometer), berapa kira-kira persen energinya yang berada di bawah 0,50 mikrometer? Kunci jawaban: Tepat sekitar 25 persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai 25 persen berlaku universal untuk semua benda hitam.</p>

  <h4>Keterkaitan</h4>
  <p>Bertransisi langsung ke tabel fungsi radiasi pita F_{0->lambda} di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 50 persen energi benda hitam berada di kiri lambda_max.</p>
  </details>

  <details>
  <summary><h3>F. Latihan kurva spektral Planck dan pergeseran Wien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan emisi spektral dua sumber bersuhu berbeda (tungku 1200 K vs permukaan 300 K) untuk menguatkan intuisi desain filter optik dan kaca (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio lambda_max untuk T_1 = 1200 K terhadap T_2 = 300 K adalah 1:4.</li>
    <li>Rasio puncak intensitas spektral sebanding dengan T^5.</li>
    <li>Pemanfaatan beda spektrum pada rumah kaca: cahaya matahari masuk (lambda pendek), radiasi dalam terjebak (lambda panjang).</li>
    <li>Penerapan pada pelapisan kaca low-E bangunan tropis dan daerah dingin.</li>
    <li>Validasi angka puncak kurva menggunakan kalkulator numerik sederhana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan panjang gelombang emisi antara sumber suhu tinggi dan benda suhu kamar adalah prinsip kerja di balik efek rumah kaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_{lambda,b,max}(T_1) / E_{lambda,b,max}(T_2) = (T_1 / T_2)^5.</p>
  <ul>
    <li>Tentukan rasio temperatur mutlak T_1 / T_2.</li>
    <li>Hitung pergeseran lambda_max dengan rasio T_2 / T_1.</li>
    <li>Hitung rasio tinggi puncak memakai pangkat 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Berapa kali lebih tinggi puncak E_{lambda,b,max} pada T = 1200 K dibanding T = 300 K? Kunci jawaban: (1200 / 300)^5 = 4^5 = 1024 kali lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum T^5 berlaku untuk tinggi puncak spektral, sedangkan luas total di bawah kurva mengikuti T^4.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 3 sebelum menghitung energi terintegrasi di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tinggi puncak spektral naik sebagai T^4 (seharusnya T^5, karena lebar pita menyusut sebagai T^-1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Hukum Stefan–Boltzmann dan Fungsi Radiasi Pita</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan hukum Planck ke seluruh panjang gelombang untuk menurunkan hukum Stefan-Boltzmann dan memperkenalkan fungsi fraksi pita F_{0->lambda} untuk integrasi spektral praktis.</p>

  <details>
  <summary><h3>A. Penurunan dan makna hukum Stefan–Boltzmann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya emisi hemisferis total benda hitam E_b menggunakan hukum Stefan-Boltzmann dan memverifikasi peran pangkat empat temperatur mutlak (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi hukum Planck dari lambda = 0 hingga tak hingga menghasilkan E_b = sigma * T^4.</li>
    <li>Konstanta Stefan-Boltzmann sigma = 5,670e-8 W / (m^2 K^4).</li>
    <li>Sensitivitas tinggi terhadap suhu: kenaikan temperatur mutlak 2 kali lipat menaikkan emisi 16 kali lipat.</li>
    <li>Temperatur T wajib dinyatakan dalam skala mutlak Kelvin (K).</li>
    <li>Hubungan dengan intensitas benda hitam: I_b = E_b / pi = (sigma / pi) * T^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Stefan-Boltzmann adalah persamaan paling terkenal dalam perpindahan kalor radiasi yang mengubah integrasi spektral rumit menjadi rumus aljabar ringkas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_b = sigma * T^4 ; sigma = 5,670e-8 W/(m^2 K^4).</p>
  <ul>
    <li>Konversikan seluruh temperatur dari Celcius ke Kelvin (+273,15).</li>
    <li>Pangkatkan empat nilai T dalam Kelvin.</li>
    <li>Kalikan dengan konstanta sigma = 5,670e-8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung daya emisi total benda hitam pada T = 500 K dan pada T = 1000 K. Kunci jawaban: Pada 500 K: 5,67e-8 * 500^4 = 3544 W/m^2. Pada 1000 K: 5,67e-8 * 1000^4 = 56.700 W/m^2 (tepat 16 kali lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk benda hitam ideal yang memancarkan ke ruang hampa atau medium transparan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar semua persamaan pertukaran radiasi total mulai Bab 5 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan temperatur Celcius ke dalam rumus T^4 yang menyebabkan galat luar biasa besar.</p>
  </details>

  <details>
  <summary><h3>B. Konsep fungsi radiasi pita F_{0 -> lambda}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan fungsi fraksi radiasi pita F_{0->lambda}(lambda T) sebagai rasio daya emisi benda hitam dari 0 hingga lambda terhadap total E_b (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: F_{0->lambda} = [ integral(0..lambda) E_{lambda,b} d lambda ] / (sigma * T^4).</li>
    <li>Sifat penting: nilai F_{0->lambda} hanya bergantung pada produk lambda * T [mikrometer K].</li>
    <li>Nilai batas: F = 0 saat lambda T -> 0, dan F = 1 saat lambda T -> tak hingga.</li>
    <li>Energi pada pita terbatas [lambda_1, lambda_2]: F_{lambda_1 -> lambda_2} = F_{0->lambda_2} - F_{0->lambda_1}.</li>
    <li>Penggunaan tabel tunggal F(lambda T) untuk semua temperatur benda hitam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi fraksi pita mengubah integral numerik Planck menjadi pembacaan tabel satu dimensi yang cepat dan bebas galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F(lambda_1 -> lambda_2) = F(0 -> lambda_2 T) - F(0 -> lambda_1 T).</p>
  <ul>
    <li>Hitung produk lambda_1 * T dan lambda_2 * T dalam mikrometer K.</li>
    <li>Baca nilai F_1 dan F_2 dari tabel fungsi pita.</li>
    <li>Kurangkan F_2 - F_1 untuk memperoleh fraksi pita.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika F(0 -> 2000 mikrometer K) = 0,0667 dan F(0 -> 4000 mikrometer K) = 0,4809, berapa fraksi energi benda hitam di antara kedua nilai tersebut? Kunci jawaban: 0,4809 - 0,0667 = 0,4142 (41,42 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel standar F(lambda T) tersedia di lampiran Bergman et al. (2018) dan Cengel & Ghajar (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menghitung emisivitas dan absorptansi total permukaan selektif di Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan lambda_2 - lambda_1 dulu baru membaca tabel alih-alih membaca F masing-masing batas lalu mengurangkannya.</p>
  </details>

  <details>
  <summary><h3>C. Titik acuan penting tabel F_{0 -> lambda}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghafal titik jangkar kunci tabel F_{0->lambda} untuk pemeriksaan cepat perhitungan spektral tanpa selalu membuka buku teks (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>lambda T = 1000 mikrometer K -> F sekitar 0,0003 (energi dapat diabaikan).</li>
    <li>lambda T = 2000 mikrometer K -> F = 0,0667 (sekitar 6,7 persen).</li>
    <li>lambda T = 2898 mikrometer K -> F = 0,2501 (puncak Wien).</li>
    <li>lambda T = 4107 mikrometer K -> F = 0,5000 (median energi).</li>
    <li>lambda T = 10.000 mikrometer K -> F = 0,9142 (lebih dari 91 persen energi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima titik jangkar sederhana memungkinkan verifikasi kewajaran hasil integral spektral dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Median energi: lambda_med * T = 4107 mikrometer K -> F = 0,50.</p>
  <ul>
    <li>Hitung lambda * T.</li>
    <li>Bandingkan dengan titik jangkar 2000, 2898, 4107, dan 10.000 mikrometer K.</li>
    <li>Taksir orde besaran fraksi sebelum interpolasi presisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah kaca memotong radiasi di atas 2,5 mikrometer. Untuk sumber T = 800 K, apakah sebagian besar energinya lolos? Kunci jawaban: lambda T = 2,5 * 800 = 2000 mikrometer K -> F hanya 0,0667 (6,7 persen), sehingga 93,3 persen energi terblokir.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan interpolasi linier pada tabel penuh jika membutuhkan presisi 3 sampai 4 angka desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat evaluasi desain filter optik dan pelapisan selektif surya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar titik median (4107 mikrometer K) dengan titik puncak Wien (2898 mikrometer K).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung fraksi cahaya tampak dan inframerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persentase daya emisi yang jatuh ke pita ultraviolet, cahaya tampak, dan inframerah untuk sumber bersuhu tinggi seperti matahari dan filamen (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita tampak didefinisikan dari lambda_1 = 0,4 mikrometer hingga lambda_2 = 0,7 mikrometer.</li>
    <li>Untuk matahari (T = 5800 K): lambda_1 T = 2320, lambda_2 T = 4060 mikrometer K.</li>
    <li>Hasil untuk matahari: sekitar 37 persen cahaya tampak, 12 persen UV, dan 51 persen inframerah.</li>
    <li>Untuk lampu pijar (T = 2800 K): lambda_1 T = 1120, lambda_2 T = 1960 mikrometer K.</li>
    <li>Porsi cahaya tampak lampu pijar hanya sekitar 6 persen; sisanya dipancarkan sebagai panas inframerah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis fraksi pita menjelaskan secara kuantitatif mengapa lampu pijar klasik sangat tidak efisien dibanding LED modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_tampak = F(0,7 * T) - F(0,4 * T).</p>
  <ul>
    <li>Tetapkan batas pita tampak (0,4 dan 0,7 mikrometer).</li>
    <li>Kalikan kedua batas dengan T sumber (K).</li>
    <li>Kurangkan F(lambda_2 T) dengan F(lambda_1 T).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung estimasi kasar fraksi cahaya tampak lampu pijar 2800 K memakai titik jangkar F(1000)=0,0003 dan F(2000)=0,0667. Kunci jawaban: f_tampak mendekati F(1960) - F(1120) sekitar 0,060 - 0,001 = 0,059 (sekitar 6 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pita tampak kadang ditulis 0,38 sampai 0,76 mikrometer tergantung standar optik.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan analisis kolektor surya termal di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai temperatur 25 C pada kalkulasi cahaya tampak (nilainya mendekati nol mutlak).</p>
  </details>

  <details>
  <summary><h3>E. Contoh perhitungan fluks energi pada pita tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya emisi absolut [W/m^2] yang jatuh pada pita panjang gelombang tertentu dengan mengalikan fraksi pita terhadap E_b = sigma T^4 (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pertama: hitung daya emisi total benda hitam E_b = sigma * T^4.</li>
    <li>Langkah kedua: hitung fraksi energi pita f = F(lambda_2 T) - F(lambda_1 T).</li>
    <li>Langkah ketiga: daya pita q''_pita = f * E_b.</li>
    <li>Penerapan pada detektor inframerah jendela atmosfer (8 sampai 14 mikrometer).</li>
    <li>Pemeriksaan kewajaran: nilai q''_pita selalu lebih kecil daripada E_b.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian langsung f * sigma T^4 memberikan nilai daya radiasi nyata yang mengenai suatu sensor atau panel surya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E(lambda_1 -> lambda_2) = [ F(lambda_2 T) - F(lambda_1 T) ] * sigma * T^4.</p>
  <ul>
    <li>Hitung E_b = sigma * T^4 [W/m^2].</li>
    <li>Cari fraksi f = F_2 - F_1.</li>
    <li>Kalikan f dengan E_b.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Benda hitam pada T = 1000 K memancarkan total 56.700 W/m^2. Jika pita 2 hingga 4 mikrometer memiliki fraksi 0,4142, berapa fluks pada pita tersebut? Kunci jawaban: 0,4142 * 56.700 = 23.485 W/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk benda hitam atau permukaan nyata bila dikalikan emisivitas pita yang konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola hitung standar bagi sifat permukaan pita-per-pita di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan fraksi tak berdimensi f dengan E_b sehingga satuan jawaban salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Emisi Permukaan Nyata dan Emisivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninggalkan idealisasi benda hitam dengan mendefinisikan emisivitas spektral, direksional, dan hemisferis total untuk memodelkan permukaan logam, oksida, dan pelapis teknik nyata.</p>

  <details>
  <summary><h3>A. Definisi emisivitas spektral direksional dan hemisferis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan emisivitas spektral direksional epsilon_{lambda,theta} dari emisivitas spektral hemisferis epsilon_lambda serta emisivitas total epsilon (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio: epsilon adalah perbandingan daya emisi permukaan nyata terhadap benda hitam pada temperatur yang sama.</li>
    <li>Rentang nilai fisik: 0 <= epsilon <= 1.</li>
    <li>Emisivitas spektral hemisferis epsilon_lambda(lambda, T) = E_lambda(lambda, T) / E_{lambda,b}(lambda, T).</li>
    <li>Emisivitas total hemisferis epsilon(T) = E(T) / E_b(T).</li>
    <li>Integrasi: epsilon(T) = integral(0..inf) epsilon_lambda E_{lambda,b} d lambda / (sigma T^4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas mengukur seberapa efisien sebuah permukaan nyata memancarkan panas dibandingkan batas atas absolut benda hitam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>epsilon(T) = E(T) / E_b(T) = integral(0..inf) epsilon_lambda E_{lambda,b} d lambda / (sigma T^4).</p>
  <ul>
    <li>Identifikasi jenis data tabel (total hemisferis atau normal).</li>
    <li>Hitung E_b = sigma T^4 pada suhu permukaan.</li>
    <li>Hitung E = epsilon * E_b.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat teroksidasi pada T = 800 K memancarkan fluks total E = 18.600 W/m^2. Hitung emisivitas totalnya. Kunci jawaban: E_b = 5,67e-8 * 800^4 = 23.224 W/m^2; epsilon = 18.600 / 23.224 = 0,80.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai emisivitas bergantung pada jenis material, kekasaran, lapisan oksida, dan temperatur permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat dasar bahan dengan persamaan aliran panas praktis di Bab 7 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai emisivitas arah normal (epsilon_n) langsung sebagai emisivitas hemisferis untuk logam mengilap tanpa koreksi.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung emisivitas total dari data spektral bertingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung emisivitas total hemisferis epsilon(T) dari kurva epsilon_lambda yang didekati secara bertingkat (piecewise constant) menggunakan fungsi pita F_{0->lambda} (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian spektrum menjadi beberapa pita dengan epsilon_lambda konstan pada tiap pita.</li>
    <li>Rumus jumlah diskret: epsilon(T) = sum_i epsilon_i * [ F(lambda_{i+1} T) - F(lambda_i T) ].</li>
    <li>Sifat suhu: meskipun kurva epsilon_lambda tetap terhadap suhu, epsilon(T) berubah saat T bergeser karena pergeseran kurva Planck.</li>
    <li>Contoh permukaan selektif penyerap surya yang mempunyai epsilon tinggi di lambda pendek dan rendah di lambda panjang.</li>
    <li>Pemeriksaan jumlah fraksi pita: total seluruh delta F harus sama dengan 1,000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan pita bertingkat memungkinkan insinyur memodelkan permukaan berlapis khusus hanya memakai aritmetika dasar dan tabel F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>epsilon(T) = sum [ epsilon_i * (F_{i+1} - F_i) ].</p>
  <ul>
    <li>Daftar batas panjang gelombang pita dan nilai epsilon_i.</li>
    <li>Hitung nilai F pada setiap batas menggunakan T permukaan.</li>
    <li>Jumlahkan hasil kali epsilon_i * delta F_i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Suatu permukaan memiliki epsilon_lambda = 0,80 untuk lambda di bawah 2 mikrometer dan epsilon_lambda = 0,20 untuk lambda di atas 2 mikrometer. Pada T = 1000 K, jika F(2000 mikrometer K) = 0,0667, hitung epsilon(T). Kunci jawaban: 0,80*(0,0667) + 0,20*(1 - 0,0667) = 0,0534 + 0,1867 = 0,240.</p>

  <h4>Batas Cakupan</h4>
  <p>Akurasi bergantung pada seberapa rapat pembagian pita pada area puncak kurva Planck.</p>

  <h4>Keterkaitan</h4>
  <p>Metode yang sama dipakai menghitung absorptansi total alpha di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan epsilon_lambda dengan panjang gelombang alih-alih dengan selisih fraksi fungsi pita F.</p>
  </details>

  <details>
  <summary><h3>C. Perilaku direksional logam vs non-logam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan distribusi arah emisivitas epsilon_theta antara permukaan logam konduktor listrik dan non-logam dielektrik (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-logam (cat, keramik, kayu, plastik): emisivitas tinggi (0,8 hingga 0,95) dan relatif konstan hingga theta = 60 derajat lalu turun cepat menuju 0 di 90 derajat.</li>
    <li>Logam poles (aluminium, tembaga, perak): emisivitas rendah (0,02 hingga 0,15) pada arah normal dan melonjak naik di sudut miring 60 sampai 80 derajat.</li>
    <li>Rasio emisivitas hemisferis terhadap normal: non-logam epsilon/epsilon_n sekitar 0,96; logam poles epsilon/epsilon_n sekitar 1,15 sampai 1,30.</li>
    <li>Implikasi termografi inframerah: pembacaan kamera miring pada logam dipoles rawan galat besar.</li>
    <li>Pengaruh kekasaran: mengasarkan permukaan logam cenderung meningkatkan emisivitasnya dan membuatnya lebih difus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan fisika refleksi Fresnel membedakan kurva arah emisi antara konduktor listrik dan isolator dielektrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Non-logam: epsilon / epsilon_n ~ 0,96 ; Logam poles: epsilon / epsilon_n ~ 1,2.</p>
  <ul>
    <li>Klasifikasikan material sebagai logam bersih atau dielektrik/teroksidasi.</li>
    <li>Periksa sudut pandang kamera atau sensor terhadap normal.</li>
    <li>Gunakan nilai hemisferis dalam perhitungan perpindahan kalor ruang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa insinyur sering menempelkan selotip hitam matte sebelum mengukur suhu pipa aluminium mengilap memakai kamera inframerah? Kunci jawaban: Karena aluminium mengilap beremisivitas sangat rendah (~0,05) sehingga lebih banyak memantulkan radiasi ruangan; selotip hitam memberikan epsilon stabil ~0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai rasio merupakan kisaran tipikal untuk permukaan bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari asumsi permukaan difus dan peringatan pengukuran eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh warna permukaan tampak terang memiliki emisivitas rendah pada pita inframerah (cat putih memiliki epsilon inframerah ~0,90).</p>
  </details>

  <details>
  <summary><h3>D. Tabel nilai emisivitas material teknik umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kisaran nilai emisivitas total yang representatif untuk material konstruksi, pelapis termal, dan logam teroksidasi pada suhu kerja rekayasa (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aluminium foil mengilap: 0,03 hingga 0,05; aluminium teranodisasi: 0,77 hingga 0,85.</li>
    <li>Baja tahan karat dipoles: 0,10 hingga 0,18; baja teroksidasi berat: 0,75 hingga 0,85.</li>
    <li>Cat hitam matte maupun cat putih enamel pada suhu kamar: 0,85 hingga 0,95.</li>
    <li>Beton, bata merah, dan kaca jendela (inframerah): 0,85 hingga 0,95.</li>
    <li>Ketidakpastian: variasi oksidasi dan kotoran dapat mengubah epsilon logam sampai lebih dari 100 persen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu perubahan kecil berupa lapisan oksida atau debu tipis di atas logam mengilap dapat melipatgandakan laju kehilangan panas radiasinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E = epsilon * sigma * T^4 (gunakan epsilon hemisferis pada temperatur T).</p>
  <ul>
    <li>Periksa kondisi fisik permukaan (baru/poles vs teroksidasi/tercat).</li>
    <li>Pastikan temperatur tabel berdekatan dengan temperatur kerja.</li>
    <li>Lakukan analisis sensitivitas bila permukaan rawan menua atau berkerak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah pipa tembaga pada T = 400 K mengalami oksidasi sehingga epsilon naik dari 0,05 menjadi 0,60. Berapa kali lipat daya emisi radiasinya? Kunci jawaban: 0,60 / 0,05 = 12 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Data kisaran bersifat indikatif; untuk desain kritis gunakan pengukuran emisivitas aktual sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada perhitungan pelindung radiasi Bab 11 dan oven industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai epsilon untuk baja teroksidasi pada perhitungan pipa baja tahan karat baru yang mengilap.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh lapisan tipis, oksidasi, dan kekasaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pembentukan kerak oksida, alur mesin (roughness), dan rongga mikro menaikkan emisivitas efektif permukaan teknik (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur atau rongga mikro menciptakan efek perangkap radiasi (cavity effect) mirip benda hitam mini.</li>
    <li>Pantulan berulang di dalam celah menurunkan reflektansi efektif sehingga menaikkan epsilon efektif.</li>
    <li>Pelapisan oksida tipis beberapa mikrometer pada logam mengubah sifat optik dari konduktor menjadi semikonduktor/oksida.</li>
    <li>Aplikasi positif: permukaan radiator ruang angkasa diberi cat khusus atau alur mikro agar epsilon maksimum.</li>
    <li>Aplikasi negatif: pelindung radiasi kriogenik harus dijaga tetap bersih dan bebas embun atau oksidasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekayasa topografi permukaan memungkinkan pengendalian rasio emisivitas tanpa mengubah struktur logam dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efek rongga: epsilon_eff > epsilon_datar.</p>
  <ul>
    <li>Amati rasio kedalaman terhadap lebar fitur kekasaran.</li>
    <li>Identifikasi risiko oksidasi selama masa pakai alat.</li>
    <li>Rencanakan pembersihan atau pelapisan pelindung sesuai fungsi termal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika sebuah permukaan memiliki alur V-groove sempit, apakah emisivitas efektifnya naik atau turun dibanding permukaan datar dari bahan yang sama? Kunci jawaban: Naik, karena sebagian radiasi yang dipancarkan dinding alur mengenai dinding sebelahnya sehingga memperbesar peluang penyerapan dan emisi efektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek rongga efektif ketika kedalaman alur sebanding atau lebih besar dari lebarnya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep benda hitam rongga di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penghalusan mekanis meningkatkan emisivitas logam (sebenarnya menurunkannya).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penyerapan, Pemantulan, dan Transmisi pada Permukaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengurai interaksi radiasi datang (iradiasi G) dengan permukaan material menjadi tiga bagian: absorpsi, refleksi, dan transmisi beserta peran sifat spektral.</p>

  <details>
  <summary><h3>A. Neraca energi iradiasi: alpha, rho, dan tau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hukum konservasi energi pada radiasi datang G yang mengenai permukaan semitransparan maupun buram (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>G = G_abs + G_ref + G_tr.</li>
    <li>Definisi sifat hemisferis total: alpha = G_abs/G, rho = G_ref/G, tau = G_tr/G.</li>
    <li>Hukum konservasi energi: alpha + rho + tau = 1.</li>
    <li>Untuk permukaan buram (opaque, tau = 0): alpha + rho = 1.</li>
    <li>Kesamaan hubungan berlaku secara spektral: alpha_lambda + rho_lambda + tau_lambda = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap foton yang tiba di sebuah permukaan hanya memiliki tiga nasib: diserap menjadi energi dalam, dipantulkan kembali, atau diteruskan menembus medium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>alpha + rho + tau = 1 ; buram: alpha + rho = 1.</p>
  <ul>
    <li>Tentukan apakah material buram (tau = 0) atau semitransparan.</li>
    <li>Hitung fraksi yang diketahui.</li>
    <li>Cari fraksi ketiga menggunakan konservasi energi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Kaca surya menerima iradiasi 900 W/m^2, memantulkan 72 W/m^2, dan meneruskan 720 W/m^2. Hitung absorptansi alpha kaca. Kunci jawaban: rho = 72/900 = 0,08; tau = 720/900 = 0,80; alpha = 1 - 0,08 - 0,80 = 0,12.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap titik permukaan dan untuk sifat total maupun spektral.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat neraca energi permukaan pada jaringan radiasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap alpha + rho = 1 untuk jendela kaca tanpa mengikutkan transmitansi tau.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan absorptansi total dari spektrum sumber datang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung absorptansi total alpha dari data absorptansi spektral alpha_lambda dengan memakai temperatur sumber iradiasi T_sumber, bukan temperatur permukaan (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum: alpha = integral(0..inf) alpha_lambda G_lambda d lambda / integral(0..inf) G_lambda d lambda.</li>
    <li>Jika iradiasi berasal dari benda hitam bersuhu T_sumber: gunakan tabel F(lambda * T_sumber).</li>
    <li>Perbedaan krusial dengan epsilon: epsilon menggunakan T_permukaan, sedangkan alpha menggunakan T_sumber.</li>
    <li>Akibatnya, untuk permukaan yang sama (misal cat putih), alpha_surya (T_sumber = 5800 K) bisa 0,20 sementara epsilon (T_permukaan = 300 K) mencapai 0,90.</li>
    <li>Prinsip pendinginan radiatif siang hari memanfaatkan alpha_surya rendah dan epsilon_IR tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membedakan temperatur evaluasi untuk alpha (sumber) dan epsilon (permukaan) adalah kunci memahami permukaan selektif surya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>alpha = sum [ alpha_i * (F(lambda_{i+1} T_sumber) - F(lambda_i T_sumber)) ].</p>
  <ul>
    <li>Tentukan temperatur efektif sumber iradiasi T_sumber.</li>
    <li>Hitung F(lambda_i * T_sumber) untuk tiap batas pita.</li>
    <li>Jumlahkan hasil kali alpha_i * delta F_i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat logam memiliki alpha_lambda = 0,90 untuk lambda di bawah 2 mikrometer dan 0,10 di atas 2 mikrometer. Jika disinari matahari (F(2*5800)=0,94), berapa alpha_surya? Kunci jawaban: 0,90*0,94 + 0,10*0,06 = 0,846 + 0,006 = 0,852.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan bentuk spektrum sumber radiasi G_lambda.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembuktian hukum Kirchhoff di Bab 7 dan desain kolektor surya Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi produk lambda * T untuk absorptansi surya memakai suhu pelat 350 K alih-alih suhu matahari 5800 K.</p>
  </details>

  <details>
  <summary><h3>C. Refleksi spekular (cermin) vs refleksi difus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pemantulan spekular (sudut pantul sama dengan sudut datang) dari pemantulan difus (tersebar merata ke segala arah) serta implikasinya terhadap pemodelan teknik (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksi spekular terjadi bila kekasaran permukaan jauh lebih kecil daripada panjang gelombang radiasi.</li>
    <li>Refleksi difus terjadi bila kekasaran permukaan sebanding atau lebih besar daripada panjang gelombang.</li>
    <li>Permukaan nyata umumnya berada di antara kedua ekstrem tersebut (BRDF).</li>
    <li>Dalam analisis perpindahan kalor teknik standar, mayoritas permukaan dimodelkan sebagai reflektor difus.</li>
    <li>Pengecualian spekular penting: konsentrator surya parabola, cermin optik, dan reflektor lampu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kekasaran permukaan terhadap panjang gelombang menentukan apakah sebuah logam berfungsi seperti cermin atau pembaur cahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria optik: kekasaran sigma_r << lambda -> spekular; sigma_r >= lambda -> difus.</p>
  <ul>
    <li>Bandingkan skala kekasaran permukaan dengan panjang gelombang radiasi dominan.</li>
    <li>Pilih model difus untuk dinding ruang umum atau spekular untuk cermin presisi.</li>
    <li>Verifikasi asumsi bila sistem mengandalkan pemfokusan berkas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat logam dengan kekasaran rata-rata 1 mikrometer disinari cahaya tampak (0,5 mikrometer) dan radiasi inframerah jauh (20 mikrometer). Bagaimana sifat pantulannya? Kunci jawaban: Pada cahaya tampak (sigma_r > lambda) cenderung difus; pada inframerah jauh (sigma_r << lambda) cenderung spekular.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi reflektor difus menyederhanakan perhitungan jaringan radiasi Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan validitas rumus radiositas sederhana J = E + rho G.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan tampak kusam secara visual selalu difus untuk semua panjang gelombang inframerah jauh.</p>
  </details>

  <details>
  <summary><h3>D. Transmitansi spektral kaca dan efek rumah kaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme fisik efek rumah kaca termal menggunakan grafik transmitansi spektral tau_lambda kaca jendela biasa (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaca silika standar transparan (tau sekitar 0,85 hingga 0,90) pada pita tampak dan inframerah dekat (0,3 hingga 2,5 mikrometer).</li>
    <li>Di atas 2,5 mikrometer (inframerah termal panjang), kaca menjadi hampir buram (tau mendekati 0).</li>
    <li>Radiasi matahari (lambda_max 0,5 mikrometer) menembus kaca dengan mudah dan memanaskan lantai/benda di dalam ruangan.</li>
    <li>Benda dalam ruangan (300 K) memancarkan radiasi inframerah jauh (lambda_max 9,6 mikrometer) yang terperangkap oleh kaca.</li>
    <li>Prinsip serupa digunakan pada kolektor surya pelat datar dan kabin kendaraan yang diparkir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaca bertindak sebagai katup satu arah spektral: terbuka lebar bagi sinar matahari bersuhu tinggi, namun tertutup rapat bagi panas ruangan bersuhu rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tau_surya ~ 0,85 (0,3-2,5 mikrometer) ; tau_IR ~ 0 (>2,5 mikrometer).</p>
  <ul>
    <li>Tentukan puncak panjang gelombang sumber masuk dan emisi benda dalam.</li>
    <li>Cocokkan kedua nilai ke kurva transmitansi kaca.</li>
    <li>Hitung fraksi daya yang diteruskan menggunakan fungsi pita F.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa interior mobil yang diparkir tertutup di bawah terik matahari menjadi jauh lebih panas daripada udara luar? Kunci jawaban: Radiasi surya gelombang pendek menembus kaca dan diserap jok/dasbor, namun radiasi inframerah gelombang panjang yang dipancarkan ulang oleh interior tidak dapat menembus keluar kaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek rumah kaca ruangan juga dibantu oleh terhambatnya pertukaran udara konvektif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung studi kasus kolektor surya di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kaca rumah kaca memblokir panas dengan cara memantulkan radiasi inframerah (sebenarnya menyerapnya).</p>
  </details>

  <details>
  <summary><h3>E. Sifat optik lapisan selektif surya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kriteria sifat spektral untuk dua aplikasi ekstrem: penyerap kolektor surya (alpha_surya tinggi, epsilon_IR rendah) dan cat pendingin pasif (alpha_surya rendah, epsilon_IR tinggi) (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Absorber surya ideal: alpha_lambda = 1 untuk lambda < 2 mikrometer, epsilon_lambda = 0 untuk lambda > 2 mikrometer.</li>
    <li>Pendingin radiatif langit ideal: rho_lambda = 1 untuk pita surya (0,3-2,5 mikrometer), epsilon_lambda = 1 untuk jendela atmosfer (8-13 mikrometer).</li>
    <li>Suhu kesetimbangan radiatif pelat datar bergantung pada rasio alpha_surya / epsilon_IR.</li>
    <li>Makin tinggi rasio alpha_surya / epsilon_IR, makin tinggi suhu stagnasi pelat.</li>
    <li>Persamaan neraca energi pada kesetimbangan tanpa konveksi: alpha_surya * G_surya = epsilon_IR * sigma * T_s^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengatur rasio alpha_surya terhadap epsilon_IR memungkinkan satu pelat menjadi sangat panas atau justru lebih dingin dari udara sekitar di bawah matahari langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_eq = [ (alpha_surya * G_surya) / (epsilon_IR * sigma) ]^(1/4) (tanpa konveksi/konduksi).</p>
  <ul>
    <li>Tentukan rasio alpha_surya / epsilon_IR.</li>
    <li>Tulis neraca daya masuk = daya keluar.</li>
    <li>Selesaikan temperatur kesetimbangan dalam Kelvin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat tipis terisolasi di bawah menerima G_surya = 800 W/m^2 di ruang hampa. Jika alpha_surya = 0,90 dan epsilon_IR = 0,15, hitung T_eq. Kunci jawaban: T_eq = [ (0,90*800) / (0,15*5,67e-8) ]^(1/4) = (8,466e10)^(1/4) = 539 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan kerugian konveksi udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat permukaan Bab 5-6 ke desain energi terbarukan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan berwarna hitam (alpha_surya=0,95, epsilon_IR=0,95) otomatis lebih panas daripada permukaan selektif (alpha_surya=0,90, epsilon_IR=0,15).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Hukum Kirchhoff dan Permukaan Abu-Abu Difus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hukum Kirchhoff yang menyamakan emisivitas dan absorptansi serta mendefinisikan model permukaan abu-abu difus yang menjadi fondasi seluruh jaringan radiasi rekayasa.</p>

  <details>
  <summary><h3>A. Pernyataan umum hukum Kirchhoff di rongga isotermal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum Kirchhoff epsilon = alpha pada kesetimbangan termal di dalam rongga isotermal dan menjelaskan syarat berlakunya (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kesetimbangan termal di rongga bersuhu T: daya emisi sama dengan daya serap (epsilon * E_b = alpha * G).</li>
    <li>Karena iradiasi di rongga isotermal adalah G = E_b(T), diperoleh kesamaan universal epsilon(T) = alpha(T).</li>
    <li>Secara spektral dan direksional, hubungan epsilon_{lambda,theta} = alpha_{lambda,theta} berlaku TANPA syarat kesetimbangan termal.</li>
    <li>Secara spektral hemisferis, epsilon_lambda = alpha_lambda berlaku bila permukaan atau iradiasi bersifat difus.</li>
    <li>Secara total hemisferis, epsilon = alpha berlaku bila permukaan abu-abu dan difus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Kirchhoff adalah jembatan termodinamika yang memungkinkan insinyur mencari nilai absorptansi hanya dengan mengetahui tabel emisivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>epsilon_{lambda,theta}(lambda, theta, phi, T) = alpha_{lambda,theta}(lambda, theta, phi, T) (selalu berlaku).</p>
  <ul>
    <li>Periksa kesamaan antara spektrum sumber iradiasi dan temperatur permukaan.</li>
    <li>Jika berbeda jauh, hitung alpha dan epsilon secara terpisah per pita.</li>
    <li>Gunakan epsilon = alpha hanya bila syarat difus dan abu-abu terpenuhi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa sebuah permukaan selektif surya bisa memiliki alpha_surya = 0,92 dan epsilon_IR = 0,10 sekaligus tanpa melanggar hukum Kirchhoff? Kunci jawaban: Karena spektrum iradiasi matahari (5800 K) sangat berbeda dari spektrum emisi pelat (350 K); pada setiap lambda yang sama, alpha_lambda tetap sama dengan epsilon_lambda.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyamakan alpha total dengan epsilon total kecuali asumsi abu-abu terpenuhi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sahnya penggunaan epsilon = alpha pada seluruh jaringan radiasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan epsilon = alpha untuk benda yang disinari matahari langsung dengan pelapis selektif.</p>
  </details>

  <details>
  <summary><h3>B. Definisi dan implikasi permukaan difus abu-abu (diffuse-gray)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua asumsi penyederhana permukaan difus (independen arah) dan abu-abu (independen panjang gelombang) yang membuat epsilon = alpha secara total (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Difus: epsilon_{lambda,theta} dan alpha_{lambda,theta} tidak bergantung pada sudut (theta, phi).</li>
    <li>Abu-abu (gray): epsilon_lambda dan alpha_lambda tidak bergantung pada panjang gelombang lambda pada pita energi dominan.</li>
    <li>Akibat gabungan: epsilon = alpha = 1 - rho (untuk permukaan buram).</li>
    <li>Nilai epsilon cukup dibaca dari satu angka skalar untuk setiap permukaan.</li>
    <li>Hampir seluruh perhitungan ruang tertutup teknik (furnace, ruangan, pipa) memakai asumsi abu-abu difus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model permukaan difus abu-abu adalah tulang punggung analisis pertukaran radiasi rekayasa karena memangkas persoalan integral spektral menjadi aljabar linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Difus abu-abu buram: epsilon = alpha ; rho = 1 - epsilon.</p>
  <ul>
    <li>Periksa apakah T_permukaan dan T_sumber tidak berbeda ekstrem.</li>
    <li>Verifikasi bahwa epsilon_lambda datar pada pita energi utama.</li>
    <li>Tetapkan alpha = epsilon dan rho = 1 - epsilon.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika suatu dinding tungku difus abu-abu buram memiliki epsilon = 0,75, hitung nilai alpha dan rho. Kunci jawaban: alpha = epsilon = 0,75; rho = 1 - 0,75 = 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Cukup akurat bila epsilon_lambda relatif datar di pita tempat T_permukaan dan T_sumber sama-sama memiliki energi utama.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung memungkinkan pembentukan resistansi permukaan (1-epsilon)/(epsilon A) di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kata abu-abu berarti benda harus berwarna abu-abu secara visual di mata manusia.</p>
  </details>

  <details>
  <summary><h3>C. Benda kecil di dalam rongga besar isotermal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju pertukaran radiasi bersih antara benda kecil berluas A_1 dan rongga besar isotermal bersuhu T_surr menggunakan rumus klasik Stefan-Boltzmann yang dimodifikasi (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat geometri: luas benda kecil A_1 jauh lebih kecil dari luas dinding rongga A_2 (A_1 / A_2 -> 0).</li>
    <li>Kondisi fisik: iradiasi dari rongga besar mendekati benda hitam G = sigma * T_surr^4 terlepas dari nilai epsilon_2 dinding rongga.</li>
    <li>Persamaan bersih: q_rad = epsilon_1 * sigma * A_1 * (T_1^4 - T_surr^4).</li>
    <li>Koefisien perpindahan kalor radiasi terlinierisasi: h_r = epsilon_1 * sigma * (T_1 + T_surr) * (T_1^2 + T_surr^2).</li>
    <li>Contoh umum: pipa uap panas di dalam ruangan besar, bola termokopel, atau elemen pemanas terbuka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sebuah benda dikelilingi ruangan yang jauh lebih luas, dinding ruangan tersebut berperilaku menyerupai benda hitam sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_rad = epsilon_1 * sigma * A_1 * (T_1^4 - T_surr^4) = h_r * A_1 * (T_1 - T_surr).</p>
  <ul>
    <li>Verifikasi bahwa rasio A_1 / A_2 sangat kecil.</li>
    <li>Konversikan T_1 dan T_surr ke Kelvin.</li>
    <li>Hitung q_rad = epsilon_1 * sigma * A_1 * (T_1^4 - T_surr^4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pipa panas (A = 1,0 m^2, epsilon = 0,80, T_1 = 400 K) berada di ruangan besar bersuhu T_surr = 300 K. Hitung q_rad dan h_r. Kunci jawaban: q_rad = 0,80*5,67e-8*1*(400^4 - 300^4) = 0,80*5,67e-8*(1,75e10) = 793,8 W; h_r = 793,8 / 100 = 7,94 W/m^2 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika A_1 << A_2 dan permukaan 1 cembung (tidak melihat dirinya sendiri).</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk khusus paling sederhana dari persamaan dua permukaan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan emisivitas dinding ruangan epsilon_2 ke dalam rumus padahal luas A_2 jauh lebih besar.</p>
  </details>

  <details>
  <summary><h3>D. Linierisasi koefisien radiasi h_r untuk gabungan konveksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien radiasi ekuivalen h_r agar perhitungan radiasi dapat dijumlahkan langsung dengan koefisien konveksi h_c dalam satu tahanan termal paralel (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi aljabar: T_s^4 - T_surr^4 = (T_s - T_surr) * (T_s + T_surr) * (T_s^2 + T_surr^2).</li>
    <li>Laju kalor gabungan: q_tot = (h_c + h_r) * A * (T_s - T_surr) bila T_inf = T_surr.</li>
    <li>Jika T_inf berbeda dengan T_surr, kedua suku wajib dihitung terpisah.</li>
    <li>Contoh nilai: pada suhu kamar (300 K) dengan epsilon = 0,90, nilai h_r sekitar 5,5 W/(m^2 K).</li>
    <li>Keunggulan h_r: memudahkan desain sirip dan isolasi pipa standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep h_r menyamakan bahasa radiasi dengan konveksi sehingga keduanya bisa langsung dijumlahkan pada desain selubung bangunan dan isolator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_r = epsilon * sigma * (T_s + T_surr) * (T_s^2 + T_surr^2).</p>
  <ul>
    <li>Periksa apakah T_inf sama dengan T_surr.</li>
    <li>Evaluasi h_r dengan T dalam Kelvin.</li>
    <li>Jumlahkan h_eff = h_c + h_r untuk mencari total kehilangan panas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung h_r untuk dinding bangunan beremisivitas 0,90 pada T_s = 305 K dan T_surr = 295 K. Kunci jawaban: h_r = 0,90*5,67e-8*(600)*(305^2 + 295^2) = 3,062e-5 * 180.050 = 5,51 W/(m^2 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai h_r bergantung kuat pada temperatur sehingga perlu diperbarui jika T_s berubah drastis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan radiasi dengan jaringan tahanan konveksi-konduksi paralel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan h_c + h_r saat suhu udara T_inf jauh berbeda dari suhu dinding sekitar T_surr.</p>
  </details>

  <details>
  <summary><h3>E. Kapan asumsi abu-abu gagal dan cara menanganinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi situasi praktis di mana model abu-abu menghasilkan galat besar serta memilih pendekatan pita bertingkat (semi-gray) sebagai solusinya (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kegagalan 1: permukaan selektif surya yang menerima radiasi 5800 K sambil memancarkan pada 350 K.</li>
    <li>Contoh kegagalan 2: jendela kaca dengan transmitansi tajam pada lambda = 2,5 mikrometer.</li>
    <li>Contoh kegagalan 3: gas pembakaran (CO2, H2O) yang hanya memancarkan pada pita serapan diskret.</li>
    <li>Solusi semi-abu-abu (two-band model): pisahkan pita gelombang pendek (surya) dan pita gelombang panjang (termal).</li>
    <li>Validasi: bandingkan prediksi model abu-abu terhadap integral dua pita.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui batas sah model abu-abu melindungi perancang dari kesalahan fatal pada sistem surya, kaca, dan ruang bakar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model dua pita: q_abs,surya = alpha_surya G_surya ; q_emit,IR = epsilon_IR sigma T^4.</p>
  <ul>
    <li>Bandingkan temperatur sumber utama terhadap temperatur permukaan.</li>
    <li>Periksa apakah terdapat sifat loncatan tajam (kaca atau pelapis selektif).</li>
    <li>Pisahkan perhitungan menjadi dua pita bila selisih alpha dan epsilon besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat atap dicat putih memiliki alpha_surya = 0,25 dan epsilon_IR = 0,90. Jika Anda salah memakai model abu-abu dengan alpha = epsilon = 0,90, bagaimana dampaknya pada prediksi beban pendingin gedung? Kunci jawaban: Beban radiasi surya yang diserap akan diprediksi 0,90/0,25 = 3,6 kali lebih besar dari kenyataan.</p>

  <h4>Batas Cakupan</h4>
  <p>Model dua pita sudah sangat memadai untuk hampir semua persoalan surya dan bangunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian sifat permukaan Bab 1-7 sebelum memasuki geometri ruang pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap error model abu-abu hanya beberapa persen pada permukaan bercat putih di bawah sinar matahari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Faktor Pandang (View Factor) dan Aturan Aljabarnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan faktor pandang geometris F_{i->j} serta empat aturan aljabar inti untuk menentukan faktor pandang tanpa selalu melakukan integrasi lipat empat.</p>

  <details>
  <summary><h3>A. Definisi integral faktor pandang F_{i->j}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan faktor pandang F_{i->j} sebagai fraksi energi radiasi difus yang meninggalkan permukaan i dan langsung mengenai permukaan j (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat fisik: permukaan pemancar bersifat difus dengan radiositas J seragam pada seluruh luas permukaan.</li>
    <li>Definisi murni geometris: hanya bergantung pada bentuk, ukuran, orientasi, dan jarak relatif kedua permukaan.</li>
    <li>Rentang nilai: 0 <= F_{i->j} <= 1.</li>
    <li>Arti F_{i->j} = 0: kedua permukaan tidak saling melihat secara garis lurus.</li>
    <li>Arti F_{i->j} = 1: seluruh energi yang meninggalkan i pasti mengenai j (misalnya bola di dalam rongga).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pandang memisahkan seluruh kerumitan geometri tiga dimensi dari sifat temperatur dan material permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_{i->j} = (1 / A_i) integral(A_i) integral(A_j) [ cos(theta_i) cos(theta_j) / (pi R^2) ] dA_i dA_j.</p>
  <ul>
    <li>Periksa apakah kedua permukaan dapat saling melihat secara langsung.</li>
    <li>Identifikasi permukaan mana yang cembung (F_{i->i} = 0).</li>
    <li>Gunakan aturan aljabar subbab B-E sebelum mencoba integral.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah bola logam kecil diletakkan sepenuhnya di dalam kotak tertutup besar. Berapa nilai F_{bola->kotak}? Kunci jawaban: Karena seluruh sinar dari permukaan luar bola yang cembung mengenai dinding kotak, F_{bola->kotak} = 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media non-partisipatif (ruang hampa atau udara jernih).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen geometris wajib pada resistansi ruang 1/(A_i F_{i->j}) di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap F_{i->j} sama dengan F_{j->i} padahal luas A_i dan A_j berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan resiprositas A_i F_{i->j} = A_j F_{j->i}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema resiprositas untuk menghitung faktor pandang kebalikan F_{j->i} dari nilai F_{i->j} yang sudah diketahui (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan resiprositas: A_i * F_{i->j} = A_j * F_{j->i}.</li>
    <li>Implikasi langsung: permukaan yang lebih kecil melihat permukaan yang lebih besar dengan faktor pandang lebih tinggi.</li>
    <li>Kesamaan F_{i->j} = F_{j->i} hanya terjadi bila A_i = A_j.</li>
    <li>Untuk ruang tertutup N permukaan, resiprositas memangkas jumlah faktor pandang independen menjadi N(N-1)/2.</li>
    <li>Digunakan terus-menerus pada ruang berbentuk silinder konsentris dan bola.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resiprositas adalah simetri indah dari integral ganda geometri yang menghemat separuh pekerjaan perhitungan faktor pandang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_i * F_{i->j} = A_j * F_{j->i}.</p>
  <ul>
    <li>Tulis luas A_i dan A_j dengan satuan yang sama.</li>
    <li>Pastikan nilai F_{i->j} awal sudah diketahui.</li>
    <li>Hitung F_{j->i} = (A_i / A_j) * F_{i->j} dan cek bahwa hasilnya <= 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah bola kecil (A_1 = 0,2 m^2) berada di dalam kotak tertutup (A_2 = 4,0 m^2) dengan F_{1->2} = 1,0. Hitung F_{2->1}. Kunci jawaban: F_{2->1} = (A_1 / A_2) * F_{1->2} = (0,2 / 4,0) * 1,0 = 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh pasangan permukaan difus dengan media jernih.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai bersama aturan penjumlahan pada setiap soal rongga tertutup Bab 8 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis F_{2->1} = (A_2 / A_1) F_{1->2} sehingga menghasilkan nilai di atas 1.</p>
  </details>

  <details>
  <summary><h3>C. Aturan penjumlahan (summation rule) pada ruang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aturan penjumlahan bahwa seluruh faktor pandang dari permukaan i ke seluruh N permukaan pembentuk ruang tertutup harus berjumlah 1 (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum: sum(j=1..N) F_{i->j} = 1.</li>
    <li>Suku diri sendiri F_{i->i} bernilai 0 untuk permukaan datar dan cembung.</li>
    <li>Suku diri sendiri F_{i->i} bernilai positif (>0) untuk permukaan cekung (misalnya dinding dalam bola atau tabung).</li>
    <li>Jika ruang memiliki bukaan ke lingkungan luar, bukaan tersebut diperlakukan sebagai permukaan imajiner penutup ruang.</li>
    <li>Menggunakan aturan ini untuk mencari satu faktor pandang sisa tanpa grafik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konservasi energi dalam ruang tertutup menjamin tidak ada satu pun foton yang hilang dari pembukuan geometri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{j=1}^{N} F_{i->j} = 1.</p>
  <ul>
    <li>Daftar seluruh permukaan yang membentuk ruang tertutup.</li>
    <li>Tentukan mana permukaan datar/cembung (F_{i->i}=0) dan mana yang cekung (F_{i->i}>0).</li>
    <li>Kurangkan 1 dengan jumlah faktor pandang lain yang sudah diketahui.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada ruang tertutup 2 permukaan (bola 1 di dalam dinding dalam rongga 2, F_{2->1} = 0,05), berapa bagian radiasi dari dinding rongga yang mengenai dinding rongga itu sendiri (F_{2->2})? Kunci jawaban: F_{2->2} = 1 - F_{2->1} = 1 - 0,05 = 0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Harus dibentuk ruang tertutup sempurna (enclosure) terlebih dahulu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penyelesaian soal silinder konsentris dan tungku tiga permukaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan F_{i->i} = 0 pada permukaan cekung seperti dinding dalam tungku silinder.</p>
  </details>

  <details>
  <summary><h3>D. Aturan superposisi (additivity rule)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah permukaan penerima yang rumit menjadi subpermukaan sederhana menggunakan sifat aditif F_{i->(j+k)} = F_{i->j} + F_{i->k} (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat penerima: F_{i->(j+k)} = F_{i->j} + F_{i->k} (sah dijumlahkan langsung).</li>
    <li>Sifat pemancar: TIDAK boleh dijumlahkan langsung; harus diberi bobot luas A.</li>
    <li>Rumus pemancar gabungan: A_{i+m} F_{(i+m)->j} = A_i F_{i->j} + A_m F_{m->j}.</li>
    <li>Sangat berguna untuk menghitung faktor pandang ke pelat offset yang tidak langsung tersedia di grafik standar.</li>
    <li>Kombinasi superposisi dan resiprositas membuka puluhan geometri tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan superposisi memperluas satu grafik faktor pandang persegi panjang menjadi alat untuk menyelesaikan berbagai posisi tergeser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_{i->(j+k)} = F_{i->j} + F_{i->k} ; F_{(i+m)->j} = [ A_i F_{i->j} + A_m F_{m->j} ] / (A_i + A_m).</p>
  <ul>
    <li>Pecah permukaan kompleks menjadi subpermukaan yang ada di tabel/grafik.</li>
    <li>Gunakan penjumlahan langsung hanya untuk permukaan penerima.</li>
    <li>Gunakan rata-rata berbobot luas saat menggabungkan pemancar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Permukaan 1 (A_1=2 m^2) memiliki F_{1->3}=0,2 dan permukaan 2 (A_2=6 m^2) memiliki F_{2->3}=0,4. Berapa F_{(1+2)->3}? Kunci jawaban: (2*0,2 + 6*0,4) / (2+6) = (0,4 + 2,4) / 8 = 0,35.</p>

  <h4>Batas Cakupan</h4>
  <p>Subpermukaan pembentuk tidak boleh saling tumpang tindih.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan intensif pada Bab 9 untuk pelat tegak lurus maupun sejajar offset.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan F_{1->3} + F_{2->3} tanpa pembobotan luas saat menggabungkan dua pemancar.</p>
  </details>

  <details>
  <summary><h3>E. Aturan simetri geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan bidang simetri ruang untuk menyamakan faktor pandang antarpermukaan identik dan memangkas waktu hitung secara drastis (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika permukaan j dan k terletak simetris terhadap permukaan i, maka F_{i->j} = F_{i->k}.</li>
    <li>Contoh prisma segitiga sama sisi panjang tak hingga: F_{1->2} = F_{1->3} = 0,5.</li>
    <li>Contoh kubus: dari satu sisi ke setiap dari 5 sisi lainnya memenuhi F_{1->atas} + 4 F_{1->samping} = 1.</li>
    <li>Identifikasi simetri harus memeriksa jarak dan orientasi relatif kedua sisi.</li>
    <li>Hanya berlaku bila tidak ada penghalang asimetris di dalam ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri adalah jalan pintas paling elegan dalam perpindahan kalor geometri yang sering langsung menghasilkan jawaban analitik eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kubus: F_{1->atas} + 4 * F_{1->samping} = 1.</p>
  <ul>
    <li>Cari bidang atau sumbu simetri ruang.</li>
    <li>Pasangkan seluruh permukaan yang identik secara posisi.</li>
    <li>Selesaikan faktor pandang yang tersisa dengan aturan penjumlahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah saluran tertutup panjang memiliki penampang bujur sangkar 4 sisi sama besar. Jika faktor pandang antar dua sisi berhadapan F_{1->3} = 0,414, hitung F_{1->2} ke salah satu sisi bersebelahan. Kunci jawaban: Karena simetri, F_{1->2} = F_{1->4} = (1 - 0,414) / 2 = 0,293.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan untuk ruang panjang 2D atau geometri 3D teratur.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode senar silang Hottel pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua sisi yang panjangnya sama selalu simetris padahal orientasi sudutnya berbeda.</p>
  </details>

  <details>
  <summary><h3>F. Contoh penentuan matriks faktor pandang 3 permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun seluruh matriks F berukuran 3x3 untuk sebuah rongga tertutup segitiga atau silinder pendek menggunakan kombinasi empat aturan aljabar (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks 3x3 memiliki 9 elemen faktor pandang.</li>
    <li>Dengan resiprositas (3 persamaan) dan penjumlahan (3 persamaan), hanya diperlukan 3 nilai awal independen.</li>
    <li>Jika ketiga permukaan datar atau cembung (F_{ii} = 0), maka seluruh 9 elemen matriks dapat ditentukan secara aljabar eksak tanpa satu pun integral!</li>
    <li>Rumus analitik rongga 3 permukaan datar/cembung: F_{1->2} = (A_1 + A_2 - A_3) / (2 A_1).</li>
    <li>Validasi matriks: jumlah setiap baris harus tepat 1,000 dan A_i F_{ij} = A_j F_{ji}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rongga tertutup 3 permukaan cembung/datar, seluruh matriks faktor pandang terkunci rapat oleh panjang keliling atau luas permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_{1->2} = (A_1 + A_2 - A_3) / (2 A_1) (untuk F_{11}=F_{22}=F_{33}=0).</p>
  <ul>
    <li>Tulis matriks F berukuran 3x3 dengan diagonal nol bila datar/cembung.</li>
    <li>Hitung F_{1->2} memakai rumus (A_1+A_2-A_3)/(2A_1).</li>
    <li>Lengkapi sisa elemen dengan penjumlahan dan resiprositas, lalu cek jumlah baris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Saluran segitiga panjang memiliki lebar sisi A_1 = 3 m, A_2 = 4 m, dan A_3 = 5 m. Hitung F_{1->2} dan F_{1->3}. Kunci jawaban: F_{1->2} = (3 + 4 - 5) / (2*3) = 2/6 = 0,333; F_{1->3} = 1 - 0,333 = 0,667.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus analitik segitiga hanya sah bila ketiga permukaan tidak bisa melihat dirinya sendiri (F_{ii}=0).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menyiapkan input untuk sistem persamaan radiasi 3 permukaan di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus segitiga datar untuk ruang yang memuat dinding cekung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perhitungan Faktor Pandang Geometri Standar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan rumus analitik dan metode senar silang Hottel untuk geometri dua dimensi dan tiga dimensi paling umum di bidang teknik mesin.</p>

  <details>
  <summary><h3>A. Metode senar silang Hottel untuk geometri 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pandang antara dua permukaan panjang tak hingga menggunakan metode senar silang Hottel (crossed-strings method) (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: geometri dua dimensi (panjang tak hingga tegak lurus bidang gambar) dan permukaan dapat datar atau cembung.</li>
    <li>Tarik dua tali silang (crossed strings) dan dua tali tidak silang (uncrossed strings) yang menghubungkan ujung-ujung permukaan 1 dan 2.</li>
    <li>Rumus Hottel: F_{1->2} = [ (jumlah panjang tali silang) - (jumlah panjang tali tidak silang) ] / (2 * L_1).</li>
    <li>Tali wajib meregang ketat mengikuti kontur penghalang jika ada rintangan cembung di antaranya.</li>
    <li>Salah satu metode paling akurat dan cepat untuk penampang saluran industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode senar silang Hottel mengubah geometri penampang dua dimensi yang rumit menjadi empat pengukuran panjang tali sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_{1->2} = [ (L_c1 + L_c2) - (L_u1 + L_u2) ] / (2 * L_1).</p>
  <ul>
    <li>Gambar penampang 2D kedua permukaan dengan skala tepat.</li>
    <li>Hitung panjang kedua tali silang dan kedua tali tidak silang.</li>
    <li>Substitusi ke rumus Hottel dan bagi dengan 2 L_1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dua pelat sejajar sangat panjang berlebar W = 2 m dipisahkan jarak H = 2 m. Hitung F_{1->2}. Kunci jawaban: Tali silang = sqrt(2^2+2^2) = 2,828 m (ada 2); tali tak silang = 2 m (ada 2); F_{1->2} = (2*2,828 - 2*2) / (2*2) = 1,657 / 4 = 0,414.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk geometri 2D (panjang jauh lebih besar dari lebar penampang).</p>

  <h4>Keterkaitan</h4>
  <p>Cocok untuk menghitung radiasi antar pipa paralel, kanal, dan dinding tungku panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Hottel pada pelat bujur sangkar 3D pendek.</p>
  </details>

  <details>
  <summary><h3>B. Pelat persegi panjang sejajar yang saling berhadapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pandang antara dua pelat persegi panjang identik berukuran X kali Y yang sejajar dan tepat berhadapan pada jarak L (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tak berdimensi: X_bar = X / L dan Y_bar = Y / L.</li>
    <li>Semakin kecil rasio jarak L terhadap ukuran pelat, semakin dekat F_{1->2} menuju 1.</li>
    <li>Jika pelat sangat dekat (L << X, Y), F_{1->2} mendekati 1,0.</li>
    <li>Jika pelat sangat jauh (L >> X, Y), F_{1->2} mendekati A_2 / (pi L^2).</li>
    <li>Dapat dibaca dari grafik standar Bergman Fig. 13.4 atau dihitung memakai rumus analitik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelat sejajar adalah geometri dasar untuk menghitung radiasi antar permukaan lantai-plafon, pelat kolektor surya, dan panel radiator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_bar = X / L ; Y_bar = Y / L ; cek F_{1->2} saat L -> 0 mendekati 1.</p>
  <ul>
    <li>Konversikan X, Y, dan L ke satu satuan yang sama.</li>
    <li>Hitung X_bar = X/L dan Y_bar = Y/L.</li>
    <li>Baca atau hitung F_{1->2} dari korelasi standar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dua pelat bujur sangkar 1 m x 1 m berhadapan pada jarak L = 0,1 m (X_bar=10, Y_bar=10) dibanding pada jarak L = 10 m (X_bar=0,1, Y_bar=0,1). Perkirakan F_{1->2} pada jarak 10 m. Kunci jawaban: A_2/(pi L^2) = 1 / (pi * 100) = 0,00318.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus grafik berlaku untuk pelat sejajar koaksial identik.</p>

  <h4>Keterkaitan</h4>
  <p>Dapat digabungkan dengan superposisi untuk mencari pelat offset atau berukuran beda.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai X/L dan Y/L dalam satuan berbeda (misal cm dan m).</p>
  </details>

  <details>
  <summary><h3>C. Pelat persegi panjang tegak lurus bersekutu satu sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan faktor pandang antara dua pelat persegi panjang yang bertemu tegak lurus (90 derajat) pada satu rusuk bersama panjang W (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tak berdimensi: H = h / W dan L = l / W (di mana l pada permukaan 1, h pada permukaan 2).</li>
    <li>F_{1->2} umumnya tidak sama dengan F_{2->1} kecuali h = l.</li>
    <li>Resiprositas: h * F_{2->1} = l * F_{1->2}.</li>
    <li>Aplikasi umum: dinding ke lantai pada ruangan bangunan dan sekat kotak peralatan.</li>
    <li>Dapat dipakai bersama aturan superposisi untuk menangani celah di antara dinding dan lantai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geometri tegak lurus bersekutu adalah blok bangunan utama analisis radiasi ruangan persegi panjang dan rongga tungku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>H = h / W ; L = l / W ; resiprositas: l F_{1->2} = h F_{2->1}.</p>
  <ul>
    <li>Identifikasi rusuk pertemuan bersama W.</li>
    <li>Tentukan panjang l permukaan asal dan h permukaan tujuan tegak lurus W.</li>
    <li>Hitung L = l/W dan H = h/W lalu baca nilai F_{1->2}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Lantai 4 m x 5 m bertemu tegak lurus dengan dinding 3 m x 5 m sepanjang rusuk W = 5 m. Tentukan pasangan rasio H dan L untuk mencari F_{lantai->dinding}. Kunci jawaban: l = 4, h = 3, W = 5 sehingga L = 4/5 = 0,8 dan H = 3/5 = 0,6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan kedua pelat benar-benar bertemu pada rusuk sepanjang W dengan sudut 90 derajat.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada pemodelan ruangan 6 permukaan dan perancangan oven kotak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar dimensi l (permukaan asal) dengan h (permukaan tujuan) saat membaca grafik.</p>
  </details>

  <details>
  <summary><h3>D. Cakram melingkar koaksial sejajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pandang eksak antara dua cakram sejajar berpusat satu sumbu (koaksial) berjari-jari r_i dan r_j pada jarak L (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tak berdimensi: R_i = r_i / L, R_j = r_j / L.</li>
    <li>Variabel bantu: S = 1 + (1 + R_j^2) / R_i^2.</li>
    <li>Rumus eksak: F_{i->j} = 0,5 * [ S - sqrt( S^2 - 4 * (R_j / R_i)^2 ) ].</li>
    <li>Aplikasi langsung: tutup atas dan tutup bawah silinder pendek seperti tangki, ruang bakar, atau tabung vakum.</li>
    <li>Pada silinder tertutup, faktor pandang dinding samping dapat langsung dicari dengan aturan penjumlahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus analitik cakram koaksial memberikan nilai eksak tertutup yang sangat cocok untuk analisis ruang silinder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_{i->j} = 0,5 * [ S - sqrt(S^2 - 4 (r_j/r_i)^2) ], dengan S = 1 + (1 + R_j^2)/R_i^2.</p>
  <ul>
    <li>Hitung R_i = r_i / L dan R_j = r_j / L.</li>
    <li>Evaluasi S = 1 + (1 + R_j^2) / R_i^2.</li>
    <li>Substitusi ke rumus akar kuadrat untuk memperoleh F_{i->j}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dua cakram identik berjari-jari r = 0,5 m sejajar pada jarak L = 0,5 m (R_i = R_j = 1). Hitung F_{1->2}. Kunci jawaban: S = 1 + (1+1)/1 = 3; F_{1->2} = 0,5 * [3 - sqrt(9 - 4)] = 0,5 * (3 - 2,236) = 0,382.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua cakram harus sejajar dan memiliki satu sumbu pusat bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan analisis radiasi penuh pada ruang bakar dan tungku silinder vertikal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter D alih-alih jari-jari r pada definisi R_i dan R_j.</p>
  </details>

  <details>
  <summary><h3>E. Silinder konsentris dan bola konsentris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seluruh 4 elemen faktor pandang antara permukaan dalam (1) dan permukaan luar (2) untuk geometri silinder panjang konsentris maupun bola konsentris (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena permukaan dalam (1) cembung seluruhnya: F_{1->1} = 0 dan F_{1->2} = 1.</li>
    <li>Dengan resiprositas: F_{2->1} = A_1 / A_2 = r_1 / r_2 (silinder) atau (r_1 / r_2)^2 (bola).</li>
    <li>Dengan penjumlahan pada permukaan luar cekung: F_{2->2} = 1 - F_{2->1}.</li>
    <li>Aplikasi sangat luas: termos vakum, pipa uap berinsulasi, dan saluran kriogenik.</li>
    <li>Kesederhanaan faktor pandang membuat silinder dan bola konsentris memiliki rumus pertukaran kalor tertutup paling populer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat faktor pandang ruang konsentris langsung diketahui hanya dari rasio jari-jari r_1/r_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Silinder: F_{2->1} = r_1 / r_2 ; Bola: F_{2->1} = (r_1 / r_2)^2 ; F_{2->2} = 1 - F_{2->1}.</p>
  <ul>
    <li>Tentukan apakah geometri silinder atau bola.</li>
    <li>Hitung rasio luas A_1 / A_2.</li>
    <li>Tetapkan F_{1->2}=1, F_{2->1}=A_1/A_2, dan F_{2->2}=1-F_{2->1}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pipa dalam berjari-jari 2 cm dibungkus pipa luar berjari-jari 5 cm. Hitung F_{2->1} dan F_{2->2}. Kunci jawaban: F_{2->1} = 2/5 = 0,40; F_{2->2} = 1 - 0,40 = 0,60.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk silinder, asumsi panjang L >> r_2 (mengabaikan tutup ujung).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada rumus klasik pertukaran radiasi konsentris di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio (r_1/r_2)^2 untuk silinder panjang atau r_1/r_2 untuk bola.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Jaringan Radiasi Ruang Tertutup Dua dan Tiga Permukaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun analogi rangkaian listrik untuk pertukaran radiasi antarpermukaan difus abu-abu menggunakan resistansi permukaan dan resistansi ruang.</p>

  <details>
  <summary><h3>A. Analogi rangkaian listrik: resistansi permukaan dan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk resistansi permukaan R_s = (1 - epsilon) / (epsilon A) dan resistansi ruang R_g = 1 / (A_i F_{i->j}) dalam metode jaringan radiasi (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial pendorong permukaan adalah daya emisi benda hitam E_bi = sigma * T_i^4.</li>
    <li>Potensial simpul permukaan adalah radiositas J_i.</li>
    <li>Arus panas bersih meninggalkan permukaan i: q_i = (E_bi - J_i) / [ (1 - epsilon_i) / (epsilon_i A_i) ].</li>
    <li>Arus panas ruang dari permukaan i ke j: q_{i->j} = (J_i - J_j) / [ 1 / (A_i F_{i->j}) ].</li>
    <li>Untuk benda hitam (epsilon = 1), resistansi permukaan bernilai 0 sehingga J_i = E_bi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analogi rangkaian listrik mengubah pertukaran foton berulang antar dinding ruang tertutup menjadi hukum Ohm dan hukum arus Kirchhoff sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_perm = (1 - epsilon_i) / (epsilon_i A_i) ; R_ruang = 1 / (A_i F_{i->j}).</p>
  <ul>
    <li>Gambar simpul E_bi dan J_i untuk setiap permukaan.</li>
    <li>Hubungkan E_bi ke J_i melalui resistansi permukaan.</li>
    <li>Hubungkan antar simpul J_i dan J_j melalui resistansi ruang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung resistansi permukaan untuk pelat seluas A = 2,0 m^2 beremisivitas epsilon = 0,80. Kunci jawaban: R_perm = (1 - 0,80) / (0,80 * 2,0) = 0,20 / 1,60 = 0,125 m^-2.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk permukaan difus abu-abu buram dengan temperatur dan radiositas seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa seragam untuk pelindung radiasi (Bab 11) dan matriks N permukaan (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan luas A_i saat menghitung resistansi permukaan atau ruang.</p>
  </details>

  <details>
  <summary><h3>B. Ruang tertutup dua permukaan umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju pertukaran radiasi bersih q_{1->2} antara dua permukaan difus abu-abu yang saling menutup ruang tanpa permukaan ketiga (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian berupa tiga resistor seri: R_1 + R_{12} + R_2.</li>
    <li>Rumus umum: q_{12} = sigma (T_1^4 - T_2^4) / [ (1-epsilon_1)/(epsilon_1 A_1) + 1/(A_1 F_{12}) + (1-epsilon_2)/(epsilon_2 A_2) ].</li>
    <li>Jika q_{12} positif, kalor bersih mengalir dari permukaan 1 ke permukaan 2.</li>
    <li>Kesetaraan: q_1 = -q_2 = q_{12}.</li>
    <li>Mencakup seluruh kasus khusus pelat sejajar luas, silinder konsentris, dan bola konsentris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu persamaan tiga resistor seri menyelesaikan hampir seluruh masalah pertukaran radiasi dua benda yang umum ditemui insinyur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_{12} = sigma (T_1^4 - T_2^4) / [ (1-e1)/(e1 A1) + 1/(A1 F12) + (1-e2)/(e2 A2) ].</p>
  <ul>
    <li>Tentukan luas A_1, A_2, emisivitas, dan faktor pandang F_{12}.</li>
    <li>Hitung ketiga resistansi seri secara terpisah.</li>
    <li>Bagi sigma (T_1^4 - T_2^4) dengan total resistansi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika kedua permukaan berupa benda hitam (epsilon_1 = epsilon_2 = 1), bagaimana bentuk persamaan q_{12}? Kunci jawaban: Resistansi permukaan lenyap sehingga q_{12} = A_1 F_{12} sigma (T_1^4 - T_2^4).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bila seluruh ruang benar-benar tertutup oleh permukaan 1 dan 2 saja.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada ketiga geometri penting di subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap q_{12} = epsilon_1 A_1 sigma (T_1^4 - T_2^4) padahal luas A_1 dan A_2 sebanding.</p>
  </details>

  <details>
  <summary><h3>C. Pelat sejajar tak hingga, silinder, dan bola konsentris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan rumus dua permukaan untuk tiga kasus klasik: pelat sejajar tak hingga, silinder panjang konsentris, dan bola konsentris (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelat sejajar luas (A_1 = A_2 = A, F_{12} = 1): q''_{12} = sigma (T_1^4 - T_2^4) / [ 1/epsilon_1 + 1/epsilon_2 - 1 ].</li>
    <li>Silinder panjang konsentris (F_{12}=1, A_1/A_2 = r_1/r_2): penyebut [ 1/epsilon_1 + (1-epsilon_2)/epsilon_2 * (r_1/r_2) ] dibagi A_1.</li>
    <li>Bola konsentris (F_{12}=1, A_1/A_2 = (r_1/r_2)^2): penyebut [ 1/epsilon_1 + (1-epsilon_2)/epsilon_2 * (r_1/r_2)^2 ] dibagi A_1.</li>
    <li>Perhatikan limit saat r_2 >> r_1: suku kedua lenyap dan rumus kembali menjadi benda kecil dalam rongga besar.</li>
    <li>Aplikasi langsung: termos vakum dan insulasi pipa kriogenik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga rumus tertutup ini adalah persamaan referensi harian insinyur termal untuk menghitung kebocoran panas radiasi melalui celah vakum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pelat sejajar: q'' = sigma (T_1^4 - T_2^4) / (1/e1 + 1/e2 - 1).</p>
  <ul>
    <li>Pilih rumus sesuai geometri (pelat, silinder, atau bola).</li>
    <li>Evaluasi penyebut emisivitas efektif.</li>
    <li>Kalikan dengan A_1 sigma (T_1^4 - T_2^4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dua pelat sejajar besar (epsilon_1 = 0,20, epsilon_2 = 0,20) bersuhu T_1 = 400 K dan T_2 = 300 K. Hitung fluks bersih q''. Kunci jawaban: Penyebut = 1/0,2 + 1/0,2 - 1 = 9; q'' = 5,67e-8 * (400^4 - 300^4) / 9 = 992,25 / 9 = 110,3 W/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat pelat sejajar: jarak celah jauh lebih kecil daripada dimensi lebar dan panjang pelat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi basis perhitungan efektivitas pelindung radiasi N-lapis di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan rasio r_1/r_2 untuk geometri bola konsentris.</p>
  </details>

  <details>
  <summary><h3>D. Ruang tertutup tiga permukaan dan hukum arus Kirchhoff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan jaringan segitiga (delta) tiga permukaan dengan menulis hukum arus Kirchhoff pada masing-masing simpul radiositas J_1, J_2, dan J_3 (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian memuat 3 resistansi permukaan dan 3 resistansi ruang.</li>
    <li>Persamaan simpul J_i: (E_bi - J_i)/R_si = sum_{j!=i} (J_i - J_j)/R_{ij}.</li>
    <li>Total ada 3 persamaan linier untuk mencari 3 bilangan tak diketahui (J_1, J_2, J_3).</li>
    <li>Setelah J_i diperoleh, laju kalor tiap permukaan dihitung dari q_i = (E_bi - J_i)/R_si.</li>
    <li>Uji kekekalan energi wajib: q_1 + q_2 + q_3 = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan simpul Kirchhoff menjamin kesetimbangan energi di setiap dinding tungku atau ruang tiga komponen secara simultan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_1 + q_2 + q_3 = 0 (konservasi energi ruang tertutup).</p>
  <ul>
    <li>Tulis 3 persamaan neraca arus di simpul J_1, J_2, J_3.</li>
    <li>Selesaikan sistem 3x3 untuk mendapatkan nilai J.</li>
    <li>Hitung q_1, q_2, q_3 dan verifikasi jumlahnya nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada ruang tiga permukaan terisolasi penuh tanpa sumber internal, jika q_1 = +420 W dan q_2 = -150 W, berapa nilai q_3? Kunci jawaban: q_3 = -(q_1 + q_2) = -(420 - 150) = -270 W (menerima kalor).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk permukaan buram difus abu-abu dengan temperatur/fluks seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Bila salah satu permukaan terisolasi sempurna (q_3 = 0), kasus ini menyederhana menjadi permukaan reradiasi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung q_1 = (E_b1 - J_1)/R_1 tanpa mengecek apakah jumlah q_1 + q_2 + q_3 mendekati nol.</p>
  </details>

  <details>
  <summary><h3>E. Latihan kasus dua permukaan silinder konsentris bervakum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan lengkap kehilangan panas radiasi per meter panjang pada pipa kriogenik nitrogen cair (77 K) berjaket vakum (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri: pipa dalam D_1 = 0,05 m (T_1 = 77 K, epsilon_1 = 0,04), pipa luar D_2 = 0,10 m (T_2 = 300 K, epsilon_2 = 0,06).</li>
    <li>Rasio jari-jari r_1 / r_2 = 0,5.</li>
    <li>Penyebut: 1/0,04 + (1-0,06)/0,06 * 0,5 = 25 + 7,83 = 32,83.</li>
    <li>Luas per meter: A_1/L = pi * 0,05 = 0,1571 m^2/m.</li>
    <li>Laju masuk panas radiasi q/L = 0,1571 * 5,67e-8 * (300^4 - 77^4) / 32,83 = 2,19 W/m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh kriogenik nyata membuktikan betapa ampuhnya pelapisan logam beremisivitas rendah dan ruang vakum dalam menekan kebocoran panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q/L = [ pi D_1 sigma (T_2^4 - T_1^4) ] / [ 1/e1 + ((1-e2)/e2)(D_1/D_2) ].</p>
  <ul>
    <li>Hitung luas A_1/L = pi D_1.</li>
    <li>Hitung penyebut emisivitas efektif terhadap A_1.</li>
    <li>Evaluasi laju panas radiasi per meter panjang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika karena oksidasi epsilon_1 dan epsilon_2 pada pipa kriogenik di atas sama-sama naik menjadi 0,50, berapa penyebut barunya? Kunci jawaban: 1/0,50 + (0,50/0,50)*0,5 = 2,0 + 0,5 = 2,5 (kehilangan panas melonjak 32,83/2,5 = 13,1 kali lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan konduksi melalui penopang mekanis (spacer) pipa dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan motivasi langsung pemasangan pelindung radiasi MLI di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas luar A_2 pada pembilang sementara penyebut dinormalisasi terhadap r_1/r_2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pelindung Radiasi (Radiation Shields) dan Permukaan Reradiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis cara menekan perpindahan kalor radiasi menggunakan pelindung radiasi tipis berlapis serta cara menyederhanakan permukaan adiabatik menjadi permukaan reradiasi.</p>

  <details>
  <summary><h3>A. Prinsip kerja satu pelindung radiasi antar pelat sejajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengurangan fluks panas radiasi ketika satu pelat tipis beremisivitas rendah (shield) disisipkan di antara dua pelat sejajar luas (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelindung tipis menambah dua resistansi permukaan dan satu resistansi ruang ke dalam rangkaian seri.</li>
    <li>Jika seluruh emisivitas sama (epsilon_1 = epsilon_2 = epsilon_s), total resistansi menjadi tepat dua kali lipat.</li>
    <li>Akibatnya, laju kalor turun menjadi tepat setengah (50 persen) dari kondisi tanpa pelindung.</li>
    <li>Jika emisivitas pelindung sangat kecil (epsilon_s = 0,04) dibanding dinding (epsilon = 0,80), penurunan bisa melampaui 95 persen!</li>
    <li>Temperatur pelindung dalam kesetimbangan berada di antara T_1 dan T_2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelindung radiasi memaksa foton melewati proses absorpsi dan emisi ulang bertingkat sehingga fluks panas terpangkas drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_1s = q''_s2 ; untuk epsilon sama: q''_dengan_1_pelindung = 0,5 * q''_tanpa_pelindung.</p>
  <ul>
    <li>Tulis resistansi total seri dengan pelindung.</li>
    <li>Bandingkan terhadap resistansi total tanpa pelindung.</li>
    <li>Hitung rasio q_shield / q_awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dua pelat sejajar (epsilon_1 = epsilon_2 = 0,80) disisipi 1 pelindung aluminium foil (epsilon_s = 0,05 di kedua sisi). Hitung rasio q''_shield / q''_tanpa. Kunci jawaban: Tanpa: penyebut = 1/0,8 + 1/0,8 - 1 = 1,5. Dengan shield: (1/0,8 + 1/0,05 - 1) + (1/0,05 + 1/0,8 - 1) = 20,25 + 20,25 = 40,5. Rasio = 1,5 / 40,5 = 0,037 (turun 96,3 persen!).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pelindung sangat tipis sehingga beda suhu antar kedua sisinya dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan langsung ke analisis N lapis pelindung kriogenik (MLI) di subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu pelindung selalu hanya memangkas panas 50 persen padahal bila beremisivitas rendah penurunannya jauh lebih besar.</p>
  </details>

  <details>
  <summary><h3>B. Pelindung radiasi N-lapis (MLI) pada sistem kriogenik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus umum N pelindung radiasi identik yang menunjukkan laju perpindahan kalor turun sebanding dengan 1 / (N + 1) (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk N pelindung identik dengan emisivitas seragam epsilon: q''_N = q''_0 / (N + 1).</li>
    <li>Contoh praktis: 10 lapis foil memangkas fluks hingga 1/11 (~9 persen); 30 lapis memangkas hingga ~3 persen.</li>
    <li>Dalam sistem nyata disebut Multi-Layer Insulation (MLI) pada tangki LNG, termos ruang angkasa, dan satelit.</li>
    <li>Antar lapisan MLI disisipkan kain tipis berkonduktivitas rendah (spacer) agar foil tidak saling bersentuhan konduktif.</li>
    <li>Evaluasi ekonomis: pengurangan tambahan per lapis makin kecil saat N sudah sangat besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus 1/(N+1) menjelaskan mengapa satelit dan tangki kriogenik dibungkus puluhan lapis foil perak atau aluminized Mylar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_N = q''_0 / (N + 1) (untuk semua permukaan beremisivitas sama).</p>
  <ul>
    <li>Tentukan faktor reduksi yang diinginkan (q_target / q_0).</li>
    <li>Hitung N = (q_0 / q_target) - 1.</li>
    <li>Periksa kebutuhan vakum dan spacer agar konduksi antar lapis tetap kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Berapa lapis pelindung identik yang dibutuhkan untuk menekan kehilangan panas radiasi hingga menjadi 1/16 dari nilai awalnya? Kunci jawaban: N + 1 = 16 sehingga N = 15 lapis pelindung.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku ideal bila tidak ada kontak konduktif antar lapisan dan ruang di antaranya bervakum tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan perancangan kriogenik Bab 10 dengan praktik insulasi industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 1/N alih-alih 1/(N+1) sehingga salah hitung satu lapisan.</p>
  </details>

  <details>
  <summary><h3>C. Permukaan reradiasi (adiabatik) pada ruang 3 permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan laju pertukaran kalor antara dua permukaan (1 dan 2) di dalam ruang tertutup yang dinding ketiganya (R) bersifat adiabatik atau terisolasi sempurna (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi permukaan reradiasi: q_R = 0 sehingga J_R = E_bR = sigma * T_R^4.</li>
    <li>Sifat luar biasa: emisivitas dinding reradiasi epsilon_R TIDAK memengaruhi laju panas maupun suhu T_R!</li>
    <li>Rangkaian listrik menyederhana menjadi cabang paralel antara R_{12} dan (R_{1R} + R_{R2}).</li>
    <li>Rumus total: q_1 = -q_2 = sigma (T_1^4 - T_2^4) / [ R_s1 + ( 1/R_{12} + 1/(R_{1R}+R_{R2}) )^-1 + R_s2 ].</li>
    <li>Temperatur dinding reradiasi T_R ditentukan langsung dari hukum pembagi tegangan antara J_1 dan J_2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinding tungku berisolasi baik bertindak sebagai permukaan reradiasi yang memantulkan ulang panas antara pemanas dan benda kerja tanpa menyerap energi bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_R = 0 -> J_R = sigma T_R^4 = [ J_1 / R_{1R} + J_2 / R_{R2} ] / [ 1/R_{1R} + 1/R_{R2} ].</p>
  <ul>
    <li>Identifikasi permukaan yang terisolasi baik (q_R = 0).</li>
    <li>Hitung resistansi ruang paralel-seri antara J_1 dan J_2.</li>
    <li>Selesaikan q_1 dan kemudian cari T_R dari pembagi potensial J_R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika dinding refraktori sebuah tungku bertindak sebagai permukaan reradiasi sempurna, apakah mengecat dinding tersebut untuk menaikkan emisivitasnya akan memperbesar laju pemanasan benda kerja? Kunci jawaban: Tidak, karena q_R = 0 sehingga arus panas tidak melewati resistansi permukaan R_sR.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bila kehilangan konduksi melalui isolasi dinding dan konveksi dalam ruang dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mempercepat perhitungan oven, tungku pemanas baja, dan pemanggang industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung resistansi permukaan R_sR dan memasukkannya ke rangkaian seri padahal q_R = 0.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan temperatur pelindung dan suhu permukaan reradiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung temperatur kesetimbangan pelindung radiasi T_s dan dinding reradiasi T_R menggunakan pangkat empat temperatur rata-rata berbobot (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk pelat sejajar identik dengan satu pelindung simetris: T_s^4 = (T_1^4 + T_2^4) / 2.</li>
    <li>Perhatikan: T_s BUKAN rata-rata aritmetika (T_1 + T_2)/2 karena sifat non-linier T^4.</li>
    <li>T_s selalu sedikit lebih tinggi daripada rata-rata linier (T_1 + T_2)/2.</li>
    <li>Contoh: untuk T_1 = 800 K dan T_2 = 300 K, T_s^4 = (4,096e11 + 8,1e9)/2 -> T_s = 676 K (jauh di atas 550 K!).</li>
    <li>Aplikasi: penting untuk memastikan suhu pelindung tidak melampaui titik leleh material.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ketergantungan pangkat empat, temperatur pelindung radiasi jauh lebih dekat kepada dinding yang panas daripada dinding yang dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_s = [ (T_1^4 + T_2^4) / 2 ]^(1/4) (kasus pelat simetris identik).</p>
  <ul>
    <li>Hitung T_1^4 dan T_2^4 dalam satuan Kelvin.</li>
    <li>Ambil rata-rata berbobot sesuai rasio resistansi seri kedua sisi.</li>
    <li>Tarik akar pangkat empat untuk memperoleh T_s dalam Kelvin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung T_s untuk pelindung radiasi simetris di antara dinding 1000 K dan dinding 400 K. Kunci jawaban: T_s = [ (1000^4 + 400^4) / 2 ]^(1/4) = [ (1e12 + 2,56e10) / 2 ]^(1/4) = (5,128e11)^(1/4) = 846 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tepat bila kedua sisi pelindung memiliki resistansi seri total yang identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi informasi desain krusial untuk pemilihan material pelindung termal knalpot dan turbin.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir suhu pelindung sebagai (1000+400)/2 = 700 K sehingga meleset hampir 150 K dari kenyataan.</p>
  </details>

  <details>
  <summary><h3>E. Pelindung radiasi silinder konsentris dan aplikasi knalpot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh penempatan satu selubung tipis radiasi di antara pipa panas dalam (D_1) dan selubung luar (D_2) termasuk peran radius pelindung D_s (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian seri terdiri atas 4 resistansi permukaan dan 2 resistansi ruang (antara 1-s dan s-2).</li>
    <li>Menempatkan pelindung dekat dengan pipa panas meningkatkan resistansi sisi dalam tetapi menurunkan rasio A_s/A_2.</li>
    <li>Aplikasi praktis: heat shield pada sistem knalpot mobil dan turbin gas untuk melindungi komponen sekitar.</li>
    <li>Pada knalpot terbuka, konveksi alami di celah udara juga membantu membuang panas bersama pelindung radiasi.</li>
    <li>Pemeriksaan suhu: pastikan suhu permukaan luar pelindung aman terhadap kabel atau plastik di dekatnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelindung radiasi silindris adalah solusi ringan dan murah untuk menjaga komponen sensitif di dekat pipa knalpot bersuhu ratusan derajat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_tot = (1-e1)/(e1 A1) + 1/A1 + (1-es1)/(es1 As) + (1-es2)/(es2 As) + 1/As + (1-e2)/(e2 A2).</p>
  <ul>
    <li>Hitung luas per satuan panjang A_1, A_s, dan A_2.</li>
    <li>Susun keenam resistansi seri secara berurutan.</li>
    <li>Hitung laju kalor dan temperatur pelindung T_s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa pelindung radiasi knalpot otomotif biasanya dibuat berjarak beberapa milimeter dengan celah udara terbuka, bukan menempel langsung pada pipa knalpot? Kunci jawaban: Jika menempel langsung, panas berpindah cepat lewat konduksi; celah udara memutus jalur konduksi sehingga pelindung memotong radiasi secara efektif sekaligus didinginkan aliran udara.</p>

  <h4>Batas Cakupan</h4>
  <p>Model radiasi murni mengabaikan konveksi udara dalam celah yang perlu ditambah bila celah tidak vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus konsentris Bab 10 dengan variasi desain industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan silinder konsentris berpelindung memakai rumus pelat sejajar bila diameter D_s jauh berbeda dari D_1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pertukaran Radiasi Permukaan N-Komponen (Metode Matriks)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeneralisasi metode jaringan radiasi menjadi sistem aljabar linier matriks A x = b untuk menyelesaikan ruang tertutup dengan banyak permukaan (N >= 4).</p>

  <details>
  <summary><h3>A. Formulasi umum sistem persamaan radiositas N permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis sistem N persamaan linier untuk mencari radiositas J_1 sampai J_N pada ruang tertutup berpermukaan N dengan temperatur diketahui (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca untuk permukaan i dengan temperatur T_i diketahui: [ epsilon_i / (1 - epsilon_i) ] * (E_bi - J_i) = sum(j=1..N) F_{i->j} (J_i - J_j).</li>
    <li>Jika fluks panas q''_i diketahui (bukan T_i): q''_i = sum(j=1..N) F_{i->j} (J_i - J_j).</li>
    <li>Susun dalam bentuk matriks [C] {J} = {b}.</li>
    <li>Setiap baris i memiliki entri diagonal positif kuat (dominan diagonal).</li>
    <li>Sifat dominan diagonal menjamin matriks selalu invertibel dan stabil secara numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi matriks membebaskan insinyur dari batasan rangkaian tiga permukaan sehingga tungku kotak 6 sisi atau ruang kompleks dapat diselesaikan langsung di komputer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_i = [ epsilon_i / (1-epsilon_i) ] (E_bi - J_i) = sum_{j=1}^{N} F_{i->j} (J_i - J_j).</p>
  <ul>
    <li>Klasifikasikan setiap permukaan: kondisi batas T_i atau kondisi batas q''_i.</li>
    <li>Tulis matriks koefisien C dan vektor ruas kanan b.</li>
    <li>Selesaikan sistem linier untuk mendapatkan vektor J.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk suatu permukaan yang fluks panasnya q''_i diketahui sama dengan 0 (adiabatik), bagaimana bentuk persamaan baris ke-i? Kunci jawaban: sum_{j=1..N} F_{i->j} (J_i - J_j) = 0, atau J_i = sum_{j=1..N} F_{i->j} J_j.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib memenuhi syarat ruang tertutup (sum F_{ij} = 1) dan asumsi difus abu-abu.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada skrip numerik Python di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda negatif pada suku luar diagonal matriks koefisien sehingga neraca energi gagal menutup ke nol.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan kondisi batas campuran (T dan q diketahui)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan permukaan dengan temperatur T diketahui dan permukaan dengan fluks q'' diketahui (seperti dinding adiabatik atau pemanas listrik) dalam satu sistem matriks (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: selesaikan vektor radiositas J dari seluruh N persamaan.</li>
    <li>Langkah 2: untuk permukaan yang T_i-nya diketahui, hitung fluks bersih q''_i = [epsilon_i/(1-epsilon_i)] (E_bi - J_i).</li>
    <li>Langkah 3: untuk permukaan yang q''_i-nya diketahui, hitung temperatur permukaannya T_i = [ (J_i + ((1-epsilon_i)/epsilon_i) q''_i) / sigma ]^(1/4).</li>
    <li>Langkah 4: verifikasi konservasi energi global: sum A_i q''_i = 0.</li>
    <li>Keunggulan: sangat fleksibel untuk memodelkan tungku industri yang mencampur dinding bersuhu tetap, pemanas berdaya tetap, dan isolasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu proses inversi matriks secara otomatis menyelesaikan sekaligus baik daya pendingin yang diperlukan maupun suhu permukaan pemanas yang belum diketahui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_i = [ (J_i + ((1 - epsilon_i) / epsilon_i) * q''_i) / sigma ]^(1/4).</p>
  <ul>
    <li>Pastikan semua masukan fluks dalam satuan W/m^2.</li>
    <li>Selesaikan vektor radiositas J terlebih dahulu.</li>
    <li>Hitung besaran pasangan (q'' atau T) dan cek total sum(A_i q''_i) = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Suatu pemanas listrik (epsilon = 0,90) memancarkan fluks bersih q'' = 10.000 W/m^2 dan memiliki radiositas hasil matriks J = 20.000 W/m^2. Hitung temperatur T pemanas. Kunci jawaban: E_b = 20000 + (0,1/0,9)*10000 = 21.111 W/m^2; T = (21111 / 5,67e-8)^(1/4) = 781 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika epsilon_i = 1 (benda hitam), gunakan hubungan langsung J_i = sigma T_i^4.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada pemodelan ruang bakar dan oven konveyor industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai q_i total [W] alih-alih fluks q''_i [W/m^2] pada persamaan permukaan.</p>
  </details>

  <details>
  <summary><h3>C. Memperlakukan bukaan ruang sebagai benda hitam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan jendela, lubang pengamat, atau pintu tungku yang terbuka ke ruangan besar sebagai permukaan imajiner benda hitam (epsilon = 1) bersuhu lingkungan (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas bukaan A_lubang menutup celah sehingga aturan sum F_{ij} = 1 kembali terpenuhi.</li>
    <li>Radiasi dari luar yang masuk lewat bukaan dianggap berasal dari benda hitam bersuhu T_surr (J_bukaan = sigma T_surr^4).</li>
    <li>Radiasi dari dalam yang keluar lewat bukaan dianggap terserap seluruhnya (epsilon_bukaan = 1).</li>
    <li>Dapat dipakai untuk menghitung rugi radiasi tungku lewat lubang intip.</li>
    <li>Jika ruangan luar jauh lebih dingin dari tungku, bukaan berperan sebagai penyerap energi besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menganggap bukaan sebagai benda hitam imajiner menutup setiap rongga terbuka sehingga metode jaringan radiasi tetap dapat diterapkan tanpa pengecualian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Permukaan bukaan: epsilon = 1 ; J_bukaan = E_b(T_surr) = sigma * T_surr^4.</p>
  <ul>
    <li>Tutup bukaan dengan bidang imajiner datar.</li>
    <li>Tetapkan epsilon = 1 dan temperatur sama dengan suhu ruangan luar.</li>
    <li>Masukkan sebagai satu permukaan tambahan dalam matriks.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Lubang intip tungku (A = 0,01 m^2, T_tungku = 1300 K) terbuka ke ruangan T_surr = 300 K. Perkirakan kehilangan panas radiasi maksimumnya. Kunci jawaban: q = 0,01 * 5,67e-8 * (1300^4 - 300^4) = 0,01 * 5,67e-8 * 2,848e12 = 1615 W.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi akurat bila ukuran ruangan luar jauh lebih besar dari bukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan analisis kehilangan energi pintu oven industri dan rongga kolektor surya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bukaan sehingga jumlah faktor pandang dinding dalam menjadi kurang dari 1.</p>
  </details>

  <details>
  <summary><h3>D. Validasi numerik: uji kesetimbangan dan sum energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan dua pemeriksaan cepat wajib setiap kali menyelesaikan matriks radiasi: uji isotermal (bila semua T sama maka semua q = 0) dan uji konservasi total sum A_i q''_i = 0 (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (sum faktor pandang): tiap baris matriks F harus berjumlah 1,000 +/- 1e-4.</li>
    <li>Uji 2 (resiprositas): selisih |A_i F_{ij} - A_j F_{ji}| harus mendekati nol.</li>
    <li>Uji 3 (uji isotermal): jika seluruh T disamakan ke 500 K, output seluruh J wajib sama dengan sigma*500^4 dan seluruh q = 0.</li>
    <li>Uji 4 (kekekalan total): penjumlahan seluruh daya sum(q_i) wajib bernilai nol.</li>
    <li>Kedua uji terakhir langsung mendeteksi salah ketik tanda minus atau faktor luas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji isotermal adalah jaring pengaman paling sederhana namun ampuh untuk menjamin skrip komputer radiasi bebas bug aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji isotermal: T_1 = T_2 = ... = T_N -> semua q_i = 0 dan semua J_i = E_b.</p>
  <ul>
    <li>Periksa jumlah tiap baris matriks F.</li>
    <li>Jalankan kasus uji semua temperatur sama.</li>
    <li>Verifikasi bahwa sum(q_i) mendekati nol pada kasus kerja nyata.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada skrip 4 permukaan, hasil perhitungan Anda memberi q_1 = 500 W, q_2 = -200 W, q_3 = -180 W, q_4 = -50 W. Apa kesimpulan Anda? Kunci jawaban: Total sum q_i = +70 W (tidak nol!), artinya ada galat pada matriks F, resiprositas, atau persamaan neraca.</p>

  <h4>Batas Cakupan</h4>
  <p>Galat pembulatan kecil di bawah 0,1 persen wajar akibat angka desimal faktor pandang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar verifikasi sebelum hasil dipakai dalam desain rekayasa Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai hasil perangkat lunak tanpa memeriksa kekekalan energi global.</p>
  </details>

  <details>
  <summary><h3>E. Contoh konseptual tungku industri 4 permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur pemodelan tungku kotak industri yang terdiri dari lantai benda kerja, elemen pemanas atas, dinding samping refraktori adiabatik, dan pintu terbuka (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan 1 (pemanas atas): T_1 atau q_1 diketahui.</li>
    <li>Permukaan 2 (benda kerja di lantai): T_2 diketahui (menerima kalor).</li>
    <li>Permukaan 3 (dinding samping + belakang terisolasi): q_3 = 0 (reradiasi).</li>
    <li>Permukaan 4 (bukaan pintu atau lingkungan): epsilon_4 = 1, T_4 = T_surr.</li>
    <li>Dengan 4 persamaan matriks, kita langsung memperoleh kebutuhan daya pemanas q_1 dan efisiensi termal tungku eta = (-q_2) / q_1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memecah sebuah tungku nyata menjadi empat permukaan fungsional mengubah sistem termal rumit menjadi model desain yang akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi pemanasan radiatif tungku: eta = |q_benda_kerja| / q_pemanas.</p>
  <ul>
    <li>Identifikasi batas fungsional utama tungku.</li>
    <li>Tentukan kondisi batas T atau q tiap permukaan.</li>
    <li>Selesaikan sistem 4x4 dan hitung efisiensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika tungku menyerap daya pemanas q_1 = 10 kW, kehilangan melalui pintu q_4 = -1,5 kW, dan sisa kalor ke benda kerja, berapa efisiensi radiatifnya? Kunci jawaban: q_2 = -(10 - 1,5) = -8,5 kW; eta = 8,5 / 10 = 85 persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi nyata lebih rendah jika ditambah kerugian konduksi dinding dan pemanasan udara infiltrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori matriks dengan perancangan peralatan industri sebenarnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kehilangan panas lewat celah pintu terbuka pada tungku bersuhu tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pertukaran Radiasi Gabungan Konduksi dan Konveksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan radiasi dengan konduksi dan konveksi pada permukaan yang mengalami beberapa mode perpindahan kalor sekaligus melalui persamaan neraca energi non-linier.</p>

  <details>
  <summary><h3>A. Neraca energi permukaan multimode (non-linier)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis persamaan neraca energi stasioner di permukaan yang mengalami konduksi dari dalam, konveksi ke fluida, dan radiasi ke lingkungan sekaligus (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan keseimbangan: q''_konduksi = q''_konveksi + q''_radiasi.</li>
    <li>Bentuk eksplisit: k (T_b - T_s) / L = h (T_s - T_inf) + epsilon sigma (T_s^4 - T_surr^4).</li>
    <li>Sifat non-linier akibat suku T_s^4 sehingga umumnya diselesaikan secara iteratif atau numerik.</li>
    <li>Perhatian arah tanda: pastikan semua suku memiliki konvensi masuk = keluar yang konsisten.</li>
    <li>Contoh paling sering ditemui: dinding atap terkena matahari, pipa berinsulasi di luar ruangan, dan dinding tungku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dunia nyata, radiasi hampir tidak pernah berdiri sendiri; kesetimbangan suhu permukaan selalu hasil tarik-menarik bersama konduksi dan konveksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>k (T_b - T_s) / L = h (T_s - T_inf) + epsilon sigma (T_s^4 - T_surr^4).</p>
  <ul>
    <li>Gambar volume atur tipis tepat di permukaan.</li>
    <li>Tandai semua fluks energi masuk dan keluar.</li>
    <li>Selesaikan temperatur permukaan T_s dalam Kelvin secara iteratif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Suatu dinding menerima konduksi konstan 150 W/m^2 dari dalam ruangan. Di sisi luar, konveksi membuang 90 W/m^2. Berapa fluks yang harus dibuang radiasi? Kunci jawaban: q''_rad = 150 - 90 = 60 W/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Kondisi stasioner; untuk transien tambahkan suku kapasitas termal rho c V dT/dt.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode utama menyelesaikan kasus atap surya dan pipa panas di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persamaan kuartik T_s^4 memakai suhu Celcius alih-alih Kelvin.</p>
  </details>

  <details>
  <summary><h3>B. Penyelesaian iteratif suhu permukaan dengan h_r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode iterasi substitusi berurutan menggunakan koefisien radiasi terlinierisasi h_r untuk menemukan suhu permukaan T_s dengan konvergensi cepat (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: tebak nilai awal T_s.</li>
    <li>Langkah 2: hitung h_r = epsilon sigma (T_s + T_surr) (T_s^2 + T_surr^2).</li>
    <li>Langkah 3: selesaikan persamaan linier untuk T_s baru = [ (k/L) T_b + h T_inf + h_r T_surr ] / [ k/L + h + h_r ].</li>
    <li>Langkah 4: ulangi 2 sampai 4 kali hingga selisih T_s baru dan lama di bawah 0,1 K.</li>
    <li>Metode ini sangat stabil dan mudah dijalankan dengan kalkulator saku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah suku T^4 menjadi h_r menjadikan persamaan non-linier mudah diselesaikan dengan tangan hanya dalam beberapa iterasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_s,baru = [ U_k T_b + h T_inf + h_r T_surr ] / (U_k + h + h_r).</p>
  <ul>
    <li>Buat tebakan awal T_s yang masuk akal di antara T_b dan T_inf.</li>
    <li>Hitung h_r dan nilai T_s baru.</li>
    <li>Periksa konvergensi |T_s,baru - T_s,lama| < 0,1 K.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada satu langkah iterasi, U_k = 2, h = 8, h_r = 5 W/m^2 K, dengan T_b = 350 K dan T_inf = T_surr = 300 K. Hitung T_s baru. Kunci jawaban: (2*350 + 8*300 + 5*300) / (2+8+5) = (700 + 3900) / 15 = 306,7 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan seluruh temperatur menggunakan Kelvin ketika menghitung h_r.</p>

  <h4>Keterkaitan</h4>
  <p>Juga berlaku untuk menyelesaikan suhu bola termokopel di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai h_r pada iterasi berikutnya ketika tebakan awal T_s meleset jauh.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan suhu udara T_inf dan suhu langit T_sky</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kehilangan panas radiasi permukaan luar bangunan ke langit malam yang suhu radiatif efektifnya T_sky jauh lebih dingin daripada suhu udara T_inf (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langit malam yang cerah memiliki temperatur efektif radiasi T_sky sekitar 10 sampai 30 K lebih rendah daripada T_udara.</li>
    <li>Persamaan neraca permukaan atap tanpa matahari: h (T_s - T_inf) + epsilon sigma (T_s^4 - T_sky^4) = q''_konduksi.</li>
    <li>Akibatnya, permukaan mobil atau atap di malam cerah bisa membeku walaupun suhu udara masih di atas 0 C!</li>
    <li>Pada malam berawan, T_sky mendekati T_inf karena awan memancarkan kembali radiasi inframerah.</li>
    <li>Aplikasi langsung: pendinginan radiatif pasif (radiative cooling) untuk gedung hemat energi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membedakan suhu radiatif langit T_sky dari suhu udara sekitar menjelaskan fenomena embun beku pagi hari di padang terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_rad,langit = epsilon sigma (T_s^4 - T_sky^4) ; T_sky < T_inf (malam cerah).</p>
  <ul>
    <li>Gunakan data atmosfer atau kelembapan untuk estimasi T_sky.</li>
    <li>Pisahkan suku konveksi (T_inf) dan radiasi (T_sky).</li>
    <li>Selesaikan suhu permukaan T_s secara iteratif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat atap datar (epsilon = 0,90) menghadap langit malam cerah T_sky = 260 K sementara udara tenang bersuhu T_inf = 285 K. Bila h = 5 W/m^2 K, apakah suhu pelat berada di atas atau di bawah 285 K? Kunci jawaban: Di bawah 285 K, karena radiasi ke langit dingin menarik kalor keluar sehingga konveksi udara harus berbalik masuk menghangatkan pelat.</p>

  <h4>Batas Cakupan</h4>
  <p>T_sky sangat bergantung pada kelembapan udara dan tutupan awan.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan analisis kolektor surya dan selubung bangunan di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan T_surr = T_inf pada atap terbuka di malam hari cerah.</p>
  </details>

  <details>
  <summary><h3>D. Gabungan radiasi dan konveksi pada pipa uap berinsulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kehilangan panas gabungan konveksi alami dan radiasi dari permukaan luar isolasi pipa uap panas di dalam ruang pabrik (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan luar isolasi (aluminium cladding vs jaket kain/kertas): beda emisivitas drastis!</li>
    <li>Aluminium cladding mengilap (epsilon ~ 0,08) memiliki h_r ~ 0,5 W/m^2 K.</li>
    <li>Jaket kain/cat matte (epsilon ~ 0,90) memiliki h_r ~ 5,5 W/m^2 K (sebanding dengan konveksi alami h_c!).</li>
    <li>Rangkaian termal: T_uap -> R_konduksi_isolasi -> T_s -> (R_konv paralel R_rad) -> T_ruang.</li>
    <li>Pemilihan cladding aluminium mengilap sekaligus menurunkan suhu luar? Hati-hati: menurunkan h_r justru menaikkan T_s tetapi menurunkan total rugi kalor!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan aluminium tipis pada isolasi pipa memangkas kehilangan panas total namun sedikit menaikkan suhu sentuh permukaan luarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q_tot = (T_uap - T_ruang) / [ R_isolasi + 1 / ((h_c + h_r) A_s) ].</p>
  <ul>
    <li>Hitung R_konduksi isolasi dan konveksi alami h_c.</li>
    <li>Hitung h_r sesuai emisivitas jaket luar.</li>
    <li>Selesaikan T_s dan total q_tot secara iteratif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pipa luar berisolasi kehilangan 40 W/m lewat konveksi alami (h_c = 5 W/m^2 K) dan menggunakan jaket matte (h_r = 5 W/m^2 K). Jika jaket diganti aluminium mengilap (h_r = 0,5 W/m^2 K), bagaimana kecenderungan suhu permukaan luar T_s? Kunci jawaban: T_s naik sedikit karena tahanan permukaan luar membesar, namun kehilangan panas total q_tot turun.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa batas keselamatan suhu sentuh kulit pekerja (umumnya di bawah 60 C).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik interaksi tahanan seri-paralel antara konduksi, konveksi, dan radiasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengganti jaket isolasi dengan aluminium mengilap pasti menurunkan suhu sentuh permukaan.</p>
  </details>

  <details>
  <summary><h3>E. Efek radiasi pada pelat pendingin elektronik di ruang hampa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas radiator sirip yang dibutuhkan untuk membuang daya panas elektronik Q di ruang angkasa tanpa konveksi (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di ruang hampa tidak ada udara, sehingga h_c = 0 dan satu-satunya pembuang panas adalah radiasi.</li>
    <li>Persamaan dasar: Q = epsilon * sigma * A_rad * (T_s^4 - T_ruang^4).</li>
    <li>Jika radiator dua sisi menghadap angkasa dalam (T_ruang ~ 3 K): A_eff = 2 A_satu_sisi.</li>
    <li>Pelapisan radiator ruang angkasa memilih cat putih keramik (alpha_surya kecil, epsilon_IR tinggi).</li>
    <li>Evaluasi bobot radiator: makin rendah suhu kerja elektronik T_s yang dituntut, makin besar luas radiator (sebanding T_s^-4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian termal satelit sepenuhnya dikuasai hukum Stefan-Boltzmann, menjadikan luas dan sifat optik radiator sebagai faktor penentu massa misi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_rad = Q / [ epsilon * sigma * (T_s^4 - T_surr^4) ].</p>
  <ul>
    <li>Tentukan daya panas maksimum Q dan batas suhu T_s.</li>
    <li>Kurangkan panas radiasi matahari yang terserap.</li>
    <li>Hitung luas A_rad = Q_net / (epsilon sigma T_s^4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Elektronik satelit membuang Q = 200 W pada suhu kerja T_s = 320 K ke angkasa dalam (T_surr ~ 0 K). Jika epsilon = 0,90, hitung luas radiator yang diperlukan. Kunci jawaban: A_rad = 200 / (0,90 * 5,67e-8 * 320^4) = 200 / 535,1 = 0,374 m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perlu dikoreksi bila ada panas radiasi matahari datang yang diserap radiator.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran dominan T^4 dalam perancangan ruang angkasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan panas matahari datang yang mengurangi kapasitas buang bersih radiator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Pengukuran Termokopel Akibat Radiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan neraca energi konveksi-radiasi pada bola sensor termokopel yang terpapar dinding panas atau dingin untuk menghitung dan meminimalkan galat pembacaan suhu gas.</p>

  <details>
  <summary><h3>A. Mekanisme fisik galat radiasi pada sensor termokopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa termokopel yang diletakkan di aliran gas panas dalam saluran berdinding dingin membaca suhu lebih rendah dari suhu gas sebenarnya (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor mencapai kesetimbangan saat kalor konveksi dari gas sama dengan kalor radiasi ke dinding.</li>
    <li>Persamaan kesetimbangan: h (T_g - T_t) = epsilon * sigma * (T_t^4 - T_w^4).</li>
    <li>Jika T_w < T_g, sensor memancarkan kalor ke dinding sehingga T_t selalu berada di antara T_w dan T_g.</li>
    <li>Makin besar koefisien konveksi h (kecepatan gas tinggi atau bola sensor kecil), makin kecil galat radiasi.</li>
    <li>Makin kecil emisivitas sensor epsilon (misal berlapis perak/emas), makin kecil pula galat radiasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Termokopel selalu melaporkan suhunya sendiri, bukan suhu gas; perbedaan di antara keduanya murni akibat pertukaran radiasi dengan dinding sekitar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_g - T_t = [ epsilon * sigma / h ] * (T_t^4 - T_w^4).</p>
  <ul>
    <li>Catat pembacaan termokopel T_t dan suhu dinding T_w dalam Kelvin.</li>
    <li>Evaluasi h aliran di sekitar bola sensor (korelasi bola).</li>
    <li>Hitung koreksi delta T = (epsilon sigma / h)(T_t^4 - T_w^4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Termokopel membaca T_t = 500 K di dalam saluran berdinding T_w = 350 K dengan h = 50 W/m^2 K dan epsilon = 0,80. Hitung suhu gas sebenarnya T_g. Kunci jawaban: T_g - 500 = (0,80*5,67e-8/50) * (500^4 - 350^4) = 9,072e-10 * (4,749e10) = 43,1 K; sehingga T_g = 543,1 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan konduksi sepanjang kawat termokopel (asumsi kawat cukup panjang dan tipis).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi paling klasik dari neraca konveksi-radiasi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pembacaan termokopel langsung akurat pada aliran gas buang suhu tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung koreksi suhu gas dengan korelasi konveksi bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien konveksi h pada bola termokopel menggunakan korelasi Whitaker atau Ranz-Marshall untuk menentukan besarnya galat radiasi secara kuantitatif (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang karakteristik bola termokopel adalah diameternya D.</li>
    <li>Korelasi sederhana gas (Ranz-Marshall): Nu_D = 2 + 0,6 Re_D^0,5 Pr^(1/3).</li>
    <li>Nilai h = Nu_D * k_g / D.</li>
    <li>Karena h berbanding terbalik terhadap sqrt(D), memperkecil diameter sensor secara drastis menaikkan h.</li>
    <li>Sifat fluida gas dievaluasi pada temperatur film rata-rata T_f = (T_t + T_g) / 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin kecil diameter kawat dan bola termokopel, semakin erat sensor tersebut terikat secara termal kepada gas dan semakin kebal terhadap gangguan radiasi dinding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nu_D = 2 + 0,6 * Re_D^0,5 * Pr^(1/3) ; h = Nu_D * k_g / D.</p>
  <ul>
    <li>Hitung Re_D memakai kecepatan gas dan diameter bola sensor.</li>
    <li>Hitung Nu_D lalu h.</li>
    <li>Substitusi h ke rumus koreksi radiasi subbab A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila diameter bola termokopel diperkecil menjadi 1/4 ukuran semula pada aliran lambat (dominasi suku sqrt(Re)), bagaimana perubahan galat radiasi kira-kira? Kunci jawaban: h naik sekitar sqrt(4) = 2 kali lipat, sehingga galat radiasi terpangkas menjadi setengahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi gas transparan (udara, N2, gas pembakaran tipis).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi perpindahan kalor konveksi eksternal ke radiasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter pipa saluran D_pipa alih-alih diameter bola sensor D_sensor.</p>
  </details>

  <details>
  <summary><h3>C. Desain pelindung radiasi termokopel (radiation shield)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan silinder konsentris beremisivitas rendah di sekeliling sensor termokopel (shielded thermocouple) agar suhu efektif yang dilihat sensor mendekati suhu gas (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelindung berlubang membiarkan gas mengalir bebas menyentuh sensor sambil memblokir garis pandang ke dinding dingin.</li>
    <li>Suhu pelindung T_s berada jauh lebih dekat ke T_g daripada ke T_w.</li>
    <li>Dua persamaan kesetimbangan serentak: satu untuk sensor dan satu untuk pelindung.</li>
    <li>Mengurangi galat radiasi secara dramatis dari puluhan derajat menjadi kurang dari 1-2 derajat.</li>
    <li>Contoh industri: probe suhu turbin gas dan cerobong asap (flue gas).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menempatkan selubung pelindung tipis di sekitar termokopel memaksa sensor bertukar radiasi dengan benda panas di dekatnya, bukan dengan dinding dingin yang jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sensor: h_t (T_g - T_t) = e_t sigma (T_t^4 - T_s^4).</p>
  <ul>
    <li>Tulis neraca energi bola sensor terhadap pelindung.</li>
    <li>Tulis neraca energi pelindung terhadap gas dan dinding.</li>
    <li>Selesaikan sistem dua persamaan non-linier untuk T_t dan T_s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa pelindung radiasi termokopel harus dibuka di kedua ujungnya sejajar arah aliran gas? Kunci jawaban: Agar aliran gas tetap melintasi bola sensor dengan kecepatan tinggi sehingga konveksi h_t tetap besar dan tidak menjadi udara stagnan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelindung sebaiknya dibuat tipis agar cepat mengikuti perubahan suhu transien.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep pelindung radiasi Bab 11 ke instrumen pengukuran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup rapat ujung pelindung sehingga aliran gas di sekitar sensor terhenti.</p>
  </details>

  <details>
  <summary><h3>D. Galat terbalik: gas dingin di dalam saluran berdinding panas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kasus kebalikan ketika gas dingin mengalir melalui pipa atau tungku berdinding panas sehingga termokopel membaca suhu lebih tinggi dari sebenarnya (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila T_w > T_g, radiasi bersih mengalir masuk dari dinding ke bola sensor.</li>
    <li>Bola sensor membuang kelebihan panas itu ke gas melalui konveksi.</li>
    <li>Tanda koreksi tetap memakai rumus sama: T_t > T_g sehingga T_g - T_t bernilai negatif.</li>
    <li>Contoh nyata: mengukur suhu udara pasokan di dekat elemen pemanas oven atau pemanas ruang bakar.</li>
    <li>Tindakan pencegahan identik: kurangi epsilon, perkecil D, naikkan h, atau tambah shield.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah galat radiasi selalu menarik pembacaan sensor mendekati suhu dinding saluran yang dilihatnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_w > T_g -> T_g < T_t < T_w.</p>
  <ul>
    <li>Bandingkan T_w dengan T_t.</li>
    <li>Hitung suku epsilon sigma (T_t^4 - T_w^4) / h beserta tandanya.</li>
    <li>Tambahkan ke T_t untuk memperoleh T_g.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Udara dingin mengalir melalui saluran berdinding T_w = 600 K. Termokopel membaca T_t = 340 K (h = 40 W/m^2 K, epsilon = 0,85). Hitung T_g. Kunci jawaban: T_g - 340 = (0,85*5,67e-8/40)*(340^4 - 600^4) = 1,205e-9 * (-1,162e11) = -140 K; sehingga T_g = 200 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan tanda minus dijaga konsisten dari T_t^4 - T_w^4.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus saluran dingin di subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu mengurangkan koreksi positif tanpa melihat apakah T_w lebih panas atau lebih dingin dari T_t.</p>
  </details>

  <details>
  <summary><h3>E. Strategi praktis meminimalkan galat radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat tuas desain konkret untuk menekan galat pengukuran suhu gas akibat radiasi hingga di bawah batas toleransi instrumen (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tuas 1: gunakan kawat dan sambungan termokopel sekecil mungkin (memperbesar h).</li>
    <li>Tuas 2: gunakan selubung logam mengilap atau berlapis emas/perak (memperkecil epsilon).</li>
    <li>Tuas 3: naikkan kecepatan aliran gas di sekitar ujung probe (suction pyrometer).</li>
    <li>Tuas 4: pasang satu atau beberapa pelindung radiasi konsentris.</li>
    <li>Kombinasi probe hisap (suction pyrometer) menjadi standar emas pengujian boiler dan kiln semen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat tuas desain secara langsung menekan rasio (epsilon / h) yang mengendalikan besarnya galat radiasi termokopel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor kepekaan galat: (epsilon / h).</p>
  <ul>
    <li>Evaluasi estimasi galat tanpa perbaikan.</li>
    <li>Pilih kombinasi tuas yang paling sesuai kondisi operasi gas.</li>
    <li>Terapkan koreksi numerik bila galat sisa masih signifikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Seorang teknisi mengganti termokopel kawat tebal teroksidasi (epsilon = 0,80, h = 25) dengan probe bersih kecil (epsilon = 0,20, h = 100). Berapa persen galat radiasinya berkurang? Kunci jawaban: Rasio baru/lama = (0,20/100) / (0,80/25) = 0,002 / 0,032 = 0,0625 (galat turun 93,75 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada gas berjelaga kotor, menjaga permukaan probe tetap mengilap sulit sehingga pelindung aktif lebih diandalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan langsung teknisi pengujian termal dan instrumentasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek penuaan/jelaga yang menaikkan emisivitas probe seiring waktu operasi.</p>
  </details>

  <details>
  <summary><h3>F. Studi numerik galat pembacaan pada saluran gas buang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan perbandingan langsung hasil koreksi galat radiasi terhadap suhu gas sesungguhnya pada berbagai nilai kecepatan aliran gas buang (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada v = 1 m/s (aliran lambat), h kecil sehingga galat dapat menembus 50 sampai 100 K.</li>
    <li>Pada v = 20 m/s (aliran cepat), h melonjak naik sehingga galat menyusut di bawah 15 K.</li>
    <li>Jika T_g = 900 K dan T_w = 500 K, perbedaan nilai T_t yang tidak dikoreksi menyebabkan salah hitung efisiensi pembakaran boiler.</li>
    <li>Pentingnya mencantumkan asumsi suhu dinding T_w saat melaporkan data pengujian lapangan.</li>
    <li>Verifikasi sensitivitas terhadap variasi emisivitas epsilon dari 0,5 hingga 0,9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa koreksi radiasi, data suhu gas buang pada beban rendah sering tampak jauh lebih rendah dari kenyataan dan menyesatkan analisis efisiensi energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat relatif persen = |T_g - T_t| / (T_g - T_w) * 100 persen.</p>
  <ul>
    <li>Bandingkan laju aliran beban rendah dan beban penuh.</li>
    <li>Hitung galat absolut (K) dan galat relatif (persen).</li>
    <li>Putuskan apakah perlu memasang suction pyrometer atau shield.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika T_g = 800 K, T_w = 400 K, dan termokopel membaca T_t = 760 K, hitung galat relatif terhadap beda suhu gas-dinding. Kunci jawaban: (800 - 760) / (800 - 400) * 100 persen = 40 / 400 = 10 persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi dinding silinder panjang mengelilingi termokopel (F_{t->w} = 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan kesiapan analitik dan praktis di lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi termokopel di dalam bak cairan kemudian mengira ia bebas galat di aliran gas panas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Radiasi Surya, Atmosfer, dan Kolektor Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan radiasi matahari di luar angkasa dan di permukaan bumi, sifat atmosfer terhadap radiasi, serta analisis dasar kolektor surya pelat datar.</p>

  <details>
  <summary><h3>A. Konstanta surya G_sc dan spektrum matahari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konstanta surya G_sc = 1361 W/m^2 di luar atmosfer bumi serta komponen radiasi langsung dan difus di permukaan bumi (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta surya rata-rata G_sc sekitar 1361 W/m^2 (di atas atmosfer, tegak lurus berkas matahari).</li>
    <li>Spektrum matahari di luar atmosfer mirip benda hitam pada T_eff ~ 5780 K.</li>
    <li>Saat melewati atmosfer, sebagian diserap/dihamburkan oleh O3, H2O, CO2, dan aerosol sehingga G_bumi puncak sekitar 1000 W/m^2.</li>
    <li>Total iradiasi di permukaan bumi G_s = G_beam + G_difus.</li>
    <li>Aplikasi: perhitungan beban panas gedung dan pemanenan energi surya termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi matahari merupakan sumber radiasi eksternal utama bagi bangunan, lingkungan bumi, dan pembangkit listrik tenaga surya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G_s = G_D cos(theta_z) + G_d (iradiasi total di bidang datar).</p>
  <ul>
    <li>Pisahkan komponen langsung (beam) dan difus.</li>
    <li>Proyeksikan komponen langsung dengan cos(theta).</li>
    <li>Jumlahkan keduanya untuk memperoleh G_s total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika berkas langsung matahari G_D = 750 W/m^2 datang pada sudut zenit theta_z = 60 derajat dan radiasi difus G_d = 120 W/m^2, hitung iradiasi total pada atap datar. Kunci jawaban: 750 * cos(60) + 120 = 375 + 120 = 495 W/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai 1361 W/m^2 berfluktuasi sekitar +/-3 persen sepanjang tahun akibat orbit elips bumi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber input G_surya pada lapisan selektif Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh 1361 W/m^2 mencapai permukaan tanah pada sudut miring.</p>
  </details>

  <details>
  <summary><h3>B. Radiasi atmosfer dan temperatur efektif langit T_sky</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung emisi atmosfer ke bumi G_atm = sigma T_sky^4 serta memahami peran gas rumah kaca alami (uap air dan CO2) terhadap T_sky (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atmosfer bumi memancarkan radiasi gelombang panjang inframerah ke bawah yang dimodelkan sebagai benda hitam pada T_sky.</li>
    <li>Untuk langit malam cerah: T_sky ~ 0,0552 * T_udara^1,5 (Swinbank, satuan Kelvin).</li>
    <li>Langit berawan meningkatkan T_sky mendekati T_udara karena awan menyerap dan memancarkan ulang inframerah.</li>
    <li>Jendela atmosfer (8 hingga 13 mikrometer) adalah pita tempat atmosfer transparan sehingga permukaan bumi dapat membuang panas ke ruang angkasa.</li>
    <li>Prinsip ini mendasari teknologi pendinginan radiatif pasif siang-malam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela atmosfer 8-13 mikrometer bertindak sebagai saluran pembuangan panas alami dari bumi langsung menuju kehampaan dingin ruang angkasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G_atm = sigma * T_sky^4 ; T_sky = 0,0552 * T_udara^1,5 (estimasi langit cerah Swinbank).</p>
  <ul>
    <li>Konversikan suhu udara ke Kelvin.</li>
    <li>Hitung T_sky sesuai kondisi langit (cerah/berawan).</li>
    <li>Gunakan G_atm = sigma T_sky^4 pada neraca radiasi permukaan luar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung estimasi T_sky langit cerah Swinbank pada suhu udara T_udara = 300 K. Kunci jawaban: 300^1,5 = 5196,15; T_sky = 0,0552 * 5196,15 = 286,8 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Korelasi Swinbank adalah estimasi empiris langit cerah tanpa koreksi kelembapan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi nilai T_sky yang dipakai pada persamaan atap Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan derajat Celcius ke dalam korelasi Swinbank.</p>
  </details>

  <details>
  <summary><h3>C. Neraca energi kolektor surya pelat datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan efisiensi termal kolektor surya pelat datar eta = [ (tau alpha) G_s - U_L (T_p - T_a) ] / G_s berdasarkan interaksi kaca penutup dan pelat absorber (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya serap efektif pelat: q''_abs = (tau_kaca * alpha_pelat) * G_s.</li>
    <li>Daya rugi gabungan konveksi dan radiasi ke atas serta konduksi ke bawah: q''_loss = U_L * (T_p - T_a).</li>
    <li>Daya guna ke fluida kerja: q''_u = (tau alpha) G_s - U_L (T_p - T_a).</li>
    <li>Efisiensi sesaat: eta = (tau alpha) - U_L * (T_p - T_a) / G_s.</li>
    <li>Suhu stagnasi terjadi ketika eta = 0 (tidak ada aliran fluida pendingin).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Hottel-Whillier merangkum seluruh fisika optik dan termal kolektor surya menjadi satu garis lurus efisiensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eta = (tau * alpha) - U_L * (T_p - T_a) / G_s.</p>
  <ul>
    <li>Tentukan produk optik (tau * alpha) dan koefisien rugi U_L.</li>
    <li>Hitung rasio (T_p - T_a) / G_s.</li>
    <li>Evaluasi efisiensi eta dan daya berguna q''_u.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Kolektor surya memiliki (tau*alpha) = 0,80 dan U_L = 5,0 W/m^2 K. Bila G_s = 800 W/m^2 dan T_p - T_a = 40 K, hitung efisiensinya. Kunci jawaban: eta = 0,80 - 5,0*40/800 = 0,80 - 0,25 = 0,55 (55 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi kuasi-stasioner dengan radiasi tegak lurus mendekati normal.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung efek rumah kaca kaca penutup dan pelapis selektif Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kehilangan U_L memakai suhu fluida masuk alih-alih suhu rata-rata pelat T_p.</p>
  </details>

  <details>
  <summary><h3>D. Pendinginan radiatif pasif (daytime radiative cooling)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat sifat spektral material agar sebuah permukaan di bawah terik matahari siang tetap dapat mencapai suhu di bawah suhu udara sekitar (Cengel & Ghajar, 2020, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harus memantulkan sangat tinggi pada seluruh spektrum surya 0,3 hingga 2,5 mikrometer (rho_surya > 0,95).</li>
    <li>Harus memancarkan sangat tinggi pada jendela atmosfer 8 hingga 13 mikrometer (epsilon_jendela > 0,90).</li>
    <li>Neraca daya bersih keluar: P_net = P_rad(T_s) - P_atm(T_a) - P_surya - P_konv.</li>
    <li>Daya bersih positif pada siang hari umumnya berkisar 50 hingga 120 W/m^2.</li>
    <li>Aplikasi masa depan: cat atap super-putih hemat AC dan penukar panas bangunan ramah lingkungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan radiatif pasif memanfaatkan langit sebagai penampung dingin gratis bersuhu beberapa derajat di bawah nol tanpa memerlukan listrik kompresor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_net = P_rad - P_atm - (1 - rho_surya) * G_surya - h_c (T_a - T_s).</p>
  <ul>
    <li>Periksa reflektansi pada pita surya (0,3-2,5 mikrometer).</li>
    <li>Periksa emisivitas pada pita 8-13 mikrometer.</li>
    <li>Hitung neraca P_net termasuk konveksi parasit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika sebuah atap terkena G_surya = 1000 W/m^2 dan daya radiasi keluar bersih ke langit hanya 100 W/m^2, berapa reflektansi surya minimum agar atap tidak memanas di atas suhu udara? Kunci jawaban: Panas surya terserap harus < 100 W/m^2, sehingga 1 - rho_surya < 0,10 atau rho_surya > 0,90.</p>

  <h4>Batas Cakupan</h4>
  <p>Efektivitas menurun tajam saat cuaca sangat lembap atau tertutup awan tebal.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan kombinasi ideal lapisan selektif Bab 6 dan jendela atmosfer subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cat putih biasa (rho_surya ~ 0,80) cukup untuk mendinginkan di bawah suhu udara saat matahari terik.</p>
  </details>

  <details>
  <summary><h3>E. Contoh perhitungan sudut kemiringan dan daya tangkap panel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya radiasi yang diterima kolektor miring untuk mengetahui keuntungan energi bersih dibandingkan bidang horizontal (Bergman et al., 2018, Bab 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut jatuh theta dihitung antara garis normal panel dan arah sinar matahari.</li>
    <li>Hukum kosinus: G_panel,beam = G_DN * cos(theta).</li>
    <li>Untuk memaksimalkan tangkapan tahunan di khatulistiwa/lintang rendah (seperti Indonesia), sudut kemiringan kecil (10-15 derajat) sekaligus membantu air hujan membersihkan debu.</li>
    <li>Debu tipis yang menempel bisa memangkas transmitansi tau hingga 10-20 persen.</li>
    <li>Validasi output termal dengan faktor luas A_kolektor dan efisiensi eta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga permukaan kaca bersih dan mengoptimalkan kemiringan sering lebih murah dan efektif dibanding memperluas area kolektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q_berguna = eta * A_k * G_panel.</p>
  <ul>
    <li>Hitung iradiasi total pada bidang miring.</li>
    <li>Tentukan efisiensi eta pada suhu operasi kerja.</li>
    <li>Kalikan eta * A_k * G_panel.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Panel termal surya seluas A_k = 4 m^2 menerima G_panel = 700 W/m^2 dengan efisiensi eta = 0,60. Berapa daya air panas yang dihasilkan? Kunci jawaban: Q = 0,60 * 4 * 700 = 1680 W.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan berlaku sesaat pada kondisi cuaca cerah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan jembatan praktis ke perancangan sistem energi terbarukan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan performa akibat kotoran debu dan bayangan parsial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Radiasi Gas Berpartisipasi (CO2 dan H2O)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan radiasi volumetrik pada media gas berpartisipasi seperti uap air dan karbon dioksida menggunakan hukum Beer-Lambert dan metode grafik Hottel.</p>

  <details>
  <summary><h3>A. Gas non-partisipatif vs gas partisipatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan gas diatomik simetris (O2, N2) yang transparan terhadap radiasi termal dari gas poliatomik (H2O, CO2, CO, CH4) yang memancarkan dan menyerap secara pita spektral (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Udara kering (78 persen N2, 21 persen O2) praktis tidak berpartisipasi dalam radiasi termal pada suhu rekayasa.</li>
    <li>Molekul asimetris/poliatomik seperti H2O dan CO2 memiliki momen dipol yang aktif pada pita vibrasi-rotasi inframerah.</li>
    <li>Radiasi gas terjadi di seluruh volume gas, bukan hanya di permukaan luarnya.</li>
    <li>Emisi gas tidak bersifat kontinu seperti benda hitam, melainkan muncul pada pita serapan diskret.</li>
    <li>Relevan utama pada boiler, tungku pembakaran, ruang bakar turbin, dan mesin diesel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran H2O dan CO2 hasil pembakaran membuat nyala dan gas buang di dalam tungku menjadi pemancar radiasi volumetrik yang sangat kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Molekul transparan: N2, O2 ; Molekul berpartisipasi: H2O, CO2, SO2, CO.</p>
  <ul>
    <li>Periksa komposisi fraksi mol CO2 dan H2O.</li>
    <li>Jika kecil (<0,01), abaikan radiasi gas.</li>
    <li>Jika besar pada suhu tinggi, gunakan metode Hottel (subbab C).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa udara murni di dalam ruangan dapat diabaikan dalam perhitungan radiasi antar dinding, tetapi gas buang hasil pembakaran gas alam di dalam boiler wajib dihitung? Kunci jawaban: Karena udara didominasi N2 dan O2 yang transparan, sedangkan gas buang mengandung CO2 dan H2O tinggi yang aktif menyerap dan memancarkan inframerah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada suhu sangat ekstrem di atas 3000 K (plasma), O2 dan N2 mulai terdisosiasi dan ikut memancar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengecualian terhadap asumsi media non-partisipatif Bab 8-12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh udara bersih ikut memancarkan panas seperti dinding padat.</p>
  </details>

  <details>
  <summary><h3>B. Hukum atenuasi Beer-Lambert dan ketebalan optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan intensitas radiasi saat menembus lapisan gas homogen sepanjang L menggunakan hukum eksponensial Beer-Lambert (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk hukum: I_lambda(L) = I_lambda(0) * exp(-kappa_lambda * L).</li>
    <li>Parameter kappa_lambda [m^-1] adalah koefisien serapan spektral (absorption coefficient).</li>
    <li>Ketebalan optik tau_L = kappa_lambda * L.</li>
    <li>Transmitansi spektral: tau_lambda = exp(-kappa_lambda * L).</li>
    <li>Bila tau_L << 1 disebut optically thin; bila tau_L >> 1 disebut optically thick.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan optik menggabungkan jarak fisik dan kerapatan serap gas menjadi satu bilangan tak berdimensi penentu transparansi media.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_lambda(L) / I_lambda(0) = exp(-kappa_lambda * L).</p>
  <ul>
    <li>Hitung ketebalan optik kappa * L.</li>
    <li>Evaluasi eksponensial exp(-kappa * L).</li>
    <li>Absorptansi gas tanpa pantulan adalah 1 - exp(-kappa * L).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Berkas cahaya melewati lapisan gas dengan koefisien serapan kappa = 0,5 m^-1 setebal L = 2,0 m. Berapa persen intensitas yang diteruskan? Kunci jawaban: exp(-0,5 * 2,0) = exp(-1) = 0,368 (36,8 persen diteruskan, 63,2 persen diserap).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media penyerap murni tanpa hamburan (scattering).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketergantungan emisivitas gas epsilon_g terhadap produk tekanan parsial dan panjang berkas (p * L_e).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan pengurangan linier 1 - kappa L tanpa eksponensial saat ketebalan optik sudah besar.</p>
  </details>

  <details>
  <summary><h3>C. Panjang berkas ekuivalen rata-rata L_e (mean beam length)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang berkas ekuivalen rata-rata L_e = 3,6 * V / A untuk mengubah geometri ruang gas 3D sembarang menjadi tebal lapisan bola ekuivalen (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk ruang gas berbentuk sembarang bervolume V dan luas dinding selubung A: pendekatan L_e = 3,6 * V / A.</li>
    <li>Nilai eksak beberapa geometri: bola berdiameter D -> L_e = 0,65 D.</li>
    <li>Silinder tak hingga berdiameter D -> L_e = 0,95 D.</li>
    <li>Dua pelat sejajar berjarak L -> L_e = 1,8 L.</li>
    <li>Produk p_i * L_e [atm m] menjadi sumbu kurva emisivitas gas Hottel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep mean beam length mengizinkan insinyur memakai satu grafik bola ekuivalen untuk menganalisis ruang bakar berbentuk kotak, silinder, atau pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan umum: L_e ~ 3,6 * (V / A).</p>
  <ul>
    <li>Hitung volume gas V dan luas permukaan selubung A.</li>
    <li>Gunakan rumus eksak bila geometri standar, atau 3,6 V/A.</li>
    <li>Kalikan dengan tekanan parsial p_gas dalam atm.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Ruang bakar berbentuk kubus bersisi s = 2 m. Hitung pendekatan L_e. Kunci jawaban: V = 8 m^3, A = 6 * 4 = 24 m^2; L_e = 3,6 * (8/24) = 1,2 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai pendekatan 3,6 V/A akurat dalam rentang sekitar +/-10 persen untuk geometri kompak.</p>

  <h4>Keterkaitan</h4>
  <p>Input wajib pada perhitungan emisivitas total gas Hottel di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tekanan total P_tot gas alih-alih tekanan parsial gas aktif (p_CO2 atau p_H2O).</p>
  </details>

  <details>
  <summary><h3>D. Emisivitas dan absorptansi campuran CO2 dan H2O (Hottel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan emisivitas total campuran gas CO2 dan H2O dengan rumus epsilon_g = epsilon_CO2 + epsilon_H2O - delta_epsilon_overlap (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: baca epsilon_H2O dari grafik Hottel memakai T_g dan produk (p_H2O * L_e).</li>
    <li>Langkah 2: baca epsilon_CO2 dari grafik Hottel memakai T_g dan produk (p_CO2 * L_e).</li>
    <li>Langkah 3: terapkan faktor koreksi tekanan bila tekanan total berbeda dari 1 atm.</li>
    <li>Langkah 4: kurangkan koreksi tumpang tindih pita spektral delta_epsilon.</li>
    <li>Pertukaran panas ke dinding hitam bersuhu T_s: q'' = sigma * (epsilon_g T_g^4 - alpha_g T_s^4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan faktor overlap mencegah perhitungan ganda pada panjang gelombang di mana pita radiasi CO2 dan H2O sama-sama aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>epsilon_g = C_H2O * epsilon_H2O + C_CO2 * epsilon_CO2 - delta_epsilon.</p>
  <ul>
    <li>Hitung p_H2O * L_e dan p_CO2 * L_e.</li>
    <li>Baca grafik emisivitas masing-masing gas pada T_g.</li>
    <li>Kurangkan koreksi overlap delta_epsilon.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada tekanan 1 atm, gas ruang bakar memberikan epsilon_H2O = 0,18, epsilon_CO2 = 0,12, dan koreksi tumpang tindih delta_epsilon = 0,03. Hitung epsilon_g campuran. Kunci jawaban: 0,18 + 0,12 - 0,03 = 0,27.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada campuran gas bersih; jika ada partikel jelaga (soot) emisivitas naik drastis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teori radiasi permukaan dengan kondisi nyata boiler berbahan bakar fosil.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan epsilon_H2O + epsilon_CO2 tanpa mengurangkan delta_epsilon sehingga sedikit melebihkan emisi.</p>
  </details>

  <details>
  <summary><h3>E. Efek partikel jelaga (soot) dan radiasi nyala bercahaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa nyala api kuning bercahaya (luminous flame) pada pembakaran minyak atau batu bara memancarkan radiasi kontinu jauh lebih kuat daripada api biru gas alam (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel jelaga padat mikroskopis (karbon) memancarkan radiasi spektrum kontinu mirip benda hitam kecil.</li>
    <li>Radiasi nyala api minyak/batu bara sering mencapai emisivitas efektif 0,6 hingga 0,9.</li>
    <li>Sebaliknya, api biru gas alam (pembakaran bersih) memiliki emisivitas lebih rendah (~0,2 hingga 0,3).</li>
    <li>Dampak positif: perpindahan panas radiasi di ruang bakar boiler menjadi lebih tinggi.</li>
    <li>Dampak negatif: beban termal dinding dan pembentukan emisi polutan jelaga harus dikendalikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran partikel karbon kecil mengubah gas yang semula memancar per pita menjadi radiator kontinu berdaya pancar sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peningkatan emisi: epsilon_nyala_jelaga >> epsilon_gas_bersih.</p>
  <ul>
    <li>Klasifikasikan nyala sebagai bersih (non-luminous) atau berjelaga (luminous).</li>
    <li>Tambahkan kontribusi jelaga bila membakar minyak berat atau batu bara.</li>
    <li>Pantau dampak kerak abu pada dinding penukar panas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa api pembakaran sempurna kompor gas LPG tampak biru redup sedangkan api lilin tampak kuning terang menyilaukan? Kunci jawaban: Api lilin kaya partikel jelaga karbon panas yang memancarkan spektrum termal kontinu cahaya tampak, sedangkan api gas biru didominasi pembakaran bersih tanpa jelaga.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran optik diperlukan untuk prediksi eksak emisivitas jelaga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan media berpartisipasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan grafik gas bersih Hottel untuk api batu bara tebal tanpa faktor tambahan jelaga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Metode Numerik dan Pengantar Monte Carlo Radiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penyelesaian sistem radiasi berbasis komputer melalui aljabar linier Python dan simulasi penelusuran sinar (ray tracing) Monte Carlo untuk geometri rumit.</p>

  <details>
  <summary><h3>A. Menyelesaikan jaringan radiasi dengan numpy.linalg.solve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan sistem persamaan matriks [C]{J} = {b} dari Bab 12 menjadi alur kode numerik sederhana yang dapat dijalankan pada komputer (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisikan array N elemen untuk luas A, emisivitas epsilon, dan kondisi batas (T atau q'').</li>
    <li>Masukkan matriks faktor pandang F berukuran NxN dan verifikasi sum(axis=1) = 1.</li>
    <li>Bangun matriks C dan vektor b memakai loop bersarang untuk i = 0..N-1.</li>
    <li>Panggil solver aljabar linier (misal np.linalg.solve(C, b)) untuk mendapatkan vektor J.</li>
    <li>Hitung vektor q atau T pasangan serta periksa abs(sum(q)) mendekati 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyusun solver matriks sendiri hanya butuh sekitar 30 baris kode dan dapat menangani puluhan hingga ratusan zona permukaan secara instan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J = np.linalg.solve(C, b) ; q_i = A_i * [ e_i / (1 - e_i) ] * (E_bi - J_i).</p>
  <ul>
    <li>Cek adanya permukaan benda hitam (epsilon = 1) atau adiabatik (q = 0).</li>
    <li>Validasi matriks F terhadap penjumlahan baris dan resiprositas.</li>
    <li>Jalankan solver dan cetak sum(q) sebagai bukti konservasi energi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk ruang 2 permukaan benda hitam, mengapa kita harus berhati-hati saat menulis suku 1 / (1 - epsilon_i) dalam kode komputer? Kunci jawaban: Bila epsilon_i = 1, terjadi pembagian dengan nol; maka baris tersebut harus langsung diganti persamaan J_i = sigma * T_i^4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk metode radiosity klasik dengan asumsi difus abu-abu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi implementasi praktis dari formulasi matriks Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penanganan kasus khusus epsilon = 1 yang memicu error ZeroDivisionError.</p>
  </details>

  <details>
  <summary><h3>B. Konsep dasar metode ray tracing Monte Carlo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip statistik penelusuran berkas foton acak (Monte Carlo ray tracing) untuk menghitung faktor pandang dan pertukaran energi pada geometri 3D kompleks (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap bundel energi (foton simulasi) diluncurkan dari titik acak di permukaan i menuju arah acak hemisfer.</li>
    <li>Arah sudut zenit dan azimut ditarik sesuai distribusi kosinus Lambert (theta = arcsin(sqrt(R_1)), phi = 2 pi R_2).</li>
    <li>Lacak lintasan garis lurus sinar hingga memotong salah satu permukaan tujuan j.</li>
    <li>Faktor pandang estimasi: F_{i->j} = N_hit,j / N_total.</li>
    <li>Dapat menangani halangan rumit, refleksi spekular, dan sifat direksional sekaligus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Monte Carlo menukar integral lipat empat yang mustahil dikerjakan secara analitik menjadi simulasi statistik jutaan lemparan sinar yang sangat mudah diprogram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>phi = 2 pi * R_1 ; sin(theta) = sqrt(R_2) ; F_{i->j} ~ N_{i->j} / N_tot.</p>
  <ul>
    <li>Tentukan titik asal acak pada permukaan pemancar.</li>
    <li>Bangkitkan arah emisi sesuai distribusi cos(theta) sin(theta).</li>
    <li>Uji perpotongan sinar dan catat permukaan tujuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dalam simulasi Monte Carlo dari permukaan i, dari N_tot = 100.000 sinar yang diluncurkan, sebanyak 24.500 sinar mengenai permukaan j. Berapa estimasi F_{i->j}? Kunci jawaban: 24500 / 100000 = 0,245.</p>

  <h4>Batas Cakupan</h4>
  <p>Tingkat galat statistik meluruh proporsional terhadap 1 / sqrt(N_tot).</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif mutakhir bila geometri tidak tercantum di tabel faktor pandang Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel sudut zenit theta secara seragam acak (theta = pi/2 * R) tanpa pembobotan distribusi Lambert.</p>
  </details>

  <details>
  <summary><h3>C. Konvergensi statistik dan galat acak Monte Carlo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara jumlah sinar N dan standar deviasi estimasi faktor pandang untuk menentukan jumlah sampel minimum yang ekonomis (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians sampel binomial: sigma_F = sqrt( F * (1 - F) / N ).</li>
    <li>Untuk memangkas galat statistik menjadi 1/10, kita wajib menaikkan jumlah sinar 100 kali lipat!</li>
    <li>Contoh: pada F = 0,5 dan N = 10.000, galat 1-sigma adalah 0,005 (0,5 persen).</li>
    <li>Pemrosesan paralel GPU mempercepat simulasi jutaan sinar dalam hitungan detik.</li>
    <li>Pengecekan resiprositas A_i F_{ij} vs A_j F_{ji} menjadi uji silang yang sangat efektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum akar kuadrat 1/sqrt(N) menjadi panduan perencana simulasi dalam menyeimbangkan akurasi terhadap waktu komputasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sigma_F = sqrt[ F (1 - F) / N ].</p>
  <ul>
    <li>Tentukan batas galat statistik yang diterima.</li>
    <li>Hitung jumlah sinar minimum N = F(1-F) / sigma_F^2.</li>
    <li>Jalankan simulasi dan cek selisih resiprositas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung perkiraan standar deviasi estimasi untuk F = 0,20 ketika memakai N = 10.000 sinar. Kunci jawaban: sqrt(0,20 * 0,80 / 10000) = sqrt(0,000016) = 0,004 (0,4 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghitung galat acak saja, tidak termasuk galat diskretisasi geometri segitiga (mesh).</p>

  <h4>Keterkaitan</h4>
  <p>Membantu insinyur memilih parameter simulasi di perangkat lunak CFD radiasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan akurasi 5 digit desimal hanya dari beberapa ribu sinar Monte Carlo.</p>
  </details>

  <details>
  <summary><h3>D. Pengantar metode Diskret Ordinat (DO) pada CFD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal konsep dasar model radiasi Diskret Ordinat (DO) dan P-1 yang umum tersedia di perangkat lunak CFD komersial untuk ruang bakar 3D (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Transpor Radiasi (RTE) melacak perubahan intensitas akibat emisi, absorpsi, dan hamburan di setiap arah ruang.</li>
    <li>Metode DO mendiskretisasi seluruh bola arah 4 pi steradian menjadi sejumlah sudut ruang tetap.</li>
    <li>Keunggulan DO: mampu memodelkan media partisipatif, kaca semitransparan, dan geometri kompleks secara penuh.</li>
    <li>Model P-1 lebih ringan tetapi paling akurat hanya pada medium optically thick.</li>
    <li>Model S2S (Surface-to-Surface) identik dengan metode jaringan radiasi matriks Bab 12 untuk udara bening.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami perbedaan mendasar antara S2S, P-1, dan DO mencegah pemilihan model radiasi yang salah saat menyiapkan simulasi CFD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan CFD: udara jernih -> S2S ; gas tebal merata -> P-1 ; umum/semitransparan -> DO.</p>
  <ul>
    <li>Evaluasi apakah medium gas bersifat partisipatif atau transparan.</li>
    <li>Periksa keberadaan permukaan kaca semitransparan.</li>
    <li>Pilih S2S, P-1, atau DO sesuai kriteria fisik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika Anda menyimulasikan perpindahan panas radiasi di dalam rumah lampu LED berpenutup kaca dengan udara jernih di dalamnya, model CFD mana yang paling tepat? Kunci jawaban: Model Diskret Ordinat (DO), karena kaca bersifat semitransparan sehingga S2S murni tidak dapat menembusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan resolusi sudut pada DO meningkatkan biaya memori secara signifikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori buku teks dengan alur kerja simulasi industri modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model S2S pada simulasi api ruang bakar yang kaya jelaga.</p>
  </details>

  <details>
  <summary><h3>E. Validasi hasil komputer terhadap solusi analitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin verifikasi setiap skrip atau simulasi radiasi terhadap kasus batas eksak seperti pelat sejajar, silinder konsentris, dan rongga 3 permukaan (Cengel & Ghajar, 2020, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kasus 1: dua pelat sejajar sangat luas -> bandingkan dengan rumus 1/(1/e1 + 1/e2 - 1).</li>
    <li>Uji kasus 2: cakram koaksial -> bandingkan faktor pandang Monte Carlo dengan rumus eksak Bab 9.</li>
    <li>Uji kasus 3: ruang isotermal -> pastikan seluruh fluks bersih sama dengan nol.</li>
    <li>Simpan catatan selisih persen antara model numerik dan teori.</li>
    <li>Hanya setelah lolos verifikasi, perluas model ke geometri 3D sebenarnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus batas analitik adalah kompas pemandu yang menjaga model numerik canggih tetap berpijak kuat pada hukum fisika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat validasi = |hasil_num - hasil_eksak| / hasil_eksak * 100 persen.</p>
  <ul>
    <li>Pilih minimal satu kasus uji yang memiliki rumus analitik eksak.</li>
    <li>Bandingkan hasil simulasi terhadap angka analitik.</li>
    <li>Perbaiki mesh atau jumlah sampel bila galat melampaui batas toleransi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika simulasi Monte Carlo untuk cakram koaksial (eksak F = 0,382) menghasilkan 0,379, berapa galat relatifnya? Kunci jawaban: |0,379 - 0,382| / 0,382 = 0,79 persen (sangat baik).</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan toleransi yang sepadan dengan jumlah sinar dan resolusi mesh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan checklist audit final di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyajikan warna kontur CFD tanpa satu pun validasi kasus dasar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Desain dan Audit Perhitungan Radiasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh alur kerja perancangan dan audit perhitungan perpindahan kalor radiasi menjadi peta keputusan praktis siap pakai.</p>

  <details>
  <summary><h3>A. Peta keputusan pemilihan model radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jalur pemodelan paling ringkas namun akurat mulai dari masalah benda kecil dalam ruangan hingga gas ruang bakar berpartisipasi (Bergman et al., 2018, Bab 12-13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda kecil di ruangan besar (A_1 << A_2) -> epsilon_1 A_1 sigma (T_1^4 - T_surr^4).</li>
    <li>Dua permukaan menutup ruang (pelat, silinder, bola) -> 3 resistor seri Bab 10.</li>
    <li>Tiga permukaan dengan satu dinding adiabatik -> rangkaian paralel-seri permukaan reradiasi Bab 11.</li>
    <li>Empat atau lebih permukaan difus abu-abu -> matriks radiositas Bab 12.</li>
    <li>Ada kaca / permukaan selektif surya -> pisahkan model dua pita (surya vs IR); ada gas CO2/H2O -> grafik Hottel Bab 16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih model yang tepat sejak awal mencegah dua kesalahan ekstrem: terlalu menyederhanakan fisika penting atau membuang waktu pada kalkulasi yang tidak perlu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur: Cek A_1/A_2 -> Cek jumlah permukaan -> Cek selektivitas spektral -> Cek gas partisipatif.</p>
  <ul>
    <li>Identifikasi geometri ruang dan keberadaan bukaan.</li>
    <li>Periksa sifat spektral permukaan dan keberadaan gas aktif.</li>
    <li>Pilih persamaan paling sederhana yang memenuhi seluruh asumsi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah bola baja kecil bersuhu 600 K mendingin di tengah aula pabrik besar bersuhu 300 K dengan udara jernih. Model mana yang paling tepat? Kunci jawaban: Model benda kecil dalam rongga besar q_rad = epsilon_1 A_1 sigma (T_1^4 - T_surr^4).</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan analisis gabungan konveksi-radiasi (Bab 13) bila ada udara bergerak atau alami.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1 sampai Bab 17 dalam satu diagram alur mental.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun matriks 6 sisi penuh untuk menghitung pipa kecil yang berada di tengah hanggar pesawat.</p>
  </details>

  <details>
  <summary><h3>B. Daftar periksa audit satuan dan asumsi radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan mutu lima butir wajib sebelum menyetujui angka hasil perhitungan radiasi dalam laporan desain teknis (Cengel & Ghajar, 2020, Bab 12-13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Butir 1 (Satuan Temperatur): apakah seluruh suku T^4 memakai Kelvin (K)?</li>
    <li>Butir 2 (Sifat Permukaan): apakah alpha dihitung pada T_sumber dan epsilon pada T_permukaan?</li>
    <li>Butir 3 (Faktor Pandang): apakah jumlah baris sum(F_{ij}) = 1 dan resiprositas A_i F_{ij} = A_j F_{ji} terpenuhi?</li>
    <li>Butir 4 (Konservasi Energi): apakah penjumlahan seluruh daya bersih sum(q_i) mendekati nol?</li>
    <li>Butir 5 (Lingkungan): apakah sudah memisahkan T_inf (udara) dari T_sky (langit) bila di luar ruangan?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pemeriksaan cepat ini mampu menangkap lebih dari 90 persen kesalahan fatal yang umum terjadi pada laporan teknik perpindahan kalor radiasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 5 butir: [Kelvin | T_sumber vs T_perm | Matriks F | Sum q = 0 | T_sky vs T_inf].</p>
  <ul>
    <li>Periksa setiap kemunculan pangkat empat temperatur.</li>
    <li>Cek asal angka emisivitas dan absorptansi.</li>
    <li>Verifikasi neraca daya total sistem.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Seseorang menulis q = 0,8 * 5,67e-8 * 1 * (200^4 - 25^4) untuk permukaan 200 C dan ruangan 25 C. Berapa persen kesalahannya akibat lupa konversi Kelvin? Kunci jawaban: Salah hitung memberi 72,6 W. Nilai benar (473^4 - 298^4) memberi 1911 W! Galat di atas 96 persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh perhitungan tangan maupun spreadsheet dan kode program.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji validasi numerik di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengutip hasil akhir tanpa memverifikasi satuan Kelvin pada setiap rumus.</p>
  </details>

  <details>
  <summary><h3>C. Mengatasi kegagalan asumsi umum di lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga penyebab utama perbedaan antara perhitungan radiasi desain dan hasil uji lapangan (penuaan permukaan, kotoran, serta kebocoran celah vakum) (Welty et al., 2019, Bab 23).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Oksidasi, debu, dan korosi menaikkan emisivitas logam mengilap hingga 5 sampai 15 kali lipat.</li>
    <li>Pada MLI kriogenik, penurunan vakum dari 1e-4 torr ke 1e-1 torr menyebabkan konduksi gas mengalahkan radiasi.</li>
    <li>Pengotoran kaca penutup kolektor surya memangkas transmitansi tau secara drastis.</li>
    <li>Solusi desain: beri margin keamanan atau jadwalkan perawatan pembersihan berkala.</li>
    <li>Sertakan analisis sensitivitas epsilon min-maks dalam laporan rekayasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat radiasi permukaan berubah drastis seiring waktu pemakaian, sehingga perhitungan desain selalu membutuhkan rentang sensitivitas kondisi baru vs kondisi tua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis sensitivitas: hitung q pada epsilon_min (baru) dan epsilon_max (teroksidasi/kotor).</p>
  <ul>
    <li>Identifikasi mekanisme penuaan permukaan paling mungkin.</li>
    <li>Hitung ulang performa pada kondisi terburuk yang realistis.</li>
    <li>Tetapkan jadwal inspeksi atau pelapisan proteksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah pipa aluminium baru dirancang dengan epsilon = 0,05, tetapi setelah 5 tahun operasi terbuka permukaannya kusam (epsilon = 0,30). Berapa kali lipat koefisien radiasi h_r-nya meningkat? Kunci jawaban: 0,30 / 0,05 = 6 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Rencanakan inspeksi berkala memakai kamera termal bila keandalan termal kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori permukaan Bab 5 dengan realitas pemeliharaan pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai emisivitas buku teks logam baru bertahan permanen selama 20 tahun operasi.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi radiasi dalam studi kasus desain terpadu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun contoh ringkas kerangka laporan teknik lengkap untuk perancangan selubung atau sistem tungku yang menggabungkan konduksi, konveksi, dan radiasi (Bergman et al., 2018, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: deskripsi geometri, batas suhu, dan sketsa aliran panas.</li>
    <li>Bagian 2: pemilihan sifat material beserta sumber tabel dan kondisi permukaan.</li>
    <li>Bagian 3: matriks faktor pandang dan validasi resiprositas.</li>
    <li>Bagian 4: hasil perhitungan suhu, daya kalor, dan margin keamanan.</li>
    <li>Bagian 5: analisis sensitivitas dan rekomendasi perawatan permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur pelaporan lima bagian memastikan seluruh asumsi radiasi terdokumentasi rapi, mudah diaudit ulang, dan dapat direproduksi oleh rekan insinyur lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format audit: [Geometri -> Sifat -> Matriks F -> Neraca Energi -> Sensitivitas].</p>
  <ul>
    <li>Susun sketsa geometri beserta label angka tiap permukaan.</li>
    <li>Dokumentasikan setiap sumber nilai epsilon, alpha, dan F.</li>
    <li>Tutup dengan kesimpulan desain dan saran sensitivitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa mencantumkan nomor halaman atau edisi buku teks untuk nilai emisivitas penting dalam laporan desain? Kunci jawaban: Karena nilai emisivitas sangat bervariasi tergantung kondisi permukaan, sehingga jejak sumber menjamin transparansi dan kemampuan audit.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuaikan tingkat kedalaman laporan dengan risiko keselamatan dan biaya peralatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh disiplin perpindahan kalor dalam praktik profesional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka akhir tanpa daftar asumsi seperti kondisi udara diam atau asumsi abu-abu.</p>
  </details>

  <details>
  <summary><h3>E. Peta jalan pendalaman lanjutan perpindahan kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan langkah belajar lanjutan dari dasar radiasi buku ini menuju topik spesialis seperti penukar panas (Buku 42), optika termal, dan perpindahan radiasi kuantum nano (Cengel & Ghajar, 2020, Bab 12-13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah berikutnya di seri ini: Penukar Panas (LMTD dan NTU-Effectiveness) pada Buku 42.</li>
    <li>Pendalaman radiasi lanjutan: media hamburan (scattering), aerosol, dan Monte Carlo spektral.</li>
    <li>Aplikasi mutakhir: radiasi jarak dekat (near-field radiation) pada celah nanometer.</li>
    <li>Integrasi perangkat lunak: simulasi kopel aliran-radiasi pada CFD (OpenFOAM atau ANSYS Fluent).</li>
    <li>Latihan konsisten: selesaikan minimal 1 soal desain lengkap tiap akhir pekan untuk mengasah intuisi orde besaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan radiasi termal membuka pintu ke bidang energi terbarukan, dirgantara, pembakaran industri, hingga rekayasa bangunan hemat energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjutan seri: Buku 41 (Radiasi) -> Buku 42 (Penukar Panas: LMTD dan NTU-Effectiveness).</p>
  <ul>
    <li>Review kembali seluruh rumus inti Bab 3, 4, 8, 10, dan 13.</li>
    <li>Latih proyek kecil Python solver radiasi matriks.</li>
    <li>Lanjutkan ke studi penukar panas pada Buku 42.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebutkan satu alasan mengapa buku penukar panas (Buku 42) lebih sering memakai koefisien gabungan U daripada menghitung radiasi terpisah. Kunci jawaban: Karena pada penukar panas fluida-ke-fluida bersuhu rendah hingga sedang, perpindahan panas didominasi konduksi dinding dan konveksi fluida, sedangkan radiasi baru penting pada boiler atau suhu tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta jalan disesuaikan dengan minat karier di bidang energi, dirgantara, atau proses termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju buku berikutnya dalam rumpun Perpindahan Kalor dan Massa.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada rumus hafalan tanpa memahami kapan mekanisme radiasi mendominasi dibanding konveksi.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2018). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881">https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</a></li>
  <li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill Education. <a href="https://books.google.com/books/about/Heat_and_Mass_Transfer.html?id=nuRpEQAAQBAJ">https://books.google.com/books/about/Heat_and_Mass_Transfer.html?id=nuRpEQAAQBAJ</a></li>
  <li>Welty, J., Rorrer, G. L., &amp; Foster, D. G. (2019). <em>Fundamentals of Momentum, Heat, and Mass Transfer</em> (ed. ke-7). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413">https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413</a></li>
</ul>
