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
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan pemilihan koordinat tunggal untuk kasus kompresor torak vertikal secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menetapkan koordinat x atau θ tunggal pada kasus kompresor torak vertikal, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kompresor torak vertikal: m, k, c, x(t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah m, k, c, x(t). Langkah hitungnya dimulai dari identifikasi konstanta fisik kompresor torak vertikal, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor torak vertikal (m = 3,8 kg, k = 1160 N/m), berat W = 37,27 N memberi δ_st = 32,125 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 26,771 mm).</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada pemilihan koordinat tunggal tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Buku 25 menuju Bab 1 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen kompresor torak vertikal.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Inersia Massa Translasi dan Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus inersia massa translasi dan rotasi pada roda gila poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter inersia massa translasi dan rotasi pada roda gila poros engkol.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung massa dan inersia ekuivalen pada kasus roda gila poros engkol, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi roda gila poros engkol: m (kg), J (kg·m²) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi m (kg), J (kg·m²) secara bertahap: tetapkan kondisi batas roda gila poros engkol, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda gila poros engkol (m = 5,2 kg, k = 1480 N/m), berat W = 50,99 N memberi δ_st = 34,456 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 28,713 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada inersia massa translasi dan rotasi untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 Subbab A menuju Bab 1 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi roda gila poros engkol.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Kekakuan Pegas Linear dan Hukum Hooke</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan pegas linear dan hukum hooke pada pegas katup empat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi kekakuan pegas linear dan hukum hooke bagi model pegas katup empat langkah.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memverifikasi daerah elastis pegas pada kasus pegas katup empat langkah, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pegas katup empat langkah: k = F/δ (N/m) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan k = F/δ (N/m) untuk pegas katup empat langkah, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pegas katup empat langkah (m = 6,6 kg, k = 1800 N/m), berat W = 64,72 N memberi δ_st = 35,958 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 29,965 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji kekakuan pegas linear dan hukum hooke pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 Subbab B menuju Bab 1 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada pegas katup empat langkah.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 1.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>D. Peredam Viskos Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus peredam viskos ideal pada peredam oli meja uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik peredam viskos ideal pada sistem peredam oli meja uji.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memodelkan gaya redam proporsional kecepatan pada kasus peredam oli meja uji, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peredam oli meja uji: c = F_d/v (N·s/m) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi c = F_d/v (N·s/m) pada peredam oli meja uji; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peredam oli meja uji (m = 8 kg, k = 2120 N/m), berat W = 78,45 N memberi δ_st = 37,006 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 30,839 mm).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada peredam viskos ideal sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 Subbab C menuju Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik peredam oli meja uji.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.7 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Diagram Benda Bebas Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Fokus diagram benda bebas dinamis pada pompa sentrifugal berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis diagram benda bebas dinamis untuk komponen pompa sentrifugal berpegas.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menetapkan konvensi tanda gerak dan gaya pada kasus pompa sentrifugal berpegas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pompa sentrifugal berpegas: ΣF, arah positif x, x' dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ΣF, arah positif x, x'; periksa kelurusan elastis serta tanda koordinat pompa sentrifugal berpegas lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa sentrifugal berpegas (m = 9,4 kg, k = 2440 N/m), berat W = 92,18 N memberi δ_st = 37,78 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 31,483 mm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagram benda bebas dinamis model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 Subbab D menuju Bab 1 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada pompa sentrifugal berpegas.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.3 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>F. Linearisasi Sudut Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus linearisasi sudut kecil pada lengan ayun instrumen ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons linearisasi sudut kecil secara kuantitatif pada lengan ayun instrumen ukur.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyederhanakan geometri osilasi kecil pada kasus lengan ayun instrumen ukur, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lengan ayun instrumen ukur: sin θ ≈ θ (rad) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah sin θ ≈ θ (rad). Langkah hitungnya dimulai dari identifikasi konstanta fisik lengan ayun instrumen ukur, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan ayun instrumen ukur (m = 10,8 kg, k = 2760 N/m), berat W = 105,91 N memberi δ_st = 38,374 mm. Latihan: hitung δ_st bila k dinaikkan 20% (target: 31,978 mm).</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada linearisasi sudut kecil tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 Subbab E menuju Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan lengan ayun instrumen ukur.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.1 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kekakuan Ekuivalen Pegas dan Elemen Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas reduksi susunan pegas seri, paralel, dan elemen lentur atau aksial menjadi satu konstanta kekakuan k_eq.</p>
  <details>
  <summary><h3>A. Susunan Pegas Paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan pegas paralel pada empat isolator rangka kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan susunan pegas paralel untuk kasus empat isolator rangka kipas secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menjumlahkan kekakuan pegas dengan simpangan sama pada kasus empat isolator rangka kipas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi empat isolator rangka kipas: k_eq = Σ k_i dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi k_eq = Σ k_i secara bertahap: tetapkan kondisi batas empat isolator rangka kipas, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk empat isolator rangka kipas dengan k_1 = 2400 N/m dan k_2 = 1700 N/m paralel, k_eq = 4100 N/m; beban 400 N memberi δ = 97,561 mm. Latihan: tambah pegas paralel k_3 = 750 N/m.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada susunan pegas paralel untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1 menuju Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen empat isolator rangka kipas.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Susunan Pegas Seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan pegas seri pada pegas koaksial aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter susunan pegas seri pada pegas koaksial aktuator.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung kekakuan pegas dengan gaya aksial sama pada kasus pegas koaksial aktuator, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pegas koaksial aktuator: 1/k_eq = Σ (1/k_i) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan 1/k_eq = Σ (1/k_i) untuk pegas koaksial aktuator, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pegas seri pegas koaksial aktuator (k_1 = 900 N/m, k_2 = 2000 N/m) memberi k_eq = 620,69 N/m. Latihan: hitung defleksi jika gaya aksial 250 N bekerja (target: 402,778 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji susunan pegas seri pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 Subbab A menuju Bab 2 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi pegas koaksial aktuator.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 1.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>C. Susunan Campuran Seri-Paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus susunan campuran seri-paralel pada dudukan ganda motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi susunan campuran seri-paralel bagi model dudukan ganda motor listrik.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mereduksi blok paralel lalu seri secara berurutan pada kasus dudukan ganda motor listrik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi dudukan ganda motor listrik: k_eq blok bertahap dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi k_eq blok bertahap pada dudukan ganda motor listrik; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan ganda motor listrik dengan k_1 = 1150 N/m dan k_2 = 2300 N/m paralel, k_eq = 3450 N/m; beban 400 N memberi δ = 115,942 mm. Latihan: tambah pegas paralel k_3 = 750 N/m.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada susunan campuran seri-paralel sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 Subbab B menuju Bab 2 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada dudukan ganda motor listrik.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.4 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Kekakuan Lentur Balok Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan lentur balok kantilever pada balok sensor timbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik kekakuan lentur balok kantilever pada sistem balok sensor timbangan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengonversi sifat penampang balok menjadi pegas ujung pada kasus balok sensor timbangan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi balok sensor timbangan: k = 3EI/L³ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan k = 3EI/L³; periksa kelurusan elastis serta tanda koordinat balok sensor timbangan lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen balok sensor timbangan dengan EI = 560 N·m² dan L = 0,55 m memiliki k = 10097,67 N/m. Latihan: hitung kekakuan bila L menjadi 0,44 m (target: 19722,01 N/m).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kekakuan lentur balok kantilever model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 Subbab C menuju Bab 2 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik balok sensor timbangan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.5 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Kekakuan Aksial Batang dan Torsi Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan aksial batang dan torsi poros pada batang gantung hopper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis kekakuan aksial batang dan torsi poros untuk komponen batang gantung hopper.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan kekakuan tarik dan puntir elemen prismatik pada kasus batang gantung hopper, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batang gantung hopper: k = EA/L; k_t = GJ_p/L dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah k = EA/L; k_t = GJ_p/L. Langkah hitungnya dimulai dari identifikasi konstanta fisik batang gantung hopper, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen batang gantung hopper dengan EI = 320 N·m² dan L = 0,65 m memiliki k = 3495,68 N/m. Latihan: hitung kekakuan bila L menjadi 0,52 m (target: 6827,49 N/m).</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada kekakuan aksial batang dan torsi poros tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 Subbab D menuju Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada batang gantung hopper.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons sistem massa-pegas vertikal secara kuantitatif pada blok uji pegas heliks.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghilangkan gaya gravitasi lewat titik setimbang statik pada kasus blok uji pegas heliks, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi blok uji pegas heliks: δ_st = mg/k dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi δ_st = mg/k secara bertahap: tetapkan kondisi batas blok uji pegas heliks, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Model blok uji pegas heliks (m = 19,8 kg, c = 21,58 N·s/m, k = 4800 N/m) memiliki bentuk normal x'' + 1,09x' + 242,42x = 0. Latihan: verifikasi ω_n = 15,57 rad/s dan ζ = 0,035.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada sistem massa-pegas vertikal untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 menuju Bab 3 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan blok uji pegas heliks.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Sistem Horizontal Tanpa Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus sistem horizontal tanpa gesekan pada kereta bantalan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan sistem horizontal tanpa gesekan untuk kasus kereta bantalan udara secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyusun ode gerak bebas tak teredam pada kasus kereta bantalan udara, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kereta bantalan udara: m·x'' + k·x = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan m·x'' + k·x = 0 untuk kereta bantalan udara, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Model kereta bantalan udara (m = 21,2 kg, c = 37,56 N·s/m, k = 5120 N/m) memiliki bentuk normal x'' + 1,772x' + 241,51x = 0. Latihan: verifikasi ω_n = 15,54 rad/s dan ζ = 0,057.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji sistem horizontal tanpa gesekan pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 Subbab A menuju Bab 3 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen kereta bantalan udara.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.1 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Prinsip d'Alembert dan Gaya Inersia</h3></summary>
  <p><strong>Catatan:</strong> Fokus prinsip d'alembert dan gaya inersia pada tuas engsel kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter prinsip d'alembert dan gaya inersia pada tuas engsel kaku.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menerapkan keseimbangan dinamik sesaat pada kasus tuas engsel kaku, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi tuas engsel kaku: ΣF - m·x'' = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ΣF - m·x'' = 0 pada tuas engsel kaku; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Model tuas engsel kaku (m = 22,6 kg, c = 55,4 N·s/m, k = 5440 N/m) memiliki bentuk normal x'' + 2,451x' + 240,71x = 0. Latihan: verifikasi ω_n = 15,51 rad/s dan ζ = 0,079.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada prinsip d'alembert dan gaya inersia sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 Subbab B menuju Bab 3 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi tuas engsel kaku.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.1 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Sistem dengan Lengan Tuas Pengungkit</h3></summary>
  <p><strong>Catatan:</strong> Fokus sistem dengan lengan tuas pengungkit pada lengan rocker katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi sistem dengan lengan tuas pengungkit bagi model lengan rocker katup.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mentransformasi kekakuan dan massa ke satu titik pada kasus lengan rocker katup, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lengan rocker katup: k_eq = k(a/b)² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan k_eq = k(a/b)²; periksa kelurusan elastis serta tanda koordinat lengan rocker katup lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Model lengan rocker katup (m = 24 kg, c = 75,1 N·s/m, k = 5760 N/m) memiliki bentuk normal x'' + 3,129x' + 240x = 0. Latihan: verifikasi ω_n = 15,49 rad/s dan ζ = 0,101.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem dengan lengan tuas pengungkit model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 Subbab C menuju Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada lengan rocker katup.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Gerak Teredam Viskos</h3></summary>
  <p><strong>Catatan:</strong> Fokus persamaan gerak teredam viskos pada blok mesin peredam oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik persamaan gerak teredam viskos pada sistem blok mesin peredam oli.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memasukkan gaya redam viskos ke persamaan gerak pada kasus blok mesin peredam oli, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi blok mesin peredam oli: m·x'' + c·x' + k·x = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah m·x'' + c·x' + k·x = 0. Langkah hitungnya dimulai dari identifikasi konstanta fisik blok mesin peredam oli, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Model blok mesin peredam oli (m = 25,4 kg, c = 96,67 N·s/m, k = 6080 N/m) memiliki bentuk normal x'' + 3,806x' + 239,37x = 0. Latihan: verifikasi ω_n = 15,47 rad/s dan ζ = 0,123.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada persamaan gerak teredam viskos tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 Subbab D menuju Bab 3 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik blok mesin peredam oli.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>F. Bentuk Normal Parameter Universal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bentuk normal parameter universal pada isolator meja optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis bentuk normal parameter universal untuk komponen isolator meja optik.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menormalisasi persamaan gerak dengan ω_n dan ζ pada kasus isolator meja optik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi isolator meja optik: x'' + 2ζω_n x' + ω_n² x = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi x'' + 2ζω_n x' + ω_n² x = 0 secara bertahap: tetapkan kondisi batas isolator meja optik, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Model isolator meja optik (m = 26,8 kg, c = 120,1 N·s/m, k = 6400 N/m) memiliki bentuk normal x'' + 4,481x' + 238,81x = 0. Latihan: verifikasi ω_n = 15,45 rad/s dan ζ = 0,145.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada bentuk normal parameter universal untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 Subbab E menuju Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada isolator meja optik.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons energi kinetik translasi dan rotasi secara kuantitatif pada katrol bermassa dan tali.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyatukan energi kinetik dalam satu koordinat pada kasus katrol bermassa dan tali, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi katrol bermassa dan tali: T = 1/2 m x'² + 1/2 J θ'² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan T = 1/2 m x'² + 1/2 J θ'² untuk katrol bermassa dan tali, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katrol bermassa dan tali (m = 4,7 kg, k = 6780 N/m, X = 25 mm), energi V_max = 2,1188 J memberi v_max = 0,95 m/s dan ω_n = 37,98 rad/s. Latihan: hitung T saat x = 0,5 X.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji energi kinetik translasi dan rotasi pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3 menuju Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan katrol bermassa dan tali.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Energi Potensial Elastis dan Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus energi potensial elastis dan gravitasi pada kereta bidang miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan energi potensial elastis dan gravitasi untuk kasus kereta bidang miring secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah merumuskan energi potensial total sistem konservatif pada kasus kereta bidang miring, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kereta bidang miring: V = 1/2 k x² + mgh dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi V = 1/2 k x² + mgh pada kereta bidang miring; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kereta bidang miring (m = 6,1 kg, k = 7100 N/m, X = 5 mm), energi V_max = 0,0888 J memberi v_max = 0,171 m/s dan ω_n = 34,12 rad/s. Latihan: hitung T saat x = 0,5 X.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada energi potensial elastis dan gravitasi sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4 Subbab A menuju Bab 4 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen kereta bidang miring.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.3 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>C. Diferensiasi Kekekalan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus diferensiasi kekekalan energi pada mekanisme engkol kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter diferensiasi kekekalan energi pada mekanisme engkol kecil.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan ode gerak dari turunan energi total pada kasus mekanisme engkol kecil, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi mekanisme engkol kecil: d(T + V)/dt = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan d(T + V)/dt = 0; periksa kelurusan elastis serta tanda koordinat mekanisme engkol kecil lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mekanisme engkol kecil (m = 7,5 kg, k = 1340 N/m, X = 7,5 mm), energi V_max = 0,0377 J memberi v_max = 0,1 m/s dan ω_n = 13,37 rad/s. Latihan: hitung T saat x = 0,5 X.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diferensiasi kekekalan energi model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4 Subbab B menuju Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi mekanisme engkol kecil.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.4 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Metode Rayleigh Energi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus metode rayleigh energi maksimum pada batang engsel berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi metode rayleigh energi maksimum bagi model batang engsel berpegas.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung ω_n² langsung tanpa menulis ode pada kasus batang engsel berpegas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batang engsel berpegas: T_max = V_max dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah T_max = V_max. Langkah hitungnya dimulai dari identifikasi konstanta fisik batang engsel berpegas, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang engsel berpegas (m = 8,9 kg, k = 1660 N/m, X = 10 mm), energi V_max = 0,083 J memberi v_max = 0,137 m/s dan ω_n = 13,66 rad/s. Latihan: hitung T saat x = 0,5 X.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada metode rayleigh energi maksimum tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4 Subbab C menuju Bab 4 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada batang engsel berpegas.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.5 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Batas Kekekalan Energi Saat Ada Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas kekekalan energi saat ada redaman pada osilator disipasi viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik batas kekekalan energi saat ada redaman pada sistem osilator disipasi viskos.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membedakan sistem konservatif dari sistem terdisipasi pada kasus osilator disipasi viskos, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi osilator disipasi viskos: dE/dt = -c x'² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dE/dt = -c x'² secara bertahap: tetapkan kondisi batas osilator disipasi viskos, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada osilator disipasi viskos (m = 10,3 kg, k = 1980 N/m, X = 12,5 mm), energi V_max = 0,1547 J memberi v_max = 0,173 m/s dan ω_n = 13,86 rad/s. Latihan: hitung T saat x = 0,5 X.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada batas kekekalan energi saat ada redaman untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4 Subbab D menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik osilator disipasi viskos.</p>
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
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis frekuensi alami lingkaran ω_n untuk komponen generator diesel kecil.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung frekuensi sudut alami dalam rad/s pada kasus generator diesel kecil, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi generator diesel kecil: ω_n = √(k/m) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan ω_n = √(k/m) untuk generator diesel kecil, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem generator diesel kecil (m = 12 kg, k = 2360 N/m) memiliki ω_n = 14,02 rad/s, f_n = 2,23 Hz, T_n = 0,448 s, dan δ_st = 49,864 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,86 Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji frekuensi alami lingkaran ω_n pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4 menuju Bab 5 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada generator diesel kecil.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Konversi ω_n, f_n (Hz), dan Periode T_n</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi ω_n, f_n (hz), dan periode t_n pada pengayak getar pegas baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons konversi ω_n, f_n (hz), dan periode t_n secara kuantitatif pada pengayak getar pegas baja.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengonversi satuan frekuensi sudut ke hertz dan detik pada kasus pengayak getar pegas baja, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pengayak getar pegas baja: f_n = ω_n/(2π), T_n = 1/f_n dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi f_n = ω_n/(2π), T_n = 1/f_n pada pengayak getar pegas baja; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pengayak getar pegas baja (m = 13,4 kg, k = 2680 N/m) memiliki ω_n = 14,14 rad/s, f_n = 2,25 Hz, T_n = 0,4443 s, dan δ_st = 49,033 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,88 Hz).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada konversi ω_n, f_n (hz), dan periode t_n sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 Subbab A menuju Bab 5 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan pengayak getar pegas baja.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 2.3 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Alami dari Defleksi Statik</h3></summary>
  <p><strong>Catatan:</strong> Fokus frekuensi alami dari defleksi statik pada pompa air bantalan karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan frekuensi alami dari defleksi statik untuk kasus pompa air bantalan karet secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memperkirakan f_n cepat dari lendutan statik terukur pada kasus pompa air bantalan karet, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pompa air bantalan karet: ω_n = √(g/δ_st) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ω_n = √(g/δ_st); periksa kelurusan elastis serta tanda koordinat pompa air bantalan karet lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pompa air bantalan karet (m = 14,8 kg, k = 3000 N/m) memiliki ω_n = 14,24 rad/s, f_n = 2,27 Hz, T_n = 0,4413 s, dan δ_st = 48,379 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,89 Hz).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada frekuensi alami dari defleksi statik model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 Subbab B menuju Bab 5 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen pompa air bantalan karet.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Perubahan Massa</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas perubahan massa pada tangki fluida bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter sensitivitas perubahan massa pada tangki fluida bertingkat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memprediksi pergeseran frekuensi saat beban berubah pada kasus tangki fluida bertingkat, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi tangki fluida bertingkat: ω_n2/ω_n1 = √(m_1/m_2) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah ω_n2/ω_n1 = √(m_1/m_2). Langkah hitungnya dimulai dari identifikasi konstanta fisik tangki fluida bertingkat, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem tangki fluida bertingkat (m = 16,2 kg, k = 3320 N/m) memiliki ω_n = 14,32 rad/s, f_n = 2,28 Hz, T_n = 0,4389 s, dan δ_st = 47,852 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,9 Hz).</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada sensitivitas perubahan massa tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 Subbab C menuju Bab 5 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi tangki fluida bertingkat.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Perubahan Kekakuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas perubahan kekakuan pada rangka kipas berpengaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi sensitivitas perubahan kekakuan bagi model rangka kipas berpengaku.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menilai efek penambahan pengaku terhadap frekuensi alami pada kasus rangka kipas berpengaku, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rangka kipas berpengaku: ω_n2/ω_n1 = √(k_2/k_1) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ω_n2/ω_n1 = √(k_2/k_1) secara bertahap: tetapkan kondisi batas rangka kipas berpengaku, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem rangka kipas berpengaku (m = 17,6 kg, k = 3640 N/m) memiliki ω_n = 14,38 rad/s, f_n = 2,29 Hz, T_n = 0,4369 s, dan δ_st = 47,417 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,91 Hz).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada sensitivitas perubahan kekakuan untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 Subbab D menuju Bab 5 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada rangka kipas berpengaku.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.1 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>F. Estimasi Kekakuan dari Uji Periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus estimasi kekakuan dari uji periode pada pegas suspensi bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik estimasi kekakuan dari uji periode pada sistem pegas suspensi bengkel.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan kekakuan pegas dari waktu 10 siklus ayun pada kasus pegas suspensi bengkel, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pegas suspensi bengkel: k = 4π²m / T_n² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan k = 4π²m / T_n² untuk pegas suspensi bengkel, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pegas suspensi bengkel (m = 19 kg, k = 3960 N/m) memiliki ω_n = 14,44 rad/s, f_n = 2,3 Hz, T_n = 0,4352 s, dan δ_st = 47,052 mm. Latihan: hitung f_n bila massa naik 44% (target: 1,91 Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji estimasi kekakuan dari uji periode pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 Subbab E menuju Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik pegas suspensi bengkel.</p>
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
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis solusi umum kosinus dan sinus untuk komponen meja uji dilepas bebas.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan konstanta a dan b dari syarat awal pada kasus meja uji dilepas bebas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi meja uji dilepas bebas: x(t) = x_0 cos(ω_n t) + (v_0/ω_n) sin(ω_n t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi x(t) = x_0 cos(ω_n t) + (v_0/ω_n) sin(ω_n t) pada meja uji dilepas bebas; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ω_n = 14,48 rad/s, x_0 = 7,5 mm, v_0 = 0,14 m/s pada meja uji dilepas bebas, didapat B = 9,669 mm dan X = 12,237 mm. Latihan: hitung x pada t = 0,1085 s.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada solusi umum kosinus dan sinus sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5 menuju Bab 6 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada meja uji dilepas bebas.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Pelepasan Murni dari Keadaan Diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pelepasan murni dari keadaan diam pada lengan pegas ditarik statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons pelepasan murni dari keadaan diam secara kuantitatif pada lengan pegas ditarik statik.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menganalisis osilasi saat v_0 = 0 dan x_0 ≠ 0 pada kasus lengan pegas ditarik statik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lengan pegas ditarik statik: x(t) = x_0 cos(ω_n t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan x(t) = x_0 cos(ω_n t); periksa kelurusan elastis serta tanda koordinat lengan pegas ditarik statik lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ω_n = 14,52 rad/s, x_0 = 10 mm, v_0 = 0,2 m/s pada lengan pegas ditarik statik, didapat B = 13,773 mm dan X = 17,021 mm. Latihan: hitung x pada t = 0,1082 s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pelepasan murni dari keadaan diam model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6 Subbab A menuju Bab 6 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan lengan pegas ditarik statik.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Tumbukan Impulsif di Titik Setimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus tumbukan impulsif di titik setimbang pada blok dipukul palu uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tumbukan impulsif di titik setimbang untuk kasus blok dipukul palu uji secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menganalisis osilasi saat x_0 = 0 dan v_0 ≠ 0 pada kasus blok dipukul palu uji, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi blok dipukul palu uji: x(t) = (v_0/ω_n) sin(ω_n t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah x(t) = (v_0/ω_n) sin(ω_n t). Langkah hitungnya dimulai dari identifikasi konstanta fisik blok dipukul palu uji, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ω_n = 14,56 rad/s, x_0 = 12,5 mm, v_0 = 0,26 m/s pada blok dipukul palu uji, didapat B = 17,86 mm dan X = 21,8 mm. Latihan: hitung x pada t = 0,1079 s.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada tumbukan impulsif di titik setimbang tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6 Subbab B menuju Bab 6 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen blok dipukul palu uji.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Simpangan dan Kecepatan Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus gabungan simpangan dan kecepatan awal pada katup pegas terpental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter gabungan simpangan dan kecepatan awal pada katup pegas terpental.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung amplitudo gabungan saat x_0 dan v_0 tak nol pada kasus katup pegas terpental, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi katup pegas terpental: X = √(x_0² + (v_0/ω_n)²) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi X = √(x_0² + (v_0/ω_n)²) secara bertahap: tetapkan kondisi batas katup pegas terpental, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ω_n = 14,59 rad/s, x_0 = 15 mm, v_0 = 0,32 m/s pada katup pegas terpental, didapat B = 21,934 mm dan X = 26,572 mm. Latihan: hitung x pada t = 0,1077 s.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada gabungan simpangan dan kecepatan awal untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6 Subbab C menuju Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi katup pegas terpental.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.1 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan dan Percepatan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus kecepatan dan percepatan maksimum pada akselerometer kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi kecepatan dan percepatan maksimum bagi model akselerometer kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan puncak kinematika dari amplitudo bebas pada kasus akselerometer kalibrasi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi akselerometer kalibrasi: v_max = ω_n X, a_max = ω_n² X dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan v_max = ω_n X, a_max = ω_n² X untuk akselerometer kalibrasi, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ω_n = 14,62 rad/s, x_0 = 17,5 mm, v_0 = 0,38 m/s pada akselerometer kalibrasi, didapat B = 25,995 mm dan X = 31,337 mm. Latihan: hitung x pada t = 0,1075 s.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji kecepatan dan percepatan maksimum pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6 Subbab D menuju Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada akselerometer kalibrasi.</p>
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
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik bentuk amplitudo-fasa kosinus pada sistem ayunan isolator motor.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengubah penjumlahan sinus-kosinus ke fasa tunggal pada kasus ayunan isolator motor, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi ayunan isolator motor: x(t) = X cos(ω_n t - φ) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi x(t) = X cos(ω_n t - φ) pada ayunan isolator motor; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ayunan isolator motor (ω_n = 14,64 rad/s, x_0 = 20 mm, v_0 = 0,44 m/s), amplitudo X = 36,104 mm dan fasa φ = 56,36°. Latihan: konversi ke bentuk sinus dengan ψ = 90° - φ.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bentuk amplitudo-fasa kosinus sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6 menuju Bab 7 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik ayunan isolator motor.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Kuadran Sudut Fasa atan2</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi kuadran sudut fasa atan2 pada sinyal sensor perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis koreksi kuadran sudut fasa atan2 untuk komponen sinyal sensor perpindahan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghindari kesalahan fasa 180 derajat pada kuadran ii-iv pada kasus sinyal sensor perpindahan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi sinyal sensor perpindahan: φ = atan2(v_0/ω_n, x_0) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan φ = atan2(v_0/ω_n, x_0); periksa kelurusan elastis serta tanda koordinat sinyal sensor perpindahan lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sinyal sensor perpindahan (ω_n = 33,59 rad/s, x_0 = 22,5 mm, v_0 = 0,5 m/s), amplitudo X = 26,977 mm dan fasa φ = 33,48°. Latihan: konversi ke bentuk sinus dengan ψ = 90° - φ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada koreksi kuadran sudut fasa atan2 model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7 Subbab A menuju Bab 7 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada sinyal sensor perpindahan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.2 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Konversi Bentuk Sinus dan Kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi bentuk sinus dan kosinus pada plot fase dua instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons konversi bentuk sinus dan kosinus secara kuantitatif pada plot fase dua instrumen.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghubungkan konvensi sudut fasa ψ = π/2 - φ pada kasus plot fase dua instrumen, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi plot fase dua instrumen: x(t) = X sin(ω_n t + ψ) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah x(t) = X sin(ω_n t + ψ). Langkah hitungnya dimulai dari identifikasi konstanta fisik plot fase dua instrumen, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada plot fase dua instrumen (ω_n = 30,8 rad/s, x_0 = 25 mm, v_0 = 0,14 m/s), amplitudo X = 25,41 mm dan fasa φ = 10,31°. Latihan: konversi ke bentuk sinus dengan ψ = 90° - φ.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada konversi bentuk sinus dan kosinus tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7 Subbab B menuju Bab 7 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan plot fase dua instrumen.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 1.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>D. Diagram Fasor Kinematika Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Fokus diagram fasor kinematika harmonik pada gerak mesin pengayak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan diagram fasor kinematika harmonik untuk kasus gerak mesin pengayak secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memvisualisasikan hubungan fasa posisi, kecepatan, percepatan pada kasus gerak mesin pengayak, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi gerak mesin pengayak: beda fasa 90° dan 180° dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi beda fasa 90° dan 180° secara bertahap: tetapkan kondisi batas gerak mesin pengayak, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gerak mesin pengayak (ω_n = 28,78 rad/s, x_0 = 5 mm, v_0 = 0,2 m/s), amplitudo X = 8,56 mm dan fasa φ = 54,26°. Latihan: konversi ke bentuk sinus dengan ψ = 90° - φ.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada diagram fasor kinematika harmonik untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7 Subbab C menuju Bab 7 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen gerak mesin pengayak.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Representasi Eksponensial Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus representasi eksponensial kompleks pada formulasi Euler osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter representasi eksponensial kompleks pada formulasi Euler osilasi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyederhanakan aljabar gerak harmonik dengan bilangan kompleks pada kasus formulasi Euler osilasi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi formulasi Euler osilasi: x(t) = Re{C e^(iω_n t)} dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan x(t) = Re{C e^(iω_n t)} untuk formulasi Euler osilasi, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada formulasi Euler osilasi (ω_n = 27,26 rad/s, x_0 = 7,5 mm, v_0 = 0,26 m/s), amplitudo X = 12,135 mm dan fasa φ = 51,83°. Latihan: konversi ke bentuk sinus dengan ψ = 90° - φ.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji representasi eksponensial kompleks pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7 Subbab D menuju Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi formulasi Euler osilasi.</p>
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
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi persamaan gerak puntir j·θ'' + k_t·θ = 0 bagi model roda gila ujung poros jepit.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan frekuensi alami torsional cakram tunggal pada kasus roda gila ujung poros jepit, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi roda gila ujung poros jepit: ω_n = √(k_t / J) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ω_n = √(k_t / J) pada roda gila ujung poros jepit; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros roda gila ujung poros jepit (J = 0,15 kg·m², k_t = 810 N·m/rad) berfrekuensi ω_n = 73,48 rad/s (11,7 Hz). Latihan: hitung torsi puncak bila θ_0 = 0,035 rad.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada persamaan gerak puntir j·θ'' + k_t·θ = 0 sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7 menuju Bab 8 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada roda gila ujung poros jepit.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.3 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Kekakuan Torsional Poros Pejal dan Berongga</h3></summary>
  <p><strong>Catatan:</strong> Fokus kekakuan torsional poros pejal dan berongga pada poros pompa baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik kekakuan torsional poros pejal dan berongga pada sistem poros pompa baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung kekakuan puntir dari geometri penampang poros pada kasus poros pompa baja tahan karat, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi poros pompa baja tahan karat: k_t = G J_p / L dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan k_t = G J_p / L; periksa kelurusan elastis serta tanda koordinat poros pompa baja tahan karat lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros poros pompa baja tahan karat (J = 0,18 kg·m², k_t = 920 N·m/rad) berfrekuensi ω_n = 71,49 rad/s (11,38 Hz). Latihan: hitung torsi puncak bila θ_0 = 0,035 rad.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kekakuan torsional poros pejal dan berongga model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8 Subbab A menuju Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik poros pompa baja tahan karat.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.3 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Poros Torsional Bertingkat Seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus poros torsional bertingkat seri pada poros turbin dua diameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis poros torsional bertingkat seri untuk komponen poros turbin dua diameter.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mereduksi poros berdiameter bertingkat ke satu k_t,eq pada kasus poros turbin dua diameter, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi poros turbin dua diameter: 1/k_t,eq = Σ L_i/(G_i J_pi) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah 1/k_t,eq = Σ L_i/(G_i J_pi). Langkah hitungnya dimulai dari identifikasi konstanta fisik poros turbin dua diameter, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros poros turbin dua diameter (J = 0,21 kg·m², k_t = 1030 N·m/rad) berfrekuensi ω_n = 70,03 rad/s (11,15 Hz). Latihan: hitung torsi puncak bila θ_0 = 0,035 rad.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada poros torsional bertingkat seri tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8 Subbab B menuju Bab 8 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada poros turbin dua diameter.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.4 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Momen Inersia Cakram dan Kopling</h3></summary>
  <p><strong>Catatan:</strong> Fokus gabungan momen inersia cakram dan kopling pada rakitan rem dan kopling flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons gabungan momen inersia cakram dan kopling secara kuantitatif pada rakitan rem dan kopling flens.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menjumlahkan inersia massa komponen sesumbu pada kasus rakitan rem dan kopling flens, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rakitan rem dan kopling flens: J_tot = J_1 + J_2 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi J_tot = J_1 + J_2 secara bertahap: tetapkan kondisi batas rakitan rem dan kopling flens, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros rakitan rem dan kopling flens (J = 0,24 kg·m², k_t = 1140 N·m/rad) berfrekuensi ω_n = 68,92 rad/s (10,97 Hz). Latihan: hitung torsi puncak bila θ_0 = 0,035 rad.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada gabungan momen inersia cakram dan kopling untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8 Subbab C menuju Bab 8 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan rakitan rem dan kopling flens.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.3 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Respon Sudut Puntir dan Tegangan Geser Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus respon sudut puntir dan tegangan geser puncak pada poros uji kelelahan puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan respon sudut puntir dan tegangan geser puncak untuk kasus poros uji kelelahan puntir secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung torsi dan tegangan geser maksimum saat osilasi pada kasus poros uji kelelahan puntir, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi poros uji kelelahan puntir: τ_max = T_max r / J_p dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan τ_max = T_max r / J_p untuk poros uji kelelahan puntir, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros poros uji kelelahan puntir (J = 0,09 kg·m², k_t = 480 N·m/rad) berfrekuensi ω_n = 73,03 rad/s (11,62 Hz). Latihan: hitung torsi puncak bila θ_0 = 0,035 rad.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji respon sudut puntir dan tegangan geser puncak pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8 Subbab D menuju Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen poros uji kelelahan puntir.</p>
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
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter bandul matematis sudut kecil pada bandul uji panjang tetap.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan frekuensi alami bandul sederhana pada kasus bandul uji panjang tetap, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi bandul uji panjang tetap: ω_n = √(g/l) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ω_n = √(g/l) pada bandul uji panjang tetap; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bandul uji panjang tetap (l_eq = 0,52 m), ω_n = 4,343 rad/s dan T_n = 1,447 s. Latihan: hitung ω_n silinder pejal 18,8 kg menggelinding tanpa slip dengan k = 3240 N/m.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bandul matematis sudut kecil sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8 menuju Bab 9 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi bandul uji panjang tetap.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Bandul Fisis dan Teorema Sumbu Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bandul fisis dan teorema sumbu sejajar pada batang penghubung digantung pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi bandul fisis dan teorema sumbu sejajar bagi model batang penghubung digantung pin.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung frekuensi ayun benda tegar tak seragam pada kasus batang penghubung digantung pin, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batang penghubung digantung pin: ω_n = √(mgd / J_O) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ω_n = √(mgd / J_O); periksa kelurusan elastis serta tanda koordinat batang penghubung digantung pin lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang penghubung digantung pin (l_eq = 0,64 m), ω_n = 3,914 rad/s dan T_n = 1,605 s. Latihan: hitung ω_n silinder pejal 20,2 kg menggelinding tanpa slip dengan k = 3560 N/m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bandul fisis dan teorema sumbu sejajar model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9 Subbab A menuju Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada batang penghubung digantung pin.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.2 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Pusat Osilasi (Center of Percussion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pusat osilasi (center of percussion) pada palu uji impak Charpy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik pusat osilasi (center of percussion) pada sistem palu uji impak Charpy.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan panjang ekuivalen dan titik reaksi engsel nol pada kasus palu uji impak Charpy, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi palu uji impak Charpy: l_eq = J_O / (md) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah l_eq = J_O / (md). Langkah hitungnya dimulai dari identifikasi konstanta fisik palu uji impak Charpy, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada palu uji impak Charpy (l_eq = 0,76 m), ω_n = 3,592 rad/s dan T_n = 1,749 s. Latihan: hitung ω_n silinder pejal 21,6 kg menggelinding tanpa slip dengan k = 3880 N/m.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada pusat osilasi (center of percussion) tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9 Subbab B menuju Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik palu uji impak Charpy.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.2 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Bandul dengan Pegas Pemulih Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bandul dengan pegas pemulih tambahan pada katup ayun berpegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis bandul dengan pegas pemulih tambahan untuk komponen katup ayun berpegas.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menggabungkan momen pemulih gravitasi dan pegas pada kasus katup ayun berpegas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi katup ayun berpegas: k_t,eq = mgd + k a² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi k_t,eq = mgd + k a² secara bertahap: tetapkan kondisi batas katup ayun berpegas, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup ayun berpegas (l_eq = 0,88 m), ω_n = 3,338 rad/s dan T_n = 1,882 s. Latihan: hitung ω_n silinder pejal 23 kg menggelinding tanpa slip dengan k = 4200 N/m.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada bandul dengan pegas pemulih tambahan untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9 Subbab C menuju Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada katup ayun berpegas.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.2 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Silinder Menggelinding Tanpa Slip</h3></summary>
  <p><strong>Catatan:</strong> Fokus silinder menggelinding tanpa slip pada drum silinder berpegas datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons silinder menggelinding tanpa slip secara kuantitatif pada drum silinder berpegas datar.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung massa efektif akibat gerak translasi dan rotasi pada kasus drum silinder berpegas datar, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi drum silinder berpegas datar: m_eff = m + J_G/R² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan m_eff = m + J_G/R² untuk drum silinder berpegas datar, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada drum silinder berpegas datar (l_eq = 1 m), ω_n = 3,132 rad/s dan T_n = 2,006 s. Latihan: hitung ω_n silinder pejal 24,4 kg menggelinding tanpa slip dengan k = 4520 N/m.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji silinder menggelinding tanpa slip pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9 Subbab D menuju Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan drum silinder berpegas datar.</p>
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
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan faktor sepertiga massa pegas (m_s / 3) untuk kasus pegas heliks meja getar secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan koreksi sepertiga massa pegas lewat energi pada kasus pegas heliks meja getar, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pegas heliks meja getar: T_s = 1/6 m_s x'² dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi T_s = 1/6 m_s x'² pada pegas heliks meja getar; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pegas heliks meja getar (m = 26,1 kg, m_s = 1,5 kg, k = 4900 N/m), m_eff = 26,6 kg menurunkan ω_n dari 13,7 menjadi 13,57 rad/s. Latihan: hitung selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada faktor sepertiga massa pegas (m_s / 3) sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9 menuju Bab 10 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen pegas heliks meja getar.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Frekuensi Akibat Massa Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi frekuensi akibat massa pegas pada pegas katup kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter koreksi frekuensi akibat massa pegas pada pegas katup kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung pergeseran ω_n saat massa pegas signifikan pada kasus pegas katup kecepatan tinggi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pegas katup kecepatan tinggi: ω_n = √(k/(m + m_s/3)) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ω_n = √(k/(m + m_s/3)); periksa kelurusan elastis serta tanda koordinat pegas katup kecepatan tinggi lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pegas katup kecepatan tinggi (m = 27,5 kg, m_s = 1,75 kg, k = 5220 N/m), m_eff = 28,083 kg menurunkan ω_n dari 13,78 menjadi 13,63 rad/s. Latihan: hitung selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada koreksi frekuensi akibat massa pegas model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10 Subbab A menuju Bab 10 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi pegas katup kecepatan tinggi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.5 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Massa Ekuivalen Balok Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Fokus massa ekuivalen balok kantilever pada bilah kantilever akselerometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi massa ekuivalen balok kantilever bagi model bilah kantilever akselerometer.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memodelkan massa ujung ditambah 23,57% massa kantilever pada kasus bilah kantilever akselerometer, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi bilah kantilever akselerometer: m_eff = m + (33/140)m_b dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah m_eff = m + (33/140)m_b. Langkah hitungnya dimulai dari identifikasi konstanta fisik bilah kantilever akselerometer, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bilah kantilever akselerometer (m = 28,9 kg, m_s = 0,75 kg, k = 5540 N/m), m_eff = 29,15 kg menurunkan ω_n dari 13,85 menjadi 13,79 rad/s. Latihan: hitung selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada massa ekuivalen balok kantilever tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10 Subbab B menuju Bab 10 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada bilah kantilever akselerometer.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.4 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Massa Ekuivalen Balok Tumpuan Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus massa ekuivalen balok tumpuan sederhana pada motor di tengah balok baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik massa ekuivalen balok tumpuan sederhana pada sistem motor di tengah balok baja.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memodelkan massa tengah ditambah 48,57% massa balok pada kasus motor di tengah balok baja, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi motor di tengah balok baja: m_eff = m + (17/35)m_b dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi m_eff = m + (17/35)m_b secara bertahap: tetapkan kondisi batas motor di tengah balok baja, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor di tengah balok baja (m = 6,5 kg, m_s = 1 kg, k = 5860 N/m), m_eff = 6,833 kg menurunkan ω_n dari 30,03 menjadi 29,28 rad/s. Latihan: hitung selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada massa ekuivalen balok tumpuan sederhana untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10 Subbab C menuju Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik motor di tengah balok baja.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Batas Keberlakuan Model 1-DOF Terkoreksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas keberlakuan model 1-dof terkoreksi pada pemilihan model diskret vs kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis batas keberlakuan model 1-dof terkoreksi untuk komponen pemilihan model diskret vs kontinu.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan kapan harus beralih ke sistem kontinu buku 32 pada kasus pemilihan model diskret vs kontinu, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pemilihan model diskret vs kontinu: rasio m_elemen / m_diskret dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan rasio m_elemen / m_diskret untuk pemilihan model diskret vs kontinu, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemilihan model diskret vs kontinu (m = 7,9 kg, m_s = 1,25 kg, k = 6180 N/m), m_eff = 8,317 kg menurunkan ω_n dari 27,97 menjadi 27,26 rad/s. Latihan: hitung selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji batas keberlakuan model 1-dof terkoreksi pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10 Subbab D menuju Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada pemilihan model diskret vs kontinu.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons koefisien redaman kritis c_c secara kuantitatif pada peredam pintu hidrolik.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung ambang redaman kritis dari massa dan kekakuan pada kasus peredam pintu hidrolik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peredam pintu hidrolik: c_c = 2mω_n = 2√(km) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi c_c = 2mω_n = 2√(km) pada peredam pintu hidrolik; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem peredam pintu hidrolik (m = 9,6 kg, k = 6560 N/m) memiliki c_c = 501,9 N·s/m; peredam c = 116,94 N·s/m memberi ζ = 0,233. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada koefisien redaman kritis c_c sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10 menuju Bab 11 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan peredam pintu hidrolik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Rasio Redaman Tak Berdimensi ζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus rasio redaman tak berdimensi ζ pada suspensi kendaraan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan rasio redaman tak berdimensi ζ untuk kasus suspensi kendaraan uji secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menormalisasi redaman terhadap batas kritis tanpa satuan pada kasus suspensi kendaraan uji, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi suspensi kendaraan uji: ζ = c / c_c dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ζ = c / c_c; periksa kelurusan elastis serta tanda koordinat suspensi kendaraan uji lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem suspensi kendaraan uji (m = 11 kg, k = 6880 N/m) memiliki c_c = 550,2 N·s/m; peredam c = 140,3 N·s/m memberi ζ = 0,255. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rasio redaman tak berdimensi ζ model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 Subbab A menuju Bab 11 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen suspensi kendaraan uji.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.2 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Tiga Rezim Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus klasifikasi tiga rezim redaman pada peta respons alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter klasifikasi tiga rezim redaman pada peta respons alat ukur.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membedakan perilaku underdamped, kritis, dan overdamped pada kasus peta respons alat ukur, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peta respons alat ukur: 0<ζ<1, ζ=1, ζ>1 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah 0<ζ<1, ζ=1, ζ>1. Langkah hitungnya dimulai dari identifikasi konstanta fisik peta respons alat ukur, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem peta respons alat ukur (m = 12,4 kg, k = 7200 N/m) memiliki c_c = 597,6 N·s/m; peredam c = 20,92 N·s/m memberi ζ = 0,035. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada klasifikasi tiga rezim redaman tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 Subbab B menuju Bab 11 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi peta respons alat ukur.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas ζ Saat Massa atau Kekakuan Berubah</h3></summary>
  <p><strong>Catatan:</strong> Fokus sensitivitas ζ saat massa atau kekakuan berubah pada truk muatan kosong vs penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi sensitivitas ζ saat massa atau kekakuan berubah bagi model truk muatan kosong vs penuh.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menganalisis perubahan rasio redaman ketika beban bertambah pada kasus truk muatan kosong vs penuh, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi truk muatan kosong vs penuh: ζ ∝ 1/√(km) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ζ ∝ 1/√(km) secara bertahap: tetapkan kondisi batas truk muatan kosong vs penuh, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem truk muatan kosong vs penuh (m = 13,8 kg, k = 7520 N/m) memiliki c_c = 644,29 N·s/m; peredam c = 36,72 N·s/m memberi ζ = 0,057. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada sensitivitas ζ saat massa atau kekakuan berubah untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 Subbab C menuju Bab 11 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada truk muatan kosong vs penuh.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Redaman Viskos Torsional pada Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus redaman viskos torsional pada poros pada peredam fluida poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik redaman viskos torsional pada poros pada sistem peredam fluida poros engkol.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menerapkan rasio redaman pada sistem puntir satu cakram pada kasus peredam fluida poros engkol, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peredam fluida poros engkol: c_tc = 2√(k_t J), ζ_t = c_t/c_tc dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan c_tc = 2√(k_t J), ζ_t = c_t/c_tc untuk peredam fluida poros engkol, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem peredam fluida poros engkol (m = 15,2 kg, k = 1760 N/m) memiliki c_c = 327,12 N·s/m; peredam c = 25,84 N·s/m memberi ζ = 0,079. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji redaman viskos torsional pada poros pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 Subbab D menuju Bab 11 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik peredam fluida poros engkol.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>F. Rentang Nilai Tipikal ζ Struktur dan Peredam</h3></summary>
  <p><strong>Catatan:</strong> Fokus rentang nilai tipikal ζ struktur dan peredam pada perbandingan baja dan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis rentang nilai tipikal ζ struktur dan peredam untuk komponen perbandingan baja dan oli.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memilih estimasi awal rasio redaman material mekanikal pada kasus perbandingan baja dan oli, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi perbandingan baja dan oli: ζ = 0,005–0,7 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ζ = 0,005–0,7 pada perbandingan baja dan oli; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem perbandingan baja dan oli (m = 16,6 kg, k = 2080 N/m) memiliki c_c = 371,63 N·s/m; peredam c = 37,54 N·s/m memberi ζ = 0,101. Latihan: tentukan c agar tercapai kondisi kritis ζ = 1.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rentang nilai tipikal ζ struktur dan peredam sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 Subbab E menuju Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada perbandingan baja dan oli.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons persamaan karakteristik kuadratik secara kuantitatif pada dudukan instrumen teredam.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan persamaan akar dari ansatz eksponensial e^(st) pada kasus dudukan instrumen teredam, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi dudukan instrumen teredam: s² + 2ζω_n s + ω_n² = 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan s² + 2ζω_n s + ω_n² = 0; periksa kelurusan elastis serta tanda koordinat dudukan instrumen teredam lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan instrumen teredam (ω_n = 11,59 rad/s, ζ = 0,123), akar karakteristiknya s_1,2 = -1,426 ± i·11,506 1/s. Latihan: hitung dua akar real bila ζ diubah ke 1,4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada persamaan karakteristik kuadratik model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11 menuju Bab 12 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan dudukan instrumen teredam.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Akar Kompleks Konjugat (0 < ζ < 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar kompleks konjugat (0 < ζ < 1) pada pemetaan kutub bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan akar kompleks konjugat (0 < ζ < 1) untuk kasus pemetaan kutub bidang-s secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan bagian real dan imajiner akar kurang teredam pada kasus pemetaan kutub bidang-s, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pemetaan kutub bidang-s: s_1,2 = -ζω_n ± iω_d dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah s_1,2 = -ζω_n ± iω_d. Langkah hitungnya dimulai dari identifikasi konstanta fisik pemetaan kutub bidang-s, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pemetaan kutub bidang-s (ω_n = 11,88 rad/s, ζ = 0,145), akar karakteristiknya s_1,2 = -1,722 ± i·11,754 1/s. Latihan: hitung dua akar real bila ζ diubah ke 1,4.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada akar kompleks konjugat (0 < ζ < 1) tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 Subbab A menuju Bab 12 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen pemetaan kutub bidang-s.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Akar Real Kembar (ζ = 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar real kembar (ζ = 1) pada penahan kejut terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter akar real kembar (ζ = 1) pada penahan kejut terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menjelaskan munculnya suku pengali waktu t pada akar kembar pada kasus penahan kejut terkalibrasi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penahan kejut terkalibrasi: s_1 = s_2 = -ω_n dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi s_1 = s_2 = -ω_n secara bertahap: tetapkan kondisi batas penahan kejut terkalibrasi, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penahan kejut terkalibrasi (ω_n = 12,12 rad/s, ζ = 0,167), akar karakteristiknya s_1,2 = -2,024 ± i·11,951 1/s. Latihan: hitung dua akar real bila ζ diubah ke 1,4.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada akar real kembar (ζ = 1) untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 Subbab B menuju Bab 12 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi penahan kejut terkalibrasi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Dua Akar Real Negatif Berbeda (ζ > 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus dua akar real negatif berbeda (ζ > 1) pada penutup katup hidrolik berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi dua akar real negatif berbeda (ζ > 1) bagi model penutup katup hidrolik berat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung dua konstanta peluruhan aperiodik pada kasus penutup katup hidrolik berat, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penutup katup hidrolik berat: s_1,2 = -ζω_n ± ω_n√(ζ²-1) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan s_1,2 = -ζω_n ± ω_n√(ζ²-1) untuk penutup katup hidrolik berat, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penutup katup hidrolik berat (ω_n = 12,33 rad/s, ζ = 0,189), akar karakteristiknya s_1,2 = -2,33 ± i·12,107 1/s. Latihan: hitung dua akar real bila ζ diubah ke 1,4.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji dua akar real negatif berbeda (ζ > 1) pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 Subbab C menuju Bab 12 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada penutup katup hidrolik berat.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Asimtotik dan Jejak Akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus stabilitas asimtotik dan jejak akar pada penyetelan katup bypass oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik stabilitas asimtotik dan jejak akar pada sistem penyetelan katup bypass oli.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menjamin peluruhan menuju nol untuk c > 0 dan k > 0 pada kasus penyetelan katup bypass oli, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penyetelan katup bypass oli: Re(s) < 0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi Re(s) < 0 pada penyetelan katup bypass oli; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyetelan katup bypass oli (ω_n = 12,51 rad/s, ζ = 0,211), akar karakteristiknya s_1,2 = -2,639 ± i·12,228 1/s. Latihan: hitung dua akar real bila ζ diubah ke 1,4.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada stabilitas asimtotik dan jejak akar sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 Subbab D menuju Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik penyetelan katup bypass oli.</p>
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
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis solusi trigonometri underdamped untuk komponen getaran kejut mesin uji.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan koefisien solusi dari posisi dan kecepatan awal pada kasus getaran kejut mesin uji, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi getaran kejut mesin uji: A = x_0, B = (v_0 + ζω_n x_0)/ω_d dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan A = x_0, B = (v_0 + ζω_n x_0)/ω_d; periksa kelurusan elastis serta tanda koordinat getaran kejut mesin uji lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada getaran kejut mesin uji (ω_d = 12,34 rad/s, τ = 0,338 s), x_0 = 7,5 mm dan v_0 = 0,2 m/s memberi X = 19,508 mm dan t_s(2%) ≈ 1,35 s. Latihan: hitung selubung saat t = 2τ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada solusi trigonometri underdamped model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 menuju Bab 13 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada getaran kejut mesin uji.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Amplitudo-Fasa Meluruh</h3></summary>
  <p><strong>Catatan:</strong> Fokus bentuk amplitudo-fasa meluruh pada rekonstruksi sinyal waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons bentuk amplitudo-fasa meluruh secara kuantitatif pada rekonstruksi sinyal waktu.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menggabungkan suku sinus-kosinus menjadi selubung tunggal pada kasus rekonstruksi sinyal waktu, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rekonstruksi sinyal waktu: X e^(-ζω_n t) cos(ω_d t - φ) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah X e^(-ζω_n t) cos(ω_d t - φ). Langkah hitungnya dimulai dari identifikasi konstanta fisik rekonstruksi sinyal waktu, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekonstruksi sinyal waktu (ω_d = 12,4 rad/s, τ = 0,306 s), x_0 = 10 mm dan v_0 = 0,26 m/s memberi X = 25,636 mm dan t_s(2%) ≈ 1,22 s. Latihan: hitung selubung saat t = 2τ.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada bentuk amplitudo-fasa meluruh tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13 Subbab A menuju Bab 13 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan rekonstruksi sinyal waktu.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Selubung Eksponensial dan Konstanta Waktu τ</h3></summary>
  <p><strong>Catatan:</strong> Fokus selubung eksponensial dan konstanta waktu τ pada meja timbang presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan selubung eksponensial dan konstanta waktu τ untuk kasus meja timbang presisi secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung waktu peluruhan amplitudo menuju 36,8% nilai awal pada kasus meja timbang presisi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi meja timbang presisi: τ = 1/(ζω_n) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi τ = 1/(ζω_n) secara bertahap: tetapkan kondisi batas meja timbang presisi, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja timbang presisi (ω_d = 12,94 rad/s, τ = 2,207 s), x_0 = 12,5 mm dan v_0 = 0,32 m/s memberi X = 28,103 mm dan t_s(2%) ≈ 8,83 s. Latihan: hitung selubung saat t = 2τ.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada selubung eksponensial dan konstanta waktu τ untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13 Subbab B menuju Bab 13 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen meja timbang presisi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Waktu Pengendapan (Settling Time) 2% dan 5%</h3></summary>
  <p><strong>Catatan:</strong> Fokus waktu pengendapan (settling time) 2% dan 5% pada lengan robot setelah berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter waktu pengendapan (settling time) 2% dan 5% pada lengan robot setelah berhenti.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan durasi hingga osilasi berada dalam pita toleransi pada kasus lengan robot setelah berhenti, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lengan robot setelah berhenti: t_s(2%) ≈ 4τ, t_s(5%) ≈ 3τ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan t_s(2%) ≈ 4τ, t_s(5%) ≈ 3τ untuk lengan robot setelah berhenti, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan robot setelah berhenti (ω_d = 13,04 rad/s, τ = 1,344 s), x_0 = 15 mm dan v_0 = 0,38 m/s memberi X = 33,548 mm dan t_s(2%) ≈ 5,37 s. Latihan: hitung selubung saat t = 2τ.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji waktu pengendapan (settling time) 2% dan 5% pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13 Subbab C menuju Bab 13 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi lengan robot setelah berhenti.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Pergeseran Puncak dan Spiral Bidang Fasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pergeseran puncak dan spiral bidang fasa pada peluruhan energi bidang fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi pergeseran puncak dan spiral bidang fasa bagi model peluruhan energi bidang fasa.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menjelaskan mengapa puncak x(t) mendahului selubung maksimum pada kasus peluruhan energi bidang fasa, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peluruhan energi bidang fasa: spiral menuju (0,0) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi spiral menuju (0,0) pada peluruhan energi bidang fasa; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peluruhan energi bidang fasa (ω_d = 26,93 rad/s, τ = 0,469 s), x_0 = 17,5 mm dan v_0 = 0,44 m/s memberi X = 24,909 mm dan t_s(2%) ≈ 1,87 s. Latihan: hitung selubung saat t = 2τ.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pergeseran puncak dan spiral bidang fasa sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13 Subbab D menuju Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada peluruhan energi bidang fasa.</p>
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
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik rumus frekuensi alami teredam ω_d pada sistem pembacaan osiloskop kejut.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung penurunan frekuensi osilasi akibat redaman pada kasus pembacaan osiloskop kejut, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pembacaan osiloskop kejut: ω_d = ω_n √(1 - ζ²) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan ω_d = ω_n √(1 - ζ²); periksa kelurusan elastis serta tanda koordinat pembacaan osiloskop kejut lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembacaan osiloskop kejut (ω_n = 25,2 rad/s, ζ = 0,101), ω_d = 25,074 rad/s (turun 0,511%) dan T_d = 0,2506 s. Latihan: hitung penurunan ω_d jika ζ = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rumus frekuensi alami teredam ω_d model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13 menuju Bab 14 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik pembacaan osiloskop kejut.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Periode Teredam T_d dan Frekuensi f_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus periode teredam t_d dan frekuensi f_d pada rekaman akselerometer uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis periode teredam t_d dan frekuensi f_d untuk komponen rekaman akselerometer uji.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengonversi jarak antar-puncak grafik waktu menjadi ω_d pada kasus rekaman akselerometer uji, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rekaman akselerometer uji: T_d = 2π/ω_d dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah T_d = 2π/ω_d. Langkah hitungnya dimulai dari identifikasi konstanta fisik rekaman akselerometer uji, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman akselerometer uji (ω_n = 24,1 rad/s, ζ = 0,123), ω_d = 23,92 rad/s (turun 0,759%) dan T_d = 0,2627 s. Latihan: hitung penurunan ω_d jika ζ = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada periode teredam t_d dan frekuensi f_d tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14 Subbab A menuju Bab 14 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada rekaman akselerometer uji.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 2.3 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Redaman Kecil (ζ ≤ 0,1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi redaman kecil (ζ ≤ 0,1) pada struktur rangka baja ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons aproksimasi redaman kecil (ζ ≤ 0,1) secara kuantitatif pada struktur rangka baja ringan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menilai kapan ω_d boleh disamakan dengan ω_n pada kasus struktur rangka baja ringan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi struktur rangka baja ringan: galat < 0,5% dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi galat < 0,5% secara bertahap: tetapkan kondisi batas struktur rangka baja ringan, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada struktur rangka baja ringan (ω_n = 23,23 rad/s, ζ = 0,145), ω_d = 22,982 rad/s (turun 1,057%) dan T_d = 0,2734 s. Latihan: hitung penurunan ω_d jika ζ = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada aproksimasi redaman kecil (ζ ≤ 0,1) untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14 Subbab B menuju Bab 14 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan struktur rangka baja ringan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Frekuensi pada Redaman Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pergeseran frekuensi pada redaman tinggi pada suspensi alat berat oli kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan pergeseran frekuensi pada redaman tinggi untuk kasus suspensi alat berat oli kental secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung penyusutan ω_d yang signifikan pada redaman besar pada kasus suspensi alat berat oli kental, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi suspensi alat berat oli kental: ζ = 0,3–0,8 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan ζ = 0,3–0,8 untuk suspensi alat berat oli kental, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suspensi alat berat oli kental (ω_n = 22,51 rad/s, ζ = 0,167), ω_d = 22,195 rad/s (turun 1,404%) dan T_d = 0,2831 s. Latihan: hitung penurunan ω_d jika ζ = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji pergeseran frekuensi pada redaman tinggi pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14 Subbab C menuju Bab 14 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen suspensi alat berat oli kental.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>E. Koreksi Nilai ω_n dan k dari Data T_d Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus koreksi nilai ω_n dan k dari data t_d terukur pada identifikasi kekakuan kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter koreksi nilai ω_n dan k dari data t_d terukur pada identifikasi kekakuan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengembalikan ω_d terukur ke ω_n sebelum menghitung k pada kasus identifikasi kekakuan kendaraan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi identifikasi kekakuan kendaraan: ω_n = ω_d / √(1 - ζ²) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ω_n = ω_d / √(1 - ζ²) pada identifikasi kekakuan kendaraan; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada identifikasi kekakuan kendaraan (ω_n = 21,92 rad/s, ζ = 0,189), ω_d = 21,52 rad/s (turun 1,802%) dan T_d = 0,292 s. Latihan: hitung penurunan ω_d jika ζ = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada koreksi nilai ω_n dan k dari data t_d terukur sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14 Subbab D menuju Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi identifikasi kekakuan kendaraan.</p>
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
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi solusi homogen teredam kritis bagi model penahan pintu terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung a = x_0 dan b = v_0 + ω_n x_0 pada kasus penahan pintu terkalibrasi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penahan pintu terkalibrasi: x(t) = (A + Bt) e^(-ω_n t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan x(t) = (A + Bt) e^(-ω_n t); periksa kelurusan elastis serta tanda koordinat penahan pintu terkalibrasi lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kritis penahan pintu terkalibrasi (ζ = 1, ω_n = 21,3 rad/s, x_0 = 10 mm, v_0 = 0,38 m/s) memberi B = 592,99 mm/s dan x(1/ω_n) = 13,921 mm. Latihan: cari syarat v_0 agar terjadi overshoot.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada solusi homogen teredam kritis model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14 menuju Bab 15 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada penahan pintu terkalibrasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Peluruhan Monoton dari Keadaan Diam (v_0 = 0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus peluruhan monoton dari keadaan diam (v_0 = 0) pada jarum penunjuk instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik peluruhan monoton dari keadaan diam (v_0 = 0) pada sistem jarum penunjuk instrumen.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membuktikan gerak tanpa melintasi nol bila v_0 = 0 pada kasus jarum penunjuk instrumen, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi jarum penunjuk instrumen: x(t) = x_0(1 + ω_n t)e^(-ω_n t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah x(t) = x_0(1 + ω_n t)e^(-ω_n t). Langkah hitungnya dimulai dari identifikasi konstanta fisik jarum penunjuk instrumen, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kritis jarum penunjuk instrumen (ζ = 1, ω_n = 20,88 rad/s, x_0 = 12,5 mm, v_0 = 0,44 m/s) memberi B = 700,99 mm/s dan x(1/ω_n) = 16,949 mm. Latihan: cari syarat v_0 agar terjadi overshoot.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada peluruhan monoton dari keadaan diam (v_0 = 0) tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 Subbab A menuju Bab 15 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik jarum penunjuk instrumen.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Satu Kali Overshoot Akibat Kecepatan Awal Negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus satu kali overshoot akibat kecepatan awal negatif pada penghenti kejut bertumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis satu kali overshoot akibat kecepatan awal negatif untuk komponen penghenti kejut bertumbukan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan syarat kecepatan awal yang memicu satu overshoot pada kasus penghenti kejut bertumbukan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penghenti kejut bertumbukan: v_0 < -ω_n x_0 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi v_0 < -ω_n x_0 secara bertahap: tetapkan kondisi batas penghenti kejut bertumbukan, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kritis penghenti kejut bertumbukan (ζ = 1, ω_n = 10,21 rad/s, x_0 = 15 mm, v_0 = 0,5 m/s) memberi B = 653,09 mm/s dan x(1/ω_n) = 29,059 mm. Latihan: cari syarat v_0 agar terjadi overshoot.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada satu kali overshoot akibat kecepatan awal negatif untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 Subbab B menuju Bab 15 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada penghenti kejut bertumbukan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Waktu Puncak Ekstremum Respons Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus waktu puncak ekstremum respons kritis pada ayunan balik pintu pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons waktu puncak ekstremum respons kritis secara kuantitatif pada ayunan balik pintu pengaman.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan waktu terjadinya simpangan balik maksimum pada kasus ayunan balik pintu pengaman, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi ayunan balik pintu pengaman: t_p = -A/B + 1/ω_n dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan t_p = -A/B + 1/ω_n untuk ayunan balik pintu pengaman, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kritis ayunan balik pintu pengaman (ζ = 1, ω_n = 10,61 rad/s, x_0 = 17,5 mm, v_0 = 0,14 m/s) memberi B = 325,72 mm/s dan x(1/ω_n) = 17,729 mm. Latihan: cari syarat v_0 agar terjadi overshoot.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji waktu puncak ekstremum respons kritis pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 Subbab C menuju Bab 15 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan ayunan balik pintu pengaman.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.4 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan c = 2√(km) untuk Pemulihan Tercepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus penyetelan c = 2√(km) untuk pemulihan tercepat pada meja timbang analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan penyetelan c = 2√(km) untuk pemulihan tercepat untuk kasus meja timbang analitik secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah merancang peredam agar pulih tercepat tanpa berosilasi pada kasus meja timbang analitik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi meja timbang analitik: c_opt = 2√(km) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi c_opt = 2√(km) pada meja timbang analitik; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kritis meja timbang analitik (ζ = 1, ω_n = 10,95 rad/s, x_0 = 20 mm, v_0 = 0,2 m/s) memberi B = 419,09 mm/s dan x(1/ω_n) = 21,432 mm. Latihan: cari syarat v_0 agar terjadi overshoot.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyetelan c = 2√(km) untuk pemulihan tercepat sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 Subbab D menuju Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen meja timbang analitik.</p>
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
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter solusi dua eksponensial overdamped pada pintu tahan api viskos tinggi.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyelesaikan koefisien c_1 dan c_2 dari syarat awal pada kasus pintu tahan api viskos tinggi, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pintu tahan api viskos tinggi: x(t) = C_1 e^(s_1 t) + C_2 e^(s_2 t) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan x(t) = C_1 e^(s_1 t) + C_2 e^(s_2 t); periksa kelurusan elastis serta tanda koordinat pintu tahan api viskos tinggi lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu tahan api viskos tinggi (ω_n = 11,29 rad/s, ζ = 2,15), akar lambat s_1 = -2,785 1/s (τ_1 = 0,359 s) dan s_2 = -45,755 1/s. Latihan: hitung C_1, C_2 untuk x_0 = 22,5 mm, v_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada solusi dua eksponensial overdamped model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 15 menuju Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi pintu tahan api viskos tinggi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Akar Lambat Dominan dan Konstanta Waktu τ_1</h3></summary>
  <p><strong>Catatan:</strong> Fokus akar lambat dominan dan konstanta waktu τ_1 pada katup peredam berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi akar lambat dominan dan konstanta waktu τ_1 bagi model katup peredam berat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menunjukkan bagaimana akar s_1 mengendalikan ekor peluruhan pada kasus katup peredam berat, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi katup peredam berat: τ_1 = -1/s_1 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah τ_1 = -1/s_1. Langkah hitungnya dimulai dari identifikasi konstanta fisik katup peredam berat, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup peredam berat (ω_n = 11,54 rad/s, ζ = 1,35), akar lambat s_1 = -5,111 1/s (τ_1 = 0,196 s) dan s_2 = -26,035 1/s. Latihan: hitung C_1, C_2 untuk x_0 = 25 mm, v_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada akar lambat dominan dan konstanta waktu τ_1 tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 16 Subbab A menuju Bab 16 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada katup peredam berat.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Eksponensial Tunggal (ζ >> 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi eksponensial tunggal (ζ >> 1) pada peredam oli massa ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik aproksimasi eksponensial tunggal (ζ >> 1) pada sistem peredam oli massa ringan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menyederhanakan ekor respons saat redaman sangat dominan pada kasus peredam oli massa ringan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peredam oli massa ringan: s_1 ≈ -k/c dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi s_1 ≈ -k/c secara bertahap: tetapkan kondisi batas peredam oli massa ringan, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peredam oli massa ringan (ω_n = 11,75 rad/s, ζ = 1,55), akar lambat s_1 = -4,298 1/s (τ_1 = 0,233 s) dan s_2 = -32,134 1/s. Latihan: hitung C_1, C_2 untuk x_0 = 5 mm, v_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada aproksimasi eksponensial tunggal (ζ >> 1) untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 16 Subbab B menuju Bab 16 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik peredam oli massa ringan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Pelintasan Nol Tunggal dan Waktu Pulih vs Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pelintasan nol tunggal dan waktu pulih vs kritis pada evaluasi oli terlalu kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis pelintasan nol tunggal dan waktu pulih vs kritis untuk komponen evaluasi oli terlalu kental.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membuktikan penambahan redaman di atas kritis memperlambat pulih pada kasus evaluasi oli terlalu kental, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi evaluasi oli terlalu kental: t_pulih(ζ>1) > t_pulih(ζ=1) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan t_pulih(ζ>1) > t_pulih(ζ=1) untuk evaluasi oli terlalu kental, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada evaluasi oli terlalu kental (ω_n = 11,94 rad/s, ζ = 1,75), akar lambat s_1 = -3,749 1/s (τ_1 = 0,267 s) dan s_2 = -38,054 1/s. Latihan: hitung C_1, C_2 untuk x_0 = 7,5 mm, v_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji pelintasan nol tunggal dan waktu pulih vs kritis pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 16 Subbab C menuju Bab 16 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada evaluasi oli terlalu kental.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi Akar s_1 dari Kurva Peluruhan Semilog</h3></summary>
  <p><strong>Catatan:</strong> Fokus identifikasi akar s_1 dari kurva peluruhan semilog pada bangku uji peredam industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons identifikasi akar s_1 dari kurva peluruhan semilog secara kuantitatif pada bangku uji peredam industri.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengekstrak konstanta waktu dominan dari data uji pada kasus bangku uji peredam industri, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi bangku uji peredam industri: kemiringan ln|x(t)| vs t dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi kemiringan ln|x(t)| vs t pada bangku uji peredam industri; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bangku uji peredam industri (ω_n = 12,11 rad/s, ζ = 1,95), akar lambat s_1 = -3,343 1/s (τ_1 = 0,299 s) dan s_2 = -43,903 1/s. Latihan: hitung C_1, C_2 untuk x_0 = 10 mm, v_0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi akar s_1 dari kurva peluruhan semilog sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 16 Subbab D menuju Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan bangku uji peredam industri.</p>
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
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan definisi dekremen logaritmik δ untuk kasus osilasi lengan kantilever secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menurunkan δ = 2πζ / √(1 - ζ²) dari rasio selubung pada kasus osilasi lengan kantilever, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi osilasi lengan kantilever: δ = ln(x_i / x_{i+1}) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan δ = ln(x_i / x_{i+1}); periksa kelurusan elastis serta tanda koordinat osilasi lengan kantilever lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji osilasi lengan kantilever mencatat x_1 = 16 mm dan x_2 = 4,774 mm (T_d = 0,5208 s), sehingga δ = 1,2093 dan ζ = 0,189. Latihan: hitung c bila m = 31 kg.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dekremen logaritmik δ model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 16 menuju Bab 17 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen osilasi lengan kantilever.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Konversi Eksak δ ke Rasio Redaman ζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus konversi eksak δ ke rasio redaman ζ pada uji kejut peredam karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter konversi eksak δ ke rasio redaman ζ pada uji kejut peredam karet.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung ζ eksak tanpa mengasumsikan redaman kecil pada kasus uji kejut peredam karet, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi uji kejut peredam karet: ζ = δ / √(4π² + δ²) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah ζ = δ / √(4π² + δ²). Langkah hitungnya dimulai dari identifikasi konstanta fisik uji kejut peredam karet, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji uji kejut peredam karet mencatat x_1 = 18,5 mm dan x_2 = 4,766 mm (T_d = 0,2666 s), sehingga δ = 1,3563 dan ζ = 0,211. Latihan: hitung c bila m = 8,6 kg.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada konversi eksak δ ke rasio redaman ζ tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 17 Subbab A menuju Bab 17 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi uji kejut peredam karet.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Pasal 3.2 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Linearitas Viskos dari Rasio Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus verifikasi linearitas viskos dari rasio puncak pada validasi peredam oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi verifikasi linearitas viskos dari rasio puncak bagi model validasi peredam oli.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menguji konsistensi rasio antar-siklus pada sinyal terukur pada kasus validasi peredam oli, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi validasi peredam oli: x_1/x_2 = x_2/x_3 = e^δ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi x_1/x_2 = x_2/x_3 = e^δ secara bertahap: tetapkan kondisi batas validasi peredam oli, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji validasi peredam oli mencatat x_1 = 21 mm dan x_2 = 4,66 mm (T_d = 0,2801 s), sehingga δ = 1,5054 dan ζ = 0,233. Latihan: hitung c bila m = 10 kg.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada verifikasi linearitas viskos dari rasio puncak untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 17 Subbab B menuju Bab 17 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada validasi peredam oli.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Koefisien c dari δ, T_d, dan m</h3></summary>
  <p><strong>Catatan:</strong> Fokus menentukan koefisien c dari δ, t_d, dan m pada karakterisasi prototipe lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik menentukan koefisien c dari δ, t_d, dan m pada sistem karakterisasi prototipe lab.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menggabungkan hasil δ dan t_d untuk memperoleh c (n·s/m) pada kasus karakterisasi prototipe lab, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi karakterisasi prototipe lab: c = 2 m ω_n ζ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan c = 2 m ω_n ζ untuk karakterisasi prototipe lab, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji karakterisasi prototipe lab mencatat x_1 = 23,5 mm dan x_2 = 4,482 mm (T_d = 0,2921 s), sehingga δ = 1,657 dan ζ = 0,255. Latihan: hitung c bila m = 11,4 kg.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji menentukan koefisien c dari δ, t_d, dan m pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 17 Subbab C menuju Bab 17 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik karakterisasi prototipe lab.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Puncak Kecepatan/Percepatan dan Koreksi Offset</h3></summary>
  <p><strong>Catatan:</strong> Fokus penggunaan puncak kecepatan/percepatan dan koreksi offset pada sinyal akselerometer dengan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis penggunaan puncak kecepatan/percepatan dan koreksi offset untuk komponen sinyal akselerometer dengan DC.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mencegah bias perhitungan δ akibat offset dc dan sampling pada kasus sinyal akselerometer dengan DC, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi sinyal akselerometer dengan DC: koreksi garis nol sebelum rasio dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi koreksi garis nol sebelum rasio pada sinyal akselerometer dengan DC; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji sinyal akselerometer dengan DC mencatat x_1 = 26 mm dan x_2 = 20,865 mm (T_d = 0,2914 s), sehingga δ = 0,22 dan ζ = 0,035. Latihan: hitung c bila m = 12,8 kg.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penggunaan puncak kecepatan/percepatan dan koreksi offset sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 17 Subbab D menuju Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada sinyal akselerometer dengan DC.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons dekremen logaritmik multi-siklus n secara kuantitatif pada rangka baja redaman ringan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengurangi galat pembacaan puncak pada sistem redaman kecil pada kasus rangka baja redaman ringan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rangka baja redaman ringan: δ = (1/N) ln(x_i / x_{i+N}) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan δ = (1/N) ln(x_i / x_{i+N}); periksa kelurusan elastis serta tanda koordinat rangka baja redaman ringan lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka baja redaman ringan, x_0 = 34 mm turun ke x_9 = 1,347 mm memberi δ = 0,3587 (ζ_aproks = 0,0571), dengan ΔE = 1,0144 J dari E_1 = 1,9813 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dekremen logaritmik multi-siklus n model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 17 menuju Bab 18 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan rangka baja redaman ringan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.6 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Siklus Peluruhan 50% dan 90%</h3></summary>
  <p><strong>Catatan:</strong> Fokus jumlah siklus peluruhan 50% dan 90% pada durasi rekaman impact test.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan jumlah siklus peluruhan 50% dan 90% untuk kasus durasi rekaman impact test secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah merencanakan panjang waktu perekaman uji pukul pada kasus durasi rekaman impact test, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi durasi rekaman impact test: N_50% ≈ 0,11/ζ, N_90% ≈ 0,366/ζ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah N_50% ≈ 0,11/ζ, N_90% ≈ 0,366/ζ. Langkah hitungnya dimulai dari identifikasi konstanta fisik durasi rekaman impact test, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada durasi rekaman impact test, x_0 = 22 mm turun ke x_5 = 1,825 mm memberi δ = 0,4979 (ζ_aproks = 0,0792), dengan ΔE = 0,0525 J dari E_1 = 0,0833 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada jumlah siklus peluruhan 50% dan 90% tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 Subbab A menuju Bab 18 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen durasi rekaman impact test.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Redaman Kecil δ ≈ 2πζ</h3></summary>
  <p><strong>Catatan:</strong> Fokus aproksimasi redaman kecil δ ≈ 2πζ pada penilaian cepat lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter aproksimasi redaman kecil δ ≈ 2πζ pada penilaian cepat lapangan.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah memeriksa galat relatif aproksimasi untuk ζ < 0,1 pada kasus penilaian cepat lapangan, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi penilaian cepat lapangan: ζ ≈ δ/(2π) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ζ ≈ δ/(2π) secara bertahap: tetapkan kondisi batas penilaian cepat lapangan, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penilaian cepat lapangan, x_0 = 25 mm turun ke x_6 = 0,544 mm memberi δ = 0,6379 (ζ_aproks = 0,1015), dengan ΔE = 0,1415 J dari E_1 = 0,1963 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada aproksimasi redaman kecil δ ≈ 2πζ untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 Subbab B menuju Bab 18 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi penilaian cepat lapangan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>D. Regresi Linear ln(x_i) pada Data Bising</h3></summary>
  <p><strong>Catatan:</strong> Fokus regresi linear ln(x_i) pada data bising pada uji getar dengan noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi regresi linear ln(x_i) pada data bising bagi model uji getar dengan noise.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung δ secara tangguh lewat metode kuadrat terkecil pada kasus uji getar dengan noise, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi uji getar dengan noise: kemiringan = -δ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan kemiringan = -δ untuk uji getar dengan noise, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji getar dengan noise, x_0 = 28 mm turun ke x_7 = 0,12 mm memberi δ = 0,7787 (ζ_aproks = 0,1239), dengan ΔE = 0,2881 J dari E_1 = 0,365 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji regresi linear ln(x_i) pada data bising pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 Subbab C menuju Bab 18 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada uji getar dengan noise.</p>
  <p><strong>Sumber:</strong> ISO 18431-2:2004 (ISO 18431-2:2004, Mechanical vibration and shock - Signal processing).</p>
  </details>
  <details>
  <summary><h3>E. Disipasi Energi per Siklus pada Getaran Bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus disipasi energi per siklus pada getaran bebas pada beban termal fluida peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik disipasi energi per siklus pada getaran bebas pada sistem beban termal fluida peredam.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung energi mekanik yang berubah menjadi panas tiap siklus pada kasus beban termal fluida peredam, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi beban termal fluida peredam: ΔE/E_i = 1 - e^(-2δ) ≈ 4πζ dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi ΔE/E_i = 1 - e^(-2δ) ≈ 4πζ pada beban termal fluida peredam; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban termal fluida peredam, x_0 = 31 mm turun ke x_8 = 0,02 mm memberi δ = 0,9208 (ζ_aproks = 0,1465), dengan ΔE = 0,5009 J dari E_1 = 0,5953 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada disipasi energi per siklus pada getaran bebas sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 Subbab D menuju Bab 18 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik beban termal fluida peredam.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2.5 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>F. Batas Domain Waktu (Buku 26) vs Half-Power (Buku 28)</h3></summary>
  <p><strong>Catatan:</strong> Fokus batas domain waktu (buku 26) vs half-power (buku 28) pada pemilihan metode uji redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target subbab ini ialah ketepatan analisis batas domain waktu (buku 26) vs half-power (buku 28) untuk komponen pemilihan metode uji redaman.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membedakan cakupan dekremen logaritmik dari metode resonansi pada kasus pemilihan metode uji redaman, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pemilihan metode uji redaman: uji bebas vs respon frekuensi dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan uji bebas vs respon frekuensi; periksa kelurusan elastis serta tanda koordinat pemilihan metode uji redaman lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemilihan metode uji redaman, x_0 = 34 mm turun ke x_9 = 0,002 mm memberi δ = 1,0642 (ζ_aproks = 0,1694), dengan ΔE = 0,7869 J dari E_1 = 0,8932 J. Latihan: hitung N_50%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas domain waktu (buku 26) vs half-power (buku 28) model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 Subbab E menuju Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan redaman kecil di luar batasnya tanpa mengecek nilai ζ pada pemilihan metode uji redaman.</p>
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
  <h4>Tujuan</h4><p>Pembaca dilatih mengevaluasi respons persamaan gerak dan peluruhan linear gesekan kering secara kuantitatif pada blok logam pelat kering.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menghitung penurunan amplitudo linear tiap siklus gesek coulomb pada kasus blok logam pelat kering, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi blok logam pelat kering: ΔX = 4 f_k / k per siklus dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti adalah ΔX = 4 f_k / k per siklus. Langkah hitungnya dimulai dari identifikasi konstanta fisik blok logam pelat kering, dilanjutkan substitusi berurutan hingga diperoleh keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok logam pelat kering (k = 2240 N/m, f_k = 9 N), peluruhan linear ΔX = 16,071 mm/siklus dan zona mati |x| ≤ 4,018 mm. Latihan: hitung siklus berhenti dari x_0 = 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada persamaan gerak dan peluruhan linear gesekan kering tanpa eksitasi luar maupun kopling banyak derajat kebebasan (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18 menuju Bab 19 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rad/s dan Hz ketika memasukkan frekuensi ke persamaan blok logam pelat kering.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.7 (Singiresu S. Rao, Mechanical Vibrations (6th ed. in SI Units, Pearson, 2018)).</p>
  </details>
  <details>
  <summary><h3>B. Zona Mati (Dead Zone) dan Jumlah Siklus Berhenti</h3></summary>
  <p><strong>Catatan:</strong> Fokus zona mati (dead zone) dan jumlah siklus berhenti pada mekanisme geser tanpa pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan zona mati (dead zone) dan jumlah siklus berhenti untuk kasus mekanisme geser tanpa pelumas secara akurat.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah menentukan posisi berhenti akhir di luar titik nol geometris pada kasus mekanisme geser tanpa pelumas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi mekanisme geser tanpa pelumas: |x_stop| ≤ f_s / k dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi |x_stop| ≤ f_s / k secara bertahap: tetapkan kondisi batas mekanisme geser tanpa pelumas, masukkan data terukur, kemudian uji konsistensi dimensi ruas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mekanisme geser tanpa pelumas (k = 2560 N/m, f_k = 11,5 N), peluruhan linear ΔX = 17,969 mm/siklus dan zona mati |x| ≤ 4,492 mm. Latihan: hitung siklus berhenti dari x_0 = 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada zona mati (dead zone) dan jumlah siklus berhenti untuk satu koordinat gerak; gaya luar periodik tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 19 Subbab A menuju Bab 19 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor inersia yang salah untuk geometri komponen mekanisme geser tanpa pelumas.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2.6 (William T. Thomson & Marie Dillon Dahleh, Theory of Vibration with Applications (5th ed., Prentice Hall, 1998)).</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Periode Gesekan Kering vs Peluruhan Viskos</h3></summary>
  <p><strong>Catatan:</strong> Fokus invariansi periode gesekan kering vs peluruhan viskos pada diagnosis jenis redaman grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menghitung parameter invariansi periode gesekan kering vs peluruhan viskos pada diagnosis jenis redaman grafik.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah membedakan selubung garis lurus coulomb dari kurva eksponensial pada kasus diagnosis jenis redaman grafik, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi diagnosis jenis redaman grafik: T_n tetap konstan dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan T_n tetap konstan untuk diagnosis jenis redaman grafik, isolasi variabel yang dicari, dan bandingkan hasilnya terhadap rentang wajar komponen mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diagnosis jenis redaman grafik (k = 2880 N/m, f_k = 14 N), peluruhan linear ΔX = 19,444 mm/siklus dan zona mati |x| ≤ 4,861 mm. Latihan: hitung siklus berhenti dari x_0 = 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji invariansi periode gesekan kering vs peluruhan viskos pada domain bebas 1-DOF; respons paksa harmonik dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 19 Subbab B menuju Bab 19 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kecepatan awal dengan frekuensi alami saat menyusun solusi diagnosis jenis redaman grafik.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1.3 (Daniel J. Inman, Engineering Vibration (4th ed., Pearson, 2014)).</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Modus Kedua (MDOF) dan Perambatan Galat</h3></summary>
  <p><strong>Catatan:</strong> Fokus deteksi modus kedua (mdof) dan perambatan galat pada uji ketuk rangka motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bagian ini membekali pembaca kemampuan menurunkan relasi deteksi modus kedua (mdof) dan perambatan galat bagi model uji ketuk rangka motor.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah mengevaluasi apakah sistem nyata cukup diwakili satu frekuensi alami pada kasus uji ketuk rangka motor, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi uji ketuk rangka motor: Δω_n/ω_n ≈ 1/2(|Δk/k|+|Δm/m|) dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan relasi Δω_n/ω_n ≈ 1/2(|Δk/k|+|Δm/m|) pada uji ketuk rangka motor; pastikan seluruh besaran massa, panjang, dan waktu dikonversi ke satuan dasar sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji ketuk rangka motor (k = 3200 N/m, f_k = 16,5 N), peluruhan linear ΔX = 20,625 mm/siklus dan zona mati |x| ≤ 5,156 mm. Latihan: hitung siklus berhenti dari x_0 = 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada deteksi modus kedua (mdof) dan perambatan galat sistem linear; analisis jenis redaman mendalam dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 19 Subbab C menuju Bab 19 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milimeter dengan meter saat menghitung konstanta atau simpangan pada uji ketuk rangka motor.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 1.6 (S. Graham Kelly, Mechanical Vibrations: Theory and Applications (Cengage Learning, 2012)).</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Lengkap dan Peta Transisi Seri Getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus alur kerja lengkap dan peta transisi seri getaran pada studi kasus meja getar 4 pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup memverifikasi nilai numerik alur kerja lengkap dan peta transisi seri getaran pada sistem studi kasus meja getar 4 pegas.</p>
  <h4>Poin bahasan</h4><p>Analisis menelaah merangkum alur pemodelan 1-dof dan rujukan buku lanjutan pada kasus studi kasus meja getar 4 pegas, termasuk syarat linearitas dan satuan SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi studi kasus meja getar 4 pegas: jembatan ke Buku 27, 28, 32 dalam satuan SI (m, kg, s, N, rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan jembatan ke Buku 27, 28, 32; periksa kelurusan elastis serta tanda koordinat studi kasus meja getar 4 pegas lalu hitung nilai akhir dengan ketelitian tiga angka bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus meja getar 4 pegas (k = 3520 N/m, f_k = 19 N), peluruhan linear ΔX = 21,591 mm/siklus dan zona mati |x| ≤ 5,398 mm. Latihan: hitung siklus berhenti dari x_0 = 28 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada alur kerja lengkap dan peta transisi seri getaran model diskret tunggal; getaran elemen kontinu diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 19 Subbab D menuju Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah koordinat acuan atau keliru menetapkan titik setimbang statik studi kasus meja getar 4 pegas.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 (ISO 2041:2018, Mechanical vibration, shock and condition monitoring - Vocabulary).</p>
  </details>
</details>
