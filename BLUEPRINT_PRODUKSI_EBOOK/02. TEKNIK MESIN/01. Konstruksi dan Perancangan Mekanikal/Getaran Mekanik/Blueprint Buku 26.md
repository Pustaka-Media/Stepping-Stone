<h1>Frekuensi yang Lahir Sendiri: Getaran Bebas Sistem Satu Derajat Kebebasan</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas idealisasi massa-pegas-peredam satu derajat kebebasan (1-DOF), kekakuan dan massa ekuivalen pengantar, penurunan persamaan gerak dari keseimbangan gaya dan metode energi, frekuensi alami tak teredam dan teredam, solusi homogen untuk kasus underdamped, critically damped, dan overdamped beserta pengaruh syarat awal, dekremen logaritmik dan disipasi energi getaran bebas, serta pengantar gesekan Coulomb. Buku ini TIDAK membahas getaran paksa harmonik dan transmisibilitas (Buku 27), karakteristik jenis redaman dan metode half-power bandwidth secara mendalam (Buku 28), sistem multi-derajat kebebasan (Buku 29-31), maupun sistem kontinu (Buku 32).</p>

<details>
<summary><h2>Bab 1: Idealisasi Sistem Satu Derajat Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemodelan komponen mesin menjadi massa diskret, pegas linear, dan peredam viskos untuk satu koordinat gerak.</p>
  <details>
  <summary><h3>A. Pemilihan Koordinat Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemilihan koordinat tunggal pada kompresor torak vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan satu koordinat generalisasi independen untuk memodelkan gerak kompresor torak vertikal.</p>
  <h4>Poin bahasan</h4><p>Identifikasi arah dominan gerak mesin, penyederhanaan kendala kinematik, dan penentuan koordinat x(t) atau θ(t) pada kompresor torak vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>x(t) = simpangan translasi (m), θ(t) = simpangan sudut (rad), DOF = jumlah koordinat independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: 1) Amati tumpuan dan pemandu gerak; 2) Eliminasi sumbu terkekang; 3) Tetapkan satu koordinat tunggal dari posisi setimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor kompresor torak vertikal bermassa m = 4,25 kg dipandu vertikal sehingga hanya bergerak sepanjang sumbu z. Dengan k = 1255 N/m, berat W = 41,68 N memberi δ_st = 33,21 mm. Latihan: sebutkan koordinat tunggal untuk pintu berengsel.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pemilihan koordinat tunggal 1-DOF; sistem dua koordinat bebas dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Buku 25 dan menyiapkan landasan bagi Bab 1 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koordinat rotasi dan translasi sebagai variabel terpisah padahal keduanya terhubung oleh kendala geometris.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Inersia Massa Translasi dan Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus inersia massa translasi dan rotasi pada roda gila poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa translasi m dan momen inersia massa J untuk komponen roda gila poros engkol.</p>
  <h4>Poin bahasan</h4><p>Perbedaan massa (kg) dengan momen inersia (kg·m²), penggunaan jari-jari girasi, dan reduksi massa kaku pada roda gila poros engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa (kg), r = jari-jari cakram (m), J = (1/2) m r² = momen inersia massa polar (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk silinder pejal: J = (1/2) m r². Untuk batang homogen terhadap ujung: J_O = (1/3) m L². Pastikan satuan massa dalam kg dan panjang dalam m.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila roda gila poros engkol bermassa m = 5,55 kg dan jari-jari r = 0,21 m memiliki momen inersia J = 0,5 × 5,55 × (0,21)² = 0,1224 kg·m². Latihan: hitung J jika jari-jari diperbesar 20% menjadi 0,252 m (target: 0,1762 kg·m²).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung inersia benda tegar ideal; deformasi fleksibel roda gila dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 Subbab A dan menyiapkan landasan bagi Bab 1 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan berat dalam Newton alih-alih massa dalam kilogram, atau memakai momen inersia luas (m⁴) sebagai inersia massa (kg·m²).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Kekakuan Pegas Linear dan Hukum Hooke</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan pegas linear dan hukum hooke pada pegas katup empat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dan memverifikasi konstanta kekakuan pegas linear k pada pegas katup empat langkah.</p>
  <h4>Poin bahasan</h4><p>Hukum Hooke F = k·δ, pembacaan kemiringan kurva gaya-defleksi, dan pemeriksaan batas proporsional pegas pegas katup empat langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>k = konstanta kekakuan (N/m), F = gaya aksial (N), δ = perpanjangan atau pemendekan elastis (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = ΔF / Δδ dari dua titik uji di daerah elastis linear; konversi defleksi dari mm ke meter (dibagi 1000) sebelum membagi gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian pegas katup empat langkah menunjukkan gaya F = 250 N menekan pegas sejauh δ = 133,333 mm (0,13333 m), menghasilkan k = 250 / 0,13333 = 1875 N/m. Latihan: hitung defleksi jika gaya dinaikkan ke 375 N.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pegas elastis linear; pegas tak-linear mengeras/melunak berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 Subbab B dan menyiapkan landasan bagi Bab 1 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membagi gaya dalam Newton langsung dengan defleksi dalam milimeter tanpa mengubahnya menjadi N/m.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 1.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>D. Peredam Viskos Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus peredam viskos ideal pada peredam oli meja uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan gaya redam viskos ideal yang berbanding lurus dengan kecepatan pada peredam oli meja uji.</p>
  <h4>Poin bahasan</h4><p>Karakteristik dashpot hidrolik, definisi koefisien redaman c, dan hubungan linear F_d = c·x' pada peredam oli meja uji.</p>
  <h4>Definisi &amp; notasi</h4><p>c = koefisien redaman viskos (N·s/m), x' = kecepatan relatif (m/s), F_d = gaya perlawanan fluida (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan c = F_d / |x'| dari kurva kalibrasi gaya-kecepatan peredam; arah gaya redam selalu berlawanan dengan vektor kecepatan sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder peredam oli meja uji dengan koefisien c = 29,89 N·s/m bergerak pada kecepatan sesaat v = 0,17 m/s, membangkitkan gaya redam F_d = 29,89 × 0,17 = 5,082 N. Latihan: tentukan c bila v = 0,25 m/s menghasilkan F_d = 45 N.</p>
  <h4>Batas Cakupan</h4><p>Membatasi model pada redaman viskos linear; mekanisme gesekan kering dan histeretik mendalam dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 Subbab C dan menyiapkan landasan bagi Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya redam sebanding dengan posisi x atau mengabaikan perubahan tanda gaya saat arah gerak berbalik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.7 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Diagram Benda Bebas Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Fokus diagram benda bebas dinamis pada pompa sentrifugal berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram benda bebas dinamis lengkap untuk komponen pompa sentrifugal berpegas.</p>
  <h4>Poin bahasan</h4><p>Pemisahan benda dari tumpuan, penggambaran gaya pemulih pegas, gaya redam, dan vektor percepatan positif pada pompa sentrifugal berpegas.</p>
  <h4>Definisi &amp; notasi</h4><p>x = koordinat positif ke kanan/bawah (m), F_s = -k·x (N), F_d = -c·x' (N), m·x'' = ΣF (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar sketsa benda terisolasi; 2) Asumsikan x > 0 dan x' > 0; 3) Arahkan gaya pegas k·x dan redam c·x' berlawanan arah x positif; 4) Terapkan ΣF = m·x''.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saat pompa sentrifugal berpegas (m = 9,45 kg, k = 2495 N/m, c = 41,77 N·s/m) berada di x = +12 mm dengan x' = +0,25 m/s, gaya total pemulih ΣF = -29,94 - 10,44 = -40,38 N, sehingga percepatan x'' = -4,27 m/s². Latihan: tentukan arah gaya redam saat x > 0 namun x' < 0.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kaidah tanda diagram benda bebas 1-DOF; gaya eksitasi luar F(t) dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 Subbab D dan menyiapkan landasan bagi Bab 1 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Memberi tanda positif pada gaya pegas +k·x di ruas kanan ΣF sehingga menghasilkan sistem tak stabil eksponensial.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.3 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>F. Linearisasi Sudut Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus linearisasi sudut kecil pada lengan ayun instrumen ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji batas keabsahan aproksimasi sudut kecil sin θ ≈ θ pada lengan ayun instrumen ukur.</p>
  <h4>Poin bahasan</h4><p>Deret Taylor sin θ = θ - θ³/6, konversi derajat ke radian, dan batas galat teknik 1% untuk lengan ayun lengan ayun instrumen ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>θ = sudut simpangan (rad), sin θ = fungsi sinus eksak, ε_rel = |θ - sin θ| / sin θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi sudut ke radian: θ_rad = θ_deg × π/180. Hitung galat relatif (θ_rad - sin θ_rad)/sin θ_rad; aproksimasi linear aman jika galat < 1% (θ ≤ 14°).</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan ayun lengan ayun instrumen ukur menyimpang θ = 8° = 0,1396 rad. Nilai eksak sin(8°) = 0,1392, sehingga galat aproksimasi sin θ ≈ θ hanya 0,326%. Latihan: cari sudut maksimum dalam derajat agar galat aproksimasi tidak melampaui 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa linearisasi geometri sudut kecil; analisis getaran tak-linear sudut besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 Subbab E dan menyiapkan landasan bagi Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sudut dalam derajat langsung ke persamaan θ'' + ω_n² θ = 0 tanpa mengonversinya ke radian.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Engineering Vibration, 4th ed., Pearson)</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kekakuan Ekuivalen Pegas dan Elemen Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas reduksi susunan pegas seri, paralel, dan elemen lentur atau aksial menjadi satu konstanta kekakuan k_eq.</p>
  <details>
  <summary><h3>A. Susunan Pegas Paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan pegas paralel pada empat isolator rangka kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan ekuivalen susunan pegas paralel pada empat isolator rangka kipas.</p>
  <h4>Poin bahasan</h4><p>Kesamaan defleksi seluruh pegas paralel, penjumlahan gaya beban terbagi, dan rumus k_eq = k_1 + k_2 pada empat isolator rangka kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>k_1, k_2 = konstanta pegas sejajar (N/m), δ = defleksi bersama (m), k_eq = Σ k_i (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua pegas mengalami simpangan δ yang sama saat massa bergeser, lalu jumlahkan langsung: k_eq = k_1 + k_2 (+ ... + k_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Empat isolator identik atau pasangan pegas paralel pada empat isolator rangka kipas dengan k_1 = 950 N/m dan k_2 = 1730 N/m menghasilkan k_eq = 2680 N/m. Gaya 380 N menekan sistem sebesar δ = 141,791 mm. Latihan: hitung δ bila dipasang 4 pegas identik masing-masing 1200 N/m secara paralel.</p>
  <h4>Batas Cakupan</h4><p>Membatasi analisis pada beban aksial sentris tanpa momen guling; kopel guling 2-DOF dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 1 dan menyiapkan landasan bagi Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus seper jumlah (1/k_1 + 1/k_2) untuk pegas yang sebenarnya terpasang sejajar memikul beban bersama.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Susunan Pegas Seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan pegas seri pada pegas koaksial aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan ekuivalen susunan pegas seri pada pegas koaksial aktuator.</p>
  <h4>Poin bahasan</h4><p>Kesamaan gaya aksial di sepanjang rantai pegas, penjumlahan defleksi, dan sifat k_eq lebih kecil dari pegas terlemah pada pegas koaksial aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>k_1, k_2 = konstanta pegas berurutan (N/m), F = gaya aksial bersama (N), 1/k_eq = 1/k_1 + 1/k_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebalikan total 1/k_eq = 1/k_1 + 1/k_2, lalu balikkan hasilnya: k_eq = (k_1·k_2)/(k_1 + k_2). Verifikasi bahwa k_eq < min(k_1, k_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pegas seri pada pegas koaksial aktuator dengan k_1 = 1190 N/m dan k_2 = 2010 N/m memiliki k_eq = (1190×2010)/(3200) = 747,47 N/m. Gaya 260 N memberi total defleksi δ = 347,841 mm. Latihan: tentukan defleksi masing-masing pegas k_1 dan k_2.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pegas koaksial tanpa tekuk (buckling); stabilitas tekuk pegas panjang dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 2 Subbab A dan menyiapkan landasan bagi Bab 2 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung k_1 + k_2 pada pegas yang tersambung berurutan dari ujung ke ujung.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>C. Susunan Campuran Seri-Paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan campuran seri-paralel pada dudukan ganda motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi kombinasi pegas paralel dan seri bertingkat menjadi satu k_eq pada dudukan ganda motor listrik.</p>
  <h4>Poin bahasan</h4><p>Identifikasi cabang paralel dan seri dari gambar skema, reduksi blok dalam ke luar, dan perhitungan k_eq total dudukan ganda motor listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>k_p = k_1 + k_2 (blok paralel, N/m), k_3 = pegas seri penghubung (N/m), k_eq = (k_p·k_3)/(k_p + k_3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gabungkan dulu dua pegas paralel menjadi k_p = k_1 + k_2; 2) Serikan k_p dengan pegas k_3 menggunakan 1/k_eq = 1/k_p + 1/k_3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan dudukan ganda motor listrik memiliki dua pegas paralel k_1 = 1430 N/m dan k_2 = 2290 N/m yang diserikan dengan pegas dasar k_3 = 2100 N/m. Diperoleh k_p = 3720 N/m dan k_eq = (3720×2100)/(5820) = 1342,27 N/m. Latihan: hitung ulang k_eq jika k_2 dan k_3 yang diparalelkan lalu diserikan dengan k_1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada reduksi jaringan pegas 1-DOF; jaringan dengan massa perantara di antara pegas adalah sistem 2-DOF (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 2 Subbab B dan menyiapkan landasan bagi Bab 2 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi cabang seri dan paralel secara terbalik tanpa menelusuri kesamaan gaya atau kesamaan simpangan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.4 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Kekakuan Lentur Balok Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan lentur balok kantilever pada balok sensor timbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan lentur ekuivalen balok elastis pada balok sensor timbangan.</p>
  <h4>Poin bahasan</h4><p>Rumus defleksi balok Euler-Bernoulli untuk kantilever dan tumpuan sederhana, serta sensitivitas kubik terhadap panjang bentang L pada balok sensor timbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>E = modulus Young (Pa), I = momen inersia luas penampang (m⁴), L = panjang bentang (m), k = 3EI/L³ (kantilever) atau 48EI/L³ (tumpuan sederhana).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kondisi tumpuan balok, hitung I = b·h³/12 (penampang persegi) dalam m⁴, lalu substitusi ke k = 3EI/L³ untuk beban di ujung kantilever.</p>
  <h4>Contoh &amp; latihan</h4><p>Balok kantilever balok sensor timbangan dengan kekakuan lentur EI = 580 N·m² dan panjang L = 0,55 m memiliki k = 3(580)/(0,55)³ = 10458,3 N/m. Latihan: hitung kekakuan balok yang sama bila dipasang sebagai tumpuan sederhana dengan beban di tengah (k = 48EI/L³).</p>
  <h4>Batas Cakupan</h4><p>Hanya menentukan kekakuan ekuivalen titik tunggal; distribusi tegangan lentur dan modus getar balok kontinu dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 2 Subbab C dan menyiapkan landasan bagi Bab 2 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan tiga panjang L atau menggunakan momen inersia massa alih-alih momen inersia luas penampang I (m⁴).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.5 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Kekakuan Aksial Batang dan Torsi Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan aksial batang dan torsi poros pada batang gantung hopper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan aksial k = EA/L dan kekakuan torsi k_t = GJ_p/L pada batang gantung hopper.</p>
  <h4>Poin bahasan</h4><p>Hubungan modulus Young E, modulus geser G, luas penampang A, momen inersia polar J_p, dan panjang L untuk elemen prismatik batang gantung hopper.</p>
  <h4>Definisi &amp; notasi</h4><p>E = modulus Young (Pa), A = luas penampang (m²), G = modulus geser (Pa), J_p = πd⁴/32 (m⁴), k = EA/L (N/m), k_t = GJ_p/L (N·m/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tarikan/tekanan aksial: k = E·A/L (konversi A dari mm² ke m² dengan ×10⁻⁶). Untuk puntiran poros pejal: hitung J_p = πd⁴/32 lalu k_t = G·J_p/L.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang gantung baja batang gantung hopper (E = 200 GPa, A = 180 mm², L = 1,6 m) memiliki kekakuan aksial k = (200×10⁹ × 180×10⁻⁶)/1,6 = 22,5×10⁶ N/m. Untuk poros baja berdiameter d = 24 mm (G = 79 GPa, L = 1,6 m), J_p = 3,257×10⁻⁸ m⁴ dan k_t = 1608,2 N·m/rad. Latihan: hitung k_t jika diameter d dinaikkan menjadi 30 mm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada elemen prismatik elastis linear tanpa konsentrasi tegangan; analisis kelelahan poros dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 2 Subbab D dan menyiapkan landasan bagi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara momen inersia lentur I = πd⁴/64 dan momen inersia polar J_p = πd⁴/32, atau lupa mengonversi mm² ke m².</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 1.3 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Gerak dari Keseimbangan Gaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penurunan persamaan diferensial gerak getaran bebas 1-DOF melalui Hukum Kedua Newton dan prinsip d'Alembert.</p>
  <details>
  <summary><h3>A. Sistem Massa-Pegas Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus sistem massa-pegas vertikal pada blok uji pegas heliks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak sistem massa-pegas vertikal tanpa memunculkan suku gravitasi pada blok uji pegas heliks.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan statik k·δ_st = m·g, pemilihan titik asal simpangan dinamik x dari posisi setimbang, dan eliminasi gaya berat pada blok uji pegas heliks.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_st = m·g/k = defleksi statik (m), x = simpangan dari setimbang statik (m), m·x'' + k·x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis keseimbangan statik m·g - k·δ_st = 0; 2) Tulis hukum Newton di posisi δ_st + x: m·x'' = m·g - k(δ_st + x); 3) Substitusi k·δ_st = m·g sehingga tersisa m·x'' + k·x = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok uji blok uji pegas heliks bermassa m = 19,05 kg digantung pada pegas k = 4775 N/m. Defleksi statik awalnya δ_st = 19,05×9,80665/4775 = 39,124 mm. Dari posisi setimbang ini, persamaan gerak vertikalnya adalah 19,05x'' + 4775x = 0 (tanpa suku mg). Latihan: verifikasi gaya pegas total saat x = +4 mm ke bawah.</p>
  <h4>Batas Cakupan</h4><p>Membahas gerak vertikal linear di sekitar posisi setimbang statik; pegas yang mengalami kendur total saat terangkat tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 2 dan menyiapkan landasan bagi Bab 3 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kembali gaya berat +mg ke dalam persamaan gerak setelah x diukur dari posisi setimbang statik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Sistem Horizontal Tanpa Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus sistem horizontal tanpa gesekan pada kereta bantalan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan gerak sistem massa-pegas horizontal ideal pada kereta bantalan udara.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya arah horizontal tanpa gesekan, reaksi normal seimbang dengan berat, dan solusi homogen m·x'' + k·x = 0 pada kereta bantalan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa luncur (kg), k = kekakuan pegas horizontal (N/m), x = perpindahan horizontal dari panjang bebas pegas (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena gaya berat dan gaya normal vertikal saling meniadakan (N = mg), hanya gaya pegas -k·x yang bekerja di sumbu gerak: m·x'' + k·x = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta kereta bantalan udara (m = 20,35 kg) terhubung pegas horizontal k = 5085 N/m di rel udara bebas gesekan. Persamaan geraknya 20,35x'' + 5085x = 0, memberi percepatan x'' = -249,88·x. Pada x = 15 mm, x'' = -3,75 m/s². Latihan: tentukan x'' saat x = -8 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan rel luncur; gesekan kering Coulomb dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 Subbab A dan menyiapkan landasan bagi Bab 3 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien x dengan massa m atau memberi tanda positif pada ruas gaya pemulih.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.1 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Prinsip d'Alembert dan Gaya Inersia</h3></summary>
  <p><strong>Catatan:</strong> Fokus prinsip d'alembert dan gaya inersia pada tuas engsel kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip d'Alembert dengan gaya inersia fiktif untuk menyusun ODE gerak tuas engsel kaku.</p>
  <h4>Poin bahasan</h4><p>Konsep gaya inersia -m·x'' (atau -J·θ''), penjumlahan aljabar gaya dinamik menjadi nol, dan aplikasi pada tuas engsel tuas engsel kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>F_inersia = -m·x'' (N), M_inersia = -J_O·θ'' (N·m), ΣM_O + M_inersia = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar diagram benda bebas, tambahkan vektor gaya/torsi inersia berlawanan arah percepatan positif, lalu samakan jumlah gaya atau momen terhadap engsel dengan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuas tuas engsel kaku dengan J_O = 0,18 kg·m² dan pegas torsi ekuivalen k_t = 360 N·m/rad memiliki torsi inersia -0,18·θ'' dan torsi pegas -360·θ. Prinsip d'Alembert memberi -0,18θ'' - 360θ = 0 atau θ'' + 2000θ = 0 (ω_n = 44,72 rad/s). Latihan: tuliskan persamaan momen bila ada peredam torsi c_t = 3,6 N·m·s/rad.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem 1-DOF dengan engsel tetap; mekanisme multi-benda terkopel dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 Subbab B dan menyiapkan landasan bagi Bab 3 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Salah menentukan arah momen inersia atau lupa menggunakan J_O terhadap titik engsel (bukan J_G pusat massa).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.1 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Sistem dengan Lengan Tuas Pengungkit</h3></summary>
  <p><strong>Catatan:</strong> Fokus sistem dengan lengan tuas pengungkit pada lengan rocker katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mentransformasi kekakuan dan gaya melalui rasio lengan tuas pada lengan rocker katup.</p>
  <h4>Poin bahasan</h4><p>Relasi kinematik simpangan x_p = (a/b)·x_m, kekekalan momen terhadap engsel, dan reduksi k_eq = k(a/b)² pada lengan rocker katup.</p>
  <h4>Definisi &amp; notasi</h4><p>a = jarak pegas ke engsel (m), b = jarak massa ke engsel (m), k_eq = k·(a/b)² (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hubungkan sudut θ ≈ x_m/b = x_p/a; 2) Hitung momen pegas terhadap engsel M_k = k·x_p·a = k(a²/b)x_m; 3) Bagi dengan b sehingga gaya ekuivalen di massa adalah k(a/b)² x_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan rocker lengan rocker katup memiliki pegas k = 5705 N/m pada jarak a = 0,12 m dari engsel dan massa m = 22,95 kg pada jarak b = 0,24 m. Kekakuan ekuivalen di titik massa adalah k_eq = 5705×(0,12/0,24)² = 1426,2 N/m. Latihan: hitung ω_n di titik massa (target: 7,88 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sudut ayun kecil (sin θ ≈ θ) dengan batang tuas diasumsikan kaku sempurna.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 Subbab C dan menyiapkan landasan bagi Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio linear (a/b) alih-alih rasio kuadrat (a/b)² saat memindahkan konstanta pegas ke titik massa.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Gerak Teredam Viskos</h3></summary>
  <p><strong>Catatan:</strong> Fokus persamaan gerak teredam viskos pada blok mesin peredam oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan gerak getaran bebas teredam viskos penuh pada blok mesin peredam oli.</p>
  <h4>Poin bahasan</h4><p>Integrasi gaya inersia, gaya redam viskos c·x', dan gaya pemulih k·x menjadi persamaan diferensial orde dua homogen blok mesin peredam oli.</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa (kg), c = koefisien redaman (N·s/m), k = kekakuan (N/m), m·x'' + c·x' + k·x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh gaya berlawanan gerak: m·x'' = -c·x' - k·x, lalu pindahkan ke satu sisi menjadi m·x'' + c·x' + k·x = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok mesin blok mesin peredam oli dengan m = 4,75 kg, c = 62,2 N·s/m, dan k = 6015 N/m memenuhi persamaan gerak 4,75x'' + 62,2x' + 6015x = 0. Pada saat x = 5 mm dan x' = 0,1 m/s, x'' = -(62,2×0,1 + 6015×0,005)/4,75 = -7,641 m/s². Latihan: tentukan x'' saat x = 0 dan x' = -0,2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya menurunkan persamaan gerak homogen; metode penyelesaian akar karakteristik dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 Subbab D dan menyiapkan landasan bagi Bab 3 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda negatif pada suku c·x' atau k·x ketika ketiga suku sudah berada di ruas kiri persamaan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>F. Bentuk Normal Parameter Universal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bentuk normal parameter universal pada isolator meja optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalisasi persamaan gerak 1-DOF ke bentuk standar universal menggunakan ω_n dan ζ untuk isolator meja optik.</p>
  <h4>Poin bahasan</h4><p>Pembagian persamaan gerak dengan massa m, substitusi c/m = 2ζω_n dan k/m = ω_n², serta ekstraksi langsung parameter sistem isolator meja optik.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_n = √(k/m) (rad/s), ζ = c/(2mω_n) (tak berdimensi), x'' + 2ζω_n·x' + ω_n²·x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi seluruh suku m·x'' + c·x' + k·x = 0 dengan m; samakan koefisien x dengan ω_n² dan koefisien x' dengan 2ζω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan gerak isolator meja optik terbaca 4x'' + 12x' + 1600x = 0. Dibagi 4 menghasilkan x'' + 3x' + 400x = 0, sehingga langsung terbaca ω_n = √400 = 20 rad/s dan 2ζ(20) = 3 atau ζ = 0,075. Latihan: ekstrak ω_n dan ζ dari 2,5x'' + 7,5x' + 900x = 0.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem linear dengan koefisien konstan m, c, k; koefisien berubah terhadap waktu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 Subbab E dan menyiapkan landasan bagi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi seluruh persamaan dengan massa m (koefisien x'') sebelum membaca ω_n² dan 2ζω_n.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.2 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metode Energi dan Persamaan Gerak Konservatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan kekekalan energi mekanik dan metode Rayleigh untuk memperoleh persamaan gerak dan frekuensi alami 1-DOF.</p>
  <details>
  <summary><h3>A. Energi Kinetik Translasi dan Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus energi kinetik translasi dan rotasi pada katrol bermassa dan tali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan energi kinetik translasi dan rotasi ke dalam satu koordinat pada katrol bermassa dan tali.</p>
  <h4>Poin bahasan</h4><p>Ekspresi T = (1/2)m x'² + (1/2)J θ'², eliminasi θ' lewat relasi tali tak mulur θ' = x'/R, dan massa efektif pada katrol bermassa dan tali.</p>
  <h4>Definisi &amp; notasi</h4><p>T = energi kinetik total (J), m = massa blok (kg), J = inersia katrol (kg·m²), R = jari-jari katrol (m), m_eff = m + J/R².</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan θ' = x'/R ke T = (1/2)m x'² + (1/2)J(x'/R)² = (1/2)(m + J/R²)x'² untuk memperoleh massa efektif m_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Katrol katrol bermassa dan tali (J = 0,045 kg·m², R = 0,15 m) terhubung massa m = 7,6 kg memberi inersia pantul J/R² = 0,045/0,0225 = 2,0 kg, sehingga m_eff = 9,6 kg. Pada kecepatan x' = 0,4 m/s, T = 0,5×9,6×0,16 = 0,768 J. Latihan: hitung m_eff bila R diperkecil menjadi 0,10 m.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tali tidak selip dan tidak mulur; elastisitas tali dibahas di sistem MDOF (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 3 dan menyiapkan landasan bagi Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan J langsung ke m tanpa membaginya dengan R² (dimensi menjadi tidak konsisten).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Energi Potensial Elastis dan Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus energi potensial elastis dan gravitasi pada kereta bidang miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan energi potensial elastis pegas dan potensial gravitasi pada bidang miring kereta bidang miring.</p>
  <h4>Poin bahasan</h4><p>Suku elastis (1/2)k(δ_st + x)² dan suku gravitasi -m·g·x·sin θ yang saling meniadakan pada titik setimbang kereta bidang miring.</p>
  <h4>Definisi &amp; notasi</h4><p>V = energi potensial total (J), θ = sudut kemiringan bidang (derajat), δ_st = (mg sin θ)/k (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan datum V = 0 di titik setimbang statik; karena k·δ_st = mg sin θ, energi potensial total tersederhanakan menjadi V = (1/2)k·x².</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta kereta bidang miring (m = 8,9 kg, k = 1730 N/m) di bidang miring 30° memiliki δ_st = (8,9×9,80665×sin 30°)/1730 = 25,225 mm. Pada simpangan x = 10 mm dari setimbang, V = 0,5×1730×(0,01)² = 0,0865 J. Latihan: hitung V saat x = 2·x_0.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan bidang miring; keberadaan gesekan kering dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 4 Subbab A dan menyiapkan landasan bagi Bab 4 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor sin θ saat menghitung komponen defleksi statik di bidang miring.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.3 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>C. Diferensiasi Kekekalan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus diferensiasi kekekalan energi pada mekanisme engkol kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak dari diferensiasi hukum kekekalan energi d(T + V)/dt = 0 pada mekanisme engkol kecil.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai turunan waktu d(x'²)/dt = 2x'x'' dan d(x²)/dt = 2x x', lalu penyederhanaan faktor kecepatan x' ≠ 0 pada mekanisme engkol kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>E = T + V = (1/2)m_eff x'² + (1/2)k_eq x² = konstan (J), dE/dt = x'(m_eff x'' + k_eq x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun E = T + V dalam satu koordinat x; 2) Turunkan terhadap t; 3) Faktorkan keluar x' ≠ 0 untuk memperoleh persamaan gerak m_eff x'' + k_eq x = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanisme mekanisme engkol kecil memiliki energi total E = 0,5(10,2)x'² + 0,5(2040)x² (J). Turunan terhadap waktu memberi x'(10,2x'' + 2040x) = 0, sehingga ODE geraknya 10,2x'' + 2040x = 0 dan ω_n = 14,14 rad/s. Latihan: turunkan ODE energi untuk sistem torsional J θ'²/2 + k_t θ²/2 = konstan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem konservatif skleronomik (kendala tak bergantung waktu).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 4 Subbab B dan menyiapkan landasan bagi Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menerapkan aturan rantai terhadap waktu saat menurunkan x'² dan x² terhadap t.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.4 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Metode Rayleigh Energi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus metode rayleigh energi maksimum pada batang engsel berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami ω_n secara langsung melalui metode energi maksimum Rayleigh pada batang engsel berpegas.</p>
  <h4>Poin bahasan</h4><p>Asumsi gerak harmonik x(t) = X sin(ω_n t), penyamaan T_max = V_max, dan ekstraksi ω_n² tanpa menurunkan ODE pada batang engsel berpegas.</p>
  <h4>Definisi &amp; notasi</h4><p>T_max = (1/2)m_eff (ω_n X)² (J), V_max = (1/2)k_eq X² (J), ω_n = √(k_eq / m_eff).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x = X pada V_max dan x' = ω_n X pada T_max; samakan T_max = V_max, coret X² dan 1/2 untuk mendapat ω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang engsel batang engsel berpegas dimodelkan dengan m_eff = 11,5 kg dan k_eq = 2350 N/m pada amplitudo uji X = 14 mm. V_max = 0,2303 J disamakan dengan T_max = 0,5×11,5×ω_n²×(0,014)² langsung menghasilkan ω_n = 14,3 rad/s. Latihan: tentukan v_max = ω_n X.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem konservatif tak teredam; metode Rayleigh untuk balok kontinu dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 4 Subbab C dan menyiapkan landasan bagi Bab 4 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai kecepatan dan simpangan pada saat yang sama padahal T_max terjadi saat x = 0 dan V_max terjadi saat x' = 0.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.5 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Batas Kekekalan Energi Saat Ada Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas kekekalan energi saat ada redaman pada osilator disipasi viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas keberlakuan metode kekekalan energi saat ada gaya redam pada osilator disipasi viskos.</p>
  <h4>Poin bahasan</h4><p>Mengapa d(T + V)/dt = -c·x'² < 0 pada sistem teredam dan kapan metode energi konservatif gagal pada osilator disipasi viskos.</p>
  <h4>Definisi &amp; notasi</h4><p>dE/dt = -c·x'² = laju disipasi energi mekanik (W = J/s), c = koefisien redaman (N·s/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keberadaan gaya non-konservatif sebelum memakai d(T+V)/dt = 0; bila c > 0, gunakan keseimbangan gaya Newton atau persamaan Lagrange dengan fungsi disipasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Osilator osilator disipasi viskos (c = 41,33 N·s/m) melintas titik nol pada kecepatan v = 0,231 m/s. Laju kehilangan energi sesaatnya adalah dE/dt = -41,33×(0,231)² = -2,1989 W, membuktikan E tidak konstan. Latihan: hitung dE/dt sesaat di puncak simpangan saat x' = 0.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada kriteria kegagalan dE/dt = 0; perhitungan disipasi per siklus penuh dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 4 Subbab D dan menyiapkan landasan bagi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan T_max = V_max pada sistem beredaman besar (ζ > 0,3) untuk menghitung frekuensi teredam ω_d.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.3 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Frekuensi Alami Tak Teredam, Periode, dan Defleksi Statik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan ω_n, f_n, T_n, hubungan defleksi statik, serta sensitivitas terhadap perubahan massa dan kekakuan.</p>
  <details>
  <summary><h3>A. Frekuensi Alami Lingkaran ω_n</h3></summary>
  <p><strong>Catatan:</strong> Fokus frekuensi alami lingkaran ω_n pada generator diesel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami lingkaran ω_n dari massa dan kekakuan pada generator diesel kecil.</p>
  <h4>Poin bahasan</h4><p>Makna fisik ω_n = √(k/m), independensi terhadap amplitudo awal pada sistem linear, dan satuan rad/s pada generator diesel kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_n = √(k/m) (rad/s), k = kekakuan total (N/m), m = massa total (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan k dalam N/m dan m dalam kg, hitung rasio k/m, lalu ambil akar kuadratnya untuk memperoleh ω_n dalam rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan generator diesel kecil memiliki massa m = 14,35 kg dan kekakuan k = 3025 N/m, sehingga ω_n = √(3025/14,35) = 14,52 rad/s. Menggandakan amplitudo awal tidak mengubah ω_n. Latihan: hitung k yang dibutuhkan agar ω_n = 40 rad/s untuk massa yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem 1-DOF linear tak teredam; pergeseran akibat redaman dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 4 dan menyiapkan landasan bagi Bab 5 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi alami sistem linear bergantung pada seberapa keras sistem dipukul atau ditarik di awal.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Konversi ω_n, f_n (Hz), dan Periode T_n</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi ω_n, f_n (hz), dan periode t_n pada pengayak getar pegas baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara frekuensi sudut ω_n (rad/s), frekuensi siklus f_n (Hz), dan periode T_n (s) pada pengayak getar pegas baja.</p>
  <h4>Poin bahasan</h4><p>Faktor 2π radian per siklus, konversi ke putaran per menit (RPM = 60·f_n), dan pembacaan periode T_n pada pengayak getar pegas baja.</p>
  <h4>Definisi &amp; notasi</h4><p>f_n = ω_n/(2π) (Hz = siklus/s), T_n = 1/f_n = 2π/ω_n (s), N_rpm = 60·f_n (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi ω_n dengan 2π (≈ 6,2832) untuk mendapat Hz; ambil kebalikan 1/f_n untuk mendapat periode T_n dalam detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengayak pengayak getar pegas baja berfrekuensi alami ω_n = 14,6 rad/s setara dengan f_n = 14,6/(2π) = 2,32 Hz (atau 139 rpm) dan periode T_n = 0,4304 s. Latihan: konversi frekuensi operasi 1800 rpm ke rad/s dan bandingkan dengan f_n ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya konversi besaran frekuensi bebas; perbandingan rasio frekuensi eksitasi r = ω/ω_n dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 Subbab A dan menyiapkan landasan bagi Bab 5 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai f_n (Hz) langsung ke argumen fungsi sin(ω_n t) tanpa mengalikannya dengan 2π.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 2.3 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Alami dari Defleksi Statik</h3></summary>
  <p><strong>Catatan:</strong> Fokus frekuensi alami dari defleksi statik pada pompa air bantalan karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan frekuensi alami sistem vertikal langsung dari defleksi statik δ_st pada pompa air bantalan karet.</p>
  <h4>Poin bahasan</h4><p>Substitusi k/m = g/δ_st ke dalam √(k/m), rumus cepat f_n ≈ 15,76/√(δ_st_mm), dan syarat pegas linear pada pompa air bantalan karet.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_st = defleksi statik akibat berat sendiri (m atau mm), g = 9,80665 m/s², ω_n = √(g/δ_st).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur lendutan statik δ_st dalam meter lalu hitung ω_n = √(9,80665/δ_st), atau masukkan δ_st dalam mm ke f_n ≈ 15,76/√(δ_st_mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa pompa air bantalan karet menekan bantalan pegasnya sebesar δ_st = 45,603 mm saat diam. Tanpa menimbang massa maupun mengukur k, f_n ≈ 15,76 / √45,603 = 2,33 Hz (ω_n = 14,66 rad/s). Latihan: berapa δ_st maksimum agar f_n paling sedikit 10 Hz?</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk pegas linear vertikal di bawah beban gravitasi penuh tanpa prategang awal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 Subbab B dan menyiapkan landasan bagi Bab 5 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan δ_st dalam satuan milimeter ke rumus ω_n = √(9,81/δ_st) sehingga hasilnya meleset faktor √1000 ≈ 31,6 kali.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Perubahan Massa</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas perubahan massa pada tangki fluida bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pergeseran frekuensi alami akibat perubahan massa beban pada tangki fluida bertingkat.</p>
  <h4>Poin bahasan</h4><p>Hubungan berbanding terbalik akar kuadrat ω_n2/ω_n1 = √(m_1/m_2) saat kekakuan k tetap konstan pada tangki fluida bertingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>m_1, m_2 = massa awal dan massa baru (kg), f_n1, f_n2 = frekuensi alami awal dan baru (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio f_n2 = f_n1 × √(m_1 / m_2); penambahan massa selalu menurunkan frekuensi alami bila kekakuan tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki tangki fluida bertingkat bermassa kosong m_1 = 18,25 kg berfrekuensi f_n1 = 2,34 Hz. Ketika diisi fluida hingga m_2 = 1,44·m_1 = 26,28 kg, frekuensi turun menjadi f_n2 = 2,34 / √1,44 = 1,95 Hz (turun 16,7%). Latihan: hitung massa total m_3 agar f_n turun menjadi separuh f_n1.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fluida bergerak kaku bersama tangki tanpa efek sloshing (dinamika fluida dibahas terpisah).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 Subbab C dan menyiapkan landasan bagi Bab 5 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan massa 44% akan menurunkan frekuensi alami sebesar 44% secara linear, bukan menurut akar kuadrat.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Perubahan Kekakuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas perubahan kekakuan pada rangka kipas berpengaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pergeseran frekuensi alami akibat modifikasi kekakuan struktur pada rangka kipas berpengaku.</p>
  <h4>Poin bahasan</h4><p>Hubungan sebanding akar kuadrat ω_n2/ω_n1 = √(k_2/k_1) saat massa m konstan setelah pemasangan pengaku pada rangka kipas berpengaku.</p>
  <h4>Definisi &amp; notasi</h4><p>k_1, k_2 = kekakuan awal dan kekakuan baru (N/m), f_n1, f_n2 = frekuensi alami awal dan baru (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio f_n2 = f_n1 × √(k_2 / k_1); untuk menggandakan frekuensi alami tanpa mengubah massa, kekakuan harus dinaikkan empat kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka rangka kipas berpengaku awalnya memiliki k_1 = 4265 N/m dan f_n1 = 2,35 Hz. Pemasangan pelat pengaku menaikkan kekakuan 44% menjadi k_2 = 6141,6 N/m (massa tetap), sehingga f_n2 = 2,35 × √1,44 = 2,82 Hz (naik 20%). Latihan: berapa kali kekakuan harus dinaikkan agar f_n naik 50%?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penambahan pengaku tidak menambah massa secara signifikan; bila massa bertambah, gunakan √((k_2/k_1)·(m_1/m_2)).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 Subbab D dan menyiapkan landasan bagi Bab 5 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan menaikkan kekakuan dua kali lipat akan menggandakan frekuensi alami (kenyataannya hanya naik √2 ≈ 1,414 kali).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.1 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>F. Estimasi Kekakuan dari Uji Periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus estimasi kekakuan dari uji periode pada pegas suspensi bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi kekakuan pegas lapangan dari pencatatan waktu multi-siklus dan massa pada pegas suspensi bengkel.</p>
  <h4>Poin bahasan</h4><p>Pengukuran waktu 10 siklus ayun bebas dengan stopwatch untuk menekan galat reaksi manusia, lalu konversi ke k pada pegas suspensi bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>t_N = waktu N siklus penuh (s), T_n = t_N / N (s), k = 4π² m / T_n² (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat waktu t_10 untuk 10 ayunan penuh, hitung periode T_n = t_10 / 10, lalu hitung k = 4π² m / T_n².</p>
  <h4>Contoh &amp; latihan</h4><p>Uji ketuk pada pegas suspensi bengkel (m = 20,85 kg) mencatat 10 siklus penuh dalam t_10 = 4,242 s, sehingga T_n = 0,4242 s dan kekakuan terestimasi k = 4π²(20,85)/(0,4242)² = 4575 N/m. Latihan: hitung ulang k jika T_n terukur lebih panjang 5%.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat untuk redaman kecil (ζ < 0,1) di mana T_d ≈ T_n.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 Subbab E dan menyiapkan landasan bagi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi t_10 dengan 9 bukannya 10 (kesalahan pagar/fencepost antara jumlah puncak dan jumlah selang siklus).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Syarat Awal Posisi dan Kecepatan pada Gerak Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi umum gerak harmonik sederhana tak teredam dan penentuan amplitudo dari posisi awal x_0 serta kecepatan awal v_0.</p>
  <details>
  <summary><h3>A. Solusi Umum Kosinus dan Sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus solusi umum kosinus dan sinus pada meja uji dilepas bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konstanta A dan B pada solusi umum x(t) = A cos(ω_n t) + B sin(ω_n t) untuk meja uji dilepas bebas.</p>
  <h4>Poin bahasan</h4><p>Evaluasi x(0) = x_0 dan x'(0) = v_0 pada solusi harmonik serta makna fisik masing-masing konstanta pada meja uji dilepas bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>A = x_0 (m), B = v_0/ω_n (m), x(t) = x_0 cos(ω_n t) + (v_0/ω_n) sin(ω_n t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi t = 0 ke x(t) memberi A = x_0; turunkan x'(t) = -A ω_n sin(ω_n t) + B ω_n cos(ω_n t) dan evaluasi di t = 0 untuk mendapat B = v_0/ω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji meja uji dilepas bebas (ω_n = 14,85 rad/s) dilepas dari x_0 = 14 mm dengan v_0 = 0,43 m/s. Didapat A = 14 mm, B = 28,955 mm, dan amplitudo puncak X = 32,162 mm. Latihan: hitung x(t) pada t = 0,0529 s.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk getaran bebas tak teredam; solusi umum sistem teredam dibahas di Bab 13, 15, dan 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 5 dan menyiapkan landasan bagi Bab 6 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi v_0 dengan ω_n sehingga dimensi suku B menjadi m/s alih-alih meter.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Pelepasan Murni dari Keadaan Diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pelepasan murni dari keadaan diam pada lengan pegas ditarik statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis osilasi kosinus murni akibat pelepasan dari keadaan diam (v_0 = 0) pada lengan pegas ditarik statik.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan solusi menjadi x(t) = x_0 cos(ω_n t), kecepatan nol di kedua ekstremum, dan kelajuan maksimum di x = 0 pada lengan pegas ditarik statik.</p>
  <h4>Definisi &amp; notasi</h4><p>x_0 ≠ 0 (m), v_0 = 0 m/s, x(t) = x_0 cos(ω_n t), X = |x_0|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan B = 0 karena v_0 = 0; gunakan langsung x(t) = x_0 cos(ω_n t) dengan amplitudo puncak tepat sama dengan simpangan awal |x_0|.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan lengan pegas ditarik statik (ω_n = 14,88 rad/s) ditarik sejauh x_0 = 16 mm lalu dilepas dari keadaan diam (v_0 = 0). Maka B = 0, X = 16 mm, dan pada t = T_n/3 = 0,1407 s posisinya x = 16 cos(2π/3) = -8 mm. Latihan: kapan sistem pertama kali melewati x = 0?</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pelepasan kuasi-statik tanpa dorongan awal (v_0 = 0).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 6 Subbab A dan menyiapkan landasan bagi Bab 6 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan suku sinus padahal kecepatan awal pelepasan bernilai nol.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Tumbukan Impulsif di Titik Setimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus tumbukan impulsif di titik setimbang pada blok dipukul palu uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis osilasi sinus murni akibat tumbukan impulsif di titik setimbang (x_0 = 0) pada blok dipukul palu uji.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan solusi menjadi x(t) = (v_0/ω_n) sin(ω_n t), tercapainya puncak pertama pada t = T_n/4 pada blok dipukul palu uji.</p>
  <h4>Definisi &amp; notasi</h4><p>x_0 = 0 m, v_0 ≠ 0 (m/s), x(t) = (v_0/ω_n) sin(ω_n t), X = |v_0|/ω_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan A = 0 karena x_0 = 0; amplitudo maksimum dicapai seperempat periode setelah tumbukan dengan besar X = |v_0|/ω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok blok dipukul palu uji (ω_n = 31,79 rad/s) berada di posisi setimbang x_0 = 0 lalu dipukul palu hingga berkecepatan awal v_0 = 0,15 m/s. Maka A = 0 dan amplitudo puncaknya X = 0,15/31,79 = 4,718 mm pada t = T_n/4 = 0,0494 s. Latihan: hitung kecepatan x'(t) pada t = T_n/2.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan durasi tumbukan jauh lebih singkat daripada periode alami T_n.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 6 Subbab B dan menyiapkan landasan bagi Bab 6 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan v_0 langsung dengan kecepatan di posisi tak nol tanpa mengecek x_0 = 0.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Simpangan dan Kecepatan Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus gabungan simpangan dan kecepatan awal pada katup pegas terpental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo puncak gabungan saat x_0 dan v_0 keduanya tidak nol pada katup pegas terpental.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan vektor ortogonal komponen kosinus dan sinus serta pembuktian X > max(|x_0|, |v_0/ω_n|) pada katup pegas terpental.</p>
  <h4>Definisi &amp; notasi</h4><p>x_0 ≠ 0 (m), v_0 ≠ 0 (m/s), X = √(x_0² + (v_0/ω_n)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung komponen B = v_0/ω_n dalam satuan meter yang sama dengan x_0, lalu gunakan Pythagoras X = √(x_0² + B²).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup katup pegas terpental (ω_n = 29,38 rad/s) menutup dengan x_0 = 20 mm dan v_0 = 0,22 m/s (B = 7,488 mm). Amplitudo gabungan X = √(20² + 7,488²) = 21,356 mm. Latihan: hitung persentase kenaikan X dibanding |x_0| saja.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem linear tak teredam; pada sistem teredam puncak tidak selalu tepat sebesar rumus ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 6 Subbab C dan menyiapkan landasan bagi Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan x_0 + v_0/ω_n secara aljabar biasa tanpa kuadrat akar (mengabaikan beda fasa 90°).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.1 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan dan Percepatan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus kecepatan dan percepatan maksimum pada akselerometer kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan maksimum dan percepatan maksimum dari amplitudo getaran bebas akselerometer kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Hubungan v_max = ω_n·X di titik nol dan a_max = ω_n²·X di titik balik pada akselerometer kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>v_max = ω_n·X (m/s), a_max = ω_n²·X (m/s²), a_g = a_max / 9,80665 (g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah X diperoleh dalam meter, kalikan dengan ω_n untuk v_max dan kalikan dengan ω_n² untuk a_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Akselerometer akselerometer kalibrasi (ω_n = 27,62 rad/s) berosilasi dengan amplitudo X = 12,092 mm (0,01209 m). Kecepatan puncaknya v_max = 0,334 m/s dan percepatan puncaknya a_max = 9,23 m/s² (0,941 g). Latihan: hitung amplitudo maksimum agar a_max ≤ 2 g.</p>
  <h4>Batas Cakupan</h4><p>Membatasi konversi puncak harmonik pada getaran bebas 1-DOF; spektrum getaran acak tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 6 Subbab D dan menyiapkan landasan bagi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi f_n (Hz) alih-alih ω_n (rad/s) dalam v_max = ω_n·X.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Representasi Fasa, Amplitudo Puncak, dan Fasor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi solusi trigonometri ke bentuk amplitudo-fasa tunggal serta diagram vektor putar (fasor).</p>
  <details>
  <summary><h3>A. Bentuk Amplitudo-Fasa Kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bentuk amplitudo-fasa kosinus pada ayunan isolator motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah solusi A cos(ω_n t) + B sin(ω_n t) menjadi bentuk tunggal X cos(ω_n t - φ) pada ayunan isolator motor.</p>
  <h4>Poin bahasan</h4><p>Identitas trigonometri cos(α - β) = cos α cos β + sin α sin β, penentuan X dan sudut fasa tertinggal φ pada ayunan isolator motor.</p>
  <h4>Definisi &amp; notasi</h4><p>X = √(A² + B²) (m), φ = atan2(B, A) (rad), x(t) = X cos(ω_n t - φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan A = X cos φ dan B = X sin φ; hitung X = √(A² + B²) dan φ dalam radian sebelum mengevaluasi cos(ω_n t - φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Isolator ayunan isolator motor (ω_n = 26,04 rad/s) memiliki A = x_0 = 8 mm dan B = v_0/ω_n = 13,823 mm. Bentuk tunggalnya: x(t) = 15,971 cos(26,04t - 1,0462) mm (φ = 59,94°). Latihan: verifikasi bahwa x(0) kembali ke 8 mm.</p>
  <h4>Batas Cakupan</h4><p>Membahas representasi fasa getaran bebas; sudut fasa respon terhadap gaya luar dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 6 dan menyiapkan landasan bagi Bab 7 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda +φ di dalam cos(ω_n t + φ) padahal identitas cos(α - β) memerlukan tanda minus.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Kuadran Sudut Fasa atan2</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi kuadran sudut fasa atan2 pada sinyal sensor perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kuadran sudut fasa φ secara tepat menggunakan atan2(B, A) pada sinyal sensor perpindahan.</p>
  <h4>Poin bahasan</h4><p>Kegagalan fungsi atan(B/A) di kuadran II dan III saat x_0 < 0, serta pemeriksaan tanda cos φ dan sin φ pada sinyal sensor perpindahan.</p>
  <h4>Definisi &amp; notasi</h4><p>A = X cos φ, B = X sin φ, atan2(B, A) ∈ (-π, π].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda A (sumbu cos) dan B (sumbu sin) secara terpisah; jika A < 0 dan B < 0 (kuadran III), tambahkan atau kurangkan 180° dari hasil atan(B/A).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor sinyal sensor perpindahan merekam syarat awal kuadran III: x_0 = -10 mm dan v_0 = -0,43 m/s (B = -35,741 mm). Fungsi atan(B/A) keliru memberi +74,37°, sedangkan atan2(B, A) memberi nilai benar -105,63°. Latihan: tentukan φ untuk x_0 = -8 mm dan v_0/ω_n = +6 mm (kuadran II).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan kuadran fasa sinyal waktu harmonik 1-DOF.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 7 Subbab A dan menyiapkan landasan bagi Bab 7 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kalkulator tan⁻¹(B/A) tanpa memeriksa kuadran tanda x_0 dan v_0.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Konversi Bentuk Sinus dan Kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi bentuk sinus dan kosinus pada plot fase dua instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara bentuk kosinus X cos(ω_n t - φ) dan bentuk sinus X sin(ω_n t + ψ) pada plot fase dua instrumen.</p>
  <h4>Poin bahasan</h4><p>Identitas cos α = sin(α + π/2), hubungan ψ = π/2 - φ, dan penyamaan konvensi antar buku teks pada plot fase dua instrumen.</p>
  <h4>Definisi &amp; notasi</h4><p>φ = fasa bentuk kosinus (rad), ψ = π/2 - φ = fasa bentuk sinus (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengubah X cos(ω_n t - φ) ke bentuk sinus, hitung ψ = π/2 - φ (atau 90° - φ) sehingga x(t) = X sin(ω_n t + ψ).</p>
  <h4>Contoh &amp; latihan</h4><p>Plot plot fase dua instrumen ditulis dalam bentuk kosinus dengan φ = 73,38°. Dalam konvensi sinus x(t) = X sin(ω_n t + ψ), sudut fasanya adalah ψ = 90° - 73,38° = 16,62° (0,2901 rad). Latihan: verifikasi x(0) = X sin ψ untuk X = 41,953 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya konversi matematis representasi sinus-kosinus pada satu frekuensi tunggal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 7 Subbab B dan menyiapkan landasan bagi Bab 7 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan rumus fasa antar buku teks berarti solusi fisiknya berbeda.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 1.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>D. Diagram Fasor Kinematika Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Fokus diagram fasor kinematika harmonik pada gerak mesin pengayak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan hubungan fasa posisi, kecepatan, dan percepatan dengan diagram fasor pada gerak mesin pengayak.</p>
  <h4>Poin bahasan</h4><p>Rotasi vektor berlawanan jarum jam pada kecepatan ω_n, kecepatan mendahului posisi 90°, dan percepatan berlawanan 180° terhadap posisi pada gerak mesin pengayak.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor posisi = X∠(-φ), fasor kecepatan = ω_n X∠(90°-φ), fasor percepatan = ω_n² X∠(180°-φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar vektor X pada sudut awal, putar +90° (π/2 rad) untuk vektor kecepatan (panjang ω_n X), lalu putar +90° lagi untuk percepatan (panjang ω_n² X).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin gerak mesin pengayak berosilasi pada ω_n = 12,76 rad/s dan X = 18,283 mm. Panjang fasor kecepatan adalah 0,233 m/s pada arah +90° mendahului posisi, dan fasor percepatan 2,98 m/s² pada arah 180° berlawanan posisi. Latihan: proyeksikan ketiga fasor ke sumbu nyata saat ω_n t - φ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fasor gerak harmonik bebas; penjumlahan fasor gaya eksitasi dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 7 Subbab C dan menyiapkan landasan bagi Bab 7 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memutar fasor kecepatan tertinggal 90° di belakang posisi (seharusnya mendahului +90° dalam konvensi e^(+iωt)).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Representasi Eksponensial Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus representasi eksponensial kompleks pada formulasi Euler osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan representasi eksponensial kompleks x(t) = Re{C e^(iω_n t)} untuk osilasi formulasi Euler osilasi.</p>
  <h4>Poin bahasan</h4><p>Identitas Euler e^(iθ) = cos θ + i sin θ, amplitudo kompleks C = X e^(-iφ), dan kemudahan diferensiasi pada formulasi Euler osilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>i = √(-1), C = A - iB = X e^(-iφ) (m), x(t) = Re{C e^(iω_n t)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis x(t) = Re{C e^(iω_n t)}, turunkan langsung dx/dt = Re{i ω_n C e^(iω_n t)} dan d²x/dt² = Re{-ω_n² C e^(iω_n t)}, lalu ambil bagian real di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk formulasi Euler osilasi (A = 16 mm, B = 16,905 mm), amplitudo kompleksnya C = 16 - i·16,905 mm dengan modulus |C| = 23,276 mm. Turunan keduanya langsung menghasilkan -ω_n² x(t). Latihan: kalikan C dengan i·ω_n dan ambil bagian realnya di t = 0 untuk memverifikasi x'(0) = 0,22 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai alat aljabar linear; pada perkalian tak-linear dua fungsi waktu, bagian real harus diambil lebih dulu.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 7 Subbab D dan menyiapkan landasan bagi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil bagian real sebelum mengalikan bilangan kompleks atau menulis C = A + iB (tanda imajiner terbalik).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Getaran Bebas Torsional Satu Cakram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan getaran bebas puntir satu derajat kebebasan untuk cakram kaku pada poros elastis.</p>
  <details>
  <summary><h3>A. Persamaan Gerak Puntir J·θ'' + k_t·θ = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus persamaan gerak puntir j·θ'' + k_t·θ = 0 pada roda gila ujung poros jepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak puntir J·θ'' + k_t·θ = 0 dan frekuensi alami torsional roda gila ujung poros jepit.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton rotasi ΣT = J·θ'', torsi pemulih poros k_t·θ, dan rumus ω_n = √(k_t/J) pada roda gila ujung poros jepit.</p>
  <h4>Definisi &amp; notasi</h4><p>J = momen inersia massa cakram (kg·m²), k_t = kekakuan puntir poros (N·m/rad), θ = sudut puntir (rad), ω_n = √(k_t/J) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung J = (1/2) m r² cakram, tentukan k_t poros, susun J·θ'' + k_t·θ = 0, lalu hitung ω_n = √(k_t/J).</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila roda gila ujung poros jepit (J = 0,17 kg·m²) pada poros berkekakuan k_t = 680 N·m/rad memiliki frekuensi alami torsional ω_n = √(680/0,17) = 63,25 rad/s (f_n = 10,07 Hz). Latihan: hitung kecepatan sudut maksimum jika θ_0 = 0,04 rad dan θ'_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Membatasi analisis pada satu cakram dengan poros tak bermassa; sistem dua/multi-cakram dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 7 dan menyiapkan landasan bagi Bab 8 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa m (kg) alih-alih momen inersia massa J (kg·m²) di penyebut √(k_t/J).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.3 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Kekakuan Torsional Poros Pejal dan Berongga</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan torsional poros pejal dan berongga pada poros pompa baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekakuan torsional k_t poros silinder pejal dan poros berongga pada poros pompa baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Rumus momen inersia polar J_p = πd⁴/32 (pejal) dan π(D⁴ - d⁴)/32 (berongga), serta k_t = G·J_p/L untuk poros pompa baja tahan karat.</p>
  <h4>Definisi &amp; notasi</h4><p>G = modulus geser bahan (Pa), D, d = diameter luar dan dalam (m), J_p = momen inersia luas polar (m⁴), k_t = G·J_p/L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi semua diameter ke meter; hitung J_p dengan pangkat empat, lalu kalikan dengan G/L untuk memperoleh k_t dalam N·m/rad.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa berongga baja poros pompa baja tahan karat (G = 79,3 GPa, D = 40 mm, d = 24 mm, L = 0,85 m) memiliki J_p = π(0,04⁴ - 0,024⁴)/32 = 2,1876×10⁻⁷ m⁴ dan k_t = 20408,6 N·m/rad. Latihan: bandingkan nilai k_t ini dengan poros pejal berdiameter luar 40 mm yang sama.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada poros penampang lingkaran elastis; penampang non-lingkaran memerlukan teori torsi Saint-Venant.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 8 Subbab A dan menyiapkan landasan bagi Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memangkatkan dua diameter (D² - d²) alih-alih pangkat empat (D⁴ - d⁴) saat menghitung J_p.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.3 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Poros Torsional Bertingkat Seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus poros torsional bertingkat seri pada poros turbin dua diameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi poros torsional bertingkat (stepped shaft) secara seri pada poros turbin dua diameter.</p>
  <h4>Poin bahasan</h4><p>Kesamaan torsi di sepanjang poros tanpa cakram perantara, penjumlahan sudut puntir θ = θ_1 + θ_2, dan 1/k_t,eq = Σ(1/k_ti) pada poros turbin dua diameter.</p>
  <h4>Definisi &amp; notasi</h4><p>k_t1, k_t2 = kekakuan puntir tiap segmen diameter (N·m/rad), 1/k_t,eq = L_1/(G_1 J_p1) + L_2/(G_2 J_p2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kekakuan tiap segmen k_ti = G_i J_pi / L_i secara terpisah, kemudian gabungkan secara seri dengan aturan kebalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros poros turbin dua diameter terdiri dari segmen tebal k_t1 = 1200 N·m/rad dan segmen ramping k_t2 = 600 N·m/rad tersambung seri. Kekakuan ekuivalennya k_t,eq = (1200×600)/(1200+600) = 400 N·m/rad. Dengan J = 0,08 kg·m², ω_n = 70,71 rad/s. Latihan: hitung fraksi sudut puntir yang ditanggung segmen ramping.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek konsentrasi tegangan pada bahu perubahan diameter.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 8 Subbab B dan menyiapkan landasan bagi Bab 8 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kekakuan kedua segmen secara paralel padahal keduanya menyalurkan torsi yang sama secara berurutan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.4 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Momen Inersia Cakram dan Kopling</h3></summary>
  <p><strong>Catatan:</strong> Fokus gabungan momen inersia cakram dan kopling pada rakitan rem dan kopling flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan momen inersia cakram tambahan atau kopling pada sumbu putar yang sama di rakitan rem dan kopling flens.</p>
  <h4>Poin bahasan</h4><p>Aditifitas momen inersia massa komponen koaksial J_tot = J_cakram + J_kopling serta dampaknya terhadap penurunan ω_n pada rakitan rem dan kopling flens.</p>
  <h4>Definisi &amp; notasi</h4><p>J_1, J_2 = momen inersia komponen sesumbu (kg·m²), J_tot = J_1 + J_2 (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua komponen berputar dengan sudut θ yang identik pada sumbu yang sama, lalu jumlahkan nilai J masing-masing sebelum menghitung √(k_t/J_tot).</p>
  <h4>Contoh &amp; latihan</h4><p>Rakitan rakitan rem dan kopling flens menggabungkan cakram rem J_1 = 0,11 kg·m² dan kopling flens J_2 = 0,035 kg·m² pada poros k_t = 1010 N·m/rad. Total J_tot = 0,145 kg·m² menurunkan frekuensi alami menjadi ω_n = √(1010/0,145) = 83,46 rad/s. Latihan: hitung persentase penurunan ω_n akibat kopling.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk komponen sesumbu; poros berpasangan roda gigi dengan rasio putar berbeda dibahas di sistem reduksi roda gigi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 8 Subbab C dan menyiapkan landasan bagi Bab 8 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan J_1 dan J_2 secara paralel (1/J) alih-alih penjumlahan langsung.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.3 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Respon Sudut Puntir dan Tegangan Geser Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus respon sudut puntir dan tegangan geser puncak pada poros uji kelelahan puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung respon sudut puntir θ(t) dan tegangan geser maksimum pada poros poros uji kelelahan puntir.</p>
  <h4>Poin bahasan</h4><p>Penentuan θ_max dari syarat awal (θ_0, θ'_0), perhitungan torsi puncak T_max = k_t·θ_max, dan tegangan geser τ_max = T_max·r/J_p pada poros uji kelelahan puntir.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_max = amplitudo sudut puntir (rad), T_max = torsi maksimum (N·m), τ_max = tegangan geser puntir puncak (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung θ_max = √(θ_0² + (θ'_0/ω_n)²), kalikan dengan k_t untuk mendapat T_max, lalu substitusi ke τ_max = T_max·(D/2)/J_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros uji poros uji kelelahan puntir (D = 32 mm, J_p = 10,294×10⁻⁸ m⁴, k_t = 460 N·m/rad) dilepas dari θ_0 = 0,035 rad (θ'_0 = 0). Torsi puncak T_max = 16,1 N·m menghasilkan tegangan geser τ_max = 2,5 MPa. Latihan: tentukan θ_0 maksimum jika batas izin τ_izin = 45 MPa.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan osilasi bebas dengan batas tegangan statik sesaat; analisis kelelahan siklik penuh dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 8 Subbab D dan menyiapkan landasan bagi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan θ_0 dalam satuan derajat ke rumus T_max = k_t·θ_max yang menuntut radian.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.4 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Bandul Matematis, Bandul Fisis, dan Sistem Menggelinding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan model 1-DOF pada sistem ayunan gravitasi dan benda kaku yang menggelinding tanpa slip.</p>
  <details>
  <summary><h3>A. Bandul Matematis Sudut Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus bandul matematis sudut kecil pada bandul uji panjang tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan frekuensi alami sudut kecil bandul matematis sederhana pada bandul uji panjang tetap.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan momen terhadap titik gantung m l² θ'' + m g l θ = 0, penghilangan massa m, dan ω_n = √(g/l) pada bandul uji panjang tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>l = panjang tali bandul (m), g = 9,80665 m/s², θ = sudut ayun (rad), ω_n = √(g/l) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi persamaan gerak m l² θ'' + m g l sin θ = 0 dengan m l² dan terapkan sin θ ≈ θ sehingga θ'' + (g/l)θ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandul uji bandul uji panjang tetap dengan panjang l = 0,9 m memiliki frekuensi alami ω_n = √(9,80665/0,9) = 3,301 rad/s dan periode T_n = 1,903 s, tidak bergantung pada massa bandul. Latihan: tentukan panjang tali agar periode tepat T_n = 2,0 s (bandul detik).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada massa titik dan tali tak bermassa dengan sudut ayun ≤ 10°.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 8 dan menyiapkan landasan bagi Bab 9 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bandul bermassa lebih berat berayun lebih cepat daripada bandul ringan pada panjang tali yang sama.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Bandul Fisis dan Teorema Sumbu Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bandul fisis dan teorema sumbu sejajar pada batang penghubung digantung pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami bandul fisis menggunakan teorema sumbu sejajar pada batang penghubung digantung pin.</p>
  <h4>Poin bahasan</h4><p>Peran distribusi massa melalui J_O = J_G + m d² terhadap poros engsel O serta penurunan ω_n = √(mgd/J_O) pada batang penghubung digantung pin.</p>
  <h4>Definisi &amp; notasi</h4><p>d = jarak engsel O ke pusat massa G (m), J_G = inersia terhadap pusat massa (kg·m²), J_O = J_G + m d² (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung J_G benda tegar; 2) Pindahkan ke poros O lewat J_O = J_G + m d²; 3) Substitusi ke ω_n = √(m g d / J_O).</p>
  <h4>Contoh &amp; latihan</h4><p>Batang seragam batang penghubung digantung pin (m = 3,6 kg, L = 0,60 m) digantung pada pin berjarak d = 0,20 m dari pusat massanya. Didapat J_G = (1/12)(3,6)(0,60)² = 0,108 kg·m², J_O = 0,108 + 3,6(0,20)² = 0,252 kg·m², dan ω_n = √(3,6×9,80665×0,20/0,252) = 5,293 rad/s. Latihan: hitung ω_n bila pin dipindah ke ujung batang (d = 0,30 m).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk benda tegar yang berayun di bidang vertikal tanpa gesekan pin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 9 Subbab A dan menyiapkan landasan bagi Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan J_G alih-alih J_O atau lupa bahwa jarak d adalah jarak ke pusat massa G (bukan panjang total benda).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Pusat Osilasi (Center of Percussion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pusat osilasi (center of percussion) pada palu uji impak Charpy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang ekuivalen dan pusat osilasi (center of percussion) pada palu uji impak Charpy.</p>
  <h4>Poin bahasan</h4><p>Penyetaraan l_eq = J_O/(m d) dengan panjang bandul sederhana serta hilangnya gaya reaksi impak di engsel pada palu uji impak Charpy.</p>
  <h4>Definisi &amp; notasi</h4><p>l_eq = J_O / (m d) = panjang ekuivalen (m), J_O = inersia terhadap engsel (kg·m²), d = jarak engsel ke pusat massa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung J_O dan m·d, lalu bagi keduanya untuk mendapat l_eq; frekuensi alami menjadi ω_n = √(g / l_eq) dan titik impak bebas reaksi engsel berjarak l_eq dari O.</p>
  <h4>Contoh &amp; latihan</h4><p>Palu uji impak palu uji impak Charpy (m = 4,2 kg, d = 0,32 m, J_O = 0,56 kg·m²) memiliki panjang ekuivalen l_eq = 0,56 / (4,2 × 0,32) = 0,4167 m dan ω_n = √(9,80665/0,4167) = 4,851 rad/s. Memukul benda uji tepat pada jarak 0,4167 m dari poros mencegah gaya kejut pada bantalan pin. Latihan: hitung l_eq batang homogen panjang L yang digantung di ujungnya (target: 2L/3).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada benda kaku berayun di sekitar poros tetap.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 9 Subbab B dan menyiapkan landasan bagi Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan panjang ekuivalen l_eq dengan jarak ke pusat massa d (kenyataannya l_eq selalu lebih besar dari d).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Bandul dengan Pegas Pemulih Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bandul dengan pegas pemulih tambahan pada katup ayun berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan frekuensi alami bandul dengan tambahan pegas pemulih pada lengan ayun katup ayun berpegas.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan momen pemulih gravitasi mgd·θ dan momen pegas k a²·θ untuk sudut kecil pada katup ayun berpegas.</p>
  <h4>Definisi &amp; notasi</h4><p>k_t,eq = m g d + k a² (N·m/rad), a = jarak pegas ke engsel (m), J_O = inersia terhadap engsel (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ΣM_O = -m g d θ - k(a θ)a = J_O θ'', sehingga kekakuan torsional ekuivalen k_t,eq = m g d + k a² dan ω_n = √((m g d + k a²)/J_O).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup ayun katup ayun berpegas (batang homogen m = 2,5 kg, L = 0,50 m, d = 0,25 m, J_O = 0,2083 kg·m²) ditahan pegas k = 400 N/m pada jarak a = 0,30 m dari engsel. Kekakuan torsional ekuivalennya k_t,eq = 2,5×9,80665×0,25 + 400×0,30² = 42,129 N·m/rad, menghasilkan ω_n = 14,22 rad/s. Latihan: hitung ω_n bila posisi bandul dibalik ke atas (tanda -mgd).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pegas tetap tegak lurus lengan ayun selama osilasi sudut kecil.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 9 Subbab C dan menyiapkan landasan bagi Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan jarak lengan pegas a² ketika memindahkan gaya pegas menjadi momen pemulih terhadap engsel.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Silinder Menggelinding Tanpa Slip</h3></summary>
  <p><strong>Catatan:</strong> Fokus silinder menggelinding tanpa slip pada drum silinder berpegas datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami silinder pejal yang menggelinding tanpa slip terhubung pegas pada drum silinder berpegas datar.</p>
  <h4>Poin bahasan</h4><p>Syarat tanpa slip v = R·θ', gabungan energi kinetik translasi dan rotasi T = (1/2)(m + J_G/R²)x'², dan massa efektif 1,5 m pada drum silinder berpegas datar.</p>
  <h4>Definisi &amp; notasi</h4><p>J_G = (1/2) m R² (silinder pejal), m_eff = m + J_G/R² = 1,5 m (kg), ω_n = √(k / (1,5 m)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kinematika tanpa slip θ' = x'/R ke dalam energi kinetik total; untuk silinder pejal J_G/R² = 0,5 m sehingga m_eff = 1,5 m dan ω_n = √(k/(1,5 m)).</p>
  <h4>Contoh &amp; latihan</h4><p>Drum silinder pejal drum silinder berpegas datar bermassa m = 8,85 kg menggelinding tanpa slip di atas bidang datar dan terhubung pegas k = 5725 N/m di pusatnya. Massa efektifnya m_eff = 1,5 × 8,85 = 13,275 kg, sehingga frekuensi alaminya ω_n = √(5725/13,275) = 20,77 rad/s (lebih rendah 18,4% dibanding meluncur tanpa rotasi). Latihan: hitung m_eff jika benda adalah bola pejal (J_G = 2/5 m R²).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat gaya gesek statis cukup untuk mencegah slip antara silinder dan permukaan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 9 Subbab D dan menyiapkan landasan bagi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi kinetik rotasi (1/2)J_G θ'² sehingga memakai massa m saja alih-alih 1,5 m.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.4 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Massa Ekuivalen Pegas dan Batang Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi inersia elemen elastis ringan agar model 1-DOF tetap akurat tanpa teori kontinu.</p>
  <details>
  <summary><h3>A. Faktor Sepertiga Massa Pegas (m_s / 3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus faktor sepertiga massa pegas (m_s / 3) pada pegas heliks meja getar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan faktor sepertiga massa pegas (m_s / 3) melalui integral energi kinetik pada pegas heliks meja getar.</p>
  <h4>Poin bahasan</h4><p>Distribusi kecepatan linear u(y) = (y/L)x' sepanjang kumparan pegas dan integrasi T_s = ∫(1/2)(m_s/L)u² dy pada pegas heliks meja getar.</p>
  <h4>Definisi &amp; notasi</h4><p>m_s = massa pegas sendiri (kg), L = panjang pegas (m), T_s = (1/2)(m_s/3) x'² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan energi kinetik elemen dy dari y = 0 (ujung diam) ke y = L (ujung bergerak dengan kecepatan x'): hasilnya setara massa titik m_s/3 di ujung bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas heliks pegas heliks meja getar bermassa m_s = 1,7 kg bergerak dengan kecepatan ujung x' = 0,60 m/s. Energi kinetik pegasnya T_s = (1/6)(1,7)(0,60)² = 0,102 J, tepat sama dengan massa ekuivalen m_s/3 = 0,567 kg. Latihan: hitung fraksi T_s terhadap total T jika massa utama m = 10,4 kg.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan regangan seragam (profil kecepatan linear) di sepanjang pegas heliks.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 9 dan menyiapkan landasan bagi Bab 10 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan m_s/2 atau seluruh m_s alih-alih m_s/3 dalam persamaan energi kinetik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Frekuensi Akibat Massa Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi frekuensi akibat massa pegas pada pegas katup kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi frekuensi alami sistem dengan menambahkan sepertiga massa pegas pada pegas katup kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Rumus ω_n = √(k/(m + m_s/3)) dan evaluasi signifikansi koreksi saat m_s relatif besar terhadap m pada pegas katup kecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>m_eff = m + m_s/3 (kg), ω_n,kor = √(k / m_eff) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan sepertiga massa pegas m_s/3 ke massa utama m, lalu hitung ω_n,kor = √(k/(m + m_s/3)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas katup pegas katup kecepatan tinggi (k = 6400 N/m, m = 11,7 kg) memiliki massa pegas sendiri m_s = 2 kg. Dengan m_eff = 11,7 + 0,667 = 12,367 kg, frekuensi alami turun dari 23,39 menjadi 22,75 rad/s (koreksi 2,73%). Latihan: tentukan rasio m_s/m saat koreksi mencapai 5%.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada frekuensi modus dasar; gelombang aksial internal pegas tinggi dibahas pada sistem kontinu (Buku 32).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 10 Subbab A dan menyiapkan landasan bagi Bab 10 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan massa pegas ketika menguji komponen ringan (misalnya pegas berat dengan sensor massa kecil).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.5 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Massa Ekuivalen Balok Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Fokus massa ekuivalen balok kantilever pada bilah kantilever akselerometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa ekuivalen balok kantilever dengan beban ujung menggunakan koefisien 33/140 pada bilah kantilever akselerometer.</p>
  <h4>Poin bahasan</h4><p>Bentuk lendutan statik balok kantilever, faktor massa ekuivalen (33/140)m_b ≈ 0,2357 m_b, dan koreksi ω_n pada bilah kantilever akselerometer.</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa ujung (kg), m_b = massa total balok kantilever (kg), m_eff = m + (33/140)m_b (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan massa balok m_b dengan pecahan eksak 33/140 (≈ 0,2357), jumlahkan dengan massa ujung m, lalu hitung ω_n = √(k_ujung / m_eff).</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah kantilever bilah kantilever akselerometer (k = 6710 N/m, massa ujung m = 13 kg) memiliki massa balok sendiri m_b = 1,8 kg. Massa efektifnya m_eff = 13 + (33/140)(1,8) = 13,424 kg, memberi ω_n = √(6710/13,424) = 22,36 rad/s. Latihan: bandingkan hasil ini bila massa balok diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk modus getar pertama balok kantilever seragam dengan kekakuan k = 3EI/L³.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 10 Subbab B dan menyiapkan landasan bagi Bab 10 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 1/3 (milik pegas heliks) untuk balok kantilever padahal koefisien tepatnya adalah 33/140.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.4 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Massa Ekuivalen Balok Tumpuan Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus massa ekuivalen balok tumpuan sederhana pada motor di tengah balok baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa ekuivalen balok tumpuan sederhana dengan beban tengah memakai faktor 17/35 pada motor di tengah balok baja.</p>
  <h4>Poin bahasan</h4><p>Profil lendutan statik balok tumpuan sederhana, koefisien (17/35)m_b ≈ 0,4857 m_b, dan koreksi frekuensi alami motor di tengah balok baja.</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa di tengah bentang (kg), m_b = massa balok tumpuan sederhana (kg), m_eff = m + (17/35)m_b (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan massa balok m_b dengan 17/35 (≈ 0,4857), tambahkan ke massa tengah m, kemudian hitung ω_n = √(k_tengah / m_eff).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor motor di tengah balok baja (m = 14,3 kg) bertumpu di tengah balok baja (k = 1750 N/m) yang bermassa m_b = 3,15 kg. Diperoleh m_eff = 14,3 + (17/35)(3,15) = 15,83 kg dan ω_n = √(1750/15,83) = 10,51 rad/s. Latihan: hitung ω_n tanpa massa motor (m = 0) dan bandingkan dengan solusi eksak kontinu π²√(EI/(m_b L³)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada beban terpusat di tepat tengah bentang simetris untuk modus pertama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 10 Subbab C dan menyiapkan landasan bagi Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara faktor kantilever (33/140) dan faktor balok tumpuan sederhana (17/35).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Batas Keberlakuan Model 1-DOF Terkoreksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas keberlakuan model 1-dof terkoreksi pada pemilihan model diskret vs kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas keberlakuan koreksi massa ekuivalen 1-DOF sebelum beralih ke model kontinu pada pemilihan model diskret vs kontinu.</p>
  <h4>Poin bahasan</h4><p>Perbandingan galat metode Rayleigh 1-DOF saat m_elemen meningkat relatif terhadap massa diskret m, dan rujukan transisi ke Buku 32 pada pemilihan model diskret vs kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>r_m = m_elemen / m = rasio massa terdistribusi terhadap massa terpusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio r_m = m_elemen / m; bila r_m < 0,5 koreksi 1-DOF sangat akurat (< 1% galat), sedangkan untuk r_m >> 1 atau modus tinggi diperlukan persamaan gelombang kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemodelan pemilihan model diskret vs kontinu (m = 15,6 kg, m_b = 8,0 kg), rasio r_m = 0,51 masih berada di wilayah aman koreksi 1-DOF (m_eff = 17,486 kg). Latihan: jelaskan mengapa struktur tanpa massa diskret (m = 0) memiliki tak hingga banyaknya frekuensi alami di Buku 32.</p>
  <h4>Batas Cakupan</h4><p>Menjembatani batasan model 1-DOF terkoreksi menuju analisis sistem kontinu di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 10 Subbab D dan menyiapkan landasan bagi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi massa ekuivalen mampu memprediksi frekuensi alami modus kedua dan ketiga.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Redaman Viskos, Redaman Kritis, dan Rasio Redaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep redaman kritis serta rasio redaman tak berdimensi ζ untuk mengklasifikasikan respons getaran bebas.</p>
  <details>
  <summary><h3>A. Koefisien Redaman Kritis c_c</h3></summary>
  <p><strong>Catatan:</strong> Fokus koefisien redaman kritis c_c pada peredam pintu hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien redaman kritis c_c sebagai batas ambang osilasi pada peredam pintu hidrolik.</p>
  <h4>Poin bahasan</h4><p>Asal-usul c_c = 2mω_n = 2√(km) dari diskriminan nol persamaan karakteristik serta ketergantungannya pada m dan k pada peredam pintu hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>c_c = 2 m ω_n = 2 √(km) (N·s/m), m = massa (kg), k = kekakuan (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung c_c = 2√(k·m) langsung dari massa dan kekakuan sistem tanpa memerlukan nilai peredam terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Peredam peredam pintu hidrolik memiliki massa m = 17,15 kg dan pegas k = 2425 N/m. Redaman kritisnya c_c = 2√(2425×17,15) = 407,87 N·s/m. Latihan: jika pegas diganti menjadi 4k, berapa kali lipat c_c meningkat (target: 2 kali)?</p>
  <h4>Batas Cakupan</h4><p>Hanya mendefinisikan batas redaman viskos kritis linear; redaman kritis tidak berlaku sama untuk gesekan kering.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 10 dan menyiapkan landasan bagi Bab 11 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap c_c adalah spesifikasi tetap pabrik peredam padahal c_c berubah setiap kali m atau k sistem berubah.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Rasio Redaman Tak Berdimensi ζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus rasio redaman tak berdimensi ζ pada suspensi kendaraan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio redaman tak berdimensi ζ = c / c_c untuk menilai tingkat redaman suspensi kendaraan uji.</p>
  <h4>Poin bahasan</h4><p>Normalisasi koefisien c terhadap c_c, ketidakbergantungan terhadap satuan setelah dinormalisasi, dan makna fisik ζ pada suspensi kendaraan uji.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ = c / c_c = c / (2 m ω_n) = c / (2√(km)) (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung terlebih dahulu c_c = 2√(km), lalu bagi koefisien redaman terpasang c dengan c_c untuk memperoleh ζ.</p>
  <h4>Contoh &amp; latihan</h4><p>Suspensi suspensi kendaraan uji (m = 18,45 kg, k = 2735 N/m, c_c = 449,27 N·s/m) dipasangi peredam c = 17,97 N·s/m, menghasilkan ζ = 17,97/449,27 = 0,04. Latihan: tentukan c agar tercapai ζ = 0,30 yang lazim untuk suspensi.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model redaman viskos ekuivalen; perbandingan faktor kehilangan histeretik dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 Subbab A dan menyiapkan landasan bagi Bab 11 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor angka 2 di penyebut rumus ζ = c/(2√(km)) sehingga nilai ζ terhitung dua kali lebih besar.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.2 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Tiga Rezim Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus klasifikasi tiga rezim redaman pada peta respons alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan perilaku osilasi atau peluruhan monoton ke dalam tiga rezim redaman pada peta respons alat ukur.</p>
  <h4>Poin bahasan</h4><p>Pemetaan nilai ζ ke rezim underdamped (0 < ζ < 1), critically damped (ζ = 1), dan overdamped (ζ > 1) pada peta respons alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>0 < ζ < 1 (berosilasi meluruh), ζ = 1 (pulih tercepat tanpa osilasi), ζ > 1 (peluruhan aperiodik lambat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai c terhadap c_c = 2√(km) atau evaluasi ζ = c/c_c untuk menetapkan rezim respons sebelum memilih rumus solusi waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Alat ukur peta respons alat ukur memiliki batas kritis c_c = 490,46 N·s/m. Pemasangan c = 171,66 N·s/m memberi ζ = 0,35 (underdamped); c = 490,46 N·s/m memberi ζ = 1,0 (kritis); dan c = 735,7 N·s/m memberi ζ = 1,5 (overdamped). Latihan: pilih rezim terbaik untuk jarum voltmeter analog.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup tiga rezim redaman positif; kasus redaman negatif (ketidakstabilan) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 Subbab B dan menyiapkan landasan bagi Bab 11 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem beredaman ζ = 0,8 masih tergolong overdamped atau tidak berosilasi sama sekali.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas ζ Saat Massa atau Kekakuan Berubah</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas ζ saat massa atau kekakuan berubah pada truk muatan kosong vs penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas rasio redaman ζ ketika massa atau kekakuan berubah pada truk muatan kosong vs penuh.</p>
  <h4>Poin bahasan</h4><p>Hubungan ζ = c/(2√(km)) yang berbanding terbalik dengan akar massa dan kekakuan saat peredam c konstan pada truk muatan kosong vs penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ_2 / ζ_1 = √((m_1 k_1) / (m_2 k_2)) untuk koefisien peredam c konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio √(m_1/m_2) ketika kekakuan dan peredam tetap; penambahan beban massa selalu memperkecil rasio redaman ζ.</p>
  <h4>Contoh &amp; latihan</h4><p>Truk uji truk muatan kosong vs penuh saat kosong (m_1 = 21,05 kg) memiliki ζ_1 = 0,088. Ketika dimuati penuh hingga m_2 = 2,25·m_1 = 47,36 kg (c dan k tetap), rasio redamannya turun menjadi ζ_2 = 0,088/√2,25 = 0,0587. Latihan: berapa persentase perubahan c yang dibutuhkan agar ζ tetap konstan saat beban penuh?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan peredam oli bersifat linear konstan pada kedua kondisi beban.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 Subbab C dan menyiapkan landasan bagi Bab 11 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyangka penambahan muatan membuat kendaraan terasa lebih teredam, padahal rasio redaman ζ justru menurun.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Redaman Viskos Torsional pada Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus redaman viskos torsional pada poros pada peredam fluida poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep redaman kritis dan rasio redaman pada sistem torsional poros peredam fluida poros engkol.</p>
  <h4>Poin bahasan</h4><p>Analogi langsung besaran rotasi: J menggantikan m, k_t menggantikan k, c_tc = 2√(k_t J), dan ζ_t = c_t/c_tc pada peredam fluida poros engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>J = momen inersia massa (kg·m²), k_t = kekakuan puntir (N·m/rad), c_tc = 2√(k_t J) (N·m·s/rad), ζ_t = c_t / c_tc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung redaman kritis torsional c_tc = 2√(k_t·J) dengan satuan N·m·s/rad, lalu bagi torsi redam per kecepatan sudut c_t dengan c_tc.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros peredam fluida poros engkol memiliki J = 0,14 kg·m² dan kekakuan puntir k_t = 620 N·m/rad, sehingga c_tc = 2√(620×0,14) = 18,633 N·m·s/rad. Dengan peredam fluida c_t = 2,6 N·m·s/rad, rasio redamannya ζ_t = 0,1395 (underdamped). Latihan: hitung ω_d torsional poros tersebut.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada redaman viskos linear satu cakram; peredam viskos multi-silinder mesin dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 Subbab D dan menyiapkan landasan bagi Bab 11 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai c_t dalam satuan translasi (N·s/m) ke rumus torsional yang memerlukan N·m·s/rad.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>F. Rentang Nilai Tipikal ζ Struktur dan Peredam</h3></summary>
  <p><strong>Catatan:</strong> Fokus rentang nilai tipikal ζ struktur dan peredam pada perbandingan baja dan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih estimasi awal rasio redaman ζ berdasarkan jenis material dan mekanisme peredam perbandingan baja dan oli.</p>
  <h4>Poin bahasan</h4><p>Rentang empiris ζ struktur baja las/baut (0,005–0,02), elastomer karet (0,03–0,08), dan peredam hidrolik (0,2–0,7) pada perbandingan baja dan oli.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ_baja ≈ 0,005–0,02; ζ_karet ≈ 0,03–0,08; ζ_hidrolik ≈ 0,2–0,7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mekanisme disipasi dominan (material vs sambungan baut vs fluida), pilih nilai tengah rentang sebagai tebakan awal, lalu verifikasi lewat uji dekremen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk struktur baja perbandingan baja dan oli tanpa peredam tambahan (m = 23,65 kg, k = 3975 N/m, c_c = 613,22 N·s/m), asumsi awal ζ = 0,015 memberi c_eq ≈ 9,2 N·s/m; sedangkan penambahan peredam oli ζ = 0,25 menuntut c ≈ 153,3 N·s/m. Latihan: bandingkan jumlah siklus peluruhan antara ζ = 0,01 dan ζ = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Sebagai panduan estimasi awal perancangan; penentuan eksperimental akurat dibahas pada Bab 17-18 dan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 Subbab E dan menyiapkan landasan bagi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan nilai ζ = 0,2 pada struktur baja polos tanpa peredam eksternal (terlalu besar lebih dari sepuluh kali lipat).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Solusi Homogen Persamaan Karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyelesaian persamaan kuadratik karakteristik untuk memperoleh solusi homogen sistem massa-pegas-peredam.</p>
  <details>
  <summary><h3>A. Persamaan Karakteristik Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus persamaan karakteristik kuadratik pada dudukan instrumen teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan karakteristik kuadratik dari ansatz eksponensial x(t) = C e^(st) pada dudukan instrumen teredam.</p>
  <h4>Poin bahasan</h4><p>Substitusi x' = s C e^(st) dan x'' = s² C e^(st) ke ODE homogen untuk memperoleh m s² + c s + k = 0 pada dudukan instrumen teredam.</p>
  <h4>Definisi &amp; notasi</h4><p>s = akar karakteristik (1/s), C ≠ 0, m s² + c s + k = 0 atau s² + 2ζω_n s + ω_n² = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x(t) = C e^(st) ke persamaan gerak, faktorkan C e^(st) ≠ 0, lalu selesaikan akar kuadratik s_1,2 = -ζω_n ± ω_n √(ζ² - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan dudukan instrumen teredam dengan persamaan x'' + 4,199x' + 172,22x = 0 memiliki persamaan karakteristik s² + 4,199s + 172,22 = 0. Diskriminannya Δ = 4ω_n²(ζ² - 1) bernilai negatif karena ζ = 0,16 < 1. Latihan: tuliskan persamaan karakteristik untuk 2x'' + 8x' + 50x = 0.</p>
  <h4>Batas Cakupan</h4><p>Membatasi metode ansatz eksponensial pada persamaan diferensial linear berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 11 dan menyiapkan landasan bagi Bab 12 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa e^(st) tidak pernah nol sehingga hanya faktor polinomial kuadratiknya yang disamakan dengan nol.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Akar Kompleks Konjugat (0 < ζ < 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar kompleks konjugat (0 < ζ < 1) pada pemetaan kutub bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan akar kompleks konjugat untuk sistem kurang teredam (0 < ζ < 1) pada pemetaan kutub bidang-s.</p>
  <h4>Poin bahasan</h4><p>Penggunaan i = √(-1) saat ζ² - 1 < 0, interpretasi bagian real -ζω_n (peluruhan) dan imajiner ±ω_d (osilasi) pada pemetaan kutub bidang-s.</p>
  <h4>Definisi &amp; notasi</h4><p>s_1,2 = -ζω_n ± i ω_d, dengan ω_d = ω_n √(1 - ζ²) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena ζ < 1, ubah √(ζ² - 1) menjadi i √(1 - ζ²); bagian real σ = -ζω_n menentukan laju peluruhan dan bagian imajiner ω_d menentukan frekuensi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemetaan kutub bidang-s (ω_n = 25,77 rad/s, ζ = 0,184), akar karakteristiknya adalah s_1,2 = -4,742 ± i·25,334 1/s. Pasangan kompleks konjugat ini menghasilkan solusi eksponensial-trigonometri yang berosilasi meluruh. Latihan: hitung modulus |s_1| dan verifikasi bahwa |s_1| = ω_n.</p>
  <h4>Batas Cakupan</h4><p>Khusus domain 0 < ζ < 1; akar real kembar dan berbeda dibahas pada Subbab C dan D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 12 Subbab A dan menyiapkan landasan bagi Bab 12 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif di depan ζω_n sehingga menghasilkan eksponensial tumbuh tak hingga.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Akar Real Kembar (ζ = 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar real kembar (ζ = 1) pada penahan kejut terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan solusi akar real kembar untuk kasus teredam kritis (ζ = 1) pada penahan kejut terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Kondisi diskriminan nol s_1 = s_2 = -ω_n dan perlunya solusi kedua t·e^(-ω_n t) agar dua konstanta bebas terpenuhi pada penahan kejut terkalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ = 1, s_1 = s_2 = -ω_n (1/s), x(t) = (A + B t) e^(-ω_n t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat ζ = 1, persamaan karakteristik menjadi (s + ω_n)² = 0 yang hanya memberi satu fungsi basis e^(-ω_n t); kalikan basis tersebut dengan t untuk membentuk solusi umum lengkap (A + B t)e^(-ω_n t).</p>
  <h4>Contoh &amp; latihan</h4><p>Penahan kejut penahan kejut terkalibrasi disetel tepat pada kondisi kritis ζ = 1 dengan ω_n = 24,45 rad/s (c = c_c = 405,8 N·s/m). Akar karakteristiknya kembar bernilai s_1 = s_2 = -24,45 1/s, sehingga solusi homogennya x(t) = (A + Bt)e^(-24,45t). Latihan: verifikasi dengan substitusi balik bahwa t·e^(-ω_n t) memenuhi x'' + 2ω_n x' + ω_n² x = 0.</p>
  <h4>Batas Cakupan</h4><p>Khusus tepat pada ζ = 1; implementasi syarat awal lengkap dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 12 Subbab B dan menyiapkan landasan bagi Bab 12 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menulis x(t) = (C_1 + C_2)e^(-ω_n t) tanpa pengali t, yang hanya menyisakan satu konstanta bebas.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Dua Akar Real Negatif Berbeda (ζ > 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus dua akar real negatif berbeda (ζ > 1) pada penutup katup hidrolik berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dua akar real negatif berbeda untuk sistem lebih teredam (ζ > 1) pada penutup katup hidrolik berat.</p>
  <h4>Poin bahasan</h4><p>Diskriminan positif ζ² - 1 > 0, kedua akar s_1 dan s_2 bernilai real negatif, dan kombinasi dua eksponensial peluruh pada penutup katup hidrolik berat.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ > 1, s_1 = -ω_n(ζ - √(ζ² - 1)), s_2 = -ω_n(ζ + √(ζ² - 1)), x(t) = C_1 e^(s_1 t) + C_2 e^(s_2 t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_n √(ζ² - 1) > 0, lalu kurangkan dan tambahkan terhadap -ζω_n untuk mendapat dua akar real negatif s_1 (lebih dekat ke nol) dan s_2 (lebih negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup katup penutup katup hidrolik berat dengan ω_n = 23,43 rad/s dan rasio redaman tinggi ζ = 1,4 (> 1) memiliki √(1,4² - 1) = 0,9798. Kedua akarnya real negatif berbeda: s_1 = -9,845 1/s dan s_2 = -55,758 1/s, tanpa bagian imajiner sama sekali. Latihan: hitung s_1 dan s_2 jika ζ dinaikkan menjadi 2,0.</p>
  <h4>Batas Cakupan</h4><p>Khusus domain ζ > 1; analisis akar dominan dan waktu pulihnya dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 12 Subbab C dan menyiapkan landasan bagi Bab 12 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda di dalam akar kuadrat (menulis √(1 - ζ²) pada kasus ζ > 1).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Asimtotik dan Jejak Akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus stabilitas asimtotik dan jejak akar pada penyetelan katup bypass oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kestabilan asimtotik dan melacak pergerakan kutub (root locus) saat ζ berubah pada penyetelan katup bypass oli.</p>
  <h4>Poin bahasan</h4><p>Syarat Re(s) < 0 agar lim_{t→∞} x(t) = 0, serta lintasan setengah lingkaran di bidang-s saat 0 ≤ ζ ≤ 1 pada penyetelan katup bypass oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Re(s_i) < 0 (stabil asimtotik), |s| = ω_n untuk 0 ≤ ζ ≤ 1, sumbu imajiner (ζ = 0) ke sumbu real negatif (ζ ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda koefisien m, c, k positif; untuk 0 ≤ ζ ≤ 1, tempat kedudukan akar membentuk busur lingkaran berjari-jari ω_n di sebelah kiri sumbu imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup bypass penyetelan katup bypass oli (ω_n = 22,63 rad/s) divariasikan redamannya dari ζ = 0 hingga ζ = 1,5. Selama 0 < ζ ≤ 1, jarak setiap akar ke titik asal tetap 22,63 rad/s dan Re(s) < 0 menjamin kestabilan asimtotik. Latihan: gambarkan posisi akar untuk ζ = 0; 0,5; 1,0; dan 1,5 pada bidang-s.</p>
  <h4>Batas Cakupan</h4><p>Membahas kestabilan sistem pasif 1-DOF linear; kestabilan sistem kendali aktif dan umpan balik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 12 Subbab D dan menyiapkan landasan bagi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem ζ = 0 (akar di sumbu imajiner) bersifat stabil asimtotik, padahal ia hanya stabil marginal tanpa meluruh.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Rezim Kurang Teredam (Underdamped) dan Peluruhan Eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi lengkap respons underdamped (0 < ζ < 1), konstanta syarat awal, selubung eksponensial, dan waktu tenang.</p>
  <details>
  <summary><h3>A. Solusi Trigonometri Underdamped</h3></summary>
  <p><strong>Catatan:</strong> Fokus solusi trigonometri underdamped pada getaran kejut mesin uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien A dan B pada solusi underdamped x(t) = e^(-ζω_n t)[A cos(ω_d t) + B sin(ω_d t)] untuk getaran kejut mesin uji.</p>
  <h4>Poin bahasan</h4><p>Penurunan A = x_0 dan koreksi suku redaman B = (v_0 + ζω_n x_0)/ω_d dari turunan x'(0) = v_0 pada getaran kejut mesin uji.</p>
  <h4>Definisi &amp; notasi</h4><p>A = x_0 (m), B = (v_0 + ζω_n x_0)/ω_d (m), ω_d = ω_n √(1 - ζ²) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ω_d; 2) Tetapkan A = x_0; 3) Hitung B = (v_0 + ζω_n x_0)/ω_d dengan memperhatikan tanda positif/negatif x_0 dan v_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin uji getaran kejut mesin uji (ω_n = 21,85 rad/s, ζ = 0,064, ω_d = 21,81 rad/s) mendapat x_0 = 6 mm dan v_0 = 0,43 m/s. Didapat A = 6 mm dan B = (0,43 + 0,0084)/21,81 = 20,103 mm. Latihan: hitung x(t) pada t = T_d/4.</p>
  <h4>Batas Cakupan</h4><p>Khusus rezim 0 < ζ < 1 pada getaran bebas; kasus ζ = 1 dan ζ > 1 dibahas di Bab 15 dan 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 12 dan menyiapkan landasan bagi Bab 13 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis B = v_0/ω_d dengan melupakan suku tambahan +ζω_n x_0 yang muncul dari turunan e^(-ζω_n t).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Amplitudo-Fasa Meluruh</h3></summary>
  <p><strong>Catatan:</strong> Fokus bentuk amplitudo-fasa meluruh pada rekonstruksi sinyal waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bentuk amplitudo-fasa meluruh x(t) = X e^(-ζω_n t) cos(ω_d t - φ) pada rekonstruksi sinyal waktu.</p>
  <h4>Poin bahasan</h4><p>Penggabungan A dan B menjadi amplitudo awal selubung X = √(A² + B²) dan sudut fasa φ = atan2(B, A) pada rekonstruksi sinyal waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>X = √(A² + B²) (m), φ = atan2(B, A) (rad), x(t) = X e^(-ζω_n t) cos(ω_d t - φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah A dan B diperoleh dari Subbab A, hitung X = √(A² + B²) dan φ = atan2(B, A) agar peluruhan eksponensial terlihat langsung pada satu suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal rekonstruksi sinyal waktu (A = 8 mm, B = 24,241 mm, ζω_n = 1,877 1/s, ω_d = 21,25 rad/s) direkonstruksi menjadi x(t) = 25,527 e^(-1,877t) cos(21,25t - 1,252) mm (φ = 71,74°). Latihan: evaluasi x(t) pada t = 0,5 s.</p>
  <h4>Batas Cakupan</h4><p>Membatasi rekonstruksi pada satu modus underdamped; sinyal multi-frekuensi dibahas di MDOF (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 13 Subbab A dan menyiapkan landasan bagi Bab 13 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai X adalah titik puncak pertama kurva x(t), padahal selubung X sudah mulai meluruh sejak t = 0.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Selubung Eksponensial dan Konstanta Waktu τ</h3></summary>
  <p><strong>Catatan:</strong> Fokus selubung eksponensial dan konstanta waktu τ pada meja timbang presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kurva selubung eksponensial ±X e^(-ζω_n t) dan konstanta waktu τ pada meja timbang presisi.</p>
  <h4>Poin bahasan</h4><p>Makna konstanta waktu τ = 1/(ζω_n) sebagai durasi peluruhan selubung ke e⁻¹ ≈ 36,8% nilai awal pada meja timbang presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = 1 / (ζ ω_n) (s), selubung(t) = ±X e^(-t/τ) (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ = 1/(ζω_n); setiap pertambahan waktu sebesar τ, amplitudo selubung tersisa sebesar 36,79% (e⁻¹) dari nilai sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja timbang meja timbang presisi (ω_n = 20,89 rad/s, ζ = 0,112, X = 13,031 mm) memiliki konstanta waktu τ = 1/(0,112×20,89) = 0,427 s. Pada t = τ, batas selubung menyusut menjadi 4,794 mm. Latihan: hitung selubung pada t = 3τ (target: 0,649 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji peluruhan selubung eksponensial bebas; respon transien akibat fungsi tangga dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 13 Subbab B dan menyiapkan landasan bagi Bab 13 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan ω_d alih-alih ω_n ke dalam konstanta waktu τ = 1/(ζω_n).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Waktu Pengendapan (Settling Time) 2% dan 5%</h3></summary>
  <p><strong>Catatan:</strong> Fokus waktu pengendapan (settling time) 2% dan 5% pada lengan robot setelah berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu pengendapan (settling time) pita toleransi 2% dan 5% pada lengan robot setelah berhenti.</p>
  <h4>Poin bahasan</h4><p>Penurunan t_s(2%) ≈ 4τ = 4/(ζω_n) dan t_s(5%) ≈ 3τ = 3/(ζω_n) sebagai kriteria mesin tenang pada lengan robot setelah berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>t_s(2%) ≈ 4/(ζω_n) (s), t_s(5%) ≈ 3/(ζω_n) (s), dengan e⁻⁴ ≈ 0,0183 dan e⁻³ ≈ 0,0498.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pita toleransi yang disyaratkan desain (2% atau 5% dari X), lalu kalikan konstanta waktu τ = 1/(ζω_n) dengan 4 atau 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot lengan robot setelah berhenti dengan ω_n = 20,51 rad/s dan ζ = 0,136 (τ = 0,359 s) membutuhkan waktu pengendapan 5% sekitar t_s(5%) ≈ 1,08 s dan waktu pengendapan 2% sekitar t_s(2%) ≈ 1,43 s. Latihan: tentukan ζ minimum agar t_s(2%) ≤ 1,5 s jika ω_n tetap.</p>
  <h4>Batas Cakupan</h4><p>Merupakan batas atas konservatif berbasis selubung eksponensial.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 13 Subbab C dan menyiapkan landasan bagi Bab 13 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran ω_n saat memperkirakan waktu tenang (sistem lambat dengan ω_n kecil tetap lama tenang meski ζ besar).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Pergeseran Puncak dan Spiral Bidang Fasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pergeseran puncak dan spiral bidang fasa pada peluruhan energi bidang fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pergeseran titik singgung puncak terhadap selubung dan lintasan spiral bidang fasa peluruhan energi bidang fasa.</p>
  <h4>Poin bahasan</h4><p>Mengapa titik ekstremum x'(t) = 0 terjadi sedikit lebih awal daripada titik singgung kurva selubung dan bentuk spiral menuju (0,0) pada peluruhan energi bidang fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>tan(ω_d t_maks - φ) = -ζ/√(1 - ζ²), lintasan bidang fasa (x(t), x'(t)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan x(t) = X e^(-ζω_n t) cos(ω_d t - φ) terhadap t dan samakan dengan nol; terlihat waktu puncak bergeser sebesar atan(ζ/√(1-ζ²))/ω_d sebelum puncak kosinus, namun jarak waktu antar-puncak tetap T_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peluruhan energi bidang fasa (ζ = 0,16, ω_d = 10,28 rad/s), rasio -ζ/√(1-ζ²) = -0,1621 menggeser setiap puncak lokal sebesar 15,63 ms lebih awal dari selubung. Di bidang fasa (x, x'), lintasan berputar searah jarum jam membentuk spiral menuju titik asal (0,0). Latihan: hitung selisih waktu antar dua puncak berturutan.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada visualisasi lintasan bebas 1-DOF pada bidang fasa 2D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 13 Subbab D dan menyiapkan landasan bagi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva x(t) menyinggung selubung eksponensial tepat di puncak lokalnya (padahal titik singgung terjadi sedikit setelah puncak).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Frekuensi Alami Teredam dan Pergeseran Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan ω_d terhadap ω_n serta batas keabsahan aproksimasi ω_d ≈ ω_n pada sistem beredaman rendah.</p>
  <details>
  <summary><h3>A. Rumus Frekuensi Alami Teredam ω_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus rumus frekuensi alami teredam ω_d pada pembacaan osiloskop kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami teredam ω_d = ω_n √(1 - ζ²) dari parameter sistem pembacaan osiloskop kejut.</p>
  <h4>Poin bahasan</h4><p>Mengapa redaman viskos selalu memperlambat osilasi sehingga ω_d < ω_n dan T_d > T_n pada pembacaan osiloskop kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_d = ω_n √(1 - ζ²) (rad/s), ω_n = frekuensi alami tak teredam (rad/s), ζ = rasio redaman (0 < ζ < 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor koreksi √(1 - ζ²) yang selalu bernilai antara 0 dan 1, lalu kalikan dengan ω_n untuk memperoleh ω_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kejut pembacaan osiloskop kejut (ω_n = 10,9 rad/s, ζ = 0,184) menghasilkan ω_d = 10,9√(1 - 0,184²) = 10,711 rad/s, lebih rendah 1,707% dari ω_n. Latihan: buktikan secara aljabar bahwa pada ζ = 0,6, nilai ω_d tepat sama dengan 0,8 ω_n.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk getaran bebas teredam viskos 0 < ζ < 1; frekuensi puncak resonansi paksa ω_r = ω_n √(1 - 2ζ²) dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 13 dan menyiapkan landasan bagi Bab 14 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rumus frekuensi alami teredam ω_d = ω_n √(1 - ζ²) dengan rumus puncak resonansi paksa √(1 - 2ζ²).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Periode Teredam T_d dan Frekuensi f_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus periode teredam t_d dan frekuensi f_d pada rekaman akselerometer uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan periode teredam T_d dan frekuensi f_d langsung dari rekaman waktu rekaman akselerometer uji.</p>
  <h4>Poin bahasan</h4><p>Pembacaan selang waktu antar-puncak berturutan T_d = t_{i+1} - t_i dan konversinya ke ω_d = 2π/T_d pada rekaman akselerometer uji.</p>
  <h4>Definisi &amp; notasi</h4><p>T_d = 2π / ω_d = T_n / √(1 - ζ²) (s), f_d = 1 / T_d (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu antara beberapa puncak berturutan (misal t_5 - t_1 dibagi 4) untuk mendapat T_d rata-rata, lalu hitung f_d = 1/T_d dan ω_d = 2π/T_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman akselerometer rekaman akselerometer uji menunjukkan jarak antara puncak ke-1 dan puncak ke-5 (4 siklus) adalah 2,286 s. Maka T_d = 0,5715 s, f_d = 1,75 Hz, dan ω_d = 10,99 rad/s. Latihan: hitung T_d jika T_n = 0,050 s dan ζ = 0,30.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi periode domain waktu getaran bebas; resolusi FFT dibahas di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 14 Subbab A dan menyiapkan landasan bagi Bab 14 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membaca selang waktu dari puncak positif ke lembah negatif (itu adalah T_d/2, bukan satu periode penuh T_d).</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 2.3 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Redaman Kecil (ζ ≤ 0,1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi redaman kecil (ζ ≤ 0,1) pada struktur rangka baja ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi galat aproksimasi ω_d ≈ ω_n pada sistem beredaman kecil (ζ ≤ 0,1) di struktur rangka baja ringan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi binomial √(1 - ζ²) ≈ 1 - ζ²/2 dan pembuktian bahwa galat relatifnya di bawah 0,51% untuk ζ ≤ 0,1 pada struktur rangka baja ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_rel = 1 - √(1 - ζ²) ≈ ζ² / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ε_rel = 1 - √(1 - ζ²); bila ζ ≤ 0,10, selisih antara ω_d dan ω_n di bawah 0,51% sehingga penyederhanaan ω_d ≈ ω_n sah dalam praktik rekayasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka baja struktur rangka baja ringan memiliki ζ = 0,10 dan ω_n = 11,53 rad/s. Nilai eksak ω_d = 11,476 rad/s hanya berbeda 0,501% dari ω_n (memenuhi batas toleransi teknik 1%). Latihan: hitung galat aproksimasi ω_d ≈ ω_n jika ζ = 0,05 (target: 0,125%).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem beredaman ringan ζ ≤ 0,1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 14 Subbab B dan menyiapkan landasan bagi Bab 14 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan penyederhanaan ω_d ≈ ω_n pada peredam elastomer atau hidrolik yang memiliki ζ > 0,25.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Frekuensi pada Redaman Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pergeseran frekuensi pada redaman tinggi pada suspensi alat berat oli kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi yang signifikan pada sistem beredaman sedang hingga tinggi (ζ = 0,3–0,8) di suspensi alat berat oli kental.</p>
  <h4>Poin bahasan</h4><p>Penurunan tajam kurva √(1 - ζ²) di atas ζ = 0,3, pemanjangan periode T_d hingga 67% pada ζ = 0,8 di suspensi alat berat oli kental.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_d/ω_n = √(1 - ζ²), T_d/T_n = 1 / √(1 - ζ²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ζ > 0,2, hitung √(1 - ζ²) secara eksak; jangan gunakan aproksimasi deret karena pergeseran frekuensi membesar secara kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Suspensi alat berat suspensi alat berat oli kental (ω_n = 11,79 rad/s) diuji pada ζ = 0,60 menghasilkan ω_d = 9,43 rad/s (turun 20%), dan pada ζ = 0,80 turun drastis menjadi ω_d = 7,07 rad/s (turun 40%, periode T_d menjadi 1,67 kali T_n). Latihan: pada nilai ζ berapa ω_d tinggal separuh ω_n (target: √0,75 ≈ 0,866)?</p>
  <h4>Batas Cakupan</h4><p>Khusus rezim underdamped tinggi (0,3 ≤ ζ < 1); di ζ ≥ 1 osilasi lenyap sama sekali.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 14 Subbab C dan menyiapkan landasan bagi Bab 14 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek penurunan frekuensi akibat oli peredam kental saat menafsirkan periode uji kejut.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Koreksi Nilai ω_n dan k dari Data T_d Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi nilai ω_n dan k dari data t_d terukur pada identifikasi kekakuan kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi nilai ω_n dan kekakuan k dari data T_d dan ζ hasil pengukuran pada identifikasi kekakuan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Pemulihan ω_n = ω_d / √(1 - ζ²) sebelum menghitung k = m·ω_n² agar kekakuan teridentifikasi tidak terlalu rendah pada identifikasi kekakuan kendaraan.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_n = ω_d / √(1 - ζ²) (rad/s), k = m · ω_n² (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur T_d dan δ dari grafik waktu; 2) Hitung ω_d = 2π/T_d dan ζ dari δ; 3) Pulihkan ω_n = ω_d / √(1 - ζ²); 4) Hitung k = m·ω_n².</p>
  <h4>Contoh &amp; latihan</h4><p>Dari uji getar identifikasi kekakuan kendaraan (m = 24,4 kg) terukur ω_d = 11,986 rad/s dan ζ = 0,064. Pemulihan memberi ω_n = 12,01 rad/s sehingga k = 3520 N/m (memakai ω_d langsung memberi k keliru 3505,6 N/m). Latihan: hitung selisih estimasi k bila ζ = 0,35.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan massa m telah diketahui akurat secara independen.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 14 Subbab D dan menyiapkan landasan bagi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung k = m·ω_d² pada sistem beredaman sedang-tinggi tanpa mengoreksi faktor (1 - ζ²).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Rezim Teredam Kritis (Critically Damped)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi homogen untuk ζ = 1, munculnya overshoot akibat kecepatan awal negatif, dan perancangan waktu pulih tercepat.</p>
  <details>
  <summary><h3>A. Solusi Homogen Teredam Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus solusi homogen teredam kritis pada penahan pintu terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan konstanta A dan B pada solusi teredam kritis x(t) = (A + Bt)e^(-ω_n t) untuk penahan pintu terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Substitusi syarat awal x(0) = x_0 dan x'(0) = v_0 pada fungsi kritis sehingga A = x_0 dan B = v_0 + ω_n x_0 pada penahan pintu terkalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ = 1, A = x_0 (m), B = v_0 + ω_n x_0 (m/s), x(t) = (A + Bt) e^(-ω_n t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan A = x_0; turunkan x'(t) = [B - ω_n(A + Bt)]e^(-ω_n t) di t = 0 sehingga v_0 = B - ω_n A, maka B = v_0 + ω_n x_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Penahan pintu penahan pintu terkalibrasi (ζ = 1, ω_n = 12,24 rad/s) bergerak dari x_0 = 10 mm dengan v_0 = 0,29 m/s. Didapat A = 10 mm, B = 412,36 mm/s, dan pada t = 1/ω_n = 0,0817 s posisinya x = 16,077 mm. Latihan: hitung kecepatan x'(t) pada t = 1/ω_n.</p>
  <h4>Batas Cakupan</h4><p>Khusus tepat pada kondisi kritis ζ = 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 14 dan menyiapkan landasan bagi Bab 15 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis B = v_0 saja tanpa menambahkan suku +ω_n x_0 dari aturan perkalian turunan t·e^(-ω_n t).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Peluruhan Monoton dari Keadaan Diam (v_0 = 0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus peluruhan monoton dari keadaan diam (v_0 = 0) pada jarum penunjuk instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan peluruhan monoton tanpa melintasi nol saat v_0 = 0 pada sistem kritis jarum penunjuk instrumen.</p>
  <h4>Poin bahasan</h4><p>Bentuk x(t) = x_0(1 + ω_n t)e^(-ω_n t) ketika dilepas diam dan pembuktian tidak adanya akar positif t > 0 pada jarum penunjuk instrumen.</p>
  <h4>Definisi &amp; notasi</h4><p>v_0 = 0, x(t) = x_0(1 + ω_n t) e^(-ω_n t), x'(t) = -ω_n² x_0 t e^(-ω_n t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel v_0 = 0 sehingga B = ω_n x_0; karena (1 + ω_n t) > 0 dan e^(-ω_n t) > 0 untuk semua t ≥ 0, tanda x(t) tidak pernah berubah dan gerak meluruh monoton.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarum penunjuk jarum penunjuk instrumen (ζ = 1, ω_n = 23,27 rad/s) dilepas dari simpangan awal x_0 = 12 mm dalam keadaan diam (v_0 = 0). Maka x(t) = 12(1 + 23,27t)e^(-23,27t) mm. Pada t = 2/ω_n = 0,086 s, jarum berada di 4,872 mm (selalu positif). Latihan: hitung fraksi sisa simpangan pada t = 5/ω_n.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus saat kecepatan awal v_0 = 0 atau searah x_0.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 15 Subbab A dan menyiapkan landasan bagi Bab 15 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gerak kritis langsung meluruh seperti e^(-ω_n t) sejak t = 0 tanpa kemiringan awal nol (x'(0) = 0).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Satu Kali Overshoot Akibat Kecepatan Awal Negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus satu kali overshoot akibat kecepatan awal negatif pada penghenti kejut bertumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi munculnya satu kali overshoot pada sistem kritis akibat kecepatan awal negatif besar di penghenti kejut bertumbukan.</p>
  <h4>Poin bahasan</h4><p>Syarat v_0 < -ω_n x_0 (untuk x_0 > 0) yang membuat A + Bt memotong nol satu kali lalu mencapai ekstremum balik pada penghenti kejut bertumbukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat overshoot (x_0 > 0): v_0 < -ω_n x_0; waktu lintasan nol t_0 = -x_0 / (v_0 + ω_n x_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah v_0 < -ω_n x_0; 2) Jika ya, hitung waktu melintas nol t_0 = -A/B > 0; 3) Hitung puncak overshoot setelahnya pada t_p = t_0 + 1/ω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghenti kejut penghenti kejut bertumbukan (ζ = 1, ω_n = 22,31 rad/s, x_0 = +14 mm) terdorong balik dengan kecepatan awal negatif v_0 = -0,562 m/s (< -ω_n x_0 = -0,312 m/s). Didapat B = -249,64 mm/s; sistem melintasi nol pada t_0 = 0,0561 s dan mencapai puncak balik -1,178 mm pada t_p = 0,1009 s. Latihan: tentukan batas v_0 agar tepat tidak melintasi nol.</p>
  <h4>Batas Cakupan</h4><p>Membahas satu kali pelintasan nol pada rezim kritis; sistem kritis tidak pernah berosilasi berulang.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 15 Subbab B dan menyiapkan landasan bagi Bab 15 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem teredam kritis mustahil melewati titik setimbang nol dalam kondisi syarat awal apa pun.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Waktu Puncak Ekstremum Respons Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus waktu puncak ekstremum respons kritis pada ayunan balik pintu pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan waktu dan besar simpangan ekstremum pada respons kritis ayunan balik pintu pengaman.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian dx/dt = 0 pada x(t) = (A + Bt)e^(-ω_n t), menghasilkan t_p = (B - ω_n A)/(ω_n B) = v_0/(ω_n(v_0 + ω_n x_0)) untuk ayunan balik pintu pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>t_p = (B - ω_n A) / (ω_n B) (s), syarat terjadi ekstremum di t > 0 adalah t_p > 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan x(t) dan samakan dengan nol: B - ω_n(A + Bt_p) = 0, sehingga t_p = 1/ω_n - A/B. Jika t_p > 0, substitusikan t_p ke x(t) untuk nilai puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu pengaman ayunan balik pintu pengaman (ζ = 1, ω_n = 21,57 rad/s) mulai di x_0 = 16 mm dengan dorongan menjauh v_0 = +0,276 m/s. Didapat B = 621,1 mm/s, sehingga puncak simpangan terjadi di t_p = 0,0206 s sebesar x_max = 18,465 mm sebelum berbalik menuju nol. Latihan: hitung t_p bila x_0 = 0 dan v_0 > 0.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pencarian maksimum/minimum lokal respons homogen ζ = 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 15 Subbab C dan menyiapkan landasan bagi Bab 15 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah t_p bernilai positif (nilai t_p negatif tidak memiliki arti fisik setelah t = 0).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan c = 2√(km) untuk Pemulihan Tercepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus penyetelan c = 2√(km) untuk pemulihan tercepat pada meja timbang analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang koefisien peredam kritis c = 2√(km) untuk mencapai waktu pulih tercepat tanpa osilasi pada meja timbang analitik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan laju peluruhan kritis terhadap overdamped dan penyetelan c_opt dari target massa dan kekakuan meja timbang analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>c_opt = c_c = 2√(km) (N·s/m), waktu pulih 2% dari v_0 = 0 adalah t_s ≈ 5,83/ω_n (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan massa m dan kekakuan k dari batas frekuensi ω_n yang diinginkan untuk memenuhi waktu pulih, lalu pasang peredam dengan c = 2√(km).</p>
  <h4>Contoh &amp; latihan</h4><p>Meja timbang meja timbang analitik (m = 11,65 kg, k = 5125 N/m, ω_n = 20,97 rad/s) membutuhkan peredam c_opt = 488,7 N·s/m agar mencapai kondisi kritis ζ = 1. Dari pelepasan diam (v_0 = 0), simpangan turun di bawah 2% pada t_s ≈ 5,83/20,97 = 0,278 s. Latihan: hitung c_opt jika kekakuan meja dinaikkan dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan toleransi variasi viskositas oli terhadap suhu yang dapat menggeser ζ dari 1,0.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 15 Subbab D dan menyiapkan landasan bagi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang peredam jauh di atas c_c (misal 2·c_c) dengan harapan meja timbang akan berhenti lebih cepat.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rezim Lebih Teredam (Overdamped) dan Peluruhan Lambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas respons sistem lebih teredam (ζ > 1), peran akar lambat dominan, dan perbandingannya dengan kasus kritis.</p>
  <details>
  <summary><h3>A. Solusi Dua Eksponensial Overdamped</h3></summary>
  <p><strong>Catatan:</strong> Fokus solusi dua eksponensial overdamped pada pintu tahan api viskos tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien C_1 dan C_2 pada solusi overdamped x(t) = C_1 e^(s_1 t) + C_2 e^(s_2 t) untuk pintu tahan api viskos tinggi.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian sistem linear dua persamaan C_1 + C_2 = x_0 dan s_1 C_1 + s_2 C_2 = v_0 pada pintu tahan api viskos tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>s_1,2 = -ζω_n ± ω_n √(ζ² - 1) (1/s), C_1 = (v_0 - s_2 x_0)/(s_1 - s_2), C_2 = (s_1 x_0 - v_0)/(s_1 - s_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu s_1 dan s_2 yang keduanya negatif dengan |s_1| < |s_2|; kemudian substitusikan x_0 dan v_0 untuk memperoleh C_1 dan C_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu tahan api pintu tahan api viskos tinggi (ω_n = 20,39 rad/s, ζ = 1,95) memiliki akar s_1 = -5,627 1/s dan s_2 = -73,909 1/s. Untuk x_0 = 20 mm dan v_0 = 0, didapat C_1 = 21,648 mm dan C_2 = -1,648 mm. Latihan: hitung x(t) pada t = 0,5 s.</p>
  <h4>Batas Cakupan</h4><p>Khusus rezim ζ > 1 pada getaran bebas linear.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 15 dan menyiapkan landasan bagi Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Salah membalik penyebut menjadi (s_2 - s_1) pada salah satu rumus sehingga x(0) tidak sama dengan x_0.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Akar Lambat Dominan dan Konstanta Waktu τ_1</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar lambat dominan dan konstanta waktu τ_1 pada katup peredam berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis peran akar lambat dominan s_1 dan konstanta waktu τ_1 = -1/s_1 pada katup peredam berat.</p>
  <h4>Poin bahasan</h4><p>Mengapa suku cepat C_2 e^(s_2 t) segera punah sementara suku lambat C_1 e^(s_1 t) mengendalikan ekor peluruhan katup peredam berat.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_1 = -1/s_1 (konstanta waktu lambat, s), τ_2 = -1/s_2 (konstanta waktu cepat, s), τ_1 > τ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua konstanta waktu τ_1 = -1/s_1 dan τ_2 = -1/s_2; setelah t > 4τ_2, respons praktis hanya tersisa C_1 e^(-t/τ_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup katup peredam berat (ω_n = 20 rad/s, ζ = 1,35) memiliki τ_1 = 0,113 s dan τ_2 = 0,0222 s (rasio τ_1/τ_2 = 5,09). Setelah 4τ_2 = 0,089 s, suku s_2 tinggal < 2% sementara suku s_1 masih mendominasi waktu tutup katup. Latihan: hitung rasio τ_1/τ_2 bila ζ = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi perilaku ekor asimtotik sistem overdamped.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 16 Subbab A dan menyiapkan landasan bagi Bab 16 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira akar yang lebih besar besarannya (|s_2|) yang menentukan lamanya sistem berhenti.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Eksponensial Tunggal (ζ >> 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi eksponensial tunggal (ζ >> 1) pada peredam oli massa ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan sistem sangat teredam (ζ >> 1) menjadi model orde satu eksponensial tunggal pada peredam oli massa ringan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor √(ζ² - 1) ≈ ζ - 1/(2ζ), pendekatan s_1 ≈ -k/c = -ω_n/(2ζ) saat inersia diabaikan pada peredam oli massa ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ >> 1, s_1 ≈ -ω_n/(2ζ) = -k/c (1/s), τ_1 ≈ c/k (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat ζ ≥ 3, abaikan suku inersia m·x'' pada ekor peluruhan sehingga c·x' + k·x ≈ 0 menghasilkan konstanta waktu tunggal τ_1 ≈ c/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Peredam oli kental peredam oli massa ringan (ω_n = 19,66 rad/s, ζ = 1,55) memberi pendekatan orde satu s_1 ≈ -19,66/(2×1,55) = -6,344 1/s dibanding nilai eksak -7,192 1/s (galat 11,8%; untuk ζ = 4 galatnya turun di bawah 1,6%). Latihan: hitung τ_1 = c/k untuk m = 1 kg, k = 500 N/m, c = 200 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat untuk ekor respons setelah fase awal singkat ketika ζ ≥ 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 16 Subbab B dan menyiapkan landasan bagi Bab 16 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku massa sejak t = 0 apabila sistem menerima impuls kecepatan awal tinggi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Pelintasan Nol Tunggal dan Waktu Pulih vs Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pelintasan nol tunggal dan waktu pulih vs kritis pada evaluasi oli terlalu kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan waktu pulih sistem overdamped (ζ > 1) terhadap sistem kritis (ζ = 1) pada evaluasi oli terlalu kental.</p>
  <h4>Poin bahasan</h4><p>Mengapa penambahan redaman di atas ζ = 1 memperpanjang konstanta waktu dominan τ_1 > 1/ω_n sehingga memperlambat pemulihan evaluasi oli terlalu kental.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_n τ_1 = 1 / (ζ - √(ζ² - 1)) > 1 untuk setiap ζ > 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu mencapai 2% simpangan awal antara kasus ζ = 1 (t_s ≈ 5,83/ω_n) dan ζ > 1 (sekitar 3,9·τ_1 hingga 4,5·τ_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan oli terlalu kental pada evaluasi oli terlalu kental menaikkan ζ ke 1,75 (ω_n = 19,38 rad/s). Konstanta waktu dominan memanjang menjadi τ_1 = 0,164 s (dibanding 1/ω_n = 0,052 s pada kritis), memperlambat pemulihan 2% dari 0,301 s menjadi sekitar 0,66 s. Latihan: hitung rasio perlambatan waktu pulih saat ζ = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan respons bebas dari pelepasan diam; isolasi paksa dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 16 Subbab C dan menyiapkan landasan bagi Bab 16 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'peredaman lebih kuat' dengan 'kembali ke nol lebih cepat' di atas batas kritis.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi Akar s_1 dari Kurva Peluruhan Semilog</h3></summary>
  <p><strong>Catatan:</strong> Fokus identifikasi akar s_1 dari kurva peluruhan semilog pada bangku uji peredam industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak akar dominan s_1 dan konstanta waktu τ_1 dari grafik peluruhan semilog bangku uji peredam industri.</p>
  <h4>Poin bahasan</h4><p>Plot ln|x(t)| terhadap waktu t pada ekor peluruhan, pembacaan gradien garis lurus m = s_1 = -1/τ_1 pada bangku uji peredam industri.</p>
  <h4>Definisi &amp; notasi</h4><p>ln|x(t)| ≈ ln|C_1| + s_1 t (untuk t >> τ_2), gradien = Δ(ln|x|)/Δt = -1/τ_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data ekor peluruhan setelah bagian awal meluruh, hitung ln|x(t)|, lakukan regresi garis lurus terhadap t, dan balikkan negatif gradiennya untuk mendapat τ_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bangku uji bangku uji peredam industri, pengukuran ekor peluruhan mencatat x(1,0 s) = 8,00 mm dan x(2,5 s) = 0,003 mm. Gradien semilog memberi s_1 = ln(x_2/x_1)/(2,5 - 1,0) = -5,277 1/s, sehingga τ_1 = 0,189 s. Latihan: estimasi nilai x pada t = 4,0 s.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan data bebas offset DC dan rentang ekor yang jelas di atas tingkat noise sensor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 16 Subbab D dan menyiapkan landasan bagi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan titik-titik awal tepat setelah t = 0 untuk regresi s_1 (masih terkontaminasi oleh akar cepat s_2).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dekremen Logaritmik untuk Pengukuran Redaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran rasio redaman langsung dari rasio puncak berturutan pada sinyal getaran bebas domain waktu.</p>
  <details>
  <summary><h3>A. Definisi Dekremen Logaritmik δ</h3></summary>
  <p><strong>Catatan:</strong> Fokus definisi dekremen logaritmik δ pada osilasi lengan kantilever.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung dekremen logaritmik δ dari dua puncak berturutan pada osilasi lengan kantilever.</p>
  <h4>Poin bahasan</h4><p>Substitusi t_2 = t_1 + T_d ke rasio selubung eksponensial x_1/x_2 = e^(ζω_n T_d) dan definisi δ = ln(x_1/x_2) pada osilasi lengan kantilever.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = ln(x_i / x_{i+1}) = ζ ω_n T_d = 2πζ / √(1 - ζ²) (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca amplitudo dua puncak positif berturutan x_1 dan x_2 dari titik setimbang nol, bagi x_1 dengan x_2, lalu ambil logaritma naturalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan kantilever osilasi lengan kantilever menunjukkan puncak pertama x_1 = 18 mm dan puncak kedua x_2 = 8,866 mm. Dekremen logaritmiknya adalah δ = ln(18/8,866) = 0,7082. Latihan: prediksi nilai puncak ketiga x_3 berdasarkan δ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Khusus pengukuran domain waktu getaran bebas underdamped; metode setengah-daya domain frekuensi dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 16 dan menyiapkan landasan bagi Bab 17 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 (log10) alih-alih logaritma natural (ln = log_e).</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Konversi Eksak δ ke Rasio Redaman ζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi eksak δ ke rasio redaman ζ pada uji kejut peredam karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai dekremen logaritmik δ menjadi rasio redaman eksak ζ pada uji kejut peredam karet.</p>
  <h4>Poin bahasan</h4><p>Pembalikan rumus δ = 2πζ/√(1 - ζ²) menjadi ζ = δ/√(4π² + δ²) yang berlaku untuk semua 0 < ζ < 1 pada uji kejut peredam karet.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ = δ / √(4π² + δ²) (tak berdimensi), 4π² ≈ 39,4784.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan δ, tambahkan 4π² (39,4784), tarik akar kuadratnya, lalu bagi δ dengan hasil akar tersebut untuk memperoleh ζ eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kejut peredam karet uji kejut peredam karet menghasilkan δ = 0,8625. Rasio redaman eksaknya adalah ζ = 0,8625 / √(39,4784 + 0,744) = 0,136. Latihan: hitung ζ eksak bila peluruhan sangat cepat menghasilkan x_1/x_2 = 5 (δ = ln 5 ≈ 1,6094).</p>
  <h4>Batas Cakupan</h4><p>Sah untuk sistem viskos linear pada seluruh rentang underdamped hingga ζ mendekati 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 17 Subbab A dan menyiapkan landasan bagi Bab 17 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus pendekatan δ/(2π) untuk nilai δ besar (> 0,7) sehingga menghasilkan ζ > 1 yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.2 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Linearitas Viskos dari Rasio Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus verifikasi linearitas viskos dari rasio puncak pada validasi peredam oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi linearitas redaman viskos melalui konsistensi rasio antar-puncak pada validasi peredam oli.</p>
  <h4>Poin bahasan</h4><p>Pengujian apakah x_1/x_2 = x_2/x_3 = e^δ konstan sepanjang rekaman waktu sebagai ciri khas redaman viskos pada validasi peredam oli.</p>
  <h4>Definisi &amp; notasi</h4><p>r_12 = x_1/x_2, r_23 = x_2/x_3, konstan jika redaman bersifat viskos linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio dua pasang puncak berturutan atau lebih; jika rasio relatif tetap, model viskos sah, sedangkan jika selisih x_i - x_{i+1} yang konstan, redamannya gesekan kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Validasi peredam oli validasi peredam oli mencatat tiga puncak: x_1 = 23 mm, x_2 = 8,307 mm, dan x_3 = 3 mm. Rasio x_1/x_2 = 2,7688 dan x_2/x_3 = 2,7688 bernilai identik (e^δ), membuktikan linearitas viskos. Latihan: identifikasi jenis redaman jika puncaknya 20 mm, 16 mm, 12 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya uji diagnostik perilaku peluruhan getaran bebas; pemodelan tak-linear lanjutan dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 17 Subbab B dan menyiapkan landasan bagi Bab 17 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya satu pasang puncak tanpa memeriksa konsistensi rasio di siklus-siklus berikutnya.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Koefisien c dari δ, T_d, dan m</h3></summary>
  <p><strong>Catatan:</strong> Fokus menentukan koefisien c dari δ, t_d, dan m pada karakterisasi prototipe lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien redaman viskos c (N·s/m) dari hasil ukur δ, T_d, dan massa m pada karakterisasi prototipe lab.</p>
  <h4>Poin bahasan</h4><p>Alur lengkap dari grafik waktu (x_1, x_2, T_d) menuju ζ, ω_n, dan akhirnya c = 2 m ω_n ζ pada karakterisasi prototipe lab.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_d = 2π/T_d, ω_n = ω_d/√(1 - ζ²), c = 2 m ω_n ζ (N·s/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung δ dan ζ dari rasio puncak; 2) Hitung ω_d = 2π/T_d; 3) Koreksi ω_n = ω_d/√(1 - ζ²); 4) Hitung c = 2 m ω_n ζ.</p>
  <h4>Contoh &amp; latihan</h4><p>Prototipe karakterisasi prototipe lab (m = 23,85 kg) memberi data uji T_d = 0,5948 s dan δ = 1,1762 (ζ = 0,184). Didapat ω_d = 10,56 rad/s, ω_n = 10,75 rad/s, dan koefisien redaman c = 2(23,85)(10,75)(0,184) = 94,33 N·s/m. Latihan: hitung pula kekakuan k = m ω_n² dari data uji tersebut.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan nilai massa efektif m yang terukur akurat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 17 Subbab C dan menyiapkan landasan bagi Bab 17 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa total rangka diam alih-alih massa bergetar m saat menghitung c = 2 m ω_n ζ.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Puncak Kecepatan/Percepatan dan Koreksi Offset</h3></summary>
  <p><strong>Catatan:</strong> Fokus penggunaan puncak kecepatan/percepatan dan koreksi offset pada sinyal akselerometer dengan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung δ dari sinyal kecepatan/percepatan serta mengoreksi bias offset DC pada sinyal akselerometer dengan DC.</p>
  <h4>Poin bahasan</h4><p>Pembuktian rasio puncak akselerometer x''_i/x''_{i+1} = e^δ identik dengan rasio simpangan, serta penghapusan offset DC sebelum mengambil rasio pada sinyal akselerometer dengan DC.</p>
  <h4>Definisi &amp; notasi</h4><p>x_bersih(t) = x_mentah(t) - x_rata_akhir, δ = ln(a_i / a_{i+1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan nilai rata-rata (baseline DC) sinyal diam dari seluruh data, kemudian baca puncak positif ke-i dan ke-(i+1) untuk menghitung ln(a_i/a_{i+1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal akselerometer sinyal akselerometer dengan DC memiliki offset DC +0,40 m/s² dengan bacaan mentah puncak a_1,raw = 12,9 m/s² dan a_2,raw = 3,686 m/s². Setelah dikurangi 0,40 m/s², rasio bersih 12,5/3,286 memberi δ = 1,3361 yang benar. Latihan: hitung galat δ bila offset +0,40 m/s² tidak dihapus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prapemrosesan domain waktu sinyal uji kejut; penapisan spektral dibahas di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 17 Subbab D dan menyiapkan landasan bagi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ln(a_1/a_2) dari sinyal mentah yang mengandung pergeseran garis nol (zero-offset) atau aliasing sampling.</p>
  <p><strong>Sumber:</strong> ISO 18431-2:2004 (ISO 18431-2:2004, Mechanical vibration and shock - Signal processing).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengukuran Redaman Multi-Siklus dan Disipasi Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan δ lintas N siklus, aproksimasi redaman kecil, serta neraca energi terdisipasi per siklus.</p>
  <details>
  <summary><h3>A. Dekremen Logaritmik Multi-Siklus N</h3></summary>
  <p><strong>Catatan:</strong> Fokus dekremen logaritmik multi-siklus n pada rangka baja redaman ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dekremen logaritmik multi-siklus δ = (1/N) ln(x_i/x_{i+N}) pada rangka baja redaman ringan.</p>
  <h4>Poin bahasan</h4><p>Peningkatan rasio sinyal-terhadap-ketidakpastian dengan mengukur peluruhan melintasi N siklus pada sistem beredaman kecil rangka baja redaman ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>N = jumlah siklus selang (bilangan bulat), δ = (1/N) ln(x_i / x_{i+N}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih dua puncak berjarak N siklus sehingga amplitudo turun cukup jelas (sekitar 30–70%), ambil ln(x_i/x_{i+N}), lalu bagi hasilnya dengan N.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka baja rangka baja redaman ringan beredaman ringan meluruh dari x_0 = 34 mm menjadi x_7 = 0,001 mm setelah N = 7 siklus. Maka δ = (1/7) ln(34/0,001) = 1,4986 (ζ = 0,232). Latihan: hitung x_14 setelah 14 siklus.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan peluruhan tetap berada dalam rezim linear di seluruh rentang N siklus.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 17 dan menyiapkan landasan bagi Bab 18 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil logaritma natural dengan N, atau salah menghitung jumlah selang siklus N dari jumlah puncak.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Siklus Peluruhan 50% dan 90%</h3></summary>
  <p><strong>Catatan:</strong> Fokus jumlah siklus peluruhan 50% dan 90% pada durasi rekaman impact test.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah siklus yang dibutuhkan untuk peluruhan amplitudo 50% dan 90% pada durasi rekaman impact test.</p>
  <h4>Poin bahasan</h4><p>Penurunan rumus N_50% = (ln 2)/δ ≈ 0,11/ζ dan N_90% = (ln 10)/δ ≈ 0,366/ζ untuk perencanaan uji pukul durasi rekaman impact test.</p>
  <h4>Definisi &amp; notasi</h4><p>N_50% = (ln 2)/δ ≈ 0,693/δ, N_90% = (ln 10)/δ ≈ 2,303/δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari target rasio peluruhan (x_N/x_0 = 0,5 atau 0,1), hitung N = ln(x_0/x_N)/δ; kalikan N dengan T_d untuk mendapat durasi rekaman minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk uji pukul durasi rekaman impact test dengan δ = 0,2515 (ζ = 0,04), amplitudo menyusut 50% dalam N_50% = 0,6931/0,2515 = 2,76 siklus dan turun 90% (tersisa 10%) dalam N_90% = 2,3026/0,2515 = 9,15 siklus. Latihan: jika f_d = 25 Hz, berapa detik durasi rekaman untuk peluruhan 90%?</p>
  <h4>Batas Cakupan</h4><p>Digunakan untuk estimasi panjang jendela waktu perekaman uji getar bebas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 Subbab A dan menyiapkan landasan bagi Bab 18 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah siklus peluruhan 90% sebagai dua kali jumlah siklus peluruhan 50% (peluruhan eksponensial, bukan linear).</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Redaman Kecil δ ≈ 2πζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi redaman kecil δ ≈ 2πζ pada penilaian cepat lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keakuratan aproksimasi redaman kecil δ ≈ 2πζ dan ζ ≈ δ/(2π) pada penilaian cepat lapangan.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan √(1 - ζ²) ≈ 1 untuk ζ < 0,1 dan analisis galat relatif pada redaman lebih tinggi di penilaian cepat lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>δ ≈ 2πζ, ζ_aproks = δ / (2π), galat relatif = |ζ_aproks - ζ_eksak| / ζ_eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ζ ≈ δ/(2π) hanya jika δ < 0,65 (ζ < 0,10); untuk nilai lebih besar, kembali ke rumus eksak δ/√(4π² + δ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Penilaian cepat penilaian cepat lapangan dari δ = 0,4029 memberi aproksimasi ζ_aproks = 0,4029/(2π) = 0,0641 dibanding nilai eksak ζ = 0,064 (galat 0,21%). Latihan: hitung galat relatif aproksimasi ini bila δ = 1,50 (target: ζ_aproks = 0,2387 vs eksak 0,2321, galat 2,8%).</p>
  <h4>Batas Cakupan</h4><p>Membatasi penggunaan aproksimasi linier pada sistem beredaman rendah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 Subbab B dan menyiapkan landasan bagi Bab 18 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor √(1 - ζ²) ketika δ > 1,5 sehingga hasil estimasi ζ meleset signifikan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Regresi Linear ln(x_i) pada Data Bising</h3></summary>
  <p><strong>Catatan:</strong> Fokus regresi linear ln(x_i) pada data bising pada uji getar dengan noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi dekremen logaritmik δ secara tangguh melalui regresi linear ln(x_i) pada data bising uji getar dengan noise.</p>
  <h4>Poin bahasan</h4><p>Transformasi ln(x_i) = ln(x_0) - δ·i menjadi garis lurus dan penentuan gradien kuadrat terkecil terhadap indeks siklus i pada uji getar dengan noise.</p>
  <h4>Definisi &amp; notasi</h4><p>y_i = ln(x_i) = a - δ·i, kemiringan garis regresi = -δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat sekumpulan puncak berurutan x_0, x_1, ..., x_k; hitung y_i = ln(x_i); terapkan regresi linear y terhadap i untuk memperoleh δ = -slope.</p>
  <h4>Contoh &amp; latihan</h4><p>Data uji uji getar dengan noise terganggu noise dengan puncak i = 0, 1, 2, 3 tercatat 28 mm, 16,07 mm, 9,23 mm, dan 5,3 mm. Plot semilog ln(x_i) menghasilkan gradien garis lurus -0,5551, sehingga δ = 0,5551. Latihan: jelaskan mengapa titik akhir bising sebaiknya tidak diberi bobot berlebih.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi redaman satu modus dominan dari deret puncak waktu.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 Subbab C dan menyiapkan landasan bagi Bab 18 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan regresi eksponensial pada data yang masih mengandung komponen modus kedua atau offset DC.</p>
  <p><strong>Sumber:</strong> ISO 18431-2:2004 (ISO 18431-2:2004, Mechanical vibration and shock - Signal processing).</p>
  </details>
  <details>
  <summary><h3>E. Disipasi Energi per Siklus pada Getaran Bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus disipasi energi per siklus pada getaran bebas pada beban termal fluida peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi mekanik yang terdisipasi per siklus akibat gaya redam viskos pada beban termal fluida peredam.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi potensial puncak E_i = (1/2)k x_i², rasio energi E_{i+1}/E_i = e^(-2δ), dan pendekatan ΔE/E ≈ 4πζ pada beban termal fluida peredam.</p>
  <h4>Definisi &amp; notasi</h4><p>E_i = (1/2) k x_i² (J), ΔE = E_i(1 - e^(-2δ)) ≈ 2δ E_i ≈ 4πζ E_i (J), P_rata = ΔE / T_d (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi puncak awal E_1 = 0,5 k x_1² dalam Joule, kalikan dengan (1 - e^(-2δ)) untuk mendapat ΔE hilang di siklus pertama, lalu bagi dengan T_d untuk daya termal rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Peredam beban termal fluida peredam (k = 4670 N/m, x_1 = 16 mm, δ = 0,7082) menyimpan energi awal E_1 = 0,5978 J dan turun menjadi E_2 = 0,145 J di siklus berikutnya. Energi terdisipasi ΔE = 0,4527 J (75,74% dari E_1; pendekatan 4πζ memberi 140,74%). Latihan: hitung daya panas rata-rata ΔE/T_d.</p>
  <h4>Batas Cakupan</h4><p>Membahas neraca energi getaran bebas; luas loop histeresis getaran paksa tunak dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 Subbab D dan menyiapkan landasan bagi Bab 18 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengira fraksi energi yang hilang per siklus sama dengan fraksi penurunan amplitudo (padahal energi sebanding dengan kuadrat amplitudo).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>F. Batas Domain Waktu (Buku 26) vs Half-Power (Buku 28)</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas domain waktu (buku 26) vs half-power (buku 28) pada pemilihan metode uji redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan domain penerapan dekremen logaritmik (Buku 26) dan metode half-power bandwidth (Buku 28) pada pemilihan metode uji redaman.</p>
  <h4>Poin bahasan</h4><p>Uji peluruhan waktu bebas (impact/pluck test) versus kurva respon frekuensi paksa tunak (FRF) serta kelebihan tiap metode untuk pemilihan metode uji redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain waktu (Buku 26): δ = ln(x_i/x_{i+1}); Domain frekuensi (Buku 28): ζ = (ω_2 - ω_1)/(2 ω_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih dekremen logaritmik bila sistem mudah diberi simpangan/pukulan awal dan memiliki satu modus terisolasi (ζ < 0,2); beralihlah ke half-power bandwidth (Buku 28) bila sistem diuji dengan penggetar harmonik (shaker).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji lapangan pemilihan metode uji redaman (ω_n = 19,07 rad/s, ζ = 0,136), uji ketuk domain waktu menghasilkan δ = 0,8625 dalam durasi 1,663 s tanpa perlu penggetar eksitasi luar. Sebaliknya, jika rasio redaman melampaui 0,3 dan osilasi bebas cepat mati, gunakan uji respon frekuensi Buku 28. Latihan: tentukan metode yang tepat untuk bilah turbin dengan ζ = 0,008.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai pemisah cakupan antara domain waktu Buku 26 dan domain frekuensi Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 Subbab E dan menyiapkan landasan bagi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur dekremen logaritmik pada sistem yang hampir kritis (ζ ≈ 0,8) yang hampir tidak memiliki puncak kedua.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 & 3.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengantar Gesekan Coulomb dan Validasi Model 1-DOF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan pengantar peluruhan linear gesekan kering serta kriteria validasi model 1-DOF sebelum melangkah ke Buku 27 dan 29.</p>
  <details>
  <summary><h3>A. Persamaan Gerak dan Peluruhan Linear Gesekan Kering</h3></summary>
  <p><strong>Catatan:</strong> Fokus persamaan gerak dan peluruhan linear gesekan kering pada blok logam pelat kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak gesekan kering Coulomb dan peluruhan amplitudo linear pada blok logam pelat kering.</p>
  <h4>Poin bahasan</h4><p>Gaya gesek konstan f_k = μ_k N berlawanan tanda kecepatan x', pergeseran pusat kesetimbangan ±f_k/k, dan selubung garis lurus ΔX = 4f_k/k per siklus pada blok logam pelat kering.</p>
  <h4>Definisi &amp; notasi</h4><p>f_k = μ_k N (N), ΔX_setengah = 2 f_k / k (m), ΔX_siklus = 4 f_k / k (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_k = μ_k m g (pada bidang datar), bagi dengan k untuk mendapat f_k/k, lalu kalikan 4 untuk penurunan amplitudo setiap satu siklus penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok logam blok logam pelat kering (k = 5345 N/m) mengalami gesekan kering f_k = 16 N. Penurunan amplitudonya tetap sebesar ΔX = 4(16)/5345 = 11,974 mm setiap siklus. Dari x_0 = 28,0 mm, puncak berikutnya tepat bernilai x_1 = 16,026 mm. Latihan: tentukan nilai puncak x_2 setelah dua siklus.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar getaran bebas gesekan kering konstan; model gesekan kompleks dan ekuivalen viskos dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 18 dan menyiapkan landasan bagi Bab 19 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio puncak x_1/x_2 dengan rumus dekremen logaritmik pada data peluruhan garis lurus akibat gesekan kering.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.7 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Zona Mati (Dead Zone) dan Jumlah Siklus Berhenti</h3></summary>
  <p><strong>Catatan:</strong> Fokus zona mati (dead zone) dan jumlah siklus berhenti pada mekanisme geser tanpa pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan zona mati (dead zone) dan jumlah ayunan hingga berhenti total akibat gesekan kering pada mekanisme geser tanpa pelumas.</p>
  <h4>Poin bahasan</h4><p>Syarat berhenti |k·x| ≤ f_s saat kecepatan mencapai nol di puncak balik, serta prediksi posisi akhir di luar nol pada mekanisme geser tanpa pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>x_dead = f_s / k (batas zona mati, m), berhenti saat |x_puncak| ≤ x_dead.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas zona mati x_dead = f_k/k (atau f_s/k); kurangi amplitudo awal bertahap sebesar 2·x_dead tiap setengah siklus hingga nilai absolutnya ≤ x_dead.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanisme geser mekanisme geser tanpa pelumas (k = 5655 N/m, f_k ≈ f_s = 8,5 N) memiliki zona mati |x| ≤ 1,503 mm (2·x_dead = 3,006 mm per setengah siklus). Dari x_0 = 25,0 mm, blok berhenti setelah 8 setengah siklus di posisi |x_stop| = 0,95 mm. Latihan: berapa gaya pegas tersisa di posisi berhenti akhir?</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada asumsi μ_s ≈ μ_k sebagai pengantar zona mati.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 19 Subbab A dan menyiapkan landasan bagi Bab 19 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap blok gesekan kering selalu berhenti tepat di titik x = 0 seperti pada peredam viskos.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.6 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Periode Gesekan Kering vs Peluruhan Viskos</h3></summary>
  <p><strong>Catatan:</strong> Fokus invariansi periode gesekan kering vs peluruhan viskos pada diagnosis jenis redaman grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan invariansi periode pada gesekan kering terhadap kurva peluruhan viskos untuk diagnosis diagnosis jenis redaman grafik.</p>
  <h4>Poin bahasan</h4><p>Mengapa gesekan Coulomb tidak memperlambat frekuensi osilasi (T tetap = 2π√(m/k)) serta cara membedakan kurva peluruhan linear vs eksponensial pada diagnosis jenis redaman grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>T_coulomb = T_n = 2π√(m/k) (konstan), selubung linear vs selubung e^(-ζω_n t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua ciri pada grafik waktu: 1) Hubungkan puncak-puncak osilasi (garis lurus berarti Coulomb, kurva cekung konstan rasio berarti viskos); 2) Cek apakah sistem berhenti mendadak di luar nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diagnosis grafik diagnosis jenis redaman grafik (m = 17,85 kg, k = 5965 N/m), periode terukur tetap T = 0,3437 s dan selisih puncak berturutan konstan 7,376 mm. Pola garis lurus ini memastikan gesekan kering dominan dibanding redaman viskos. Latihan: jelaskan efek pelumasan terhadap bentuk selubung grafik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis visual sinyal domain waktu getaran bebas 1-DOF.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 19 Subbab B dan menyiapkan landasan bagi Bab 19 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira gesekan kering mengubah frekuensi alami sistem menjadi ω_d = ω_n √(1 - ζ²) seperti halnya redaman viskos.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Modus Kedua (MDOF) dan Perambatan Galat</h3></summary>
  <p><strong>Catatan:</strong> Fokus deteksi modus kedua (mdof) dan perambatan galat pada uji ketuk rangka motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kehadiran modus kedua (MDOF) dan menghitung perambatan galat parameter pada uji ketuk rangka motor.</p>
  <h4>Poin bahasan</h4><p>Gejala beat dua frekuensi pada uji ketuk sebagai tanda MDOF serta perambatan ketidakpastian Δω_n/ω_n ≈ 1/2(|Δk/k| + |Δm/m|) pada uji ketuk rangka motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Δω_n/ω_n ≈ (1/2)(|Δk/k| + |Δm/m|) (batas atas ketidakpastian frekuensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa grafik waktu terhadap modulasi amplitudo (beat); jika bebas beat, hitung batas ketidakpastian ω_n dari toleransi manufaktur Δm dan Δk.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji ketuk rangka motor uji ketuk rangka motor (ω_n = 18,1 rad/s) bebas dari gejala beat, dengan toleransi massa ±4% dan kekakuan ±6%. Ketidakpastian frekuensi alaminya adalah ±0,5(4% + 6%) = ±5%, yakni antara 17,2 hingga 19,01 rad/s. Latihan: sebutkan tindakan pemodelan bila uji ketuk menunjukkan dua frekuensi dominan.</p>
  <h4>Batas Cakupan</h4><p>Menjadi gerbang validasi kelayakan model 1-DOF sebelum melangkah ke MDOF (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 19 Subbab C dan menyiapkan landasan bagi Bab 19 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu frekuensi alami rata-rata pada grafik yang jelas menunjukkan osilasi dua frekuensi (beat).</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.6 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Lengkap dan Peta Transisi Seri Getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus alur kerja lengkap dan peta transisi seri getaran pada studi kasus meja getar 4 pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh alur kerja pemodelan getaran bebas 1-DOF dari lapangan hingga solusi pada studi kasus meja getar 4 pegas.</p>
  <h4>Poin bahasan</h4><p>Lima tahap terpadu: idealisasi k_eq dan m_eff, penyusunan ODE, perhitungan ω_n dan ζ, solusi x(t) dan δ, serta peta transisi ke Buku 27, 28, dan 32 untuk studi kasus meja getar 4 pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>k_eq → ω_n = √(k_eq/m) → c_c = 2√(k_eq m) → ζ = c/c_c → ω_d dan δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan urutan: 1) Reduksi pegas menjadi k_eq; 2) Hitung ω_n dan c_c; 3) Tentukan rezim ζ; 4) Hitung ω_d, T_d, dan δ; 5) Teruskan hasil ke analisis gaya paksa (Buku 27) atau redaman lanjut (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Studi kasus terpadu studi kasus meja getar 4 pegas bermassa m = 25 kg di atas 4 pegas paralel masing-masing 1250 N/m dan peredam c = 45 N·s/m: k_eq = 5000 N/m, ω_n = √(5000/25) = 14,14 rad/s (2,25 Hz), c_c = 707,11 N·s/m, ζ = 0,0636 (underdamped), ω_d = 14,11 rad/s, dan δ = 0,4007. Latihan: gunakan nilai ω_n dan ζ ini untuk mengecek rasio gaya luar pada Buku 27.</p>
  <h4>Batas Cakupan</h4><p>Merangkum cakupan penuh getaran bebas 1-DOF (Buku 26) dan mengarahkan transisi ke Buku 27 (Paksa), Buku 28 (Redaman), serta Buku 32 (Kontinu).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan Bab 19 Subbab D dan menyiapkan landasan bagi Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke analisis getaran paksa atau memilih isolator tanpa memvalidasi ω_n dan ζ getaran bebas sistem.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.1-2.6 & 3.1 (Mechanical Vibrations, 6th ed., Pearson)</p>
  </details>
</details>
