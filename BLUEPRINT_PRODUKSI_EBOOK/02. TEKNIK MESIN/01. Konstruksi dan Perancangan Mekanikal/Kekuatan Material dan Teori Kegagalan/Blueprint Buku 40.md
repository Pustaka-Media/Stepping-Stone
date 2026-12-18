<h1>Balok yang Melentur: Defleksi, Kekakuan, dan Sudut Rotasi</h1>
<h2>Daftar Bab Buku 40</h2>
<p><strong>Batas Cakupan:</strong> Persamaan garis elastik balok; momen inersia dan modulus penampang; defleksi maksimum dan sudut putar (integrasi langsung, metode superposisi, fungsi singularitas Macaulay); balok kantilever dan balok tumpuan sederhana; energi regangan dan teorema Castigliano tingkat pengantar; pengaruh geser balok pendek, balok di atas fondasi elastis, metode luas momen, dan pemeriksaan batas kelonggaran rakitan. TIDAK membahas getaran dan frekuensi alami balok (milik rumpun Getaran Mekanik), defleksi poros penuh untuk perancangan elemen (milik Buku 04), tekuk kolom (milik Buku 41), maupun creep suhu tinggi logam (milik Buku 45).</p>

<details><summary><h2>Bab 1: Persamaan Garis Elastik Balok dan Hubungan Kelengkungan dengan Momen Lentur</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menurunkan persamaan diferensial Euler-Bernoulli antara kelengkungan, momen lentur M(x), dan kekakuan lentur EI.</p>
<details><summary><h3>A. Hubungan Kelengkungan Balok dengan Momen Lentur (1/rho = M/EI)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan regangan lentur linear terhadap kelengkungan sumbu netral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan 1/rho = M/(EI) dan memahami makna fisis kekakuan lentur EI.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi penampang tetap datar (Bernoulli-Euler).</li><li>Hubungan regangan epsilon = -y/rho dan hukum Hooke sigma = E*epsilon.</li><li>Integrasi momen menghasilkan M = EI/rho.</li></ul>
<h4>Definisi &amp; notasi</h4><p>rho = jari-jari kelengkungan (mm); E = modulus elastisitas (MPa); I = momen inersia penampang (mm^4); EI = kekakuan lentur (N*mm^2).</p>
<h4>Rumus &amp; prosedur</h4><p>1/rho = M / (E*I); untuk lendutan kecil (dy/dx << 1), d^2y/dx^2 = M(x) / (E*I).</p>
<h4>Contoh &amp; latihan</h4><p>Balok baja E = 200 GPa, I = 80x10^6 mm^4 (EI = 16x10^12 N*mm^2) menerima M = 40 kN*m (40x10^6 N*mm). Kelengkungan 1/rho = 2,50x10^-6 /mm (rho = 400 m). Latihan: hitung rho bila M = 80 kN*m (kunci: 200 m).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada lendutan kecil, material elastis linear, dan rasio bentang-tinggi ramping (L/h >= 10).</p>
<h4>Keterkaitan</h4><p>Dasar seluruh metode integrasi (Bab 5), superposisi (Bab 6), dan singularitas (Bab 7).</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Mechanics of Materials, 10th ed., Sec. 12.1; Beer et al. (2020), 8th ed., Sec. 9.2.</p>
</details>
<details><summary><h3>B. Hierarki Turunan: Beban q, Geser V, Momen M, Sudut theta, dan Lendutan y</h3></summary>
<p><strong>Catatan:</strong> Menyusun rantai diferensial empat tingkat dari beban merata hingga kurva lendutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali urutan integrasi dan jumlah konstanta batas yang dibutuhkan.</p>
<h4>Poin bahasan</h4><ul><li>EI*y'''' = -q(x) (konvensi tanda konsisten).</li><li>EI*y''' = V(x); EI*y'' = M(x).</li><li>EI*y' = EI*theta(x); EI*y = lendutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta(x) = dy/dx (radian); y(x) = lendutan vertikal (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap integrasi menambah satu konstanta (C1, C2) yang ditentukan dari syarat batas tumpuan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila M(x) konstan (lentur murni), kelengkungan konstan sehingga kurva elastik berbentuk busur lingkaran dengan theta linear dan y kuadratik. Latihan: berapa orde polinomial y(x) untuk balok berbeban merata konstan q? (kunci: orde 4).</p>
<h4>Batas Cakupan</h4><p>Arah sumbu y positif (ke atas vs ke bawah) wajib ditetapkan di awal hitungan.</p>
<h4>Keterkaitan</h4><p>Langsung digunakan pada integrasi ganda Bab 5.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.2; Gere & Goodno (2018), Mechanics of Materials, 9th ed.</p>
</details>
<details><summary><h3>C. Konvensi Tanda Lentur dan Kemiringan Kurva Elastik</h3></summary>
<p><strong>Catatan:</strong> Menyeragamkan konvensi momen positif (sagging) dan negatif (hogging).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah terbaliknya arah lendutan atau sudut putar saat menyusun persamaan.</p>
<h4>Poin bahasan</h4><ul><li>Momen positif menimbulkan cekungan atas (senyum) dan kelengkungan positif.</li><li>Momen negatif menimbulkan cembungan atas (cemberut).</li><li>Titik belok (inflection point) berada di M(x) = 0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sagging: M > 0, d^2y/dx^2 > 0 (bila y positif ke atas).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu buat sketsa bentuk lendutan perkiraan sebelum memulai aljabar integrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok tumpuan sederhana dengan beban tengah memiliki M > 0 di seluruh bentang sehingga melengkung ke bawah (y < 0). Balok jepit-jepit memiliki dua titik belok tempat M = 0. Latihan: pada x mana titik belok balok kantilever beban ujung? (kunci: tidak ada di bentang dalam).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda harus konsisten sepanjang satu soal.</p>
<h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 13 (salah tanda kelengkungan).</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 9.2; Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Asumsi Lendutan Kecil (dy/dx &lt;&lt; 1) dan Batas Validitasnya</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan penyederhanaan (1 + (y')^2)^(3/2) ~ 1 sah digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi apakah balok mesin memenuhi syarat lendutan kecil.</p>
<h4>Poin bahasan</h4><ul><li>Pada theta <= 0,1 rad (~5,7 deg), (theta)^2 <= 0,01 (galat < 1,5%).</li><li>Pada pegas daun sangat lentur, persamaan linear tidak lagi akurat.</li><li>Cek rasio lendutan/bentang y_max/L.</li></ul>
<h4>Definisi &amp; notasi</h4><p>tan(theta) ~ theta (radian) untuk sudut kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah menghitung theta_max, verifikasi |theta_max| < 0,1 rad.</p>
<h4>Contoh &amp; latihan</h4><p>Balok L = 2000 mm dengan y_max = 4 mm memiliki sudut tipikal < 0,004 rad sehingga galat linearisasi < 0,01%. Latihan: konversi sudut 0,05 rad ke derajat (kunci: 2,86 derajat).</p>
<h4>Batas Cakupan</h4><p>Analisis lendutan besar (elastica) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjaga validitas seluruh tabel defleksi Bab 3–6.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1972), Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Konsistensi Satuan SI (N, mm, MPa, rad) dalam Hitungan Defleksi</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan faktor 10^3, 10^6, atau 10^9 saat mencampur meter, mm, kN, dan GPa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan konversi satuan otomatis ke sistem (N, mm) sebelum substitusi rumus.</p>
<h4>Poin bahasan</h4><ul><li>1 GPa = 1000 N/mm^2; 1 kN*m = 10^6 N*mm.</li><li>1 kN/m = 1 N/mm (sangat praktis!).</li><li>Output y otomatis dalam mm dan theta dalam radian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E (N/mm^2), I (mm^4), L (mm), P (N), w (N/mm), M (N*mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah seluruh data input ke N dan mm di baris pertama perhitungan.</p>
<h4>Contoh &amp; latihan</h4><p>E = 200 GPa = 200.000 N/mm^2; w = 15 kN/m = 15 N/mm; L = 6 m = 6000 mm. Substitusi ke 5wL^4/(384EI) langsung menghasilkan mm. Latihan: ubah beban merata 24 kN/m menjadi N/mm (kunci: 24 N/mm).</p>
<h4>Batas Cakupan</h4><p>Wajib konsisten untuk seluruh bab selanjutnya.</p>
<h4>Keterkaitan</h4><p>Dipakai pada seluruh contoh terhitung Bab 2–23.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's MED, 11th ed., Bab 4.</p>
</details>
</details>

<details><summary><h2>Bab 2: Momen Inersia dan Modulus Penampang untuk Profil Balok Lazim</h2></summary>
<p><strong>Catatan:</strong> Mengulas sifat geometris penampang (I, S, A) yang mengendalikan kekakuan lentur dan kekuatan balok.</p>
<details><summary><h3>A. Momen Inersia Persegi Panjang, Lingkaran Pejal, dan Pipa Berongga</h3></summary>
<p><strong>Catatan:</strong> Rumus baku I untuk penampang dasar mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung I_x dan membandingkan pengaruh tinggi h (pangkat 3) terhadap lebar b.</p>
<h4>Poin bahasan</h4><ul><li>Persegi: I = b*h^3 / 12.</li><li>Lingkaran pejal: I = pi*d^4 / 64.</li><li>Pipa berongga: I = pi*(D^4 - d^4) / 64.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I = momen kedua luas terhadap sumbu netral (mm^4).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu orientasikan dimensi tinggi h sejajar arah beban untuk memaksimalkan I.</p>
<h4>Contoh &amp; latihan</h4><p>Balok persegi b = 50 mm, h = 100 mm memberi I = 4,17x10^6 mm^4. Bila diputar tidur (b=100, h=50), I anjlok ke 1,04x10^6 mm^4 (turun 4x!). Latihan: hitung I poros d = 40 mm (kunci: 125,7x10^3 mm^4).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk penampang simetris homogen.</p>
<h4>Keterkaitan</h4><p>Input langsung untuk EI di Bab 3–16.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix A; Beer et al. (2020).</p>
</details>
<details><summary><h3>B. Teorema Sumbu Sejajar (Steiner) untuk Profil Majemuk I, C, dan Box</h3></summary>
<p><strong>Catatan:</strong> Menghitung momen inersia penampang gabungan dengan memisahkan komponen persegi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan pusat berat y_bar dan I_total profil rakitan las.</p>
<h4>Poin bahasan</h4><ul><li>y_bar = sum(A_i * y_i) / sum(A_i).</li><li>I_total = sum(I_ci + A_i * d_i^2).</li><li>Dominasi suku A*d^2 pada sayap flens profil I.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_i = |y_i - y_bar| = jarak pusat berat bagian ke sumbu netral gabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel kolom: Bagian, A_i, y_i, A_i*y_i, I_ci, d_i, dan A_i*d_i^2.</p>
<h4>Contoh &amp; latihan</h4><p>Flens atas dan bawah profil I menanggung porsi besar I_total karena kuadrat jarak d_i dari sumbu netral. Latihan: hitung kontribusi A*d^2 dua pelat flens 100x10 mm pada jarak pusat d = 100 mm dari sumbu netral (kunci: 20x10^6 mm^4).</p>
<h4>Batas Cakupan</h4><p>Asumsi sambungan las/baut menerus tanpa slip geser antar-lapisan.</p>
<h4>Keterkaitan</h4><p>Digunakan saat merancang balok penyangga rel Bab 15.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. A.2; Gere & Goodno (2018).</p>
</details>
<details><summary><h3>C. Modulus Penampang Elastis S = I/c vs Kekakuan Lentur I</h3></summary>
<p><strong>Catatan:</strong> Membedakan parameter kendali kekuatan tegangan (S) dari parameter kendali lendutan (I).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tidak tertukar memilih profil untuk batas tegangan vs batas lendutan.</p>
<h4>Poin bahasan</h4><ul><li>sigma_max = M/S dengan S = I/c.</li><li>Defleksi berbanding terbalik dengan I = S*c.</li><li>Dua profil ber-S sama bisa memiliki I berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S = modulus penampang elastis (mm^3); c = jarak serat terluar ke sumbu netral.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan S_min untuk cek kekuatan luluh dan I_min untuk cek batas lendutan.</p>
<h4>Contoh &amp; latihan</h4><p>Profil tinggi-tipis memiliki rasio I/S lebih besar dibanding profil pendek-tebal sehingga jauh lebih kaku pada berat baja sama. Latihan: hitung S untuk persegi b = 40 mm, h = 80 mm (kunci: 42.667 mm^3).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas modulus penampang plastis Z (analisis plastis).</p>
<h4>Keterkaitan</h4><p>Kunci bagi latihan pemilihan profil Bab 16.</p>
<p><strong>Sumber:</strong> AISC Steel Construction Manual, 15th ed.</p>
</details>
<details><summary><h3>D. Efisiensi Rasio Kekakuan-per-Massa Berbagai Profil Standar</h3></summary>
<p><strong>Catatan:</strong> Membandingkan profil pejal, tabung berongga, dan profil WF/H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih bentuk penampang optimal untuk menekan bobot mesin.</p>
<h4>Poin bahasan</h4><ul><li>Tabung berongga menyingkirkan material dari sumbu netral.</li><li>Profil I/WF sangat efisien untuk lentur satu sumbu.</li><li>Profil kotak (RHS/SHS) unggul untuk lentur dua arah dan torsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks kekakuan lentur per luas: I/A = r_g^2 (kuadrat jari-jari girasi).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan I/A antar-kandidat profil pada luas A (massa/m) setara.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk beban lentur murni vertikal, profil I memiliki I_x/A jauh lebih tinggi daripada batang pejal bulat bermassa sama. Latihan: sebutkan satu keunggulan profil pipa kotak dibanding profil I jika ada beban torsi.</p>
<h4>Batas Cakupan</h4><p>Periksa tekuk lokal sayap tipis bila terlalu ramping.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke pemilihan profil Bab 16 dan kolom Buku 41.</p>
<p><strong>Sumber:</strong> Ashby (2017), Materials Selection in Mechanical Design, 5th ed.</p>
</details>
<details><summary><h3>E. Pembacaan Tabel Profil Baja Standar (WF, IPE, UNP, SHS)</h3></summary>
<p><strong>Catatan:</strong> Cara mengekstrak I_x, I_y, S_x, dan massa per meter dari tabel katalog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih profil standar pabrik tanpa salah membaca sumbu kuat vs lemah.</p>
<h4>Poin bahasan</h4><ul><li>Pembedaan sumbu kuat (x-x) dan sumbu lemah (y-y).</li><li>Konversi satuan cm^4 ke mm^4 (x 10^4).</li><li>Pengaruh massa sendiri profil pada beban merata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>1 cm^4 = 10^4 mm^4; 1 cm^3 = 10^3 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi I_x dari cm^4 ke mm^4 sebelum memasukkan ke rumus E*I.</p>
<h4>Contoh &amp; latihan</h4><p>Profil dengan I_x = 8.640 cm^4 setara dengan 86,4 x 10^6 mm^4. Kesalahan lupa faktor 10^4 membuat lendutan meleset 10.000 kali! Latihan: ubah I_x = 1.940 cm^4 ke mm^4 (kunci: 19,4 x 10^6 mm^4).</p>
<h4>Batas Cakupan</h4><p>Pastikan standar lokal (JIS/SNI/EN/AISC) sesuai ketersediaan pasar.</p>
<h4>Keterkaitan</h4><p>Dipakai langsung pada contoh terhitung Bab 4 dan Bab 16.</p>
<p><strong>Sumber:</strong> AISC Steel Construction Manual; Tabel Baja WF SNI/JIS.</p>
</details>
</details>

<details><summary><h2>Bab 3: Defleksi Balok Kantilever dengan Beban Ujung dan Beban Merata</h2></summary>
<p><strong>Catatan:</strong> Analisis lengkap balok kantilever (jepit-bebas) yang paling banyak dijumpai pada lengan robot, braket, dan poros gantung.</p>
<details><summary><h3>A. Kantilever dengan Beban Terpusat P di Ujung Bebas</h3></summary>
<p><strong>Catatan:</strong> Rumus lendutan dan sudut putar maksimum pada ujung kantilever.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung y_tip dan theta_tip secara cepat dan tepat.</p>
<h4>Poin bahasan</h4><ul><li>M(x) = -P*(L - x) (x dari tumpuan jepit).</li><li>y_tip = P*L^3 / (3*E*I).</li><li>theta_tip = P*L^2 / (2*E*I).</li></ul>
<h4>Definisi &amp; notasi</h4><p>L = panjang kantilever (mm); P = beban ujung (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi P, L, E, I dalam N dan mm untuk mendapatkan mm dan rad.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever L = 1000 mm, P = 5 kN, E = 200 GPa, I = 10x10^6 mm^4 (EI = 2x10^12): y_tip = 0,83 mm; theta_tip = 0,0013 rad. Latihan: hitung y_tip bila L digandakan ke 2000 mm (kunci: 6,67 mm, naik 8x!).</p>
<h4>Batas Cakupan</h4><p>Arah lendutan mengikuti arah gaya P.</p>
<h4>Keterkaitan</h4><p>Blok bangunan dasar metode superposisi Bab 6.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C; CalcTree (2026).</p>
</details>
<details><summary><h3>B. Kantilever dengan Beban Merata Penuh q</h3></summary>
<p><strong>Catatan:</strong> Rumus lendutan dan sudut putar beban merata di sepanjang kantilever.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan rasio lendutan beban merata vs terpusat dengan total gaya sama (W = q*L).</p>
<h4>Poin bahasan</h4><ul><li>y_tip = q*L^4 / (8*E*I).</li><li>theta_tip = q*L^3 / (6*E*I).</li><li>Dengan total beban W = q*L sama, y_tip merata hanya 3/8 (37,5%) dari terpusat ujung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q = beban merata (N/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan satuan N/mm (sama dengan kN/m) agar hasil langsung mm.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever L = 2000 mm, q = 4 N/mm, EI = 4x10^12 N*mm^2: y_tip = 2,00 mm; theta_tip = 0,0013 rad. Latihan: hitung y_tip jika total beban 8 kN dipusatkan di ujung (kunci: 5,33 mm).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk beban merata seragam sepanjang L.</p>
<h4>Keterkaitan</h4><p>Dipakai pada berat sendiri balok penyangga.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Appendix D; Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>C. Kantilever dengan Beban Terpusat di Posisi Antara a</h3></summary>
<p><strong>Catatan:</strong> Menghitung lendutan tepat di bawah beban P dan di ujung bebas L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa segmen bebas beban (a <= x <= L) tetap lurus miring.</p>
<h4>Poin bahasan</h4><ul><li>y(a) = P*a^3 / (3*E*I); theta(a) = P*a^2 / (2*E*I).</li><li>y_tip = y(a) + theta(a)*(L - a) = P*a^2*(3*L - a)/(6*E*I).</li><li>Momen lentur nol pada segmen (a, L).</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = jarak beban dari tumpuan jepit (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lendutan dan sudut di x = a, lalu proyeksikan linear sejauh (L - a).</p>
<h4>Contoh &amp; latihan</h4><p>L = 2000 mm, a = 1200 mm, P = 10 kN, EI = 6x10^12: y(a) = 0,96 mm; y_tip = 1,92 mm. Latihan: cek rumus kembali ke PL^3/(3EI) saat a = L.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup lendutan geser balok pendek.</p>
<h4>Keterkaitan</h4><p>Prinsip segmen lurus dipakai pada poros gantung Bab 14.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.2; OptimalBeam (2026).</p>
</details>
<details><summary><h3>D. Kantilever dengan Momen Ujung M_0</h3></summary>
<p><strong>Catatan:</strong> Respons lentur murni balok kantilever dengan momen konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan dan sudut putar akibat momen kopel ujung.</p>
<h4>Poin bahasan</h4><ul><li>Kurva elastik berbentuk busur lingkaran.</li><li>y_tip = M_0*L^2 / (2*E*I).</li><li>theta_tip = M_0*L / (E*I).</li></ul>
<h4>Definisi &amp; notasi</h4><p>M_0 = momen kopel di ujung bebas (N*mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi M_0 dalam N*mm dan L dalam mm.</p>
<h4>Contoh &amp; latihan</h4><p>L = 1000 mm, M_0 = 2 kN*m (2x10^6 N*mm), EI = 2x10^12: y_tip = 0,50 mm; theta_tip = 0,0010 rad. Latihan: hitung y_tip bila M_0 = 6 kN*m (kunci: 1,50 mm).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada lentur murni elastis linear.</p>
<h4>Keterkaitan</h4><p>Digunakan pada analisis beban momen campuran Bab 18.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Appendix D.</p>
</details>
<details><summary><h3>E. Sensitivitas Ekstrem Panjang Kantilever (Hukum Pangkat Tiga)</h3></summary>
<p><strong>Catatan:</strong> Menekankan dampak perubahan panjang L terhadap lendutan dan tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kesalahan memanjangkan braket tanpa memperbesar profil.</p>
<h4>Poin bahasan</h4><ul><li>Lendutan naik 2^3 = 8x saat L digandakan (beban titik).</li><li>Lendutan naik 2^4 = 16x saat L digandakan (beban merata).</li><li>Kebutuhan pengaku (rib/brace) pada braket panjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio y_2/y_1 = (L_2/L_1)^3 untuk beban titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang y_tip setiap kali panjang lengan desain bertambah >= 10%.</p>
<h4>Contoh &amp; latihan</h4><p>Menambah panjang lengan robot dari 500 mm ke 600 mm (+20%) menaikkan lendutan ujung sebesar (1,2)^3 - 1 = +72,8%. Latihan: hitung kenaikan lendutan bila L naik 15% (kunci: +52,1%).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk penampang seragam.</p>
<h4>Keterkaitan</h4><p>Memperkuat kriteria kekakuan Bab 9 dan Bab 16.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 4.</p>
</details>
</details>

<details><summary><h2>Bab 4: Defleksi Balok Tumpuan Sederhana dengan Beban Terpusat Tengah Bentang</h2></summary>
<p><strong>Catatan:</strong> Konfigurasi balok paling mendasar di dunia teknik: sendi-rol dengan beban terpusat simetris maupun eksentris.</p>
<details><summary><h3>A. Beban Terpusat Simetris Tengah Bentang (P*L^3 / 48*E*I)</h3></summary>
<p><strong>Catatan:</strong> Lendutan maksimum di tengah dan sudut putar di kedua tumpuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung y_max dan theta_A dengan cepat.</p>
<h4>Poin bahasan</h4><ul><li>Simetri penuh: theta = 0 di x = L/2.</li><li>y_max = P*L^3 / (48*E*I) (16x lebih kaku dari kantilever L sama!).</li><li>theta_A = theta_B = P*L^2 / (16*E*I).</li></ul>
<h4>Definisi &amp; notasi</h4><p>L = jarak bersih antar-tumpuan sendi dan rol (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan satuan konsisten N dan mm.</p>
<h4>Contoh &amp; latihan</h4><p>L = 4000 mm, P = 20 kN, E = 200 GPa, I = 80x10^6 mm^4 (EI = 16x10^12): y_max = 1,67 mm; theta_A = 0,0013 rad. Latihan: hitung y_max bila P = 30 kN (kunci: 2,50 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi tumpuan bebas berotasi tanpa gesekan momen.</p>
<h4>Keterkaitan</h4><p>Pembanding utama terhadap jepit-jepit (1/4 nya) di Bab 6.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C; CalcTree (2026).</p>
</details>
<details><summary><h3>B. Beban Merata Penuh pada Balok Tumpuan Sederhana</h3></summary>
<p><strong>Catatan:</strong> Rumus klasik 5*q*L^4 / (384*E*I) untuk beban lantai dan berat sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan beban merata dan beban titik di tengah bentang.</p>
<h4>Poin bahasan</h4><ul><li>y_max = 5*q*L^4 / (384*E*I).</li><li>theta_A = q*L^3 / (24*E*I).</li><li>Posisi maksimum tepat di x = L/2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q = intensitas beban merata (N/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Superposisikan y_w + y_P bila keduanya bekerja di tengah bentang.</p>
<h4>Contoh &amp; latihan</h4><p>L = 6000 mm, q = 15 N/mm, E = 200 GPa, I = 86,4x10^6 mm^4: y_w = 14,65 mm. Ditambah P = 20 kN di tengah (y_P = 5,21 mm) memberi y_total = 19,86 mm. Latihan: cek terhadap batas L/250 = 24 mm.</p>
<h4>Batas Cakupan</h4><p>Khusus tumpuan sederhana; jepit-jepit memberi 1/5 nya.</p>
<h4>Keterkaitan</h4><p>Contoh klasik di Bab 12 dan Bab 16.</p>
<p><strong>Sumber:</strong> CalcTree (2026); Beer et al. (2020), Appendix D.</p>
</details>
<details><summary><h3>C. Beban Terpusat Tidak Simetris (a != b)</h3></summary>
<p><strong>Catatan:</strong> Menghitung lendutan di bawah beban dan posisi lendutan maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa y_max selalu berada dekat tengah bentang, bukan tepat di bawah beban P.</p>
<h4>Poin bahasan</h4><ul><li>y_P = P*a^2*b^2 / (3*E*I*L).</li><li>Posisi maksimum x_m = sqrt((L^2 - b^2)/3) dari tumpuan A (bila a >= b).</li><li>Selisih antara y(L/2) dan y_max umumnya < 3%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a + b = L; a >= b.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y_P lalu bandingkan terhadap y_max = P*b*(L^2 - b^2)^(3/2) / (9*sqrt(3)*E*I*L).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk L = 6 m, a = 4 m, b = 2 m, posisi x_m = sqrt((36-4)/3) = 3,266 m (hanya 0,266 m dari tengah bentang 3 m). Latihan: hitung x_m jika a = 5 m dan b = 1 m (kunci: 3,416 m).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk satu beban titik.</p>
<h4>Keterkaitan</h4><p>Dikerjakan ulang dengan fungsi Macaulay Bab 7.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C; OptimalBeam (2026).</p>
</details>
<details><summary><h3>D. Dua Beban Simetris (Third-Point dan Quarter-Point)</h3></summary>
<p><strong>Catatan:</strong> Rumus praktis untuk dua beban sama besar simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai pengurangan lendutan dibanding beban tunggal di tengah.</p>
<h4>Poin bahasan</h4><ul><li>y_max = P*a*(3*L^2 - 4*a^2) / (24*E*I).</li><li>Third-point (a = L/3): 23*P*L^3 / (648*E*I).</li><li>Quarter-point (a = L/4): 11*P*L^3 / (384*E*I).</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = jarak masing-masing beban dari tumpuan terdekat.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi a dan L dalam mm.</p>
<h4>Contoh &amp; latihan</h4><p>Memasang dua beban P masing-masing di L/3 memberi y_max = 0,0355*PL^3/EI vs 0,0417*PL^3/EI jika 2P dikumpulkan di tengah (-14,8%). Latihan: hitung koefisien C untuk quarter-point (kunci: 11/384 = 0,02865).</p>
<h4>Batas Cakupan</h4><p>Khusus sepasang beban simetris.</p>
<h4>Keterkaitan</h4><p>Berguna pada balok penyangga dua roda troli derek.</p>
<p><strong>Sumber:</strong> CalcTree (2026); Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>E. Pengaruh Tumpuan Jepit-Jepit terhadap Penurunan Lendutan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pengurangan lendutan saat rotasi tumpuan ditahan penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa sambungan kaku drastis menaikkan kekakuan balok.</p>
<h4>Poin bahasan</h4><ul><li>Beban tengah: jepit-jepit PL^3/(192EI) = 1/4 sendi-rol.</li><li>Beban merata: jepit-jepit qL^4/(384EI) = 1/5 sendi-rol.</li><li>Tumpuan nyata berada di antara keduanya (semi-rigid).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kekakuan tumpuan jepit terhadap sendi-rol.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan mengasumsikan jepit penuh kecuali sambungan benar-benar menahan momen penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Bila sambungan las tipis dianggap jepit padahal sebenarnya mendekati sendi, lendutan aktual bisa 4 sampai 5 kali lipat prediksi. Latihan: berapa kali lipat penurunan lendutan beban merata jika diubah dari sendi-rol ke jepit-jepit? (kunci: 5x).</p>
<h4>Batas Cakupan</h4><p>Sambungan semi-rigid tidak dibahas rinci.</p>
<h4>Keterkaitan</h4><p>Mencegah salah asumsi tumpuan di Bab 13.</p>
<p><strong>Sumber:</strong> OptimalBeam (2026); Gere & Goodno (2018).</p>
</details>

<details><summary><h3>F. Ringkasan Perbandingan Koefisien Defleksi Tumpuan Sederhana vs Jepit</h3></summary>
<p><strong>Catatan:</strong> Tabel perbandingan cepat koefisien C untuk membedakan konfigurasi tumpuan pada beban titik dan merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih konfigurasi tumpuan paling efektif untuk menekan lendutan hingga seperlima kalinya.</p>
<h4>Poin bahasan</h4><ul><li>Sendi-rol titik tengah: C = 1/48; jepit-jepit titik tengah: C = 1/192.</li><li>Sendi-rol merata: C = 5/384; jepit-jepit merata: C = 1/384.</li><li>Propped cantilever merata: C ~ 1/185.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_max = C * P*L^3/(E*I) atau C * q*L^4/(E*I).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan y_sendi-rol dengan 0,25 (titik) atau 0,20 (merata) untuk estimasi jepit-jepit.</p>
<h4>Contoh &amp; latihan</h4><p>Pada L = 4 m, beban merata memberi y = 10 mm di tumpuan sederhana; dengan jepit-jepit sempurna, y turun menjadi 2,0 mm. Latihan: hitung rasio pengurangan lendutan pada propped cantilever beban merata (kunci: 185/(384/5) ~ 2,41x lebih kaku).</p>
<h4>Batas Cakupan</h4><p>Sambungan lapangan nyata sering semi-rigid di antara kedua nilai tersebut.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perbandingan lanjutan di Bab 6.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C; CalcTree (2026).</p>
</details>
</details>

<details><summary><h2>Bab 5: Integrasi Langsung Persamaan Garis Elastik dengan Syarat Batas Tumpuan</h2></summary>
<p><strong>Catatan:</strong> Metode klasik double integration untuk menurunkan persamaan y(x) secara eksak pada beban polinomial.</p>
<details><summary><h3>A. Langkah Sistematis Metode Integrasi Ganda</h3></summary>
<p><strong>Catatan:</strong> Prosedur 4 langkah dari FBD hingga evaluasi konstanta integrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan rumus lendutan balok tanpa bergantung pada tabel.</p>
<h4>Poin bahasan</h4><ul><li>Cari reaksi tumpuan dari kesetimbangan.</li><li>Tulis fungsi momen M(x) per segmen.</li><li>Integrasi dua kali terhadap x untuk memperoleh EI*theta dan EI*y.</li><li>Tentukan C1 dan C2 dari syarat batas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C1, C2 = konstanta integrasi per segmen.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ada n segmen momen, gunakan 2n konstanta (dari syarat batas dan syarat kontinuitas).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kantilever beban ujung P (asal x=0 di jepit), M(x) = -P(L-x), integrasi ganda memberi EI*y = -PLx^2/2 + Px^3/6 + C1*x + C2. Dengan y(0)=0 dan y'(0)=0 didapat C1=C2=0. Latihan: turunkan kembali y(L) (kunci: -PL^3/3EI).</p>
<h4>Batas Cakupan</h4><p>Menjadi rumit bila banyak diskontinuitas beban (gunakan Macaulay Bab 7).</p>
<h4>Keterkaitan</h4><p>Dasar bagi metode Macaulay dan momen-luas.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.2; Beer et al. (2020), Sec. 9.3.</p>
</details>
<details><summary><h3>B. Katalog Syarat Batas Tumpuan dan Syarat Kontinuitas</h3></summary>
<p><strong>Catatan:</strong> Memetakan kondisi matematis untuk sendi, rol, jepit, dan sambungan segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan syarat batas tanpa kekeliruan.</p>
<h4>Poin bahasan</h4><ul><li>Sendi/rol: y = 0.</li><li>Jepit: y = 0 dan dy/dx = 0.</li><li>Kontinuitas antar-segmen: y_kiri = y_kanan dan theta_kiri = theta_kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kondisi batas geometris (essential boundary conditions).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kembali apakah jumlah persamaan syarat batas sama persis dengan jumlah konstanta.</p>
<h4>Contoh &amp; latihan</h4><p>Balok tumpuan sederhana dua segmen membutuhkan 4 konstanta: 2 dari y(0)=0 dan y(L)=0, serta 2 dari kontinuitas y dan theta di titik perubahan beban x = a. Latihan: sebutkan syarat batas di ujung bebas kantilever (kunci: M=0 dan V=0, bukan y=0).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tumpuan pegas elastis (Bab 19).</p>
<h4>Keterkaitan</h4><p>Mencegah galat syarat batas Bab 13.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 9.3.</p>
</details>
<details><summary><h3>C. Integrasi Balok Overhang (Ujung Menggantung)</h3></summary>
<p><strong>Catatan:</strong> Menangani dua segmen momen dengan satu ujung bebas di luar tumpuan rol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan ujung overhang secara analitik.</p>
<h4>Poin bahasan</h4><ul><li>Reaksi tumpuan dapat bernilai negatif (uplift) bila beban overhang besar.</li><li>Kontinuitas rotasi di tumpuan tengah B sangat penting.</li><li>Ujung overhang sering melendut paling besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = panjang overhang di luar rol B; L = bentang utama A-B.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan y(0)=0, y(L)=0, dan kontinuitas di x = L.</p>
<h4>Contoh &amp; latihan</h4><p>Pada beban ujung overhang P di luar bentang L, lendutan ujung mengikuti y_tip = P*a^2*(L + a)/(3*E*I). Latihan: hitung y_tip bila L = 4 m, a = 1 m, P = 10 kN, EI = 5x10^12 N*mm^2 (kunci: 3,33 mm).</p>
<h4>Batas Cakupan</h4><p>Pastikan tumpuan A diikat menahan gaya tarik angkat (uplift).</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan pada balok rel mesin Bab 15.</p>
<p><strong>Sumber:</strong> OptimalBeam (2026); Hibbeler (2017).</p>
</details>
<details><summary><h3>D. Integrasi Balok Beban Segitiga (Beban Merata Linear)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan distribusi beban linear q(x) = q_0 * x / L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan konstanta dan lokasi y_max beban hidrostatik.</p>
<h4>Poin bahasan</h4><ul><li>M(x) berupa polinomial pangkat 3.</li><li>y(x) berupa polinomial pangkat 5.</li><li>Lokasi y_max bergeser dari L/2 menuju ujung beban lebih besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q_0 = intensitas maksimum di ujung kanan (N/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Integrasi eksak: y_max = 0,00652 * q_0 * L^4 / (E*I) di x = 0,519*L.</p>
<h4>Contoh &amp; latihan</h4><p>Pada L = 4 m dan q_0 = 10 N/mm, posisi lendutan maksimum bukan di 2,00 m melainkan 2,076 m dari ujung nol. Latihan: cek reaksi tumpuan kiri vs kanan beban segitiga (kunci: q_0*L/6 vs q_0*L/3).</p>
<h4>Batas Cakupan</h4><p>Beban merata tak teratur lebih mudah dengan integrasi numerik.</p>
<h4>Keterkaitan</h4><p>Melengkapi kasus beban standar Bab 4.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 9.3.</p>
</details>
<details><summary><h3>E. Pemeriksaan Mandiri Solusi Polinomial y(x)</h3></summary>
<p><strong>Catatan:</strong> Menguji kebenaran hasil integrasi lewat diferensiasi balik dan cek dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangkap kesalahan koefisien aljabar sebelum memakai angka desain.</p>
<h4>Poin bahasan</h4><ul><li>Diferensiasi balik 2x harus mengembalikan M(x).</li><li>Evaluasi syarat batas pada x = 0 dan x = L harus tepat nol.</li><li>Cek dimensi suku: semua suku berdimensi mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji konsistensi diferensial dan dimensional.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lakukan cek silang cepat pada minimal satu titik khusus (misal x = L/2).</p>
<h4>Contoh &amp; latihan</h4><p>Bila hasil EI*y mengandung suku x^3 dan L^2*x dengan koefisien berbeda pangkat total, pasti terjadi kesalahan aljabar saat integrasi. Latihan: verifikasi pangkat total panjang L pada rumus 5qL^4/(384EI) (kunci: [N/mm]*[mm^4]/([N/mm^2]*[mm^4]) = mm).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh derivasi simbolik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan disiplin verifikasi sebelum Macaulay Bab 7.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.2.</p>
</details>
</details>

<details><summary><h2>Bab 6: Metode Superposisi dan Tabel Defleksi Balok Baku</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan solusi dasar dari tabel untuk menyelesaikan beban majemuk dan balok statis tak tentu dengan cepat.</p>
<details><summary><h3>A. Prinsip Superposisi Linear pada Balok Elastis</h3></summary>
<p><strong>Catatan:</strong> Menjumlahkan efek lendutan dan sudut putar dari tiap beban secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah masalah kompleks menjadi 2–3 kasus tabel standar.</p>
<h4>Poin bahasan</h4><ul><li>Berlaku hanya pada material linear elastis dan lendutan kecil.</li><li>Arah tanda penjumlahan harus konsisten.</li><li>Titik maksimum gabungan belum tentu sama dengan masing-masing titik maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_total(x) = sum(y_i(x)); theta_total(x) = sum(theta_i(x)).</p>
<h4>Rumus &amp; prosedur</h4><p>Uraikan beban, cari y_i di koordinat x target yang sama, lalu jumlahkan aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Balok kantilever memikul P di ujung dan q merata memiliki y_tip = PL^3/(3EI) + qL^4/(8EI). Latihan: mengapa prinsip superposisi gagal jika material sudah meluluh plastis?</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk kolom dengan gaya aksial besar (non-linear P-delta).</p>
<h4>Keterkaitan</h4><p>Menjadi metode kerja paling populer dalam praktik rekayasa.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.5; Beer et al. (2020), Sec. 9.5.</p>
</details>
<details><summary><h3>B. Menyelesaikan Balok Statis Tak Tentu (Propped Cantilever)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan syarat y_B = 0 untuk menemukan reaksi tumpuan redundan R_B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencari reaksi dan lendutan maksimum kantilever bertumpu rol di ujung.</p>
<h4>Poin bahasan</h4><ul><li>Pilih R_B sebagai gaya redundan.</li><li>Superposisikan y_beban (turun) + y_R_B (naik) = 0.</li><li>Beban merata memberi R_B = 3*q*L/8.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_B = gaya reaksi tumpuan rol redundan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: hitung delta_B akibat beban saja, setel R_B*L^3/(3EI) = delta_B, selesaikan R_B.</p>
<h4>Contoh &amp; latihan</h4><p>Pada propped cantilever beban merata q: qL^4/(8EI) = R_B*L^3/(3EI) sehingga R_B = 3qL/8 dan momen jepit M_A = -qL^2/8. Latihan: cari R_B jika beban terpusat P ada di tengah bentang (kunci: 5P/16).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada EI konstan.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar metode gaya pada balok kontinu.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.6; OptimalBeam (2026).</p>
</details>
<details><summary><h3>C. Balok Menerus Dua Bentang Sama Panjang</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan dua bentang simetris dengan kondisi kemiringan nol di tumpuan tengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan simetri untuk memetakan dua bentang menjadi propped cantilever.</p>
<h4>Poin bahasan</h4><ul><li>Tumpuan tengah B bertindak seperti jepit sempurna bila beban simetris.</li><li>Momen negatif puncak di B = -q*L^2/8.</li><li>Lendutan maksimum ~ q*L^4 / (185*E*I) di 0,4215*L dari ujung luar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L = panjang masing-masing bentang.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tabel balok menerus atau pecah menjadi dua propped cantilever simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dua bentang berbeban merata sama, reaksi tengah R_B = 5qL/4 (menanggung 62,5% total beban!), bukan 50%. Latihan: hitung reaksi tumpuan tepi R_A dan R_C (kunci: 3qL/8 masing-masing).</p>
<h4>Batas Cakupan</h4><p>Beban asimetris satu bentang memerlukan persamaan kompatibilitas penuh.</p>
<h4>Keterkaitan</h4><p>Terkait balok penyangga banyak bantalan.</p>
<p><strong>Sumber:</strong> CalcTree (2026); Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Navigasi Cepat Tabel Defleksi (Roark&#x27;s &amp; Shigley Appendix A-9)</h3></summary>
<p><strong>Catatan:</strong> Cara memilih entri tabel yang tepat tanpa terbalik arah atau posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengecek konsistensi rumus tabel menggunakan kasus batas sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi definisi asal sumbu x.</li><li>Periksa apakah tabel memakai w total atau q per panjang.</li><li>Uji batas a = L atau a = L/2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji batas aljabar rumus tabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum memakai rumus tabel yang jarang dipakai, substitusi kasus batas sederhana untuk memastikan kesesuaiannya.</p>
<h4>Contoh &amp; latihan</h4><p>Rumus cantilever beban pada a, y_tip = Pa^2(3L-a)/(6EI), saat diuji a = L memberi 2PL^3/(6EI) = PL^3/(3EI) (terverifikasi!). Latihan: uji batas a = L/2 pada rumus Pa^2b^2/(3EIL) (kunci: PL^3/(48EI)).</p>
<h4>Batas Cakupan</h4><p>Pastikan tanda arah y tabel tidak tercampur.</p>
<h4>Keterkaitan</h4><p>Pendamping langsung Bab 3, 4, dan 18.</p>
<p><strong>Sumber:</strong> Young, Budynas & Sadegh (2020), Roark's Formulas, 9th ed.; Shigley Table A-9.</p>
</details>
<details><summary><h3>E. Kesalahan Penjumlahan Posisi Lendutan Maksimum Berbeda</h3></summary>
<p><strong>Catatan:</strong> Melarang menjumlahkan y_max beban A dan y_max beban B jika letaknya tidak sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari over-estimation berlebihan pada superposisi beban tak simetris.</p>
<h4>Poin bahasan</h4><ul><li>y_max,A di x_1 dan y_max,B di x_2 tidak boleh dijumlah mentah.</li><li>Jumlah mentah hanya valid sebagai batas atas kasar.</li><li>Gunakan evaluasi di beberapa titik x lalu ambil puncak kurva.</li></ul>
<h4>Definisi &amp; notasi</h4><p>max(f(x) + g(x)) <= max(f(x)) + max(g(x)).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua fungsi di minimal 5 titik (misal 0,25L, 0,4L, 0,5L, 0,6L, 0,75L) untuk mencari puncak nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Beban merata puncak di x = 0,5L dan beban titik puncak di x = 0,2L: penjumlahan y_max masing-masing terlalu tinggi, gunakan evaluasi x sama. Latihan: kapan jumlah y_max tepat sama dengan y_total,max?</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh superposisi grafik.</p>
<h4>Keterkaitan</h4><p>Mencegah bias perhitungan Bab 12.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 9.5.</p>
</details>
</details>

<details><summary><h2>Bab 7: Fungsi Singularitas Macaulay untuk Beban Sebagian Bentang</h2></summary>
<p><strong>Catatan:</strong> Satu persamaan momen tunggal yang berlaku untuk seluruh bentang balok dengan banyak beban diskrit maupun merata sebagian.</p>
<details><summary><h3>A. Definisi Kurung Siku Macaulay &lt;x - a&gt;^n dan Aturan Evaluasinya</h3></summary>
<p><strong>Catatan:</strong> Konsep fungsi tangga dan ramp untuk menyatukan beban diskontinuitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi <x - a>^n secara tepat di kiri dan kanan titik beban x = a.</p>
<h4>Poin bahasan</h4><ul><li>Jika x < a, maka <x - a>^n = 0.</li><li>Jika x >= a, maka <x - a>^n = (x - a)^n.</li><li>Berlaku untuk n >= 0 (fungsi tangga n=0, ramp n=1, parabola n=2).</li></ul>
<h4>Definisi &amp; notasi</h4><p><x - a>^n = kurung singularitas Macaulay.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menjabarkan (x - a)^n menjadi x^2 - 2ax + a^2 di dalam kurung Macaulay.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk beban titik P = 10 kN di a = 2 m, suku momennya adalah -10<x - 2>^1 kN*m. Di x = 1,5 m bernilai 0; di x = 3,0 m bernilai -10 kN*m. Latihan: evaluasi 5<x - 2>^2 di x = 1,9 m dan x = 4,0 m (kunci: 0 dan 20).</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan cek kesetimbangan reaksi tumpuan awal.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan kasus multi-beban Bab 5.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's MED, 11th ed., Sec. 3-3 & 4-5; Hibbeler (2017).</p>
</details>
<details><summary><h3>B. Aturan Integrasi Suku Singularitas untuk Momen, Sudut, dan Lendutan</h3></summary>
<p><strong>Catatan:</strong> Mengintegrasikan suku <x - a>^n sama seperti polinomial biasa tanpa menambah banyak konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hanya memakai dua konstanta C1 dan C2 untuk seluruh panjang balok.</p>
<h4>Poin bahasan</h4><ul><li>Integral <x - a>^n dx = <x - a>^(n+1) / (n+1) untuk n >= 0.</li><li>Fungsi impuls momen <x - a>^-1 terintegrasi menjadi <x - a>^0.</li><li>Hanya dua konstanta global C1 dan C2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan global EI*theta dan EI*y.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan tanda kurung siku sepanjang integrasi hingga langkah substitusi angka akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Suku beban merata mulai di a, -q<x - a>^0, memberi suku momen -q/2 <x - a>^2, sudut -q/6 <x - a>^3, dan lendutan -q/24 <x - a>^4. Latihan: turunkan integral kedua dari M_0<x - a>^0 (kunci: M_0/2 * <x - a>^2).</p>
<h4>Batas Cakupan</h4><p>EI dianggap konstan sepanjang bentang.</p>
<h4>Keterkaitan</h4><p>Sangat efisien untuk diprogram di Python atau Excel.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-5; Gere & Goodno (2018).</p>
</details>
<details><summary><h3>C. Menangani Beban Merata yang Berhenti Sebelum Ujung Balok</h3></summary>
<p><strong>Catatan:</strong> Trik menambahkan beban +q mulai di x = b untuk membatalkan beban -q yang dimulai di x = a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan beban merata sebagian (a <= x <= b) ke bentuk Macaulay.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip beban penyeimbang agar fungsi tetap aktif sampai ujung L.</li><li>Dua suku berlawanan tanda: -q<x - a>^2/2 + q<x - b>^2/2.</li><li>Tidak perlu membagi domain menjadi tiga bagian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = titik mulai beban merata; b = titik akhir beban merata.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lanjutkan beban ke kanan lalu batalkan dengan tanda kebalikan di x = b.</p>
<h4>Contoh &amp; latihan</h4><p>Beban merata 10 N/mm dari x = 1 m hingga x = 3 m pada balok L = 5 m ditulis dalam momen sebagai -5<x-1>^2 + 5<x-3>^2 kN*m. Latihan: evaluasi kontribusinya di x = 4 m (kunci: -45 + 5 = -40 kN*m).</p>
<h4>Batas Cakupan</h4><p>Periksa keseimbangan reaksi tumpuan sebelum menyusun suku M(x).</p>
<h4>Keterkaitan</h4><p>Mempermudah analisis beban parsial Bab 15.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); Beer et al. (2020).</p>
</details>
<details><summary><h3>D. Momen Kopel Terpusat dalam Notasi Singularitas</h3></summary>
<p><strong>Catatan:</strong> Menyatakan momen luar M_0 di posisi x = a menggunakan <x - a>^0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konsistensi tanda momen kopel searah vs berlawanan jarum jam.</p>
<h4>Poin bahasan</h4><ul><li>Momen kopel melompat nilai M(x) di x = a tanpa mengubah geser V(x).</li><li>M_0 berlawanan jarum jam memberi lompatan turun atau naik sesuai konvensi.</li><li>Suku sudut: M_0<x - a>^1; suku lendutan: M_0<x - a>^2/2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>M_0<x - a>^0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek lompatan diagram momen di x = a untuk memastikan tanda suku tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Bila balok tumpuan sederhana mendapat momen positif M_0 di tengah, ia menyumbang M_0<x - L/2>^1 pada EI*theta. Latihan: nilai suku M_0<x - 2>^0 di x = 1 m dan x = 2,5 m (kunci: 0 dan M_0).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada momen kopel ideal titik.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 18.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 3-3.</p>
</details>
<details><summary><h3>E. Implementasi Cepat Macaulay dalam Spreadsheet/Skrip Desain</h3></summary>
<p><strong>Catatan:</strong> Mengganti evaluasi <x - a> dengan fungsi MAX(0, x - a) di spreadsheet atau Python.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun kurva y(x) 100 titik dalam hitungan detik.</p>
<h4>Poin bahasan</h4><ul><li>max(0, x - a)^n langsung mengimplementasikan aturan Macaulay.</li><li>Plotting kurva geser, momen, sudut, dan lendutan sekaligus.</li><li>Pencarian otomatis lokasi y_max dan theta_max.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi MAX(0, x - a).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom posisi x dari 0 hingga L dengan langkah dx = L/50, lalu evaluasi rumus global.</p>
<h4>Contoh &amp; latihan</h4><p>Di Excel/Python, suku -10*<x-2>^3/6 ditulis sebagai -10*(MAX(0, x-2))^3/6. Latihan: sebutkan satu keunggulan Macaulay dibanding integrasi per segmen saat memplot 100 titik.</p>
<h4>Batas Cakupan</h4><p>Tetap verifikasi kasus khusus dengan rumus tabel Bab 4.</p>
<h4>Keterkaitan</h4><p>Membantu pemeriksaan silang Bab 23.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-5.</p>
</details>
</details>

<details><summary><h2>Bab 8: Sudut Rotasi Ujung Balok dan Kemiringan di Lokasi Bantalan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Mengapa kemiringan poros di lokasi bantalan sering lebih kritis daripada lendutan di tengah bentang.</p>
<details><summary><h3>A. Batas Kemiringan (Misalignment) Bantalan Gelinding</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan sudut rotasi theta hasil hitungan balok terhadap toleransi katalog bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kerusakan dini bantalan akibat poros terlalu melentur.</p>
<h4>Poin bahasan</h4><ul><li>Bantalan bola alur dalam (deep groove) umumnya toleran <= 0,001 rad (~3–4 menit busur).</li><li>Bantalan rol silindris sangat sensitif (<= 0,0005 rad).</li><li>Bantalan bola/rol penyetel sendiri (self-aligning) jauh lebih toleran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_bantalan = |dy/dx| di posisi tumpuan (radian); 1 rad = 57,3 derajat = 3438 menit busur.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan theta_bantalan terhadap batas katalog SKF/Shigley (Table 7-2).</p>
<h4>Contoh &amp; latihan</h4><p>Sudut 0,0015 rad setara 0,086 derajat atau 5,16 menit busur, melebihi batas bantalan rol silindris biasa. Latihan: konversi 0,0008 rad ke menit busur (kunci: 2,75 menit busur).</p>
<h4>Batas Cakupan</h4><p>Pemilihan tipe bantalan detail ada di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 4 ke desain poros Buku 04 (Bab 14).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5; SKF Catalogue.</p>
</details>
<details><summary><h3>B. Dampak Kemiringan terhadap Kontak Gigi Roda Gigi</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana sudut theta di posisi roda gigi memicu beban tepi tidak merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas kemiringan poros di titik pemasangan roda gigi.</p>
<h4>Poin bahasan</h4><ul><li>Batas umum kemiringan di roda gigi lurus <= 0,0005 rad.</li><li>Beban terpusat di satu ujung gigi (edge loading) mempercepat pitting.</li><li>Pentingnya jarak bantalan sedekat mungkin ke roda gigi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_gigi = |dy/dx| di posisi bidang roda gigi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa theta tepat di koordinat x roda gigi, bukan hanya di tumpuan.</p>
<h4>Contoh &amp; latihan</h4><p>Memasang roda gigi di tengah bentang panjang simetris memberi theta ~ 0; memasangnya di posisi eksentris memicu kemiringan signifikan. Latihan: sebutkan dampak utama jika theta di roda gigi heliks melampaui batas.</p>
<h4>Batas Cakupan</h4><p>Analisis modifikasi profil gigi (crowning) di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 12 (batas lendutan dan rotasi kerja).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5; AGMA 2001-D04.</p>
</details>
<details><summary><h3>C. Hubungan Kemiringan dan Posisi Maksimum pada Beban Simetris vs Asimetris</h3></summary>
<p><strong>Catatan:</strong> Mengenali di mana sudut putar maksimum selalu terjadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa lokasi kemiringan kritis pada tumpuan terpendek.</p>
<h4>Poin bahasan</h4><ul><li>Pada balok tumpuan sederhana, theta terbesar selalu di tumpuan.</li><li>Pada beban eksentris, theta lebih besar berada di sisi bentang yang lebih panjang atau lebih dekat beban? (dekat beban!).</li><li>Pada kantilever, theta terbesar di ujung bebas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_A = P*b*(L^2 - b^2) / (6*E*I*L).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua theta tumpuan bila beban tidak simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Pada L = 1000 mm, a = 300 mm, b = 700 mm: theta di tumpuan kiri (dekat beban) jauh lebih besar dibanding tumpuan kanan. Latihan: cek rumus kembali ke PL^2/(16EI) saat b = L/2.</p>
<h4>Batas Cakupan</h4><p>Asumsi tumpuan sederhana bebas rotasi.</p>
<h4>Keterkaitan</h4><p>Dipakai pada pengecekan bantalan poros Bab 14.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C.</p>
</details>
<details><summary><h3>D. Mengurangi Sudut Rotasi tanpa Memperbesar Diameter Poros</h3></summary>
<p><strong>Catatan:</strong> Trik memperpendek jarak antar-bantalan atau menempatkan roda gigi lebih simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih perubahan tata letak murah untuk memenuhi syarat kemiringan.</p>
<h4>Poin bahasan</h4><ul><li>Karena theta ~ L^2, memperpendek L sebesar 20% memangkas theta sebesar 36%.</li><li>Menggeser posisi beban mendekati tumpuan mengurangi momen dan sudut.</li><li>Menambah bantalan penyangga ketiga bila perlu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio theta_2/theta_1 = (L_2/L_1)^2 untuk beban titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi dampak memperpendek bentang sebelum membesarkan diameter poros.</p>
<h4>Contoh &amp; latihan</h4><p>Memperpendek bentang poros dari 500 mm ke 400 mm memangkas theta tumpuan sebesar 1 - (0,8)^2 = 36%. Latihan: hitung penurunan theta jika L dipotong dari 1000 mm ke 850 mm (kunci: 27,8%).</p>
<h4>Batas Cakupan</h4><p>Tetap cek batas ruang pemasangan komponen.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 9 (kekakuan lentur).</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 10.</p>
</details>
<details><summary><h3>E. Pemeriksaan Silang Konversi Radian, Derajat, dan Menit Busur</h3></summary>
<p><strong>Catatan:</strong> Mencegah salah baca batas katalog yang memakai derajat atau arcmin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga akurasi perbandingan angka kecil.</p>
<h4>Poin bahasan</h4><ul><li>1 derajat = 60 menit busur (arcmin).</li><li>1 radian = 57,296 derajat.</li><li>Batas umum 0,001 rad ~ 0,057 deg ~ 3,44 arcmin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>arcmin = rad * 3437,75.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu samakan satuan kedua angka sebelum menyatakan lulus/gagal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika katalog menyebut batas 2 menit busur, maka batas radian = 2 / 3437,75 = 0,000582 rad. Latihan: konversi 0,05 derajat ke radian (kunci: 0,000873 rad).</p>
<h4>Batas Cakupan</h4><p>Cek apakah katalog mencantumkan batas dalam derajat atau persen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan disiplin Bab 23.</p>
<p><strong>Sumber:</strong> SKF Catalogue; ISO 582.</p>
</details>
</details>

<details><summary><h2>Bab 9: Kekakuan Lentur Balok sebagai Kriteria Desain selain Kekuatan</h2></summary>
<p><strong>Catatan:</strong> Mengapa banyak balok mesin dan poros gagal secara fungsi akibat terlalu lentur padahal tegangannya masih jauh di bawah batas luluh.</p>
<details><summary><h3>A. Desain Berbasis Kekuatan (Strength) vs Kekakuan (Stiffness)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan faktor penentu diameter/profil pada dua kriteria berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kriteria mana yang paling mengikat (governing).</p>
<h4>Poin bahasan</h4><ul><li>Kekuatan bergantung pada S_y dan modulus penampang S.</li><li>Kekakuan bergantung pada modulus E dan momen inersia I.</li><li>Mengganti baja lunak ke baja mutu tinggi TIDAK menaikkan kekakuan!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kekakuan balok k = P / y_max (N/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dimensi minimum dari syarat kekuatan dan syarat kekakuan secara terpisah, lalu ambil ukuran yang lebih besar.</p>
<h4>Contoh &amp; latihan</h4><p>Baja AISI 1020 (Sy = 350 MPa) dan AISI 4340 (Sy = 1000 MPa) sama-sama memiliki E ~ 205 GPa. Mengganti material tidak akan menurunkan lendutan sedikit pun! Latihan: berapa kali lipat lendutan balok aluminium (E = 70 GPa) dibanding baja (E = 210 GPa) pada profil sama? (kunci: 3x).</p>
<h4>Batas Cakupan</h4><p>Khusus pada rezim elastis linear.</p>
<h4>Keterkaitan</h4><p>Prinsip utama di balik latihan Bab 16.</p>
<p><strong>Sumber:</strong> Ashby (2017); Budynas & Nisbett (2020), Bab 4.</p>
</details>
<details><summary><h3>B. Indeks Kekakuan Sistem dan Efek Pegas Seri/Paralel</h3></summary>
<p><strong>Catatan:</strong> Menghitung kekakuan ekivalen saat beberapa balok bekerja bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan distribusi beban pada dua balok paralel.</p>
<h4>Poin bahasan</h4><ul><li>Balok paralel: k_eq = k_1 + k_2 (lendutan sama).</li><li>Balok seri: 1/k_eq = 1/k_1 + 1/k_2.</li><li>Rasio pembagian beban pada balok paralel sebanding dengan kekakuannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k = P / delta (N/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah perpindahan keduanya sama (paralel) atau saling menambah (seri).</p>
<h4>Contoh &amp; latihan</h4><p>Balok baja (k = 4000 N/mm) diparalel dengan balok aluminium (k = 1500 N/mm) memberi k_eq = 5500 N/mm. Beban 11 kN memicu lendutan bersama 2,0 mm. Latihan: hitung beban yang dipikul balok baja (kunci: 8,0 kN).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kontak elastis tanpa celah awal.</p>
<h4>Keterkaitan</h4><p>Mendukung analisis tumpuan gabungan Bab 19.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 4.</p>
</details>
<details><summary><h3>C. Mengenali Balok Panjang Ramping yang Didominasi Syarat Kekakuan</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan rasio bentang-tinggi L/h tempat syarat lendutan mengalahkan syarat tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi lebih awal bahwa lendutan akan menjadi kendala utama.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan naik linear dengan L; lendutan naik kuadratik/kubik dengan L.</li><li>Balok bentang panjang L/h > 15 hampir selalu diatur oleh lendutan.</li><li>Baja kuat tipis sering melendut berlebihan sebelum luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio y_max / L.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan I dari lendutan terhadap S dari tegangan pada tiap rancangan bentang panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk balok baja tumpuan sederhana beban merata batas L/360, syarat lendutan mendominasi begitu bentang melebihi rasio kritis L/h tertentu. Latihan: sebutkan contoh komponen mesin yang desainnya diatur kekakuan bukan kekuatan (kunci: meja mesin bubut, gantry CNC).</p>
<h4>Batas Cakupan</h4><p>Nilai batas tergantung fungsi mesin.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke Bab 12.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); Hibbeler (2017).</p>
</details>
<details><summary><h3>D. Strategi Ekonomis Meningkatkan Kekakuan Lentur</h3></summary>
<p><strong>Catatan:</strong> Urutan prioritas modifikasi untuk memperkecil lendutan tanpa biaya berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih peningkatan tinggi penampang h dibanding menambah lebar b atau ganti material.</p>
<h4>Poin bahasan</h4><ul><li>Menambah tinggi h: I naik sebanding h^3.</li><li>Menambah lebar b: I hanya naik linear.</li><li>Menambah tumpuan tengah: lendutan turun hingga 5x–16x.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I = b*h^3 / 12.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan: (1) tambah tinggi h; (2) ubah konfigurasi tumpuan; (3) tambah rusuk/flens; (4) ganti material ber-E lebih tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Menambah tinggi balok persegi sebesar 25% (h -> 1,25h) menaikkan I sebesar (1,25)^3 = 1,95x (hampir dua kali lipat lebih kaku!). Latihan: berapa kenaikan lebar b yang dibutuhkan untuk efek kekakuan sama? (kunci: +95%).</p>
<h4>Batas Cakupan</h4><p>Waspadai tekuk samping jika h terlalu tipis.</p>
<h4>Keterkaitan</h4><p>Diperluas dalam latihan memilih profil Bab 16.</p>
<p><strong>Sumber:</strong> Ashby (2017), Materials Selection in Mechanical Design.</p>
</details>
<details><summary><h3>E. Kaitan Kekakuan Statik dengan Perilaku Dinamik Sekilas</h3></summary>
<p><strong>Catatan:</strong> Memberikan jembatan kualitatif bahwa balok lebih kaku memiliki frekuensi alami lebih tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa kekakuan juga baik untuk menghindari resonansi.</p>
<h4>Poin bahasan</h4><ul><li>Secara aproksimasi f_n ~ sqrt(k/m) ~ 1/sqrt(y_statik).</li><li>Mengurangi lendutan statik menaikkan frekuensi alami.</li><li>Analisis getaran lengkap tetap di rumpun Getaran Mekanik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n (Hz) sebanding terbalik dengan akar lendutan statik.</p>
<h4>Rumus &amp; prosedur</h4><p>Jaga lendutan statik rendah pada poros putaran tinggi untuk menjauhkan kecepatan kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Menurunkan lendutan statik poros menjadi 1/4 kalinya menaikkan frekuensi alami lentur sebesar 2 kali lipat. Latihan: hitung kenaikan f_n jika y_statik dipangkas menjadi setengahnya (kunci: 1,414x).</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung frekuensi alami modal lengkap (rumpun Getaran Mekanik).</p>
<h4>Keterkaitan</h4><p>Menutup batas cakupan getaran di awal buku.</p>
<p><strong>Sumber:</strong> Rao (2017), Mechanical Vibrations, 6th ed.</p>
</details>
</details>

<details><summary><h2>Bab 10: Energi Regangan Lentur dan Teorema Castigliano Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Metode energi yang serbaguna untuk menghitung lendutan pada titik beban atau arah sembarang.</p>
<details><summary><h3>A. Rumus Energi Regangan Lentur U = integral(M^2 / 2EI) dx</h3></summary>
<p><strong>Catatan:</strong> Menghitung energi elastis tersimpan di dalam balok melentur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan ekspresi energi lentur untuk balok sederhana dan kantilever.</p>
<h4>Poin bahasan</h4><ul><li>Kerja eksternal sama dengan energi regangan internal pada beban statik.</li><li>U_lentur mendominasi balok ramping dibanding U_geser.</li><li>Suku M(x)^2 selalu bernilai positif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>U = energi regangan (N*mm = mJ).</p>
<h4>Rumus &amp; prosedur</h4><p>U = integral_0^L [M(x)^2 / (2*E*I)] dx.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kantilever beban ujung P (M = -Px), U = integral_0^L (P^2*x^2)/(2EI) dx = P^2*L^3 / (6*E*I). Latihan: turunkan U untuk kantilever bermomen ujung M_0 (kunci: M_0^2*L / (2EI)).</p>
<h4>Batas Cakupan</h4><p>Asumsi material elastis linear.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung Teorema Castigliano Subbab 10B.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 14.2; Purdue ME323 Notes.</p>
</details>
<details><summary><h3>B. Teorema Kedua Castigliano untuk Lendutan dan Sudut Rotasi</h3></summary>
<p><strong>Catatan:</strong> Menghitung perpindahan di titik beban sebagai turunan parsial energi terhadap beban tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan aturan Leibniz untuk menurunkan sebelum mengintegralkan (lebih cepat).</p>
<h4>Poin bahasan</h4><ul><li>delta_i = dU / dP_i = integral [M*(dM/dP_i) / EI] dx.</li><li>theta_i = dU / dM_i = integral [M*(dM/dM_i) / EI] dx.</li><li>Menurunkan di dalam integral menghindari ekspansi kuadrat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_i = beban pada titik dan arah perpindahan yang dicari.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis M(x) dalam P, hitung dM/dP, kalikan keduanya, integralkan sepanjang L lalu bagi EI.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever beban ujung P: M = -Px, dM/dP = -x. delta = integral_0^L [(-Px)(-x)/(EI)] dx = PL^3/(3EI). Latihan: gunakan Castigliano untuk mencari theta di ujung akibat momen M_0 (kunci: M_0*L/(EI)).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada struktur linear elastis (beban tak bergantung deformasi).</p>
<h4>Keterkaitan</h4><p>Berguna pada rangka lengkung dan balok bertingkat Bab 11.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-7; Auburn MECH6300 Notes.</p>
</details>
<details><summary><h3>C. Metode Beban Semu (Dummy Load Q) di Titik Tanpa Beban</h3></summary>
<p><strong>Catatan:</strong> Menambah gaya/momen fiktif Q di koordinat target lalu menyetel Q = 0 sesudah diturunkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencari sudut rotasi di ujung kantilever atau lendutan titik bebas beban.</p>
<h4>Poin bahasan</h4><ul><li>Letakkan Q pada posisi dan arah perpindahan yang diinginkan.</li><li>Hitung M(x) dan dM/dQ.</li><li>Setel Q = 0 sebelum mengintegralkan agar hitungan ringkas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Q = beban semu (N atau N*mm).</p>
<h4>Rumus &amp; prosedur</h4><p>delta = integral [M(x)|_(Q=0) * (dM/dQ) / EI] dx.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari sudut ujung kantilever beban P: pasang momen semu M_Q di ujung, M = -Px - M_Q, dM/dM_Q = -1. Setel M_Q = 0: theta = integral_0^L [Px/(EI)] dx = PL^2/(2EI). Latihan: arah hasil negatif berarti berlawanan dengan asumsi arah Q.</p>
<h4>Batas Cakupan</h4><p>Pastikan M(x) ditulis per segmen bila beban berada di tengah.</p>
<h4>Keterkaitan</h4><p>Melengkapi metode integrasi ganda Bab 5.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 14.5; Beer et al. (2020).</p>
</details>
<details><summary><h3>D. Menyertakan Energi Geser pada Balok Pendek dengan Castigliano</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan suku tambahan integral [alpha*V^2 / (2GA)] dx.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami asal koreksi defleksi geser pada balok gemuk.</p>
<h4>Poin bahasan</h4><ul><li>Faktor bentuk geser alpha (6/5 untuk persegi, 10/9 untuk bulat solid).</li><li>Kontribusi geser signifikan bila L/h < 5.</li><li>U_total = U_lentur + U_geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>G = modulus geser (MPa); A = luas penampang (mm^2); alpha = faktor geser.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan suku integral [alpha * V * (dV/dP) / (G*A)] dx pada hasil lentur.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever persegi beban ujung P memiliki delta_total = PL^3/(3EI) + 6PL/(5GA). Latihan: hitung rasio delta_geser/delta_lentur bila L = 4h dan E/G = 2,6 (kunci: ~0,049 atau 4,9%).</p>
<h4>Batas Cakupan</h4><p>Diperdalam khusus pada Bab 17 (balok pendek gemuk).</p>
<h4>Keterkaitan</h4><p>Jembatan konseptual menuju teori Timoshenko.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-7; PMC11913945 (2025).</p>
</details>
<details><summary><h3>E. Kelebihan dan Keterbatasan Castigliano dibanding Superposisi</h3></summary>
<p><strong>Catatan:</strong> Memilih alat analisis paling cepat sesuai kerumitan geometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan tabel superposisi lebih hemat waktu dan kapan Castigliano unggul.</p>
<h4>Poin bahasan</h4><ul><li>Castigliano unggul pada balok bertingkat (I berubah) dan batang lengkung.</li><li>Superposisi unggul pada balok prismatik standar.</li><li>Castigliano memerlukan kehati-hatian batas integral.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan metode efisiensi analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan superposisi untuk kasus baku; gunakan Castigliano untuk balok berpenampang berubah atau struktur tak tentu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada balok tirus (tapered), integrasi langsung memerlukan dua tahap, sedangkan Castigliano langsung memberi lendutan satu titik lewat satu integral. Latihan: pilih metode tercepat untuk balok tumpuan sederhana dengan 1 beban di tengah.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan FEA pada geometri 3D rumit.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 11 (balok bertingkat).</p>
<p><strong>Sumber:</strong> Purdue ME323 Notes; Hibbeler (2017).</p>
</details>
</details>

<details><summary><h2>Bab 11: Defleksi Balok Bertingkat dan Balok Berpenampang Berubah Sekilas</h2></summary>
<p><strong>Catatan:</strong> Menghitung lendutan balok atau poros bertangga (I berubah sepanjang x) menggunakan integrasi per segmen atau Castigliano.</p>
<details><summary><h3>A. Pemisahan Integral per Segmen pada Balok Bertangga</h3></summary>
<p><strong>Catatan:</strong> Membagi domain integral menjadi segmen dengan I_1, I_2, ..., I_n konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan ujung kantilever bertingkat dua segmen.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan batas koordinat tiap perubahan diameter/tinggi.</li><li>Gunakan I_k masing-masing pada integral segmen k.</li><li>Hindari merata-ratakan I secara kasar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>U = sum_k [integral_(x_k-1)^(x_k) M^2/(2*E*I_k) dx].</p>
<h4>Rumus &amp; prosedur</h4><p>Pecah integral Castigliano menjadi jumlah integral tiap segmen dengan kekakuan EI_k sendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever L = 600 mm terdiri atas pangkal 300 mm (I_1 = 2*I_2) dan ujung 300 mm (I_2). Mengambil I = I_2 saja melebih-lebihkan lendutan terlalu jauh; gunakan penjumlahan integral dua segmen. Latihan: segmen mana yang paling menentukan lendutan kantilever?</p>
<h4>Batas Cakupan</h4><p>Efek lokal bahu fillet diabaikan pada analisis lendutan global.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 14 (poros bertingkat Buku 04).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-7.</p>
</details>
<details><summary><h3>B. Aproksimasi Integral Numerik (Aturan Simpson / Trapesium)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan poros dengan 5–10 tingkat tanpa aljabar panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun tabel evaluasi M(x)^2 / (EI(x)) pada titik diskrit.</p>
<h4>Poin bahasan</h4><ul><li>Bagi bentang menjadi N segmen kecil sama panjang dx.</li><li>Evaluasi fungsi integrasi di tiap titik.</li><li>Jumlahkan dengan bobot trapesium atau Simpson.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta ~ sum [M_i * m_i / (E*I_i)] * dx.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan spreadsheet atau skrip singkat untuk menghitung defleksi poros bertingkat nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Poros dengan 6 tingkat bahu dapat dievaluasi akurat dalam < 1% galat memakai 50 titik pembagian trapesium. Latihan: keuntungan utama metode numerik vs rumus tertutup pada poros 8 tingkat?</p>
<h4>Batas Cakupan</h4><p>Tidak menangkap lonjakan tegangan lokal di fillet (Buku 39).</p>
<h4>Keterkaitan</h4><p>Melengkapi metode Macaulay Bab 7.</p>
<p><strong>Sumber:</strong> Chapra & Canale (2020), Numerical Methods for Engineers.</p>
</details>
<details><summary><h3>C. Balok Tirus (Tapered Beam) untuk Optimasi Bobot</h3></summary>
<p><strong>Catatan:</strong> Pengaruh penampang mengecil menuju ujung bebas terhadap efisiensi material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa balok kantilever tirus memiliki lendutan lebih besar dari balok seragam ber-I pangkal sama.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan merata di sepanjang balok tirus (equal strength beam).</li><li>Pengurangan berat signifikan tanpa gagal tegangan.</li><li>Kenaikan defleksi dibanding balok prismatik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I(x) = fungsi posisi aksial x.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi lendutan balok tirus dengan Castigliano atau faktor koreksi Roark.</p>
<h4>Contoh &amp; latihan</h4><p>Balok pegas daun berbentuk segitiga mendekati tegangan konstan di seluruh bentang sambil memangkas berat mendekati 50% dibanding persegi panjang penuh. Latihan: sebutkan satu aplikasi industri balok tirus.</p>
<h4>Batas Cakupan</h4><p>Untuk sudut tirus besar, cek koreksi geser Timoshenko.</p>
<h4>Keterkaitan</h4><p>Merujuk kajian Castigliano balok tirus.</p>
<p><strong>Sumber:</strong> PMC11913945 (2025); Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Estimasi Cepat Menggunakan I Ekivalen Konservatif</h3></summary>
<p><strong>Catatan:</strong> Mengambil I terkecil sebagai batas atas lendutan pada pemeriksaan konsep.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat estimasi aman dalam satu menit sebelum menghitung rinci.</p>
<h4>Poin bahasan</h4><ul><li>Bila y_max(I_min) <= batas izin, desain pasti aman.</li><li>Bila gagal, baru lakukan analisis multi-segmen.</li><li>Menghemat waktu di tahap pra-desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_aktual <= y(I_min).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y_awal dengan I_min pada zona bermomen paling tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika poros memiliki diameter 40 mm di ujung dan 50 mm di tengah, mengecek awal memakai d = 40 mm memberi batas atas aman yang cepat. Latihan: apakah memakai I_max aman sebagai estimasi cepat? (kunci: tidak, under-predict).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk penyaringan awal.</p>
<h4>Keterkaitan</h4><p>Mendukung kecepatan iterasi Bab 16.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 10.</p>
</details>
<details><summary><h3>E. Pengabaian Pengaruh Kekakuan Lokal Bahu dan Alur Pasak</h3></summary>
<p><strong>Catatan:</strong> Menilai kapan alur pendek tidak mengubah defleksi global secara nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pemodelan berlebihan pada analisis defleksi.</p>
<h4>Poin bahasan</h4><ul><li>Alur pereda pendek (< 5% panjang bentang) mengubah y_max umumnya < 2%.</li><li>Sebaliknya, perubahan diameter sepanjang > 20% bentang wajib dimodelkan.</li><li>Pisahkan analisis kekakuan (Buku 40) dari konsentrasi tegangan (Buku 39).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sensitivitas defleksi global terhadap fitur lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Fokuskan ketelitian pemodelan pada segmen panjang ber-momen besar.</p>
<h4>Contoh &amp; latihan</h4><p>Alur snap ring selebar 2 mm pada poros sepanjang 600 mm nyaris tak mempengaruhi defleksi tengah bentang, walau sangat kritis bagi Kt (Buku 39). Latihan: mengapa analisis global dan lokal dipisahkan?</p>
<h4>Batas Cakupan</h4><p>Menghindari kebingungan lintas buku.</p>
<h4>Keterkaitan</h4><p>Memperkuat batas cakupan Buku 39 vs Buku 40.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
</details>

<details><summary><h2>Bab 12: Batas Lendutan Kerja untuk Balok Mesin dan Balok Penyangga Poros</h2></summary>
<p><strong>Catatan:</strong> Menyusun acuan rasio batas lendutan izin (y/L) berdasarkan fungsi operasional komponen mesin.</p>
<details><summary><h3>A. Batas Lendutan Poros Transmisi dan Roda Gigi (Shigley)</h3></summary>
<p><strong>Catatan:</strong> Rujukan angka praktis batas lendutan di posisi roda gigi dan bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kriteria lulus/gagal berbasis fungsi mesin.</p>
<h4>Poin bahasan</h4><ul><li>Poros mesin umum: y/L <= 0,0005 sampai 0,001.</li><li>Roda gigi presisi tinggi: lendutan celah <= 0,05 mm.</li><li>Roda gigi biasa: lendutan <= 0,13 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_izin = batas lendutan fungsional (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan y_max dan y_gigi terhadap batas fungsi mesin, bukan hanya batas luluh.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros sepanjang L = 600 mm, batas umum 0,0005*L = 0,30 mm; di lokasi roda gigi presisi, batas bisa jauh lebih ketat (0,05 mm). Latihan: hitung batas lendutan untuk poros umum L = 800 mm (kunci: 0,40–0,80 mm).</p>
<h4>Batas Cakupan</h4><p>Selalu cek manual servis pabrikan peralatan presisi.</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan di Bab 14 dan 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5; Mott et al. (2018).</p>
</details>
<details><summary><h3>B. Batas Lendutan Balok Struktural Penyangga (L/250, L/360, L/500)</h3></summary>
<p><strong>Catatan:</strong> Membedakan batas kenyamanan/estetika (L/250–L/360) dari batas mesin presisi (L/500–L/1000).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rasio batas sesuai sensitivitas peralatan di atas balok.</p>
<h4>Poin bahasan</h4><ul><li>L/250: beban total struktural umum.</li><li>L/360: beban hidup atau penyangga partisi getas.</li><li>L/500–L/1000: rel derek, landasan mesin perkakas, bangku optik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta_limit = L / n_batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kelas fungsi balok terlebih dahulu sebelum memilih n_batas.</p>
<h4>Contoh &amp; latihan</h4><p>Balok penyangga L = 5000 mm dengan syarat L/360 memberi batas 13,9 mm; bila dipakai untuk rel mesin presisi (L/1000), batas menyusut menjadi 5,0 mm. Latihan: hitung batas L/500 untuk bentang 4000 mm (kunci: 8,0 mm).</p>
<h4>Batas Cakupan</h4><p>Acuan umum; rujuk kode lokal bila balok bagian bangunan sipil.</p>
<h4>Keterkaitan</h4><p>Kriteria utama pada latihan Bab 16.</p>
<p><strong>Sumber:</strong> AISC Design Guide 3 (Serviceability); CalcTree (2026).</p>
</details>
<details><summary><h3>C. Dampak Lendutan terhadap Seal Mekanis dan Celah Rumah</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana lendutan mikro merusak seal putar dan menyebabkan kebocoran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan batas celah seal dalam spesifikasi balok/poros pompa.</p>
<h4>Poin bahasan</h4><ul><li>Seal mekanis dan gland packing peka terhadap eksentrisitas radial.</li><li>Lendutan di bidang seal umumnya dibatasi <= 0,05–0,08 mm.</li><li>Jaga posisi seal dekat bantalan penyangga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_seal <= 0,05 mm (nilai tipikal industri pompa).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lendutan tepat di koordinat aksial seal.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pompa yang melendut 0,15 mm di ruang seal mempercepat keausan cincin karbon dan memicu kebocoran cairan proses. Latihan: mengapa menempatkan seal di luar bantalan (overhang) berisiko tinggi?</p>
<h4>Batas Cakupan</h4><p>Rujuk spesifikasi pabrikan mechanical seal.</p>
<h4>Keterkaitan</h4><p>Melengkapi aspek integrasi Bab 23.</p>
<p><strong>Sumber:</strong> API 610 (Centrifugal Pumps), 12th ed.</p>
</details>
<details><summary><h3>D. Menyeimbangkan Lendutan Statik terhadap Ketidakpastian Beban</h3></summary>
<p><strong>Catatan:</strong> Memilih margin kekakuan saat beban puncak sulit diprediksi tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar lendutan aktual di lapangan tidak melampaui toleransi.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan faktor beban dinamis bila ada kejut/getaran.</li><li>Pertimbangkan keausan tumpuan seiring waktu.</li><li>Jangan merancang pas di batas 99,9%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Margin kekakuan = y_izin / y_hitung.</p>
<h4>Rumus &amp; prosedur</h4><p>Sediakan margin kekakuan 1,1–1,3 pada desain awal sebelum verifikasi akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas lendutan 2,00 mm dan hitungan ideal 1,98 mm, penambahan beban tak terduga 5% langsung membuat komponen gagal fungsi. Latihan: hitung margin kekakuan bila y_izin = 5,0 mm dan y_hitung = 3,8 mm (kunci: 1,32).</p>
<h4>Batas Cakupan</h4><p>Khusus pendekatan konservatif desain awal.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan silang Bab 23.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 10.</p>
</details>
<details><summary><h3>E. Ringkasan Matriks Batas Lendutan dan Sudut Rotasi</h3></summary>
<p><strong>Catatan:</strong> Tabel acuan cepat untuk mengaudit lembar kerja desain mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih batas angka yang tepat untuk berbagai jenis mesin.</p>
<h4>Poin bahasan</h4><ul><li>Poros umum: 0,0005–0,001 L.</li><li>Bantalan bola: 0,001 rad; rol: 0,0005 rad.</li><li>Gigi lurus: 0,0005 rad; seal: 0,05 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ringkasan batas kelayakan layanan (serviceability).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek semua item relevan pada daftar periksa setiap akhir desain.</p>
<h4>Contoh &amp; latihan</h4><p>Satu poros transmisi gearbox umumnya diperiksa pada 3 titik: bantalan (theta), roda gigi (y dan theta), dan seal (y). Latihan: sebutkan batas mana yang paling ketat untuk mesin bubut CNC.</p>
<h4>Batas Cakupan</h4><p>Bukan standar sertifikasi tunggal universal.</p>
<h4>Keterkaitan</h4><p>Acuan langsung Bab 14, 15, 16, dan 23.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 7-2; API 610.</p>
</details>
</details>

<details><summary><h2>Bab 13: Kesalahan Syarat Batas dan Tanda Kelengkungan yang Lazim Terjadi</h2></summary>
<p><strong>Catatan:</strong> Membedah kekeliruan pemodelan tumpuan, tanda momen, dan konstanta integrasi yang merusak hasil defleksi.</p>
<details><summary><h3>A. Salah Menganggap Tumpuan Baut Sederhana sebagai Jepit Penuh</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahaya mengasumsikan kekakuan jepit ketika sambungan hanya baut tunggal/tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari under-prediction lendutan 4–5 kali lipat.</p>
<h4>Poin bahasan</h4><ul><li>Sambungan baut tipis berotasi mendekati sendi.</li><li>Tumpuan jepit sejati butuh pelat pengaku dan baut berjarak lebar.</li><li>Bila ragu, pakai model sendi-rol sebagai batas aman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio y_sendi / y_jepit = 4 (beban titik) atau 5 (beban merata).</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi kekakuan detail sambungan sebelum memakai rumus fixed-ended.</p>
<h4>Contoh &amp; latihan</h4><p>Balok beban merata yang dihitung jepit memberi 2 mm, namun di lapangan sambungannya melendut 10 mm karena ternyata bekerja seperti sendi. Latihan: berapa kali lipat lendutan berubah bila beban titik tengah? (kunci: 4x lebih besar dibanding jepit-jepit).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada balok baja struktural dan rangka mesin.</p>
<h4>Keterkaitan</h4><p>Mencegah salah asumsi Bab 4 dan 6.</p>
<p><strong>Sumber:</strong> OptimalBeam (2026); AISC Steel Construction Manual.</p>
</details>
<details><summary><h3>B. Tanda Negatif Keliru pada Persamaan EI*y&#x27;&#x27; = +/- M(x)</h3></summary>
<p><strong>Catatan:</strong> Menjaga konsistensi sumbu y positif ke atas vs ke bawah sepanjang derivasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah lendutan ke atas padahal seluruh beban mengarah ke bawah.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu y positif ke atas -> EI*y'' = +M(x).</li><li>Sumbu y positif ke bawah -> EI*y'' = -M(x).</li><li>Uji arah fisik sketsa kurva elastik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsistensi tanda kelengkungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan aturan tanda (y positif ke atas/bawah) di baris paling atas hitungan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila beban ke bawah menghasilkan y = +5 mm dengan konvensi y positif ke atas, pasti ada tanda minus yang hilang saat menulis M(x). Latihan: sebutkan titik mana yang menandai M = 0 pada kurva lendutan (kunci: titik belok).</p>
<h4>Batas Cakupan</h4><p>Wajib dijaga dalam Macaulay Bab 7.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 1 dan Bab 5.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.1.</p>
</details>
<details><summary><h3>C. Melupakan Syarat Kontinuitas pada Integrasi Multi-Segmen</h3></summary>
<p><strong>Catatan:</strong> Kesalahan mengasumsikan theta = 0 di titik perubahan beban padahal tidak simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin kurva elastik mulus tanpa patah sudut di antara segmen.</p>
<h4>Poin bahasan</h4><ul><li>theta = 0 hanya pasti di titik simetri beban.</li><li>Di x = a tak simetris, pakai theta_kiri = theta_kanan.</li><li>Patah sudut tidak mungkin terjadi pada balok kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat kontinuitas C^1 (y dan y' kontinu).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kembali apakah titik tempat Anda menyetel y' = 0 memang titik simetri penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Balok beban tunggal di a = L/3 memiliki kemiringan tidak nol di bawah beban; menyetel y'(L/3)=0 menghasilkan jawaban keliru. Latihan: di mana kemiringan nol pada balok jepit-jepit simetris? (kunci: di kedua ujung jepit dan tepat di tengah bentang x = L/2).</p>
<h4>Batas Cakupan</h4><p>Pengecualian hanya pada engsel internal (hinge).</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 5.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 9.3.</p>
</details>
<details><summary><h3>D. Kesalahan Satuan Campuran (kN, m, GPa, cm^4)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan magnitudo kesalahan pangkat 10 akibat tidak menyeragamkan satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan kesalahan faktor 1000 atau 10.000 seketika.</p>
<h4>Poin bahasan</h4><ul><li>L = 4 m lupa diubah ke 4000 mm.</li><li>I = 8000 cm^4 lupa dikali 10^4 ke mm^4.</li><li>E = 200 GPa lupa diubah ke 200.000 MPa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konversi wajib: N, mm, MPa (N/mm^2), mm^4.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan cek kewajaran angka: balok baja L = 4 m biasanya melendut 2–20 mm, bukan 0,002 mm atau 20.000 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Lupa mengonversi cm^4 ke mm^4 membuat hasil lendutan tampak 10.000 kali lebih besar dari kenyataan. Latihan: ubah E = 70 GPa menjadi N/mm^2 (kunci: 70.000 N/mm^2).</p>
<h4>Batas Cakupan</h4><p>Selalu lakukan sanity check besaran fisik.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab 1E.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 4.</p>
</details>
<details><summary><h3>E. Audit Lima Langkah Hasil Hitung Defleksi</h3></summary>
<p><strong>Catatan:</strong> Daftar periksa cepat sebelum menyetujui angka lendutan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan kesalahan aljabar dan asumsi sebelum produksi.</p>
<h4>Poin bahasan</h4><ul><li>Satuan konsisten (N, mm)?</li><li>Arah tanda sesuai beban?</li><li>Tumpuan realistis?</li><li>Posisi y_max tepat?</li><li>Besar angka masuk akal (y/L)?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist QA analisis defleksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan lima poin pada tiap lembar hitung baru.</p>
<h4>Contoh &amp; latihan</h4><p>Jika hitungan memberi y_max = 800 mm pada balok baja sepanjang 2000 mm, audit langsung menolak karena melebihi batas fisik elastis. Latihan: penyebab paling umum hasil 1000x terlalu kecil?</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh metode analitik.</p>
<h4>Keterkaitan</h4><p>Menutup koreksi kesalahan paruh buku.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); ISO 9001:2015.</p>
</details>
</details>

<details><summary><h2>Bab 14: Hubungan Defleksi Balok dengan Defleksi Poros Buku 04</h2></summary>
<p><strong>Catatan:</strong> Jembatan langsung dari teori balok umum (Buku 40) ke perancangan poros transmisi (Buku 04).</p>
<details><summary><h3>A. Pemodelan Poros Transmisi sebagai Balok Tumpuan Sederhana</h3></summary>
<p><strong>Catatan:</strong> Mengonversi gaya roda gigi/puli menjadi beban balok ortogonal bidang XY dan XZ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperoleh defleksi resultan vektor di setiap posisi poros.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan beban ke bidang vertikal (XY) dan horizontal (XZ).</li><li>Hitung y(x) dan z(x) terpisah.</li><li>Gabungkan: delta_total = sqrt(y^2 + z^2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_total = sqrt(theta_y^2 + theta_z^2).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa lendutan resultan vektor, bukan hanya satu bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Bila y = 0,08 mm dan z = 0,06 mm di posisi roda gigi, lendutan resultan = 0,10 mm. Latihan: hitung resultan bila y = 0,12 mm dan z = 0,05 mm (kunci: 0,13 mm).</p>
<h4>Batas Cakupan</h4><p>Torsi dihitung terpisah dalam analisis sudut puntir (Buku 04).</p>
<h4>Keterkaitan</h4><p>Antarmuka langsung dengan Buku 04.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5.</p>
</details>
<details><summary><h3>B. Konversi Diameter Poros ke Momen Inersia dan Evaluasi Ulang</h3></summary>
<p><strong>Catatan:</strong> Prosedur cepat memperbesar diameter saat defleksi atau sudut melebihi batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai hubungan pangkat empat d_baru = d_lama * (y_lama / y_izin)^(1/4).</p>
<h4>Poin bahasan</h4><ul><li>Karena I = pi*d^4/64, kenaikan d kecil drastis menurunkan lendutan.</li><li>Bandingkan terhadap kebutuhan kekuatan (pangkat 1/3).</li><li>Bulatkan ke ukuran bantalan standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_baru = d_lama * (y_lama / y_izin)^(1/4).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan faktor yang sama untuk theta: d_baru = d_lama * (theta_lama / theta_izin)^(1/4).</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 40 mm melendut 0,40 mm padahal batas 0,20 mm (rasio 2). d_baru = 47,6 mm (bulatkan ke 50 mm standar). Latihan: hitung d_baru bila d_lama = 50 mm dan theta harus dipangkas menjadi setengahnya (kunci: 59,5 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi poros berdiameter seragam pada estimasi cepat.</p>
<h4>Keterkaitan</h4><p>Digunakan ulang pada latihan Bab 16.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5; Norton (2020).</p>
</details>
<details><summary><h3>C. Koordinasi Posisi Bantalan untuk Meminimalkan Lendutan</h3></summary>
<p><strong>Catatan:</strong> Menempatkan bantalan sedekat mungkin ke sumber beban radial terbesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan defleksi dengan mengatur tata letak aksial.</p>
<h4>Poin bahasan</h4><ul><li>Hindari beban overhang besar di luar bantalan.</li><li>Apit roda gigi di antara dua bantalan dengan jarak pendek.</li><li>Manfaatkan bantalan penyangga dekat puli berat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_eff = jarak antar-pusat bantalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa dampak pergeseran jarak bantalan 10–20% terhadap lendutan.</p>
<h4>Contoh &amp; latihan</h4><p>Memindahkan beban puli dari overhang 200 mm ke tengah bentang antara bantalan memangkas defleksi dan kemiringan drastis. Latihan: sebutkan kerugian bila dua bantalan diletakkan terlalu rapat.</p>
<h4>Batas Cakupan</h4><p>Tetap perhatikan ruang perakitan rumah gearbox.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan 4 ke tata letak poros.</p>
<p><strong>Sumber:</strong> Mott et al. (2018), Bab 12.</p>
</details>
<details><summary><h3>D. Menghubungkan Sudut Rotasi Poros dengan Misalignment Bantalan</h3></summary>
<p><strong>Catatan:</strong> Prosedur verifikasi akhir terhadap tabel toleransi SKF/FAG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin umur pakai bantalan tidak dipotong oleh kelenturan poros.</p>
<h4>Poin bahasan</h4><ul><li>Ambil theta_total di koordinat bantalan kiri dan kanan.</li><li>Bandingkan dengan batas katalog.</li><li>Ganti ke bantalan self-aligning jika theta tak dapat diturunkan lagi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_kiri, theta_kanan <= theta_izin,katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nilai theta kedua bantalan dalam lembar verifikasi poros.</p>
<h4>Contoh &amp; latihan</h4><p>Jika theta = 0,002 rad tak bisa diperkecil lagi karena batas ruang, mengganti bantalan deep groove ke spherical roller bearing menjaga sistem tetap andal. Latihan: mana yang lebih kaku menahan sudut, bantalan rol silindris atau self-aligning ball? (kunci: bantalan rol silindris, batas ~0,0005 rad vs self-aligning).</p>
<h4>Batas Cakupan</h4><p>Perhitungan umur L10 bantalan di rumpun Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 8.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings General Catalogue.</p>
</details>
<details><summary><h3>E. Daftar Data Serah Terima Defleksi ke Tim Perancang Poros</h3></summary>
<p><strong>Catatan:</strong> Menyusun ringkasan keluaran Buku 40 yang langsung dapat dipakai Buku 04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin konsistensi antara perhitungan kekuatan, Kt, dan kekakuan.</p>
<h4>Poin bahasan</h4><ul><li>y_max dan lokasinya.</li><li>y_gigi dan y_seal.</li><li>theta_bantalan kiri/kanan dan theta_gigi.</li><li>Diameter minimum dari kriteria kekakuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dokumen antarmuka kekakuan poros.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan semua koordinat x mengacu ke satu titik datum ujung poros.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros-1 | L=600 mm | y_gigi=0,04 mm (OK) | theta_A=0,0007 rad (OK). Latihan: tambahkan baris cek seal di x = 120 mm.</p>
<h4>Batas Cakupan</h4><p>Batas Buku 40 berhenti pada parameter defleksi/rotasi.</p>
<h4>Keterkaitan</h4><p>Jembatan menuju studi penutup Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
</details>

<details><summary><h2>Bab 15: Studi Penutup: Balok Penyangga Rel dan Poros Panjang dalam Satu Unit</h2></summary>
<p><strong>Catatan:</strong> Studi kasus terpadu memadukan balok struktural penyangga rel dan poros transmisi panjang.</p>
<details><summary><h3>A. Deskripsi Unit Mesin, Dimensi, Beban, dan Batas Layanan</h3></summary>
<p><strong>Catatan:</strong> Menetapkan data teknis unit transfer linear berpenggerak poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan dua komponen kritis: balok rel L = 3000 mm dan poros d = 50 mm, L = 800 mm.</p>
<h4>Poin bahasan</h4><ul><li>Balok rel: tumpuan sederhana, L = 3000 mm, q = 12 N/mm, I = 80x10^6 mm^4, batas L/1000.</li><li>Poros: tumpuan sederhana, L = 800 mm, P = 8 kN tengah bentang, d = 50 mm.</li><li>Material keduanya baja E = 200 GPa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas rel: 3,00 mm; batas poros: y <= 0,40 mm, theta <= 0,0015 rad.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan evaluasi balok rel dan poros lalu cek interaksi celahnya di Subbab 15D.</p>
<h4>Contoh &amp; latihan</h4><p>Rasio L/d poros = 800/50 = 16 (termasuk balok ramping sehingga teori Euler-Bernoulli akurat). Latihan: hitung EI balok rel (kunci: 16x10^12 N*mm^2).</p>
<h4>Batas Cakupan</h4><p>Asumsi beban kuasi-statik tanpa tumbukan ekstrem.</p>
<h4>Keterkaitan</h4><p>Integrasi Bab 2, 4, 8, 12, dan 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); CalcTree (2026).</p>
</details>
<details><summary><h3>B. Perhitungan Lendutan Balok Penyangga Rel</h3></summary>
<p><strong>Catatan:</strong> Evaluasi lendutan tengah bentang rel terhadap batas presisi L/1000.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan rumus 5qL^4/(384EI) dengan satuan N dan mm.</p>
<h4>Poin bahasan</h4><ul><li>q = 12 N/mm, L = 3000 mm.</li><li>EI = 16x10^12 N*mm^2.</li><li>Cek terhadap batas 3,00 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_rel = 5*q*L^4 / (384*E*I).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y_rel dan tentukan margin kekakuan = y_izin / y_rel.</p>
<h4>Contoh &amp; latihan</h4><p>y_rel = 0,79 mm <= 3,00 mm (LULUS dengan margin 3,79x). Latihan: hitung y_rel bila beban merata naik menjadi 20 N/mm (kunci: 1,32 mm, masih aman di bawah batas L/1000 = 3,00 mm dengan margin 2,27x).</p>
<h4>Batas Cakupan</h4><p>Berat sendiri balok dianggap sudah tercakup dalam q = 12 N/mm.</p>
<h4>Keterkaitan</h4><p>Dibandingkan dengan defleksi poros di Subbab 15C.</p>
<p><strong>Sumber:</strong> CalcTree (2026); AISC Design Guide 3.</p>
</details>
<details><summary><h3>C. Perhitungan Lendutan dan Kemiringan Poros Panjang</h3></summary>
<p><strong>Catatan:</strong> Evaluasi y_max dan theta_A poros baja d = 50 mm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji apakah poros lulus syarat lendutan dan bantalan sekaligus.</p>
<h4>Poin bahasan</h4><ul><li>I_poros = pi*50^4 / 64 = 306.796 mm^4.</li><li>y_poros = P*L^3 / (48*E*I).</li><li>theta_A = P*L^2 / (16*E*I).</li></ul>
<h4>Definisi &amp; notasi</h4><p>EI_poros = 200.000 * 306.796 = 61,36x10^9 N*mm^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua nilai lalu bandingkan terhadap batas 0,40 mm dan 0,0015 rad.</p>
<h4>Contoh &amp; latihan</h4><p>y_poros = 1,39 mm (> 0,40 mm, GAGAL!). theta_A = 0,0052 rad (> 0,0015 rad, GAGAL!). Latihan: hitung d minimum agar y <= 0,40 mm (kunci: 68,3 mm).</p>
<h4>Batas Cakupan</h4><p>Defleksi geser diabaikan karena L/d = 16.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kasus nyata kekakuan mengikat.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-5.</p>
</details>
<details><summary><h3>D. Pemeriksaan Superposisi Celah Relatif Antara Rel dan Poros</h3></summary>
<p><strong>Catatan:</strong> Menjumlahkan lendutan komponen yang bergerak dalam arah sama/berlawanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai risiko gesekan atau kehilangan kontak fungsional pada unit rakitan.</p>
<h4>Poin bahasan</h4><ul><li>Celah awal desain dikurangi lendutan gabungan.</li><li>Evaluasi skenario terburuk (rel turun + poros naik/turun).</li><li>Memastikan ruang gerak bebas tetap positif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Celah_sisa = Celah_awal - delta_relatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan celah nominal minimum >= 1,5 * delta_relatif,max.</p>
<h4>Contoh &amp; latihan</h4><p>Jika rel turun 0,79 mm dan poros (setelah diperbesar ke d = 65 mm) turun 0,49 mm dalam arah sama, pergerakan relatif hanya 0,30 mm; bila berlawanan arah mencapai 1,28 mm. Latihan: sebutkan manfaat mengarahkan lendutan searah pada mesin paralel.</p>
<h4>Batas Cakupan</h4><p>Toleransi fabrikasi diulas pada Bab 23.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan akhir Bab 23.</p>
<p><strong>Sumber:</strong> Drake (1999); Norton (2020).</p>
</details>
<details><summary><h3>E. Rekomendasi Desain Ulang Paling Ekonomis</h3></summary>
<p><strong>Catatan:</strong> Memilih ukuran poros standar atau penambahan bantalan tengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan opsi menaikkan d ke 65 mm vs menambah satu bantalan.</p>
<h4>Poin bahasan</h4><ul><li>Opsi 1: d = 65 mm (bobot poros naik 69%).</li><li>Opsi 2: tambah tumpuan tengah (L jadi 400 mm -> y turun 8x!).</li><li>Pilih berdasarkan keterbatasan ruang dan biaya bantalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan massa dan jumlah komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang y_poros untuk d = 65 mm sebelum mengunci pilihan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan d = 65 mm, y_poros turun menjadi 0,49 mm (masih > 0,40 mm -> perlu d = 70 mm atau 3 tumpuan!). Latihan: cek y_poros untuk d = 70 mm (kunci: 0,36 mm, LULUS).</p>
<h4>Batas Cakupan</h4><p>Biaya relatif tergantung fasilitas pabrik.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>

<details><summary><h3>F. Pelajaran Desain dari Unit Terpadu Rel dan Poros</h3></summary>
<p><strong>Catatan:</strong> Merangkum alasan mengapa kriteria kekakuan sering mendahului kekuatan pada mesin transfer linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menanamkan kebiasaan mengecek celah relatif, sudut bantalan, dan lendutan secara bersamaan.</p>
<h4>Poin bahasan</h4><ul><li>Poros gagal pada batas theta lebih dulu daripada luluh.</li><li>Balok rel sangat peka terhadap panjang bentang L.</li><li>Penambahan satu tumpuan tengah sering lebih murah dari memperbesar diameter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Evaluasi simultan kekuatan, kekakuan, dan kemiringan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tutup studi kasus dengan satu tabel ringkas lulus/gagal semua komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Memperpendek bentang poros dari 800 mm ke 400 mm lewat bantalan tengah memotong lendutan menjadi 1/8 kalinya tanpa menambah massa poros. Latihan: sebutkan kerugian dari menambah satu bantalan tengah (kunci: biaya dudukan + masalah keselarasan sumbu).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup toleransi pemesinan rumah bantalan.</p>
<h4>Keterkaitan</h4><p>Mengarah ke latihan inverse design Bab 16.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 7.</p>
</details>
</details>

<details><summary><h2>Bab 16: Latihan Memilih Profil Balok dari Syarat Lendutan, Bukan Syarat Tegangan</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu inverse design: menghitung I_req dari batas lendutan lalu memilih profil standar pabrik.</p>
<details><summary><h3>A. Menurunkan I_req dari Rumus Batas Lendutan</h3></summary>
<p><strong>Catatan:</strong> Membalik persamaan defleksi untuk memperoleh momen inersia minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung I_req dalam mm^4 dan cm^4 tanpa salah pangkat.</p>
<h4>Poin bahasan</h4><ul><li>Beban merata sederhana: I_req = 5*q*L^4 / (384*E*y_izin).</li><li>Beban titik tengah: I_req = P*L^3 / (48*E*y_izin).</li><li>Konversi mm^4 ke cm^4 (bagi 10^4).</li></ul>
<h4>Definisi &amp; notasi</h4><p>I_req = momen inersia minimum yang disyaratkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi q, L, E, y_izin dalam N dan mm, lalu bagi 10^4 untuk membaca katalog profil.</p>
<h4>Contoh &amp; latihan</h4><p>L = 5000 mm, q = 10 N/mm, E = 200 GPa, batas L/360 = 13,89 mm memberi I_req = 29,30x10^6 mm^4 (2930 cm^4). Latihan: hitung I_req bila batas diperketat ke L/500 = 10 mm (kunci: 40,69x10^6 mm^4).</p>
<h4>Batas Cakupan</h4><p>Belum memasukkan berat sendiri profil (cek ulang di Subbab 16C).</p>
<h4>Keterkaitan</h4><p>Membalik langsung rumus Bab 4.</p>
<p><strong>Sumber:</strong> CalcTree (2026); AISC Manual.</p>
</details>
<details><summary><h3>B. Memilih Profil WF/IPE/SHS Terkecil yang Memenuhi I_req</h3></summary>
<p><strong>Catatan:</strong> Menyaring tabel katalog berdasarkan kolom I_x >= I_req dan massa teringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pemilihan profil boros berat.</p>
<h4>Poin bahasan</h4><ul><li>Pilih 3 kandidat dengan I_x >= I_req.</li><li>Bandingkan massa per meter (kg/m).</li><li>Cek keterbatasan tinggi ruang vertikal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio efisiensi = I_x / massa.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan kandidat dari massa paling ringan yang masih memenuhi batas ruang dan I_req.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk I_req = 29,3x10^6 mm^4 (2930 cm^4), profil WF tinggi ramping lebih ringan daripada pipa kotak tebal atau baja pejal. Latihan: mengapa profil yang dipilih tetap wajib dicek tegangan lenturnya?</p>
<h4>Batas Cakupan</h4><p>Pastikan ketersediaan stok lokal.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 2E.</p>
<p><strong>Sumber:</strong> Tabel Baja WF SNI/JIS; AISC Manual.</p>
</details>
<details><summary><h3>C. Koreksi Berat Sendiri Profil dan Pengecekan Ulang Tegangan</h3></summary>
<p><strong>Catatan:</strong> Menambahkan beban merata berat sendiri (w_self) ke dalam q total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi desain akhir lulus kekuatan DAN kekakuan.</p>
<h4>Poin bahasan</h4><ul><li>w_self (N/mm) = massa (kg/m) * 9,81 / 1000.</li><li>Hitung ulang y_aktual dengan q_total = q_hidup + w_self.</li><li>Cek sigma_max = M_max / S_x <= Sy/n.</li></ul>
<h4>Definisi &amp; notasi</h4><p>q_total = q_layanan + w_self.</p>
<h4>Rumus &amp; prosedur</h4><p>Iterasi sekali bila w_self melebihi 5% beban layanan awal.</p>
<h4>Contoh &amp; latihan</h4><p>Profil bermassa 30 kg/m memberi w_self = 0,294 N/mm. Bila beban layanan 10 N/mm, tambahan lendutan hanya +2,9%. Latihan: hitung w_self untuk profil 65 kg/m dalam N/mm (kunci: 0,638 N/mm).</p>
<h4>Batas Cakupan</h4><p>Tambahkan cek tekuk lateral-torsional jika tanpa pengaku samping.</p>
<h4>Keterkaitan</h4><p>Menjamin keamanan statik utuh.</p>
<p><strong>Sumber:</strong> AISC 360-22; Gere & Goodno (2018).</p>
</details>
<details><summary><h3>D. Latihan Perbandingan Pemilihan Baja vs Aluminium untuk Lendutan Sama</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan berapa kali lebih besar I_req aluminium akibat E = 70 GPa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa penggantian ke aluminium tidak otomatis meringankan struktur kaku.</p>
<h4>Poin bahasan</h4><ul><li>E_baja / E_alu ~ 200/70 = 2,86.</li><li>I_alu,req = 2,86 * I_baja,req.</li><li>Massa tetap bisa lebih ringan bila tinggi profil boleh membesar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio I_alu / I_baja = E_baja / E_alu.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan I_req baja dengan rasio modulus E saat berganti material.</p>
<h4>Contoh &amp; latihan</h4><p>Profil baja I_req = 30x10^6 mm^4 menuntut I_req = 85,7x10^6 mm^4 bila diganti aluminium (E = 70 GPa). Latihan: hitung massa relatif bila dimensi penampang diskalakan sama bentuk (kunci: massa bergantung rasio rho/E^0,5).</p>
<h4>Batas Cakupan</h4><p>Khusus analisis kekakuan lentur murni.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip Ashby Bab 9.</p>
<p><strong>Sumber:</strong> Ashby (2017), 5th ed.</p>
</details>
<details><summary><h3>E. Checklist Keputusan Akhir Pemilihan Profil Balok</h3></summary>
<p><strong>Catatan:</strong> Menutup latihan dengan empat verifikasi akhir sebelum dirilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin tidak ada kriteria terlewat.</p>
<h4>Poin bahasan</h4><ul><li>I_x >= I_req?</li><li>sigma_max <= Sy/n?</li><li>y_aktual (termasuk berat sendiri) <= y_izin?</li><li>Tersedia di pasar?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist persetujuan profil balok.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi keempat butir di atas sebelum menerbitkan gambar kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Profil yang dipilih dari syarat I_req umumnya memiliki faktor aman tegangan tinggi (sering > 2,5), tetapi tetap wajib dicek terhadap gaya geser tumpuan. Latihan: sebutkan satu kasus di mana syarat tegangan tetap lebih ketat dari lendutan (kunci: balok sangat pendek beban berat).</p>
<h4>Batas Cakupan</h4><p>Cek tekuk lokal dinding tipis pada profil sangat langsing.</p>
<h4>Keterkaitan</h4><p>Transisi menuju Bab 17 (balok pendek gemuk).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); AISC Manual.</p>
</details>
</details>

<details><summary><h2>Bab 17: Pengaruh Geser terhadap Defleksi Balok Pendek Gemuk Sekilas</h2></summary>
<p><strong>Catatan:</strong> Kapan teori balok ramping Euler-Bernoulli mulai meremehkan lendutan dan koreksi Timoshenko wajib ditambahkan.</p>
<details><summary><h3>A. Asal Defleksi Geser dan Batas Rasio L/h &lt; 10</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan distorsi sudut geser gamma yang melengkungkan penampang datar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan kontribusi geser melampaui 5% lendutan total.</p>
<h4>Poin bahasan</h4><ul><li>Euler-Bernoulli mengasumsikan G -> tak hingga (tanpa distorsi geser).</li><li>Timoshenko memperhitungkan rotasi geser V/(k_s*G*A).</li><li>Makin pendek balok (L/h kecil), makin besar porsi geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_s = faktor koreksi geser penampang (5/6 persegi, 9/10 bulat solid).</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan suku defleksi geser delta_s bila L/h < 8–10.</p>
<h4>Contoh &amp; latihan</h4><p>Pada balok persegi kantilever L/h = 3, defleksi geser menyumbang lebih dari 25% lendutan total. Latihan: pada L/h = 20, apakah koreksi geser perlu dihitung? (kunci: tidak, < 1%).</p>
<h4>Batas Cakupan</h4><p>Analisis modal Timoshenko dinamik di rumpun Getaran.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10D.</p>
<p><strong>Sumber:</strong> Timoshenko (1921); Gere & Goodno (2018), Sec. 9.8.</p>
</details>
<details><summary><h3>B. Rumus Praktis Defleksi Total Kantilever dan Tumpuan Sederhana</h3></summary>
<p><strong>Catatan:</strong> Persamaan penjumlahan y_lentur + y_geser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tambahan lendutan geser pada balok pendek.</p>
<h4>Poin bahasan</h4><ul><li>Kantilever beban ujung: y_s = P*L / (k_s*G*A).</li><li>Tumpuan sederhana beban tengah: y_s = P*L / (4*k_s*G*A).</li><li>y_total = y_lentur + y_geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>G = E / (2*(1 + nu)) (~ 77 GPa untuk baja).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y_s terpisah lalu jumlahkan langsung ke y_lentur.</p>
<h4>Contoh &amp; latihan</h4><p>Balok persegi baja L = 400 mm, b = 50 mm, h = 100 mm (L/h = 4, A = 5000 mm^2, I = 4,17x10^6 mm^4) menahan P = 50 kN di ujung: y_b = 1,28 mm dan y_s = 0,062 mm (sekitar 4,8% tambahan). Latihan: hitung persen tambahan bila L dipotong ke 200 mm (kunci: ~19,4%).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada material isotropik.</p>
<h4>Keterkaitan</h4><p>Menghindarkan under-prediction pada lug dan braket pendek.</p>
<p><strong>Sumber:</strong> PMC11913945 (2025); Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>C. Faktor Koreksi Geser pada Profil I/WF dan Tabung</h3></summary>
<p><strong>Catatan:</strong> Mengapa profil WF memiliki defleksi geser relatif lebih besar daripada persegi pejal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai luas badan (web area) sebagai aproksimasi geser profil I.</p>
<h4>Poin bahasan</h4><ul><li>Gaya geser profil I hampir seluruhnya ditahan oleh pelat badan (web).</li><li>Pendekatan praktis A_s ~ d * t_w.</li><li>Penting pada balok derek pendek berbeban berat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A_s = luas geser efektif (mm^2).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan y_s ~ P*L / (4*G*A_s) untuk balok WF pendek beban tengah.</p>
<h4>Contoh &amp; latihan</h4><p>Profil WF dengan web tipis memiliki rasio E*I/(G*A_s*L^2) lebih besar sehingga porsi geser terasa bahkan pada L/h = 8. Latihan: bagian mana pada profil WF yang menahan mayoritas momen lentur? (kunci: flens).</p>
<h4>Batas Cakupan</h4><p>Rujuk standar AISC untuk balok dalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 2E.</p>
<p><strong>Sumber:</strong> AISC Steel Construction Manual; Roark's Formulas.</p>
</details>
<details><summary><h3>D. Perilaku Balok Sandwich Komposit dengan Inti Lunak</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kasus ekstrem di mana modulus geser inti G_c sangat rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa defleksi geser bisa mendominasi panel sandwich.</p>
<h4>Poin bahasan</h4><ul><li>Kulit tipis menahan lentur; inti busa/honeycomb menahan geser.</li><li>G_c jauh lebih kecil dari E kulit.</li><li>Defleksi geser dapat melampaui 50% lendutan total.</li></ul>
<h4>Definisi &amp; notasi</h4><p>G_c = modulus geser material inti panel.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengabaikan geser inti saat merancang panel sandwich aluminium-busa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada panel pintu pesawat atau lantai ringan, inti busa lunak adalah penentu utama lendutan di bawah beban kaki. Latihan: sebutkan satu cara menekan defleksi geser panel sandwich (kunci: pilih inti honeycomb lebih padat atau tebal).</p>
<h4>Batas Cakupan</h4><p>Analisis penuh komposit di rumpun Material Maju.</p>
<h4>Keterkaitan</h4><p>Menjaga batas penerapan rumus homogen.</p>
<p><strong>Sumber:</strong> Gibson & Ashby (1997), Cellular Solids.</p>
</details>
<details><summary><h3>E. Kriteria Cepat Memutuskan Perlu Tidaknya Koreksi Geser</h3></summary>
<p><strong>Catatan:</strong> Menetapkan aturan praktis satu baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghemat waktu hitungan pada balok normal sekaligus aman pada balok pendek.</p>
<h4>Poin bahasan</h4><ul><li>L/h >= 10 (logam homogen): abaikan geser.</li><li>5 <= L/h < 10: cek cepat porsi geser.</li><li>L/h < 5: wajib hitung y_geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas L/h = 10 untuk Euler-Bernoulli murni.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio L/h di langkah awal sebelum memilih rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 50 mm sepanjang L = 800 mm (L/d = 16) jelas aman memakai Euler-Bernoulli murni; braket panjang 150 mm setinggi 100 mm (L/h = 1,5) wajib memakai koreksi geser atau FEA. Latihan: klasifikasikan balok L = 1200 mm, h = 200 mm (kunci: L/h = 6, cek cepat geser).</p>
<h4>Batas Cakupan</h4><p>Pengecualian untuk panel sandwich dan kayu berserat.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan koreksi balok pendek.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 9.8.</p>
</details>
</details>

<details><summary><h2>Bab 18: Defleksi Balok dengan Beban Momen Ujung dan Kombinasi Beban Campuran</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan momen kopel di tumpuan dan gaya melintang untuk membentuk kurva elastik bertitik belok.</p>
<details><summary><h3>A. Balok Tumpuan Sederhana dengan Satu Momen Ujung M_A</h3></summary>
<p><strong>Catatan:</strong> Rumus sudut rotasi kedua ujung dan lendutan maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efek momen eksentris akibat braket atau kabel di ujung balok.</p>
<h4>Poin bahasan</h4><ul><li>theta_A = M_A*L / (3*E*I); theta_B = M_A*L / (6*E*I).</li><li>Rasio kemiringan ujung bermomen vs ujung jauh selalu 2:1.</li><li>y_max = M_A*L^2 / (9*sqrt(3)*E*I) di x = 0,577*L dari B.</li></ul>
<h4>Definisi &amp; notasi</h4><p>M_A = momen kopel pada tumpuan A (N*mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tanda sesuai arah putar M_A terhadap sumbu lendutan.</p>
<h4>Contoh &amp; latihan</h4><p>Poros ujung yang mendapat momen kopel dari puli eksentris melengkung asimetris dengan puncak di 0,423*L dari tumpuan A. Latihan: cek rasio theta_A/theta_B (kunci: 2,0).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada tumpuan sendi-rol bebas rotasi.</p>
<h4>Keterkaitan</h4><p>Dipakai pada superposisi kombinasi Bab 18B.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Appendix C; Beer et al. (2020).</p>
</details>
<details><summary><h3>B. Dua Momen Ujung Sama Besar (Lentur Murni) vs Berlawanan Arah</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kurva berbentuk busur tunggal (C-shape) vs kurva S (S-shape).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali efek titik belok terhadap kekakuan efektif.</p>
<h4>Poin bahasan</h4><ul><li>Momen sama arah (lentur murni): y_max = M*L^2 / (8*E*I) di tengah.</li><li>Momen berlawanan (kurva S): titik belok tepat di L/2, y_max jauh lebih kecil.</li><li>Menurunkan lendutan efektif dengan pengalihan momen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva C (single curvature) vs kurva S (double curvature).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan momen puncak di tumpuan terhadap posisi titik belok.</p>
<h4>Contoh &amp; latihan</h4><p>Konfigurasi kurva S menghasilkan lendutan maksimum hampir seperempat kali lebih kecil dibanding lentur murni bermomen sama. Latihan: hitung y_max lentur murni bila M = 10 kN*m, L = 2 m, EI = 4x10^12 N*mm^2 (kunci: 1,25 mm).</p>
<h4>Batas Cakupan</h4><p>Batas elastis tanpa tekuk lateral-torsional.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke prinsip jepit-jepit Bab 4.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Appendix G.</p>
</details>
<details><summary><h3>C. Superposisi Beban Merata dan Momen Ujung</h3></summary>
<p><strong>Catatan:</strong> Memodelkan balok dengan sambungan semi-rigid atau overhang di kedua ujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur momen ujung untuk meminimalkan lendutan tengah bentang.</p>
<h4>Poin bahasan</h4><ul><li>Momen negatif ujung mengangkat tengah bentang ke atas.</li><li>Beban merata mendorong tengah bentang ke bawah.</li><li>Keseimbangan optimal: M_ujung ~ q*L^2 / 12 (setara jepit-jepit).</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_mid = 5*q*L^4/(384*E*I) - M_ujung*L^2/(8*E*I).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan suku pengangkat momen ujung dari lendutan beban merata.</p>
<h4>Contoh &amp; latihan</h4><p>Bila M_ujung = qL^2/12, y_mid = (5/384 - 1/96)*qL^4/(EI) = qL^4/(384EI), persis mengembalikan rumus jepit-jepit! Latihan: cari M_ujung yang membuat y_mid tepat nol (kunci: 5qL^2/48).</p>
<h4>Batas Cakupan</h4><p>Momen negatif besar tetap menaikkan tegangan di tumpuan.</p>
<h4>Keterkaitan</h4><p>Menguatkan Bab 6.</p>
<p><strong>Sumber:</strong> Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Menangani Beban Kombinasi Aksial-Lentur (Pengantar Efek P-delta)</h3></summary>
<p><strong>Catatan:</strong> Peringatan bahwa gaya tekan aksial besar memperbesar lendutan lentur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan rezim balok murni vs balok-kolom (beam-column).</p>
<h4>Poin bahasan</h4><ul><li>Gaya tekan P menimbulkan momen sekunder P*y.</li><li>Faktor amplifikasi kira-kira 1 / (1 - P/P_cr).</li><li>Bila P < 0,05*P_cr, efek sekunder umumnya < 5%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_cr = beban kritis Euler (dibahas penuh di Buku 41).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa rasio P/P_cr sebelum memakai superposisi linear biasa.</p>
<h4>Contoh &amp; latihan</h4><p>Bila sebuah balok menerima gaya tekan 20% dari beban kritis tekuknya, lendutan aktualnya membesar kira-kira 1/(1 - 0,20) = 1,25x (+25%). Latihan: hitung amplifikasi pada P/P_cr = 0,10 (kunci: 1,11x).</p>
<h4>Batas Cakupan</h4><p>Analisis penuh stabilitas kolom ada di Buku 41.</p>
<h4>Keterkaitan</h4><p>Transisi konseptual dari Buku 40 ke Buku 41.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961), Theory of Elastic Stability.</p>
</details>
<details><summary><h3>E. Ringkasan Verifikasi Keseimbangan Momen Gabungan</h3></summary>
<p><strong>Catatan:</strong> Cek silang nilai momen di ujung dan tengah setelah superposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari penjumlahan tanda momen terbalik.</p>
<h4>Poin bahasan</h4><ul><li>Gambar ulang diagram momen akhir hasil superposisi.</li><li>Pastikan perubahan gradien V sesuai beban luar.</li><li>Cek titik belok.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diagram momen superposisi akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan ordinat diagram momen di x = 0, L/2, dan L sebagai cek cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Bila kedua momen ujung M_A = M_B = -qL^2/12, maka momen tengah bersih turun dari +qL^2/8 menjadi +qL^2/24. Latihan: hitung penurunan momen tengah dalam persen (kunci: 66,7%).</p>
<h4>Batas Cakupan</h4><p>Wajib dilakukan sebelum verifikasi tegangan akhir.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan beban campuran.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); Beer et al. (2020).</p>
</details>
</details>

<details><summary><h2>Bab 19: Balok di Atas Fondasi Elastis Sekilas untuk Rel Mesin dan Landasan Poros</h2></summary>
<p><strong>Catatan:</strong> Pengantar singkat model Winkler untuk rel mesin, bantalan rel kereta, dan landasan baja di atas beton/karet.</p>
<details><summary><h3>A. Model Fondasi Winkler (p = k_f * y) dan Panjang Karakteristik</h3></summary>
<p><strong>Catatan:</strong> Menggambarkan fondasi elastis sebagai deretan pegas kontinu tak terhubung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami parameter lambda = (k_f / 4*E*I)^(1/4).</p>
<h4>Poin bahasan</h4><ul><li>Gaya reaksi fondasi per panjang berbanding lurus lendutan lokal.</li><li>Satuan modulus fondasi k_f adalah N/mm^2 (gaya/panjang per lendutan).</li><li>Panjang karakteristik l_c = 1/lambda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_f = kekakuan fondasi per satuan panjang (N/mm^2); lambda (1/mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Persamaan diferensial: EI * d^4y/dx^4 + k_f * y = q(x).</p>
<h4>Contoh &amp; latihan</h4><p>Semakin kaku fondasi (k_f besar), semakin cepat gelombang lendutan rel meluruh menjauh dari titik beban. Latihan: sebutkan dua contoh struktur nyata berfondasi elastis (kunci: rel kereta, pipa tertanam).</p>
<h4>Batas Cakupan</h4><p>Model Winkler mengabaikan ikatan geser di dalam tanah/fondasi.</p>
<h4>Keterkaitan</h4><p>Aplikasi praktis penyangga rel Bab 15.</p>
<p><strong>Sumber:</strong> Hetenyi (1946), Beams on Elastic Foundation; Roark's Formulas.</p>
</details>
<details><summary><h3>B. Solusi Beban Terpusat pada Balok Panjang Tak Hingga</h3></summary>
<p><strong>Catatan:</strong> Rumus lendutan maksimum tepat di bawah beban roda pada rel panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan puncak rel tanpa harus menganalisis ujung jauh.</p>
<h4>Poin bahasan</h4><ul><li>y_max = P*lambda / (2*k_f).</li><li>Momen maksimum M_max = P / (4*lambda).</li><li>Gelombang lendutan meredam di x = pi/lambda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P = beban roda terpusat (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan bila panjang rel aktual L >= 2*pi/lambda (balok dianggap panjang).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x = pi/lambda dari titik roda, lendutan turun mendekati nol bahkan sedikit mengangkat (uplift). Latihan: jika beban P digandakan, bagaimana perubahan y_max dan M_max? (kunci: keduanya naik 2x).</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk rel sangat pendek (perlakuan sebagai balok kaku).</p>
<h4>Keterkaitan</h4><p>Melengkapi studi kasus rel Bab 15.</p>
<p><strong>Sumber:</strong> Hetenyi (1946); Young, Budynas & Sadegh (2020).</p>
</details>
<details><summary><h3>C. Klasifikasi Balok Pendek, Sedang, dan Panjang (beta*L)</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah ujung balok memengaruhi lendutan di bawah beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rumus sederhana berdasarkan bilangan tak berdimensi lambda*L.</p>
<h4>Poin bahasan</h4><ul><li>lambda*L < pi/4: balok kaku pendek (lendutan hampir seragam).</li><li>pi/4 <= lambda*L <= pi: balok panjang sedang.</li><li>lambda*L > pi: balok panjang tak hingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter tak berdimensi lambda*L.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lambda terlebih dahulu, kalikan panjang rel L, lalu klasifikasikan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pelat landasan mesin sangat tebal di atas bantalan karet tipis umumnya termasuk balok kaku pendek (lambda*L kecil). Latihan: sebutkan dampak mempertebal pelat landasan terhadap lambda (kunci: lambda mengecil).</p>
<h4>Batas Cakupan</h4><p>Klasifikasi membantu menghindari pemodelan rumit tak perlu.</p>
<h4>Keterkaitan</h4><p>Mendukung keputusan cepat perancangan fondasi.</p>
<p><strong>Sumber:</strong> Hetenyi (1946).</p>
</details>
<details><summary><h3>D. Keuntungan dan Batas Praktis Bantalan Elastis pada Rel Mesin</h3></summary>
<p><strong>Catatan:</strong> Mengatur kekakuan bantalan agar meredam getaran tanpa mengorbankan presisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai tradeoff antara isolasi getaran dan stabilitas posisi.</p>
<h4>Poin bahasan</h4><ul><li>Bantalan terlalu lunak menyebabkan lendutan berlebih saat beban lewat.</li><li>Bantalan terlalu keras gagal meredam getaran.</li><li>Kombinasi rel kaku (EI besar) di atas bantalan tepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tradeoff presisi statik vs isolasi dinamik.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek lendutan statik rel terlebih dahulu sebelum menyetujui kekerasan karet dudukan.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih dudukan elastomer untuk mesin CNC memerlukan cek lendutan diferensial saat meja mesin bergerak ke ujung rel. Latihan: sebutkan efek kekakuan fondasi terhadap momen lentur puncak di bawah roda.</p>
<h4>Batas Cakupan</h4><p>Analisis isolasi getaran lengkap di Buku 33.</p>
<h4>Keterkaitan</h4><p>Terkait rumpun Getaran Mekanik.</p>
<p><strong>Sumber:</strong> Rao (2017); Hetenyi (1946).</p>
</details>
<details><summary><h3>E. Pemeriksaan Silang Hasil Fondasi Elastis terhadap Balok Biasa</h3></summary>
<p><strong>Catatan:</strong> Membandingkan y_max fondasi elastis vs balok tumpuan sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari manfaat penopang kontinu dalam memangkas lendutan.</p>
<h4>Poin bahasan</h4><ul><li>Fondasi kontinu menekan lendutan jauh di bawah balok bentang bebas.</li><li>Momen puncak juga turun tajam.</li><li>Cocok untuk beban roda berat berjalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio reduksi lendutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kontak penuh tetap terjaga (tanpa celah kosong di bawah rel).</p>
<h4>Contoh &amp; latihan</h4><p>Gaya angkat (uplift) di samping titik beban harus ditahan oleh baut angkur rel agar model Winkler tetap sah. Latihan: mengapa retak pada lantai beton merusak asumsi k_f konstan?</p>
<h4>Batas Cakupan</h4><p>Pengantar kualitatif-praktis.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan fondasi elastis.</p>
<p><strong>Sumber:</strong> Roark's Formulas, 9th ed.</p>
</details>
</details>

<details><summary><h2>Bab 20: Metode Luas Momen (Moment-Area) sebagai Alternatif Integrasi Sekilas</h2></summary>
<p><strong>Catatan:</strong> Metode geometris dua teorema Mohr untuk mencari sudut putar dan simpangan tangensial tanpa integrasi aljabar.</p>
<details><summary><h3>A. Teorema Pertama Luas Momen (Perubahan Sudut Rotasi)</h3></summary>
<p><strong>Catatan:</strong> Selisih sudut antara dua titik sama dengan luas diagram M/(EI) di antaranya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan sudut theta_B/A secara visual dari diagram segitiga/persegi.</p>
<h4>Poin bahasan</h4><ul><li>theta_B/A = theta_B - theta_A = luas diagram M/EI antara A dan B.</li><li>Sangat cepat untuk beban titik dan momen konstan.</li><li>Tanda luas mengikuti tanda momen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>theta_B/A (radian).</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar diagram M/EI, bagi menjadi segitiga/persegi panjang baku, hitung total luasnya.</p>
<h4>Contoh &amp; latihan</h4><p>Kantilever beban ujung P memiliki diagram M/EI berbentuk segitiga beralas L dan tinggi PL/(EI). Luasnya = 0,5 * L * PL/(EI) = PL^2/(2EI) = theta_tip. Latihan: hitung luas untuk momen konstan M_0 sepanjang L (kunci: M_0*L/EI).</p>
<h4>Batas Cakupan</h4><p>Kurang praktis bila diagram M sangat rumit.</p>
<h4>Keterkaitan</h4><p>Alternatif visual bagi Bab 5.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.4; Beer et al. (2020), Sec. 9.6.</p>
</details>
<details><summary><h3>B. Teorema Kedua Luas Momen (Simpangan Tangensial)</h3></summary>
<p><strong>Catatan:</strong> Jarak vertikal titik B ke garis singgung di A sama dengan momen pertama luas M/EI terhadap B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan ujung kantilever langsung dari titik berat segitiga.</p>
<h4>Poin bahasan</h4><ul><li>t_B/A = x_bar_B * Luas(M/EI antara A dan B).</li><li>x_bar_B wajib diukur DARI titik target B (bukan dari A!).</li><li>Pada kantilever, karena garis singgung di A mendatar, t_B/A = y_B.</li></ul>
<h4>Definisi &amp; notasi</h4><p>t_B/A = simpangan tangensial (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan luas tiap bagian diagram dengan jarak pusat beratnya menuju titik B.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kantilever beban ujung, titik berat segitiga berada pada jarak 2L/3 dari ujung bebas B: y_B = (PL^2/2EI)*(2L/3) = PL^3/(3EI). Latihan: hitung y_B untuk beban merata q (luas parabola = qL^3/(6EI), x_bar dari B = 3L/4 -> kunci: qL^4/(8EI)).</p>
<h4>Batas Cakupan</h4><p>Kesalahan paling sering adalah tertukar titik ukur x_bar.</p>
<h4>Keterkaitan</h4><p>Memperdalam intuisi geometri kurva elastik.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 12.4.</p>
</details>
<details><summary><h3>C. Penerapan pada Balok Tumpuan Sederhana</h3></summary>
<p><strong>Catatan:</strong> Menggunakan simpangan tangensial di tumpuan untuk memperoleh sudut theta_A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan lendutan tengah bentang tanpa mengetahui titik singgung mendatar terlebih dahulu.</p>
<h4>Poin bahasan</h4><ul><li>Hitung t_B/A terhadap tumpuan B.</li><li>theta_A = t_B/A / L.</li><li>Gunakan selisih garis singgung untuk lendutan titik C.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y_C = x_C * theta_A - t_C/A.</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik garis singgung miring dari tumpuan A menuju atas B, lalu kurangkan t_C/A.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk beban tengah P simetris, theta_A dapat langsung dihitung dari separuh luas segitiga M/EI menuju titik tengah (tempat theta = 0). Latihan: keuntungan simetri dalam teorema luas momen?</p>
<h4>Batas Cakupan</h4><p>Asumsi balok prismatik atau bertingkat sederhana.</p>
<h4>Keterkaitan</h4><p>Alternatif superposisi Bab 6.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 9.6.</p>
</details>
<details><summary><h3>D. Keunggulan Visual pada Balok Bertingkat Sederhana</h3></summary>
<p><strong>Catatan:</strong> Menggambar diagram M/EI yang melompat di tiap perubahan I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lendutan poros bertangga 2–3 tingkat dengan cepat di kertas.</p>
<h4>Poin bahasan</h4><ul><li>Diagram M segitiga berubah menjadi beberapa trapesium M/EI.</li><li>Cukup hitung luas trapesium dan pusat beratnya.</li><li>Transparan secara fisik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diagram M/EI bertangga.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi diagram di posisi perubahan I, evaluasi ordinat kiri dan kanan lompatan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada balok dua segmen, bila I pangkal 2x lebih besar dari I ujung, ordinat M/EI di pangkal langsung turun setengahnya. Latihan: mana yang lebih praktis untuk poros 8 tingkat, luas momen atau Python Macaulay?</p>
<h4>Batas Cakupan</h4><p>Untuk > 4 segmen, gunakan metode numerik Bab 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 11.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); Beer et al. (2020).</p>
</details>
<details><summary><h3>E. Kesalahan Klasik Pengukuran x_bar dalam Teorema Kedua</h3></summary>
<p><strong>Catatan:</strong> Mencegah kekeliruan mengukur jarak pusat berat dari tumpuan yang salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan konsistensi rumus t_B/A.</p>
<h4>Poin bahasan</h4><ul><li>Pada t_B/A, jarak diukur ke titik B.</li><li>Pada segitiga siku-siku, jarak ke sudut lancip 2L/3 dan ke siku-siku L/3.</li><li>Tandai posisi titik berat langsung di sketsa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>x_bar diukur dari titik deviasi B.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tuliskan 'ukur dari titik ...' sebelum mengalikan luas dengan x_bar.</p>
<h4>Contoh &amp; latihan</h4><p>Mengukur jarak 1/3 L alih-alih 2/3 L pada kantilever beban ujung menghasilkan PL^3/(6EI), meleset tepat setengahnya. Latihan: hitung jarak pusat berat trapesium tinggi a dan b lebar L dari sisi b (kunci: x_bar = L*(2a + b) / (3*(a + b))).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh aplikasi luas momen.</p>
<h4>Keterkaitan</h4><p>Pengingat verifikasi sebelum Bab 21.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 9.6.</p>
</details>
</details>

<details><summary><h2>Bab 21: Defleksi Rangka Sederhana dengan Pendekatan Balok Ekuivalen Sekilas</h2></summary>
<p><strong>Catatan:</strong> Mengestimasi lendutan rangka batang (truss) datar menggunakan kekakuan lentur efektif I_eff.</p>
<details><summary><h3>A. Konsep Kekakuan Ekuivalen Rangka Batang Sejajar</h3></summary>
<p><strong>Catatan:</strong> Menghitung I_eff dari dua batang tepi atas dan bawah pada jarak tinggi H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendapatkan estimasi cepat lendutan rangka tanpa menyelesaikan matriks semua batang.</p>
<h4>Poin bahasan</h4><ul><li>Batang chord atas-bawah menahan momen seperti flens profil I.</li><li>I_eff ~ 2 * A_chord * (H/2)^2 = 0,5 * A_chord * H^2.</li><li>Hanya valid untuk rangka panjang ramping.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A_chord = luas satu batang tepi; H = tinggi total rangka (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan I_eff ke rumus balok tumpuan sederhana (5qL^4/384EI atau PL^3/48EI).</p>
<h4>Contoh &amp; latihan</h4><p>Rangka sepanjang 10 m, tinggi H = 1 m, A_chord = 1000 mm^2 memberi I_eff ~ 500x10^6 mm^4. Latihan: hitung I_eff bila tinggi rangka digandakan ke 2 m (kunci: 2000x10^6 mm^4, naik 4x!).</p>
<h4>Batas Cakupan</h4><p>Mengabaikan deformasi batang diagonal web.</p>
<h4>Keterkaitan</h4><p>Perluasan praktis konsep profil I Bab 2.</p>
<p><strong>Sumber:</strong> Roark's Formulas; Beer et al. (2020).</p>
</details>
<details><summary><h3>B. Kontribusi Deformasi Geser Batang Diagonal</h3></summary>
<p><strong>Catatan:</strong> Mengingat bahwa batang diagonal rangka lebih fleksibel daripada pelat web utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan koreksi 15–30% pada hasil lendutan rangka ekuivalen.</p>
<h4>Poin bahasan</h4><ul><li>Makin besar sudut diagonal atau makin tipis batangnya, makin besar lendutan geser.</li><li>Rasio bentang-tinggi L/H < 8 membuat kontribusi geser nyata.</li><li>Estimasi ekuivalen selalu sedikit under-predict tanpa koreksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor koreksi empiris rangka: 1,15 sampai 1,30.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan y_lentur,eff dengan faktor koreksi 1,2 bila L/H sekitar 8–10 untuk estimasi awal aman.</p>
<h4>Contoh &amp; latihan</h4><p>Rangka pendek L/H = 5 mengalami deformasi diagonal besar sehingga wajib memakai metode kerja virtual/Castigliano atau FEA batang. Latihan: mengapa rangka segitiga lebih kaku daripada rangka tanpa diagonal?</p>
<h4>Batas Cakupan</h4><p>Analisis rangka batang eksak berada di buku Statika/Struktur.</p>
<h4>Keterkaitan</h4><p>Mengaitkan efek geser Bab 17 pada rangka.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Structural Analysis.</p>
</details>
<details><summary><h3>C. Membandingkan Rangka Ekuivalen terhadap Balok WF Tunggal</h3></summary>
<p><strong>Catatan:</strong> Menilai keunggulan rasio kekakuan-per-berat rangka pada bentang panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rangka dibanding balok pejal saat bentang melewati 8–12 m.</p>
<h4>Poin bahasan</h4><ul><li>Rangka menaruh hampir seluruh baja di jarak H/2 terjauh.</li><li>Hemat berat baja namun tinggi biaya pengelasan.</li><li>Ruang kosong di tengah bisa dilewati pipa/kabel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi kekakuan rangka vs balok WF.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan total massa baja pada nilai I_eff sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bentang crane overhead 18 m, struktur box girder atau truss jauh lebih ringan daripada profil WF tunggal ber-I sama. Latihan: satu kekurangan utama struktur rangka dibanding balok WF? (kunci: biaya fabrikasi/las tinggi).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konsep perbandingan awal.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 2D.</p>
<p><strong>Sumber:</strong> Ashby (2017); AISC Design Guide.</p>
</details>
<details><summary><h3>D. Cek Ulang Kekakuan Sambungan Baut/Las pada Rangka</h3></summary>
<p><strong>Catatan:</strong> Menghindari slip lubang baut yang memperbesar lendutan total di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lendutan elastis teoretis dari kelonggaran perakitan.</p>
<h4>Poin bahasan</h4><ul><li>Sambungan baut bearing-type bisa mengalami slip 1–2 mm per sambungan.</li><li>Gunakan baut friksi (slip-critical) atau las untuk rangka presisi.</li><li>Amati perpindahan awal saat uji beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Delta_slip = kelonggaran perakitan kumulatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pertimbangkan sambungan las penuh atau slip-critical pada rangka penyangga mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Lima sambungan ber-slip masing-masing 0,5 mm mudah menambahkan lendutan lebih besar dari deformasi elastis batang itu sendiri. Latihan: mengapa rangka presisi jarang memakai baut kendur lubang oversize?</p>
<h4>Batas Cakupan</h4><p>Detail sambungan di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Melengkapi kewaspadaan Bab 13.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. J3.</p>
</details>
<details><summary><h3>E. Kapan Beralih dari Pendekatan Ekuivalen ke Metode Elemen Hingga</h3></summary>
<p><strong>Catatan:</strong> Menetapkan batas keandalan aproksimasi balok ekuivalen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan model rangka eksak wajib dijalankan.</p>
<h4>Poin bahasan</h4><ul><li>Hanya pakai ekuivalen untuk penyaringan konsep awal.</li><li>Wajib verifikasi rangka aktual bila beban terpusat besar atau rangka asimetris.</li><li>Cek tekuk batang tekan (Buku 41).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas validitas estimasi kasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan desain final dengan analisis gaya batang eksak + cek tekuk.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah mendapatkan dimensi perkiraan chord dari I_eff, setiap batang diagonal dan tekan tetap harus diperiksa terhadap tekuk Euler/Johnson (Buku 41). Latihan: rujuk buku mana untuk pemeriksaan batang tekan rangka? (kunci: Buku 41).</p>
<h4>Batas Cakupan</h4><p>Bukan pengganti analisis struktur resmi.</p>
<h4>Keterkaitan</h4><p>Transisi alami ke Buku 41.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); AISC 360-22.</p>
</details>
</details>

<details><summary><h2>Bab 22: Lendutan Jangka Panjang akibat Creep pada Balok Polimer Sekilas Pembanding</h2></summary>
<p><strong>Catatan:</strong> Mengapa balok plastik/polimer terus melendut perlahan di bawah beban tetap meskipun jauh di bawah batas luluh.</p>
<details><summary><h3>A. Fenomena Creep Viscoelastis pada Polimer vs Elastisitas Logam</h3></summary>
<p><strong>Catatan:</strong> Membedakan lendutan instan elastis dari tambahan lendutan bergantung waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari bahaya memakai E jangka pendek katalog untuk desain beban tetap plastik.</p>
<h4>Poin bahasan</h4><ul><li>Pada suhu ruang, baja nyaris bebas creep; polimer sangat rentan.</li><li>Regangan terus bertambah seiring jam, bulan, hingga tahun.</li><li>Pengaruh kuat suhu operasi terhadap laju creep.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus creep E_c(t, T) = sigma / epsilon(t, T).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan E_c (turun terhadap waktu), bukan E instan, saat menghitung lendutan jangka panjang polimer.</p>
<h4>Contoh &amp; latihan</h4><p>Polimer teknik (seperti nilon atau polikarbonat) yang mendapat beban konstan 1 tahun bisa memiliki modulus efektif turun menjadi 40–60% dari nilai awal sehingga lendutannya berlipat dua. Latihan: mengapa baja suhu ruang umumnya tidak perlu memakai E_c?</p>
<h4>Batas Cakupan</h4><p>Creep suhu tinggi logam dibahas penuh di Buku 45.</p>
<h4>Keterkaitan</h4><p>Pembanding penting bagi asumsi elastis konstan Bab 1.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), 10th ed.; Ehrenstein (2001).</p>
</details>
<details><summary><h3>B. Konsep Modulus Sekan (Creep Modulus) dalam Rumus Balok</h3></summary>
<p><strong>Catatan:</strong> Mengganti E dengan E_c pada rumus lendutan baku (misal 5qL^4/384E_c*I).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan lendutan setelah 1000 jam atau 10.000 jam operasi.</p>
<h4>Poin bahasan</h4><ul><li>Baca kurva isokronus tegangan-regangan dari pemasok polimer.</li><li>Hitung E_c = sigma / epsilon_total(t).</li><li>Substitusi langsung ke rumus Buku 40.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E_c(t) < E_0 (modulus awal).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan beban berada di rezim viskoelastis linear (regangan rendah).</p>
<h4>Contoh &amp; latihan</h4><p>Balok nilon memiliki E_0 = 2500 MPa (y_instan = 2,0 mm). Setelah 10.000 jam E_c turun ke 1000 MPa, maka lendutan jangka panjang mencapai 5,0 mm (+150%). Latihan: hitung y jangka panjang bila E_c turun menjadi 1250 MPa (kunci: 4,0 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku jika tegangan mendekati batas patah creep.</p>
<h4>Keterkaitan</h4><p>Menunjukkan batas waktu dari Bab 12.</p>
<p><strong>Sumber:</strong> DuPont / BASF Polymer Design Guides; Ehrenstein (2001).</p>
</details>
<details><summary><h3>C. Dampak Serat Penguat (Glass-Filled) dan Rusuk Penyangga</h3></summary>
<p><strong>Catatan:</strong> Menekan lendutan creep polimer secara efektif lewat penguatan geometri dan serat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih strategi murah mencegah melengkungnya rumah plastik.</p>
<h4>Poin bahasan</h4><ul><li>Menambah serat kaca 30% (PA66-GF30) drastis menaikkan E dan menekan creep.</li><li>Rusuk pengaku (ribs) menaikkan I dengan sedikit resin.</li><li>Kurangi tegangan kerja konstan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>PA66-GF30 = nilon diperkuat 30% serat kaca.</p>
<h4>Rumus &amp; prosedur</h4><p>Kombinasikan rusuk I tinggi dengan resin berpenguat serat bila komponen plastik memikul beban tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Mengganti polimer murni ke varian glass-filled 30% dapat meningkatkan kekakuan lentur lebih dari 2–3 kali lipat sekaligus menurunkan laju creep tajam. Latihan: sebutkan satu dampak negatif serat kaca pada keausan cetakan injeksi.</p>
<h4>Batas Cakupan</h4><p>Aspek cetakan injeksi di rumpun Manufaktur.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9D untuk material non-logam.</p>
<p><strong>Sumber:</strong> ASM Engineered Materials Handbook Vol. 2.</p>
</details>
<details><summary><h3>D. Batas Suhu Kerja dan Relaksasi Tegangan</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa kenaikan suhu 20–30 C saja mampu mempercepat lendutan plastik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa lembar data E_c pada suhu operasi maksimum aktual.</p>
<h4>Poin bahasan</h4><ul><li>Mendekati suhu transisi kaca (Tg), modulus polimer anjlok tajam.</li><li>Pada deformasi konstan (klip jepit), gaya jepit meluruh (relaksasi).</li><li>Hindari polimer tanpa penguat dekat sumber panas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tg = glass transition temperature (C).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu desain berdasarkan T_max lingkungan, bukan suhu laboratorium 23 C.</p>
<h4>Contoh &amp; latihan</h4><p>Casing polimer yang kokoh pada 23 C bisa melendut parah di dalam ruang mesin bersuhu 80 C. Latihan: beda antara creep (beban konstan) dan relaksasi (regangan konstan)?</p>
<h4>Batas Cakupan</h4><p>Analisis mendalam viskoelastisitas di rumpun Material.</p>
<h4>Keterkaitan</h4><p>Menyiapkan batas transisi menuju Buku 45.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), Bab 15.</p>
</details>
<details><summary><h3>E. Ringkasan Pembanding Logam vs Polimer</h3></summary>
<p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 40 yang berfokus pada balok elastis tidak bergantung waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah pakai rumus elastis murni pada komponen polimer jangka panjang.</p>
<h4>Poin bahasan</h4><ul><li>Logam suhu ruang: gunakan E konstan.</li><li>Polimer beban tetap: gunakan E_c(t, T).</li><li>Logam suhu tinggi > 0,4 T_m: beralih ke Buku 45.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas domain waktu dan suhu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan material dan suhu sebelum mempercayai angka lendutan akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk poros baja di suhu 40 C, rumus Buku 40 berlaku penuh sepanjang umur pakai; untuk rak polimer beban berat, cek E_c 10.000 jam. Latihan: rujuk buku mana untuk creep logam turbin? (kunci: Buku 45).</p>
<h4>Batas Cakupan</h4><p>Bab bersifat pembanding ringkas.</p>
<h4>Keterkaitan</h4><p>Menutup isu material sebelum verifikasi akhir Bab 23.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020).</p>
</details>
</details>

<details><summary><h2>Bab 23: Pemeriksaan Silang Defleksi Hitung terhadap Batas Kelonggaran Rakitan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan angka defleksi hitung dengan toleransi geometri rakitan agar tidak terjadi tabrakan komponen.</p>
<details><summary><h3>A. Anggaran Kelonggaran (Clearance Budget) Dinamis vs Statik</h3></summary>
<p><strong>Catatan:</strong> Memisahkan celah awal gambar dari pengurangan celah akibat lendutan kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin celah kerja aktual selalu positif saat mesin berbeban penuh.</p>
<h4>Poin bahasan</h4><ul><li>Celah_kerja = Celah_min,rakitan - y_beban - delta_termal.</li><li>Lendutan tidak boleh menghabiskan 100% celah statik.</li><li>Pertimbangkan lendutan dua komponen berhadapan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Celah_min,kerja > 0 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel anggaran celah untuk setiap antarmuka kritis (rotor-stator, gigi-rumah, rel-kereta).</p>
<h4>Contoh &amp; latihan</h4><p>Celah statik minimum gambar = 0,80 mm. Bila lendutan poros 0,35 mm dan ekspansi termal 0,15 mm, celah sisa kerja = 0,30 mm (aman). Latihan: hitung celah sisa jika beban kejut menaikkan lendutan ke 0,70 mm (kunci: -0,05 mm, bertabrakan!).</p>
<h4>Batas Cakupan</h4><p>Toleransi statistik RSS ada di rumpun Metrologi.</p>
<h4>Keterkaitan</h4><p>Menerapkan seluruh keluaran Buku 40 ke perakitan nyata.</p>
<p><strong>Sumber:</strong> Drake (1999), Dimensioning and Tolerancing Handbook.</p>
</details>
<details><summary><h3>B. Camber (Lengkungan Awal) untuk Mengompensasi Lendutan</h3></summary>
<p><strong>Catatan:</strong> Mengenal teknik membengkokkan balok sedikit ke atas saat fabrikasi agar rata saat berbeban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan camber layak dipakai pada balok bentang panjang.</p>
<h4>Poin bahasan</h4><ul><li>Balok derek dan jembatan sering diberi camber sebesar ~ y_beban,tetap.</li><li>Saat beban bekerja, balok menjadi hampir datar sempurna.</li><li>Tidak mengurangi tegangan maupun menaikkan kekakuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Camber awal ~ y_dead + 0,5*y_live (opsional).</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan nilai camber dan toleransi secara eksplisit pada gambar fabrikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok bentang 12 m yang melendut 18 mm di bawah beban tetap dibuat dengan camber naik 18 mm sehingga tampak rata saat beroperasi. Latihan: apakah memberi camber mengubah nilai tegangan puncak lentur? (kunci: tidak).</p>
<h4>Batas Cakupan</h4><p>Lebih umum pada struktur besar daripada poros presisi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 12 dengan fabrikasi.</p>
<p><strong>Sumber:</strong> AISC Steel Construction Manual, Sec. M2.</p>
</details>
<details><summary><h3>C. Uji Validasi Lendutan Sederhana dengan Dial Indicator di Bengkel</h3></summary>
<p><strong>Catatan:</strong> Prosedur verifikasi angka hitungan teoritis menggunakan alat ukur fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kesalahan asumsi tumpuan atau material lewat uji beban ringan.</p>
<h4>Poin bahasan</h4><ul><li>Pasang dial indicator pada dudukan magnetik terpisah.</li><li>Ukur perpindahan saat beban uji P_uji diberikan bertahap.</li><li>Bandingkan kemiringan P/y aktual terhadap k teoritis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_ukur = Delta_P / Delta_y.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika k_ukur jauh lebih kecil dari k_hitung (< 80%), periksa kelonggaran tumpuan atau ketebalan aktual profil.</p>
<h4>Contoh &amp; latihan</h4><p>Pengujian poros dengan beban uji 2 kN memberi y = 0,25 mm vs prediksi 0,20 mm (k_ukur = 80% k_hitung), mengisyaratkan kekakuan dudukan bantalan sedikit elastis. Latihan: mengapa titik referensi dial indicator tidak boleh menempel pada balok yang diuji?</p>
<h4>Batas Cakupan</h4><p>Pengujian getaran modal di rumpun Pengujian.</p>
<h4>Keterkaitan</h4><p>Menutup lingkaran desain-ke-verifikasi fisik.</p>
<p><strong>Sumber:</strong> ISO 9001:2015; Doebelin (2004), Measurement Systems.</p>
</details>
<details><summary><h3>D. Dokumentasi Akhir Hasil Analisis Defleksi untuk Audit</h3></summary>
<p><strong>Catatan:</strong> Format ringkas pelaporan lengkap Buku 40.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin semua asumsi, rumus, dan batas aman dapat ditelusuri ulang.</p>
<h4>Poin bahasan</h4><ul><li>Catat: E, I, L, tipe tumpuan, kombinasi beban, metode.</li><li>Catat: y_max, theta_max, batas izin, dan margin.</li><li>Sertakan referensi tabel/buku.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jejak audit kekakuan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan satu lembar ringkasan per balok/poros kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan baik mencantumkan: 'y = 14,65 + 5,21 = 19,86 mm <= L/250 (24,0 mm), E=200 GPa, I=86,4e6 mm^4, CalcTree/Roark.' Latihan: informasi mana yang paling sering hilang saat laporan defleksi ditinjau?</p>
<h4>Batas Cakupan</h4><p>Praktik dokumentasi internal.</p>
<h4>Keterkaitan</h4><p>Menjaga standar keterlacakan seperti Buku 39.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); ISO 9001:2015.</p>
</details>
<details><summary><h3>E. Peta Lanjut Estafet Pengetahuan: Dari Defleksi ke Tekuk Kolom (Buku 41)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan penguasaan kelenturan balok (Buku 40) menuju stabilitas tekuk kolom (Buku 41).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami benang merah persamaan garis elastik antara lentur dan tekuk.</p>
<h4>Poin bahasan</h4><ul><li>Buku 40: beban melintang -> masalah nilai batas defleksi.</li><li>Buku 41: beban aksial tekan -> masalah nilai eigen (tekuk Euler).</li><li>Keduanya menggunakan parameter kunci kekakuan lentur EI.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transisi EI dari defleksi ke beban kritis tekuk P_cr.</p>
<h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 41 setiap kali komponen ramping menerima gaya tekan aksial signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Rumus Euler P_cr = pi^2*E*I / (K*L)^2 diturunkan langsung dari persamaan garis elastik Bab 1 Buku 40! Latihan: sebutkan besaran yang muncul di kedua buku (kunci: kekakuan lentur EI).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh cakupan Buku 40.</p>
<h4>Keterkaitan</h4><p>Membuka transisi resmi menuju Buku 41 (Tekuk Kolom dan Stabilitas).</p>
<p><strong>Sumber:</strong> Hibbeler (2017), 10th ed.; Gere & Goodno (2018), 9th ed.</p>
</details>
</details>
