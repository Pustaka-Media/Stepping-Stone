<h1>Pencocokan Model dan Kriteria Galat</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 01. Fondasi dan Kerangka Pemodelan | <strong>Berkas:</strong> Blueprint Buku 06.md</p>

<p><strong>Batas Cakupan:</strong> Buku 06 membahas kriteria galat (L_1 absolut minimum, L_2 kuadrat terkecil, L_∞ minimax Chebyshev, galat relatif, dan R^2 deskriptif), pencocokan linear sederhana dan umum, polinomial ortogonal dan Chebyshev, stabilitas numerik (Normal Equations vs QR dan SVD), kuadrat terkecil berbobot, transformasi linearisasi, kuadrat terkecil non-linear (Gauss-Newton dan Levenberg-Marquardt), regularisasi dasar, pencocokan trigonometri dan smoothing splines, serta diagnostik residu dan validasi silang. Eksperimen dan interpolasi titik eksak menjadi milik Buku 05, validasi empiris dan iterasi perbaikan menyeluruh menjadi milik Buku 07, sedangkan inferensi statistik formal (uji hipotesis, selang kepercayaan, ANOVA) menjadi milik cabang Statistika Buku 19-23.</p>

<details>
<summary><h2>Bab 1: Paradigma Pencocokan Model terhadap Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas antara pencocokan model, interpolasi titik, dan inferensi regresi statistik, serta memperkenalkan struktur residu sebagai fondasi seluruh kriteria galat.</p>
  <details>
  <summary><h3>A. Perbedaan pencocokan model, interpolasi, dan inferensi regresi</h3></summary>
  <p><strong>Catatan:</strong> Memosisikan Buku 06 secara tegas di antara Buku 05 dan cabang Statistika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan melewati semua titik (interpolasi), meminimalkan galat agregat (pencocokan model), dan menguji hipotesis populasi (inferensi regresi).</p>
  <h4>Poin bahasan</h4><p>Sifat data eksperimen berderau; risiko interpolasi derajat tinggi; ruang fungsi kandidat; tujuan deskriptif-prediktif deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan data {(x_i, y_i)} untuk i = 1, ..., n; fungsi model f(x; θ); parameter θ ∈ R^p dengan p lebih kecil daripada n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tingkat derau data. 2. Bila titik eksak bebas derau, gunakan interpolasi (Buku 05). 3. Bila data berderau dan n lebih besar dari p, gunakan pencocokan model. Rujukan: Giordano, Fox, &amp; Horton (2014) Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima pengukuran debit sungai (x, y) = {(1, 2,1), (2, 3,9), (3, 6,2), (4, 7,8), (5, 10,1)} dicocokkan dengan garis y = 0,05 + 1,99x alih-alih polinomial derajat 4. Latihan: klasifikasikan 3 kasus data laboratorium ke interpolasi atau pencocokan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji-t, nilai-p, atau selang kepercayaan koefisien regresi yang menjadi cakupan cabang Statistika Buku 19-23.</p>
  <h4>Keterkaitan</h4><p>Menerima data eksperimen dari Buku 05 dan menyiapkan kerangka pencocokan bagi Bab 2-17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva yang melewati seluruh titik data berderau selalu lebih akurat daripada garis pencocokan sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Konsep residu dan vektor galat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan selisih terukur antara data pengamatan dan nilai prediksi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun vektor residu r = y - ŷ dan menafsirkan tanda positif/negatif di tiap titik.</p>
  <h4>Poin bahasan</h4><p>Residu titik r_i; prediksi model ŷ_i = f(x_i; θ); penjumlahan bertanda vs besaran mutlak; mengapa rata-rata residu nol belum menjamin model bagus.</p>
  <h4>Definisi &amp; notasi</h4><p>r_i = y_i - f(x_i; θ); vektor residu r = [r_1, r_2, ..., r_n]^T ∈ R^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai model ŷ_i pada setiap x_i, kurangkan dari y_i, lalu periksa distribusi tanda r_i. Rujukan: Heath (2018) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk garis y = 2x pada data {(1, 2,1), (2, 3,9), (3, 6,2), (4, 7,8), (5, 10,1)}: vektor residu r = [0,1, -0,1, 0,2, -0,2, 0,1]^T. Latihan: hitung vektor residu untuk model y = 1,9x + 0,2.</p>
  <h4>Batas Cakupan</h4><p>Residu di sini bersifat deterministik; distribusi probabilitas galat acak tidak diasumsikan wajib Gaussian.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi semua norma galat pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecocokan model hanya dari jumlah residu ∑ r_i yang dapat saling meniadakan antara positif dan negatif.</p>
  </details>
  <details>
  <summary><h3>C. Sistem persamaan berlebih (overdetermined)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pencocokan model hampir selalu tidak memiliki solusi eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali sistem Xθ ≈ y dengan jumlah persamaan n lebih besar dari parameter p.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan solusi eksak saat y di luar ruang kolom X; makna proyeksi/hampiran; derajat bebas pencocokan n - p.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks desain X ∈ R^{n×p} dengan n lebih besar dari p; ruang kolom Col(X); residu r = y - Xθ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah terdapat θ yang membuat r = 0. Jika tidak, tetapkan kriteria optimasi Φ(r) yang akan diminimumkan. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga titik (0, 1), (1, 2), (2, 4) tidak kolinear sehingga sistem 3×2 untuk garis a + bx tidak memiliki solusi eksak. Latihan: buktikan bahwa ketiga titik tidak memenuhi satu garis lurus.</p>
  <h4>Batas Cakupan</h4><p>Kasus n lebih kecil dari p (underdetermined) dibahas sepintas pada regularisasi Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar linear ke perumusan matriks Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan sistem berlebih secara naif menggunakan invers biasa X^{-1} padahal X tidak persegi.</p>
  </details>
  <details>
  <summary><h3>D. Keluarga model kandidat dan kompleksitas parameter</h3></summary>
  <p><strong>Catatan:</strong> Memandu pemilihan kelas fungsi f(x; θ) berdasarkan perilaku fisik dan pola sebaran data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kandidat model (linear, polinomial rendah, eksponensial, pangkat) yang masuk akal secara domain.</p>
  <h4>Poin bahasan</h4><p>Prinsip parsimoni (Ockham); interpretabilitas parameter; bahaya parameter berlebih saat n kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parameter p; rasio observasi per parameter n/p; model linear dalam parameter vs non-linear dalam parameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot sebaran data terlebih dahulu, tinjau hukum fisik dasar, lalu daftarkan 2-3 kandidat model berjenjang untuk dibandingkan. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Data pendinginan kopi cenderung meluruh eksponensial menuju suhu ruang, sehingga f(t) = T_s + a·e^{-bt} lebih masuk akal daripada polinomial kubik. Latihan: usulkan dua kandidat model untuk data hambatan udara terhadap kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan model yang didasari uji signifikansi statistik formal berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi pencocokan polinomial Bab 7 dan transformasi non-linear Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan derajat polinomial hingga kurva tampak sangat rapat di data latih.</p>
  </details>
  <details>
  <summary><h3>E. Galat pengukuran versus galat spesifikasi model</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua sumber utama penyimpangan antara kurva hampiran dan pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi apakah residu besar berasal dari derau instrumen atau bentuk fungsi yang salah.</p>
  <h4>Poin bahasan</h4><p>Derau acak alat ukur; bias spesifikasi sistematis (misal memasang garis pada kurva kuadratik); pola lengkung pada plot residu.</p>
  <h4>Definisi &amp; notasi</h4><p>y_i = g(x_i) + ε_i; galat total r_i = [g(x_i) - f(x_i; θ)] + ε_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan besar simpangan baku residu dengan ketelitian alat ukur; jika jauh lebih besar dan berpola lengkung, curigai salah spesifikasi. Rujukan: Heath (2018) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor timbangan berketelitian ±0,05 kg dipakai mengukur gaya pegas non-linear, tetapi residu garis lurus mencapai ±0,8 kg dengan pola U. Ini menandakan galat spesifikasi. Latihan: diagnosis dua pola residu hipotetis.</p>
  <h4>Batas Cakupan</h4><p>Analisis daya uji *lack-of-fit* ANOVA formal tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan diagnostik residu Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan alat ukur atas pola residu melengkung yang jelas berasal dari model terlalu kaku.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip optimasi dalam pencocokan model</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pencocokan model sebagai masalah minimisasi fungsi objektif terhadap parameter θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan masalah pencocokan dalam bentuk min_θ Φ(y - f(x; θ)).</p>
  <h4>Poin bahasan</h4><p>Fungsi biaya/kerugian Φ(r); sifat konveksitas pada norma vektor; keberadaan dan ketunggalan solusi optimum.</p>
  <h4>Definisi &amp; notasi</h4><p>θ* = arg min_{θ ∈ R^p} Φ(r(θ)); nilai optimum Φ* = Φ(r(θ*)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan keluarga model, pilih norma galat Φ yang sesuai risiko masalah, lalu selesaikan syarat optimum (analitik atau numerik). Rujukan: Burden, Faires, &amp; Burden (2016) §8.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah pilihan Φ dari L_2 ke L_1 pada data dengan satu pencilan ekstrem menghasilkan parameter optimal θ* yang berbeda nyata. Latihan: rumuskan masalah minimisasi untuk tiga kriteria galat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi konveks umum berskala besar berada di rumpun Optimasi.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung menuju Bab 2 (norma vektor) hingga Bab 5 (kuadrat terkecil).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya ada satu definisi 'garis terbaik' di dalam matematika terapan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kriteria Galat Dasar dan Norma Vektor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran kuantitatif penyimpangan residu menggunakan norma L_1, L_2, L_∞, galat relatif, dan koefisien determinasi deskriptif.</p>
  <details>
  <summary><h3>A. Norma L_1 dan Galat Absolut Rata-rata (MAE)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur rata-rata besar kesalahan pada satuan asli data tanpa pembobotan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ||r||_1 dan MAE dengan tepat serta menafsirkan maknanya secara fisik.</p>
  <h4>Poin bahasan</h4><p>Definisi norma Manhattan pada vektor residu; interpretasi linier terhadap kesalahan; ketiadaan penalti kuadratik bagi galat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>||r||_1 = ∑_{i=1}^n |r_i|; MAE = (1/n) ∑_{i=1}^n |r_i|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai mutlak setiap residu, jumlahkan seluruhnya, lalu bagi dengan n. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data {(1, 2,1), (2, 3,9), (3, 6,2), (4, 7,8), (5, 10,1)} dengan garis OLS y = 0,05 + 1,99x: MAE = 0,1360 satuan y. Latihan: hitung MAE jika nilai y ke-5 diubah menjadi 12,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak terdiferensialkan di titik r_i = 0 sehingga penyelesaian eksak tidak memakai persamaan normal kalkulus biasa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 3 (kriteria galat absolut minimum).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda mutlak sehingga residu positif dan negatif saling menghapus.</p>
  </details>
  <details>
  <summary><h3>B. Norma L_2, SSE, MSE, dan RMSE</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ukuran galat standar yang mulus, terdiferensialkan, dan sensitif terhadap deviasi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SSE, MSE, dan RMSE serta memulihkan satuan asli lewat akar kuadrat.</p>
  <h4>Poin bahasan</h4><p>Penalti kuadratik terhadap galat besar; hubungan ||r||_2^2 = SSE; interpretasi RMSE dalam satuan y yang sama dengan MAE.</p>
  <h4>Definisi &amp; notasi</h4><p>SSE = ∑ r_i^2; MSE = SSE / n; RMSE = sqrt(MSE); ||r||_2 = sqrt(SSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan tiap residu, jumlahkan untuk SSE, bagi n untuk MSE, lalu akarkan untuk RMSE. Rujukan: Burden, Faires, &amp; Burden (2016) §8.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Contoh 2A: SSE = 0,1070, MSE = 0,0214, dan RMSE = sqrt(0,0214) = 0,1463. Perhatikan RMSE (0,1463) sedikit lebih besar dari MAE (0,1360). Latihan: verifikasi selalu RMSE lebih besar atau sama dengan MAE.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan pembagi n - p untuk estimator ragam tak bias masuk dalam ranah Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi fungsi objektif utama pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan MSE (satuan kuadrat) secara langsung dengan MAE (satuan asli) tanpa mengakarkan MSE.</p>
  </details>
  <details>
  <summary><h3>C. Norma L_∞ dan Galat Maksimum Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kesalahan paling buruk yang terjadi di seluruh titik data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ||r||_∞ dan menentukan kapan kriteria ini lebih relevan daripada rata-rata.</p>
  <h4>Poin bahasan</h4><p>Fokus pada batas toleransi rekayasa; kepekaan tinggi terhadap satu titik ekstrem; hubungan dengan norma maksimum vektor.</p>
  <h4>Definisi &amp; notasi</h4><p>||r||_∞ = max_{1 ≤ i ≤ n} |r_i|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai mutlak seluruh residu, lalu pilih nilai terbesar tunggal sebagai galat Chebyshev. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Contoh 2A dengan y = 0,05 + 1,99x: residu terbesar terjadi di x = 4 dengan |r_4| = |7,8 - 8,01| = 0,2100 sehingga ||r||_∞ = 0,2100. Latihan: tentukan batas toleransi alat bila kriteria gagal adalah ||r||_∞ melebihi 0,20.</p>
  <h4>Batas Cakupan</h4><p>Bisa sangat terganggu oleh satu pencilan akibat kesalahan catat.</p>
  <h4>Keterkaitan</h4><p>Mendasari Bab 4 (kriteria minimax Chebyshev) dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan galat rata-rata untuk masalah keselamatan struktural yang seharusnya dibatasi galat maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Galat relatif dan MAPE pada data lintas skala</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metrik bebas satuan untuk data yang rentang nilainya mencakup beberapa orde besaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif titik dan MAPE serta mengenali kegagalannya saat y_i mendekati nol.</p>
  <h4>Poin bahasan</h4><p>Definisi galat relatif |r_i / y_i|; sifat asimetri MAPE terhadap underprediction vs overprediction; alternatif SMAPE.</p>
  <h4>Definisi &amp; notasi</h4><p>e_{rel,i} = |y_i - ŷ_i| / |y_i|; MAPE = (100%/n) ∑ |r_i / y_i| (dengan y_i ≠ 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua |y_i| jauh dari nol sebelum membagi setiap residu dengan nilai aktualnya. Rujukan: Heath (2018) §1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Prediksi meleset 1 unit terasa kecil saat y = 100 (1%) tetapi sangat besar saat y = 2 (50%). Latihan: hitung MAPE dan RMSE untuk dua model debit sungai pada musim kemarau dan hujan.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk data yang memuat angka nol atau nilai sangat dekat nol.</p>
  <h4>Keterkaitan</h4><p>Berguna saat membandingkan model pada Bab 11 (transformasi log).</p>
  <h4>Kesalahan umum</h4><p>Menghitung MAPE secara membuta ketika terdapat pengamatan aktual y_i = 0 sehingga terjadi pembagian nol.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien determinasi R^2 sebagai metrik deskriptif</h3></summary>
  <p><strong>Catatan:</strong> Menilai proporsi keragaman data terhadap rata-rata yang berhasil dijelaskan oleh model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R^2 = 1 - SSE/SST dan mengenali jebakan R^2 tinggi pada data non-linear.</p>
  <h4>Poin bahasan</h4><p>Total sum of squares SST; hubungan SSE ≤ SST pada OLS berintersep; mengapa R^2 dapat bernilai negatif pada model tanpa intersep atau luar-sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>SST = ∑ (y_i - ȳ)^2; R^2 = 1 - SSE / SST.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata ȳ, tentukan SST, lalu bandingkan rasio SSE/SST. Selalu pasangkan R^2 dengan RMSE dan plot residu. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Contoh 2A: SSE = 0,1070, SST = 39,7080, sehingga R^2 = 1 - 0,1070/39,7080 = 0,9973. Latihan: tunjukkan satu contoh di mana model buruk tetap memiliki R^2 di atas 0,90 karena tren waktu.</p>
  <h4>Batas Cakupan</h4><p>Pengujian signifikansi F untuk R^2 dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Pelengkap evaluasi residu pada Bab 16 dan validasi silang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan R^2 sebagai satu-satunya ukuran kelayakan model tanpa memeriksa bias atau satuan galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kriteria Galat Absolut Minimum (L_1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pencocokan robust berbasis minimisasi jumlah nilai mutlak residu, terutama ketika data mengandung pencilan kuat.</p>
  <details>
  <summary><h3>A. Sifat ketahanan (robustness) norma L_1 terhadap pencilan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa penalti linier mencegah satu data ekstrem menarik kurva secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan gradien penalti fungsi |r| versus r^2 pada residu besar.</p>
  <h4>Poin bahasan</h4><p>Turunan tetap ±1 pada |r| vs turunan linear 2r pada r^2; titik pecah (*breakdown*) konstanta L_1 sebesar 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_1(r) = ∑ |r_i|; subgradien sign(r_i) ∈ {-1, +1} untuk r_i ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan solusi saat satu titik digeser jauh menjauhi klaster utama. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Data {10, 11, 12, 13, 54}: rata-rata (solusi L_2) melonjak ke 20,0, sedangkan median (solusi L_1) tetap kokoh di 12,0 (SAE = 46,0). Latihan: geser 54 menjadi 500 dan hitung ulang keduanya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku geometris dan optimasi L_1, bukan uji nonparametrik statistik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman norma L_1 dari Bab 2A sebelum masuk ke garis L_1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pencilan otomatis tanpa menyelidiki apakah angka ekstrem itu memang fenomena nyata.</p>
  </details>
  <details>
  <summary><h3>B. Median sebagai pencocokan model konstanta L_1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara elementer bahwa nilai tengah meminimumkan jumlah simpangan mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung konstanta optimal c* = median(y).</p>
  <h4>Poin bahasan</h4><p>Pengurutan data y_(1) ≤ ... ≤ y_(n); keseimbangan cacah titik di atas dan di bawah c*; kasus n genap (seluruh interval median optimal).</p>
  <h4>Definisi &amp; notasi</h4><p>c* = arg min_c ∑_{i=1}^n |y_i - c| = median(y_1, ..., y_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan data, periksa apakah n ganjil atau genap. Untuk n genap, setiap nilai di antara dua titik tengah menghasilkan nilai SAE sama minimum. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {10, 11, 12, 13, 54}: di c = 12, ∑|y_i - 12| = 2+1+0+1+42 = 46,0; di c = 13, nilainya 47,0. Latihan: cari seluruh himpunan c* optimal untuk {4, 6, 9, 15}.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk model konstan f(x) = c tanpa variabel penjelas.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi dasar ketidaktunggalan pada pencocokan garis L_1.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi L_1 selalu tunggal saat jumlah data n genap.</p>
  </details>
  <details>
  <summary><h3>C. Pencocokan garis lurus dengan kriteria L_1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip deviasi absolut minimum pada model linear dua parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali sifat interpolasi dua titik pada garis L_1 optimal.</p>
  <h4>Poin bahasan</h4><p>Sifat ekstremal: selalu terdapat garis L_1 optimal yang melewati tepat dua titik data; perbandingan kemiringan dengan garis L_2 saat ada pencilan vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>min_{a,b} ∑_{i=1}^n |y_i - (a + bx_i)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n kecil, uji seluruh pasangan titik (x_i, y_i) dan (x_j, y_j) sebagai kandidat garis, lalu pilih pasangan dengan SAE terkecil. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat titik (1,2), (2,4), (3,6), (4,12): garis lewat (1,2)-(3,6) yaitu y = 2x memberi SAE = 0+0+0+4 = 4, lebih kecil dari garis OLS yang tertarik ke titik (4,12). Latihan: uji semua 6 pasangan titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk n besar, enumerasi pasangan O(n^2) tidak efisien sehingga dipakai program linear.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke formulasi LP pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menurunkan persamaan normal dari ∑|y_i - a - bx_i| menggunakan kalkulus biasa.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaktunggalan dan sensitivitas struktur L_1</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji situasi ketika permukaan biaya piecewise-linear membentuk dataran optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan dua garis berbeda menghasilkan SAE optimal yang identik.</p>
  <h4>Poin bahasan</h4><p>Permukaan biaya polihedral; sisi datar pada fungsi objektif; pelaporan himpunan solusi alternatif saat terjadi tie.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan θ* = {θ : Φ_1(θ) = Φ_1*}; kombinasi konveks antar titik sudut optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah lebih dari satu pasangan titik memberi nilai Φ_1 minimum sama persis. Rujukan: Heath (2018) §3.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat titik membentuk persegi panjang (0,0), (0,2), (2,0), (2,2): garis y = 1 dan garis y = 0,5x + 0,5 sama-sama memberi SAE = 4. Latihan: cek apakah y = 0 juga memberi SAE = 4.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan geometri politop lanjutan berada di cabang Program Linear.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keterbatasan kriteria L_1 sebelum membandingkan dengan Chebyshev.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solver komputer selalu mengembalikan satu-satunya garis L_1 yang benar secara mutlak.</p>
  </details>
  <details>
  <summary><h3>E. Formulasi pencocokan L_1 sebagai program linear</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan nilai mutlak menggunakan variabel kendala bantu agar dapat diselesaikan solver LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun fungsi tujuan dan 2n kendala ketidaksamaan untuk regresi L_1.</p>
  <h4>Poin bahasan</h4><p>Variabel slack/deviasi u_i ≥ 0; pemecahan |r_i| ≤ u_i menjadi dua pertidaksamaan linear; integrasi dengan pustaka SciPy linprog.</p>
  <h4>Definisi &amp; notasi</h4><p>min ∑ u_i dengan kendala y_i - x_i^T θ ≤ u_i dan -(y_i - x_i^T θ) ≤ u_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk matriks kendala berukuran 2n × (p+n), lalu jalankan solver simpleks atau titik-interior. Rujukan: Heath (2018) §3.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5 dan garis y = a + bx (p = 2), terdapat 7 variabel keputusan (a, b, u_1..u_5) dan 10 kendala linear. Latihan: tulis dua baris kendala untuk titik data (3, 7).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma simpleks dan dualitas dibahas penuh pada rumpun Program Linear.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pencocokan L_1 menuju regularisasi Lasso Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai mutlak langsung ke dalam fungsi solver linear tanpa transformasi variabel bantu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kriteria Minimax Chebyshev (L_∞)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencocokan model yang meminimalkan kesalahan absolut maksimum agar tidak ada satu pun pengamatan yang meleset melampaui batas toleransi.</p>
  <details>
  <summary><h3>A. Tujuan meminimalkan galat terburuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks aplikasi ketika kegagalan terbesar menentukan kelayakan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan masalah minimax min_θ max_i |y_i - f(x_i; θ)|.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian pada kalibrasi alat ukur berbatas toleransi, tabel fungsi numerik, dan kendali mutu manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_∞(θ) = max_{1 ≤ i ≤ n} |y_i - f(x_i; θ)|; target E* = min_θ Φ_∞(θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi batas deviasi terbesar yang masih diizinkan, lalu periksa apakah model kandidat mampu menekan E* di bawah batas tersebut. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem sensor suhu dengan spesifikasi akurasi ±0,5°C, model dengan RMSE 0,2°C tetapi galat maksimum 0,9°C tetap gagal memenuhi standar. Latihan: berikan dua contoh nyata lain yang wajib memakai kriteria Chebyshev.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan algoritma Remez penuh untuk fungsi kontinu dibahas singkat di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan norma L_∞ dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerentanan tinggi kriteria minimax terhadap salah ketik tunggal pada data mentah.</p>
  </details>
  <details>
  <summary><h3>B. Rentang tengah (midrange) sebagai konstanta Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi analitik paling sederhana untuk model konstan L_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung c* = (y_min + y_max)/2 dan galat terburuknya.</p>
  <h4>Poin bahasan</h4><p>Pengabaian seluruh titik interior; nilai galat minimum E* = (y_max - y_min)/2; perbandingan ekstrem dengan rata-rata dan median.</p>
  <h4>Definisi &amp; notasi</h4><p>c* = (min y_i + max y_i) / 2; E* = (max y_i - min y_i) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil hanya nilai terkecil dan terbesar dari data, hitung rata-rata keduanya. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {10, 11, 12, 13, 54}: midrange c* = (10 + 54)/2 = 32,0 dengan galat maksimum E* = 22,0 (bandingkan: median 12,0 memberi galat maksimum 42,0). Latihan: hitung midrange bila nilai 54 dikoreksi menjadi 14.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pencocokan konstanta f(x) = c.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap Bab 3B (median).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai midrange mewakili pusat kerapatan data yang berdistribusi miring.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip ekuiosilasi Chebyshev pada hampiran linear</h3></summary>
  <p><strong>Catatan:</strong> Memahami ciri khas solusi minimax melalui tiga titik dengan galat sama besar dan tanda bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola tanda (+, -, +) atau (-, +, -) dengan amplitudo E* pada garis Chebyshev.</p>
  <h4>Poin bahasan</h4><p>Teorema alternasi (Chebyshev equioscillation); untuk polinomial derajat k, minimal terdapat k + 2 titik ekstrem bertanda selang-seling.</p>
  <h4>Definisi &amp; notasi</h4><p>r(x_j) = (-1)^j · s · E* untuk j = 0, 1, ..., p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada garis lurus (p = 2), cari tiga titik paling ekstrem yang memiliki simpangan |r| sama besar dengan tanda bergantian. Rujukan: Burden, Faires, &amp; Burden (2016) §8.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memodelkan f(x) = x^2 pada [0, 1] dengan garis m·x + c: kemiringan optimal m = 1, galat di x = 0, 0,5, 1 bertanda (+0,125, -0,125, +0,125), sehingga garis Chebyshev adalah y = x - 0,125. Latihan: cek galat pada x = 0, 0,5, dan 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti umum teorema alternasi untuk ruang Chebyshev kontinu tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke polinomial Chebyshev Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi Chebyshev selalu hanya ditentukan oleh dua titik ujung domain.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan geometris L_1, L_2, dan L_∞</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan perbedaan bentuk garis dan posisi pusat pada ketiga kriteria galat utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kriteria yang tepat sesuai distribusi derau dan fungsi risiko.</p>
  <h4>Poin bahasan</h4><p>Kontur bola satuan (belah ketupat L_1, lingkaran L_2, persegi L_∞); tabel komparatif ketahanan pencilan, diferensiabilitas, dan efisiensi komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma-p umum ||r||_p = (∑ |r_i|^p)^{1/p} sebagai jembatan kontinu dari p = 1 ke p = ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan profil masalah: pencilan kuat → L_1; derau simetris kecil → L_2; batas toleransi ketat bebas pencilan → L_∞. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x) = x^2 pada [0, 1]: garis L_∞ adalah y = x - 0,125 (galat maks 0,1250), sedangkan garis L_2 adalah y = x - 1/6 = x - 0,1667 (galat maks 0,1667 di ujung). Latihan: bandingkan SSE kedua garis tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup norma pecahan non-konveks dengan p kurang dari 1.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2, 3, 4 sebelum berfokus pada kuadrat terkecil di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai istilah 'model paling akurat' tanpa menyebut kriteria galat yang menjadi acuan.</p>
  </details>
  <details>
  <summary><h3>E. Formulasi minimax diskrit sebagai program linear</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pencocokan Chebyshev diskrit berdimensi umum secara efisien dengan LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan min E dengan kendala -E ≤ y_i - x_i^T θ ≤ E.</p>
  <h4>Poin bahasan</h4><p>Variabel skalar tunggal E ≥ 0; 2n pertidaksamaan linear; fleksibilitas menambahkan kendala fisik pada parameter θ.</p>
  <h4>Definisi &amp; notasi</h4><p>min_{θ, E} E dengan syarat -E ≤ y_i - x_i^T θ ≤ E untuk setiap i = 1, ..., n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks pertidaksamaan berukuran 2n × (p+1), jalankan solver LP, dan verifikasi bahwa max_i |r_i| sama dengan nilai E*. Rujukan: Heath (2018) §3.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 5 titik data dengan model garis (p = 2), model LP minimax memiliki hanya 3 variabel (a, b, E) dan 10 kendala linear. Latihan: tuliskan pertidaksamaan untuk titik (2, 5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi semi-tak-hingga pada domain kontinu.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan formulasi LP L_1 di Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada salah satu pasangan kendala sehingga nilai E hanya membatasi galat positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Kuadrat Terkecil Linear Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan rumus analitik garis kuadrat terkecil y = a + bx beserta tafsir geometris dan verifikasi perhitungannya.</p>
  <details>
  <summary><h3>A. Fungsi objektif SSE(a, b) dan syarat stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dua persamaan normal dari minimisasi jumlah kuadrat residu menggunakan kalkulus multivariabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung turunan parsial ∂S/∂a = 0 dan ∂S/∂b = 0 dan menyederhanakannya.</p>
  <h4>Poin bahasan</h4><p>Bentuk kuadratik konveks S(a, b); bukti bahwa titik stasioner tunggal adalah minimum global lewat matriks Hessian.</p>
  <h4>Definisi &amp; notasi</h4><p>S(a, b) = ∑_{i=1}^n (y_i - a - b·x_i)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan S terhadap a dan b, samakan dengan nol, bagi dengan -2, dan kelompokkan suku-suku ∑x_i, ∑y_i, ∑x_i^2, ∑x_iy_i. Rujukan: Burden, Faires, &amp; Burden (2016) §8.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {(1, 2,1), (2, 3,9), (3, 6,2), (4, 7,8), (5, 10,1)}: n = 5, ∑x = 15, ∑y = 30,1, ∑x^2 = 55, ∑xy = 110,2. Latihan: buktikan determinan Hessian bernilai positif bila tidak semua x_i sama.</p>
  <h4>Batas Cakupan</h4><p>Asumsi hanya pada dua parameter linear (intersep dan kemiringan).</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus khusus p = 2 dari perumusan matriks Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S(a, b) dapat memiliki titik maksimum lokal atau titik pelana.</p>
  </details>
  <details>
  <summary><h3>B. Sistem persamaan normal 2×2 dan rumus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus eksplisit kemiringan b dan intersep a dalam bentuk terpusat maupun penjumlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung a dan b secara manual dengan akurat dari tabel data kecil.</p>
  <h4>Poin bahasan</h4><p>Rumus kovarians-varians sampel terpusat; fakta bahwa garis OLS selalu melalui titik pusat massa (x̄, ȳ); pencegahan galat pembulatan *catastrophic cancellation*.</p>
  <h4>Definisi &amp; notasi</h4><p>b = ∑(x_i - x̄)(y_i - ȳ) / ∑(x_i - x̄)^2; a = ȳ - b·x̄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata x̄ dan ȳ dahulu untuk menjaga stabilitas numerik, lalu hitung b dan terakhir a. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan data 5A: x̄ = 3, ȳ = 6,02, ∑(x_i - x̄)^2 = 10, ∑(x_i - x̄)(y_i - ȳ) = 19,9. Maka b = 1,99 dan a = 6,02 - 1,99(3) = 0,05. Latihan: verifikasi bahwa 0,05 + 1,99(3) = 6,02.</p>
  <h4>Batas Cakupan</h4><p>Jika seluruh nilai x_i identik (∑(x_i - x̄)^2 = 0), kemiringan b tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan parameter untuk perhitungan metrik Bab 2 dan diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka antara (misal ȳ) terlalu dini sehingga nilai a bergeser signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Sifat residu garis kuadrat terkecil berintersep</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tiga identitas aljabar residu yang selalu berlaku pada solusi OLS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai sifat ∑r_i = 0 dan ∑x_i r_i = 0 sebagai alat audit cepat hasil hitungan.</p>
  <h4>Poin bahasan</h4><p>Residu berjumlah nol; ortogonalitas residu terhadap prediktor x; ortogonalitas residu terhadap nilai prediksi ŷ.</p>
  <h4>Definisi &amp; notasi</h4><p>∑_{i=1}^n r_i = 0; ∑_{i=1}^n x_i r_i = 0; ∑_{i=1}^n ŷ_i r_i = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menghitung ŷ dan r, periksa jumlah r_i dan jumlah x_i·r_i. Nilai non-nol besar menandakan kesalahan aritmetika atau model tanpa intersep. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Contoh 5B: r = [0,06, -0,13, 0,18, -0,21, 0,10]^T. Cek: ∑r_i = 0,00 dan ∑x_i r_i = 0,06 - 0,26 + 0,54 - 0,84 + 0,50 = 0,00! Latihan: uji identitas ∑ŷ_i r_i = 0 pada vektor tersebut.</p>
  <h4>Batas Cakupan</h4><p>Sifat ∑r_i = 0 tidak wajib berlaku pada model yang dipaksa melewati titik asal (a = 0).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi ruang ortogonal untuk Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hasil regresi tanpa intersep menggunakan syarat ∑r_i = 0.</p>
  </details>
  <details>
  <summary><h3>D. Model proporsional melalui titik asal (y = bx)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus fisik saat x = 0 secara teoritis mewajibkan y = 0 (misal hukum Hooke atau Ohm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus kemiringan khusus b = (∑x_i y_i) / (∑x_i^2) tanpa intersep.</p>
  <h4>Poin bahasan</h4><p>Beda rumus saat a dikunci ke nol; dampak terhadap SSE dan interpretasi R^2; kapan intersep kecil tetap perlu dipertahankan.</p>
  <h4>Definisi &amp; notasi</h4><p>b_0 = (∑ x_i y_i) / (∑ x_i^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model y = bx hanya jika ada justifikasi hukum fisik yang kuat dan plot data mendukung. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data 5A: ∑xy = 110,2 dan ∑x^2 = 55 sehingga b_0 = 2,0036 (bandingkan dengan b = 1,99 saat ada intersep). Latihan: bandingkan SSE antara model dengan dan tanpa intersep.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji hipotesis nol H_0: a = 0.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pencocokan berkendala Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus R^2 = 1 - SSE/SST tanpa catatan kehati-hatian pada model tanpa intersep.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan praktis dan verifikasi lintas alat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hitungan manual, spreadsheet, dan Python untuk memastikan akurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi koefisien garis menggunakan NumPy `polyfit` atau `lstsq`.</p>
  <h4>Poin bahasan</h4><p>Alur komputasi reproducible; perbandingan SSE/RMSE/MAE; penulisan ringkasan persamaan berdimensi satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>y = (0,05 ± ... ) + 1,99·x dalam satuan yang sesuai konteks pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung manual di lembar kerja, jalankan `np.polyfit(x, y, 1)` atau `np.linalg.lstsq`, lalu cek ketiga identitas residu. Rujukan: Heath (2018) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data 5A: `np.polyfit(x, y, 1)` mengembalikan `[1.99, 0.05]`, tepat sama dengan hitungan manual. Latihan: jalankan skrip pada 10 data hasil ukur pegas.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada verifikasi numerik pencocokan linear sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjadi template kerja komputasi bagi Bab 6-15.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka koefisien hingga 10 desimal padahal data asli hanya memiliki 2 angka penting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perumusan Matriks Kuadrat Terkecil Linear Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas garis sederhana ke model linear berganda maupun kombinasi fungsi basis sebarang memakai notasi aljabar linear.</p>
  <details>
  <summary><h3>A. Matriks desain X dan model linear dalam parameter</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa 'linear' dalam kuadrat terkecil berarti linear terhadap parameter θ, bukan terhadap variabel x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks desain X untuk model berganda, polinomial, maupun fungsi trigonometri/eksponensial berbasis tetap.</p>
  <h4>Poin bahasan</h4><p>Kolom pertama bernilai 1 untuk intersep; kolom basis φ_j(x); vektor respons y dan vektor parameter θ.</p>
  <h4>Definisi &amp; notasi</h4><p>y ≈ Xθ dengan X_{ij} = φ_j(x_i), X ∈ R^{n×p}, θ ∈ R^p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap parameter yang muncul secara linear sebagai pengali fungsi basis, lalu isi tiap kolom X sesuai fungsi basisnya. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Model y = c_0 + c_1 x + c_2 sin(x) tetap merupakan model linear dalam parameter dengan tiga kolom [1, x, sin(x)]. Latihan: susun matriks desain 4×3 untuk model y = a + b/x + c·ln(x).</p>
  <h4>Batas Cakupan</h4><p>Model yang parameternya muncul di dalam eksponen seperti a·e^{bx} dibahas pada Bab 11 dan 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa universal untuk seluruh Bab 7-15.</p>
  <h4>Kesalahan umum</h4><p>Mengira model polinomial kuadratik tidak dapat diselesaikan oleh kuadrat terkecil linear.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan persamaan normal X^T X θ = X^T y</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat optimum matriks menggunakan kalkulus vektor maupun ortogonalitas ruang kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menjelaskan makna geometris proyeksi ortogonal.</p>
  <h4>Poin bahasan</h4><p>Gradien ∇_θ ||y - Xθ||_2^2 = 2 X^T (Xθ - y) = 0; fakta residu r tegak lurus terhadap seluruh kolom X.</p>
  <h4>Definisi &amp; notasi</h4><p>X^T X θ̂ = X^T y; r = y - Xθ̂ ∈ Col(X)^⊥.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk matriks Gram G = X^T X (simetris p×p) dan vektor kanan h = X^T y, lalu selesaikan sistem linear. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = [1, 2, 3, 4, 5], y = [2,1, 3,9, 6,2, 7,8, 10,1]: X^T X = [[5, 15], [15, 55]], X^T y = [30,1, 110,2], memberi θ̂ = [0,05, 1,99]^T. Latihan: hitung matriks Gram untuk model kuadratik pada data yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan menghitung invers eksplisit (X^T X)^{-1} untuk ukuran besar demi stabilitas numerik.</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan dengan dekomposisi QR dan SVD pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan persamaan normal dengan membalik (X^T X)^{-1} secara eksplisit saat bilangan kondisi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Matriks proyeksi (hat matrix) dan dekomposisi ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana prediksi ŷ merupakan bayangan tegak lurus y pada ruang kolom X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi sifat simetris dan idempoten matriks proyeksi P.</p>
  <h4>Poin bahasan</h4><p>Teorema Pythagoras untuk vektor data: ||y||_2^2 = ||ŷ||_2^2 + ||r||_2^2; makna entri diagonal h_{ii} sebagai ukuran pengaruh geometri (leverage).</p>
  <h4>Definisi &amp; notasi</h4><p>P = X(X^T X)^{-1} X^T; P^T = P; P^2 = P; ŷ = Py; r = (I - P)y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P hanya untuk analisis teoretis atau n kecil. Periksa selalu jumlah diagonal tr(P) = p. Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk garis lurus pada 5 titik Contoh 6B, jumlah entri diagonal P tepat sama dengan p = 2, dengan titik ujung x = 1 dan x = 5 memiliki nilai diagonal terbesar. Latihan: hitung h_{11} dan h_{33} secara numerik.</p>
  <h4>Batas Cakupan</h4><p>Inferensi diagnostik leverage seperti jarak Cook secara probabilistik diserahkan ke Statistika.</p>
  <h4>Keterkaitan</h4><p>Dimanfaatkan langsung untuk mendeteksi titik pengungkit pada Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matriks P berukuran n×n perlu selalu disimpan di memori untuk memprediksi data baru.</p>
  </details>
  <details>
  <summary><h3>D. Syarat peringkat penuh kolom dan ketunggalan solusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi agar persamaan normal memiliki solusi unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kolom redundan (kolinearitas sempurna) yang membuat X^T X singular.</p>
  <h4>Poin bahasan</h4><p>Rank(X) = p menjamin X^T X definit positif; konsekuensi jika ada kolom duplikat atau kombinasi linear eksak; pengantar solusi norma minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Ker(X) = {0} ⇔ θ̂ = (X^T X)^{-1} X^T y tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa peringkat numerik matriks X (atau nilai singular terkecil) sebelum memercayai keluaran solver. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasukkan kolom suhu dalam °C sekaligus °F bersama kolom intersep membuat kolom ketiga kombinasi linear eksak dua kolom pertama sehingga rank kurang dari 3. Latihan: deteksi dependensi linear pada tiga fungsi basis trigonometri.</p>
  <h4>Batas Cakupan</h4><p>Penanganan hampir-kolinear (multikolinearitas) dikaji lebih dalam di Bab 9 dan Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama penggunaan SVD dan regularisasi Ridge.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan singular/ill-conditioned matrix dari perangkat lunak komputasi.</p>
  </details>
  <details>
  <summary><h3>E. Implementasi aljabar matriks dengan contoh multi-variabel</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan pencocokan model linear dengan dua peubah bebas x_1 dan x_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun X, memecahkan persamaan normal, dan mengevaluasi RMSE pada model bidang datar.</p>
  <h4>Poin bahasan</h4><p>Geometri bidang y = θ_0 + θ_1 x_1 + θ_2 x_2; interpretasi koefisien parsial pada satuan berbeda; audit residu.</p>
  <h4>Definisi &amp; notasi</h4><p>y ≈ θ_0 + θ_1 x_1 + θ_2 x_2; X ∈ R^{n×3}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kolom [1, x_1, x_2], hitung `np.linalg.lstsq(X, y, rcond=None)`, lalu cetak residu dan RMSE. Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima data simulasi konsumsi energi berdasarkan luas ruang dan jam operasi dapat dicocokkan ke bidang 3 parameter dengan menyisakan n - p = 2 derajat bebas. Latihan: susun dan jalankan kode Python untuk data 6 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian ANOVA parsial atau pemilihan variabel bertahap berbasis nilai-p.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi aljabar linear sebelum masuk ke polinomial (Bab 7) dan Chebyshev (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung besar koefisien θ_1 dan θ_2 padahal satuan x_1 dan x_2 berbeda jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pencocokan Polinomial Derajat Tinggi dan Basis Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji pencocokan polinomial derajat m lebih kecil dari n-1, risiko overfitting, serta keunggulan polinomial ortogonal dalam menjaga stabilitas numerik.</p>
  <details>
  <summary><h3>A. Matriks Vandermonde dan pencocokan polinomial derajat d</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan polinomial pencocokan derajat d dalam kerangka matriks desain kuadrat terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks Vandermonde V dan memahami mengapa bilangan kondisinya meledak saat d naik.</p>
  <h4>Poin bahasan</h4><p>Kolom [1, x, x^2, ..., x^d]; perbandingan derajat rendah vs tinggi; efek penskalaan domain ke [-1, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_d(x) = ∑_{j=0}^d c_j x^j; V_{ij} = x_i^j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan dan skalakan x ke [-1, 1] dengan t = 2(x - x_min)/(x_max - x_min) - 1 sebelum membangun V. Rujukan: Burden, Faires, &amp; Burden (2016) §8.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = [1,0, 1,1, 1,2, 1,3, 1,4] dan d = 3, bilangan kondisi V sudah mencapai 10.032,35 sedangkan V^T V meledak ke 100.648.000! Latihan: hitung ulang cond(V) setelah memetakan x ke [-1, 1].</p>
  <h4>Batas Cakupan</h4><p>Kasus d = n - 1 (interpolasi eksak) sudah dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke bahaya overfitting (7B) dan polinomial ortogonal (7C).</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan polinomial derajat 10 memakai nilai tahun kalender mentah seperti x = 2015..2025.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya overfitting dan osilasi di antara titik data</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa SSE data latih yang mendekati nol dapat menghasilkan prediksi antar-titik yang kacau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala overfitting melalui perbandingan galat dalam-sampel dan perilaku kurva.</p>
  <h4>Poin bahasan</h4><p>Sifat monoton tidak naik SSE ketika d ditambah; osilasi tajam di dekat tepi domain; risiko ekstrapolasi liar.</p>
  <h4>Definisi &amp; notasi</h4><p>SSE(d+1) ≤ SSE(d) selalu berlaku secara aljabar untuk model bersarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu plot kurva padat di antara titik pengamatan, bukan hanya menandai nilai di x_i. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Delapan titik data linier berderau sedikit akan menghasilkan garis mulus pada d = 1, tetapi melambung tinggi di tepi domain pada d = 7 walau SSE turun hampir nol. Latihan: bandingkan SSE dan nilai prediksi di titik tengah untuk d = 1, 2, 5.</p>
  <h4>Batas Cakupan</h4><p>Validasi silang sistematis untuk memilih d dibahas lengkap pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama regularisasi Bab 13 dan smoothing spline Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih derajat polinomial tertinggi semata-mata karena memiliki SSE atau R^2 terbaik di data latih.</p>
  </details>
  <details>
  <summary><h3>C. Polinomial ortogonal diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah ill-conditioning matriks Gram dengan mengganti basis pangkat x^j menjadi basis saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa matriks normal menjadi diagonal bila basis bersifat ortogonal pada titik data.</p>
  <h4>Poin bahasan</h4><p>Definisi hasil kali dalam diskrit; sifat ⟨φ_j, φ_k⟩ = 0 untuk j ≠ k; kebebasan koefisien saat derajat dinaikkan.</p>
  <h4>Definisi &amp; notasi</h4><p>c_k = ⟨y, φ_k⟩ / ⟨φ_k, φ_k⟩ dengan ⟨f, g⟩ = ∑_{i=1}^n w_i f(x_i) g(x_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun basis bertahap via Gram-Schmidt atau relasi rekurensi tiga suku, lalu hitung setiap koefisien c_k secara terpisah. Rujukan: Burden, Faires, &amp; Burden (2016) §8.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik simetris x = {-2, -1, 0, 1, 2}, basis φ_0 = 1, φ_1 = x, φ_2 = x^2 - 2 bersifat saling tegak lurus sehingga c_2 tidak memengaruhi c_0 maupun c_1. Latihan: verifikasi ∑ φ_0(x_i) φ_2(x_i) = 0.</p>
  <h4>Batas Cakupan</h4><p>Ortogonalitas penuh diskrit berbeda dari ortogonalitas integral kontinu.</p>
  <h4>Keterkaitan</h4><p>Diperluas secara kontinu menuju polinomial Legendre dan Chebyshev Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien polinomial pangkat biasa 1, x, x^2 tidak berubah ketika suku x^3 ditambahkan.</p>
  </details>
  <details>
  <summary><h3>D. Pencocokan polinomial Legendre pada domain kontinu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hampiran kuadrat terkecil kontinu berbasis integral pada interval [-1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hampiran linear/kuadratik Legendre terbaik untuk fungsi analitik kontinu.</p>
  <h4>Poin bahasan</h4><p>Bobot seragam w(x) = 1; sifat P_0 = 1, P_1 = x, P_2 = (3x^2 - 1)/2; minimisasi integral ∫_{-1}^1 (f(x) - Q(x))^2 dx.</p>
  <h4>Definisi &amp; notasi</h4><p>c_k = ((2k+1)/2) ∫_{-1}^1 f(x) P_k(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasikan interval [a, b] ke [-1, 1], hitung integral proyeksi, lalu kumpulkan kembali suku polinomial. Rujukan: Burden, Faires, &amp; Burden (2016) §8.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampiran kuadrat terkecil linear bagi f(x) = x^2 pada [0, 1] memberi g(x) = x - 1/6 (berbeda dari garis Chebyshev x - 1/8). Latihan: hitung hampiran linear Legendre untuk e^x pada [-1, 1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan konsep dan komputasi dasar derajat rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi hampiran Chebyshev Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus koefisien Legendre langsung pada interval [0, 10] tanpa pemetaan ke [-1, 1].</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan basis fungsi umum sesuai domain aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan polinomial, eksponensial tetap, fungsi langkah, dan suku periodik dalam satu kerangka linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pustaka fungsi basis yang mencerminkan mekanisme fisik masalah.</p>
  <h4>Poin bahasan</h4><p>Contoh basis Gaussian/RBF, spline B-dasar, serta kombinasi tren linear plus musiman; kendali jumlah basis terhadap n.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = ∑_{j=1}^p c_j φ_j(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan bentuk basis dari analisis dimensi/perilaku asimtotik, hindari fungsi basis hampir kolinear. Rujukan: Heath (2018) §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu harian selama seminggu lebih hemat dimodelkan dengan basis {1, t, cos(2πt/7), sin(2πt/7)} (4 parameter) daripada polinomial derajat 6. Latihan: pilih basis yang tepat untuk data pertumbuhan musiman penjualan.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan basis otomatis berbasis pembelajaran mesin mendalam di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 14 (Fourier diskrit) dan Bab 15 (smoothing splines).</p>
  <h4>Kesalahan umum</h4><p>Memakai basis polinomial murni untuk sinyal periodik yang membentang banyak siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Polinomial Chebyshev dan Penghematan Deret</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas polinomial Chebyshev T_n(x), sifat minimax-nya dalam menekan osilasi, dan teknik ekonomisasi deret pangkat.</p>
  <details>
  <summary><h3>A. Definisi trigonometri dan rekurensi polinomial Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga T_n(x) dan cara membangunnya dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan T_0 hingga T_4 dan memverifikasi nilai batasnya di [-1, 1].</p>
  <h4>Poin bahasan</h4><p>Definisi T_n(x) = cos(n arccos x); rekurensi T_{n+1}(x) = 2x T_n(x) - T_{n-1}(x); sifat ekstrem |T_n(x)| ≤ 1 pada [-1, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_0 = 1, T_1 = x, T_2 = 2x^2 - 1, T_3 = 4x^3 - 3x, T_4 = 8x^4 - 8x^2 + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi rekurensi untuk menghitung suku berikutnya tanpa evaluasi trigonometri berulang. Rujukan: Burden, Faires, &amp; Burden (2016) §8.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 0,5: T_3(0,5) = 4(0,125) - 3(0,5) = -1,0; tepat sesuai cos(3 × π/3) = cos(π) = -1. Latihan: hitung T_4(0) dan T_4(1).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada Chebyshev jenis pertama T_n(x), bukan jenis kedua U_n(x).</p>
  <h4>Keterkaitan</h4><p>Dasar bagi penempatan simpul (8C) dan penghematan deret (8D).</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi rumus cos(n arccos x) di luar domain [-1, 1] dengan fungsi riil.</p>
  </details>
  <details>
  <summary><h3>B. Sifat minimax Chebyshev pada interval [-1, 1]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa polinomial monik Chebyshev memiliki norma maksimum terkecil di antara semua polinomial monik berderajat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan menghitung batas galat monik 2^{1-n}.</p>
  <h4>Poin bahasan</h4><p>Polinomial monik T̃_n(x) = T_n(x) / 2^{n-1}; nilai maksimum absolut = 2^{1-n}; equioscillation di n+1 titik.</p>
  <h4>Definisi &amp; notasi</h4><p>max_{x ∈ [-1,1]} |T̃_n(x)| = 2^{1-n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meminimalkan galat maksimum suku derajat n, ganti x^n dengan ekspresi Chebyshev tanpa suku T_n. Rujukan: Burden, Faires, &amp; Burden (2016) §8.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk derajat 3, T̃_3(x) = x^3 - (3/4)x memiliki galat maks 2^{-2} = 0,25 pada [-1, 1], empat kali lebih kecil daripada x^3 (galat maks 1,0). Latihan: bandingkan max |x^2| dan max |T̃_2(x)|.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal teorema minimax penuh disajikan secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan mengapa hampiran Chebyshev hampir optimal di norma L_∞.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi T_n(x) dengan 2^{n-1} saat membuat polinomial monik.</p>
  </details>
  <details>
  <summary><h3>C. Akar Chebyshev untuk menekan osilasi tepi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemilihan titik uji merata vs titik Chebyshev yang merapat di dekat ujung interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lokasi k akar Chebyshev pada [-1, 1] dan memetakannya ke [a, b].</p>
  <h4>Poin bahasan</h4><p>Akar x_k = cos((2k-1)π / (2n)); penurunan tajam suku produk ∏(x - x_k); solusi praktis terhadap fenomena Runge.</p>
  <h4>Definisi &amp; notasi</h4><p>t_k = (a+b)/2 + ((b-a)/2)·cos((2k-1)π / (2n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila perancang bebas memilih titik pengambilan sampel kalibrasi, tempatkan sensor pada simpul Chebyshev. Rujukan: Burden, Faires, &amp; Burden (2016) §8.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 pada [-1, 1]: akar Chebyshev berada di ±0,9239 dan ±0,3827 (lebih rapat di tepi dibanding titik seragam). Latihan: petakan keempat akar tersebut ke interval [0, 10].</p>
  <h4>Batas Cakupan</h4><p>Tidak berguna bila posisi data historis sudah tetap dan tidak dapat dipilih ulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman osilasi polinomial dari Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus sudut akar Chebyshev dengan titik ekstremnya.</p>
  </details>
  <details>
  <summary><h3>D. Ekonomisasi deret pangkat (telescoping power series)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi derajat deret Maclaurin/Taylor tanpa menambah galat maksimum secara berarti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekspresikan x^n dalam T_k dan memangkas suku Chebyshev tertinggi.</p>
  <h4>Poin bahasan</h4><p>Penggantian x^3, x^4 dengan kombinasi T_k; analisis batas tambahan galat akibat pemangkasan; penyebaran galat merata di seluruh interval.</p>
  <h4>Definisi &amp; notasi</h4><p>x^3 = (1/4) T_3(x) + (3/4) T_1(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis suku tertinggi dalam T_k, buang T_n(x) dengan mencatat galat maks = |koef| × 1, lalu kembalikan ke basis pangkat x. Rujukan: Burden, Faires, &amp; Burden (2016) §8.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi x^3 pada [-1, 1] menjadi (3/4)x menimbulkan galat seragam maks 0,25 (jauh lebih kecil dari pemangkasan naif x^3 → 0 yang meleset 1,0). Latihan: ekonomisasi derajat 3 dari 1 + x + x^2/2 + x^3/6 pada [-1, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya optimal secara galat maksimum di sekitar interval terpusat [-1, 1].</p>
  <h4>Keterkaitan</h4><p>Relevan untuk implementasi fungsi cepat di sistem tertanam (embedded).</p>
  <h4>Kesalahan umum</h4><p>Memangkas suku derajat tinggi pada deret Taylor langsung dan berharap galat di tepi tetap kecil.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi stabil ekspansi Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perhitungan koefisien pangkat besar dengan mengevaluasi deret Chebyshev langsung lewat rekurensi Clenshaw.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan koefisien Chebyshev yang meluruh cepat sebagai indikator kecukupan hampiran.</p>
  <h4>Poin bahasan</h4><p>Algoritma Clenshaw mundur; perbandingan efisiensi terhadap skema Horner; contoh praktis pada perpustakaan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) ≈ (1/2) c_0 + ∑_{k=1}^N c_k T_k(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau nilai |c_k|; hentikan penambahan suku saat tail koefisien berada di bawah toleransi galat target. Rujukan: Heath (2018) §7.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Deret Chebyshev untuk e^x pada [-1, 1] hingga derajat 6 sudah mencapai akurasi sekitar 10^{-6}. Latihan: bandingkan jumlah operasi kali/tambah Clenshaw vs Horner.</p>
  <h4>Batas Cakupan</h4><p>Detail pembulatan aritmetika IEEE-754 tidak dibahas mendalam di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup rumpun hampiran fungsi sebelum masuk ke stabilitas numerik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi ekspansi Chebyshev derajat tinggi kembali ke basis monoton x^k sebelum dievaluasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Stabilitas Numerik: Normal Equations vs QR &amp; SVD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas mengapa metode persamaan normal dapat kehilangan presisi pada data hampir kolinear dan bagaimana dekomposisi QR serta SVD mengatasinya.</p>
  <details>
  <summary><h3>A. Bilangan kondisi κ(X) dan pengkuadratan κ(X^T X)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa membentuk X^T X melipatgandakan ketidakpekaan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan kehilangan digit presisi akibat pengkuadratan bilangan kondisi.</p>
  <h4>Poin bahasan</h4><p>Definisi κ_2(X) = σ_max / σ_min; teorema κ_2(X^T X) = [κ_2(X)]^2; aturan kasar kehilangan digit log_10(κ).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika κ(X) ≈ 10^4, maka κ(X^T X) ≈ 10^8 (kehilangan ~8 dari 16 digit double precision).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu `np.linalg.cond(X)` sebelum memutuskan memakai persamaan normal. Rujukan: Heath (2018) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks Vandermonde Contoh 7A (x = [1,0..1,4], d = 3), κ(V) = 10.032,35 sedangkan κ(V^T V) = 100.648.000 (~10^8). Latihan: hitung kehilangan digit efektif pada kedua pendekatan.</p>
  <h4>Batas Cakupan</h4><p>Presisi ganda (float64) diasumsikan sebagai lingkungan komputasi standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan langsung penggunaan dekomposisi QR (9B) dan SVD (9C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua rumus yang setara secara aljabar pasti sama akurat di komputer.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi QR untuk kuadrat terkecil stabil</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan min ||Xθ - y||_2 langsung pada matriks X tanpa mengkuadratkan bilangan kondisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan langkah faktorisasi X = QR dan substitusi mundur Rθ = Q^T y.</p>
  <h4>Poin bahasan</h4><p>Matriks ortogonal Q (Q^T Q = I) melestarikan norma Euclidean; matriks segitiga atas R; kelebihan Householder vs Gram-Schmidt klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>||Q^T (Xθ - y)||_2 = ||Rθ - c_1||_2 + ||c_2||_2; solusi tepat saat Rθ = c_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `Q, R = np.linalg.qr(X)` lalu selesaikan `R @ theta = Q.T @ y` dengan substitusi mundur. Rujukan: Heath (2018) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X = QR dengan n = 5, p = 2, maka ||c_2||_2 langsung memberikan nilai RMSE × sqrt(5) tanpa perlu menghitung Xθ - y dahulu. Latihan: verifikasi identitas ||c_2||_2 = ||r||_2 pada Contoh 5A.</p>
  <h4>Batas Cakupan</h4><p>Detail komputasi refleksi Householder tingkat rendah dipelajari lebih rinci di Aljabar Linear Numerik.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode standar di balik fungsi `lm()` pada R dan solver least squares modern.</p>
  <h4>Kesalahan umum</h4><p>Memakai Gram-Schmidt klasik tanpa reortogonalisasi pada matriks berkondisi buruk.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi nilai singular (SVD) dan pseudoinvers</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus paling sulit termasuk matriks kurang peringkat (rank-deficient).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan solusi norma minimum lewat SVD terpotong.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi X = U Σ V^T; pseudoinvers Moore-Penrose X^+ = V Σ^+ U^T; ambang `rcond` untuk memotong nilai singular nol/hampir nol.</p>
  <h4>Definisi &amp; notasi</h4><p>θ^+ = ∑_{i: σ_i &gt; tol} (u_i^T y / σ_i) v_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `np.linalg.lstsq(X, y, rcond=None)` yang secara internal bertumpu pada SVD. Rujukan: Strang (2019) §I.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem dengan σ_1 = 10 dan σ_2 = 10^{-15}, SVD memotong σ_2 sehingga solusi tidak meledak akibat pembagian angka hampir nol. Latihan: periksa perubahan nilai parameter saat tol diubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi acak (*randomized SVD*) untuk matriks raksasa.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemahaman regularisasi Ridge sebagai penyaring nilai singular pada Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ambang pemotongan terlalu kecil saat data mengandung derau pengukuran besar.</p>
  </details>
  <details>
  <summary><h3>D. Kompleksitas komputasi dan kompromi pemilihan solver</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya operasi (flops) dan ketahanan numerik ketiga metode utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Normal Equations, QR, atau SVD berdasarkan ukuran n, p, dan kondisi matriks.</p>
  <h4>Poin bahasan</h4><p>Biaya: Normal Equations ≈ np^2 + p^3/3; QR (Householder) ≈ 2np^2 - 2p^3/3; SVD ≈ 2np^2 + 11p^3 (untuk n jauh lebih besar dari p).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan vs keamanan numerik untuk ukuran n dan p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan QR untuk kasus umum rank penuh; SVD bila curiga kolinearitas/rank rendah; Normal Equations hanya bila n sangat besar, p kecil, dan κ(X) terbukti kecil. Rujukan: Heath (2018) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1.000.000 dan p = 5 yang terstandardisasi baik, Normal Equations dua kali lebih cepat dari QR, namun untuk polinomial derajat 15 wajib pakai QR/SVD. Latihan: susun tabel keputusan pemilihan solver untuk 3 skenario.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur GPU/paralel terdistribusi tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan praktik terbaik sebelum menulis kode komputasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Selalu menggunakan persamaan normal sebagai default di semua skenario tanpa memeriksa κ(X).</p>
  </details>
  <details>
  <summary><h3>E. Standardisasi peubah untuk memperbaiki pengondisian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik sederhana pra-pemrosesan yang sering menurunkan κ(X) secara dramatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memusatkan dan menskalakan kolom fitur lalu mengembalikan koefisien ke satuan asli.</p>
  <h4>Poin bahasan</h4><p>Transformasi z_j = (x_j - μ_j)/s_j; dampak langsung pada nilai singular; transformasi balik parameter ke skala asli.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_{asli,j} = θ_{skala,j} / s_j; θ_{asli,0} = θ_{skala,0} - ∑ θ_{skala,j}·(μ_j / s_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemusatan-penskalaan hanya pada kolom non-konstan, cocokkan model, lalu kembalikan ke skala asli bila koefisien perlu ditafsirkan secara fisik. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur jarak dalam kilometer (1-10) dan biaya dalam rupiah (10^6-10^8) membuat matriks sangat timpang hingga diskalakan ke rentang sebanding. Latihan: uji penurunan cond(X) sebelum dan sesudah penskalaan.</p>
  <h4>Batas Cakupan</h4><p>Standardisasi wajib dihitung hanya dari data latih saat evaluasi luar-sampel (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib sebelum menerapkan penalti Ridge/Lasso pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penskalaan ulang parameter sehingga salah menafsirkan satuan prediksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kuadrat Terkecil Berbobot (Weighted Least Squares)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bobot pada tiap pengamatan ketika ketelitian alat ukur atau varians derau tidak seragam di seluruh titik data.</p>
  <details>
  <summary><h3>A. Masalah ketelitian data tak seragam (heteroskedastisitas)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu titik berderau tinggi dapat merusak pencocokan OLS tanpa bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi yang menuntut pemberian bobot lebih besar pada data paling akurat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan simpangan baku pengukuran σ_i; contoh penggabungan data dua instrumen; makna fisik pembobotan.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_W(θ) = ∑_{i=1}^n w_i (y_i - x_i^T θ)^2 dengan w_i lebih besar dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan informasi ketidakpastian pengukuran σ_i untuk setiap titik sebelum menjalankan pencocokan. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga titik awal diukur dengan ketelitian ±0,1 dan titik keempat dengan ±1,0: pada OLS tanpa bobot, titik keempat menarik kemiringan dari 1,88 menjadi 2,68! Latihan: identifikasi dua sumber data tak seragam di laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Uji statistik heteroskedastisitas (seperti Breusch-Pagan) dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan formulasi matriks berbobot pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua titik data selalu memiliki bobot kepercayaan yang sama besar.</p>
  </details>
  <details>
  <summary><h3>B. Matriks bobot diagonal W dan persamaan normal berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem linear berbobot lewat transformasi pra-kali W^{1/2}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun X^T W X θ̂ = X^T W y dan menyelesaikannya lewat QR pada W^{1/2} X.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi W^{1/2} = diag(sqrt(w_1), ..., sqrt(w_n)); reduksi WLS ke OLS biasa pada data tertransformasi.</p>
  <h4>Definisi &amp; notasi</h4><p>min ||W^{1/2}(Xθ - y)||_2^2 ⇒ (X^T W X) θ̂ = X^T W y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan setiap baris X dan y dengan sqrt(w_i), lalu jalankan `np.linalg.lstsq` stabil. Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Data x = [1, 2, 3, 4], y = [2,2, 4,0, 5,9, 10,5] dengan σ = [0,1, 0,1, 0,1, 1,0] (w = [100, 100, 100, 1]): WLS memberi θ̂ = [0,2883, 1,8770], sedangkan OLS tanpa bobot memberi [-1,0500, 2,6800]. Latihan: cek residu berbobot tiap titik.</p>
  <h4>Batas Cakupan</h4><p>Kasus matriks kovarians penuh tak diagonal (GLS) dibahas sepintas sebagai catatan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada bobot koreksi transformasi log Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan baris X dan y dengan w_i alih-alih sqrt(w_i) saat memanggil solver OLS biasa.</p>
  </details>
  <details>
  <summary><h3>C. Aturan pemilihan bobot 1/σ_i^2</h3></summary>
  <p><strong>Catatan:</strong> Menjustifikasi bobot kebalikan varians agar semua residu terstandarisasi berdimensi sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa r_i / σ_i tidak bersatuan dan seimbang kontribusinya.</p>
  <h4>Poin bahasan</h4><p>Analisis dimensi (y_i - ŷ_i)^2 / σ_i^2; perbandingan bobot w_i = 1/σ_i^2 vs bobot berdasar jumlah ulangan pengukuran m_i.</p>
  <h4>Definisi &amp; notasi</h4><p>w_i = 1 / σ_i^2 (atau w_i ∝ m_i jika tiap titik adalah rata-rata m_i ulangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tiap pengamatan merupakan rata-rata m_i pengukuran sejenis, gunakan bobot sebanding m_i. Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu titik yang dirata-ratakan dari 9 kali ulangan memiliki varians 1/9 kali titik tunggal sehingga pantas mendapat bobot 9 kali lipat. Latihan: hitung rasio bobot untuk data rata-rata 4, 16, dan 25 ulangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema Gauss-Markov tergeneralisasi secara probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengolahan ulangan di Buku 05 ke pencocokan Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot 1/σ_i padahal residu di dalam objektif dikuadratkan.</p>
  </details>
  <details>
  <summary><h3>D. Pembobotan iteratif untuk ketahanan pencilan (IRLS)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan gagasan meminimalkan norma L_1 atau fungsi Huber lewat serangkaian masalah WLS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 3-5 langkah iterasi pembaruan bobot secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Bobot adaptif w_i^{(k)} = 1 / max(δ, |r_i^{(k-1)}|); konvergensi menuju pencocokan tahan pencilan.</p>
  <h4>Definisi &amp; notasi</h4><p>θ^{(k)} = arg min ∑ w_i^{(k)} (y_i - x_i^T θ)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari OLS (w = 1), hitung residu, perkecil bobot titik beresidu besar, ulangi hingga perubahan θ sangat kecil. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik dengan residu awal 10 satuan mendapat bobot 0,1 kali titik beresidu 1 satuan sehingga tarikan pencilan otomatis menyusut pada iterasi berikutnya. Latihan: lakukan 2 iterasi manual IRLS pada 4 titik data.</p>
  <h4>Batas Cakupan</h4><p>Analisis fungsi kerugian Huber/Tukey secara penuh berada di Statistika Robust.</p>
  <h4>Keterkaitan</h4><p>Alternatif komputasi praktis bagi formulasi LP L_1 di Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan penyebut |r_i| menjadi nol tanpa nilai ambang kecil δ.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus kalibrasi instrumen presisi ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan WLS untuk menggabungkan data kalibrasi dari sensor laboratorium akurat dan sensor lapangan kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan akurasi prediksi garis WLS dan OLS pada area kerja sensor akurat.</p>
  <h4>Poin bahasan</h4><p>Evaluasi residu terboboti χ_red^2; visualisasi batang galat (±σ_i) bersama garis pencocokan; pelaporan parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat terboboti per titik z_i = (y_i - ŷ_i) / σ_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot data bersama batang galat vertikal, cocokkan WLS dan OLS, lalu verifikasi apakah garis WLS melewati lebih banyak batang galat. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Contoh 10B, garis WLS memiliki deviasi kurang dari 0,15 pada ketiga titik sensor akurat, sedangkan OLS meleset hingga 0,72 akibat ditarik titik kasar x = 4. Latihan: bandingkan jumlah kuadrat galat terboboti kedua garis.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi distribusi chi-kuadrat formal diserahkan ke cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok pencocokan linear berbobot sebelum masuk ke model non-linear.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batang ketidakpastian saat membuat grafik perbandingan dua model.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transformasi Linearisasi untuk Model Non-Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik klasik mengubah model pangkat, eksponensial, dan hiperbolik menjadi bentuk linear agar dapat dicocokkan dengan alat kuadrat terkecil linear.</p>
  <details>
  <summary><h3>A. Linearisasi model eksponensial y = a e^{bx}</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pertumbuhan atau peluruhan eksponensial menjadi garis lurus pada koordinat semi-log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melogaritmakan data, mencocokkan garis, dan memulihkan parameter a dan b.</p>
  <h4>Poin bahasan</h4><p>Transformasi ln(y) = ln(a) + bx; syarat wajib y_i lebih besar dari nol; interpretasi konstanta laju b.</p>
  <h4>Definisi &amp; notasi</h4><p>Y = A + bx dengan Y = ln(y), A = ln(a), sehingga a = e^A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua y_i positif, regresi linear Y terhadap x, lalu eksponensialkan intersep A untuk memperoleh a. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = [0, 1, 2, 3], y = [2,0, 3,3, 5,5, 9,0]: regresi ln(y) terhadap x menghasilkan a = 2,0013 dan b = 0,5023 dengan prediksi [2,00, 3,31, 5,47, 9,03]. Latihan: uji dengan basis log_10.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika terdapat nilai y_i nol atau negatif.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan pencocokan eksponensial langsung non-linear pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengembalikan intersep A = ln(a) dengan eksponensial e^A.</p>
  </details>
  <details>
  <summary><h3>B. Linearisasi model hukum pangkat y = a x^b</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hubungan alometrik dan hukum skala menjadi garis lurus pada koordinat log-log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak eksponen skala b dan koefisien a dari kemiringan dan intersep log-log.</p>
  <h4>Poin bahasan</h4><p>Transformasi ln(y) = ln(a) + b·ln(x); syarat x_i dan y_i keduanya positif; makna elastisitas b.</p>
  <h4>Definisi &amp; notasi</h4><p>Y = A + b·X dengan Y = ln(y), X = ln(x), a = e^A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ln(y) terhadap ln(x); bila tampak lurus, cocokkan garis dan pulihkan a = e^A. Rujukan: Burden, Faires, &amp; Burden (2016) §8.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hukum Kepler ketiga T = c·R^{1,5} tampil sebagai garis lurus bermiringan 1,5 di grafik log-log periode vs jari-jari orbit. Latihan: estimasi eksponen pangkat dari 4 pasangan data hambatan.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan data bebas nilai nol di kedua sumbu.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke model skala biologi dan fisika di Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Menukar grafik semi-log (untuk eksponensial) dengan log-log (untuk hukum pangkat).</p>
  </details>
  <details>
  <summary><h3>C. Model logaritmik, timbal-balik, dan Michaelis-Menten</h3></summary>
  <p><strong>Catatan:</strong> Memetakan berbagai kurva jenuh (saturasi) ke dalam bentuk linear sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali transformasi Lineweaver-Burk dan bentuk logaritmik y = a + b ln(x).</p>
  <h4>Poin bahasan</h4><p>Model y = a + b/x; model hiperbolik y = x/(a + bx) menjadi 1/y = b + a/x; peringatan amplifikasi derau saat membalik y kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>y = V_max x / (K + x) ⇔ 1/y = 1/V_max + (K/V_max)(1/x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan transformasi 1/y hanya untuk memperoleh tebakan awal, lalu perhalus dengan kuadrat terkecil non-linear Bab 12. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva jenuh, kesalahan ukur 0,05 saat y = 0,2 melonjak menjadi deviasi besar pada 1/y = 5,0 sehingga mendistorsi garis Lineweaver-Burk. Latihan: tunjukkan rentang distorsi 1/y pada y ∈ [0,1, 10].</p>
  <h4>Batas Cakupan</h4><p>Kinetika reaksi enzim detail merupakan ranah Kimia/Biologi.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sangat baik sebagai penghasil tebakan awal iterasi Gauss-Newton.</p>
  <h4>Kesalahan umum</h4><p>Memercayai penuh parameter hasil Lineweaver-Burk saat titik data dekat titik asal sangat berderau.</p>
  </details>
  <details>
  <summary><h3>D. Bias bobot dan distorsi residu akibat transformasi log</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap mengapa meminimalkan ∑(ln y_i - ln ŷ_i)^2 tidak sama dengan meminimalkan ∑(y_i - ŷ_i)^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pendekatan bobot aproksimasi w_i ≈ y_i^2 untuk mengoreksi ketimpangan transformasi.</p>
  <h4>Poin bahasan</h4><p>Turunan orde pertama Δ(ln y) ≈ Δy / y; dampak besar pada titik y kecil saat derau bersifat aditif di skala asli; kapan transformasi log justru ideal (derau multiplikatif).</p>
  <h4>Definisi &amp; notasi</h4><p>∑ (ln y_i - ln ŷ_i)^2 ≈ ∑ (1/y_i^2) (y_i - ŷ_i)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika derau asli bersifat aditif konstan, gunakan bobot koreksi w_i = y_i^2 pada regresi linear tertransformasi atau langsung gunakan Bab 12. Rujukan: Heath (2018) §3.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pertumbuhan bakteri dengan derau ±50 sel, galat pada y = 100 adalah 50% sedangkan pada y = 10.000 hanya 0,5% sehingga regresi log biasa terlalu memprioritaskan titik awal. Latihan: bandingkan SSE skala asli antara OLS log vs non-linear.</p>
  <h4>Batas Cakupan</h4><p>Transformasi Box-Cox statistik lanjutan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke WLS Bab 10 dan non-linear Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai R^2 dari skala ln(y) seolah-olah itu R^2 pada skala asli y.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi ulang galat selalu pada skala asli</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan disiplin evaluasi yang adil saat membandingkan model tertransformasi dengan model linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi balik ŷ_i = g^{-1}(Ŷ_i) dan membandingkan RMSE di satuan asli y.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan basis perbandingan; penghindaran perbandingan 'apel vs jeruk' antara RMSE skala ln dan RMSE skala asli.</p>
  <h4>Definisi &amp; notasi</h4><p>RMSE_{asli} = sqrt((1/n) ∑ (y_i - g^{-1}(Ŷ_i))^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu transformasi balik prediksi setiap model ke satuan asli sebelum menghitung tabel perbandingan galat. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila Model A (linear) memberi RMSE = 1,2 kg dan Model B (eksponensial tertransformasi) memberi RMSE di skala ln sebesar 0,15, ubah prediksi B ke kg lalu hitung RMSE asli untuk perbandingan sah. Latihan: lakukan perbandingan adil dua model pada data Contoh 11A.</p>
  <h4>Batas Cakupan</h4><p>Koreksi bias lognormal (smearing factor) probabilistik dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup pendekatan transformasi klasik sebelum memasuki iterasi non-linear sejati.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan model eksponensial lebih baik semata-mata karena angka RMSE(ln y) lebih kecil dari RMSE(y).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kuadrat Terkecil Non-Linear: Gauss-Newton dan Levenberg-Marquardt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencocokan langsung model yang parameternya tidak dapat dilinearkan atau yang deraunya aditif pada skala asli.</p>
  <details>
  <summary><h3>A. Matriks Jacobian residu dan linearisasi lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengekspresikan perubahan kecil fungsi non-linear di sekitar tebakan parameter θ^{(k)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengisi entri matriks Jacobian J untuk model eksponensial maupun logistik.</p>
  <h4>Poin bahasan</h4><p>Definisi J_{ij} = ∂r_i / ∂θ_j; perbedaan Jacobian residu vs Jacobian prediksi; aproksimasi Taylor orde pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>r(θ + δ) ≈ r(θ) + J(θ)·δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan parsial fungsi model terhadap tiap parameter, evaluasi pada θ^{(k)}, lalu simpan ke matriks n×p. Rujukan: Heath (2018) §6.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r_i = y_i - a e^{b x_i}: ∂r_i/∂a = -e^{b x_i} dan ∂r_i/∂b = -a x_i e^{b x_i}. Latihan: susun baris Jacobian untuk model logistic growth.</p>
  <h4>Batas Cakupan</h4><p>Penurunan Hessian orde kedua eksak tidak wajib bagi metode Gauss-Newton.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi iterasi Gauss-Newton (12B) dan Levenberg-Marquardt (12D).</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda minus pada Jacobian residu sehingga langkah pembaruan bergerak menjauhi minimum.</p>
  </details>
  <details>
  <summary><h3>B. Iterasi Gauss-Newton untuk non-linear least squares</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah non-linear sebagai rangkaian masalah kuadrat terkecil linear lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menjalankan langkah pembaruan δ^{(k)} memakai QR/SVD.</p>
  <h4>Poin bahasan</h4><p>Minimisasi ||r(θ^{(k)}) + J^{(k)} δ||_2^2; persamaan J^T J δ = -J^T r; laju konvergensi lokal kuadratik saat residu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>θ^{(k+1)} = θ^{(k)} + δ^{(k)} dengan δ^{(k)} = -J^+ r(θ^{(k)}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r dan J, pecahkan masalah linear terstabil untuk δ, perbarui θ, lalu ulangi hingga ||δ|| di bawah toleransi. Rujukan: Heath (2018) §6.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai tebakan awal a = 2,0, b = 0,5 dari transformasi log Bab 11A, iterasi Gauss-Newton biasanya konvergen dalam 3-5 langkah ke toleransi 10^{-8}. Latihan: jalankan 2 iterasi memakai Python.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin penurunan SSE global tanpa redaman atau *line search*.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi metode teredam Levenberg-Marquardt.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Gauss-Newton pasti selalu konvergen dari tebakan awal sembarang.</p>
  </details>
  <details>
  <summary><h3>C. Kendala konvergensi dan masalah minimum lokal</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa iterasi non-linear dapat berosilasi, meledak, atau berhenti di solusi palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala residu membesar dan rank Jacobian jatuh selama iterasi.</p>
  <h4>Poin bahasan</h4><p>Residu besar merusak asumsi linearisasi; non-konveksitas memicu banyak minimum lokal; pentingnya plot data dengan kurva hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>H(θ) = J^T J + ∑ r_i ∇^2 r_i; suku kedua tidak dapat diabaikan bila residu sangat besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau nilai SSE di setiap iterasi; jika SSE melonjak, perkecil ukuran langkah atau perbaiki tebakan awal. Rujukan: Strang (2019) §VI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model jumlah dua eksponensial a_1 e^{-b_1 x} + a_2 e^{-b_2 x}, nilai b_1 dan b_2 yang hampir sama membuat Jacobian nyaris singular. Latihan: identifikasi penyebab divergensi pada 2 kasus uji.</p>
  <h4>Batas Cakupan</h4><p>Metode optimasi global stokastik (seperti simulated annealing) hanya disinggung sebagai alternatif.</p>
  <h4>Keterkaitan</h4><p>Mendorong pemakaian parameter redaman λ pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah pesan 'converged' muncul tanpa memplot kurva terhadap data asli.</p>
  </details>
  <details>
  <summary><h3>D. Metode teredam Levenberg-Marquardt</h3></summary>
  <p><strong>Catatan:</strong> Memadukan kestabilan arah steepest descent dengan kecepatan Gauss-Newton lewat parameter redaman λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi adaptif λ saat SSE turun vs naik.</p>
  <h4>Poin bahasan</h4><p>Sistem (J^T J + λ diag(J^T J)) δ = -J^T r; λ besar → langkah pendek aman; λ kecil → langkah cepat Gauss-Newton.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika SSE baru lebih kecil dari SSE lama: terima langkah dan perkecil λ (misal λ/10). Jika lebih besar: tolak langkah dan perbesar λ (misal 10λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `scipy.optimize.curve_fit` atau `least_squares(method='lm')` dengan batas toleransi yang jelas. Rujukan: Heath (2018) §6.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dimulai dari λ = 0,01, bila langkah Gauss-Newton melambung, menaikkan λ ke 1,0 memendekkan langkah hingga SSE kembali turun dengan aman. Latihan: telusuri transisi λ dalam 4 iterasi.</p>
  <h4>Batas Cakupan</h4><p>Untuk kendala batas parameter (box constraints), gunakan algoritma *trust region reflective* (`trf`).</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma baku paling populer dalam pencocokan kurva non-linear teknik dan sains.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan λ tetap konstan sepanjang iterasi sehingga konvergensi melambat drastis.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pemilihan tebakan awal dan uji stabilitas solusi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur sistematis agar hasil non-linear bebas ketergantungan pada satu tebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperoleh tebakan awal dari sifat fisik data, transformasi log, maupun multi-start.</p>
  <h4>Poin bahasan</h4><p>Taksiran asimtot untuk kurva jenuh; konstanta waktu dari nilai setengah maksimum; verifikasi dengan 3-5 tebakan awal berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-start: pilih θ* dengan SSE terkecil di antara beberapa titik awal yang konvergen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tebakan dari grafik data (intersep, asimtot, kemiringan awal), jalankan optimizer dari beberapa titik sekitar, dan cek kekonsistenan hasil. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva peluruhan suhu T(t) = T_s + A e^{-kt}: T_s ditebak dari suhu akhir, A dari selisih suhu awal-akhir, dan k dari waktu paruh. Latihan: bangun aturan tebakan awal untuk kurva logistik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi Bayesian hyperparameter.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan praktik terbaik bagi studi kasus komprehensif Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tebakan awal bawaan `[1, 1, 1]` untuk data yang nilai parameternya berorde 10^5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pencocokan Berkendala dan Regularisasi Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menjaga parameter tetap realistis dan stabil melalui kendala kesetaraan linear serta penalti regularisasi L_2 (Ridge) dan L_1 (Lasso).</p>
  <details>
  <summary><h3>A. Kuadrat terkecil dengan kendala kesetaraan linear</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan hukum fisika wajib (seperti jumlah fraksi = 1) langsung ke dalam proses pencocokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem KKT memakai pengali Lagrange untuk kendala Cθ = d.</p>
  <h4>Poin bahasan</h4><p>Fungsi Lagrangian L(θ, ν) = ||Xθ - y||_2^2 + ν^T (Cθ - d); sistem blok KKT; verifikasi bahwa kendala terpenuhi persis.</p>
  <h4>Definisi &amp; notasi</h4><p>[[2 X^T X, C^T], [C, 0]] [θ, ν]^T = [2 X^T y, d]^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks blok (p+m)×(p+m), selesaikan untuk θ dan ν, lalu pastikan ||Cθ - d|| ≈ 0. Rujukan: Heath (2018) §3.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyesuaikan tiga bobot campuran agar jumlahnya tepat θ_1 + θ_2 + θ_3 = 1 memakai satu baris kendala C = [1, 1, 1], d = [1]. Latihan: tuliskan sistem KKT lengkap untuk garis lurus yang wajib melewati titik (2, 5).</p>
  <h4>Batas Cakupan</h4><p>Kendala pertidaksamaan penuh (quadratic programming) dibahas pada cabang Optimasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus khusus lewat titik asal pada Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan model tanpa kendala lalu memaksa menormalisasi parameter pasca-hitung secara sembarangan.</p>
  </details>
  <details>
  <summary><h3>B. Multikolinearitas dan ledakan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana dua fitur yang hampir identik menyebabkan parameter saling meniadakan dengan nilai raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi gejala ketidakstabilan koefisien melalui bilangan kondisi dan perubahan tanda aneh.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi terhadap derau kecil; variasi besar koefisien antar sub-sampel; bahaya pada prediksi di luar garis korelasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada X hampir kolinear, X^T X memiliki nilai eigen terkecil mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji matriks korelasi kolom dan bilangan kondisi X sebelum menafsirkan besar parameter. Rujukan: Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Data X_r = [[1, 1,01], [2, 1,99], [3, 3,02], [4, 3,98]] dan y = [2,0, 4,1, 5,9, 8,0]^T memiliki cond(X_r^T X_r) = 123.466,16! OLS meledak ke θ = [5,1893, -3,1959] walau y ≈ 2x. Latihan: ubah satu nilai y sebesar +0,1 dan amati lompatan koefisien OLS.</p>
  <h4>Batas Cakupan</h4><p>Uji VIF (Variance Inflation Factor) statistik formal diserahkan ke cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi regularisasi Ridge (13C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien bertanda negatif raksasa otomatis mencerminkan hubungan fisik berlawanan.</p>
  </details>
  <details>
  <summary><h3>C. Regularisasi Ridge (penalti L_2 / Tikhonov)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan penalti kuadrat parameter agar sistem menjadi terondisi baik dan koefisien tetap masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi Ridge θ̂_R = (X^T X + λI)^{-1} X^T y dan menafsirkan efek penyusutan.</p>
  <h4>Poin bahasan</h4><p>Kompromi kesetiaan data vs norma parameter; peningkatan nilai eigen sebesar λ; tidak pernah mengenolkan parameter secara persis.</p>
  <h4>Definisi &amp; notasi</h4><p>min_θ ||Xθ - y||_2^2 + λ ||θ||_2^2 (biasanya tanpa mempenalti intersep θ_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Standardisasi fitur terlebih dahulu (Bab 9E), tambahkan λI pada diagonal X^T X, lalu selesaikan sistem linear. Rujukan: Strang (2019) §II.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data multikolinear Contoh 13B, menambahkan λ = 0,5 langsung meredam koefisien liar [5,1893, -3,1959] menjadi seimbang [0,9951, 0,9860]! Latihan: uji nilai λ = 0,01, 0,1, dan 1,0.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan λ secara otomatis lewat *generalized cross-validation* diulas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Tersambung erat dengan dekomposisi SVD (Bab 9C) sebagai faktor penyaring σ_i^2 / (σ_i^2 + λ).</p>
  <h4>Kesalahan umum</h4><p>Mempenalti parameter intersep θ_0 sehingga prediksi rata-rata tertarik secara bias menuju nol.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar regularisasi Lasso (penalti L_1) dan sparsitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa penalti absolut mampu menyusutkan koefisien tidak penting tepat menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan penyusutan halus (Ridge) dengan seleksi fitur jarang (Lasso).</p>
  <h4>Poin bahasan</h4><p>Kontur bola L_1 yang bersudut tajam di sumbu koordinat; ketiadaan rumus matriks tertutup; pengenalan konsep *sparse modeling*.</p>
  <h4>Definisi &amp; notasi</h4><p>min_θ ||Xθ - y||_2^2 + λ ||θ||_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan algoritma *coordinate descent* (atau modul siap pakai), pantau berapa banyak koefisien tepat nol saat λ dinaikkan. Rujukan: Strang (2019) §III.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model dengan 10 kandidat fitur yang hanya 3 fitur sejati aktif, menaikkan λ Lasso akan memadamkan 7 fitur derau satu per satu. Latihan: bandingkan jumlah koefisien nol antara Ridge dan Lasso.</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi proksimal (*ISTA/FISTA*) tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri norma L_1 (Bab 3) dengan pemodelan modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Lasso selalu memilih fitur paling benar ketika dua fitur relevan sangat berkorelasi.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan parameter penalti λ secara praktis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kurva-L (L-curve) dan evaluasi luar-sampel untuk menyeimbangkan bias serta varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca titik siku kurva trade-off ||r||_2 versus ||θ||_2.</p>
  <h4>Poin bahasan</h4><p>Efek λ terlalu kecil (overfitting, koefisien liar) vs λ terlalu besar (underfitting, model terlalu datar); peran grid pencarian logaritmik.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji grid λ ∈ {10^{-4}, 10^{-3}, ..., 10^2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot log ||θ||_2 terhadap log ||r||_2 (L-curve) atau evaluasi RMSE validasi silang (Bab 17), lalu pilih λ terbaik. Rujukan: Heath (2018) §3.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Ridge 13C, saat λ terlalu besar (λ = 100), kedua koefisien menyusut jauh di bawah 1,0 sehingga residu melonjak tajam. Latihan: susun tabel galat dan norma koefisien untuk 5 nilai λ.</p>
  <h4>Batas Cakupan</h4><p>Teori Bayesian ridge sebagai prior Gaussian berada di ranah Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar tuning parameter penghalus λ pada Bab 15 (smoothing splines).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai λ berdasarkan galat data latih terendah (yang pasti selalu menunjuk λ = 0).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Fungsi Periodik, Hampiran Trigonometri, dan Deret Fourier Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kuadrat terkecil dengan basis sinus dan kosinus untuk memodelkan fenomena berulang seperti pasang surut, suhu harian, dan getaran.</p>
  <details>
  <summary><h3>A. Basis sinus dan kosinus untuk data berkala</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model periodik linear dalam parameter ketika periode dasar T diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan polinomial trigonometri derajat M dan menyusun matriks desainnya.</p>
  <h4>Poin bahasan</h4><p>Frekuensi sudut dasar ω = 2π/T; suku rata-rata a_0; harmonik ke-k (cos kωt, sin kωt); jumlah parameter 2M + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>f(t) = a_0 + ∑_{k=1}^M [a_k cos(kωt) + b_k sin(kωt)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan periode T terlebih dahulu dari konteks fisik, lalu bentuk kolom sinus dan kosinus untuk k = 1..M. Rujukan: Burden, Faires, &amp; Burden (2016) §8.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Data suhu harian selama 1 tahun (T = 365 hari) dapat dimodelkan cukup baik dengan hanya 1 harmonik (a_0, a_1, b_1) untuk menangkap puncak musim panas dan dingin. Latihan: tulis basis untuk M = 2.</p>
  <h4>Batas Cakupan</h4><p>Estimasi periode T yang belum diketahui melalui analisis spektral lanjutan di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Memperluas basis fungsi umum dari Bab 7E ke data siklik.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan frekuensi terlalu tinggi (M besar) sehingga model ikut meniru derau harian.</p>
  </details>
  <details>
  <summary><h3>B. Ortogonalitas diskrit pada sampel seragam</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pencocokan trigonometri pada N titik berjarak sama dapat dihitung tanpa pembalikan matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan sifat ortogonalitas diskrit untuk menghitung a_k dan b_k secara langsung.</p>
  <h4>Poin bahasan</h4><p>Kondisi sampel seragam t_j = j·T/N untuk j = 0..N-1; sifat penjumlahan cos/sin = 0 untuk indeks berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>a_0 = (1/N) ∑ y_j; a_k = (2/N) ∑ y_j cos(2πkj/N); b_k = (2/N) ∑ y_j sin(2πkj/N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak antar-waktu tepat sama dan mencakup tepat satu atau kelipatan bulat periode T sebelum memakai rumus langsung. Rujukan: Burden, Faires, &amp; Burden (2016) §8.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 4 data [3, 1, -1, 1] pada t = [0, 1, 2, 3]: a_0 = 1,0, a_1 = 2,0, b_1 = 0,0, sehingga model tepat adalah f(t) = 1 + 2 cos(πt/2). Latihan: verifikasi keempat titik data terhadap rumus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Jika data hilang atau tidak seragam, kembali gunakan pencocokan matriks Bab 6.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan alami menuju *Discrete Fourier Transform* (DFT).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 2/N langsung pada data yang memiliki celah waktu hilang.</p>
  </details>
  <details>
  <summary><h3>C. Energi harmonik dan amplitudo-fase</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan koefisien a_k dan b_k sebagai besar amplitudo dan pergeseran fase tiap frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah a_k cos + b_k sin menjadi A_k cos(kωt - φ_k) dan menemukan komponen dominan.</p>
  <h4>Poin bahasan</h4><p>Amplitudo A_k = sqrt(a_k^2 + b_k^2); fase φ_k = atan2(b_k, a_k); hubungan identitas Parseval terhadap SSE.</p>
  <h4>Definisi &amp; notasi</h4><p>a_k cos(θ) + b_k sin(θ) = A_k cos(θ - φ_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung amplitudo untuk setiap harmonik k, urutkan dari terbesar, lalu pangkas harmonik beramplitudo kecil setara derau. Rujukan: Heath (2018) §12.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila a_1 = 3 dan b_1 = 4, maka amplitudo harmonik pertama adalah A_1 = 5 dengan fase φ_1 = atan2(4, 3) ≈ 0,9273 rad. Latihan: cek energi total sinyal pada Contoh 14B.</p>
  <h4>Batas Cakupan</h4><p>Penapisan digital waktu nyata (*DSP filter design*) menjadi ranah Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemangkasan kompleksitas model seperti prinsip parsimoni Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `arctan(b/a)` biasa tanpa memperhatikan kuadran tanda (a, b).</p>
  </details>
  <details>
  <summary><h3>D. Batas sampling Nyquist dan efek aliasing</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas frekuensi tertinggi yang masih dapat ditangkap dari N pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi Nyquist f_N = f_s / 2 dan mengenali pemalsuan frekuensi.</p>
  <h4>Poin bahasan</h4><p>Syarat 2M + 1 ≤ N; pelipatan sinyal cepat menjadi sinyal lambat palsu; pentingnya laju sampling cukup rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>f_N = 1 / (2 Δt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selang sampling Δt dan pastikan seluruh komponen periodik penting memiliki frekuensi di bawah f_N. Rujukan: Heath (2018) §12.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencatat suhu hanya sekali setiap 24 jam tidak mampu mendeteksi siklus siang-malam (periode 24 jam = tepat di batas aliasing). Latihan: tentukan laju sampling minimum untuk sinyal berperiode 12 detik.</p>
  <h4>Batas Cakupan</h4><p>Pembangunan perangkat keras anti-aliasing berada di bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah spesifikasi model pada data deret waktu.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencocokkan 10 harmonik (21 parameter) dari hanya 12 titik pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan pencocokan trigonometri dengan FFT</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan metode pencocokan Bab 14 ke algoritma transformasi cepat komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan `np.fft.rfft` untuk mengekstrak amplitudo sinyal berdata besar.</p>
  <h4>Poin bahasan</h4><p>Kompleksitas O(N log N) vs O(N^2); pemetaan indeks keluaran FFT ke frekuensi fisik dan amplitudo a_k, b_k.</p>
  <h4>Definisi &amp; notasi</h4><p>c_k = (1/N) ∑ y_j e^{-i 2π k j / N} = (a_k - i b_k)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan FFT, bagi besaran magnitudo dengan N/2 (kecuali indeks 0 dibagi N), dan identifikasi puncak frekuensi utama. Rujukan: Burden, Faires, &amp; Burden (2016) §8.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 10.000 data getaran mesin, FFT mengekstrak spektrum ratusan kali lebih cepat daripada membangun matriks desain trigonometri manual. Latihan: cocokkan kembali Contoh 14B memakai `np.fft.rfft`.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan algoritma FFT *butterfly* detail dibahas pada Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup pendekatan basis periodik sebelum masuk ke spline penghalus Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menskalakan keluaran `fft` dengan faktor N atau 2/N saat membandingkan dengan satuan data asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pencocokan Spline Kubik Berhalus (Smoothing Splines)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi potong-potong mulus yang melonggarkan syarat interpolasi eksak demi memisahkan tren mulus dari derau.</p>
  <details>
  <summary><h3>A. Perbedaan spline interpolasi dan spline penghalus</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan terhadap interpolasi spline kubik pada Buku 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa spline interpolasi mengikuti derau sedangkan spline penghalus menyaringnya.</p>
  <h4>Poin bahasan</h4><p>Syarat s(x_i) = y_i (Buku 05) vs meminimalkan kombinasi galat kuadrat dan kelengkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>min_s ∑_{i=1}^n (y_i - s(x_i))^2 + λ ∫_a^b [s''(x)]^2 dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan spline interpolasi untuk profil CAD eksak bebas derau; gunakan spline penghalus untuk data eksperimen berderau. Rujukan: Heath (2018) §7.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Menginterpolasi kurva suhu yang mengandung derau ±0,5°C menghasilkan riak kecil palsu di setiap titik, sedangkan smoothing spline menarik satu tren halus. Latihan: identifikasi kondisi λ → 0 dan λ → ∞.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi tabel beda terbagi spline interpolasi tidak diulang dari Buku 05.</p>
  <h4>Keterkaitan</h4><p>Melengkapi regularisasi Ridge Bab 13 dengan regularisasi kelengkungan kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap smoothing spline pasti selalu melewati setiap titik data pengamatan.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi parameter penghalus λ dan kelengkungan</h3></summary>
  <p><strong>Catatan:</strong> Memahami dua ekstrem perilaku solusi saat parameter penalti λ digeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi bentuk kurva untuk λ sangat kecil, sedang, dan sangat besar.</p>
  <h4>Poin bahasan</h4><p>Limit λ → 0 menghasilkan spline interpolasi alami; limit λ → ∞ memaksa s''(x) = 0 (garis kuadrat terkecil linear!).</p>
  <h4>Definisi &amp; notasi</h4><p>s''(x) = 0 ⇔ s(x) = a + bx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari λ sedang, lalu evaluasi kehalusan kurva terhadap besar residu yang tersisa. Rujukan: Strang (2019) §III.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika data sebenarnya berupa garis lurus berderau, memilih λ besar justru menghasilkan garis OLS ideal dengan SSE minimum teoretis. Latihan: bandingkan hasil λ = 0,001, λ = 1, dan λ = 1.000 pada satu set data.</p>
  <h4>Batas Cakupan</h4><p>Teorema Hilbert space Reproducing Kernel (RKHS) tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4><p>Paralel langsung dengan pemilihan λ Ridge pada Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Memilih λ semata-mata agar tampilan grafik paling cantik tanpa memeriksa sisa pola pada residu.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan simpul (knots) dan spline regresi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus data berukuran besar dengan meletakkan simpul jauh lebih sedikit dari jumlah pengamatan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan smoothing spline (simpul di tiap x_i) dan regression spline (K simpul tetap).</p>
  <h4>Poin bahasan</h4><p>Fleksibilitas lokal tinggi di area perubahan curam; basis *truncated power* dan B-spline; kontrol derajat bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>B-spline kubik berjumlah K simpul interior memiliki K + 4 fungsi basis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan lebih banyak simpul di sekitar puncak atau belokan tajam, dan lebih jarang di area datar. Rujukan: Heath (2018) §7.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5.000 data sensor spektrum, memasang 12 simpul B-spline kubik memberi akurasi sebanding dengan jauh lebih cepat daripada 5.000 simpul penuh. Latihan: tentukan penempatan 4 simpul untuk kurva bertanjakan cepat di awal.</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma de Boor untuk evaluasi B-spline tingkat lanjut hanya diringkas.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan gagasan matriks desain Bab 6 dengan keluwesan potongan kubik.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan simpul terlalu banyak di segmen yang hampir kosong data sehingga matriks menjadi singular.</p>
  </details>
  <details>
  <summary><h3>D. Derajat bebas efektif dan kontrol kekakuan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ukuran yang mudah ditafsirkan untuk menilai seberapa lentur suatu spline penghalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tr(S_λ) sebagai padanan jumlah parameter p pada model polinomial.</p>
  <h4>Poin bahasan</h4><p>Matriks penghalus ŷ = S_λ y; rentang derajat bebas efektif 2 ≤ df_eff ≤ n.</p>
  <h4>Definisi &amp; notasi</h4><p>df_{eff}(λ) = tr(S_λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan df_eff untuk membandingkan kelenturan spline secara adil dengan polinomial berderajat d = df_eff - 1. Rujukan: Strang (2019) §III.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Smoothing spline dengan df_eff = 5 memiliki fleksibilitas setara polinomial derajat 4 tetapi jauh lebih stabil di tepi domain. Latihan: susun tabel perbandingan df_eff vs λ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Generalized Additive Models (GAM) multi-dimensi.</p>
  <h4>Keterkaitan</h4><p>Membantu perhitungan AIC/BIC deskriptif pada Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menilai kompleksitas smoothing spline hanya dari jumlah simpul mentah tanpa melihat penalti λ.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi profil fisik dan turunan yang lebih stabil</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kehalusan s'(x) dan s''(x) untuk mengestimasi kecepatan atau percepatan dari data posisi berderau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan smoothing spline sebelum melakukan diferensiasi numerik.</p>
  <h4>Poin bahasan</h4><p>Mengapa diferensiasi langsung beda hingga memperbesar derau; keunggulan memakai turunan analitik dari spline penghalus.</p>
  <h4>Definisi &amp; notasi</h4><p>v(t) ≈ s'(t); a(t) ≈ s''(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan `scipy.interpolate.UnivariateSpline` dengan parameter penghalus s, lalu panggil `.derivative()` untuk mendapatkan kurva laju. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila data posisi berderau ±1 cm, beda hingga Δy/Δt dengan Δt = 0,01 s memicu lonjakan kecepatan palsu ±1 m/s; smoothing spline meredam lonjakan itu drastis. Latihan: uji perbedaan turunan mentah vs spline pada data sinus berderau.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk data satu dimensi s(x) yang terurut rapi.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teknik pencocokan model sebelum memasuki diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung turunan kedua langsung dari data diskrit tanpa penghalusan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnostik Residu dan Perbandingan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan alat visual dan kuantitatif untuk mengaudit apakah pencocokan model menyisakan pola sistematis atau terlalu kompleks.</p>
  <details>
  <summary><h3>A. Analisis plot residu terhadap prediksi dan peubah bebas</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan plot residu sebagai instrumen diagnostik pertama yang wajib selalu diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pola residu acak sehat dari pola lengkung, kipas, dan autokorelasi.</p>
  <h4>Poin bahasan</h4><p>Pola lengkung U (kurang suku non-linear); pola kipas melebar (heteroskedastisitas → WLS); pola gelombang (suku periodik hilang).</p>
  <h4>Definisi &amp; notasi</h4><p>Plot pasangan (ŷ_i, r_i) dan (x_i, r_i) terhadap garis mendatar r = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa empat hal: sebaran merata di atas/bawah nol, lebar pita konstan, ketiadaan tren lengkung, dan ketiadaan titik jauh terpisah. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski R^2 = 0,98 pada pencocokan garis lurus terhadap y = x^2 untuk x ∈ [0, 10], plot residu segera memperlihatkan pola parabola jelas. Latihan: diagnosis tiga gambar pola residu hipotetis.</p>
  <h4>Batas Cakupan</h4><p>Uji statistik formal (Runs test, Shapiro-Wilk) dipelajari di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan pembedaan galat pengukuran vs spesifikasi dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Merasa puas hanya dengan melihat nilai R^2 tinggi tanpa membuka plot residu.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi pencilan dan titik pengungkit (leverage)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan titik menyimpang secara vertikal (outlier) dari titik ekstrem secara horizontal (high leverage).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai entri diagonal matriks proyeksi h_{ii} untuk menandai titik berpotensi menggeser garis.</p>
  <h4>Poin bahasan</h4><p>Residu terstandarisasi r_i / (RMSE·sqrt(1 - h_{ii})); ambang praktis leverage h_{ii} lebih besar dari 2p/n.</p>
  <h4>Definisi &amp; notasi</h4><p>h_{ii} = (X(X^T X)^{-1} X^T)_{ii}; ∑ h_{ii} = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai titik dengan leverage tinggi maupun residu besar, lalu lakukan uji sensitivitas (cocokkan ulang dengan/tanpa titik itu). Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 5 titik x = [1, 2, 3, 4, 5], rata-rata h_{ii} = 0,4; satu titik ekstrem di x = 20 langsung mendominasi h_{55} mendekati 0,95. Latihan: hitung pengaruh menggeser titik ekstrem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembuangan titik data hanya boleh dilakukan jika ada bukti kesalahan pengukuran yang terdokumentasi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan matriks proyeksi P dari Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua titik dengan nilai x jauh dari rata-rata pasti merupakan pencilan yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria perbandingan model: AIC dan BIC deskriptif</h3></summary>
  <p><strong>Catatan:</strong> Menghukum model yang terlalu banyak parameter agar perbandingan tetap adil meski ukuran SSE turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung versi kuadrat terkecil dari AIC dan BIC untuk memilih model berimbang.</p>
  <h4>Poin bahasan</h4><p>Konsep penalti kompleksitas; perbedaan penalti 2p (AIC) vs p·ln(n) (BIC); mengapa BIC lebih ketat pada n besar.</p>
  <h4>Definisi &amp; notasi</h4><p>AIC ≈ n·ln(SSE/n) + 2p; BIC ≈ n·ln(SSE/n) + p·ln(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai AIC/BIC hanya antar model yang dievaluasi pada data y dengan skala yang identik; pilih nilai terkecil. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Model A (p = 2, n = 20, SSE = 4,0) vs Model B (p = 5, n = 20, SSE = 3,5): AIC_A = -28,19, AIC_B = -24,86 → Model A unggul karena penurunan SSE tidak sepadan dengan 3 parameter tambahan. Latihan: hitung BIC keduanya.</p>
  <h4>Batas Cakupan</h4><p>Penurunan berbasis fungsi likelihood penuh dipelajari di Statistika Inferensial.</p>
  <h4>Keterkaitan</h4><p>Pelengkap evaluasi luar-sampel validasi silang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan AIC model pada y dengan AIC model pada ln(y) tanpa penyesuaian Jacobian.</p>
  </details>
  <details>
  <summary><h3>D. Kurva trade-off bias-varians dalam pencocokan model</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual mengapa model terlalu sederhana maupun terlalu rumit sama-sama buruk memprediksi data baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan posisi underfitting dan overfitting sepanjang sumbu kompleksitas model.</p>
  <h4>Poin bahasan</h4><p>Galat total = Bias^2 + Varians + Derau tak tereduksi; bentuk huruf U pada galat prediksi luar-sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>E[(y_baru - ŷ)^2] = Bias^2 + Var + σ^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan visualisasi galat latih (turun terus) vs galat uji (turun lalu naik) untuk menentukan kompleksitas optimal. Rujukan: Strang (2019) §VII.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis lurus pada data sinus memiliki bias tinggi tetapi varians rendah; polinomial derajat 15 memiliki bias rendah tetapi varians sangat tinggi. Latihan: petakan tiga kandidat model ke kuadran bias-varians.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai kerangka diagnostik terapan tanpa pembuktian teori pembelajaran VC.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan validasi silang pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan varians selalu dicapai dengan menambah parameter model.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi dan laporan diagnostik pencocokan</h3></summary>
  <p><strong>Catatan:</strong> Membakukan elemen minimal yang wajib menyertai hasil pencocokan model yang dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan satu halaman berisi spesifikasi, tabel galat, plot residu, dan batas penerapan.</p>
  <h4>Poin bahasan</h4><p>Parameter dengan satuan; minimal dua metrik galat (misal RMSE dan ||r||_∞); domain x sah untuk prediksi; alasan memilih kriteria.</p>
  <h4>Definisi &amp; notasi</h4><p>Format baku: Model → Kriteria → Hasil &amp; Galat → Diagnostik → Batas Domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan perbandingan minimal dua kandidat model sebelum menyimpulkan pilihan akhir. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan kalibrasi sensor suhu mencantumkan model, RMSE = 0,12°C, ||r||_∞ = 0,21°C, dan peringatan hanya sah untuk rentang 10°C-80°C. Latihan: tulis ringkasan diagnostik untuk Contoh 10B.</p>
  <h4>Batas Cakupan</h4><p>Format pelaporan proyek lintas bidang lengkap menjadi bagian dari Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar keluaran bagi studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hanya nilai persamaan y = a + bx tanpa informasi galat atau batas rentang x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Validasi Silang dan Evaluasi Galat Luar-Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mengukur kinerja nyata model pada data yang tidak ikut melatih parameter.</p>
  <details>
  <summary><h3>A. Pemisahan data latih dan uji (train-test split)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah evaluasi optimistis palsu dengan menyisihkan sebagian pengamatan khusus untuk pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan data secara benar dan menghitung RMSE luar-sampel.</p>
  <h4>Poin bahasan</h4><p>Proporsi umum 70/30 atau 80/20; pembagian acak untuk data independen vs pembagian berurutan waktu untuk deret waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>RMSE_{uji} = sqrt((1/n_{uji}) ∑_{i ∈ Uji} (y_i - ŷ_i)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan data uji dalam wadah terpisah, latih seluruh parameter dan pra-pemrosesan hanya pada data latih, baru uji sekali di akhir. Rujukan: Strang (2019) §VII.</p>
  <h4>Contoh &amp; latihan</h4><p>Model derajat 5 yang memberi RMSE latih 0,05 sering melonjak ke RMSE uji 1,80 sehingga langsung terbongkar mengalami overfitting. Latihan: bandingkan RMSE latih vs uji untuk d = 1, 2, 4.</p>
  <h4>Batas Cakupan</h4><p>Pada data sangat kecil (n kurang dari 15), pemisahan tunggal terlalu boros sehingga lebih baik memakai LOO (17C).</p>
  <h4>Keterkaitan</h4><p>Mencegah jebakan overfitting dari Bab 7B dan 13E.</p>
  <h4>Kesalahan umum</h4><p>Membagi data deret waktu secara acak sehingga model dapat 'mengintip' data masa depan.</p>
  </details>
  <details>
  <summary><h3>B. Validasi silang k-lipatan (k-fold cross-validation)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan seluruh data untuk latih maupun uji secara bergiliran agar estimasi galat lebih stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skor CV rata-rata dan memilih model maupun λ terbaik.</p>
  <h4>Poin bahasan</h4><p>Pembagian menjadi k bagian sama besar (lazim k = 5 atau 10); rata-rata dan simpangan baku galat antar-lipatan.</p>
  <h4>Definisi &amp; notasi</h4><p>CV_{(k)} = (1/k) ∑_{m=1}^k MSE_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi data menjadi k lipatan, ulangi k kali (1 uji, k-1 latih), catat RMSE tiap putaran, lalu pilih konfigurasi dengan rata-rata terendah. Rujukan: Strang (2019) §VII.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemilihan parameter Ridge λ di Contoh 13C, 5-fold CV sering menemukan λ sedang (bukan 0) yang memberikan galat uji terkecil. Latihan: buat diagram pembagian 5-fold untuk 25 titik data.</p>
  <h4>Batas Cakupan</h4><p>Penambahan beban komputasi k kali lipat dibanding satu kali pelatihan.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode baku penyetelan hyperparameter pada Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melakukan standardisasi seluruh data sebelum membagi lipatan sehingga terjadi kebocoran informasi.</p>
  </details>
  <details>
  <summary><h3>C. Leave-One-Out CV (LOOCV) untuk data kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus pintas aljabar cepat LOOCV khusus untuk kuadrat terkecil linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skor LOOCV hanya dari satu kali pencocokan memakai entri diagonal h_{ii}.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak tanpa melatih ulang n kali; keseimbangan bias rendah pada n kecil; kepekaan terhadap titik leverage ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>LOOCV = (1/n) ∑_{i=1}^n [r_i / (1 - h_{ii})]^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan model satu kali pada seluruh data, ambil residu r_i dan diagonal matriks proyeksi h_{ii}, lalu hitung rata-rata kuadrat rasio. Rujukan: Heath (2018) §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5 titik Contoh 5A, rumus pintas langsung memprediksi galat luar-sampel tiap titik yang dihapus tanpa menjalankan 5 regresi terpisah. Latihan: buktikan secara numerik pada satu titik yang benar-benar disisihkan.</p>
  <h4>Batas Cakupan</h4><p>Rumus pintas hanya berlaku persis untuk model linear (dan Ridge/smoothing spline tertentu), tidak untuk model non-linear umum.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali matriks proyeksi P dari Bab 6C dan 16B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik dengan h_{ii} mendekati 1 sehingga penyebut (1 - h_{ii}) membuat skor LOOCV meledak.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan kebocoran data (data leakage)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur halus masuknya informasi data uji ke dalam proses pelatihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit skrip pra-pemrosesan dan seleksi fitur agar bebas kebocoran.</p>
  <h4>Poin bahasan</h4><p>Penskalaan global, imputasi global, dan seleksi variabel di luar lipatan CV; disiplin *pipeline* tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap transformasi T hanya boleh di-*fit* pada himpunan Latih: T.fit(Latih) → T.transform(Uji).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua langkah (standardisasi, transformasi log, pemilihan basis, tuning λ) berada di dalam putaran CV. Rujukan: Strang (2019) §VII.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih 3 polinomial terbaik dari 20 kandidat memakai seluruh data lalu menjalankan CV pada 3 terpilih memberi kesan akurasi palsu terlalu tinggi. Latihan: perbaiki alur pseudokode yang bocor.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integritas evaluasi matematis di dalam pencocokan model.</p>
  <h4>Keterkaitan</h4><p>Menjaga validitas seluruh perbandingan model Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata dan simpangan baku seluruh data saat menguji Ridge dengan validasi silang.</p>
  </details>
  <details>
  <summary><h3>E. Memilih kriteria galat sesuai risiko keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus pemilihan kriteria dengan mengaitkan metrik matematis ke konsekuensi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan apakah keputusan akhir memprioritaskan L_1, L_2, L_∞, atau metrik asimetris.</p>
  <h4>Poin bahasan</h4><p>Contoh risiko finansial vs keselamatan fisik vs efisiensi energi; transparansi asumsi saat melapor ke pemangku kepentingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerugian keputusan = fungsi risiko terhadap residu r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah bahasa kerugian bisnis/rekayasa menjadi kriteria galat terukur sebelum membandingkan angka akhir model. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Prediksi daya puncak listrik lebih takut kurang prediksi (pemadaman) daripada lebih prediksi sehingga memerlukan penalti asimetris atau batas L_∞. Latihan: petakan kriteria ideal bagi 3 skenario industri.</p>
  <h4>Batas Cakupan</h4><p>Teori keputusan statistik Bayesian formal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 2-17 menuju alur kerja akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan RMSE secara otomatis untuk semua proyek tanpa berdiskusi tentang konsekuensi kesalahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Alur Kerja Lengkap Pencocokan Model dan Sintesis Kurikulum</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkai seluruh tahapan pencocokan model menjadi daftar periksa operasional, menguji studi kasus terpadu, dan menyiapkan transisi ke Buku 07.</p>
  <details>
  <summary><h3>A. Daftar periksa tujuh tahap pencocokan model</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan eksekusi ringkas dari data mentah hingga model siap divalidasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti alur 7 tahap secara runtut tanpa melewatkan audit numerik atau diagnostik.</p>
  <h4>Poin bahasan</h4><p>1) Eksplorasi &amp; skala data; 2) Kandidat model fisik; 3) Pemilihan kriteria galat; 4) Solver stabil (QR/SVD/LM); 5) Diagnostik residu; 6) Validasi silang; 7) Dokumentasi batas domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur terstruktur: Data → Kandidat → Kriteria → Solve → Audit → CV → Laporan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Centang setiap tahap sebelum mengklaim model layak dipakai pada keputusan nyata. Rujukan: Giordano, Fox, &amp; Horton (2014) Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan daftar periksa ini mencegah kesalahan klasik memasang garis lurus tanpa melihat plot residu atau memakai persamaan normal pada Vandermonde berkondisi buruk. Latihan: terapkan 7 tahap pada satu dataset publik.</p>
  <h4>Batas Cakupan</h4><p>Tahap validasi lapangan jangka panjang dan iterasi ulang dikaji penuh di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1-17 dalam satu protokol operasional.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung dari impor CSV ke pemanggilan fungsi regresi tanpa eksplorasi visual.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus terpadu: debit sungai dan laju pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara utuh beberapa kriteria dan model pada dua masalah klasik matematika terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan perbandingan model pangkat vs polinomial untuk debit sungai serta eksponensial linearisasi vs non-linear untuk pendinginan.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi nilai SSE, MAE, ||r||_∞, dan pemeriksaan pola residu pada skala asli; identifikasi pemenang berdasarkan parsimoni dan akurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = a·h^b (debit sungai); T(t) = T_s + A e^{-kt} (pendinginan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan kedua kasus dengan kode Python, bandingkan galat pada skala asli, dan tuliskan batas ekstrapolasi. Rujukan: Giordano, Fox, &amp; Horton (2014) §3.3-3.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data debit sungai, hukum pangkat 2 parameter mengalahkan garis lurus dan menyamai polinomial kubik dengan jauh lebih sedikit parameter. Latihan: ulangi perbandingan bila ada 1 pencilan banjir ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus multi-disiplin skala penuh ditempatkan pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5, 6, 11, 12, dan 16 dalam satu contoh nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih model hanya dari kesesuaian visual sekilas tanpa tabel perbandingan kuantitatif.</p>
  </details>
  <details>
  <summary><h3>C. Audit sepuluh jebakan umum pencocokan model</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi daftar periksa antipola paling sering muncul di tugas akademik maupun praktik industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan dan mengoreksi kesalahan metodologis pada laporan pencocokan pihak ketiga.</p>
  <h4>Poin bahasan</h4><p>Interpolasi data berderau; R^2 buta; overfitting polinomial; pengkuadratan bilangan kondisi; membandingkan RMSE beda skala; kebocoran CV; ekstrapolasi tanpa peringatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor audit mutu berdasarkan jumlah jebakan yang terdeteksi dan teratasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar ini untuk meninjau ulang hasil proyek sendiri sebelum dipublikasikan. Rujukan: Heath (2018) Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguji satu laporan fiktif yang sengaja menyisipkan perbandingan RMSE(ln y) vs RMSE(y) dan standardisasi sebelum split CV. Latihan: beri catatan koreksi teknis untuk setiap cacat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit etika data pribadi tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memperkuat sikap kritis sebelum memasuki tahap validasi di Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Memercayai keluaran otomatis perangkat lunak tanpa memeriksa asumsi matematis di baliknya.</p>
  </details>
  <details>
  <summary><h3>D. Peta alat komputasi modern (NumPy, SciPy)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemetaan fungsi komputasi standar terhadap tiap teknik dalam Buku 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih fungsi pustaka yang tepat untuk OLS, WLS, LP L_1/L_∞, Ridge, DFT, spline, dan non-linear.</p>
  <h4>Poin bahasan</h4><p>`np.linalg.lstsq` (SVD), `scipy.optimize.linprog` (L_1/L_∞), `scipy.optimize.curve_fit` / `least_squares` (LM), `np.fft.rfft` (Fourier), `UnivariateSpline` (penghalus).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi silang minimal dengan dua solver berbeda untuk masalah penting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan parameter toleransi dan penskalaan kolom selalu diatur eksplisit pada skrip produksi. Rujukan: Heath (2018) §3.4; Strang (2019) §I.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjalankan `np.linalg.lstsq` dan `scipy.linalg.qr` pada data Contoh 6B harus menghasilkan vektor θ̂ identik hingga 10^{-14}. Latihan: buat templat skrip perbandingan solver untuk arsip kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengoptimalan C++/CUDA untuk komputasi performa tinggi.</p>
  <h4>Keterkaitan</h4><p>Memastikan kesiapan implementasi sebelum berpindah ke validasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi polinomial derajat tinggi `np.polyfit` tanpa peringatan `RankWarning`.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 07 (Validasi Model, Ketepatan, dan Iterasi Perbaikan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana parameter dan diagnostik hasil Buku 06 diuji lebih lanjut di siklus pemodelan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan evaluasi pencocokan internal (Buku 06) dari validasi empiris eksternal dan iterasi perbaikan (Buku 07).</p>
  <h4>Poin bahasan</h4><p>Transisi dari 'seberapa baik kurva mengikuti data' ke 'apakah model akurat untuk prediksi baru di luar kondisi uji'; umpan balik revisi asumsi model.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran Buku 06 (model terpilih, parameter θ̂, profil residu, batas domain) menjadi masukan langsung Buku 07.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan paket diagnostik lengkap dari Bab 16E agar siap diuji terhadap data baru independen pada Buku 07. Rujukan: Giordano, Fox, &amp; Horton (2014) Bab 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Model pendinginan kopi yang lulus pencocokan di cangkir keramik harus diuji ulang pada gelas logam (Buku 07) sebelum dianggap berlaku umum. Latihan: rumuskan dua hipotesis uji lapangan baru dari model Contoh 18B.</p>
  <h4>Batas Cakupan</h4><p>Protokol iterasi perbaikan dan analisis sensitivitas menyeluruh berada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Mengunci kontinuitas kurikulum Rumpun 01. Fondasi dan Kerangka Pemodelan (Buku 01-08).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pekerjaan pemodelan sudah selesai sepenuhnya begitu pencocokan data historis menghasilkan R^2 tinggi.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Burden, Richard L., Faires, J. Douglas, &amp; Burden, Annette M. (2016).</strong> <em>Numerical Analysis</em> (Ed. 10). Boston: Cengage Learning. ISBN 978-1-305-25366-7. (Bab 8: <em>Approximation Theory</em> §8.1-§8.6).</li>
<li><strong>Giordano, Frank R., Fox, William P., &amp; Horton, Steven B. (2014).</strong> <em>A First Course in Mathematical Modeling</em> (Ed. 5). Boston: Cengage Learning. ISBN 978-1-285-05090-4. (Bab 3: <em>Model Fitting</em> §3.1-§3.4; Bab 4: <em>Experimental Modeling</em>).</li>
<li><strong>Heath, Michael T. (2018).</strong> <em>Scientific Computing: An Introductory Survey</em> (Rev. Ed. 2). Philadelphia: SIAM (<em>Classics in Applied Mathematics</em> CL80). ISBN 978-1-61197-557-4. DOI: 10.1137/1.9781611975581. (Bab 3: <em>Linear Least Squares</em>; Bab 6 §6.6; Bab 7 §7.4; Bab 12).</li>
<li><strong>Strang, Gilbert (2019).</strong> <em>Linear Algebra and Learning from Data</em>. Wellesley, MA: Wellesley-Cambridge Press. ISBN 978-0-692-19638-0. DOI: 10.1137/1.9780692196380. (Bagian I §I.7-§I.8; Bagian II §II.3; Bagian III §III.5; Bagian VI-VII).</li>
</ul>
