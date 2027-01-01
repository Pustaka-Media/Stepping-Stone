<h1>Konduktivitas Termal dan Bahan Termoelektrik</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas transpor panas mikroskopis dan bahan termoelektrik: rumus kinetik fonon, hamburan Normal vs Umklapp, hamburan batas/cacat/isotop, model Callaway, hukum Wiedemann-Franz, resistensi Kapitza, pengukuran LFA/3-omega, efek Seebeck/Peltier/Thomson, ZT, konsep PGEC, rekayasa nanostruktur, serta desain TEG/Peltier. Perpindahan panas makroskopik Teknik Sipil berada di luar cakupan.</p>

<details>
<summary><h2>Bab 1: Konduksi Termal pada Zat Padat dan Hukum Fourier Mikroskopis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konduksi panas dalam zat padat pada tingkat kisi dan pembawa mikroskopis, tanpa mengembangkan perhitungan perpindahan panas makroskopik untuk Teknik Sipil.</p>
  <details>
  <summary><h3>A. Hukum Fourier J_Q = -kappa grad T dalam skala kisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara gradien suhu lokal, fluks panas, dan konduktivitas termal dalam padatan yang dapat diperlakukan kontinu pada skala kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar dan arah fluks panas satu dimensi dari nilai konduktivitas dan gradien suhu.</p>
  <h4>Poin bahasan</h4><p>Dalam bentuk lokal, fluks panas J_Q adalah energi yang melintasi satuan luas per satuan waktu dan arahnya berlawanan dengan gradien suhu. Untuk padatan isotropik, kappa berupa skalar dengan satuan W m^-1 K^-1, sedangkan pada kristal anisotropik kappa dapat berupa tensor (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>J_Q: fluks panas, W m^-2; kappa: konduktivitas termal, W m^-1 K^-1; T: suhu, K; grad T: gradien suhu, K m^-1; x: koordinat, m.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_Q = -kappa grad T. Langkah 1: hitung gradien suhu dT/dx dari perubahan suhu dibagi jarak. Langkah 2: kalikan gradien itu dengan -kappa untuk memperoleh fluks beserta arahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang dengan kappa = 200 W m^-1 K^-1 memiliki gradien suhu dT/dx = 10 K m^-1; J_Q = -200 x 10 = -2000 W m^-2, sehingga panas mengalir ke arah x negatif. Latihan: jika kappa = 50 W m^-1 K^-1 dan dT/dx = 4 K m^-1, tentukan J_Q (Jawaban: -200 W m^-2).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1A memperkenalkan hukum aliran panas yang menjadi dasar pemisahan kontribusi pembawa pada 1B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghilangkan tanda negatif sehingga arah fluks panas tampak searah dengan kenaikan suhu.</p>
  </details>
  <details>
  <summary><h3>B. Dua pembawa panas utama: fonon kisi (kappa_L) dan elektron (kappa_e)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penjumlahan kontribusi fonon dan elektron terhadap konduktivitas termal padatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung konduktivitas total dari dua kontribusi dan membedakan pembawa panasnya.</p>
  <h4>Poin bahasan</h4><p>Fonon adalah kuantum vibrasi kisi dan umumnya menyumbang kappa_L, sedangkan elektron bergerak membawa energi dan menyumbang kappa_e. Dalam pendekatan aditif untuk kontribusi independen, konduktivitas total ditulis sebagai kappa = kappa_L + kappa_e (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa: konduktivitas termal total, W m^-1 K^-1; kappa_L: kontribusi fonon kisi, W m^-1 K^-1; kappa_e: kontribusi elektron, W m^-1 K^-1; fonon: kuantum vibrasi kisi, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa = kappa_L + kappa_e. Langkah 1: nyatakan kedua kontribusi dalam W m^-1 K^-1. Langkah 2: jumlahkan nilainya untuk memperoleh kappa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kappa_L = 12 W m^-1 K^-1 dan kappa_e = 3 W m^-1 K^-1, maka kappa = 12 + 3 = 15 W m^-1 K^-1. Latihan: jika kappa_L = 8 dan kappa_e = 2 W m^-1 K^-1, tentukan kappa (Jawaban: 10 W m^-1 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B menguraikan pembawa yang mendasari perbandingan dominasi kontribusi pada 1C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan kappa_L dengan konduktivitas total, padahal kontribusi elektron dapat signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Dominasi kappa_e pada logam vs kappa_L pada isolator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan relatif kontribusi elektron dan fonon pada logam serta isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan pembawa dominan dengan membandingkan nilai kappa_e dan kappa_L.</p>
  <h4>Poin bahasan</h4><p>Pada banyak logam, elektron konduksi membawa sebagian besar panas sehingga kappa_e lebih besar daripada kappa_L. Pada isolator listrik, sedikitnya pembawa muatan bergerak membuat kontribusi fonon umumnya dominan, meskipun nilai relatif keduanya bergantung pada bahan dan suhu (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_e: konduktivitas termal elektron, W m^-1 K^-1; kappa_L: konduktivitas termal kisi, W m^-1 K^-1; fraksi elektron: kappa_e/kappa, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi kontribusi elektron = kappa_e/(kappa_e + kappa_L). Langkah 1: jumlahkan kappa_e dan kappa_L untuk memperoleh kappa. Langkah 2: bagi kappa_e dengan jumlah tersebut dan kalikan 100% jika persentase diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk logam dengan kappa_e = 200 W m^-1 K^-1 dan kappa_L = 2 W m^-1 K^-1, fraksi elektron = 200/202 = 0,9901, atau 99,01%. Latihan: untuk isolator dengan kappa_e = 0,01 dan kappa_L = 1,49 W m^-1 K^-1, tentukan fraksi kisi (Jawaban: 99,33%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menerapkan pemisahan pembawa dari 1B dan menyiapkan perbandingan rentang bahan pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap semua logam selalu didominasi elektron tanpa memeriksa suhu dan komposisi bahannya.</p>
  </details>
  <details>
  <summary><h3>D. Rentang nilai konduktivitas termal dari aerogel ke intan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada skala nilai konduktivitas termal padatan dan pengaruh struktur bahan terhadap rentangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan dua konduktivitas termal dan menghitung rasio nilainya.</p>
  <h4>Poin bahasan</h4><p>Aerogel silika dapat memiliki konduktivitas termal sekitar 0,015 W m^-1 K^-1, sedangkan intan berkualitas tinggi dapat mencapai sekitar 2000 W m^-1 K^-1 pada kondisi yang sesuai. Perbandingan ini menunjukkan rentang yang sangat lebar akibat perbedaan struktur dan hamburan pembawa, bukan nilai universal untuk setiap sampel (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa: konduktivitas termal, W m^-1 K^-1; rasio konduktivitas: kappa_2/kappa_1, tanpa satuan; aerogel: padatan berpori dengan jaringan padat berkerapatan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio = kappa_intan/kappa_aerogel. Langkah 1: masukkan kedua nilai dalam satuan yang sama. Langkah 2: bagi nilai konduktivitas intan dengan nilai aerogel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kappa_intan = 2000 W m^-1 K^-1 dan kappa_aerogel = 0,015 W m^-1 K^-1, rasionya = 2000/0,015 = 133333,3. Latihan: bandingkan intan 2000 W m^-1 K^-1 dengan kaca 1 W m^-1 K^-1 (Jawaban: rasio 2000).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D memberi konteks variasi kappa yang dijelaskan melalui panjang bebas rata-rata pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memperlakukan nilai konduktivitas intan sebagai nilai tetap tanpa menyebut kondisi sampel dan suhu.</p>
  </details>
  <details>
  <summary><h3>E. Peran panjang bebas rata-rata fonon l dalam transpor balistik/difusif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara panjang bebas rata-rata fonon dan ukuran sampel dalam menentukan rezim transpor panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi kappa kisi dari model kinetik sederhana dan mengidentifikasi rezim transpor berdasarkan perbandingan l dengan ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kinetik isotropik, kappa_L diperkirakan dari kapasitas panas per volume, kecepatan fonon, dan panjang bebas rata-rata fonon. Jika l jauh lebih kecil daripada ukuran sampel L, transpor cenderung difusif; jika l sebanding atau lebih besar daripada L, efek balistik menjadi penting (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>l: panjang bebas rata-rata fonon, m; C: kapasitas panas per volume, J m^-3 K^-1; v: kecepatan fonon rata-rata, m s^-1; L: panjang sampel, m; kappa_L: konduktivitas kisi, W m^-1 K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_L = (1/3) C v l. Langkah 1: ubah l ke meter dan pastikan C serta v memakai satuan SI. Langkah 2: kalikan C, v, dan l, lalu bagi hasilnya dengan 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C = 1,5 x 10^6 J m^-3 K^-1, v = 5000 m s^-1, dan l = 10 nm = 1,0 x 10^-8 m, kappa_L = (1/3)(1,5 x 10^6)(5000)(1,0 x 10^-8) = 25 W m^-1 K^-1. Latihan: dengan C dan v sama tetapi l = 20 nm, tentukan kappa_L (Jawaban: 50 W m^-1 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menjelaskan mekanisme skala kisi yang menghubungkan variasi bahan pada 1D dengan cakupan lintas skala pada 1F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai l dalam nanometer tanpa mengubahnya ke meter saat menghitung kappa_L dalam satuan SI.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 11 terhadap heat transfer makroskopik Teknik Sipil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas antara pembahasan transpor pembawa mikroskopis dalam Buku 11 dan analisis perpindahan panas makroskopik dalam Teknik Sipil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan persoalan berdasarkan skala panjang relatif terhadap panjang bebas rata-rata pembawa panas.</p>
  <h4>Poin bahasan</h4><p>Buku 11 membahas sifat bahan, pembawa panas, dan batas validitas pendekatan konduktivitas kontinu ketika ukuran karakteristik mendekati panjang bebas rata-rata. Analisis tingkat komponen atau bangunan dalam Teknik Sipil, termasuk neraca perpindahan panas makroskopik, berada di luar cakupan bab ini (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>L: ukuran karakteristik sampel, m; l: panjang bebas rata-rata pembawa, m; Kn = l/L: bilangan Knudsen termal tanpa satuan sebagai indikator perbandingan skala; transpor difusif: rezim dengan l jauh lebih kecil daripada L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kn = l/L. Langkah 1: nyatakan l dan L dalam meter. Langkah 2: hitung rasionya; Kn yang jauh di bawah 1 menunjukkan skala sampel lebih besar daripada l, sedangkan Kn yang mendekati atau melebihi 1 menandakan keterbatasan pendekatan difusif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk l = 100 nm = 1,0 x 10^-7 m dan L = 1,0 mikrometer = 1,0 x 10^-6 m, Kn = 0,1, sehingga L sepuluh kali l dan rezimnya lebih dekat ke difusif daripada balistik. Latihan: jika l = 50 nm dan L = 500 nm, hitung Kn (Jawaban: 0,1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan batas cakupan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 1F merangkum penerapan skala panjang dari 1E dan menutup urutan pembahasan Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyimpulkan transpor balistik hanya dari nilai kappa tinggi tanpa membandingkan l dengan ukuran sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rumus Kinetik Konduktivitas Termal Fonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan konduktivitas kisi dari transport fonon dan membatasi hukum suhu yang dibahas pada pendekatan kinetik serta rezim suhu yang dinyatakan.</p>
  <details>
  <summary><h3>A. Penurunan kappa_L = (1/3) C_v v_g l dari teori kinetik gas fonon</h3></summary>
  <p><strong>Catatan:</strong> Turunkan bentuk konduktivitas kisi dengan menghubungkan fluks energi fonon, kapasitas panas volumetrik, kecepatan grup, dan lintasan bebas rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan kappa_L = (1/3) C_v v_g l dan menghitung nilainya dalam W m^-1 K^-1 dari tiga parameter transport.</p>
  <h4>Poin bahasan</h4><p>Untuk fonon isotropik dalam tiga dimensi, rata-rata komponen kuadrat kecepatan sepanjang arah gradien suhu adalah v_g^2/3. Dengan waktu relaksasi tau, lintasan bebas rata-rata l = v_g tau sehingga kappa_L = (1/3) C_v v_g^2 tau = (1/3) C_v v_g l (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_L adalah konduktivitas termal kisi (W m^-1 K^-1), C_v adalah kapasitas panas per volume (J m^-3 K^-1), v_g adalah kecepatan grup (m s^-1), l adalah lintasan bebas rata-rata (m), dan tau adalah waktu relaksasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_L = (1/3) C_v v_g l = (1/3) C_v v_g^2 tau. Langkah 1: hitung l = v_g tau. Langkah 2: substitusikan C_v, v_g, dan l ke kappa_L = C_v v_g l/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C_v = 2,4 × 10^6 J m^-3 K^-1, v_g = 4,0 × 10^3 m s^-1, dan l = 2,0 × 10^-8 m, diperoleh kappa_L = (2,4 × 10^6)(4,0 × 10^3)(2,0 × 10^-8)/3 = 64 W m^-1 K^-1. Latihan: jika l menjadi 1,0 × 10^-8 m dengan parameter lain tetap, hitung kappa_L. Jawaban: 32 W m^-1 K^-1.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penurunan kinetik fonon dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 2A menjadi dasar bagi 2B yang menguraikan faktor C_v dan bagi 2C yang membahas v_g.</p>
  <h4>Kesalahan umum</h4><p>Faktor 1/3 berasal dari perataan arah gerak fonon isotropik tiga dimensi dan tidak boleh dihilangkan atau diterapkan tanpa asumsi isotropi.</p>
  </details>
  <details>
  <summary><h3>B. Peran kapasitas panas per volume C_v terhadap suhu</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bagaimana populasi mode fonon yang terisi berubah terhadap suhu dan mengubah kapasitas panas per volume dalam batas Debye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan skala C_v ∝ T^3 pada suhu jauh di bawah suhu Debye dari pendekatan C_v ≈ 3 n k_B pada suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Dalam model Debye tiga dimensi, C_v berbanding T^3 ketika T jauh lebih kecil daripada suhu Debye, sedangkan pada suhu tinggi kapasitas panas mendekati batas Dulong-Petit per volume, 3 n k_B. Di sini n adalah kerapatan jumlah atom, sehingga bentuk batas tinggi tersebut berlaku untuk padatan dengan satu kontribusi tiga derajat kebebasan per atom (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>C_v adalah kapasitas panas pada volume tetap per satuan volume (J m^-3 K^-1), T adalah suhu termodinamik (K), n adalah kerapatan jumlah atom (m^-3), dan k_B adalah konstanta Boltzmann (J K^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu rendah, C_v = beta T^3 dengan beta = (12 pi^4/5) n k_B/theta_D^3; pada suhu tinggi, C_v ≈ 3 n k_B. Langkah 1: tentukan rezim suhu dengan membandingkan T terhadap theta_D. Langkah 2: gunakan hukum C_v yang sesuai untuk memperoleh kapasitas panas volumetrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5,00 × 10^28 m^-3 pada batas suhu tinggi, C_v ≈ 3 n k_B = 3(5,00 × 10^28)(1,380649 × 10^-23) = 2,07097 × 10^6 J m^-3 K^-1. Latihan: jika C_v = 1,60 × 10^5 J m^-3 K^-1 pada 200 K dan rezim T^3 berlaku, tentukan C_v pada 100 K. Jawaban: 2,00 × 10^4 J m^-3 K^-1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kapasitas panas kisi dalam pendekatan Debye dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 2B memasok faktor C_v pada persamaan 2A dan menjadi masukan bagi pembahasan v_g pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Batas C_v ≈ 3 n k_B tidak berlaku pada suhu jauh di bawah theta_D, ketika pembekuan mode fonon membuat C_v turun kira-kira sebanding T^3.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan grup rata-rata fonon v_g (kecepatan bunyi)</h3></summary>
  <p><strong>Catatan:</strong> Terangkan penggunaan kecepatan bunyi sebagai pendekatan kecepatan grup rata-rata fonon akustik, beserta asumsi dispersinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai v_g dalam bentuk kappa_L = (1/3) C_v v_g^2 tau dan memeriksa konsistensi satuan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Kecepatan grup didefinisikan sebagai v_g = d omega/dq, dengan omega frekuensi sudut dan q bilangan gelombang; pada bagian linear cabang akustik, nilainya mendekati kecepatan bunyi. Dalam pendekatan isotropik, kecepatan tersebut dipakai sebagai skala rata-rata untuk menghitung konduktivitas, meskipun kristal nyata dapat memiliki beberapa cabang dan kecepatan yang bergantung arah (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>v_g adalah kecepatan grup fonon (m s^-1), omega adalah frekuensi sudut (rad s^-1), q adalah bilangan gelombang (m^-1), dan tau adalah waktu relaksasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_g = d omega/dq; untuk dispersi akustik linear omega ≈ v_s q, maka v_g ≈ v_s. Langkah 1: ambil v_g dari kemiringan dispersi atau pendekatan kecepatan bunyi v_s. Langkah 2: hitung kappa_L = C_v v_g^2 tau/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan C_v = 2,00 × 10^6 J m^-3 K^-1, v_g = 5,00 × 10^3 m s^-1, dan tau = 1,00 × 10^-11 s, kappa_L = (2,00 × 10^6)(5,00 × 10^3)^2(1,00 × 10^-11)/3 = 1,6667 × 10^2 W m^-1 K^-1. Latihan: jika v_g turun menjadi 4,00 × 10^3 m s^-1 dan parameter lain tetap, hitung kappa_L. Jawaban: 1,0667 × 10^2 W m^-1 K^-1.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini membahas kecepatan fonon akustik rata-rata dalam model isotropik dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 2C memakai C_v dari 2B dan menyediakan v_g untuk pembahasan waktu relaksasi pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Kecepatan grup adalah turunan d omega/dq, bukan frekuensi sudut atau kecepatan fase, kecuali pada dispersi linear keduanya berimpit.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan waktu relaksasi tau terhadap suhu dan frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bahwa tau ditentukan oleh mekanisme hamburan dan dapat berubah terhadap suhu serta frekuensi fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tau dari laju hamburan model yang dinyatakan secara eksplisit dan mengaitkan perubahan tau dengan kappa_L.</p>
  <h4>Poin bahasan</h4><p>Laju hamburan total sering didekati dengan penjumlahan laju masing-masing mekanisme, 1/tau_total = jumlah_i 1/tau_i, yang merepresentasikan kaidah Matthiessen. Sebagai contoh model sederhana pada rentang tertentu, laju hamburan Umklapp dapat diparameterkan sebagai 1/tau = A omega^2 T; bentuk ini bukan hukum universal dan tidak menggantikan model spektral lengkap (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>tau adalah waktu relaksasi fonon (s), omega adalah frekuensi sudut (rad s^-1), T adalah suhu (K), A adalah koefisien model (s K^-1), dan 1/tau adalah laju hamburan (s^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model yang dinyatakan, 1/tau = A omega^2 T, sehingga tau = 1/(A omega^2 T). Langkah 1: hitung laju hamburan dengan memasukkan A, omega, dan T. Langkah 2: ambil kebalikan laju itu untuk memperoleh tau.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 1,00 × 10^-16 s K^-1, omega = 1,00 × 10^13 rad s^-1, dan T = 300 K, 1/tau = (1,00 × 10^-16)(1,00 × 10^13)^2(300) = 3,00 × 10^12 s^-1, sehingga tau = 3,33 × 10^-13 s. Latihan: pada omega dan A yang sama, hitung tau pada 600 K. Jawaban: 1,67 × 10^-13 s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengertian waktu relaksasi dan satu model laju hamburan yang dinyatakan, bukan pemodelan seluruh mekanisme material; heat transfer makroskopik Teknik Sipil dan resistivitas semikonduktor rinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Subbab 2D menggunakan v_g dari 2C dan menentukan tau yang masuk ke rumus 2A, sedangkan 2E membandingkan akibatnya terhadap suhu.</p>
  <h4>Kesalahan umum</h4><p>Menyebut tau sebagai konstanta universal keliru karena nilai dan ketergantungan frekuensi maupun suhunya bergantung pada mekanisme hamburan serta rentang berlakunya model.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan perilaku kappa_L pada suhu rendah (T^3) vs tinggi (1/T)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan hukum suhu konduktivitas kisi dengan menyatakan asumsi kapasitas panas dan mekanisme pembatas yang diperlukan pada tiap rezim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi rasio konduktivitas pada dua suhu dalam rezim T^3 atau 1/T dan menyebutkan asumsi yang mendasarinya.</p>
  <h4>Poin bahasan</h4><p>Pada suhu rendah, jika C_v ∝ T^3 dan lintasan bebas rata-rata dibatasi batas sampel sehingga hampir konstan, rumus kinetik memberi kappa_L ∝ T^3. Pada suhu tinggi, jika C_v mendekati konstan dan hamburan Umklapp membuat tau kira-kira berbanding 1/T, maka kappa_L kira-kira berbanding 1/T (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_L adalah konduktivitas termal kisi (W m^-1 K^-1), T adalah suhu (K), C_v adalah kapasitas panas per volume (J m^-3 K^-1), l adalah lintasan bebas rata-rata (m), dan tau adalah waktu relaksasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu rendah dengan l konstan: kappa_L(T_2)/kappa_L(T_1) = (T_2/T_1)^3. Suhu tinggi dengan C_v konstan dan tau ∝ 1/T: kappa_L(T_2)/kappa_L(T_1) = T_1/T_2. Langkah 1: identifikasi rezim serta asumsi pembatas hamburannya. Langkah 2: gunakan rasio hukum suhu yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rezim suhu rendah dengan l konstan, jika kappa_L(10 K) = 2,00 W m^-1 K^-1, maka kappa_L(20 K) = 2,00(20/10)^3 = 16,0 W m^-1 K^-1. Latihan: pada rezim suhu tinggi dengan kappa_L(300 K) = 12,0 W m^-1 K^-1 dan hukum 1/T berlaku, tentukan kappa_L(600 K). Jawaban: 6,00 W m^-1 K^-1.</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat ini berlaku pada asumsi rezim yang disebutkan dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 2E merangkum konsekuensi C_v dari 2B, v_g dari 2C, dan tau dari 2D melalui rumus kinetik 2A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum T^3 tanpa memastikan lintasan bebas rata-rata hampir konstan, atau hukum 1/T tanpa memastikan kapasitas panas telah mendekati konstan, dapat menghasilkan kesimpulan keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hamburan Normal (N) vs Umklapp (U)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kekekalan momentum kristal, perbedaan peran proses Normal dan Umklapp dalam relaksasi momentum fonon, serta kecenderungan laju hamburan Umklapp terhadap suhu.</p>
  <details>
  <summary><h3>A. Hukum kekekalan momentum kristal pada proses Normal (k1 + k2 = k3)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan syarat momentum kristal untuk tumbukan tiga fonon tanpa pertukaran vektor kisi resiprokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji kekekalan momentum kristal dan menghitung besar momentum kristal total dalam satu contoh satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Untuk proses Normal tiga fonon, vektor gelombang memenuhi k1 + k2 = k3, sementara kekekalan energi mensyaratkan hbar omega1 + hbar omega2 = hbar omega3 untuk proses penggabungan. Momentum kristal tiap fonon adalah hbar k, dengan k dalam zona Brillouin yang dipilih, sehingga jumlah momentum kristal sebelum dan sesudah tumbukan sama. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>k1, k2, dan k3 adalah vektor gelombang fonon dalam m^-1; hbar adalah konstanta Planck tereduksi dalam J s; omega adalah frekuensi sudut dalam rad s^-1; momentum kristal hbar k bersatuan kg m s^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>k1 + k2 = k3 dan hbar omega1 + hbar omega2 = hbar omega3. Langkah 1: jumlahkan komponen k1 dan k2. Langkah 2: bandingkan hasilnya dengan k3 dan, untuk tumbukan yang diizinkan, periksa pula kesetaraan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil k1 = 2,00 x 10^9 m^-1 dan k2 = 3,00 x 10^9 m^-1 pada arah yang sama; proses Normal mensyaratkan k3 = 5,00 x 10^9 m^-1. Momentum kristal totalnya hbar(k1 + k2) = 5,27286 x 10^-25 kg m s^-1. Latihan: jika k1 = 1,50 x 10^9 m^-1 dan k2 = 2,50 x 10^9 m^-1, tentukan k3. (Jawaban: 4,00 x 10^9 m^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas syarat kinematika tumbukan fonon, bukan perhitungan dispersi fonon lengkap pada kisi tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab 3A menjadi dasar bagi 3B, yang menafsirkan dampak kekekalan momentum pada resistensi termal.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekekalan momentum kristal pada proses Normal dengan kekekalan momentum mekanik total benda tanpa memperhatikan sifat momentum kristal.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa proses Normal tidak langsung menimbulkan resistensi termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tumbukan yang mempertahankan momentum kristal total dari mekanisme yang merelaksasikan aliran momentum fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan dengan perhitungan bahwa tumbukan Normal tidak mengubah jumlah momentum kristal fonon dalam contoh yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Karena k1 + k2 = k3 pada proses Normal, tumbukan tersebut tidak langsung menghilangkan momentum kristal total yang membawa aliran panas. Proses Normal dapat mengubah distribusi fonon dan berperan dalam rezim hidrodinamik, tetapi resistensi termal memerlukan mekanisme relaksasi momentum seperti Umklapp, hamburan batas, atau cacat. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah jumlah momentum kristal fonon dalam kg m s^-1; delta P adalah perubahan momentum kristal akibat satu tumbukan dalam kg m s^-1; k adalah vektor gelombang dalam m^-1; hbar bersatuan J s.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta P = hbar(k3 - k1 - k2) = 0 untuk proses Normal. Langkah 1: hitung k3 - k1 - k2. Langkah 2: kalikan hasilnya dengan hbar untuk memperoleh perubahan momentum kristal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k1 = 2,00 x 10^9 m^-1, k2 = 3,00 x 10^9 m^-1, dan k3 = 5,00 x 10^9 m^-1, delta k = 5,00 x 10^9 - 2,00 x 10^9 - 3,00 x 10^9 = 0 m^-1, sehingga delta P = 0 kg m s^-1. Latihan: hitung delta P jika k1 = 1,00 x 10^9 m^-1, k2 = 2,00 x 10^9 m^-1, dan k3 = 3,00 x 10^9 m^-1. (Jawaban: 0 kg m s^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan peran momentum fonon dalam resistensi termal, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 3B membangun alasan fisik untuk 3C, yang memperkenalkan proses Umklapp sebagai mekanisme perubahan momentum kristal fonon.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap tumbukan Normal merelaksasikan momentum kristal total hanya karena tumbukan itu mengubah arah atau jumlah fonon.</p>
  </details>
  <details>
  <summary><h3>C. Proses Umklapp dengan vektor kisi resiprokal G (k1 + k2 = k3 + G)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa proses Umklapp mengubah jumlah vektor gelombang fonon sebesar vektor kisi resiprokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung vektor G dan memeriksa apakah hasil k3 berada dalam zona Brillouin pertama pada contoh satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Pada proses Umklapp, k1 + k2 = k3 + G, dengan G vektor kisi resiprokal bukan nol, sehingga jumlah vektor gelombang fonon tidak kekal dalam representasi zona Brillouin pertama. Untuk kisi satu dimensi dengan jarak kisi a, vektor kisi resiprokal terkecil memiliki besar 2 pi/a dan satuan m^-1. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>k1, k2, dan k3 adalah vektor gelombang fonon dalam m^-1; G adalah vektor kisi resiprokal dalam m^-1; a adalah konstanta kisi dalam m; zona Brillouin pertama satu dimensi membentang dari -pi/a sampai pi/a.</p>
  <h4>Rumus &amp; prosedur</h4><p>k1 + k2 = k3 + G dan G = 2 pi/a untuk vektor kisi resiprokal terkecil satu dimensi. Langkah 1: hitung G dari konstanta kisi a. Langkah 2: hitung k3 = k1 + k2 - G, lalu uji apakah k3 berada dalam zona Brillouin pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil a = 0,500 nm = 5,00 x 10^-10 m, k1 = 8,00 x 10^9 m^-1, dan k2 = 7,00 x 10^9 m^-1. Maka G = 2 pi/a = 1,25664 x 10^10 m^-1 dan k3 = 1,500 x 10^10 - 1,25664 x 10^10 = 2,43363 x 10^9 m^-1; nilai ini berada dalam zona pertama, yang batasnya ±6,28319 x 10^9 m^-1. Latihan: untuk kisi dengan a yang sama dan G positif yang sama, hitung k3 jika k1 + k2 = 1,400 x 10^10 m^-1. (Jawaban: 1,43363 x 10^9 m^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi contoh pada kisi satu dimensi dan tidak membahas struktur zona Brillouin tiga dimensi secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 3C menerapkan perbedaan kinematika yang diperkenalkan pada 3A dan 3B, lalu menjadi landasan 3D tentang penekanan Umklapp pada suhu rendah.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan G dari persamaan Umklapp atau menggunakan tanda G yang tidak konsisten saat menghitung k3.</p>
  </details>
  <details>
  <summary><h3>D. Pembekuan eksponensial hamburan Umklapp di bawah suhu Debye</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penurunan laju Umklapp pada suhu rendah melalui faktor eksponensial dalam model pendekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor eksponensial dan membandingkan laju model Umklapp pada dua suhu tertentu.</p>
  <h4>Poin bahasan</h4><p>Dalam model pendekatan, laju hamburan Umklapp dapat ditulis sebagai Gamma_U = A T exp[-Theta_D/(bT)], dengan A dan b bergantung pada model serta material. Saat T jauh di bawah Theta_D, faktor eksponensial menekan laju Umklapp secara kuat; bentuk ini merupakan model rezim suhu rendah, bukan hukum universal untuk semua bahan dan frekuensi. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Gamma_U adalah laju hamburan dalam s^-1; A adalah konstanta model dalam s^-1 K^-1; T adalah suhu dalam K; Theta_D adalah suhu Debye dalam K; b adalah konstanta model tanpa satuan; exp adalah fungsi eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gamma_U(T) = A T exp[-Theta_D/(bT)]. Langkah 1: hitung x = Theta_D/(bT) dan faktor exp(-x). Langkah 2: kalikan faktor tersebut dengan A T; untuk membandingkan dua suhu, hitung rasio laju dari persamaan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan model dengan b = 3 dan Theta_D = 300 K. Pada T = 100 K, faktor eksponensialnya exp[-300/(3 x 100)] = exp(-1) = 0,367879; dibandingkan dengan T = 300 K, rasio lajunya adalah Gamma_U(100)/Gamma_U(300) = (100/300) x exp(-1)/exp(-1/3) = 0,122626. Latihan: hitung faktor eksponensial pada T = 50 K untuk nilai Theta_D dan b yang sama. (Jawaban: exp(-2) = 0,135335.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas faktor suhu dalam model laju Umklapp dan tidak menghitung integral hamburan penuh atau heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 3D menjelaskan pengurangan laju Umklapp dari proses pada 3C dan menyiapkan pembahasan rezim suhu tinggi pada 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk eksponensial dengan b tertentu sebagai hukum universal tanpa menyebut bahwa b dan prefaktornya bergantung pada model.</p>
  </details>
  <details>
  <summary><h3>E. Hukum T^-1 pada rezim suhu tinggi akibat kepadatan fonon termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan pertambahan fonon termal pada suhu tinggi dengan laju Umklapp yang meningkat dan waktu hidup fonon yang menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan waktu hidup fonon ketika laju hamburan berbanding lurus dengan suhu dalam rezim yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada suhu tinggi, ketika populasi fonon termal meningkat sebanding dengan T dalam pendekatan klasik, laju Umklapp untuk mode tertentu sering diperkirakan berbanding lurus dengan T. Karena waktu hidup tau_U = 1/Gamma_U, model tersebut menghasilkan tau_U berbanding terbalik dengan T; konsekuensi terhadap konduktivitas keseluruhan tetap bergantung pada dispersi dan mekanisme hamburan lain. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam K; Gamma_U adalah laju hamburan Umklapp dalam s^-1; tau_U adalah waktu hidup fonon dalam s; C adalah konstanta proporsionalitas dalam s^-1 K^-1 untuk model Gamma_U = C T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gamma_U = C T dan tau_U = 1/Gamma_U = 1/(C T), sehingga tau_U berbanding terbalik dengan T. Langkah 1: gunakan laju pada suhu acuan untuk memperoleh C = Gamma_U/T. Langkah 2: hitung laju pada suhu baru dan ambil kebalikannya untuk memperoleh tau_U.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu mode fonon, misalkan Gamma_U = 2,00 x 10^10 s^-1 pada T = 300 K, sehingga C = 6,66667 x 10^7 s^-1 K^-1. Pada T = 600 K, model memberi Gamma_U = 4,00 x 10^10 s^-1 dan tau_U = 1/Gamma_U = 2,50 x 10^-11 s = 25,0 ps; pada 300 K, tau_U = 50,0 ps. Latihan: jika suhu naik dari 300 K menjadi 900 K dengan model yang sama, berapa waktu hidupnya? (Jawaban: 16,7 ps.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penskalaan laju dan waktu hidup fonon dalam model suhu tinggi, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 3E melengkapi 3D dengan rezim suhu tinggi dan menutup pembahasan perbandingan kecenderungan hamburan Umklapp terhadap suhu.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa tau_U berbanding lurus dengan T ketika laju Gamma_U berbanding lurus dengan T, padahal tau_U adalah kebalikan laju.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hamburan Fonon oleh Batas, Cacat Titik, dan Isotop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme hamburan fonon oleh permukaan, batas butir, cacat titik, dan variasi isotop, serta penggabungan lajunya untuk memperkirakan konduktivitas kisi.</p>
  <details>
  <summary><h3>A. Hamburan batas (Casimir) yang mendominasi pada suhu sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hamburan fonon pada batas spesimen dalam pendekatan batas difus Casimir, terutama ketika hamburan intrinsik melemah pada suhu sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu relaksasi dan panjang lintasan bebas rata-rata akibat batas dari ukuran karakteristik dan kecepatan fonon.</p>
  <h4>Poin bahasan</h4><p>Untuk batas difus, lintasan bebas rata-rata fonon dibatasi oleh ukuran karakteristik spesimen L, sehingga laju hamburan batas mendekati v/L. Ketika kontribusi hamburan fonon-fonon melemah pada suhu rendah, batas dapat menjadi pembatas utama lintasan bebas dan konduktivitas kisi. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah kecepatan fonon dalam m/s, L adalah ukuran karakteristik dalam m, τB adalah waktu relaksasi hamburan batas dalam s, dan ℓB adalah lintasan bebas rata-rata dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>τB⁻¹ = v/L dan ℓB = vτB = L. Langkah 1: masukkan v dan L untuk memperoleh τB = L/v. Langkah 2: hitung ℓB = vτB dan periksa bahwa hasilnya sama dengan L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk v = 5.000 m/s dan L = 1,0 mm = 1,0 × 10⁻³ m, τB = 1,0 × 10⁻³/5.000 = 2,0 × 10⁻⁷ s dan ℓB = 1,0 mm. Latihan: jika L = 0,50 mm dengan v tetap, tentukan τB (Jawaban: 1,0 × 10⁻⁷ s).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan mekanisme hamburan dan menjadi dasar bagi subbab 4B tentang ukuran butir.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyatakan τB bertambah ketika L diperkecil, padahal τB = L/v sehingga justru berkurang.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh ukuran butir/kristal D terhadap batas kappa_L</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan batas konduktivitas kisi ketika batas butir membatasi lintasan bebas fonon hingga ukuran butir D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas konduktivitas kisi dari kapasitas kalor volumetrik, kecepatan fonon, dan ukuran butir.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kinetik isotropik, κL = Cv vℓ/3, dengan Cv kapasitas kalor per volume. Jika hamburan batas membatasi ℓ hingga sekitar D, maka κL tidak melampaui perkiraan Cv vD/3 dalam pendekatan tersebut. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>κL adalah konduktivitas kisi dalam W/(m·K), Cv adalah kapasitas kalor volumetrik dalam J/(m³·K), v adalah kecepatan fonon dalam m/s, ℓ adalah lintasan bebas rata-rata dalam m, dan D adalah ukuran butir dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>κL ≈ Cv vℓ/3 dan untuk batas butir ℓ ≈ D, sehingga κL,batas ≈ Cv vD/3. Langkah 1: ubah D ke meter dan tentukan Cv serta v. Langkah 2: kalikan Cv, v, dan D, lalu bagi hasilnya dengan 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Cv = 1,5 × 10⁶ J/(m³·K), v = 4.000 m/s, dan D = 1,0 μm = 1,0 × 10⁻⁶ m, κL,batas ≈ (1,5 × 10⁶ × 4.000 × 1,0 × 10⁻⁶)/3 = 2.000 W/(m·K). Latihan: hitung batas untuk D = 0,50 μm dengan nilai Cv dan v yang sama (Jawaban: 1.000 W/(m·K)).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 4B menerapkan pembatasan lintasan bebas dari 4A pada ukuran butir dan mengantar ke hamburan cacat titik pada 4C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai D dalam mikrometer tanpa mengubahnya ke meter ketika menghitung κL dalam SI.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Rayleigh oleh cacat titik dan impuritas massa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan ketergantungan frekuensi hamburan Rayleigh akibat variasi massa lokal dari cacat titik atau impuritas substitusional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan perubahan laju hamburan Rayleigh ketika frekuensi fonon berubah, dengan parameter cacat dianggap tetap.</p>
  <h4>Poin bahasan</h4><p>Untuk hamburan Rayleigh oleh gangguan massa yang bersifat lemah, laju hamburan berbanding lurus dengan parameter variasi massa Γ dan pangkat empat frekuensi sudut ω. Karena itu, pelipatan ω meningkatkan laju hamburan enam belas kali jika Γ dan kondisi material tidak berubah. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>τR adalah waktu relaksasi Rayleigh dalam s, Γ adalah parameter tak berdimensi variasi massa, ω adalah frekuensi sudut dalam rad/s, dan A adalah koefisien material dalam s³, sehingga Aω⁴ berdimensi s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>τR⁻¹ = AΓω⁴, dengan A ditetapkan oleh material dan model hamburan. Langkah 1: tulis rasio laju sebagai τR,2⁻¹/τR,1⁻¹ = (ω2/ω1)⁴ jika A dan Γ tetap. Langkah 2: kalikan laju awal dengan rasio tersebut untuk memperoleh laju baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju hamburan Rayleigh pada frekuensi sudut ω1 adalah 1,0 × 10⁶ s⁻¹, pada ω2 = 2ω1 lajunya menjadi 1,0 × 10⁶ × 2⁴ = 1,6 × 10⁷ s⁻¹. Latihan: tentukan laju jika ω2 = 3ω1 dengan laju awal yang sama (Jawaban: 8,1 × 10⁷ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 4C memperluas hamburan batas pada 4A dan 4B ke hamburan oleh cacat titik, lalu mengantar ke variasi isotop pada 4D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap laju Rayleigh berbanding lurus dengan ω, bukan dengan ω⁴.</p>
  </details>
  <details>
  <summary><h3>D. Dampak campuran isotop alami pada intan dan silikon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan distribusi massa isotop alami dengan variasi massa yang menghamburkan fonon pada intan dan silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter variasi massa dari fraksi isotop dan menjelaskan mengapa campuran isotop alami menambah hamburan fonon.</p>
  <h4>Poin bahasan</h4><p>Parameter variasi massa isotop dapat dinyatakan sebagai Γ = Σi fi(1 − Mi/M̄)², dengan fi fraksi isotop, Mi massa isotop, dan M̄ massa rata-rata. Campuran isotop alami pada intan dan silikon menghasilkan variasi massa, sedangkan bahan yang diperkaya menjadi satu isotop mengurangi kontribusi hamburan isotop. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>fi adalah fraksi isotop tak berdimensi dengan jumlah 1, Mi dan M̄ adalah massa isotop dan massa rata-rata dalam kg atau satuan massa atom yang konsisten, dan Γ adalah parameter tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>M̄ = Σi fiMi dan Γ = Σi fi(1 − Mi/M̄)². Langkah 1: hitung M̄ dari fraksi dan massa semua isotop. Langkah 2: hitung setiap suku fi(1 − Mi/M̄)² dan jumlahkan untuk memperoleh Γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai pendekatan untuk intan alami, gunakan fraksi ¹²C = 0,9893 dan ¹³C = 0,0107 dengan massa masing-masing 12 u dan 13 u. M̄ = 0,9893 × 12 + 0,0107 × 13 = 12,0107 u dan Γ = 0,9893(1 − 12/12,0107)² + 0,0107(1 − 13/12,0107)² ≈ 7,34 × 10⁻⁵; silikon alami juga memiliki campuran isotop yang menimbulkan variasi massa dan hamburan isotop. Latihan: hitung Γ untuk campuran dua isotop bermassa 10 u dan 12 u dengan fraksi masing-masing 0,50 (Jawaban: 8,26 × 10⁻³).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 4D menerapkan hamburan Rayleigh pada 4C secara khusus pada variasi isotop intan dan silikon, lalu mengantar ke penjumlahan laju pada 4E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai massa isotop dalam satuan berbeda di dalam rasio Mi/M̄.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Matthiessen untuk menjumlahkan laju hamburan total</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penjumlahan laju hamburan batas, cacat, dan isotop sebagai pendekatan untuk memperoleh waktu relaksasi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu relaksasi total dari beberapa laju hamburan independen yang dinyatakan dalam s⁻¹.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan Matthiessen, laju hamburan total adalah jumlah laju tiap mekanisme, yaitu τtotal⁻¹ = Σj τj⁻¹. Pendekatan ini mengandaikan mekanisme dapat diperlakukan sebagai kontribusi independen dan hasilnya digunakan sebagai pendekatan dalam model transport fonon. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>τtotal adalah waktu relaksasi total dalam s, τj adalah waktu relaksasi mekanisme ke-j dalam s, dan τj⁻¹ adalah laju hamburan mekanisme tersebut dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>τtotal⁻¹ = τB⁻¹ + τcacat⁻¹ + τisotop⁻¹. Langkah 1: jumlahkan semua laju dalam s⁻¹, bukan waktu relaksasinya. Langkah 2: ambil kebalikan jumlah tersebut untuk memperoleh τtotal dalam s.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika τB⁻¹ = 2,0 × 10⁶ s⁻¹, τcacat⁻¹ = 3,0 × 10⁶ s⁻¹, dan τisotop⁻¹ = 1,0 × 10⁶ s⁻¹, maka τtotal⁻¹ = 6,0 × 10⁶ s⁻¹ dan τtotal = 1/(6,0 × 10⁶) = 1,67 × 10⁻⁷ s. Latihan: tambahkan laju fonon-fonon 2,0 × 10⁶ s⁻¹ pada kasus tersebut (Jawaban: τtotal = 1,25 × 10⁻⁷ s).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 4E merangkum laju hamburan yang diperkenalkan pada 4A, 4B, 4C, dan 4D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menjumlahkan τj secara langsung, karena aturan Matthiessen menjumlahkan laju τj⁻¹.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Model Callaway dan Spektrum Frekuensi Fonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan spektrum fonon, waktu relaksasi, dan dispersi dengan konduktivitas termal kisi, tanpa menguraikan model transpor panas makroskopik atau resistivitas semikonduktor secara rinci.</p>
  <details>
  <summary><h3>A. Formulasi integral konduktivitas termal berbasis waktu relaksasi tau(omega)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk spektral konduktivitas termal dalam pendekatan waktu relaksasi dan menetapkan arti setiap faktor dalam integralnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung konduktivitas termal dari kapasitas panas volumetrik, kecepatan grup, dan waktu relaksasi pada satu frekuensi atau rentang frekuensi.</p>
  <h4>Poin bahasan</h4><p>Untuk medium isotropik dalam pendekatan waktu relaksasi, konduktivitas termal kisi ditulis sebagai integral atas frekuensi yang membobot kapasitas panas, kuadrat kecepatan grup, dan waktu relaksasi. Jika D(omega) adalah rapat keadaan fonon per volume per frekuensi sudut, integral menjumlahkan kontribusi seluruh cabang dan polarisasi fonon. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>k adalah konduktivitas termal (W m^-1 K^-1); omega frekuensi sudut (rad s^-1); C(omega) kapasitas panas volumetrik spektral (J m^-3 K^-1 per rad s^-1); D(omega) rapat keadaan; v_g kecepatan grup (m s^-1); tau(omega) waktu relaksasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>k = (1/3) integral_0^infinity C_mode(omega) v_g(omega)^2 tau(omega) D(omega) d omega. Langkah 1: hitung C_mode(omega) untuk setiap mode pada suhu yang ditinjau. Langkah 2: kalikan dengan D(omega), v_g^2, dan tau, lalu integralkan; untuk satu kelompok mode dengan C_v total, gunakan k = C_v v_g^2 tau / 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pendekatan satu kelompok mode dengan C_v = 1,50 × 10^6 J m^-3 K^-1, v_g = 3,00 × 10^3 m s^-1, dan tau = 1,00 × 10^-11 s, diperoleh k = (1/3)(1,50 × 10^6)(3,00 × 10^3)^2(1,00 × 10^-11) = 45,0 W m^-1 K^-1. Latihan: jika tau menjadi 2,00 × 10^-11 s dengan besaran lain tetap, tentukan k. (Jawaban: 90,0 W m^-1 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada konduktivitas kisi dalam pendekatan waktu relaksasi dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 5A menyediakan formulasi spektral yang digunakan untuk membandingkan kontribusi mode pada subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghilangkan faktor 1/3 pada model isotropik atau memakai rapat keadaan per volume bersama kapasitas panas yang sudah mencakup rapat keadaan.</p>
  </details>
  <details>
  <summary><h3>B. Peran kontribusi mode akustik vs optik terhadap transpor panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kontribusi cabang akustik dan optik berdasarkan kapasitas panas, kecepatan grup, serta waktu relaksasi, bukan berdasarkan banyaknya cabang saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan membandingkan kontribusi konduktivitas termal akustik dan optik dari parameter mode yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Cabang akustik umumnya memiliki kecepatan grup besar di sekitar pusat zona Brillouin sehingga dapat memberi kontribusi besar meskipun jumlah cabangnya terbatas. Cabang optik tidak otomatis mengabaikan transpor panas, tetapi kecepatan grup yang kecil atau waktu relaksasi pendek dapat mengurangi kontribusinya. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>k_a dan k_o adalah kontribusi konduktivitas termal akustik dan optik (W m^-1 K^-1); C_v,a dan C_v,o adalah kapasitas panas volumetrik masing-masing kelompok (J m^-3 K^-1); v_g adalah kecepatan grup (m s^-1); tau adalah waktu relaksasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>k_j = C_v,j v_g,j^2 tau_j / 3 untuk j = a atau o pada pendekatan satu kelompok isotropik. Langkah 1: masukkan C_v, v_g, dan tau untuk tiap kelompok ke persamaan. Langkah 2: hitung k_a dan k_o secara terpisah, lalu bandingkan rasio k_o/k_a dan jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil C_v,a = 1,00 × 10^6 J m^-3 K^-1, v_g,a = 4,00 × 10^3 m s^-1, tau_a = 1,00 × 10^-11 s, serta C_v,o = 0,50 × 10^6 J m^-3 K^-1, v_g,o = 1,00 × 10^3 m s^-1, tau_o = 2,00 × 10^-11 s. Hasilnya k_a = 53,3 W m^-1 K^-1 dan k_o = 3,33 W m^-1 K^-1, sehingga k_o/k_a = 0,0625 dan jumlah kontribusinya 56,7 W m^-1 K^-1. Latihan: jika tau_o menjadi 4,00 × 10^-11 s, hitung k_o. (Jawaban: 6,67 W m^-1 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada kontribusi mode fonon dalam pendekatan isotropik dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 5B menerapkan integral pada subbab 5A dan menjadi dasar untuk menilai perubahan spektrum akibat celah fonon pada subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan bahwa semua mode optik tidak menghantarkan panas hanya karena frekuensinya lebih tinggi daripada mode akustik.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh celah energi fonon (phonon bandgap) pada kristal majemuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana celah spektrum fonon pada kristal majemuk dapat mengubah ketersediaan mode dan kanal hamburan, tanpa menganggap celah sebagai penyebab tunggal penurunan konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi rentang frekuensi yang tidak memiliki mode dan menghitung perubahan kontribusi spektral jika kontribusi pada rentang tersebut diketahui.</p>
  <h4>Poin bahasan</h4><p>Dalam kristal majemuk, massa dan ikatan yang berbeda dapat menghasilkan cabang akustik dan optik yang terpisah oleh rentang frekuensi tanpa mode propagasi. Dampak celah terhadap konduktivitas bergantung pada spektrum kecepatan grup dan waktu relaksasi serta pada hamburan antarmode, sehingga celah tidak menentukan besar perubahan k dengan sendirinya. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Celah fonon adalah rentang frekuensi tanpa keadaan fonon propagatif dalam dispersi; omega adalah frekuensi sudut (rad s^-1); k adalah konduktivitas termal (W m^-1 K^-1); k_gap adalah kontribusi integral dari rentang yang ditentukan (W m^-1 K^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>k = (1/3) integral C_mode(omega) v_g(omega)^2 tau(omega) D(omega) d omega, dengan integrand nol pada rentang celah jika D(omega) = 0. Langkah 1: tandai batas rentang celah pada spektrum dan pisahkan integral ke rentang di bawah, dalam, dan di atas celah. Langkah 2: jumlahkan kontribusi rentang yang memiliki keadaan fonon; jangan mengurangi kontribusi tambahan di luar celah tanpa data hamburan atau dispersi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model spektral hipotetis, integral kontribusi di bawah celah 4,0 × 10^12 rad s^-1 bernilai 24 W m^-1 K^-1, kontribusi di atas celah bernilai 16 W m^-1 K^-1, dan D(omega) = 0 di dalam celah. Maka k = 24 + 16 = 40 W m^-1 K^-1; jika model tanpa celah memiliki tambahan kontribusi 6 W m^-1 K^-1 pada rentang itu, selisih langsungnya 6 W m^-1 K^-1, tanpa menghitung perubahan hamburan di luar rentang. Latihan: jika kontribusi di bawah dan di atas celah masing-masing 20 dan 12 W m^-1 K^-1 serta D = 0 di celah, hitung k. (Jawaban: 32 W m^-1 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengaruh spektrum dan integral fonon, tidak membahas prediksi kuantitatif hamburan antarmode tanpa parameter bahan, heat transfer makroskopik Teknik Sipil, maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 5C memperluas pembobotan spektral pada 5A dan menyiapkan interpretasi frekuensi dominan pada subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan hilangnya keadaan fonon di dalam celah dengan hilangnya seluruh transpor panas pada frekuensi di luar celah.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir frekuensi fonon dominan pembawa panas pada suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara praktis menemukan frekuensi dominan dari spektrum kontribusi termal pada suhu tertentu, dengan menegaskan bahwa nilainya bergantung pada bahan dan ukuran spektral yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih frekuensi dengan kontribusi spektral terbesar dari data berbin dan membedakan frekuensi puncak dari frekuensi rata-rata.</p>
  <h4>Poin bahasan</h4><p>Frekuensi dominan untuk konduktivitas termal ditentukan oleh puncak integrand spektral yang mencakup kapasitas panas, kecepatan grup, waktu relaksasi, dan rapat keadaan. Skala energi termal k_B T hanya memberi pemeriksaan skala, bukan penentu tunggal frekuensi pembawa panas karena tau dan dispersi juga bergantung pada frekuensi. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>omega adalah frekuensi sudut (rad s^-1); f = omega/(2 pi) adalah frekuensi (Hz); S(f) adalah kontribusi konduktivitas per satuan frekuensi (W m^-1 K^-1 Hz^-1); T adalah suhu (K); k_B adalah konstanta Boltzmann (J K^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>S(f) = (1/3) C_mode(f) v_g(f)^2 tau(f) D_f(f), dengan k = integral S(f) df. Langkah 1: hitung atau baca S(f) pada tiap bin frekuensi untuk suhu yang ditentukan. Langkah 2: pilih bin dengan S(f) terbesar sebagai taksiran frekuensi puncak dan, bila diperlukan, hitung frekuensi rata-rata berbobot sebagai integral f S(f) df dibagi k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 300 K, data ilustratif memberikan S(f) = 2, 5, 9, 6, dan 3 W m^-1 K^-1 THz^-1 untuk bin berpusat pada 0,5; 1,0; 1,5; 2,0; dan 2,5 THz. Bin puncaknya berada pada 1,5 THz. Untuk pemeriksaan skala, h f/(k_B T) pada 1,5 THz adalah 0,240, menggunakan h = 6,62607015 × 10^-34 J s dan k_B = 1,380649 × 10^-23 J K^-1. Latihan: jika nilai pada bin 2,0 THz naik menjadi 11 dengan nilai lain tetap, tentukan bin puncak. (Jawaban: 2,0 THz.)</p>
  <h4>Batas Cakupan</h4><p>Taksiran dibatasi pada penentuan puncak dari spektrum yang tersedia dan tidak menyatakan satu frekuensi dominan universal untuk semua bahan, heat transfer makroskopik Teknik Sipil, atau resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 5D menggunakan fungsi spektral dari 5A dan menjadi landasan untuk menentukan kapan model Debye perlu dikoreksi pada subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menetapkan frekuensi dominan hanya dari syarat h f kira-kira sama dengan k_B T tanpa memeriksa faktor kecepatan grup dan waktu relaksasi.</p>
  </details>
  <details>
  <summary><h3>E. Kapan pendekatan Debye sederhana perlu dikoreksi dengan dispersi nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi kriteria penggunaan dispersi fonon nyata ketika asumsi kecepatan bunyi konstan dan hubungan linear Debye tidak memadai untuk rentang frekuensi yang menyumbang pada konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali penyimpangan Debye yang relevan dan menghitung perubahan konduktivitas pada data spektral sederhana setelah koreksi dispersi.</p>
  <h4>Poin bahasan</h4><p>Model Debye mengidealkan cabang akustik sebagai linear hingga batas frekuensi tertentu dan tidak merepresentasikan seluruh cabang optik maupun kelengkungan dispersi di zona Brillouin. Koreksi dispersi nyata diperlukan ketika rentang pembawa panas mencakup kelengkungan kuat, perubahan kecepatan grup, banyak cabang, atau celah spektrum yang memengaruhi integral konduktivitas. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>Dispersi adalah hubungan omega(q) antara frekuensi sudut omega (rad s^-1) dan vektor gelombang q (m^-1); v_g = d omega/dq adalah kecepatan grup (m s^-1); k_D dan k_real adalah konduktivitas dari model Debye dan dispersi nyata (W m^-1 K^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_g(q) = d omega(q)/dq dan k = (1/3) integral C_mode(omega) v_g(omega)^2 tau(omega) D(omega) d omega. Langkah 1: bandingkan v_g dan D dari model Debye dengan hasil dispersi nyata pada rentang frekuensi dominan. Langkah 2: masukkan nilai nyata ke integral dan hitung rasio k_real/k_D untuk mengukur dampak koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kontribusi spektral yang sama, anggap model Debye memakai v_g = 4,00 × 10^3 m s^-1 sedangkan dispersi nyata memberi 3,00 × 10^3 m s^-1, dengan C_v dan tau tetap. Karena k sebanding dengan v_g^2, jika k_D = 80,0 W m^-1 K^-1 maka k_real = 80,0(3,00/4,00)^2 = 45,0 W m^-1 K^-1. Latihan: jika v_g nyata 3,60 × 10^3 m s^-1 dengan parameter lain tetap, hitung k_real. (Jawaban: 64,8 W m^-1 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada koreksi dispersi dalam integral konduktivitas fonon dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 5E menggunakan taksiran rentang pembawa panas dari 5D dan menutup rangkaian model spektral yang diawali pada 5A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengoreksi frekuensi Debye tetapi tetap memakai kecepatan grup konstan setelah dispersi nyata menunjukkan kemiringan cabang yang berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konduktivitas Termal Elektronik dan Hukum Wiedemann-Franz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan transportasi panas oleh elektron dan muatan listrik pada logam serta paduan, termasuk batas penerapan Hukum Wiedemann-Franz dan implikasinya bagi termoelektrik.</p>
  <details>
  <summary><h3>A. Hubungan κe/(σT) = L0 (bilangan Lorenz)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan antara konduktivitas termal elektronik, konduktivitas listrik, dan suhu dalam pendekatan Hukum Wiedemann-Franz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung κe dari σ, T, dan L0 serta menyatakan satuan setiap besaran dengan benar.</p>
  <h4>Poin bahasan</h4><p>Untuk logam dalam pendekatan elektron bebas dengan hamburan elastis, rasio κe/(σT) bernilai mendekati bilangan Lorenz L0. Hubungan ini menyangkut kontribusi elektronik κe, bukan otomatis seluruh konduktivitas termal κ suatu bahan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>κe adalah konduktivitas termal elektronik dalam W m^-1 K^-1, σ adalah konduktivitas listrik dalam S m^-1, T adalah suhu absolut dalam K, dan L0 adalah bilangan Lorenz dalam W Ω K^-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>κe/(σT) = L0, sehingga κe = L0σT. Langkah 1: masukkan σ dan T dalam satuan SI; langkah 2: kalikan keduanya dengan L0 untuk memperoleh κe dalam W m^-1 K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ = 1,00 × 10^7 S m^-1 dan T = 300 K, κe = (2,44 × 10^-8)(1,00 × 10^7)(300) = 73,2 W m^-1 K^-1. Jawaban: κe = 73,2 W m^-1 K^-1. Latihan: hitung κe jika σ = 2,00 × 10^6 S m^-1 pada 300 K. (Jawaban: 14,64 W m^-1 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada hubungan transportasi elektron dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 6A memperkenalkan rasio Lorenz yang digunakan untuk menetapkan nilai teoretisnya pada 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan κ total sebagai κe tanpa mengurangi kontribusi kisi akan melebihkan rasio Lorenz pada bahan dengan konduktivitas kisi yang berarti.</p>
  </details>
  <details>
  <summary><h3>B. Nilai konstanta Lorenz teoretis L0 = 2,44 × 10^-8 W Ω K^-2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan nilai Sommerfeld untuk bilangan Lorenz serta penggunaannya dalam estimasi konduktivitas termal elektronik logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung L0 dari konstanta Boltzmann dan muatan elektron serta menggunakannya untuk memperoleh κe.</p>
  <h4>Poin bahasan</h4><p>Dalam model elektron bebas terdegenerasi dengan hamburan elastis, nilai Sommerfeld adalah L0 = (π²/3)(kB/e)². Nilainya sekitar 2,44 × 10^-8 W Ω K^-2 dan merupakan nilai acuan, bukan nilai universal bagi semua bahan dan kondisi (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>L0 adalah bilangan Lorenz teoretis dalam W Ω K^-2, kB adalah konstanta Boltzmann dalam J K^-1, dan e adalah besar muatan elektron dalam C.</p>
  <h4>Rumus &amp; prosedur</h4><p>L0 = (π²/3)(kB/e)² ≈ 2,44 × 10^-8 W Ω K^-2. Langkah 1: gunakan kB = 1,380649 × 10^-23 J K^-1 dan e = 1,602176634 × 10^-19 C; langkah 2: substitusikan ke rumus untuk memperoleh L0, lalu gunakan κe = L0σT bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ = 5,00 × 10^6 S m^-1 dan T = 300 K, κe = (2,44 × 10^-8)(5,00 × 10^6)(300) = 36,6 W m^-1 K^-1, dengan pembulatan tiga angka penting. Jawaban: κe = 36,6 W m^-1 K^-1. Latihan: hitung κe pada σ = 1,00 × 10^6 S m^-1 dan T = 400 K. (Jawaban: 9,76 W m^-1 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas nilai Sommerfeld dan pemakaiannya pada logam, bukan heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 6B menetapkan nilai acuan L0 dari hubungan yang diperkenalkan pada 6A sebelum penerapannya untuk pemisahan kontribusi pada 6C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang umum ialah menuliskan satuan L0 sebagai W m^-1 K^-2, padahal satuan yang benar adalah W Ω K^-2.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan kontribusi κe dan κL pada logam dan paduan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan konduktivitas listrik dan bilangan Lorenz untuk memperkirakan kontribusi elektronik, lalu memisahkannya dari kontribusi kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung κe dan κL dari κ total, σ, serta T dengan asumsi nilai Lorenz yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan aditif, konduktivitas termal total ditulis sebagai κ = κe + κL, dengan κL sebagai kontribusi kisi. Untuk estimasi logam, κe dapat diperkirakan melalui L0σT, tetapi ketelitian pemisahan bergantung pada kesesuaian nilai Lorenz dengan bahan dan kondisi pengukuran (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>κ adalah konduktivitas termal total dalam W m^-1 K^-1, κe adalah kontribusi elektronik, dan κL adalah kontribusi kisi; σ dinyatakan dalam S m^-1 dan T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>κ = κe + κL dan κe ≈ L0σT, sehingga κL ≈ κ − L0σT. Langkah 1: hitung κe dari σ dan T dengan L0; langkah 2: kurangkan κe dari κ terukur untuk memperoleh estimasi κL.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah paduan memiliki κ = 12,0 W m^-1 K^-1, σ = 2,00 × 10^5 S m^-1, dan T = 300 K. κe ≈ (2,44 × 10^-8)(2,00 × 10^5)(300) = 1,464 W m^-1 K^-1, sehingga κL ≈ 12,0 − 1,464 = 10,536 W m^-1 K^-1. Jawaban: κe ≈ 1,46 W m^-1 K^-1 dan κL ≈ 10,5 W m^-1 K^-1. Latihan: jika κ = 8,00 W m^-1 K^-1 dengan σ dan T yang sama, hitung κL. (Jawaban: 6,536 W m^-1 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pemisahan pada model κ = κe + κL dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 6C menerapkan L0 dari 6B untuk memisahkan kontribusi termal, lalu menyiapkan pemeriksaan terhadap penyimpangan pada 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap κL negatif dari hasil pengurangan sebagai kontribusi fisik kisi tanpa memeriksa asumsi L0, data, dan ketidakpastian pengukuran adalah keliru.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpangan Hukum Wiedemann-Franz pada suhu menengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan bilangan Lorenz efektif untuk mengenali penyimpangan dari nilai Sommerfeld pada rentang suhu menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bilangan Lorenz efektif dari data κe, σ, dan T serta membandingkannya dengan L0 tanpa menganggap perbedaan sebagai hukum universal baru.</p>
  <h4>Poin bahasan</h4><p>Penyimpangan dari L0 dapat muncul ketika mekanisme hamburan atau kontribusi pembawa muatan membuat asumsi model Sommerfeld tidak memadai. Karena κ terukur dapat mencakup κL, evaluasi bilangan Lorenz elektronik memerlukan pemisahan kontribusi kisi atau metode pengukuran yang sesuai (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Leff adalah bilangan Lorenz efektif dalam W Ω K^-2, didefinisikan sebagai κe/(σT); κe dalam W m^-1 K^-1, σ dalam S m^-1, dan T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Leff = κe/(σT), sedangkan perbandingan terhadap nilai teoretis ialah Leff/L0. Langkah 1: gunakan κe, bukan κ total, dalam pembilang; langkah 2: bagi dengan σT, lalu bandingkan hasilnya dengan 2,44 × 10^-8 W Ω K^-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 300 K, misalkan κe = 2,00 W m^-1 K^-1 dan σ = 2,00 × 10^5 S m^-1. Leff = 2,00/[(2,00 × 10^5)(300)] = 3,33 × 10^-8 W Ω K^-2, yaitu sekitar 1,37L0. Jawaban: Leff ≈ 3,33 × 10^-8 W Ω K^-2 atau 1,37 kali L0. Latihan: untuk κe = 1,50 W m^-1 K^-1, σ = 2,00 × 10^5 S m^-1, dan T = 300 K, hitung Leff. (Jawaban: 2,50 × 10^-8 W Ω K^-2)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penyimpangan rasio Lorenz pada transportasi elektron dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 6D menguji batas asumsi L0 dari 6B dan mengantar pembahasan dampak κe terhadap kinerja termoelektrik pada 6E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Leff dengan κ total tanpa mengurangi κL dapat membuat penyimpangan tampak lebih besar daripada penyimpangan elektronik yang sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off antara konduktivitas listrik dan termal pada termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan konduktivitas listrik dan kontribusi termal elektronik dengan faktor daya dan angka mutu termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung κe, faktor daya, dan ZT dari parameter termoelektrik serta menjelaskan pengaruh kenaikan σ dengan parameter lain tetap.</p>
  <h4>Poin bahasan</h4><p>Faktor daya termoelektrik adalah S²σ, sedangkan ZT = S²σT/κ dengan κ = κe + κL. Karena kenaikan σ pada logam umumnya juga menaikkan κe ≈ L0σT, peningkatan faktor daya tidak otomatis meningkatkan ZT jika κL dan parameter lain tetap (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V K^-1, σ adalah konduktivitas listrik dalam S m^-1, κ adalah konduktivitas termal total dalam W m^-1 K^-1, dan ZT adalah angka mutu tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>κe ≈ L0σT, faktor daya = S²σ, dan ZT = S²σT/(κe + κL). Langkah 1: hitung κe dan faktor daya dari σ, T, serta S; langkah 2: jumlahkan κe dan κL, lalu hitung ZT.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = 200 × 10^-6 V K^-1, σ = 1,00 × 10^5 S m^-1, T = 300 K, dan κL = 1,268 W m^-1 K^-1, diperoleh κe = 0,732 W m^-1 K^-1, faktor daya = (200 × 10^-6)²(1,00 × 10^5) = 0,00400 W m^-1 K^-2, dan ZT = (0,00400)(300)/(0,732 + 1,268) = 0,600. Jawaban: ZT = 0,600. Latihan: dengan parameter sama kecuali κL = 2,00 W m^-1 K^-1, hitung ZT. (Jawaban: 0,439)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada hubungan parameter transportasi dan ZT, bukan heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 6E menggunakan pemisahan κe dan κL dari 6C serta mempertimbangkan penyimpangan terhadap L0 yang dibahas pada 6D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ZT dengan κe saja dan mengabaikan κL akan menghasilkan angka mutu yang terlalu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Resistensi Termal Antarmuka (Kapitza Resistance)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas resistensi termal pada batas dua padatan dalam rezim transport panas skala kecil, dari model transmisi fonon hingga strategi rekayasa antarmuka.</p>
  <details>
  <summary><h3>A. Definisi Lompatan Suhu pada Batas Dua Padatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan resistensi Kapitza sebagai hubungan antara lompatan suhu antarmuka dan rapat fluks panas yang melintasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung lompatan suhu dari resistensi Kapitza dan rapat fluks panas dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran panas tunak, lompatan suhu antarmuka dinyatakan sebagai ΔT = R_K J_Q, dengan arah positif ΔT mengikuti arah rapat fluks panas J_Q. Resistensi Kapitza per satuan luas memiliki satuan m² K/W, sedangkan konduktansi antarmuka G_K = 1/R_K memiliki satuan W/(m² K) (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT adalah beda suhu antarmuka dalam K; R_K adalah resistensi termal antarmuka per satuan luas dalam m² K/W; J_Q adalah rapat fluks panas dalam W/m²; G_K adalah konduktansi antarmuka dalam W/(m² K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = R_K J_Q. Langkah 1: samakan satuan R_K dan J_Q dengan m² K/W dan W/m². Langkah 2: kalikan keduanya untuk memperoleh ΔT dalam K.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_K = 2,5 × 10⁻⁸ m² K/W dan J_Q = 2,0 × 10⁶ W/m², ΔT = (2,5 × 10⁻⁸)(2,0 × 10⁶) = 5,0 × 10⁻² K. Latihan: jika R_K = 1,0 × 10⁻⁸ m² K/W dan J_Q = 3,0 × 10⁶ W/m², tentukan ΔT (Jawaban: 0,03 K).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada lompatan suhu lokal di batas dua padatan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 7A mendefinisikan besaran yang dijelaskan mekanismenya melalui model impedansi akustik pada subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan konduktivitas bulk dalam W/(m K) sebagai R_K tanpa mengalikan atau membagi panjang karakteristik yang sesuai.</p>
  </details>
  <details>
  <summary><h3>B. Acoustic Mismatch Model Berdasarkan Impedansi Akustik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pendekatan AMM yang memperkirakan transmisi fonon antarmuka ideal melalui ketidakcocokan impedansi akustik dua padatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung impedansi akustik kedua bahan dan koefisien transmisi energi untuk datang normal dalam pendekatan akustik sederhana.</p>
  <h4>Poin bahasan</h4><p>Impedansi akustik untuk gelombang longitudinal dalam pendekatan isotropik ialah Z = ρv, dengan ρ sebagai massa jenis dan v sebagai kecepatan bunyi. Untuk datang normal, koefisien transmisi energi AMM adalah τ = 4Z₁Z₂/(Z₁ + Z₂)², sehingga kecocokan impedansi meningkatkan transmisi dalam model ini (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Z adalah impedansi akustik dalam kg/(m² s); ρ adalah massa jenis dalam kg/m³; v adalah kecepatan bunyi dalam m/s; τ adalah fraksi energi yang ditransmisikan, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z = ρv dan τ = 4Z₁Z₂/(Z₁ + Z₂)². Langkah 1: hitung Z₁ dan Z₂ dari massa jenis serta kecepatan bunyi. Langkah 2: masukkan kedua impedansi ke persamaan τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil ρ₁ = 2500 kg/m³, v₁ = 6000 m/s, ρ₂ = 8000 kg/m³, dan v₂ = 3000 m/s. Diperoleh Z₁ = 1,50 × 10⁷ kg/(m² s), Z₂ = 2,40 × 10⁷ kg/(m² s), dan τ = 4(15)(24)/(15 + 24)² = 1440/1521 ≈ 0,947. Latihan: jika Z₁ = Z₂, tentukan τ (Jawaban: 1).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada AMM akustik sederhana untuk transmisi fonon datang normal, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 7B memakai definisi ΔT dan R_K dari 7A, sedangkan keterbatasan antarmuka ideal menjadi alasan membahas 7C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghitung τ = Z₁/Z₂, padahal koefisien transmisi energi datang normal bergantung pada 4Z₁Z₂/(Z₁ + Z₂)².</p>
  </details>
  <details>
  <summary><h3>C. Diffuse Mismatch Model untuk Antarmuka Kasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan DMM sebagai model transmisi fonon yang menganggap hamburan di antarmuka kasar menghilangkan ingatan terhadap arah datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan probabilitas transmisi DMM dari bobot jumlah kanal fonon yang tersedia pada kedua sisi.</p>
  <h4>Poin bahasan</h4><p>Dalam DMM, fonon yang meninggalkan antarmuka diasumsikan terhambur secara difus dan peluang transmisi ditentukan oleh kanal fluks yang tersedia, bukan oleh kecocokan impedansi pada satu arah datang. Untuk bobot kanal fluks N₁ dan N₂ pada frekuensi yang sama, bentuk sederhana probabilitas transmisi dari sisi 1 ke sisi 2 ialah τ₁₂ = N₂/(N₁ + N₂) (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>DMM adalah Diffuse Mismatch Model; N₁ dan N₂ adalah bobot kanal fluks fonon pada sisi 1 dan 2 dalam satu rentang frekuensi, dengan satuan yang sama; τ₁₂ adalah probabilitas transmisi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ₁₂ = N₂/(N₁ + N₂). Langkah 1: tentukan bobot kanal fluks kedua sisi pada frekuensi yang dibandingkan. Langkah 2: bagi bobot sisi tujuan dengan jumlah bobot kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bobot kanal fluks N₁ = 3,0 × 10¹² dan N₂ = 1,0 × 10¹² dalam satuan bersama, τ₁₂ = 1,0/(3,0 + 1,0) = 0,25. Latihan: jika N₁ = 2 dan N₂ = 6, tentukan τ₁₂ (Jawaban: 0,75).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada probabilitas transmisi DMM dalam bentuk bobot kanal fluks sederhana, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 7C melengkapi asumsi antarmuka ideal pada 7B dan menyediakan dasar untuk menilai kontribusi antarmuka dalam 7D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan τ₁₂ dengan N₁/(N₁ + N₂), padahal pembilang harus menggunakan kanal fluks pada sisi tujuan, yaitu N₂.</p>
  </details>
  <details>
  <summary><h3>D. Peran Dominan R_K pada Nanostruktur dan Multilayer Tipis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan resistansi antarmuka dengan resistansi lapisan untuk menunjukkan kapan antarmuka mengendalikan transport panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistansi termal per satuan luas lapisan dan menentukan apakah resistansi antarmuka lebih besar.</p>
  <h4>Poin bahasan</h4><p>Untuk lapisan homogen dengan ketebalan L dan konduktivitas termal k, resistansi per satuan luasnya ialah R_lapisan = L/k. Dalam multilayer, resistansi antarmuka dapat mendominasi jika jumlah R_K melampaui resistansi lapisan, sehingga pengabaian antarmuka menghasilkan estimasi transport panas yang keliru (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah ketebalan lapisan dalam m; k adalah konduktivitas termal dalam W/(m K); R_lapisan dan R_K adalah resistansi per satuan luas dalam m² K/W.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_lapisan = L/k dan R_total = R_lapisan + ΣR_K. Langkah 1: hitung L/k untuk setiap lapisan. Langkah 2: jumlahkan resistansi lapisan dan antarmuka seri, lalu bandingkan kontribusinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan dengan L = 100 nm = 1,0 × 10⁻⁷ m dan k = 10 W/(m K) memiliki R_lapisan = 1,0 × 10⁻⁸ m² K/W. Dengan dua antarmuka masing-masing R_K = 2,0 × 10⁻⁸ m² K/W, R_total = 1,0 × 10⁻⁸ + 4,0 × 10⁻⁸ = 5,0 × 10⁻⁸ m² K/W; antarmuka menyumbang 80%. Latihan: jika satu lapisan memiliki R_lapisan = 2,0 × 10⁻⁸ m² K/W dan satu antarmuka R_K = 3,0 × 10⁻⁸ m² K/W, berapa R_total (Jawaban: 5,0 × 10⁻⁸ m² K/W).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penjumlahan resistansi seri lapisan dan antarmuka dalam nanostruktur, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 7D menerapkan R_K yang didefinisikan pada 7A dan memotivasi strategi pengaturan antarmuka pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan R_lapisan = L/k dengan k/L, padahal k/L adalah konduktansi per satuan luas.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Meminimalkan atau Memaksimalkan R_K dalam Rekayasa Material</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan rekayasa antarmuka untuk melancarkan transmisi panas dengan rekayasa penghalang untuk menahan aliran panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan perubahan lompatan suhu saat R_K direkayasa naik atau turun pada rapat fluks panas yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Untuk meminimalkan R_K, pendekatan rekayasa dapat mencakup pemilihan pasangan bahan dengan spektrum fonon yang lebih kompatibel, peningkatan kualitas ikatan, dan pengurangan rongga antarmuka. Untuk memaksimalkan R_K sebagai penghalang termal, desain dapat menggunakan ketidakcocokan spektrum atau lapisan penghambur, dengan hasil akhir perlu diuji karena kekasaran dan kimia antarmuka juga mengubah kanal transmisi (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R_K adalah resistensi termal antarmuka per satuan luas dalam m² K/W; J_Q adalah rapat fluks panas dalam W/m²; ΔT adalah lompatan suhu dalam K; kompatibilitas fonon merujuk pada kesesuaian kanal pembawa panas antarbahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = R_K J_Q. Langkah 1: tetapkan J_Q dan nilai R_K sebelum serta sesudah rekayasa. Langkah 2: hitung ΔT untuk tiap kondisi dan bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada J_Q = 5,0 × 10⁶ W/m², jika R_K diturunkan dari 4,0 × 10⁻⁸ menjadi 1,0 × 10⁻⁸ m² K/W, lompatan suhu turun dari 0,20 K menjadi 0,05 K. Latihan: pada J_Q yang sama, hitung ΔT untuk R_K = 3,0 × 10⁻⁸ m² K/W (Jawaban: 0,15 K).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada strategi rekayasa resistensi termal antarmuka, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 7E menggunakan perbandingan kontribusi antarmuka dari 7D untuk menghubungkan pilihan desain dengan target transport panas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap pengasaran antarmuka selalu menaikkan R_K, padahal perubahan hamburan dan kanal fonon dapat membuat dampaknya bergantung pada pasangan bahan serta kondisi antarmuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengukuran Konduktivitas Termal: Steady-State dan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada prinsip, pengolahan data, dan sumber ketidakpastian pengukuran konduktivitas termal bahan padat melalui metode batang stabil, 3-omega, dan laser flash.</p>
  <details>
  <summary><h3>A. Metode batang stabil dan risiko rugi radiasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penentuan konduktivitas termal dari gradien suhu batang pada keadaan tunak serta koreksi kehilangan panas ke lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung konduktivitas termal batang homogen dari laju panas, panjang ukur, luas penampang, dan beda suhu, serta mengidentifikasi kapan kehilangan radiasi membuat hasil bias.</p>
  <h4>Poin bahasan</h4><p>Pada keadaan tunak satu dimensi tanpa kehilangan panas samping, laju panas yang melewati batang sama dengan konduktivitas termal dikalikan luas penampang dan gradien suhu. Radiasi dari permukaan samping mengurangi panas yang mencapai ujung dingin, sehingga pengukuran perlu pelindung termal atau koreksi rugi panas (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>k adalah konduktivitas termal dalam W m⁻¹ K⁻¹, Q̇ adalah laju panas dalam W, L adalah jarak antara titik ukur suhu dalam m, A adalah luas penampang dalam m², dan ΔT adalah beda suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>k = Q̇ L / (A ΔT). Langkah 1: ukur Q̇, L, A, dan suhu pada kedua titik lalu hitung ΔT. Langkah 2: masukkan nilai ke persamaan dan, bila ada rugi radiasi, gunakan Q̇ yang telah dikoreksi sebagai panas yang benar-benar melewati bagian ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q̇ = 0,80 W, L = 0,050 m, A = 1,0 × 10⁻⁴ m², dan ΔT = 20 K, diperoleh k = (0,80 × 0,050)/(1,0 × 10⁻⁴ × 20) = 200 W m⁻¹ K⁻¹. Latihan: jika Q̇ = 0,40 W dengan L, A, dan ΔT yang sama, hitung k (Jawaban: 100 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup desain jaringan pemanas makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar perbandingan dengan metode transien pada 8B dan 8C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan seluruh daya pemanas sebagai Q̇ tanpa memeriksa rugi radiasi samping dapat menghasilkan nilai k yang terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Metode 3-omega untuk film tipis dan wafer semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan pemanas-jalur sebagai pemanas dan termometer resistif untuk mengukur respons suhu periodik film tipis atau wafer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh k dari kemiringan suhu harmonik kedua terhadap logaritma kebalikan frekuensi dalam model sumber garis, serta menyebutkan alasan koreksi lapisan diperlukan.</p>
  <h4>Poin bahasan</h4><p>Arus bolak-balik pada frekuensi sudut omega menghasilkan pemanasan pada frekuensi dua omega, sedangkan perubahan resistansi pemanas memunculkan komponen tegangan tiga omega. Dalam pendekatan sumber garis pada rentang frekuensi yang sesuai, kemiringan respons suhu terhadap ln(1/f) menghubungkan daya pemanas dan konduktivitas termal efektif; film di atas wafer memerlukan model berlapis apabila substrat ikut menghantarkan panas (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>k adalah konduktivitas termal efektif dalam W m⁻¹ K⁻¹, P adalah amplitudo daya pemanas pada 2omega dalam W, l adalah panjang pemanas dalam m, f adalah frekuensi dalam Hz, dan S adalah kemiringan suhu harmonik kedua terhadap ln(1/f), dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan sumber garis, S = d(ΔT₂ω)/d ln(1/f) dan k = P/(4π l S). Langkah 1: ukur ΔT₂ω pada beberapa frekuensi dan tentukan S dari bagian data yang linear terhadap ln(1/f). Langkah 2: masukkan P, l, dan S ke persamaan untuk memperoleh k, lalu periksa apakah asumsi sumber garis dan pengaruh substrat sesuai dengan susunan sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P = 0,010 W, l = 0,0050 m, dan S = 1,00 K, maka k = 0,010/(4π × 0,0050 × 1,00) = 0,159 W m⁻¹ K⁻¹. Latihan: dengan P = 0,020 W serta l dan S yang sama, hitung k (Jawaban: 0,318 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 8A menyediakan pembanding keadaan tunak, sedangkan 8C membahas metode transien yang berbeda dari pengukuran 3-omega.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kemiringan data film tipis selalu hanya mencerminkan film, tanpa menguji kontribusi substrat wafer, dapat menghasilkan k film yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Laser Flash Analysis untuk mengukur difusivitas termal alpha</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengukuran difusivitas termal dari waktu respons sisi belakang sampel setelah pulsa laser singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung difusivitas termal dari ketebalan sampel dan waktu paruh kenaikan suhu dengan persamaan Parker untuk sampel ideal.</p>
  <h4>Poin bahasan</h4><p>Dalam Laser Flash Analysis, pulsa energi diberikan pada satu sisi sampel dan respons suhu sisi berlawanan direkam terhadap waktu. Untuk model ideal pelat homogen, adiabatik, dan berpemanasan pulsa singkat, waktu paruh respons terkait dengan difusivitas termal melalui faktor Parker (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah difusivitas termal dalam m² s⁻¹, L adalah ketebalan sampel dalam m, dan t₁/₂ adalah waktu yang diperlukan respons suhu sisi belakang mencapai setengah kenaikan maksimum dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha = 0,1388 L²/t₁/₂. Langkah 1: ukur L dan tentukan t₁/₂ dari kurva respons suhu sisi belakang. Langkah 2: hitung L² lalu bagi dengan t₁/₂ dan kalikan 0,1388.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 1,00 × 10⁻³ m dan t₁/₂ = 0,100 s, alpha = 0,1388 × (1,00 × 10⁻³)²/0,100 = 1,388 × 10⁻⁶ m² s⁻¹. Latihan: jika ketebalan tetap dan t₁/₂ = 0,200 s, hitung alpha (Jawaban: 6,94 × 10⁻⁷ m² s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 8B membahas respons harmonik, sedangkan 8D menggunakan alpha hasil LFA untuk memperoleh k.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan waktu saat suhu maksimum, bukan waktu saat respons mencapai setengah kenaikan maksimum, sebagai t₁/₂ membuat hasil difusivitas salah.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan k = alpha rho C_p dalam analisis data LFA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan difusivitas hasil LFA dengan massa jenis dan kapasitas panas jenis untuk memperoleh konduktivitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung k dengan satuan SI yang konsisten dari alpha, rho, dan C_p serta memeriksa kesesuaian orde satuannya.</p>
  <h4>Poin bahasan</h4><p>Difusivitas termal menghubungkan konduktivitas termal dengan kemampuan bahan menyimpan energi per volume melalui k = alpha rho C_p. Karena itu, hasil LFA saja belum menentukan k kecuali massa jenis dan kapasitas panas jenis sampel juga diketahui pada suhu pengukuran yang sesuai (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>k adalah konduktivitas termal dalam W m⁻¹ K⁻¹, alpha adalah difusivitas termal dalam m² s⁻¹, rho adalah massa jenis dalam kg m⁻³, dan C_p adalah kapasitas panas jenis pada tekanan tetap dalam J kg⁻¹ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>k = alpha rho C_p. Langkah 1: pastikan alpha, rho, dan C_p merujuk pada suhu serta keadaan sampel yang sama dan gunakan satuan SI. Langkah 2: kalikan ketiga besaran; satuannya menjadi (m² s⁻¹)(kg m⁻³)(J kg⁻¹ K⁻¹) = W m⁻¹ K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan alpha = 1,388 × 10⁻⁶ m² s⁻¹, rho = 5,00 × 10³ kg m⁻³, dan C_p = 400 J kg⁻¹ K⁻¹, diperoleh k = 1,388 × 10⁻⁶ × 5,00 × 10³ × 400 = 2,776 W m⁻¹ K⁻¹. Latihan: jika alpha dan rho tetap tetapi C_p = 500 J kg⁻¹ K⁻¹, hitung k (Jawaban: 3,47 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 8C menyediakan alpha dari LFA, sedangkan 8E membahas ketidakpastian yang dapat merambat ke hasil k.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan C_p dalam J mol⁻¹ K⁻¹ bersama rho dalam kg m⁻³ tanpa konversi basis massa menghasilkan satuan dan nilai k yang tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>E. Sumber ketidakpastian sistematis pada pengukuran suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi bias suhu rendah yang memengaruhi pengukuran konduktivitas termal dan hasil turunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan sumber bias sistematis utama pada suhu rendah dan menghitung dampak bias suhu terhadap beda suhu terukur pada contoh sederhana.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi sensor yang bergeser, hambatan termal kontak, pemanasan diri akibat arus ukur, dan pertukaran radiasi dapat menghasilkan bias yang bergantung pada suhu. Pada pengukuran beda suhu kecil, offset sensor yang tidak sama di kedua titik dapat mendominasi sinyal dan harus diuji dengan kalibrasi serta pengukuran pembanding (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>T_h dan T_c adalah suhu titik panas dan dingin dalam K, ΔT adalah beda suhu dalam K, b_h dan b_c adalah bias sistematis sensor dalam K, dan u adalah ketidakpastian baku dalam satuan besaran yang diukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT_ukur = (T_h + b_h) − (T_c + b_c) = ΔT_sebenarnya + b_h − b_c. Langkah 1: catat koreksi bias masing-masing sensor dari kalibrasi pada rentang suhu kerja. Langkah 2: koreksi kedua pembacaan secara terpisah sebelum menghitung ΔT dan memasukkannya ke analisis k.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔT sebenarnya 0,200 K, b_h = +0,030 K, dan b_c = −0,020 K, maka ΔT_ukur = 0,200 + 0,030 − (−0,020) = 0,250 K; bias beda suhu adalah +0,050 K. Latihan: dengan ΔT sebenarnya 0,100 K, b_h = +0,010 K, dan b_c = +0,004 K, hitung ΔT_ukur (Jawaban: 0,106 K).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 8D menunjukkan bagaimana bias pengukuran merambat ke k, dan subbab ini menutup Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bias sensor yang sama tanda dan besar pada kedua kanal selalu saling meniadakan dapat keliru jika sensor memiliki kalibrasi atau kondisi pemasangan berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Dasar Efek Termoelektrik: Seebeck, Peltier, dan Thomson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme dan hubungan koefisien efek Seebeck, Peltier, Thomson, kontribusi pembawa bipolar, serta kaitan Seebeck dengan struktur pita, tanpa membahas perpindahan panas makroskopik Teknik Sipil atau resistivitas semikonduktor secara rinci.</p>
  <details>
  <summary><h3>A. Efek Seebeck: tegangan V = -S Delta T dari difusi pembawa muatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan tegangan Seebeck sebagai respons rangkaian terbuka terhadap beda suhu dan difusi pembawa muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tegangan Seebeck dari nilai koefisien Seebeck dan beda suhu dengan tanda yang sesuai konvensi.</p>
  <h4>Poin bahasan</h4><p>Gradien suhu mendorong pembawa muatan berdifusi dari daerah panas ke daerah dingin, sehingga terbentuk pemisahan muatan dan medan listrik yang menyeimbangkan difusi pada keadaan tunak. Dengan konvensi V = V_b - V_a dan Delta T = T_b - T_a, tegangan rangkaian terbuka memenuhi V = -S Delta T untuk S konstan sepanjang sampel. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah beda potensial listrik dalam volt (V), S adalah koefisien Seebeck dalam volt per kelvin (V/K), dan Delta T adalah beda suhu dalam kelvin (K); tanda S bergantung pada jenis pembawa dominan serta konvensi arah pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>V = -S Delta T. Langkah 1: samakan satuan S dan Delta T, lalu hitung Delta T = T_b - T_a. Langkah 2: kalikan -S dengan Delta T untuk memperoleh V beserta tandanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel memiliki S = 200 mikrovolt per kelvin dan Delta T = 25 K, sehingga V = -(200 mikrovolt per kelvin)(25 K) = -5000 mikrovolt = -5,00 mV. Jawaban: tegangan V_b - V_a adalah -5,00 mV. Latihan: jika S = 80 mikrovolt per kelvin dan Delta T = 10 K, tentukan V. (Jawaban: -0,80 mV)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas tegangan Seebeck pada kondisi rangkaian terbuka dan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A memperkenalkan koefisien S yang digunakan pada relasi Peltier di 9B dan dikaitkan dengan struktur pita pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghilangkan tanda minus tanpa terlebih dahulu menetapkan arah Delta T dan polaritas beda potensial.</p>
  </details>
  <details>
  <summary><h3>B. Efek Peltier: pemompaan panas Q = Pi I pada sambungan dua bahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas laju panas yang diserap atau dilepas pada sambungan dua bahan ketika arus listrik melintasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju panas Peltier pada sambungan dari koefisien Peltier dan arus serta membedakan laju panas dari energi panas.</p>
  <h4>Poin bahasan</h4><p>Pada sambungan dua bahan, pembawa muatan yang berpindah membawa energi yang berbeda sesuai sifat termolistrik masing-masing bahan, sehingga arus dapat menyerap panas di satu sambungan dan melepasnya di sambungan lain. Untuk besar arus I yang melintasi sambungan, besar laju panas Peltier adalah Q titik = Pi I, sedangkan tanda bergantung pada arah arus dan konvensi panas masuk atau keluar dari sambungan. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Pi adalah koefisien Peltier dalam volt (V), setara joule per coulomb (J/C); I adalah arus listrik dalam ampere (A); dan Q titik adalah laju panas dalam watt (W), bukan energi panas dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q titik = Pi I. Langkah 1: tetapkan arah arus dan konvensi tanda untuk panas yang diserap sambungan. Langkah 2: kalikan Pi dalam volt dengan I dalam ampere untuk memperoleh laju panas dalam watt.</p>
  <h4>Contoh &amp; latihan</h4><p>Sambungan memiliki Pi = 0,40 V dan dilalui arus I = 0,25 A; besar laju panasnya adalah Q titik = (0,40 V)(0,25 A) = 0,100 W. Jika tanda positif didefinisikan sebagai panas yang diserap sambungan, nilai positif tersebut berarti sambungan menyerap panas sebesar 0,100 W. Latihan: Pi = 0,12 V dan I = 0,50 A, berapa besar laju panasnya? (Jawaban: 0,060 W)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada pemompaan panas Peltier di sambungan dua bahan dan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menerapkan koefisien Seebeck dari 9A dan menjadi dasar penggunaan relasi Kelvin pada 9C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyebut Q titik = Pi I sebagai energi dalam joule, padahal hasil perkalian tersebut adalah laju panas dalam watt.</p>
  </details>
  <details>
  <summary><h3>C. Relasi Kelvin kedua Pi = S T dan efek Thomson</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan koefisien Seebeck dan Peltier melalui relasi Kelvin serta memperkenalkan pemanasan atau pendinginan Thomson dalam bahan bergradien suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Pi dari S dan T serta menentukan koefisien Thomson dari perubahan S terhadap suhu.</p>
  <h4>Poin bahasan</h4><p>Relasi Kelvin kedua menyatakan Pi = S T pada suhu mutlak T ketika koefisien yang dibandingkan merujuk pada bahan dan konvensi tanda yang sama. Koefisien Thomson tau memenuhi tau = dPi/dT - S = T dS/dT, sehingga nilainya bergantung pada perubahan S terhadap suhu, bukan hanya nilai S pada satu suhu. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>Pi adalah koefisien Peltier dalam volt (V), S adalah koefisien Seebeck dalam V/K, T adalah suhu mutlak dalam kelvin (K), dan tau adalah koefisien Thomson dalam V/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pi = S T dan tau = T dS/dT. Langkah 1: gunakan T dalam kelvin dan kalikan dengan S untuk memperoleh Pi. Langkah 2: tentukan turunan dS/dT dari ketergantungan S terhadap T, lalu kalikan dengan T untuk memperoleh tau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 300 K dan S = 150 mikrovolt per kelvin, Pi = (150 mikrovolt per kelvin)(300 K) = 45 000 mikrovolt = 0,0450 V. Jika di sekitar 300 K berlaku S(T) = 200 mikrovolt per kelvin + (1,0 mikrovolt per kelvin kuadrat)(T - 300 K), maka tau = (300 K)(1,0 mikrovolt per kelvin kuadrat) = 300 mikrovolt per kelvin. Jawaban: Pi = 0,0450 V dan tau = 300 mikrovolt per kelvin. Latihan: untuk S = 100 mikrovolt per kelvin pada T = 400 K, hitung Pi. (Jawaban: 0,0400 V)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas relasi koefisien termolistrik dan efek Thomson lokal, bukan perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C menghubungkan S dari 9A dengan Pi dari 9B dan melengkapi pembahasan efek termolistrik sebelum kontribusi pembawa bipolar pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai suhu Celsius langsung pada Pi = S T, padahal relasi Kelvin mensyaratkan suhu mutlak dalam kelvin.</p>
  </details>
  <details>
  <summary><h3>D. Konduktivitas bipolar saat pembawa mayoritas dan minoritas muncul</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bahwa pembawa elektron dan lubang yang hadir bersamaan dapat menghasilkan kontribusi termal bipolar dan mengubah koefisien Seebeck efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi konduktivitas termal bipolar dari konduktivitas listrik dan koefisien Seebeck masing-masing pembawa.</p>
  <h4>Poin bahasan</h4><p>Ketika pembawa mayoritas dan minoritas sama-sama berkontribusi, koefisien Seebeck total merupakan rata-rata berbobot konduktivitas, yaitu S total = (sigma_e S_e + sigma_h S_h)/(sigma_e + sigma_h). Kontribusi konduktivitas termal bipolar dalam pendekatan dua pembawa adalah kappa_bi = [sigma_e sigma_h/(sigma_e + sigma_h)](S_e - S_h)^2 T dan dapat meningkat ketika kedua jenis pembawa signifikan. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_e dan sigma_h adalah konduktivitas listrik elektron dan lubang dalam siemens per meter (S/m); S_e, S_h, dan S total adalah koefisien Seebeck dalam V/K; T adalah suhu dalam K; dan kappa_bi adalah konduktivitas termal bipolar dalam W/(m K).</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_bi = [sigma_e sigma_h/(sigma_e + sigma_h)](S_e - S_h)^2 T. Langkah 1: hitung sigma_e sigma_h/(sigma_e + sigma_h) dan beda S_e - S_h, dengan semua nilai S dinyatakan dalam V/K. Langkah 2: kuadratkan beda S, kalikan dengan faktor konduktivitas dan T, lalu nyatakan hasil dalam W/(m K).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 500 K, ambil sigma_e = 20 000 S/m, sigma_h = 10 000 S/m, S_e = -150 mikrovolt per kelvin, dan S_h = 250 mikrovolt per kelvin. Faktor konduktivitasnya adalah (20 000)(10 000)/(30 000) = 6666,67 S/m dan beda Seebeck adalah -400 mikrovolt per kelvin = -0,000400 V/K, sehingga kappa_bi = (6666,67)(0,000400)^2(500) = 0,533 W/(m K). Jawaban: kontribusi konduktivitas termal bipolar adalah 0,533 W/(m K). Latihan: jika T = 300 K dan sigma_e = sigma_h = 1000 S/m, dengan S_e - S_h = 200 mikrovolt per kelvin, hitung kappa_bi. (Jawaban: 0,00600 W/(m K))</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada model dua pembawa untuk kontribusi bipolar dan tidak membahas perpindahan panas makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D memakai koefisien Seebeck yang diperkenalkan pada 9A dan menyiapkan pembahasan pengaruh pita elektronik terhadap S pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menjumlahkan kontribusi pembawa elektron dan lubang tanpa memperhitungkan tanda berlawanan pada S_e dan S_h.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan koefisien Seebeck S dengan struktur pita elektronik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana bentuk dan kemiringan pita elektronik di sekitar tingkat Fermi memengaruhi besar serta tanda koefisien Seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan pendekatan Mott untuk menghitung S dari kemiringan logaritmik konduktivitas elektronik terhadap energi di sekitar tingkat Fermi.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan pita logam atau semikonduktor terdegenerasi pada suhu yang tidak terlalu tinggi, koefisien Seebeck bergantung pada turunan terhadap energi dari konduktivitas elektronik di sekitar energi Fermi. Untuk pembawa elektron dengan konvensi muatan e bernilai positif, pendekatan Mott adalah S = -(pi kuadrat k_B kuadrat T/(3e))(d ln sigma(E)/dE pada E_F), sehingga struktur pita dan ketergantungan mobilitas terhadap energi memengaruhi tanda serta besar S. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K; k_B adalah konstanta Boltzmann sebesar 1,380649 kali 10 pangkat -23 J/K; T adalah suhu dalam K; e adalah besar muatan elementer sebesar 1,602176634 kali 10 pangkat -19 C; sigma(E) adalah konduktivitas listrik sebagai fungsi energi dalam S/m; dan E_F adalah energi Fermi dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = -(pi kuadrat k_B kuadrat T/(3e))(d ln sigma(E)/dE pada E_F). Langkah 1: nyatakan turunan energi dalam satuan J pangkat -1 atau konversikan seluruh besaran energi secara konsisten. Langkah 2: substitusikan turunan tersebut, T, k_B, dan e ke persamaan untuk memperoleh S dalam V/K.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 300 K, misalkan turunan d ln sigma/dE pada E_F = 2,0 eV pangkat -1 = 1,2483 kali 10 pangkat 19 J pangkat -1. Substitusi ke pendekatan Mott memberi S = -(pi kuadrat k_B kuadrat T/(3e))(1,2483 kali 10 pangkat 19 J pangkat -1) = -1,47 kali 10 pangkat -5 V/K = -14,7 mikrovolt per kelvin. Jawaban: S kira-kira -14,7 mikrovolt per kelvin. Latihan: jika turunan tersebut bernilai 1,0 eV pangkat -1 pada 300 K, hitung S dengan pendekatan yang sama. (Jawaban: kira-kira -7,34 mikrovolt per kelvin)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada hubungan kualitatif struktur pita dan pendekatan Mott, bukan perpindahan panas makroskopik Teknik Sipil maupun uraian rinci resistivitas semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9E menjelaskan asal mikroskopik koefisien S yang digunakan pada 9A, 9B, dan 9C serta mengaitkannya dengan kontribusi pembawa pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan turunan terhadap energi dalam eV pangkat -1 tanpa mengonversinya ke J pangkat -1 ketika menggunakan k_B dalam J/K.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Angka Kelayakan Termoelektrik (Figure of Merit ZT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi dan makna ZT, faktor daya, pengaruh sifat listrik bahan, optimasi pembawa muatan, serta batas efisiensi konversi dalam model termoelektrik ideal.</p>
  <details>
  <summary><h3>A. Definisi ZT = (S²σT) / (κₑ + κL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi ZT sebagai ukuran tak berdimensi yang menggabungkan sifat termoelektrik dan konduktivitas termal bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT dari koefisien Seebeck, konduktivitas listrik, suhu, dan konduktivitas termal total dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>ZT membandingkan kontribusi listrik termal melalui S²σT dengan hantaran panas total κₑ + κL pada suhu T. Nilai ZT yang lebih besar menunjukkan potensi kinerja termoelektrik yang lebih baik, tetapi tidak dengan sendirinya menentukan efisiensi perangkat tanpa kondisi operasi dan rentang suhu. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>ZT adalah angka kelayakan tak berdimensi; S adalah koefisien Seebeck dalam V/K; σ adalah konduktivitas listrik dalam S/m; T adalah suhu mutlak dalam K; κₑ dan κL masing-masing adalah konduktivitas termal elektron dan kisi dalam W/(m·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/(κₑ + κL). Langkah 1: hitung faktor daya PF = S²σ dan pastikan satuannya W/(m·K²). Langkah 2: kalikan PF dengan T lalu bagi dengan κₑ + κL dalam W/(m·K).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = 200 μV/K = 2,00 × 10⁻⁴ V/K, σ = 1,00 × 10⁵ S/m, T = 300 K, serta κₑ + κL = 1,50 W/(m·K), PF = (2,00 × 10⁻⁴)² × 1,00 × 10⁵ = 0,00400 W/(m·K²), sehingga ZT = 0,00400 × 300 / 1,50 = 0,800. Latihan: dengan S = 100 μV/K, σ = 2,00 × 10⁵ S/m, T = 300 K, dan κ total = 1,00 W/(m·K), hitung ZT (Jawaban: 0,600).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada definisi dan perhitungan ZT bahan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10A menetapkan ukuran ZT yang digunakan pada 10B untuk menafsirkan kontribusi faktor daya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menjumlahkan κₑ dan κL dengan satuan atau basis suhu yang tidak sama.</p>
  </details>
  <details>
  <summary><h3>B. Arti Fisis Faktor Daya (Power Factor PF = S²σ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kemampuan gabungan koefisien Seebeck dan konduktivitas listrik dalam menghasilkan daya termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung PF beserta satuannya dan membedakannya dari ZT yang juga memasukkan suhu serta konduktivitas termal.</p>
  <h4>Poin bahasan</h4><p>PF = S²σ menilai gabungan tegangan termal per gradien suhu dan kemampuan menghantarkan arus listrik. PF yang tinggi dapat mendukung keluaran daya besar, tetapi bukan ukuran lengkap kinerja bahan karena tidak memasukkan κₑ + κL. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>PF adalah faktor daya dalam W/(m·K²); S adalah koefisien Seebeck dalam V/K; σ adalah konduktivitas listrik dalam S/m; gradien suhu adalah perubahan suhu per panjang dalam K/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = S²σ. Langkah 1: ubah S ke V/K dan kuadratkan. Langkah 2: kalikan hasilnya dengan σ dalam S/m untuk memperoleh PF dalam W/(m·K²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = 150 μV/K = 1,50 × 10⁻⁴ V/K dan σ = 8,00 × 10⁴ S/m, PF = (1,50 × 10⁻⁴)² × 8,00 × 10⁴ = 0,00180 W/(m·K²). Latihan: hitung PF untuk S = 200 μV/K dan σ = 5,00 × 10⁴ S/m (Jawaban: 0,00200 W/(m·K²)).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada makna dan perhitungan faktor daya bahan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10B menjelaskan pembilang ZT dari 10A dan menyiapkan perbandingan sifat listrik bahan pada 10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PF tinggi selalu menghasilkan ZT tinggi adalah keliru karena kenaikan konduktivitas termal total dapat menurunkan ZT.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Logam dan Isolator Punya ZT Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alasan logam umumnya memiliki S kecil dan isolator umumnya memiliki σ kecil sehingga faktor daya keduanya terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan secara kuantitatif kontribusi S dan σ terhadap ZT pada contoh logam dan isolator.</p>
  <h4>Poin bahasan</h4><p>Pada logam, konsentrasi pembawa muatan yang tinggi umumnya berkaitan dengan konduktivitas listrik besar tetapi koefisien Seebeck kecil, sehingga PF dapat tetap terbatas. Pada isolator, koefisien Seebeck yang dapat besar tidak mengimbangi konduktivitas listrik yang sangat kecil dalam faktor daya S²σ. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K; σ adalah konduktivitas listrik dalam S/m; κ total adalah κₑ + κL dalam W/(m·K); ZT adalah angka kelayakan tak berdimensi pada suhu T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ total. Langkah 1: hitung S²σ untuk menilai faktor daya. Langkah 2: kalikan dengan T dan bagi dengan κ total untuk membandingkan ZT.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kecenderungan nilai S dan σ serta akibatnya bagi ZT, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10C menerapkan definisi 10A dan makna PF dari 10B sebelum membahas optimasi semikonduktor pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyimpulkan bahwa S besar saja cukup untuk menghasilkan ZT besar tanpa memperhitungkan σ dan κ total.</p>
  </details>
  <details>
  <summary><h3>D. Optimum Konsentrasi Pembawa Muatan pada Semikonduktor Terdegenerasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kompromi antara koefisien Seebeck, konduktivitas listrik, dan hantaran panas saat konsentrasi pembawa muatan diubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan sampel dengan ZT tertinggi dari data konsentrasi pembawa muatan dan menjelaskan mengapa optimum bergantung pada bahan serta suhu.</p>
  <h4>Poin bahasan</h4><p>Pada semikonduktor terdegenerasi, perubahan konsentrasi pembawa muatan mengubah S dan σ secara bersamaan, sehingga kenaikan σ tidak menjamin PF atau ZT meningkat. Konsentrasi optimum harus ditentukan dari sifat terukur pada suhu operasi karena perubahan κₑ dan κL juga memengaruhi ZT. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah konsentrasi pembawa muatan dalam m⁻³; S adalah koefisien Seebeck dalam V/K; σ adalah konduktivitas listrik dalam S/m; κ total adalah κₑ + κL dalam W/(m·K); ZT tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap konsentrasi n, hitung PF(n) = S(n)²σ(n), lalu ZT(n) = PF(n)T/κ total(n). Langkah 1: hitung PF dan ZT untuk setiap pasangan data pada suhu yang sama. Langkah 2: pilih n dengan ZT terbesar dalam rentang data, bukan menganggap ada nilai optimum universal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 300 K, data ilustratif sampel A pada n = 1,00 × 10²⁵ m⁻³ memiliki S = 200 μV/K, σ = 1,00 × 10⁵ S/m, dan κ total = 1,50 W/(m·K), sehingga ZT = 0,800. Sampel B pada n = 2,00 × 10²⁵ m⁻³ memiliki S = 150 μV/K, σ = 2,00 × 10⁵ S/m, dan κ total = 1,80 W/(m·K), sehingga ZT = (1,50 × 10⁻⁴)² × 2,00 × 10⁵ × 300 / 1,80 = 0,750; dari dua data ini sampel A memiliki ZT lebih tinggi. Latihan: hitung PF sampel B (Jawaban: 0,00450 W/(m·K²)).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada optimasi konsentrasi berdasarkan data sifat termoelektrik, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10D menerapkan ZT dari 10A dan PF dari 10B untuk memilih konsentrasi, lalu 10E mengaitkan ZT dengan efisiensi ideal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menetapkan satu konsentrasi pembawa muatan sebagai optimum universal tanpa menguji ketergantungan pada bahan dan suhu.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan ZT terhadap Efisiensi Maksimum Konversi Carnot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan efisiensi maksimum generator termoelektrik ideal dengan suhu sisi panas, suhu sisi dingin, dan ZT rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi Carnot dan efisiensi maksimum ideal menggunakan ZT rata-rata serta suhu absolut kedua reservoir.</p>
  <h4>Poin bahasan</h4><p>Efisiensi maksimum generator termoelektrik ideal berada di bawah efisiensi Carnot dan meningkat ketika ZT rata-rata meningkat. Hubungan ini mengasumsikan sifat bahan dapat diringkas dengan ZT rata-rata pada rentang suhu dan bukan merupakan jaminan efisiensi perangkat nyata. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>ηmaks adalah efisiensi maksimum ideal tanpa satuan; ηCarnot = (Th − Tc)/Th; Th dan Tc adalah suhu sisi panas dan dingin dalam K dengan Th  lebih besar dari  Tc; ZTbar adalah angka kelayakan rata-rata tak berdimensi pada rentang suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>ηmaks = ((Th − Tc)/Th) × (√(1 + ZTbar) − 1)/(√(1 + ZTbar) + Tc/Th). Langkah 1: hitung ηCarnot dan √(1 + ZTbar) dari suhu absolut serta ZTbar. Langkah 2: masukkan keduanya ke rumus dan ubah hasil desimal menjadi persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Th = 600 K, Tc = 300 K, dan ZTbar = 1,00, ηCarnot = (600 − 300)/600 = 0,500, sedangkan √(1 + ZTbar) = √2 = 1,4142; ηmaks = 0,500 × (1,4142 − 1)/(1,4142 + 300/600) = 0,1082 atau sekitar 10,82%. Latihan: hitung ηmaks untuk Th = 500 K, Tc = 300 K, dan ZTbar = 0 (Jawaban: 0%).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada rumus efisiensi maksimum ideal dan kaitannya dengan ZT rata-rata, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10E menggunakan ZT yang didefinisikan pada 10A dan menutup rangkaian konsep setelah optimasi konsentrasi pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyamakan efisiensi maksimum termoelektrik dengan efisiensi Carnot, padahal faktor ZT membuat efisiensi termoelektrik lebih rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konsep PGEC (Phonon-Glass Electron-Crystal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip PGEC dan mekanisme penurunan konduktivitas kisi melalui struktur sangkar, hamburan fonon, paduan massa, dan contoh pada Bi2Te3 serta SiGe, tanpa mengulas desain perangkat termoelektrik.</p>
  <details>
  <summary><h3>A. Ide dasar Slack: kaca untuk fonon, kristal untuk elektron</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan sasaran PGEC, yaitu menghambat transport fonon sambil mempertahankan transport pembawa muatan yang baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan perbedaan sasaran transport fonon dan elektron serta menghitung konduktivitas termal kisi dari model kinetik.</p>
  <h4>Poin bahasan</h4><p>Pada bahan kristal, keteraturan periodik mendukung mobilitas elektron, sedangkan hamburan fonon yang kuat dapat menurunkan kontribusi kisi terhadap konduktivitas termal. Sasaran PGEC bukan menjadikan kisi kristal tak beraturan sepenuhnya, melainkan memilih mekanisme yang terutama mengganggu fonon tanpa merusak jalur elektronik secara berlebihan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>PGEC berarti phonon-glass electron-crystal; kappa_L adalah konduktivitas termal kisi dalam W m⁻¹ K⁻¹, C_V adalah kapasitas panas per volume dalam J m⁻³ K⁻¹, v adalah kecepatan fonon dalam m s⁻¹, dan l adalah lintasan bebas rata-rata dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_L = (1/3) C_V v l. Langkah 1: tentukan C_V, v, dan l dalam satuan SI. Langkah 2: kalikan ketiganya dan bagi hasilnya dengan 3 untuk memperoleh kappa_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi model: C_V = 1,50 × 10⁶ J m⁻³ K⁻¹, v = 3000 m s⁻¹, dan l = 2,00 × 10⁻⁹ m menghasilkan kappa_L = (1/3)(1,50 × 10⁶)(3000)(2,00 × 10⁻⁹) = 3,00 W m⁻¹ K⁻¹. Latihan: hitung kappa_L jika l menjadi 1,00 × 10⁻⁹ m (Jawaban: 1,50 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada prinsip transport fonon dan elektron dalam bahan termoelektrik, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 11B tentang struktur sangkar dan 11C tentang hamburan fonon resonan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sasaran PGEC dengan menurunkan seluruh konduktivitas termal tanpa membedakan kontribusi kisi dan kontribusi elektron adalah keliru.</p>
  </details>
  <details>
  <summary><h3>B. Struktur sangkar (skutterudite dan clathrate) dengan atom rattler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah atom tamu di dalam sangkar kristal skutterudite dan clathrate sebagai sumber mode getaran lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi resonansi harmonik atom rattler dari massa atom dan konstanta pegas efektif.</p>
  <h4>Poin bahasan</h4><p>Skutterudite dan clathrate memiliki kerangka kristal yang dapat menyediakan rongga untuk atom tamu, yang sering disebut rattler. Getaran lokal atom tamu dapat berinteraksi dengan fonon kerangka, tetapi keberadaan atom tamu saja tidak menjamin penurunan konduktivitas kisi karena hasilnya bergantung pada struktur dan kopling getaran (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Rattler adalah atom tamu yang bergetar di dalam rongga kerangka; f_0 adalah frekuensi resonansi dalam Hz, k_eff adalah konstanta pegas efektif dalam N m⁻¹, m adalah massa dalam kg, dan u = 1,66053906660 × 10⁻²⁷ kg adalah satuan massa atom.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_0 = (1/(2 pi)) sqrt(k_eff/m). Langkah 1: ubah massa dari satuan massa atom ke kg dengan m = A u. Langkah 2: masukkan m dan k_eff dalam satuan SI ke persamaan untuk memperoleh f_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rattler bermassa A = 132 dan k_eff = 10,0 N m⁻¹, m = 132 × 1,66053906660 × 10⁻²⁷ = 2,192 × 10⁻²⁵ kg dan f_0 = (1/(2 pi)) sqrt(10,0/(2,192 × 10⁻²⁵)) = 1,08 × 10¹² Hz atau 1,08 THz. Latihan: tentukan f_0 jika k_eff dinaikkan menjadi 40,0 N m⁻¹ dengan massa sama (Jawaban: 2,15 THz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada rongga, atom tamu, dan model osilator lokal, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengembangkan prinsip 11A dan menyiapkan pembahasan 11C tentang resonansi fonon.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua atom tamu sebagai rattler efektif tanpa mempertimbangkan kekakuan ikatan dan koplingnya dengan kerangka merupakan penyederhanaan yang tidak tepat.</p>
  </details>
  <details>
  <summary><h3>C. Penghamburan fonon resonan untuk menekan kappa_L secara tajam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana mode resonan atom lokal berinteraksi dengan fonon pada rentang frekuensi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan frekuensi resonansi dan menjelaskan mengapa hamburan resonan paling kuat di sekitar frekuensi tersebut.</p>
  <h4>Poin bahasan</h4><p>Mode lokal yang berkopel dengan getaran kisi dapat meningkatkan hamburan fonon di sekitar frekuensi resonansinya. Efeknya bergantung pada frekuensi, kekuatan kopling, dan lebar resonansi, sehingga tidak tepat menyatakan bahwa semua fonon dihamburkan sama kuat (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>omega_0 adalah frekuensi sudut resonansi dalam rad s⁻¹, f_0 adalah frekuensi dalam Hz, omega = 2 pi f, dan kappa_L adalah konduktivitas termal kisi dalam W m⁻¹ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>omega_0 = sqrt(k_eff/m) dan f_0 = omega_0/(2 pi). Langkah 1: hitung omega_0 dari k_eff dan m dalam satuan SI. Langkah 2: bagi omega_0 dengan 2 pi untuk memperoleh f_0 dalam Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k_eff = 10,0 N m⁻¹ dan m = 2,192 × 10⁻²⁵ kg, omega_0 = sqrt(10,0/(2,192 × 10⁻²⁵)) = 2,14 × 10¹³ rad s⁻¹, sehingga f_0 = 2,14 × 10¹³/(2 pi) = 3,41 × 10¹² Hz. Latihan: jika omega_0 = 1,00 × 10¹³ rad s⁻¹, hitung f_0 (Jawaban: 1,59 × 10¹² Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada resonansi fonon dan kaitannya dengan kappa_L, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep rattler dari 11B dan menjadi dasar untuk membandingkan hamburan dengan paduan massa pada 11D.</p>
  <h4>Kesalahan umum</h4><p>Frekuensi sudut dalam rad s⁻¹ tidak boleh langsung dilaporkan sebagai frekuensi dalam Hz tanpa pembagian dengan 2 pi.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh doping nano dan paduan massa berat (solid solution)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan hamburan akibat ketidakseragaman massa pada larutan padat dengan hamburan tambahan yang dapat muncul dari inklusi berskala nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter fluktuasi massa untuk larutan padat biner dan mengaitkannya dengan hamburan fonon.</p>
  <h4>Poin bahasan</h4><p>Perbedaan massa atom pada posisi kisi meningkatkan gangguan terhadap gelombang fonon, dan efek paduan massa dapat diringkas melalui parameter varians massa. Doping nano dapat menambah antarmuka dan hamburan, tetapi pengaruhnya terhadap fonon dan pembawa muatan harus dinilai terpisah (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Gamma adalah parameter fluktuasi massa tanpa satuan; c_i adalah fraksi atom komponen i tanpa satuan, M_i adalah massa atom relatif dalam u, dan M_bar adalah massa rata-rata berbobot dalam u; solid solution berarti larutan padat dengan komponen pada kisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>M_bar = jumlah_i c_i M_i dan Gamma = jumlah_i c_i(1 - M_i/M_bar)^2. Langkah 1: hitung M_bar dari fraksi komposisi dan massa atom. Langkah 2: hitung setiap suku varians lalu jumlahkan untuk memperoleh Gamma.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk larutan padat Si0,5Ge0,5, gunakan M_Si = 28,0855 u dan M_Ge = 72,630 u: M_bar = 0,5(28,0855) + 0,5(72,630) = 50,35775 u. Maka Gamma = 0,5(1 - 28,0855/50,35775)^2 + 0,5(1 - 72,630/50,35775)^2 = 0,1957. Latihan: hitung M_bar untuk Si0,75Ge0,25 (Jawaban: 39,2216 u).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada fluktuasi massa dan antarmuka nano sebagai sumber hamburan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memperluas mekanisme 11C dan menyiapkan contoh material pada 11E.</p>
  <h4>Kesalahan umum</h4><p>Parameter Gamma bukan persentase penurunan kappa_L dan tidak dapat langsung ditafsirkan sebagai rasio konduktivitas termal.</p>
  </details>
  <details>
  <summary><h3>E. Contoh penurunan kappa_L pada Bi2Te3 dan SiGe</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan perhitungan neraca konduktivitas dan fluktuasi massa untuk menelaah penurunan kontribusi kisi pada dua keluarga material termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan kontribusi elektron dan kisi pada Bi2Te3 serta menghitung fluktuasi massa ideal pada SiGe.</p>
  <h4>Poin bahasan</h4><p>Pada Bi2Te3, kappa total mencakup kontribusi elektron dan kisi, sehingga pemisahan keduanya memerlukan estimasi kontribusi elektron yang dinyatakan dengan asumsi yang sesuai. Pada SiGe, perbedaan massa Si dan Ge memperkuat hamburan fonon dalam larutan padat, tetapi angka kappa aktual tetap bergantung pada komposisi, mikrostruktur, suhu, dan proses fabrikasi (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_total adalah konduktivitas termal total, kappa_e kontribusi elektron, dan kappa_L kontribusi kisi, semuanya dalam W m⁻¹ K⁻¹; L adalah bilangan Lorenz dalam W ohm K⁻², sigma adalah konduktivitas listrik dalam S m⁻¹, dan T adalah suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_total = kappa_e + kappa_L dan kappa_e = L sigma T. Langkah 1: hitung kappa_e dengan nilai L, sigma, dan T dalam satuan SI. Langkah 2: kurangi kappa_e dari kappa_total untuk memperoleh kappa_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi Bi2Te3, bukan klaim data eksperimen: untuk kappa_total = 1,50 W m⁻¹ K⁻¹, L = 2,00 × 10⁻⁸ W ohm K⁻², sigma = 1,00 × 10⁵ S m⁻¹, dan T = 300 K, diperoleh kappa_e = 0,600 W m⁻¹ K⁻¹ dan kappa_L = 1,50 - 0,600 = 0,900 W m⁻¹ K⁻¹. Untuk contoh SiGe dengan komposisi Si0,5Ge0,5, Gamma = 0,1957 menurut perhitungan ideal 11D, yang menandakan fluktuasi massa tanpa memberikan nilai kappa_L secara langsung. Latihan: jika kappa_total Bi2Te3 = 1,20 W m⁻¹ K⁻¹ dengan kappa_e tetap 0,600 W m⁻¹ K⁻¹, hitung kappa_L (Jawaban: 0,600 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyajikan contoh pemisahan kontribusi termal dan fluktuasi massa, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum mekanisme 11A sampai 11D dengan contoh Bi2Te3 dan SiGe.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kappa_total sebagai kappa_L tanpa mengurangkan kontribusi elektron akan menghasilkan estimasi kisi yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rekayasa Nanostruktur untuk Menekan kappa_L</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rekayasa skala nano untuk mengurangi konduktivitas kisi kappa_L sambil menilai dampaknya terhadap transport elektron dan kestabilan struktur pada suhu operasi.</p>
  <details>
  <summary><h3>A. Superlattice dan antarmuka rapat sebagai penghalang fonon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hamburan fonon oleh antarmuka berulang dan pengaruh resistansi termal antarmuka terhadap konduktivitas efektif superlattice.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung konduktivitas efektif lapisan berulang dari ketebalan, konduktivitas tiap lapisan, dan resistansi termal antarmuka dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran panas tegak lurus lapisan, resistansi termal per luas mencakup resistansi tiap lapisan dan resistansi antarmuka, sehingga antarmuka tambahan dapat menurunkan konduktivitas efektif. Hamburan antarmuka paling efektif bagi fonon yang panjang gelombangnya sebanding dengan skala ketakteraturan atau periode struktur (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>k_eff adalah konduktivitas termal efektif dalam W m⁻¹ K⁻¹; d_i adalah ketebalan lapisan i dalam m; k_i adalah konduktivitas lapisan i dalam W m⁻¹ K⁻¹; R_K adalah resistansi termal satu antarmuka per luas dalam m² K W⁻¹; N adalah jumlah antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_eff = L/[Σ_i(d_i/k_i) + N R_K], dengan L = Σ_i d_i. Langkah 1: jumlahkan d_i/k_i dan N R_K untuk memperoleh resistansi termal per luas. Langkah 2: bagi L dengan jumlah tersebut untuk memperoleh k_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua lapisan masing-masing setebal 10 nm memiliki k_1 = 10 W m⁻¹ K⁻¹ dan k_2 = 2 W m⁻¹ K⁻¹; satu antarmuka memiliki R_K = 1,0 × 10⁻⁸ m² K W⁻¹. Resistansi total per luas = 10⁻⁸/10 + 10⁻⁸/2 + 10⁻⁸ = 1,6 × 10⁻⁸ m² K W⁻¹, sehingga k_eff = 2,0 × 10⁻⁸/1,6 × 10⁻⁸ = 1,25 W m⁻¹ K⁻¹. Latihan: hitung k_eff jika R_K menjadi 2,0 × 10⁻⁸ m² K W⁻¹ (Jawaban: 0,91 W m⁻¹ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada transport fonon dan resistansi antarmuka dalam superlattice, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar antarmuka nanoskala untuk 12B dan mengantar ke hamburan fonon oleh partikel pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kontribusi antarmuka sebagai resistansi seri tanpa memeriksa arah aliran panas dapat menghasilkan model yang keliru untuk geometri berlapis.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran batas nanokawat silikon yang menurunkan kappa 100 kali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penentuan kappa nanokawat silikon dari pengukuran konduktivitas termal dan pembandingan yang terukur dengan silikon bulk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio penurunan kappa dari dua nilai konduktivitas termal dan menyatakan hasilnya sebagai faktor penurunan tanpa mencampuradukkan rasio dengan persentase.</p>
  <h4>Poin bahasan</h4><p>Diameter nanokawat yang kecil meningkatkan hamburan fonon pada batas, sehingga konduktivitas termalnya dapat jauh di bawah nilai silikon bulk. Faktor penurunan harus dihitung sebagai rasio k_bulk terhadap k_nano pada suhu dan kondisi pembandingan yang dinyatakan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>k_bulk dan k_nano adalah konduktivitas termal silikon bulk dan nanokawat dalam W m⁻¹ K⁻¹; F = k_bulk/k_nano adalah faktor penurunan tanpa satuan; d adalah diameter nanokawat dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = k_bulk/k_nano. Langkah 1: nyatakan kedua konduktivitas dalam satuan yang sama dan kondisi suhu yang sebanding. Langkah 2: bagi k_bulk dengan k_nano; F = 100 berarti k_nano adalah 1/100 k_bulk.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk perbandingan numerik, ambil k_bulk = 148 W m⁻¹ K⁻¹ dan k_nano = 1,48 W m⁻¹ K⁻¹; F = 148/1,48 = 100, sehingga konduktivitas nanokawat 100 kali lebih rendah. Latihan: jika k_nano = 2,0 W m⁻¹ K⁻¹ dengan k_bulk tetap, tentukan F (Jawaban: 74).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengukuran dan rasio konduktivitas termal nanokawat silikon, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep hamburan batas dari 12A dan menyiapkan pembandingan mekanisme hamburan partikel pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut penurunan 100 kali sebagai penurunan 100 persen tidak tepat karena rasio 100 kali berarti nilai akhir tinggal satu per seratus nilai awal.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan nanopartikel tertanam untuk menghamburkan fonon menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan ukuran dan fraksi partikel tertanam agar hamburan tambahan terutama memengaruhi fonon menengah tanpa mengasumsikan semua spektrum fonon terhambur sama kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu relaksasi gabungan dari laju hamburan latar dan laju hamburan nanopartikel menggunakan kaidah laju Matthiessen.</p>
  <h4>Poin bahasan</h4><p>Nanopartikel tertanam dapat menambah hamburan elastik ketika ukuran partikel dan kontras sifat elastiknya sesuai dengan panjang gelombang fonon yang ditargetkan. Hamburan yang selektif terhadap bagian spektrum tertentu tidak menjamin penurunan kappa_L yang seragam untuk semua fonon (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>tau adalah waktu relaksasi fonon dalam s; tau_0 adalah waktu relaksasi latar dalam s; tau_p adalah waktu relaksasi akibat nanopartikel dalam s; Gamma = 1/tau adalah laju hamburan dalam s⁻¹; omega adalah frekuensi sudut fonon dalam rad s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/tau_total = 1/tau_0 + 1/tau_p. Langkah 1: ubah tiap waktu relaksasi menjadi laju dengan mengambil kebalikannya. Langkah 2: jumlahkan laju, lalu ambil kebalikannya untuk memperoleh tau_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tau_0 = 10 ps dan tau_p = 20 ps, maka 1/tau_total = 0,10 ps⁻¹ + 0,05 ps⁻¹ = 0,15 ps⁻¹, sehingga tau_total = 6,67 ps. Latihan: tentukan tau_total jika tau_0 = 8 ps dan tau_p = 8 ps (Jawaban: 4 ps).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hamburan fonon oleh nanopartikel tertanam dan waktu relaksasinya, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memperluas mekanisme hamburan batas pada 12B dan mengantar evaluasi dampak terhadap mobilitas elektron pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan waktu relaksasi secara langsung, bukan laju hamburannya, bertentangan dengan kaidah Matthiessen.</p>
  </details>
  <details>
  <summary><h3>D. Trade-off antara penurunan kappa_L dan mobilitas elektron mu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kompromi desain ketika struktur yang menghamburkan fonon juga dapat menghamburkan pembawa muatan dan mengubah mobilitas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan mobilitas dari perubahan waktu relaksasi elektron pada massa efektif yang tetap serta membandingkan arah perubahan itu dengan sasaran penurunan kappa_L.</p>
  <h4>Poin bahasan</h4><p>Mobilitas elektron bergantung pada waktu relaksasi momentum, sehingga antarmuka atau partikel yang menghamburkan fonon juga berpotensi menurunkan mobilitas jika turut menghamburkan elektron. Penilaian desain perlu membedakan mekanisme hamburan fonon dari hamburan pembawa muatan, bukan menyimpulkan mobilitas hanya dari penurunan kappa_L (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>mu adalah mobilitas elektron dalam m² V⁻¹ s⁻¹; e adalah besar muatan elementer dalam C; tau_e adalah waktu relaksasi momentum elektron dalam s; m* adalah massa efektif elektron dalam kg; kappa_L adalah konduktivitas termal kisi dalam W m⁻¹ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>mu = e tau_e/m*. Langkah 1: gunakan e = 1,602 × 10⁻¹⁹ C dan m* dalam kg untuk menghitung mu. Langkah 2: bandingkan mu sebelum dan sesudah rekayasa dengan m* tetap; rasio mu sesudah terhadap mu awal sama dengan rasio tau_e sesudah terhadap tau_e awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m* = 0,26 m_e dengan m_e = 9,109 × 10⁻³¹ kg dan tau_e = 1,00 × 10⁻¹³ s, mu = (1,602 × 10⁻¹⁹ × 1,00 × 10⁻¹³)/(0,26 × 9,109 × 10⁻³¹) = 0,0676 m² V⁻¹ s⁻¹. Jika tau_e turun menjadi 0,80 × 10⁻¹³ s pada m* tetap, mu menjadi 0,0541 m² V⁻¹ s⁻¹. Latihan: hitung mu untuk tau_e = 0,50 × 10⁻¹³ s pada m* yang sama (Jawaban: 0,0338 m² V⁻¹ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hubungan waktu relaksasi elektron dan mobilitas dalam trade-off terhadap kappa_L, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menilai konsekuensi elektronik dari strategi hamburan pada 12C dan menyiapkan pemeriksaan kestabilan struktur pada 12E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap hamburan fonon pasti menurunkan mobilitas elektron dengan proporsi yang sama mengabaikan perbedaan panjang gelombang dan mekanisme hamburan kedua pembawa.</p>
  </details>
  <details>
  <summary><h3>E. Kestabilan termal nanostruktur pada suhu operasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada laju difusi termal sebagai indikator awal perubahan ukuran partikel atau antarmuka yang dapat mengurangi efektivitas hamburan fonon saat operasi lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio koefisien difusi pada dua suhu dari energi aktivasi dan konstanta Boltzmann serta menjelaskan implikasinya bagi kestabilan nanostruktur.</p>
  <h4>Poin bahasan</h4><p>Difusi yang dipercepat pada suhu tinggi dapat memicu pengasaran partikel dan perubahan antarmuka, sehingga struktur yang mula-mula menekan kappa_L dapat berubah selama operasi. Perbandingan laju termal harus menggunakan suhu absolut dan energi aktivasi dalam satuan yang konsisten (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah koefisien difusi dalam m² s⁻¹; D_0 adalah prefaktor difusi dalam m² s⁻¹; E_a adalah energi aktivasi dalam J; k_B = 1,380649 × 10⁻²³ J K⁻¹; T adalah suhu absolut dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = D_0 exp[−E_a/(k_B T)]. Langkah 1: hitung eksponen tak berdimensi −E_a/(k_B T) dengan T dalam K. Langkah 2: kalikan D_0 dengan eksponensial tersebut untuk memperoleh D.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada difusi termal sebagai indikator kestabilan nanostruktur, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah trade-off mobilitas pada 12D dan menguji ketahanan strategi hamburan yang diperkenalkan pada 12A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius ke eksponen Arrhenius tanpa mengubahnya menjadi kelvin menghasilkan laju difusi yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Material Termoelektrik Utama Berdasarkan Rentang Suhu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan material termoelektrik menurut rentang suhu operasi, mekanisme kinerja, dan nilai ZT yang dilaporkan, tanpa menganggap nilai puncak sebagai jaminan kinerja perangkat.</p>
  <details>
  <summary><h3>A. Bi2Te3 untuk pendinginan Peltier dan suhu ruang (~300 K)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada paduan berbasis Bi2Te3 di sekitar suhu ruang, termasuk perbedaan komposisi sisi tipe-p dan tipe-n serta kaitannya dengan pendinginan Peltier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT Bi2Te3 dari koefisien Seebeck, konduktivitas listrik, konduktivitas termal, dan suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Bi2Te3 dan paduan terkait lazim digunakan di sekitar 300 K karena memiliki kinerja termoelektrik baik pada rentang suhu tersebut. Nilai ZT harus dihitung dengan parameter yang konsisten pada suhu operasi dan arah pengukuran yang sama (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ZT adalah angka kinerja tanpa satuan; S adalah koefisien Seebeck dalam V/K; σ adalah konduktivitas listrik dalam S/m; κ adalah konduktivitas termal dalam W/(m·K); T adalah suhu mutlak dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ. Langkah 1: ubah S ke V/K dan pastikan σ, κ, serta T memakai satuan yang tercantum. Langkah 2: hitung S²σT, lalu bagi hasilnya dengan κ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada 300 K, S = 200 μV/K = 2,00 × 10⁻⁴ V/K, σ = 1,00 × 10⁵ S/m, dan κ = 1,50 W/(m·K). ZT = (2,00 × 10⁻⁴)² × 1,00 × 10⁵ × 300 / 1,50 = 0,80. Latihan: jika κ menjadi 2,00 W/(m·K) dengan parameter lain tetap, berapa ZT? (Jawaban: 0,60.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sifat bahan dan penggunaannya dalam pendingin Peltier, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 13A memperkenalkan kelas suhu ruang sebelum 13B membahas material untuk rentang menengah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memasukkan S dalam μV/K langsung ke rumus tanpa mengubahnya menjadi V/K.</p>
  </details>
  <details>
  <summary><h3>B. PbTe dan tag-compounds untuk rentang menengah (500-800 K)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada PbTe dan material tellurida terkait, termasuk paduan TAGS yang berbasis AgSbTe2-GeTe, untuk operasi pada rentang menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT pada suhu operasi menengah dan membedakan PbTe dari TAGS berdasarkan suhu serta parameter termalnya.</p>
  <h4>Poin bahasan</h4><p>PbTe dan material terkait dapat mencapai kinerja tinggi pada rentang menengah melalui pengaturan konsentrasi pembawa dan pengurangan konduktivitas termal kisi. TAGS merujuk pada keluarga paduan AgSbTe2-GeTe, sehingga komposisi spesifik perlu disebut saat membandingkan data (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>PbTe adalah timbal telurida; TAGS adalah keluarga paduan AgSbTe2-GeTe; ZT tanpa satuan dihitung dari S dalam V/K, σ dalam S/m, T dalam K, dan κ dalam W/(m·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ. Langkah 1: konversikan koefisien Seebeck ke V/K dan gunakan semua parameter pada suhu yang sama. Langkah 2: kalikan S² dengan σ dan T, kemudian bagi dengan κ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk PbTe pada 700 K, S = 200 μV/K = 2,00 × 10⁻⁴ V/K, σ = 8,00 × 10⁴ S/m, dan κ = 1,60 W/(m·K). ZT = (2,00 × 10⁻⁴)² × 8,00 × 10⁴ × 700 / 1,60 = 1,40. Latihan: jika κ menjadi 2,00 W/(m·K) dengan parameter lain tetap, berapa ZT? (Jawaban: 1,12.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada PbTe, TAGS, dan perhitungan kinerja rentang menengah, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 13B meneruskan pembahasan dari 13A ke suhu menengah dan menyiapkan perbandingan dengan SiGe pada 13C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut seluruh TAGS sebagai PbTe, padahal TAGS adalah keluarga paduan AgSbTe2-GeTe yang berbeda komposisi.</p>
  </details>
  <details>
  <summary><h3>C. SiGe untuk generator radioisotop suhu tinggi (RTG  lebih besar dari  1000 K)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada silikon-germanium sebagai pasangan material tipe-p dan tipe-n untuk modul generator termoelektrik yang bekerja pada suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT SiGe pada suhu di atas 1000 K dan mengaitkan hasilnya dengan kompromi antara konduktivitas listrik dan termal.</p>
  <h4>Poin bahasan</h4><p>SiGe digunakan dalam generator termoelektrik suhu tinggi, termasuk rancangan RTG, karena dapat mempertahankan fungsi pada suhu operasi tinggi. Evaluasi kinerjanya memerlukan pengukuran parameter transport pada suhu aktual, bukan nilai suhu ruang (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>SiGe adalah paduan silikon-germanium; RTG adalah generator termoelektrik radioisotop; S dinyatakan dalam V/K, σ dalam S/m, κ dalam W/(m·K), T dalam K, dan ZT tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ. Langkah 1: masukkan suhu mutlak di atas 1000 K serta S dalam V/K. Langkah 2: hitung S²σT dan bagi dengan κ untuk memperoleh ZT.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada 1200 K, SiGe memiliki S = 200 μV/K = 2,00 × 10⁻⁴ V/K, σ = 5,00 × 10⁴ S/m, dan κ = 5,00 W/(m·K). ZT = (2,00 × 10⁻⁴)² × 5,00 × 10⁴ × 1200 / 5,00 = 0,48. Latihan: jika κ turun menjadi 4,00 W/(m·K) dengan parameter lain tetap, berapa ZT? (Jawaban: 0,60.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas SiGe sebagai bahan termoelektrik suhu tinggi, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 13C membahas kelas suhu tinggi setelah 13B dan mendahului alternatif bahan pada 13D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyimpulkan bahwa nilai ZT pada suhu ruang mewakili SiGe saat beroperasi di atas 1000 K.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif ramah lingkungan: SnSe, Mg3Sb2, dan oksida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada potensi SnSe, Mg3Sb2, dan oksida termoelektrik dengan mempertimbangkan komposisi, stabilitas, ketersediaan unsur, dan rentang operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT contoh Mg3Sb2 dan menyebutkan alasan perbandingan bahan alternatif perlu memasukkan stabilitas serta komposisi.</p>
  <h4>Poin bahasan</h4><p>SnSe, Mg3Sb2, dan oksida menawarkan jalur pengembangan dengan pertimbangan ketersediaan unsur, kestabilan, atau toleransi lingkungan yang berbeda. Nilai kinerja yang dilaporkan bergantung pada struktur, komposisi, dan kondisi pengukuran, sehingga angka puncak tidak otomatis mewakili modul (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>SnSe adalah timah selenida; Mg3Sb2 adalah magnesium antimonida; oksida termoelektrik adalah bahan berbasis oksida; ZT tanpa satuan menggunakan S dalam V/K, σ dalam S/m, κ dalam W/(m·K), dan T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ. Langkah 1: konversikan S dari μV/K ke V/K dan samakan suhu pengukuran semua parameter. Langkah 2: substitusikan parameter ke rumus dan bagi S²σT dengan κ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk Mg3Sb2 pada 500 K, S = 180 μV/K = 1,80 × 10⁻⁴ V/K, σ = 6,00 × 10⁴ S/m, dan κ = 1,20 W/(m·K). ZT = (1,80 × 10⁻⁴)² × 6,00 × 10⁴ × 500 / 1,20 = 0,81. Latihan: jika σ menjadi 4,00 × 10⁴ S/m dengan parameter lain tetap, berapa ZT? (Jawaban: 0,54.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan alternatif SnSe, Mg3Sb2, dan oksida dari sisi bahan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 13D memperluas kelas bahan setelah 13C dan menyediakan dasar material untuk perbandingan pada 13E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap satu nilai ZT puncak SnSe berlaku untuk semua sampel, orientasi kristal, dan rentang suhu.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan nilai ZT puncak tiap kelas material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan kisaran nilai ZT puncak yang dilaporkan untuk kelas bahan, dengan mencatat bahwa kondisi, komposisi, dan bentuk sampel memengaruhi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan nilai ZT contoh dari beberapa kelas dan menjelaskan mengapa perbandingan puncak tidak cukup untuk memilih bahan perangkat.</p>
  <h4>Poin bahasan</h4><p>Sebagai gambaran literatur, nilai puncak yang sering dikutip berada sekitar 1 untuk Bi2Te3, sekitar 2 untuk PbTe atau TAGS, dan sekitar 1 untuk SiGe, dengan variasi menurut sampel dan kondisi ukur. Nilai sekitar 2,6 pada SnSe kristal tunggal dan nilai tinggi pada Mg3Sb2 merupakan capaian khusus yang tidak boleh disamakan dengan kinerja semua sampel atau oksida (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ZT adalah angka kinerja tanpa satuan; nilai puncak adalah nilai tertinggi yang dilaporkan untuk sampel dan kondisi tertentu; PF atau faktor daya adalah S²σ dalam W/(m·K²).</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S²σT/κ. Langkah 1: susun nilai ZT hanya jika suhu dan kondisi ukur dilaporkan bersama. Langkah 2: bandingkan nilai tersebut sebagai capaian sampel, bukan sebagai jaminan kinerja modul.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: perbandingan ilustratif nilai puncak yang dilaporkan: Bi2Te3 1,0; PbTe atau TAGS 2,0; SiGe 1,0; SnSe kristal tunggal 2,6; Mg3Sb2 1,5; oksida 0,5. Urutan menurun untuk angka contoh ini ialah SnSe 2,6, PbTe atau TAGS 2,0, Mg3Sb2 1,5, Bi2Te3 dan SiGe masing-masing 1,0, lalu oksida 0,5. Latihan: berapa selisih angka contoh SnSe dan Bi2Te3? (Jawaban: 1,6.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan angka ZT puncak sebagai konteks material, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 13E merangkum kelas material yang dibahas pada 13A hingga 13D tanpa memperkenalkan kelas baru.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah membandingkan nilai puncak dari suhu, orientasi, atau jenis sampel berbeda seolah-olah diperoleh pada kondisi identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Generator Termoelektrik (TEG) dan Pendingin Peltier</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur, batas kinerja, rugi internal, dan contoh penggunaan TEG serta pendingin Peltier, tanpa menguraikan desain rangkaian kendali atau analisis perpindahan panas makroskopik.</p>
  <details>
  <summary><h3>A. Konstruksi pasangan kaki tipe-n dan tipe-p secara seri elektrik/paralel termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana kaki semikonduktor tipe-n dan tipe-p disusun untuk menghasilkan tegangan termoelektrik dengan aliran panas melalui pasangan kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tegangan rangkaian terbuka dari jumlah pasangan, koefisien Seebeck relatif, dan beda suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam satu pasangan, kaki tipe-n dan tipe-p dihubungkan secara elektrik seri agar kontribusi tegangan Seebeck-nya bertambah, sedangkan pelat keramik menempatkan kaki-kaki itu pada lintasan termal paralel antara sisi panas dan sisi dingin. Untuk N pasangan identik dengan beda koefisien Seebeck αp − αn, tegangan rangkaian terbuka ideal adalah N(αp − αn)ΔT. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah pasangan tanpa satuan; αp dan αn adalah koefisien Seebeck kaki tipe-p dan tipe-n dalam V/K; ΔT = TH − TC adalah beda suhu dalam K; V_oc adalah tegangan rangkaian terbuka dalam V.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_oc = N(αp − αn)ΔT. Langkah 1: hitung beda koefisien Seebeck Δα = αp − αn. Langkah 2: kalikan Δα dengan ΔT dan N untuk memperoleh V_oc.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil N = 20, αp = 200 μV/K, αn = −200 μV/K, dan ΔT = 100 K; maka Δα = 400 μV/K = 0,0004 V/K dan V_oc = 20 × 0,0004 × 100 = 0,80 V. Latihan: untuk N = 10 dan ΔT = 50 K dengan Δα yang sama, hitung V_oc (Jawaban: 0,20 V).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada susunan pasangan dan tegangan ideal, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14A menjadi dasar susunan modul untuk 14B, sedangkan 14B beralih dari tegangan pasangan ke batas efisiensi konversi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menjumlahkan besar koefisien kedua kaki dengan tanda yang sama, padahal kontribusi pasangan ditentukan oleh beda bertanda αp − αn.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan efisiensi maksimum TEG sebagai fungsi ZT dan T_H/T_C</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan efisiensi maksimum generator dengan faktor merit tak berdimensi dan suhu sisi panas serta dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi maksimum ideal TEG dari nilai ZT rata-rata dan suhu absolut kedua sisi.</p>
  <h4>Poin bahasan</h4><p>Untuk sifat material efektif yang diwakili ZT rata-rata, batas efisiensi generator ideal memuat faktor Carnot dan faktor koreksi termoelektrik. Suhu TH dan TC wajib dinyatakan dalam kelvin, dan rumus tersebut mengasumsikan nilai ZT representatif pada rentang suhu operasi. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>η_max adalah efisiensi maksimum tanpa satuan; TH dan TC adalah suhu sisi panas dan dingin dalam K dengan TH  lebih besar dari  TC; ZT̄ adalah faktor merit tak berdimensi yang dirata-ratakan pada rentang operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>η_max = ((TH − TC)/TH) × (√(1 + ZT̄) − 1)/(√(1 + ZT̄) + TC/TH). Langkah 1: hitung rasio suhu TC/TH dan akar √(1 + ZT̄). Langkah 2: substitusikan keduanya bersama faktor Carnot (TH − TC)/TH, lalu ubah hasil ke persen bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk TH = 600 K, TC = 300 K, dan ZT̄ = 1, faktor Carnot = 0,5 dan √(1 + ZT̄) = 1,4142; η_max = 0,5 × (1,4142 − 1)/(1,4142 + 0,5) = 0,1082, atau sekitar 10,82%. Latihan: dengan suhu yang sama dan ZT̄ = 0, hitung η_max (Jawaban: 0%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan membatasi perhitungan pada efisiensi maksimum ideal berbasis ZT̄ dan suhu, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14B memakai struktur modul dari 14A dan menyediakan konteks perbandingan kinerja bagi pendingin Peltier pada 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah memasukkan suhu dalam derajat Celsius ke rasio suhu, sehingga faktor efisiensi menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien kinerja (COP) maksimum pada modul pendingin Peltier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas COP pendingin termoelektrik sebagai fungsi beda suhu dan faktor merit modul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung COP maksimum ideal untuk suhu sisi dingin dan panas serta ZT̄ yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>COP pendingin didefinisikan sebagai laju panas yang diambil dari sisi dingin dibagi daya listrik masukan, sehingga nilainya tidak sama dengan efisiensi pembangkitan listrik. Batas COP maksimum ideal bergantung pada rasio suhu absolut dan ZT̄, serta menurun ketika beda suhu operasi membesar pada kondisi material yang sama. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>COP_max adalah koefisien kinerja maksimum tanpa satuan; TC dan TH adalah suhu sisi dingin dan panas dalam K; ΔT = TH − TC dalam K; ZT̄ adalah faktor merit tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>COP_max = (TC/ΔT) × (√(1 + ZT̄) − TH/TC)/(√(1 + ZT̄) + 1). Langkah 1: hitung ΔT dan √(1 + ZT̄). Langkah 2: substitusikan TC/ΔT serta TH/TC ke persamaan untuk memperoleh COP tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk TC = 280 K, TH = 300 K, dan ZT̄ = 1, ΔT = 20 K dan √(1 + ZT̄) = 1,4142; COP_max = (280/20) × (1,4142 − 300/280)/(1,4142 + 1) = 14 × 0,3428/2,4142 ≈ 1,99. Latihan: jika TC = 280 K, TH = 300 K, dan ZT̄ = 0, hitung COP maksimum ideal (Jawaban: 14).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada COP maksimum ideal modul Peltier, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14C menggunakan konsep material dari 14B dan menjadi dasar untuk menilai pengaruh rugi kontak serta jembatan termal pada 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menafsirkan COP sebagai persentase efisiensi, padahal COP adalah rasio panas yang dipindahkan terhadap daya listrik masukan dan dapat melebihi satu.</p>
  </details>
  <details>
  <summary><h3>D. Rugi kontak listrik dan jembatan termal pada pelat keramik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengkuantifikasi pemanasan Joule di kontak listrik dan kebocoran panas melalui pelat keramik sebagai jalur termal parasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rugi daya kontak dan laju panas konduksi melalui pelat dari parameter listrik dan geometri yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Kontak listrik dengan resistansi R_k menghasilkan panas Joule P_k = I²R_k, yang mengurangi daya bersih generator atau menambah beban pendinginan. Pelat keramik yang menghubungkan sisi panas dan dingin juga dapat menjadi jembatan termal, dengan laju konduksi ideal sebanding dengan konduktivitas, luas, dan beda suhu serta berbanding terbalik dengan tebalnya. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>P_k adalah daya rugi kontak dalam W; I adalah arus dalam A; R_k adalah resistansi kontak dalam Ω; Q̇_b adalah laju panas jembatan dalam W; k adalah konduktivitas termal dalam W/(m·K); A adalah luas dalam m²; L adalah tebal dalam m; ΔT adalah beda suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_k = I²R_k dan Q̇_b = kAΔT/L. Langkah 1: hitung rugi listrik dengan mengalikan kuadrat arus dengan resistansi kontak. Langkah 2: hitung panas jembatan dengan memasukkan k, A, ΔT, dan L ke persamaan konduksi satu dimensi keadaan tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I = 2 A dan R_k = 0,05 Ω, P_k = 2² × 0,05 = 0,20 W; untuk pelat dengan k = 25 W/(m·K), A = 1,0 × 10⁻⁴ m², L = 1,0 × 10⁻³ m, dan ΔT = 50 K, Q̇_b = 25 × 1,0 × 10⁻⁴ × 50/(1,0 × 10⁻³) = 125 W. Latihan: jika arus turun menjadi 1 A dengan R_k tetap, hitung P_k (Jawaban: 0,05 W).</p>
  <h4>Batas Cakupan</h4><p>Cakupan memakai model rugi kontak terpusat dan konduksi satu dimensi pelat, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14D menerapkan batas ideal dari 14B dan 14C pada modul nyata, lalu menyiapkan pembahasan aplikasi pada 14E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menganggap semua panas yang melewati pelat keramik sebagai panas berguna, padahal aliran dari sisi panas langsung ke sisi dingin merupakan jembatan termal parasit.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi nyata: pemanen panas buang industri dan wahana Voyager</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pemanenan panas buang industri dengan generator termoelektrik radioisotop yang memasok daya pada wahana Voyager.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan daya listrik dari panas buang berdasarkan efisiensi dan membedakan prinsip sumber panas industri dari sumber radioisotop Voyager.</p>
  <h4>Poin bahasan</h4><p>Pada pemanenan panas buang industri, TEG mengubah sebagian panas yang tersedia menjadi listrik, sehingga estimasi awal daya listrik menggunakan hasil kali laju panas masuk dan efisiensi konversi. Wahana Voyager menggunakan radioisotope thermoelectric generator, yang mengubah panas peluruhan radioisotop menjadi listrik melalui pasangan termoelektrik, bukan dengan memanen panas buang proses industri. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_in adalah laju panas masuk dalam W; η adalah efisiensi konversi tanpa satuan; P_el adalah daya listrik keluaran dalam W; RTG adalah generator termoelektrik radioisotop.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_el = ηQ̇_in. Langkah 1: ubah efisiensi persen menjadi pecahan desimal. Langkah 2: kalikan pecahan efisiensi dengan laju panas masuk untuk memperoleh estimasi daya listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit pemanen panas buang menerima Q̇_in = 10 kW dan memiliki efisiensi konversi 5%; P_el = 0,05 × 10 kW = 0,50 kW atau 500 W. Latihan: untuk Q̇_in = 4 kW dan efisiensi 5%, hitung daya listrik (Jawaban: 200 W).</p>
  <h4>Batas Cakupan</h4><p>Cakupan membatasi contoh pada estimasi daya sederhana dan fungsi umum RTG Voyager, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14E merangkum penerapan konsep modul pada 14A, batas ideal pada 14B dan 14C, serta rugi nyata pada 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut Voyager sebagai pemanen panas buang industri, padahal sumber panas RTG-nya adalah peluruhan radioisotop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terhitung: Desain Modul Bi2Te3</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan satu set parameter ilustratif Bi2Te3 pada 300 K untuk menghitung kinerja modul dengan sifat bahan dianggap konstan, bukan untuk menyatakan nilai universal semua sampel Bi2Te3.</p>
  <details>
  <summary><h3>A. Menentukan S, sigma, kappa_e, dan kappa_L bahan Bi2Te3 pada 300 K</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan data ilustratif Bi2Te3 berupa S = 200 μV/K, sigma = 1,00 × 10^5 S/m, kappa_L = 0,800 W/(m·K), serta bilangan Lorenz L = 2,44 × 10^-8 W·Ω/K² untuk memperkirakan kappa_e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kappa_e dan kappa total pada 300 K dari data yang diberikan, dengan hasil masing-masing 0,732 dan 1,532 W/(m·K).</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal elektronik diperkirakan menggunakan hukum Wiedemann-Franz, kappa_e = L sigma T, sedangkan konduktivitas termal kisi kappa_L diperlakukan sebagai data terpisah. Nilai L yang dipilih merupakan pendekatan untuk contoh ini dan bukan konstanta tepat bagi semua kondisi Bi2Te3 (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K; sigma adalah konduktivitas listrik dalam S/m; kappa_e dan kappa_L masing-masing adalah konduktivitas termal elektronik dan kisi dalam W/(m·K); L adalah bilangan Lorenz dalam W·Ω/K²; T adalah suhu dalam K; kappa_total = kappa_e + kappa_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_e = L sigma T dan kappa_total = kappa_e + kappa_L. Langkah 1: hitung kappa_e = (2,44 × 10^-8)(1,00 × 10^5)(300) = 0,732 W/(m·K). Langkah 2: jumlahkan kappa_total = 0,732 + 0,800 = 1,532 W/(m·K).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan data tersebut, kappa_e = 0,732 W/(m·K) dan kappa_total = 1,532 W/(m·K). Latihan: jika kappa_L = 0,900 W/(m·K) sementara data lain tetap, tentukan kappa_total (Jawaban: 1,632 W/(m·K)).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada parameter transport bahan Bi2Te3 dalam model sederhana, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 15A menyediakan data yang dipakai 15B untuk menghitung PF dan ZT.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menjumlahkan kappa_e dan kappa_L sebelum menghitung kappa_e dari L sigma T.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung power factor PF dan nilai ZT gabungan</h3></summary>
  <p><strong>Catatan:</strong> Gunakan data 15A untuk menghitung PF = S² sigma dan ZT dengan kappa_total sebagai penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh PF = 4,00 × 10^-3 W/(m·K²) dan ZT = 0,783 pada 300 K dari parameter contoh.</p>
  <h4>Poin bahasan</h4><p>Power factor menggabungkan koefisien Seebeck dan konduktivitas listrik melalui PF = S² sigma, sehingga S harus dinyatakan dalam V/K saat memakai satuan SI. Faktor mutu tak berdimensi dihitung sebagai ZT = S² sigma T/kappa_total dan bergantung pada konduktivitas termal total, bukan hanya komponen kisi (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>PF adalah power factor dalam W/(m·K²); ZT adalah faktor mutu tak berdimensi; S dalam V/K; sigma dalam S/m; T dalam K; kappa_total dalam W/(m·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = S² sigma dan ZT = PF T/kappa_total. Langkah 1: ubah S = 200 μV/K menjadi 2,00 × 10^-4 V/K, lalu hitung PF = (2,00 × 10^-4)²(1,00 × 10^5) = 4,00 × 10^-3 W/(m·K²). Langkah 2: hitung ZT = (4,00 × 10^-3)(300)/1,532 = 0,783.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data 15A, PF = 0,00400 W/(m·K²) dan ZT = 0,783 pada 300 K. Latihan: jika S tetap dan sigma turun menjadi 8,00 × 10^4 S/m, berapa PF (Jawaban: 0,00320 W/(m·K²)).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada PF dan ZT bahan dalam pendekatan sifat konstan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 15B memakai parameter 15A, sedangkan ZT hasilnya menjadi masukan untuk taksiran efisiensi pada 15C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis nyata ialah memasukkan S = 200 langsung tanpa mengubah μV/K menjadi V/K, yang membuat PF meleset dengan faktor satu juta.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir efisiensi konversi untuk Delta T = 100 K</h3></summary>
  <p><strong>Catatan:</strong> Taksir efisiensi maksimum ideal dengan ZT dianggap konstan sebesar 0,783 dan suhu sisi panas serta dingin masing-masing 350 K dan 250 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi ideal sekitar 4,67% untuk rentang suhu 250 K hingga 350 K dengan pendekatan ZT konstan.</p>
  <h4>Poin bahasan</h4><p>Untuk beda suhu 100 K dengan suhu rata-rata 300 K, pilih Th = 350 K dan Tc = 250 K agar T rata-rata konsisten dengan ZT pada 15B. Rumus efisiensi maksimum generator termoelektrik mengasumsikan sifat efektif konstan sepanjang rentang suhu dan tidak memasukkan rugi kontak atau ketidakseragaman bahan (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta T = Th - Tc dalam K; Th adalah suhu sisi panas dalam K; Tc adalah suhu sisi dingin dalam K; ZT adalah faktor mutu efektif tak berdimensi; eta adalah efisiensi dalam bentuk pecahan atau persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>eta = (Delta T/Th) × (sqrt(1 + ZT) - 1)/(sqrt(1 + ZT) + Tc/Th). Langkah 1: gunakan ZT = 0,783 sehingga sqrt(1 + ZT) = 1,335. Langkah 2: substitusikan Th = 350 K, Tc = 250 K, dan Delta T = 100 K untuk memperoleh eta = (100/350)(0,335)/(1,335 + 250/350) = 0,0467 = 4,67%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan asumsi tersebut, efisiensi maksimum ideal adalah 4,67%, bukan jaminan efisiensi modul nyata. Latihan: dengan ZT tetap 0,783 dan Th = 350 K, Tc = 300 K, hitung efisiensi ideal (Jawaban: sekitar 2,12%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada taksiran efisiensi ideal dari model ZT konstan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 15C menggunakan ZT dari 15B, sedangkan 15D kembali menguraikan komponen konduktivitas termal dari 15A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah memakai Delta T/Th dengan suhu rata-rata sebagai Th, padahal penyebut rumus adalah suhu sisi panas.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung rasio konduktivitas elektronik terhadap total</h3></summary>
  <p><strong>Catatan:</strong> Hitung bagian konduktivitas termal total yang berasal dari elektron menggunakan kappa_e dan kappa_total hasil 15A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan rasio kappa_e/kappa_total sebesar 0,478, atau sekitar 47,8%, untuk set data contoh.</p>
  <h4>Poin bahasan</h4><p>Rasio elektronik terhadap total dinyatakan sebagai f_e = kappa_e/(kappa_e + kappa_L), sehingga kedua kontribusi termal harus memakai satuan yang sama. Dengan data 15A, hasilnya menunjukkan bahwa kontribusi elektronik kurang dari separuh kappa_total, sementara sisanya berasal dari kisi dalam model penjumlahan ini (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>f_e adalah fraksi konduktivitas termal elektronik yang tak berdimensi; kappa_e adalah konduktivitas termal elektronik dalam W/(m·K); kappa_L adalah konduktivitas termal kisi dalam W/(m·K); kappa_total = kappa_e + kappa_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_e = kappa_e/kappa_total = kappa_e/(kappa_e + kappa_L). Langkah 1: gunakan kappa_e = 0,732 dan kappa_L = 0,800 W/(m·K), sehingga kappa_total = 1,532 W/(m·K). Langkah 2: hitung f_e = 0,732/1,532 = 0,478, lalu kalikan 100% untuk memperoleh 47,8%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data contoh, rasio elektronik terhadap total adalah 0,478 atau 47,8%. Latihan: jika kappa_e = 0,600 W/(m·K) dan kappa_L = 0,900 W/(m·K), tentukan rasionya (Jawaban: 0,400 atau 40,0%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pembagian kontribusi kappa_e dan kappa_L dalam model bahan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 15D menggunakan hasil 15A dan menyediakan acuan konduktivitas termal untuk perbandingan optimasi pada 15E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah membagi kappa_e dengan kappa_L, bukan dengan kappa_total, lalu menyebut hasilnya sebagai fraksi terhadap total.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi apakah peningkatan S 10% lebih baik dari penurunan kappa_L 20%</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kedua perubahan secara terpisah terhadap ZT awal 0,783 dengan parameter lain tetap dan gunakan kappa_e dari 15A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyimpulkan bahwa peningkatan S sebesar 10% menghasilkan ZT sekitar 0,946, lebih tinggi daripada ZT sekitar 0,875 dari penurunan kappa_L sebesar 20% dalam kondisi contoh.</p>
  <h4>Poin bahasan</h4><p>Pada sigma tetap, kenaikan S sebesar 10% menaikkan PF dengan faktor 1,10² = 1,21, sementara kappa_total tetap 1,532 W/(m·K). Penurunan kappa_L sebesar 20% mengubahnya menjadi 0,640 W/(m·K) dan kappa_total menjadi 1,372 W/(m·K), sehingga perbandingan harus dilakukan pada ZT, bukan hanya pada perubahan satu parameter (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K; sigma adalah konduktivitas listrik dalam S/m; PF adalah S² sigma dalam W/(m·K²); kappa_L, kappa_e, dan kappa_total bersatuan W/(m·K); ZT adalah faktor mutu tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S² sigma T/kappa_total. Langkah 1: untuk S baru = 1,10S, hitung PF baru = 1,21(0,00400) = 0,00484 W/(m·K²) dan ZT baru = (0,00484)(300)/1,532 = 0,948. Langkah 2: untuk kappa_L baru = 0,80(0,800) = 0,640 W/(m·K), hitung kappa_total baru = 0,732 + 0,640 = 1,372 W/(m·K) dan ZT baru = (0,00400)(300)/1,372 = 0,875.</p>
  <h4>Contoh &amp; latihan</h4><p>Dibandingkan ZT awal 0,783, kenaikan S 10% memberi ZT 0,948 atau kenaikan sekitar 21,0%, sedangkan penurunan kappa_L 20% memberi ZT 0,875 atau kenaikan sekitar 11,8%; pada asumsi ini, peningkatan S lebih baik. Latihan: jika S naik 5% dengan parameter lain tetap, tentukan ZT baru (Jawaban: sekitar 0,862).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perbandingan dua perubahan parameter secara terpisah dengan sifat lain tetap, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 15E memakai PF dari 15B dan pembagian konduktivitas dari 15D untuk membandingkan strategi peningkatan kinerja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menganggap kenaikan S sebesar 10% hanya menaikkan PF sebesar 10%, padahal PF sebanding dengan kuadrat S sehingga naik 21% jika sigma tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Analisis Transpor Termal dan ZT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kesalahan interpretasi dan pengukuran yang mengubah estimasi konduktivitas termal, daya termoelektrik, dan ZT, tanpa membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor secara rinci.</p>
  <details>
  <summary><h3>A. Melupakan kontribusi kappa_e saat menaikkan doping untuk mengejar PF</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa kenaikan konduktivitas listrik akibat doping dapat menaikkan PF sekaligus memperbesar kontribusi elektronik terhadap konduktivitas termal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung PF dan kappa_e untuk dua kondisi doping serta menjelaskan mengapa kenaikan PF saja tidak memastikan kenaikan ZT.</p>
  <h4>Poin bahasan</h4><p>Daya termoelektrik PF adalah S²σ, sedangkan dalam pendekatan Wiedemann-Franz kontribusi elektronik terhadap konduktivitas termal diperkirakan sebagai kappa_e = LσT. Karena ZT = S²σT/(kappa_e + kappa_l), kenaikan σ dapat menaikkan PF dan kappa_e secara bersamaan, sehingga dampak akhirnya harus dinilai dengan konduktivitas termal total (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K, σ adalah konduktivitas listrik dalam S/m, L adalah bilangan Lorenz dalam W Ω K⁻², T adalah suhu dalam K, kappa_e dan kappa_l masing-masing adalah konduktivitas termal elektronik dan kisi dalam W/(m K), PF dalam W/(m K²), dan ZT tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = S²σ; kappa_e = LσT; ZT = PF T/(kappa_e + kappa_l). Langkah 1: hitung PF dan kappa_e untuk setiap kondisi doping; langkah 2: jumlahkan kappa_e dengan kappa_l lalu bandingkan ZT, bukan PF saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 300 K, ambil L = 2,0 × 10⁻⁸ W Ω K⁻². Kondisi 1 memiliki S = 200 μV/K, σ = 1,0 × 10⁵ S/m, dan kappa_l = 1,0 W/(m K), sehingga PF = 0,0040 W/(m K²), kappa_e = 0,60 W/(m K), dan ZT = 0,0040 × 300/1,60 = 0,75. Kondisi 2 memiliki S = 150 μV/K, σ = 2,0 × 10⁵ S/m, dan kappa_l = 1,0 W/(m K), sehingga PF = 0,0045 W/(m K²), kappa_e = 1,20 W/(m K), dan ZT = 0,0045 × 300/2,20 ≈ 0,614; PF naik tetapi ZT turun. Latihan: untuk kondisi 2, hitung ZT jika kappa_l = 0,50 W/(m K) (Jawaban: 0,0045 × 300/1,70 ≈ 0,794).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kaitan doping, PF, kappa_e, dan ZT, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 16A menjadi dasar untuk 16B, yang membahas pemilihan bilangan Lorenz saat memperkirakan kappa_e.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyimpulkan ZT pasti meningkat dari kenaikan PF tanpa menghitung kenaikan kappa_e dan kappa_l.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan konstanta L_0 logam bebas pada semikonduktor non-degenerat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi penggunaan bilangan Lorenz Sommerfeld L_0 pada bahan yang memenuhi asumsi logam degenerat dan menekankan bahwa semikonduktor non-degenerat memerlukan estimasi yang sesuai dengan statistik pembawanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan estimasi kappa_e dari L_0 dan suatu nilai L semikonduktor yang dinyatakan eksplisit, lalu mengidentifikasi selisih hasilnya.</p>
  <h4>Poin bahasan</h4><p>Nilai Sommerfeld L_0 = 2,44 × 10⁻⁸ W Ω K⁻² berlaku sebagai pendekatan bagi pembawa terdegenerasi dengan kondisi hamburan yang sesuai, bukan konstanta universal bagi semua semikonduktor. Pada semikonduktor non-degenerat, bilangan Lorenz bergantung pada statistik pembawa dan mekanisme hamburan, sehingga penggunaan L_0 tanpa verifikasi dapat membias estimasi kappa_e (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>L_0 adalah bilangan Lorenz Sommerfeld dalam W Ω K⁻²; L adalah bilangan Lorenz bahan; σ adalah konduktivitas listrik dalam S/m; T adalah suhu dalam K; kappa_e adalah konduktivitas termal elektronik dalam W/(m K).</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa_e = LσT. Langkah 1: tentukan apakah pembawa bersifat degenerat dan pilih L yang sesuai dengan model serta asumsi hamburan; langkah 2: kalikan L, σ, dan T untuk memperoleh estimasi kappa_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai perbandingan ilustratif pada 300 K dengan σ = 1,0 × 10⁵ S/m, penggunaan L_0 = 2,44 × 10⁻⁸ W Ω K⁻² memberi kappa_e = 0,732 W/(m K). Jika untuk semikonduktor non-degenerat model yang digunakan memberikan L = 1,50 × 10⁻⁸ W Ω K⁻², hasilnya kappa_e = 0,450 W/(m K), yaitu 0,282 W/(m K) lebih kecil; nilai L semikonduktor di sini merupakan asumsi model ilustratif, bukan nilai universal. Latihan: hitung kappa_e dengan L = 1,50 × 10⁻⁸ W Ω K⁻², σ = 2,0 × 10⁵ S/m, dan T = 300 K (Jawaban: 0,900 W/(m K)).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pemilihan L untuk estimasi kappa_e, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 16B menerapkan perhitungan kappa_e dari 16A dengan perhatian khusus pada asumsi bilangan Lorenz.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah memasukkan L_0 secara otomatis pada bahan non-degenerat tanpa memeriksa statistik pembawa dan model hamburannya.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan kehilangan panas kontak/radiasi saat mengukur ZT</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bias pada pengukuran kappa ketika daya pemanas yang terbaca mencakup kehilangan panas ke lingkungan atau melalui jalur kontak yang tidak melewati spesimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengoreksi daya panas spesimen, menghitung kappa dari geometri dan beda suhu, lalu menilai akibatnya terhadap ZT.</p>
  <h4>Poin bahasan</h4><p>Dalam pengukuran keadaan tunak, daya yang benar-benar mengalir melalui spesimen harus dipisahkan dari kehilangan panas parasit, misalnya radiasi atau aliran melalui kontak dan penyangga. Jika seluruh daya pemanas dianggap melewati spesimen, kappa hasil hitung dapat terlalu besar dan ZT yang dihitung dari kappa tersebut menjadi terlalu kecil (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_heater adalah daya pemanas dalam W, Q_loss adalah daya kehilangan panas parasit dalam W, Q_sample = Q_heater − Q_loss adalah daya melalui spesimen dalam W, ℓ adalah panjang spesimen dalam m, A adalah luas penampang dalam m², ΔT adalah beda suhu dalam K, dan kappa adalah konduktivitas termal dalam W/(m K).</p>
  <h4>Rumus &amp; prosedur</h4><p>kappa = Q_sample ℓ/(AΔT), dengan Q_sample = Q_heater − Q_loss; ZT = S²σT/kappa_total. Langkah 1: ukur atau estimasi Q_loss dan hitung Q_sample; langkah 2: gunakan Q_sample pada persamaan kappa, lalu hitung ulang ZT dengan kappa_total yang telah dikoreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah spesimen memiliki ℓ = 0,010 m, A = 1,0 × 10⁻⁶ m², ΔT = 10 K, Q_heater = 0,120 W, dan Q_loss = 0,020 W. Maka Q_sample = 0,100 W dan kappa = 0,100 × 0,010/(1,0 × 10⁻⁶ × 10) = 100 W/(m K); tanpa koreksi, hasilnya 120 W/(m K). Jika S = 200 μV/K, σ = 1,0 × 10⁵ S/m, dan T = 300 K, ZT berdasarkan kappa terkoreksi adalah 0,0040 × 300/100 = 0,012, sedangkan hasil tanpa koreksi adalah 0,010. Latihan: jika Q_loss menjadi 0,030 W dengan parameter geometri dan ΔT yang sama, hitung kappa terkoreksi (Jawaban: 90 W/(m K)).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada koreksi kehilangan panas parasit dalam pengukuran kappa dan dampaknya pada ZT, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 16C menghubungkan estimasi kappa dari 16A dan 16B dengan mutu pengukuran sebelum nilai ZT dibandingkan pada 16D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menggunakan seluruh daya pemanas sebagai Q_sample meskipun sebagian daya hilang melalui radiasi, kontak, atau penyangga.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan nilai ZT puncak lokal dengan ZT rata-rata operasional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ZT tertinggi pada satu suhu dari nilai yang mewakili rentang suhu kerja, tanpa menganggap rerata sederhana sebagai ukuran universal kinerja perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rerata ZT berbobot suhu yang didefinisikan untuk rentang tertentu serta menyatakan batas interpretasinya.</p>
  <h4>Poin bahasan</h4><p>ZT umumnya berubah terhadap suhu karena S, σ, dan kappa bergantung pada suhu, sehingga puncak lokal tidak mewakili keseluruhan rentang operasi. Untuk perbandingan yang dinyatakan sebagai rerata ZT berbobot suhu, bobot dan rentang suhu harus dilaporkan; rerata ini bukan pengganti langsung analisis efisiensi perangkat yang memerlukan kondisi batas dan sifat transport sepanjang suhu kerja (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ZT(T) adalah faktor daya tanpa dimensi pada suhu T; T adalah suhu dalam K; T₁ dan T₂ adalah batas rentang suhu dalam K; ZT_rerata adalah rerata berbobot suhu yang didefinisikan dalam subbab ini dan tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT_rerata = [1/(T₂ − T₁)] ∫ dari T₁ hingga T₂ ZT(T) dT. Langkah 1: tetapkan T₁ dan T₂ serta ukur atau interpolasikan ZT(T); langkah 2: integrasikan terhadap suhu dan bagi dengan T₂ − T₁, lalu laporkan ZT maksimum secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang 300-500 K, anggap ZT = 0,50 untuk 300-400 K dan ZT = 1,50 untuk 400-500 K. Rerata berbobot suhu adalah [0,50 × 100 K + 1,50 × 100 K]/200 K = 1,00, sedangkan puncak lokalnya 1,50. Jadi, melaporkan hanya nilai puncak melebihkan rerata terdefinisi sebesar 0,50. Latihan: jika ZT masing-masing 0,80 dan 1,20 pada dua interval bersuhu sama dalam rentang itu, hitung reratanya (Jawaban: 1,00).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pembedaan ZT puncak dan rerata berbobot suhu yang didefinisikan, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 16D menggunakan nilai ZT terukur dari 16C dan menyiapkan pembaca untuk menafsirkan mekanisme transpor pada 16E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyebut ZT maksimum pada satu suhu sebagai nilai operasional seluruh rentang tanpa menyatakan rentang maupun cara perataannya.</p>
  </details>
  <details>
  <summary><h3>E. Mengira proses Umklapp tetap dominan pada suhu helium cair</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa pada suhu helium cair kontribusi hamburan Umklapp dapat tertekan oleh rendahnya populasi fonon dan mekanisme batas atau cacat dapat lebih menentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan laju hamburan Umklapp dengan laju hamburan batas menggunakan aturan penjumlahan laju dan menentukan kontribusi relatifnya.</p>
  <h4>Poin bahasan</h4><p>Proses Umklapp memerlukan fonon yang memenuhi kondisi momentum kisi dan pada suhu rendah populasi fonon yang relevan dapat berkurang, sehingga laju hamburannya dapat melemah. Pada spesimen tertentu, hamburan batas, cacat, atau pengotor dapat menjadi pembatas utama, tetapi dominasi relatifnya harus ditentukan dari kondisi bahan dan geometri, bukan diasumsikan universal (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam K; laju hamburan τ⁻¹ adalah kebalikan waktu relaksasi dalam s⁻¹; τ_U adalah waktu relaksasi Umklapp dalam s; τ_b adalah waktu relaksasi batas dalam s; κ_ph adalah konduktivitas termal fonon dalam W/(m K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan waktu relaksasi independen, τ_total⁻¹ = τ_U⁻¹ + τ_b⁻¹ dan, untuk kapasitas panas serta kecepatan fonon yang sama, κ_ph sebanding dengan τ_total. Langkah 1: hitung tiap laju hamburan dalam s⁻¹ dan jumlahkan; langkah 2: bandingkan setiap laju dengan jumlahnya untuk menilai mekanisme yang paling membatasi transport.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 K, misalkan τ_b⁻¹ = 1,00 × 10³ s⁻¹ dan τ_U⁻¹ = 10 s⁻¹. Laju total adalah 1.010 s⁻¹, kontribusi Umklapp terhadap jumlah laju adalah 10/1.010 × 100% ≈ 0,99%, dan batas menyumbang sekitar 99,01%; untuk parameter contoh ini, Umklapp bukan mekanisme dominan. Latihan: jika pada sampel lain τ_U⁻¹ = 2,00 × 10³ s⁻¹ dan τ_b⁻¹ = 1,00 × 10³ s⁻¹, hitung persentase laju total dari Umklapp (Jawaban: 2.000/3.000 × 100% ≈ 66,7%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada persaingan laju hamburan fonon pada suhu rendah, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 16E menutup rangkaian dengan menghubungkan interpretasi konduktivitas termal pada 16A-16D dengan hamburan fonon suhu rendah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menganggap Umklapp selalu dominan pada 4 K tanpa membandingkan laju hamburannya dengan hamburan batas dan cacat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Kunci Transpor Termal dan Termoelektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan, nilai pembanding, prosedur ukur, konversi satuan, dan istilah dasar untuk analisis transpor termal serta termoelektrik, tanpa mengembangkan teori perangkat atau prosedur fabrikasi.</p>
  <details>
  <summary><h3>A. Kumpulan Rumus Transpor Termal dan Termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan hukum Fourier, pendekatan kinetik fonon, aturan Matthiessen, hukum Wiedemann-Franz, resistansi termal antarmuka Kapitza, figure of merit ZT, dan efisiensi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih persamaan yang sesuai dan menghitung konduktivitas, ZT, atau efisiensi maksimum dari besaran yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk medium homogen, hukum Fourier menyatakan q&#x27;&#x27; = -k grad T, sedangkan pendekatan kinetik gas fonon memberi k_ph = (1/3) C_ph v l dengan C_ph kapasitas panas per volume, v kecepatan rata-rata, dan l lintasan bebas rata-rata. Aturan Matthiessen, hubungan Wiedemann-Franz, resistansi Kapitza, ZT, dan efisiensi maksimum perlu diterapkan dengan asumsi serta definisi besaran yang konsisten (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>q&#x27;&#x27; adalah fluks panas dalam W/m²; k adalah konduktivitas termal dalam W/(m K); C_ph adalah kapasitas panas volumetrik dalam J/(m³ K); v dalam m/s; l dalam m; tau adalah waktu relaksasi dalam s; L adalah bilangan Lorenz dalam W ohm/K²; sigma adalah konduktivitas listrik dalam S/m; R_K adalah resistansi termal antarmuka dalam m² K/W; S adalah koefisien Seebeck dalam V/K; T adalah suhu absolut dalam K; ZT tidak berdimensi; eta adalah efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kunci: q&#x27;&#x27; = -k grad T; k_ph = (1/3) C_ph v² tau = (1/3) C_ph v l dengan l = v tau; 1/tau_total = jumlah_i 1/tau_i; k_e = L sigma T; ΔT_int = q&#x27;&#x27; R_K; PF = S² sigma; ZT = S² sigma T/k_total; eta_max = (T_h - T_c)/T_h × (sqrt(1+ZT_bar) - 1)/(sqrt(1+ZT_bar) + T_c/T_h). Langkah kerja: tentukan parameter dan satuannya terlebih dahulu, lalu substitusikan ke persamaan yang cocok; hitung besaran antara seperti PF atau tau_total sebelum menghitung k, ZT, atau eta.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk T_h = 500 K, T_c = 300 K, dan ZT_bar = 1, eta_max = (200/500) × (sqrt(2)-1)/(sqrt(2)+0,6) = 0,1657 atau 16,6%. Latihan: jika T_h = 600 K, T_c = 300 K, dan ZT_bar = 0, hasil eta_max sekitar 0% (Jawaban: 0%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A menyediakan persamaan yang dipakai untuk menafsirkan perbandingan material pada 17B dan menyiapkan konteks pengukuran pada 17C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan k total ke rumus Wiedemann-Franz, padahal hubungan tersebut hanya memperkirakan komponen elektronik k_e.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan ZT, PF, dan Konduktivitas Termal Material</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan rentang ilustratif pada sekitar suhu ruang untuk membandingkan kelas material tanpa menyamakan komposisi, arah kristal, atau kondisi pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung PF dan ZT dari S, sigma, T, dan k serta membaca tabel sebagai kisaran, bukan sebagai nilai universal suatu kelas material.</p>
  <h4>Poin bahasan</h4><p>PF = S² sigma mengukur daya termoelektrik per gradien suhu kuadrat, sedangkan ZT = PF T/k_total juga memperhitungkan penghantaran panas. Nilai berikut merupakan kisaran representatif yang sangat bergantung pada komposisi, mikrostruktur, suhu, dan arah ukur, sehingga bukan spesifikasi tetap suatu material (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V/K; sigma adalah konduktivitas listrik dalam S/m; PF adalah power factor dalam W/(m K²); k_total adalah konduktivitas termal total dalam W/(m K); ZT tidak berdimensi; T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = S² sigma dan ZT = PF T/k_total. Tabel kisaran ilustratif sekitar suhu ruang: logam biasa, PF sekitar 0,001 sampai 0,01 W/(m K²), k sekitar 10 sampai 400 W/(m K), ZT umumnya jauh di bawah 0,1; semikonduktor termoelektrik berbasis Bi2Te3, PF sekitar 0,001 sampai 0,005 W/(m K²), k sekitar 1 sampai 2 W/(m K), ZT sekitar 0,5 sampai 1; bahan berbasis PbTe, PF sekitar 0,001 sampai 0,005 W/(m K²), k sekitar 1 sampai 3 W/(m K), ZT sekitar 0,5 sampai 1; bahan berbasis SiGe, PF sekitar 0,001 sampai 0,004 W/(m K²), k sekitar 2 sampai 8 W/(m K), ZT sekitar 0,3 sampai 1. Langkah kerja: ubah S ke V/K dan pastikan sigma dalam S/m, lalu hitung PF = S² sigma; kalikan PF dengan T dan bagi dengan k_total untuk memperoleh ZT.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif Bi2Te3: S = 200 uV/K = 2,00 × 10^-4 V/K, sigma = 1,00 × 10^5 S/m, T = 300 K, dan k_total = 1,5 W/(m K); PF = (2,00 × 10^-4)² × 1,00 × 10^5 = 0,0040 W/(m K²), sehingga ZT = 0,0040 × 300/1,5 = 0,80. Latihan: untuk S = 100 uV/K, sigma = 1,00 × 10^5 S/m, T = 300 K, dan k_total = 1,5 W/(m K), hitung ZT (Jawaban: PF = 0,0010 W/(m K²) dan ZT = 0,20).</p>
  <h4>Batas Cakupan</h4><p>Tabel ini hanya membandingkan kisaran properti termoelektrik dan tidak membahas optimasi komposisi, kestabilan kimia, atau performa modul lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B menerapkan persamaan 17A, sedangkan subbab 17C membahas cara memperoleh k yang dipakai dalam perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membandingkan ZT pada suhu berbeda seolah-olah nilainya tidak bergantung pada suhu.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Pengukuran Konduktivitas Termal Film Tipis dan Bulk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan pemeriksaan geometri, kondisi batas, kalibrasi, dan besaran termofisika yang diperlukan untuk memperoleh k yang dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar pemeriksaan sebelum pengukuran film tipis atau bulk serta menghitung k dari difusivitas, massa jenis, dan kapasitas panas spesifik.</p>
  <h4>Poin bahasan</h4><p>Pada metode difusivitas termal, konduktivitas dihitung sebagai k = alpha rho c_p, dengan syarat alpha, rho, dan c_p merujuk pada sampel serta kondisi suhu yang sama. Pengukuran film tipis memerlukan pemeriksaan ketebalan, lapisan antarmuka, dan pengaruh substrat, sedangkan sampel bulk memerlukan pemeriksaan dimensi, kontak termal, dan keseragaman suhu (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah difusivitas termal dalam m²/s; rho adalah massa jenis dalam kg/m³; c_p adalah kapasitas panas spesifik pada tekanan konstan dalam J/(kg K); k adalah konduktivitas termal dalam W/(m K); R_K adalah resistansi termal antarmuka dalam m² K/W.</p>
  <h4>Rumus &amp; prosedur</h4><p>k = alpha rho c_p. Daftar periksa: untuk film tipis, verifikasi ketebalan dan luas, identifikasi substrat serta lapisan antarmuka, periksa kalibrasi dan model yang memisahkan respons film dari substrat, lalu catat arah ukur; untuk bulk, verifikasi dimensi dan massa jenis, pastikan kontak termal serta orientasi sampel, periksa kondisi tunak atau asumsi metode transien, lalu catat suhu dan ketidakpastian. Langkah hitung: kalikan alpha dengan rho untuk memperoleh satuan 1/(m s), lalu kalikan hasilnya dengan c_p untuk memperoleh W/(m K).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus bulk: alpha = 2,00 × 10^-6 m²/s, rho = 8000 kg/m³, dan c_p = 400 J/(kg K); k = 2,00 × 10^-6 × 8000 × 400 = 6,4 W/(m K). Latihan: jika alpha = 1,00 × 10^-6 m²/s, rho = 5000 kg/m³, dan c_p = 600 J/(kg K), hitung k (Jawaban: 3,0 W/(m K)).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu metode instrumen untuk semua sampel dan tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C menghasilkan besaran k yang diperlukan dalam tabel 17B dan menggunakan definisi k dari 17A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai kapasitas panas atau massa jenis bulk untuk film berlapis tanpa memeriksa kontribusi substrat dan antarmuka.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Satuan Properti Termal dan Termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konversi praktis antara satuan yang sering dijumpai pada laporan eksperimen dan satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah k, S, sigma, dan difusivitas ke satuan SI sebelum menghitung PF atau ZT.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas listrik 1 S/cm sama dengan 100 S/m, sedangkan 1 uV/K sama dengan 10^-6 V/K. Konversi sebelum pemangkatan S dalam rumus PF mencegah kesalahan faktor skala yang besar (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>k dinyatakan dalam W/(m K); S dalam V/K atau uV/K; sigma dalam S/m atau S/cm; alpha dalam m²/s; PF dalam W/(m K²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1 W/(m K) = 1 W/(m K); 1 uV/K = 10^-6 V/K; 1 S/cm = 100 S/m; alpha dalam m²/s tetap dalam satuan SI. Langkah kerja: kalikan angka S dalam uV/K dengan 10^-6 dan angka sigma dalam S/cm dengan 100; setelah konversi, gunakan PF = S² sigma dan jangan mengonversi ulang hasil antara.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: S = 250 uV/K = 2,50 × 10^-4 V/K dan sigma = 1200 S/cm = 1,20 × 10^5 S/m; PF = (2,50 × 10^-4)² × 1,20 × 10^5 = 0,0075 W/(m K²). Latihan: ubah 75 uV/K menjadi V/K dan 8 S/cm menjadi S/m (Jawaban: 7,5 × 10^-5 V/K dan 800 S/m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi konversi pada k, S, sigma, dan alpha serta tidak membahas analisis ketidakpastian instrumen.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D membantu menyiapkan masukan SI bagi perhitungan pada 17A dan contoh perbandingan di 17B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengubah S/cm menjadi S/m dengan membagi, padahal faktor konversinya adalah 100.</p>
  </details>
  <details>
  <summary><h3>E. Glosarium Hamburan Fonon dan Istilah Termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan istilah yang diperlukan untuk membaca hubungan antara hamburan fonon, lintasan bebas rata-rata, konduktivitas termal, dan kinerja termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan waktu relaksasi, lintasan bebas rata-rata, hamburan fonon, efek Seebeck, PF, dan ZT serta menghubungkan istilah itu dengan persamaan dasar.</p>
  <h4>Poin bahasan</h4><p>Fonon adalah kuantum eksitasi getaran kisi, dan proses hamburannya membatasi waktu relaksasi serta lintasan bebas rata-rata pembawa energi. Dalam pendekatan kinetik, penurunan tau atau l menurunkan kontribusi fonon terhadap k, sedangkan ZT juga bergantung pada transportasi muatan dan k total (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Fonon adalah kuantum getaran kisi; hamburan fonon adalah perubahan arah atau momentum fonon akibat batas, cacat, atau interaksi; tau adalah waktu relaksasi dalam s; l adalah lintasan bebas rata-rata dalam m; efek Seebeck adalah timbulnya tegangan akibat beda suhu; PF = S² sigma dalam W/(m K²); ZT = PF T/k_total tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>l = v tau dan k_ph = (1/3) C_ph v l; jika mekanisme hamburan independen, 1/tau_total = jumlah_i 1/tau_i. Langkah kerja: hitung l dari kecepatan fonon v dan tau dengan perkalian; masukkan l ke persamaan kinetik jika C_ph dan v juga diketahui untuk memperkirakan k_ph.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk v = 5000 m/s dan tau = 2,00 × 10^-12 s, l = 5000 × 2,00 × 10^-12 = 1,00 × 10^-8 m = 10,0 nm. Latihan: jika v = 4000 m/s dan tau = 5,00 × 10^-13 s, hitung l (Jawaban: 2,00 × 10^-9 m atau 2,00 nm).</p>
  <h4>Batas Cakupan</h4><p>Glosarium ini mencakup istilah dasar transpor fonon dan termoelektrik, bukan teori pita elektronik rinci atau simulasi hamburan mikroskopik.</p>
  <h4>Keterkaitan</h4><p>Subbab 17E menjelaskan istilah yang dipakai dalam persamaan 17A dan menguatkan interpretasi perbandingan material pada 17B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan lintasan bebas rata-rata l dengan waktu relaksasi tau, padahal keduanya terkait melalui kecepatan l = v tau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Hamburan Elektron-Fonon (Buku 12) dan Ekspansi (Buku 13)</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menghubungkan hamburan fonon, resistivitas, anharmonisitas, dan pengembangan termoelektrik melalui model serta evaluasi terukur, tanpa mengulang uraian dasar bab sebelumnya.</p>
  <details>
  <summary><h3>A. Kaitan transpor panas oleh fonon dengan resistivitas listrik Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan konduktivitas panas kisi dari kontribusi elektron dan menelaah bagaimana hamburan elektron-fonon memengaruhi resistivitas logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan kontribusi elektronik pada konduktivitas termal logam dari suhu, resistivitas, dan bilangan Lorenz.</p>
  <h4>Poin bahasan</h4><p>Pada logam, hamburan elektron oleh fonon dapat menaikkan resistivitas listrik dan mengubah kontribusi elektron terhadap konduktivitas termal. Hukum Wiedemann-Franz memperkirakan hubungan kontribusi elektronik tersebut, tetapi tidak menyatakan bahwa konduktivitas panas kisi sama dengan konduktivitas panas elektron (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>κe adalah konduktivitas termal elektron dalam W m^-1 K^-1, T adalah suhu dalam K, ρ adalah resistivitas listrik dalam Ω m, dan L0 adalah bilangan Lorenz dalam W Ω K^-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>κe = L0 T/ρ; langkah 1, hitung L0 T; langkah 2, bagi hasilnya dengan ρ untuk memperoleh κe.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T = 300 K, ρ = 1,68 × 10^-8 Ω m, dan L0 = 2,44 × 10^-8 W Ω K^-2, κe = (2,44 × 10^-8 × 300)/(1,68 × 10^-8) = 435,7 W m^-1 K^-1; latihan: jika ρ = 3,00 × 10^-8 Ω m pada 300 K, hitung κe dengan L0 yang sama (Jawaban: 244 W m^-1 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kaitan hamburan elektron-fonon dan konduktivitas termal logam, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 18A menjadi landasan pembandingan mekanisme hamburan pada 18B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyamakan κe hasil hukum Wiedemann-Franz dengan konduktivitas total tanpa memperhitungkan kontribusi kisi.</p>
  </details>
  <details>
  <summary><h3>B. Peran anharmonisitas pada hamburan Umklapp dan ekspansi termal Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa interaksi anharmonik memungkinkan proses Umklapp dan berkaitan dengan pemuaian kisi kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi volume dari parameter Grüneisen, kapasitas panas, modulus bulk, dan volume molar.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kisi kristal, anharmonisitas memungkinkan proses Umklapp yang merelaksasi momentum fonon dan dapat membatasi konduktivitas termal kisi pada suhu tinggi. Parameter Grüneisen menghubungkan perubahan frekuensi fonon terhadap volume dengan respons ekspansi termal bahan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>αV adalah koefisien ekspansi volume dalam K^-1, γ adalah parameter Grüneisen tak berdimensi, Cv adalah kapasitas panas molar dalam J mol^-1 K^-1, KT adalah modulus bulk dalam Pa, dan Vm adalah volume molar dalam m^3 mol^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>αV = γ Cv/(KT Vm); langkah 1, hitung hasil kali KT Vm; langkah 2, bagi γ Cv dengan hasil tersebut untuk memperoleh αV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ = 1,50, Cv = 25 J mol^-1 K^-1, KT = 1,00 × 10^11 Pa, dan Vm = 1,00 × 10^-5 m^3 mol^-1, αV = (1,50 × 25)/(1,00 × 10^11 × 1,00 × 10^-5) = 3,75 × 10^-5 K^-1; latihan: jika γ = 2,00 dan nilai Cv, KT, serta Vm tetap, hitung αV (Jawaban: 5,00 × 10^-5 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hubungan anharmonisitas, Umklapp, dan ekspansi kisi, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 18B menerapkan konsep hamburan dari 18A dan menyiapkan konteks material pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memakai kapasitas panas molar bersama volume per satuan sel tanpa memastikan basis molar seluruh besaran konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Peta pengembangan riset material termoelektrik modern</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan strategi riset dari pengukuran sifat transpor hingga rekayasa struktur material untuk meningkatkan kinerja termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung angka mutu zT dari koefisien Seebeck, konduktivitas listrik, suhu, dan konduktivitas termal.</p>
  <h4>Poin bahasan</h4><p>Peta riset termoelektrik menilai secara terpadu koefisien Seebeck, konduktivitas listrik, dan konduktivitas termal, karena peningkatan satu parameter dapat diikuti perubahan parameter lain. Angka mutu zT merangkum parameter tersebut pada suhu tertentu dan menjadi metrik perbandingan material (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>zT adalah angka mutu tak berdimensi, S adalah koefisien Seebeck dalam V K^-1, σ adalah konduktivitas listrik dalam S m^-1, T adalah suhu dalam K, dan κ adalah konduktivitas termal total dalam W m^-1 K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>zT = S^2 σ T/κ; langkah 1, hitung S^2 σ T; langkah 2, bagi hasilnya dengan κ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = 200 × 10^-6 V K^-1, σ = 1,00 × 10^5 S m^-1, T = 500 K, dan κ = 0,80 W m^-1 K^-1, zT = ((200 × 10^-6)^2 × 1,00 × 10^5 × 500)/0,80 = 2,50; latihan: jika κ naik menjadi 1,00 W m^-1 K^-1 dengan besaran lain tetap, hitung zT (Jawaban: 2,00).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemetaan strategi riset dan metrik material, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 18C menggunakan konsep transpor dari 18A dan 18B sebagai dasar menuju simulasi pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memasukkan S dalam mikrovolt per kelvin ke rumus tanpa mengubahnya menjadi volt per kelvin.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi proyek simulasi kurva κL(T) sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merancang simulasi dasar konduktivitas termal kisi sebagai fungsi suhu dengan hukum penskalaan suhu tinggi yang dinyatakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghasilkan nilai κL pada beberapa suhu dan menggambar kurva model berbanding terbalik dengan suhu.</p>
  <h4>Poin bahasan</h4><p>Untuk proyek pengantar, model κL(T) = κL(T0) T0/T dapat digunakan sebagai pendekatan penskalaan suhu tinggi, bukan sebagai hukum universal untuk seluruh rentang suhu. Simulasi perlu menyatakan rentang validitas model dan membedakan prediksi sederhana dari data eksperimen material (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>κL adalah konduktivitas termal kisi dalam W m^-1 K^-1, T adalah suhu dalam K, dan T0 adalah suhu acuan dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>κL(T) = κL(T0) T0/T; langkah 1, tetapkan κL(T0) dan T0 dari data acuan; langkah 2, hitung κL untuk setiap T yang dipilih lalu plot κL terhadap T.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika κL(300 K) = 3,00 W m^-1 K^-1, maka pada 600 K model memberi κL = 3,00 × 300/600 = 1,50 W m^-1 K^-1; latihan: hitung κL pada 450 K (Jawaban: 2,00 W m^-1 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Proyek dibatasi pada model kisi berbanding terbalik dengan suhu di rentang suhu tinggi, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 18D menerapkan mekanisme kisi dari 18B dan menyediakan latihan kuantitatif untuk evaluasi pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memperluas model κL berbanding terbalik dengan T ke suhu rendah tanpa memasukkan perubahan kapasitas panas dan waktu relaksasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 11</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan evaluasi kumulatif untuk memeriksa pemahaman konsep, penggunaan persamaan, dan interpretasi hasil dari 18 bab Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase jawaban benar dari asesmen 18 butir dan mengidentifikasi kebutuhan pengulangan materi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kumulatif perlu menguji pemahaman konsep dan kemampuan menerapkan persamaan, bukan sekadar hafalan simbol. Pemeriksaan satuan dan kewajaran hasil numerik dapat digunakan sebagai bagian dari validasi jawaban (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah butir dalam asesmen, n adalah jumlah jawaban benar, dan P adalah persentase jawaban benar dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = 100 n/N; langkah 1, bagi jumlah jawaban benar n dengan jumlah seluruh butir N; langkah 2, kalikan hasilnya dengan 100 untuk memperoleh P.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada asesmen 18 butir dengan 15 jawaban benar, P = 100 × 15/18 = 83,3%; latihan: hitung persentase jika 16 dari 18 butir benar (Jawaban: 88,9%).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi dibatasi pada penguasaan materi 18 bab Buku 11, tidak membahas heat transfer makroskopik Teknik Sipil maupun resistivitas semikonduktor rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 18E menutup rangkaian setelah simulasi 18D dan menilai kembali konsep yang diperkenalkan pada 18A hingga 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah membagi jumlah jawaban benar dengan 18 lalu melaporkan hasil sebagai persen tanpa mengalikannya dengan 100.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Kittel, C. (2005). Introduction to Solid State Physics (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
<li>Ashcroft, N. W., &amp; Mermin, N. D. (1976). Solid State Physics. Saunders College Publishing. ISBN 0-03-083993-9.</li>
<li>Simon, S. H. (2013). The Oxford Solid State Basics. Oxford University Press. ISBN 978-0-19-968077-1.</li>
</ul>