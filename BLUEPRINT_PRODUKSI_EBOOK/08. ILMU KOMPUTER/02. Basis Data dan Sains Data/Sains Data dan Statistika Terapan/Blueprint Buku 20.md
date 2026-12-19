<h1>Regresi: Linear, Logistic, dan Ridge</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 20.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Regresi (linear: OLS, residual; logistic: sigmoid; regularisasi: ridge, lasso, elastic net; multicollinearity; VIF); aplikasi (prediksi, scoring, risiko). TIDAK membahas machine learning (dibahas di Buku 06-11, rumpun Pembelajaran Mesin Klasik)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa statistika/ilmu data, analis data, dan praktisi yang sudah menguasai aljabar linear dasar, kalkulus turunan parsial, statistika deskriptif, dan pemrograman Python dasar.</p>

<h2>Daftar Bab Buku 20</h2>

<details>
<summary><h2>Bab 1: Fondasi Pemodelan Regresi dan Peta Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan peran regresi dalam statistika terapan, membedakan tujuan eksplanatori dan prediktif, serta membatasi cakupan buku agar tidak melebar ke algoritma pembelajaran mesin non-parametrik pada Buku 06-11.</p>

  <details>
  <summary><h3>A. Hakikat hubungan fungsional dan komponen galat acak</h3></summary>

  <p><strong>Brief:</strong> Hakikat hubungan fungsional dan komponen galat acak — Menjelaskan struktur umum model regresi Y = f(X) + epsilon beserta perbedaan komponen deterministik dan stokastik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Menjelaskan struktur umum model regresi Y = f(X) + epsilon beserta perbedaan komponen deterministik dan stokastik.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi sinyal dan derau; interpretasi galat reducible dan irreducible; beda korelasi dengan pemodelan arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y adalah variabel respons, X adalah vektor prediktor, f(X) adalah fungsi ekspektasi bersyarat E[Y|X], dan epsilon adalah suku galat acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) identifikasi tipe Y; (2) nyatakan E[Y|X] = f(X); (3) periksa sumber variasi epsilon; (4) ukur deviasi prediksi r = Y - f_hat(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model harga sewa menghasilkan f_hat(X) = Rp4.500.000/bulan dan harga aktual Rp4.850.000, maka galat observasi r = 4.850.000 - 4.500.000 = +Rp350.000. Latihan: Dari persamaan Y = 12 + 3X + e, hitung nilai E[Y|X=5] dan residual e jika observasi nyata bernilai Y = 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konsep dasar regresi parametrik; tidak membahas regresi non-parametrik atau pohon keputusan (Buku 06-11).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep korelasi pada Buku 19 dan menjadi fondasi bagi OLS di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai galat acak epsilon populasi yang tak teramati dengan residual sampel e.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Perbedaan regresi eksplanatori dan regresi prediktif</h3></summary>

  <p><strong>Brief:</strong> Perbedaan regresi eksplanatori dan regresi prediktif — Membedakan prioritas inferensi koefisien dari prioritas akurasi prediksi di luar sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Membedakan prioritas inferensi koefisien dari prioritas akurasi prediksi di luar sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Bias estimasi parameter; interpretasi kausal bersyarat; evaluasi RMSE/MAE pada data uji; trade-off interpretabilitas dan akurasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model eksplanatori mengutamakan estimasi beta_hat tak bias dan uji signifikansi; model prediktif mengutamakan minimisasi E[(Y - Y_hat)^2] pada observasi baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua kriteria: (a) p-value dan interval kepercayaan koefisien untuk penjelasan; (b) galat validasi silang untuk keputusan prediksi operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim risiko memilih model linear sederhana dengan RMSE validasi 0,42 karena koefisien wajib diaudit regulator dibanding model kompleks ber-RMSE 0,40. Latihan: Tentukan apakah target &#x27;memprediksi keterlambatan kirim&#x27; atau &#x27;mengukur efek diskon 10% terhadap omzet&#x27; bersifat prediktif atau eksplanatori, lalu sebutkan 1 metrik utama masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan pipeline MLOps produksi; fokus pada keputusan desain statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan penggunaan OLS di Bab 2-6 versus regularisasi di Bab 12-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih model hanya dari R^2 data latih tertinggi untuk tujuan kebijakan atau prediksi masa depan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>C. Taksonomi model: linear, logistik, dan teregularisasi</h3></summary>

  <p><strong>Brief:</strong> Taksonomi model: linear, logistik, dan teregularisasi — Memetakan pemilihan jenis regresi berdasarkan skala variabel respons dan kondisi matriks desain.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Memetakan pemilihan jenis regresi berdasarkan skala variabel respons dan kondisi matriks desain.</p>

  <h4>Poin bahasan</h4>
  <p>Respons kontinu vs biner; masalah multikolinearitas dan dimensi tinggi; penalti L2, L1, dan kombinasi Elastic Net.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Linear: Y kontinu dalam (-inf, +inf); Logistik: Y biner dalam {0, 1} melalui link logit; Ridge/Lasso/Elastic Net: penambahan penalti norm koefisien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan pemilihan: jika Y kontinu tanpa kolinearitas berat gunakan OLS; jika Y biner gunakan logistik; jika p besar atau VIF tinggi tambahkan penalti L2/L1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset gagal bayar (Y in {0,1}, n=10.000, p=25) diarahkan ke regresi logistik teregularisasi, bukan OLS biasa. Latihan: Klasifikasikan 3 kasus (estimasi harga rumah, peluang gagal bayar biner, dan regresi dengan 120 fitur berkorelasi pada n = 100) ke model linear, logistik, atau teregularisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas multinomial neural network, SVM, atau random forest (Buku 06-11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi untuk Bab 2-8 (linear), Bab 9-11 (logistik), dan Bab 12-15 (regularisasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan regresi linear OLS langsung untuk probabilitas biner sehingga menghasilkan prediksi di luar [0, 1].</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>D. Alur kerja pemodelan statistik yang dapat direproduksi</h3></summary>

  <p><strong>Brief:</strong> Alur kerja pemodelan statistik yang dapat direproduksi — Menyusun tahapan standar dari perumusan masalah hingga pelaporan asumsi dan keterbatasan model.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Menyusun tahapan standar dari perumusan masalah hingga pelaporan asumsi dan keterbatasan model.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian data latih-uji; pembersihan dan eksplorasi awal; estimasi parameter; diagnostik residual; validasi out-of-sample; dokumentasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set latih (train) dipakai untuk mengestimasi beta_hat dan transformasi; set uji (test) dikunci hingga evaluasi akhir guna mencegah kebocoran data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib: (1) split 80/20 atau 70/30; (2) fit scaler hanya pada train; (3) estimasi model; (4) audit residual/VIF; (5) evaluasi akhir pada test.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 1.000 baris data transaksi, 800 baris masuk set latih dan 200 baris masuk set uji; rata-rata normalisasi x dihitung murni dari 800 baris latih. Latihan: Susun urutan 5 tahap alur kerja pada dataset n = 1.000 agar standardisasi fitur tidak membocorkan informasi data uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi data warehouse (Buku 15) atau data quality pipeline (Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan fondasi statistik deskriptif dari Buku 18 sebagai langkah eksplorasi awal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dan simpangan baku standardisasi menggunakan seluruh dataset sebelum pemisahan train-test.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Penetapan batas domain dan etika penggunaan model skor</h3></summary>

  <p><strong>Brief:</strong> Penetapan batas domain dan etika penggunaan model skor — Menentukan batas validitas ekstrapolasi dan tanggung jawab audit pada keputusan berbasis skor regresi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Menentukan batas validitas ekstrapolasi dan tanggung jawab audit pada keputusan berbasis skor regresi.</p>

  <h4>Poin bahasan</h4>
  <p>Risiko ekstrapolasi di luar domain latih; transparansi variabel; potensi bias data historis; kewajiban dokumentasi asumsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrapolasi adalah penggunaan persamaan regresi untuk nilai prediktor x_0 di luar rentang minimum-maksimum sampel pelatihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit domain: (1) periksa min-max tiap prediktor; (2) tandai input baru di luar rentang; (3) laporkan ketidakpastian ekstra jika terpaksa diprediksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model biaya pengiriman yang dilatih untuk jarak 5-150 km ditandai berisiko saat dipakai memprediksi pengiriman 600 km tanpa validasi tambahan. Latihan: Sebuah model skor kredit menunjukkan rasio persetujuan 80% pada kelompok A dan 56% pada kelompok B; hitung disparitas rasio persetujuannya dan usulkan 1 langkah mitigasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi privasi data spesifik atau tata kelola hukum kecerdasan buatan secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan aplikasi credit scoring dan risiko pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan regresi linear tetap berlaku linier hingga nilai tak terhingga di luar rentang pengamatan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Regresi Linear Sederhana dan Metode Kuadrat Terkecil (OLS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menguji estimator kuadrat terkecil biasa (OLS) untuk satu prediktor kontinu beserta dekomposisi variasi total menjadi komponen terjelaskan dan residual.</p>

  <details>
  <summary><h3>A. Persamaan garis regresi dan interpretasi intersep serta kemiringan</h3></summary>

  <p><strong>Brief:</strong> Persamaan garis regresi dan interpretasi intersep serta kemiringan — Merumuskan model linear satu prediktor dan menafsirkan parameter secara kontekstual.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Merumuskan model linear satu prediktor dan menafsirkan parameter secara kontekstual.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk populasi dan sampel; makna beta_0 pada x=0; makna beta_1 sebagai laju perubahan bersyarat; kelayakan interpretasi intersep.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model populasi: Y_i = beta_0 + beta_1 * x_i + epsilon_i. Garis estimasi sampel: y_hat_i = b_0 + b_1 * x_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasikan b_1 sebagai rata-rata perubahan Y untuk setiap kenaikan 1 satuan x; periksa apakah x = 0 berada dalam domain data yang masuk akal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan y_hat = 120 + 8,5x (harga dalam jutaan rupiah, luas x dalam m^2) berarti setiap tambahan 10 m^2 menaikkan estimasi harga sebesar Rp85 juta. Latihan: Jika garis regresi harga (juta Rp) adalah Y_hat = 150 + 4,2X dengan X luas (m^2), hitung prediksi untuk X = 60 dan jelaskan arti koefisien 4,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu variabel prediktor numerik; perluasan multivariabel dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung dari kovarians dan rata-rata Buku 18 menuju formulasi garis terbaik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan intersep b_0 secara harfiah ketika nilai x = 0 mustahil secara fisik (misalnya luas rumah 0 m^2).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Penurunan estimator OLS melalui minimisasi RSS</h3></summary>

  <p><strong>Brief:</strong> Penurunan estimator OLS melalui minimisasi RSS — Menurunkan rumus tertutup b_1 dan b_0 dengan meminimalkan jumlah kuadrat residual.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Menurunkan rumus tertutup b_1 dan b_0 dengan meminimalkan jumlah kuadrat residual.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi objektif RSS(b_0, b_1); turunan parsial pertama; kondisi orde kedua; bentuk rasio kovarians terhadap varians sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RSS = sum_{i=1}^n (y_i - b_0 - b_1 x_i)^2; b_1 = S_xy / S_xx; b_0 = y_bar - b_1 * x_bar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung x_bar dan y_bar; (2) hitung S_xx = sum (x_i - x_bar)^2 dan S_xy = sum (x_i - x_bar)(y_i - y_bar); (3) hitung b_1 = S_xy / S_xx dan b_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan x_bar = 4, y_bar = 10, S_xx = 10, S_xy = 25, diperoleh b_1 = 25 / 10 = 2,5 dan b_0 = 10 - 2,5(4) = 0. Latihan: Diberikan pasangan (X,Y) = {(1,3),(2,5),(3,8)}; hitung S_xx, S_xy, b_1, dan b_0 dengan rumus OLS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi kuadrat terkecil terbobot (WLS) atau estimasi robust (M-estimator).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bentuk matriks normal equation pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi S_xy dengan S_yy alih-alih S_xx saat mengestimasi kemiringan regresi Y terhadap X.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi variasi: TSS, ESS, RSS, dan koefisien determinasi R^2</h3></summary>

  <p><strong>Brief:</strong> Dekomposisi variasi: TSS, ESS, RSS, dan koefisien determinasi R^2 — Mengukur proporsi variasi respons yang dijelaskan oleh model linear sederhana.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Mengukur proporsi variasi respons yang dijelaskan oleh model linear sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas TSS = ESS + RSS; interpretasi R^2; hubungan R^2 = r^2 pada regresi sederhana; batas R^2 sebagai ukuran kualitas tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TSS = sum (y_i - y_bar)^2, ESS = sum (y_hat_i - y_bar)^2, RSS = sum (y_i - y_hat_i)^2, dan R^2 = 1 - RSS / TSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung TSS dan RSS; (2) pastikan ESS = TSS - RSS; (3) hitung R^2 = ESS / TSS; (4) verifikasi 0 &lt;= R^2 &lt;= 1 (bila ada intersep).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika TSS = 400 dan RSS = 64, maka ESS = 400 - 64 = 336 dan R^2 = 336 / 400 = 0,84 (84% variasi Y dijelaskan oleh model). Latihan: Jika TSS = 400 dan RSS = 96, hitung ESS dan R^2 lalu jelaskan proporsi varians yang tidak dijelaskan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Adjusted R^2 untuk banyak prediktor ditempatkan pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan koefisien korelasi Pearson r dari Buku 19 dengan daya jelas model regresi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa R^2 tinggi otomatis membuktikan hubungan kausal atau model bebas bias.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>D. Standard error regresi (RSE) dan varians estimator parameter</h3></summary>

  <p><strong>Brief:</strong> Standard error regresi (RSE) dan varians estimator parameter — Menghitung ketepatan garis estimasi dan ketidakpastian baku dari b_0 serta b_1.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Menghitung ketepatan garis estimasi dan ketidakpastian baku dari b_0 serta b_1.</p>

  <h4>Poin bahasan</h4>
  <p>Residual standard error (s atau RSE); derajat bebas n - 2; rumus SE(b_1) dan SE(b_0); faktor penentu presisi estimasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RSE = sqrt(RSS / (n - 2)); SE(b_1) = RSE / sqrt(S_xx); SE(b_0) = RSE * sqrt(1/n + x_bar^2 / S_xx).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bagi RSS dengan df = n - 2 (syarat n &gt; 2); (2) akar hasil untuk RSE; (3) bagi dengan sqrt(S_xx) untuk memperoleh SE(b_1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n = 22, RSS = 80, dan S_xx = 100, diperoleh RSE = sqrt(80 / 20) = sqrt(4) = 2,0 dan SE(b_1) = 2,0 / sqrt(100) = 0,20. Latihan: Dengan n = 22 dan RSS = 180 pada regresi sederhana, hitung RSE dan tafsirkan besarnya galat tipikal prediksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi homoskedastisitas diperlukan agar rumus SE klasik valid; heteroskedastisitas dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi uji-t kemiringan dan interval kepercayaan pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan penyebut n atau n - 1 alih-alih n - 2 saat menghitung RSE regresi linear sederhana.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Sifat-sifat aljabar residual OLS pada model berintersep</h3></summary>

  <p><strong>Brief:</strong> Sifat-sifat aljabar residual OLS pada model berintersep — Memanfaatkan properti eksak residual sebagai pemeriksaan cepat akurasi komputasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Memanfaatkan properti eksak residual sebagai pemeriksaan cepat akurasi komputasi.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah residual nol; ortogonalitas terhadap x dan y_hat; garis regresi selalu melewati titik pusat (x_bar, y_bar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sum e_i = 0, sum (x_i * e_i) = 0, sum (y_hat_i * e_i) = 0, dan b_0 + b_1 * x_bar = y_bar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist verifikasi numerik pasca-estimasi: hitung sum e_i dan sum x_i * e_i; keduanya harus mendekati nol dalam toleransi pembulatan numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk residual e = [+1, -2, +1] pada x = [1, 2, 3], sum e_i = 0 dan sum x_i * e_i = 1(1) + 2(-2) + 3(1) = 0. Latihan: Jika residual 4 observasi pertama adalah [-2,1; 0,8; 1,5; -0,9], hitung residual ke-5 agar jumlah residual OLS sama dengan nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat sum e_i = 0 tidak lagi dijamin jika model dipaksa tanpa intersep (regresi melalui titik asal).</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan pemeriksaan manual maupun pengujian unit kode pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus intersep b_0 tanpa alasan fisik kuat sehingga memicu bias dan merusak interpretasi R^2 standar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Inferensi, Kecocokan, dan Prediksi Regresi Linear Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji signifikansi parameter kemiringan serta membangun interval kepercayaan bagi rata-rata respons dan interval prediksi bagi observasi baru.</p>

  <details>
  <summary><h3>A. Uji hipotesis t untuk koefisien kemiringan beta_1</h3></summary>

  <p><strong>Brief:</strong> Uji hipotesis t untuk koefisien kemiringan beta_1 — Menilai apakah hubungan linear antara prediktor dan respons berbeda nyata dari nol.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Menilai apakah hubungan linear antara prediktor dan respons berbeda nyata dari nol.</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis nol H0: beta_1 = 0; statistik uji t; derajat bebas n - 2; p-value dua sisi; signifikansi statistik vs praktis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t = (b_1 - beta_10) / SE(b_1) mengikuti distribusi t dengan df = n - 2 di bawah H0 ketika galat normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan H0: beta_1 = 0 dan alpha; (2) hitung t = b_1 / SE(b_1); (3) bandingkan |t| dengan t_{alpha/2, n-2} atau baca p-value.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b_1 = 0,60 dan SE(b_1) = 0,20 pada n = 22 (df = 20), maka t = 0,60 / 0,20 = 3,00; pada alpha = 0,05 (t_kritis = 2,086), H0 ditolak. Latihan: Untuk b_1 = 2,40 dan SE(b_1) = 0,80 pada n = 32 (df = 30), hitung statistik t dan putuskan apakah H0: beta_1 = 0 ditolak pada alpha = 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan galat independen dan berdistribusi mendekati normal untuk validitas eksak pada sampel kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan mekanisme uji-t dari Buku 19 langsung ke konteks parameter regresi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan efek bisnis besar hanya karena p-value kecil pada sampel berukuran sangat besar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>B. Interval kepercayaan untuk parameter b_0 dan b_1</h3></summary>

  <p><strong>Brief:</strong> Interval kepercayaan untuk parameter b_0 dan b_1 — Menghitung rentang nilai parameter populasi yang konsisten dengan data sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Menghitung rentang nilai parameter populasi yang konsisten dengan data sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Taraf kepercayaan 1 - alpha; nilai kritis t_{alpha/2, n-2}; margin error; kaitan dengan uji dua sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CI_{1-alpha}(beta_1) = b_1 +/- t_{alpha/2, n-2} * SE(b_1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih alpha (umumnya 0,05); (2) cari t_{0,025, n-2}; (3) hitung batas bawah dan atas; (4) periksa apakah nilai 0 termuat di dalamnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan b_1 = 2,50, SE(b_1) = 0,40, dan t_{0,025, 28} = 2,048, diperoleh CI 95% = 2,50 +/- 0,819 = [1,681; 3,319]. Latihan: Hitung interval kepercayaan 95% untuk beta_1 jika b_1 = 1,50, SE(b_1) = 0,40, dan t_kritis = 2,04.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interval Wald/t simetris; interval bootstrap tidak dibahas mendalam di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji hipotesis pada Subbab 3A dengan kuantifikasi ketidakpastian efek.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan interval kepercayaan 95% sebagai probabilitas 95% bahwa parameter populasi berpindah-pindah di dalam interval tersebut.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Interval kepercayaan rata-rata bersyarat E[Y|x_0]</h3></summary>

  <p><strong>Brief:</strong> Interval kepercayaan rata-rata bersyarat E[Y|x_0] — Mengestimasi ketidakpastian nilai rata-rata respons pada titik prediktor tertentu x_0.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Mengestimasi ketidakpastian nilai rata-rata respons pada titik prediktor tertentu x_0.</p>

  <h4>Poin bahasan</h4>
  <p>Posisi x_0 relatif terhadap x_bar; lebar minimum di pusat data; bentuk hiperbolik pita kepercayaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(y_hat_mean | x_0) = RSE * sqrt(1/n + (x_0 - x_bar)^2 / S_xx).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y_hat_0 = b_0 + b_1 * x_0, lalu bentuk interval y_hat_0 +/- t_{alpha/2, n-2} * SE(y_hat_mean | x_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 25, RSE = 4, S_xx = 100, x_bar = 10, dan x_0 = 15, SE = 4 * sqrt(1/25 + 25/100) = 4 * sqrt(0,29) = 2,154. Latihan: Pada x_0 = 10, diketahui y_hat = 50 dan SE(mean) = 1,8 dengan t_kritis = 2,0; hitung rentang interval kepercayaan 95% rata-rata bersyarat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk rata-rata subpopulasi pada x_0, bukan untuk satu individu baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap interval prediksi di Subbab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan interval kepercayaan rata-rata untuk menaksir rentang nilai satu observasi baru sehingga batas terlalu sempit.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>D. Interval prediksi untuk observasi individu baru Y_0</h3></summary>

  <p><strong>Brief:</strong> Interval prediksi untuk observasi individu baru Y_0 — Memperhitungkan variasi galat individu tambahan saat memprediksi satu kasus baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Memperhitungkan variasi galat individu tambahan saat memprediksi satu kasus baru.</p>

  <h4>Poin bahasan</h4>
  <p>Penambahan angka 1 di dalam akar; perbandingan lebar PI vs CI; dampak ukuran sampel besar terhadap batas bawah lebar PI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_pred(x_0) = RSE * sqrt(1 + 1/n + (x_0 - x_bar)^2 / S_xx).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung prediksi titik y_hat_0, hitung SE_pred dengan suku tambahan 1, lalu kalikan dengan t_{alpha/2, n-2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan parameter sama seperti Subbab 3C (n=25, RSE=4, S_xx=100, x_0=15), SE_pred = 4 * sqrt(1 + 0,04 + 0,25) = 4 * sqrt(1,29) = 4,543. Latihan: Jika RSE = 6,0 dan SE(mean) = 1,8, hitung SE(pred) dan bandingkan lebarnya terhadap interval kepercayaan rata-rata pada tingkat 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat peka terhadap pelanggaran normalitas dan heteroskedastisitas pada ekor distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ketidakpastian analitik ke kebutuhan rentang skor risiko di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap penambahan sampel menjadi jutaan baris dapat mempersempit lebar interval prediksi hingga mendekati nol.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Uji F global dan kesetaraan F = t^2 pada regresi sederhana</h3></summary>

  <p><strong>Brief:</strong> Uji F global dan kesetaraan F = t^2 pada regresi sederhana — Menguji signifikansi model secara keseluruhan menggunakan tabel ANOVA regresi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Menguji signifikansi model secara keseluruhan menggunakan tabel ANOVA regresi.</p>

  <h4>Poin bahasan</h4>
  <p>Statistik F dari rasio MSR/MSE; hubungan eksak F_{1, n-2} = t_{n-2}^2; interpretasi praktis pada satu prediktor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MSR = ESS / 1; MSE = RSS / (n - 2); F = MSR / MSE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ANOVA satu prediktor, hitung F = ESS / (RSS / (n - 2)), dan verifikasi F sama dengan kuadrat statistik t kemiringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ESS = 36, RSS = 80, dan n = 22 (df_res = 20), maka MSR = 36, MSE = 4, F = 9,00, tepat sama dengan t = 3,00 yang dikuadratkan. Latihan: Sebuah regresi sederhana menghasilkan t = 3,50 untuk beta_1; hitung nilai F global yang ekuivalen dan sebutkan derajat bebasnya (df1, df2).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada regresi berganda (Bab 4), uji F global tidak lagi sama dengan kuadrat uji-t parsial tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani ANOVA dari Buku 19 menuju uji global regresi berganda di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap uji F signifikan pada regresi sederhana memberikan informasi baru di luar uji-t kemiringan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Regresi Linear Berganda dan Formulasi Matriks</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas regresi ke p prediktor secara simultan menggunakan aljabar matriks, menjelaskan efek parsial ceteris paribus, dan mengenalkan Adjusted R^2.</p>

  <details>
  <summary><h3>A. Model linear berganda dan makna koefisien parsial</h3></summary>

  <p><strong>Brief:</strong> Model linear berganda dan makna koefisien parsial — Merumuskan model dengan banyak prediktor dan menafsirkan setiap beta_j dengan prinsip ceteris paribus.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Merumuskan model dengan banyak prediktor dan menafsirkan setiap beta_j dengan prinsip ceteris paribus.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan Y = beta_0 + beta_1 x_1 + ... + beta_p x_p + epsilon; kontrol terhadap variabel pengganggu; perbandingan efek marginal vs parsial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_j menyatakan perubahan rata-rata Y per kenaikan 1 satuan x_j dengan seluruh prediktor lain dipertahankan konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi variabel kontrol relevan; (2) estimasi model penuh; (3) tafsirkan setiap b_j dalam konteks seluruh prediktor lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model penjualan = 50 + 4,2(iklan_digital) + 1,8(diskon) menyatakan kenaikan 1 unit iklan digital menaikkan rata-rata penjualan 4,2 unit saat diskon tetap. Latihan: Pada model Y_hat = 20 + 3,0X_1 - 1,2X_2, hitung perubahan prediksi jika X_1 naik 4 unit sementara X_2 naik 2 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kausalitas penuh jika terdapat variabel perancu penting yang belum teramati (omitted variable bias).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2 ke kondisi nyata multivariabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b_j seolah-olah prediktor lain boleh ikut berubah saat x_j diubah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>B. Notasi matriks, normal equation, dan syarat keterbalikan</h3></summary>

  <p><strong>Brief:</strong> Notasi matriks, normal equation, dan syarat keterbalikan — Menyajikan estimator OLS dalam bentuk matriks vektor yang ringkas dan umum.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Menyajikan estimator OLS dalam bentuk matriks vektor yang ringkas dan umum.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks desain X berukuran n x (p+1); vektor y dan beta; proyeksi ortogonal hat matrix H; syarat X^T X invertibel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_hat = (X^T X)^{-1} X^T y; y_hat = X beta_hat = H y dengan H = X (X^T X)^{-1} X^T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) pastikan rank kolom X = p + 1; (2) pastikan n &gt; p + 1; (3) hitung kondisi matriks (condition number) sebelum inversi langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X^T X = [[4, 0], [0, 2]] dan X^T y = [8, 6]^T, maka beta_hat = [8/4, 6/2]^T = [2, 3]^T. Latihan: Diberikan matriks X berukuran 100 x 5 (termasuk kolom konstanta), tentukan dimensi X^T X, X^T y, dan vektor koefisien beta_hat.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam praktik komputasi, dekomposisi QR atau SVD digunakan alih-alih menginverskan (X^T X) secara eksplisit demi kestabilan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi formula Ridge (X^T X + lambda I)^{-1} X^T y pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan invers matriks (X^T X)^{-1} secara naif pada komputer saat kolom-kolom X hampir kolinear.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Uji F global dan uji F parsial (nested models)</h3></summary>

  <p><strong>Brief:</strong> Uji F global dan uji F parsial (nested models) — Menguji apakah seluruh prediktor atau sekelompok prediktor memberi tambahan daya jelas yang bermakna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Menguji apakah seluruh prediktor atau sekelompok prediktor memberi tambahan daya jelas yang bermakna.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan model penuh vs model tereduksi; selisih RSS; derajat bebas q dan n - p - 1; uji blok variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F = ((RSS_red - RSS_full) / q) / (RSS_full / (n - p - 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) fit model tereduksi tanpa q variabel; (2) fit model penuh; (3) hitung pengurangan RSS dibagi q; (4) bagi dengan MSE model penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 100, p = 5, q = 2, RSS_red = 260, dan RSS_full = 235: numerator = (260 - 235)/2 = 12,5; MSE = 235/94 = 2,5; F = 12,5 / 2,5 = 5,00. Latihan: Model tereduksi (p_r = 2) punya RSS = 520 dan model penuh (p_f = 5) punya RSS = 460 dengan n = 66; hitung statistik F parsial.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid jika model tereduksi benar-benar bersarang (subset) di dalam model penuh pada sampel yang identik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji-t individual dalam pemilihan variabel pada model berganda.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua model berbeda dataset menggunakan uji F parsial.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>D. Adjusted R^2, AIC, dan BIC untuk perbandingan model</h3></summary>

  <p><strong>Brief:</strong> Adjusted R^2, AIC, dan BIC untuk perbandingan model — Memilih kompleksitas model yang seimbang antara kecocokan dan jumlah parameter.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Memilih kompleksitas model yang seimbang antara kecocokan dan jumlah parameter.</p>

  <h4>Poin bahasan</h4>
  <p>Kelemahan R^2 monotonik naik; penalti derajat bebas pada Adjusted R^2; kriteria informasi AIC dan BIC berbasis log-likelihood.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R^2_adj = 1 - (1 - R^2) * (n - 1) / (n - p - 1); AIC = 2k - 2 ln(L); BIC = k ln(n) - 2 ln(L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan model pada dataset yang sama: pilih R^2_adj lebih tinggi atau AIC/BIC lebih rendah; catat BIC menghukum kompleksitas lebih berat saat n &gt; 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model dengan n = 50, p = 4, R^2 = 0,80 menghasilkan R^2_adj = 1 - (0,20 * 49 / 45) = 1 - 0,2178 = 0,7822. Latihan: Bandingkan Model A (R^2 = 0,72; p = 3) dan Model B (R^2 = 0,73; p = 10) pada n = 50 dengan menghitung Adjusted R^2 keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>AIC dan BIC hanya valid untuk perbandingan antar-model yang memiliki variabel respons Y dan transformasi yang identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi penalti kompleksitas sebelum masuk ke regularisasi Bab 12-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih model dengan AIC terkecil tetapi membandingkan model pada Y asli dengan model pada log(Y) tanpa koreksi Jacobian.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>E. Bias variabel terlewat (omitted variable bias)</h3></summary>

  <p><strong>Brief:</strong> Bias variabel terlewat (omitted variable bias) — Menganalisis arah dan besar bias koefisien ketika prediktor relevan dikeluarkan dari model.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Menganalisis arah dan besar bias koefisien ketika prediktor relevan dikeluarkan dari model.</p>

  <h4>Poin bahasan</h4>
  <p>Dua syarat munculnya bias; rumus bias pada kasus dua prediktor; perbedaan efek akibat korelasi positif vs negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika model benar Y = beta_0 + beta_1 x_1 + beta_2 x_2 + u, namun x_2 dihilangkan, maka E[b_1] = beta_1 + beta_2 * delta_12 dengan delta_12 = Cov(x_1, x_2)/Var(x_1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tanda bias: kalikan tanda dugaan beta_2 dengan tanda korelasi antara x_1 dan x_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika beta_2 = +3,0 dan delta_12 = +0,5, maka bias yang merembes ke estimasi b_1 adalah +3,0 * 0,5 = +1,5 (overestimasi). Latihan: Jika beta_2 &gt; 0 dan korelasi antara X_1 dan X_2 bernilai negatif, tentukan arah bias koefisien X_1 ketika X_2 dihilangkan dari model.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode variabel instrumen (IV) atau regresi panel ekonometrika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kewaspadaan interpretasi kausal pada studi kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan prediktor penting hanya karena p-value-nya sedikit di atas 0,05 tanpa memeriksa dampaknya pada koefisien lain.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Prediktor Kategorikal, Interaksi, dan Transformasi Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memasukkan variabel kualitatif, menangkap efek sinergis lewat suku interaksi, serta memodelkan kelengkungan ringan tanpa meninggalkan kerangka linear parameter.</p>

  <details>
  <summary><h3>A. Pengodean dummy dan penghindaran jebakan dummy</h3></summary>

  <p><strong>Brief:</strong> Pengodean dummy dan penghindaran jebakan dummy — Mewakili variabel kategorikal berkategori k secara tepat menggunakan k - 1 indikator biner.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Mewakili variabel kategorikal berkategori k secara tepat menggunakan k - 1 indikator biner.</p>

  <h4>Poin bahasan</h4>
  <p>Kategori referensi (baseline); dummy variable trap; interpretasi pergeseran intersep antar-kelompok; skema one-hot pada regularisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kategori berlevel k dikodekan menjadi k - 1 variabel dummy d_j in {0, 1}; intersep mewakili rata-rata kelompok referensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih baseline yang bermakna; (2) bentuk k - 1 kolom dummy; (3) pastikan tidak ada kolinearitas eksak dengan kolom konstanta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk variabel wilayah (Barat, Tengah, Timur), jadikan Barat baseline; koefisien d_Tengah = +12 berarti rata-rata Tengah 12 unit di atas Barat. Latihan: Untuk variabel &#x27;wilayah&#x27; dengan 4 kategori (Barat, Tengah, Timur, Utara), berapa banyak kolom dummy yang dibutuhkan pada model berintersep dan jelaskan maknanya jika seluruh dummy bernilai 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada model Ridge/Lasso (Bab 13-14), seluruh k kolom sering dipertahankan karena penalti menghilangkan singularitas, tetapi penafsiran tetap bergantung baseline.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pra-pemrosesan sebelum implementasi Python di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh k kolom dummy bersama intersep ke OLS tanpa Regularisasi sehingga memicu singularitas matriks.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>B. Suku interaksi antara prediktor numerik dan kategorikal</h3></summary>

  <p><strong>Brief:</strong> Suku interaksi antara prediktor numerik dan kategorikal — Memungkinkan kemiringan garis regresi berbeda antar-kelompok kategorikal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Memungkinkan kemiringan garis regresi berbeda antar-kelompok kategorikal.</p>

  <h4>Poin bahasan</h4>
  <p>Model sejajar vs model berbeda kemiringan; prinsip hierarki (menjaga main effects); uji signifikansi interaksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y = beta_0 + beta_1 x + beta_2 d + beta_3 (x * d) + epsilon; kemiringan kelompok d=0 adalah beta_1, kelompok d=1 adalah beta_1 + beta_3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) selalu sertakan x dan d sebagai efek utama; (2) tambahkan x*d; (3) uji H0: beta_3 = 0 untuk memutuskan apakah kemiringan berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model = 10 + 2x + 5d + 1,5(x*d), maka saat d=1 persamaannya menjadi 15 + 3,5x (intersep naik 5, kemiringan naik 1,5). Latihan: Pada Y_hat = 10 + 2X + 4D + 1,5(X*D), hitung kemiringan garis terhadap X saat D = 0 dan saat D = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari menambah interaksi orde tinggi yang tidak didukung teori karena cepat menghabiskan derajat bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan analisis kelompok dari ANOVA Buku 19 ke dalam regresi kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku interaksi x*d sambil membuang efek utama x atau d sehingga interpretasi menjadi bias.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Interaksi dua prediktor numerik dan pemusatan rata-rata</h3></summary>

  <p><strong>Brief:</strong> Interaksi dua prediktor numerik dan pemusatan rata-rata — Mengukur efek sinergis dua variabel kontinu dan mereduksi kolinearitas artifisial akibat perkalian.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Mengukur efek sinergis dua variabel kontinu dan mereduksi kolinearitas artifisial akibat perkalian.</p>

  <h4>Poin bahasan</h4>
  <p>Makna efek marginal bergantung nilai variabel pasangan; keuntungan mean-centering; pembacaan koefisien pada titik rata-rata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_c = x - x_bar; model Y = beta_0 + beta_1 x_{1c} + beta_2 x_{2c} + beta_3 (x_{1c} * x_{2c}) + epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kurangkan rata-rata masing-masing prediktor; (2) bentuk suku perkalian dari variabel terpusat; (3) evaluasi efek marginal dY/dx_1 = b_1 + b_3 x_{2c}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b_1 = 2,0 dan b_3 = 0,5, maka pada x_{2c} = +4, efek marginal x_1 adalah 2,0 + 0,5(4) = 4,0. Latihan: Ubah X_1 = [10, 20, 30] menjadi X_1 terpusat (X_1 - rata-rata) dan jelaskan bagaimana pemusatan mengubah interpretasi koefisien utama pada suku interaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Mean-centering memperbaiki stabilitas interpretasi dan VIF artifisial, tetapi tidak mengubah nilai prediksi y_hat atau nilai p interaksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan mitigasi multikolinearitas pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b_1 sebagai efek utama umum padahal tanpa centering b_1 hanya berlaku saat x_2 = 0.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Transformasi logaritma pada respons dan prediktor</h3></summary>

  <p><strong>Brief:</strong> Transformasi logaritma pada respons dan prediktor — Menafsirkan model log-linear, linear-log, dan log-log untuk hubungan persentase serta elastisitas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Menafsirkan model log-linear, linear-log, dan log-log untuk hubungan persentase serta elastisitas.</p>

  <h4>Poin bahasan</h4>
  <p>Penyesuaian skewness positif; syarat nilai positif ketat; perkiraan persentase vs rumus eksak exp(b) - 1; koreksi prediksi balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Log-log: ln(Y) = beta_0 + beta_1 ln(X) + epsilon (elastisitas); Log-linear: ln(Y) = beta_0 + beta_1 X + epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus eksak perubahan persen untuk log-linear: %Delta Y = 100 * (exp(beta_1) - 1) ketika |beta_1| &gt; 0,10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koefisien log-linear b_1 = 0,20, maka kenaikan 1 unit X menaikkan Y sebesar 100 * (exp(0,20) - 1) = 100 * (1,2214 - 1) = 22,14% (bukan 20%). Latihan: Pada model log(Y) = 3,0 + 0,04X, hitung perkiraan persentase kenaikan Y ketika X naik 5 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi log tidak berlaku untuk nilai nol atau negatif tanpa penanganan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pemahaman skewness dari Buku 18 untuk memperbaiki pelanggaran linearitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan approksimasi 100*beta_1% secara kasar ketika beta_1 bernilai besar (misalnya 0,50) sehingga meleset jauh dari nilai eksak 64,87%.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Regresi polinomial derajat rendah dalam kerangka linear</h3></summary>

  <p><strong>Brief:</strong> Regresi polinomial derajat rendah dalam kerangka linear — Menangkap pola lengkung kuadratik atau kubik menggunakan basis pangkat prediktor.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Menangkap pola lengkung kuadratik atau kubik menggunakan basis pangkat prediktor.</p>

  <h4>Poin bahasan</h4>
  <p>Linear dalam parameter vs non-linear dalam variabel; pemusatan sebelum pengkuadratan; risiko osilasi ujung (Runge phenomenon).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y = beta_0 + beta_1 x_c + beta_2 x_c^2 + epsilon; titik ekstrem berada pada x_c* = -beta_1 / (2 * beta_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan polinomial derajat 2 atau 3 yang terpusat; periksa pola residual dan hindari ekstrapolasi di luar batas sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika y_hat = 10 + 8x - 0,5x^2, maka turunan pertama 8 - x = 0 memberikan puncak prediksi di x* = 8 dengan y_hat = 10 + 64 - 32 = 42. Latihan: Untuk Y_hat = 5 + 8X - 0,5X^2, tentukan titik puncak X* tempat prediksi mencapai nilai maksimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Spline kompleks, GAM, dan kernel regression berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi solusi cepat saat diagnostik residual Bab 6 menunjukkan pola lengkung parabola.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan derajat polinomial hingga 8 atau 10 sehingga model menghafal derau sampel (overfitting).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Diagnostik Residual dan Asumsi Gauss-Markov</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit validitas inferensi OLS melalui empat asumsi utama: linearitas, independensi galat, homoskedastisitas, dan normalitas residual.</p>

  <details>
  <summary><h3>A. Asumsi Gauss-Markov dan sifat BLUE estimator OLS</h3></summary>

  <p><strong>Brief:</strong> Asumsi Gauss-Markov dan sifat BLUE estimator OLS — Menjelaskan kondisi yang menjamin OLS menjadi estimator linear tak bias terbaik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Menjelaskan kondisi yang menjamin OLS menjadi estimator linear tak bias terbaik.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspektasi galat nol; eksogenitas ketat; varians konstan (homoskedastisitas); tidak ada autokorelasi; tidak ada kolinearitas sempurna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah asumsi Gauss-Markov, Var(beta_hat_OLS) &lt;= Var(beta_tilde) untuk setiap estimator linear tak bias lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit setiap asumsi satu per satu sebelum mengandalkan p-value atau interval kepercayaan standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika varians galat seragam sigma^2 = 9 pada seluruh level X, estimator OLS memiliki varians minimum dibanding estimator linear tak bias alternatif. Latihan: Sebutkan 1 pelanggaran asumsi Gauss-Markov yang membuat estimator OLS tetap tak bias namun tidak lagi memiliki varians minimum (tidak BLUE).</p>

  <h4>Batas Cakupan</h4>
  <p>Normalitas tidak diperlukan untuk sifat BLUE, tetapi diperlukan untuk validitas eksak uji-t dan uji-F sampel kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka teori pemersatu untuk seluruh uji diagnostik pada Bab 6-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa tanpa asumsi normalitas estimator OLS menjadi bias.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>B. Analisis pola residual vs nilai prediksi (linearitas)</h3></summary>

  <p><strong>Brief:</strong> Analisis pola residual vs nilai prediksi (linearitas) — Mendeteksi ketidaksesuaian spesifikasi fungsi melalui grafik residual terhadap y_hat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Mendeteksi ketidaksesuaian spesifikasi fungsi melalui grafik residual terhadap y_hat.</p>

  <h4>Poin bahasan</h4>
  <p>Pita acak simetris di sekitar nol; pola kurva U atau S; tanda interaksi terlewat; penggunaan residual terstandardisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e_i = y_i - y_hat_i; pola ideal menunjukkan E[e_i | y_hat_i] = 0 secara konstan sepanjang rentang prediksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) plot e_i pada sumbu Y dan y_hat_i pada sumbu X; (2) tambahkan garis nol dan kurva penghalus tren; (3) jika melengkung, coba transformasi atau suku kuadratik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Residual rata-rata positif di ujung kiri dan kanan (+5) namun negatif di tengah (-6) mengindikasikan hubungan kuadratik yang belum dimodelkan. Latihan: Jika residual untuk X rendah negatif, X menengah positif, dan X tinggi negatif (n = 50), diagnosis pola non-linearitas dan usulkan 1 transformasi fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian non-parametrik kernel secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan keputusan transformasi ke Subbab 5D dan 5E.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka R^2 tanpa pernah memplot grafik residual terhadap nilai prediksi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Heteroskedastisitas: deteksi dan standard error robust</h3></summary>

  <p><strong>Brief:</strong> Heteroskedastisitas: deteksi dan standard error robust — Mengenali varians galat yang tidak konstan dan memperbaikinya dengan kovarians HC.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Mengenali varians galat yang tidak konstan dan memperbaikinya dengan kovarians HC.</p>

  <h4>Poin bahasan</h4>
  <p>Pola corong (fan shape); uji Breusch-Pagan atau White; dampak pada SE dan p-value; estimator robust HC0-HC3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Heteroskedastisitas terjadi ketika Var(epsilon_i | X_i) = sigma_i^2 berbeda antar-observasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa pola corong di plot residual; (2) jalankan uji Breusch-Pagan; (3) bila p &lt; 0,05, gunakan standard error robust (misalnya HC3 di statsmodels).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model pendapatan vs tabungan, deviasi residual melonjak dari Rp200.000 di pendapatan rendah menjadi Rp3.000.000 di pendapatan tinggi, sehingga SE klasik terlalu sempit. Latihan: Jika varians residual naik dari 4 pada prediksi rendah menjadi 36 pada prediksi tinggi, jelaskan dampaknya pada p-value OLS biasa dan usulkan jenis standard error pengganti.</p>

  <h4>Batas Cakupan</h4>
  <p>Heteroskedastisitas tidak membuat b_hat bias, tetapi merusak validitas uji-t/F standar jika tidak dikoreksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan opsi cov_type=&#x27;HC3&#x27; di statsmodels pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah atau membuang data ekstrem pendapatan hanya demi menghilangkan tampilan pola corong.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>D. Normalitas residual dan pembacaan plot Q-Q</h3></summary>

  <p><strong>Brief:</strong> Normalitas residual dan pembacaan plot Q-Q — Memeriksa kelayakan asumsi normalitas galat bagi uji hipotesis dan interval prediksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Memeriksa kelayakan asumsi normalitas galat bagi uji hipotesis dan interval prediksi.</p>

  <h4>Poin bahasan</h4>
  <p>Plot kuantil-kuantil (Q-Q plot); ekor berat vs skewness; uji Shapiro-Wilk/Jarque-Bera; peran Teorema Limit Pusat pada sampel besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Residual e_i mengikuti garis diagonal y = x pada Q-Q plot jika distribusi sampel mendekati Normal(0, s^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa histogram dan Q-Q plot secara visual sebelum bergantung pada uji formal yang terlalu sensitif pada sampel besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika titik kuantil kanan atas berada jauh di atas garis diagonal, maka distribusi residual menceng kanan (ekor kanan berat) sehingga interval prediksi simetris berisiko bias. Latihan: Misalkan plot Q-Q residual pada n = 40 menunjukkan ekor kanan jauh di atas garis diagonal; tentukan arah kemiringan (skewness) dan 1 uji formal normalitas yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Yang wajib diperiksa adalah normalitas residual, bukan normalitas variabel mentah X atau Y.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pengetahuan skewness dan kurtosis dari Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak model OLS hanya karena variabel prediktor X tidak berdistribusi normal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>E. Autokorelasi residual dan statistik Durbin-Watson</h3></summary>

  <p><strong>Brief:</strong> Autokorelasi residual dan statistik Durbin-Watson — Mendeteksi ketergantungan serial antar-residual pada data berurutan waktu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Mendeteksi ketergantungan serial antar-residual pada data berurutan waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep korelasi lag-1 rho_1; statistik Durbin-Watson DW in [0, 4]; nilai acuan sekitar 2; bahaya pada SE terlalu kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DW = sum_{t=2}^n (e_t - e_{t-1})^2 / sum_{t=1}^n e_t^2; kira-kira DW approx 2 * (1 - rho_1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan data terurut kronologis; (2) hitung DW; (3) DW jauh di bawah 2 menandakan autokorelasi positif, jauh di atas 2 negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi residual lag-1 sebesar rho_1 = 0,60, maka perkiraan Durbin-Watson adalah DW approx 2 * (1 - 0,60) = 0,80 (peringatan autokorelasi positif kuat). Latihan: Dari statistik Durbin-Watson DW = 0,48 pada deret waktu bulanan (n = 60), hitung pendekatan korelasi lag-1 (rho_hat ≈ 1 - DW/2) dan tafsirkan arahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan deret waktu ARIMA/SARIMAX berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pemeriksaan wajib bila data memiliki indeks waktu pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan atau menafsirkan uji Durbin-Watson pada data lintas-seksi (cross-sectional) yang urutannya acak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Observasi Berpengaruh, Leverage, dan Outlier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memisahkan titik ekstrem pada ruang respons (outlier), ekstrem pada ruang prediktor (high leverage), dan titik yang benar-benar menggeser garis estimasi (influential points).</p>

  <details>
  <summary><h3>A. Outlier respons vs residual terstudentisasi</h3></summary>

  <p><strong>Brief:</strong> Outlier respons vs residual terstudentisasi — Mengukur seberapa jauh suatu observasi menyimpang pada sumbu respons dengan skala baku.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Mengukur seberapa jauh suatu observasi menyimpang pada sumbu respons dengan skala baku.</p>

  <h4>Poin bahasan</h4>
  <p>Residual mentah vs residual terstandardisasi vs studentized deleted residual; ambang batas |r_i| &gt; 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r_i = e_i / (RSE * sqrt(1 - h_ii)), dengan h_ii adalah elemen diagonal hat matrix H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung residual terstudentisasi untuk semua baris; tandai pengamatan dengan |r_i| &gt; 3 sebagai kandidat outlier respons untuk ditinjau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika e_i = 9,0, RSE = 2,5, dan h_ii = 0,19, maka r_i = 9,0 / (2,5 * sqrt(0,81)) = 9,0 / (2,5 * 0,9) = +4,00 (outlier kuat). Latihan: Jika observasi ke-15 memiliki residual terstudentisasi t_i = 3,8 pada n = 80, tentukan apakah observasi tersebut layak ditandai sebagai outlier respons.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak otomatis membuang outlier tanpa verifikasi kualitas data atau sebab fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi diagnostik Bab 6 dengan fokus pada observasi individual.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan residual mentah tanpa membagi faktor sqrt(1 - h_ii) sehingga titik ekstrem di tepi X terlihat kecil palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>B. Leverage melalui diagonal hat matrix h_ii</h3></summary>

  <p><strong>Brief:</strong> Leverage melalui diagonal hat matrix h_ii — Mengidentifikasi titik yang letaknya jauh dari pusat ruang prediktor.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Mengidentifikasi titik yang letaknya jauh dari pusat ruang prediktor.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat 1/n &lt;= h_ii &lt;= 1 dan sum h_ii = p + 1; ambang praktis 2(p+1)/n atau 3(p+1)/n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regresi sederhana: h_ii = 1/n + (x_i - x_bar)^2 / S_xx; rata-rata leverage h_bar = (p + 1) / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung diagonal matriks H = X(X^T X)^{-1} X^T; (2) hitung ambang 2*(p+1)/n; (3) periksa observasi yang melampaui ambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model dengan p = 4 dan n = 100, rata-rata leverage adalah 5/100 = 0,05 dan ambang peringatan 2 * 0,05 = 0,10. Latihan: Pada regresi dengan p = 4 prediktor (5 parameter termasuk intersep) dan n = 50, hitung ambang leverage umum 2(p+1)/n dan evaluasi observasi dengan h_ii = 0,28.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik ber-leverage tinggi belum tentu berpengaruh buruk jika letaknya masih segaris dengan pola utama data.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan komponen h_ii untuk perhitungan jarak Cook pada Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik ber-leverage tinggi secara otomatis padahal titik tersebut memperkecil SE(b_1).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Cook&#x27;s Distance sebagai ukuran pengaruh gabungan</h3></summary>

  <p><strong>Brief:</strong> Cook&#x27;s Distance sebagai ukuran pengaruh gabungan — Mengukur besar perubahan seluruh nilai prediksi saat satu observasi dihapus dari sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Mengukur besar perubahan seluruh nilai prediksi saat satu observasi dihapus dari sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi residual terstandardisasi dan leverage; ambang praktis D_i &gt; 4/n dan D_i &gt; 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D_i = (r_i^2 / (p + 1)) * (h_ii / (1 - h_ii)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D_i untuk tiap observasi; prioritaskan investigasi pada baris dengan D_i &gt; 4/n (indikasi awal) atau D_i &gt; 1 (pengaruh sangat kuat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika p = 3 (p+1 = 4), r_i = 4,0, dan h_ii = 0,20, maka D_i = (16 / 4) * (0,20 / 0,80) = 4 * 0,25 = 1,00. Latihan: Untuk observasi dengan Cook&#x27;s Distance D_i = 1,15 pada n = 60, bandingkan terhadap ambang praktis 4/n dan 1,0 lalu tentukan prioritas pemeriksaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Cook&#x27;s Distance mengukur pengaruh agregat; tidak merinci koefisien spesifik mana yang paling bergeser (gunakan DFBETAS).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Subbab 7A dan 7B dalam satu metrik operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ambang batas D_i tanpa melaporkan sensitivitas koefisien sebelum dan sesudah pengecualian.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>D. DFBETAS dan DFFITS untuk evaluasi pengaruh lokal</h3></summary>

  <p><strong>Brief:</strong> DFBETAS dan DFFITS untuk evaluasi pengaruh lokal — Mengetahui koefisien spesifik mana yang berubah tajam akibat satu observasi tunggal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Mengetahui koefisien spesifik mana yang berubah tajam akibat satu observasi tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus konseptual DFBETAS_ij; perbandingan b_hat penuh vs b_hat(-i); ambang batas 2/sqrt(n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DFBETAS_ij = (b_j - b_{j(-i)}) / SE(b_{j(-i)}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi baris D_i tinggi; (2) periksa |DFBETAS_ij| &gt; 2/sqrt(n); (3) dokumentasikan koefisien yang bergeser tanda atau signifikansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel n = 100, ambang peringatan DFBETAS adalah 2 / sqrt(100) = 0,20. Latihan: Pada model dengan n = 100, hitung ambang umum |DFBETAS| &gt; 2/sqrt(n) dan evaluasi sebuah titik dengan DFBETAS = -0,31 pada koefisien X_1.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ulang eksak satu per satu mahal pada dataset jutaan baris, sehingga dipakai pendekatan analitik matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi investigasi Cook&#x27;s Distance pada Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan DFBETAS ketika fokus analisis adalah satu koefisien kebijakan utama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Protokol penanganan observasi berpengaruh secara transparan</h3></summary>

  <p><strong>Brief:</strong> Protokol penanganan observasi berpengaruh secara transparan — Menetapkan alur keputusan yang dapat dipertanggungjawabkan untuk kesalahan input vs kejadian nyata langka.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Menetapkan alur keputusan yang dapat dipertanggungjawabkan untuk kesalahan input vs kejadian nyata langka.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga penyebab outlier (kesalahan data, populasi berbeda, variabilitas ekstrem alami); uji sensitivitas; pelaporan ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sensitivitas membandingkan estimasi model penuh terhadap model tanpa titik berpengaruh untuk memastikan kekokohan kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan keputusan: (1) audit sumber data untuk salah ketik; (2) koreksi bila terbukti salah; (3) jika asli, laporkan model penuh dan model pembanding atau gunakan transformasi/regularisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghapusan 1 entri salah ketik (luas rumah 5.000 m^2 alih-alih 500 m^2) mengubah b_1 dari 0,8 menjadi 4,2 dan menurunkan RSS sebesar 62%. Latihan: Susun 1 tabel ringkas perbandingan koefisien (dengan vs tanpa titik berpengaruh, misalnya b_1 = 2,40 vs b_1 = 1,75) untuk dokumentasi transparansi laporan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode regresi robust (Huber/RANSAC) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan validasi kualitas data dari Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik data asli secara diam-diam semata-mata agar p-value turun di bawah 0,05.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Multikolinearitas dan Variance Inflation Factor (VIF)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendiagnosis ketergantungan linear antar-prediktor, mengukur pembengkakan varians koefisien melalui VIF, dan merancang strategi mitigasi sebelum masuk ke regularisasi.</p>

  <details>
  <summary><h3>A. Multikolinearitas sempurna vs multikolinearitas tidak sempurna</h3></summary>

  <p><strong>Brief:</strong> Multikolinearitas sempurna vs multikolinearitas tidak sempurna — Membedakan singularitas matriks yang menggagalkan estimasi OLS dari korelasi tinggi yang menggelembungkan varians.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Membedakan singularitas matriks yang menggagalkan estimasi OLS dari korelasi tinggi yang menggelembungkan varians.</p>

  <h4>Poin bahasan</h4>
  <p>Sebab struktural (dummy trap, satuan ganda) vs sebab data alami; gejala tanda koefisien terbalik dan SE membengkak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multikolinearitas sempurna terjadi jika terdapat kombinasi linear eksak sum c_j x_j = 0 dengan tidak semua c_j nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi gejala: uji F global sangat signifikan namun hampir semua uji-t individual tidak signifikan, atau tanda koefisien berlawanan dengan teori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasukkan suhu dalam Celsius dan Fahrenheit sekaligus (F = 32 + 1,8C) menciptakan multikolinearitas sempurna dan rank X berkurang satu. Latihan: Jika X_3 = 2X_1 + 3X_2 tepat tanpa galat, tentukan rank matriks X (4 kolom dengan intersep) dan jelaskan mengapa (X^T X)^(-1) tidak ada.</p>

  <h4>Batas Cakupan</h4>
  <p>Multikolinearitas tidak merusak akurasi prediksi dalam rentang korelasi historis, tetapi merusak stabilitas estimasi koefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama dari OLS klasik ke regularisasi Ridge di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa korelasi antar-prediktor tinggi membuat prediksi Y di dalam domain latih selalu tidak akurat.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html">statsmodels Documentation: variance_inflation_factor</a></p>
  </details>

  <details>
  <summary><h3>B. Perhitungan dan interpretasi Variance Inflation Factor (VIF)</h3></summary>

  <p><strong>Brief:</strong> Perhitungan dan interpretasi Variance Inflation Factor (VIF) — Mengukur berapa kali varians koefisien membengkak akibat korelasi dengan prediktor lain.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Mengukur berapa kali varians koefisien membengkak akibat korelasi dengan prediktor lain.</p>

  <h4>Poin bahasan</h4>
  <p>Regresi bantu x_j terhadap prediktor lain; rumus R^2_j; nilai Tolerance; ambang batas praktis 5 dan 10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VIF_j = 1 / (1 - R^2_j), dan Tolerance_j = 1 / VIF_j = 1 - R^2_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) regresi bantu x_j terhadap semua prediktor lain; (2) ambil R^2_j; (3) hitung VIF_j = 1 / (1 - R^2_j); (4) evaluasi ambang (&gt; 5 sedang-tinggi, &gt; 10 berat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika R^2_j = 0,80, maka Tolerance = 0,20 dan VIF_j = 1 / 0,20 = 5,0 (SE membengkak sqrt(5) = 2,236 kali); jika R^2_j = 0,90 maka VIF_j = 10,0. Latihan: Jika regresi pembantu prediktor X_j terhadap prediktor lain menghasilkan R_j^2 = 0,92, hitung VIF_j dan simpulkan tingkat inflasi standard error-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan implementasi statsmodels: wajib menyertakan kolom konstanta pada matriks eksogen atau mengatur standardisasi agar VIF tidak melambung palsu.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung ke dokumentasi resmi variance_inflation_factor di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca matriks korelasi berpasangan saja dan merasa aman, padahal kolinearitas dapat muncul dari kombinasi linear 3+ variabel.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html">statsmodels Documentation: variance_inflation_factor</a></p>
  </details>

  <details>
  <summary><h3>C. Condition number dan dekomposisi nilai singular (SVD)</h3></summary>

  <p><strong>Brief:</strong> Condition number dan dekomposisi nilai singular (SVD) — Mendeteksi ketergantungan linear multivariabel melalui skala spektral matriks desain.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Mendeteksi ketergantungan linear multivariabel melalui skala spektral matriks desain.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai singular sigma_max dan sigma_min; rasio condition number kappa(X); pentingnya penyetaraan skala sebelum diagnosis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kappa(X) = sigma_max / sigma_min; nilai kappa &gt; 30 menandakan indikasi kolinearitas moderat hingga kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) standardisasi seluruh kolom prediktor (mean 0, std 1); (2) hitung nilai singular via SVD; (3) evaluasi kappa(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai singular terbesar sigma_max = 12,0 dan terkecil sigma_min = 0,3, maka kappa(X) = 12,0 / 0,3 = 40,0 (indikasi masalah pengondisian numerik). Latihan: Diketahui nilai singular terbesar sigma_max = 120 dan terkecil sigma_min = 0,8 pada matriks terstandar; hitung condition number dan nilai tingkat keparahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membedakan sendiri variabel mana yang berpasangan tanpa dekomposisi proporsi varians.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kestabilan solver SVD dibanding Cholesky pada dokumentasi Ridge Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung condition number pada matriks mentah berlainan satuan (misalnya gaji dalam rupiah vs umur dalam tahun).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>D. Dampak multikolinearitas terhadap stabilitas sampel dan tanda koefisien</h3></summary>

  <p><strong>Brief:</strong> Dampak multikolinearitas terhadap stabilitas sampel dan tanda koefisien — Mendemonstrasikan bagaimana perubahan kecil pada data dapat membalikkan arah estimasi OLS.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Mendemonstrasikan bagaimana perubahan kecil pada data dapat membalikkan arah estimasi OLS.</p>

  <h4>Poin bahasan</h4>
  <p>Pembengkakan kovarians antar-b_hat; korelasi negatif kuat antara b_1 dan b_2; risiko salah interpretasi bisnis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua prediktor terstandardisasi dengan korelasi r, Var(b_1) = Var(b_2) = sigma^2 / ((n - 1) * (1 - r^2)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji stabilitas dengan membandingkan koefisien model pada dua subsampel acak berbeda; selisih besar mengonfirmasi instabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat korelasi r meningkat dari 0,0 ke 0,95, faktor pembengkakan 1 / (1 - r^2) melonjak dari 1,0 menjadi 1 / 0,0975 = 10,26 kali. Latihan: Ketika SE(b_1) membengkak dari 0,5 menjadi 2,5 akibat VIF = 25 sementara b_1 = 3,0, bandingkan statistik t sebelum dan sesudah multikolinearitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik bootstrap penuh; fokus pada mekanisme analitik dan evaluasi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi secara kuantitatif mengapa penalti Ridge diperlukan pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengklaim hubungan sebab-akibat negatif ketika dua variabel serupa dipaksa masuk bersama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>E. Strategi mitigasi sebelum regularisasi</h3></summary>

  <p><strong>Brief:</strong> Strategi mitigasi sebelum regularisasi — Memilih tindakan perbaikan sesuai tujuan pemodelan: penggabungan fitur, penghapusan selektif, atau penalti.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Memilih tindakan perbaikan sesuai tujuan pemodelan: penggabungan fitur, penghapusan selektif, atau penalti.</p>

  <h4>Poin bahasan</h4>
  <p>Menghapus salah satu fitur redundan; menggabungkan fitur jadi rasio/indeks; menambah data; beralih ke Ridge/Elastic Net.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan mitigasi: jika tujuan inferensi bersih, gabungkan/seleksi fitur; jika tujuan prediksi dan semua fitur informatif, gunakan Ridge/Elastic Net.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi gugus VIF &gt; 5; (2) periksa apakah berasal dari definisi ulang variabel; (3) uji apakah kombinasi rasio masuk akal; (4) bila tidak, terapkan regularisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus luas_tanah_kaki_persegi ketika luas_tanah_m2 sudah ada menurunkan VIF dari tak terhingga menjadi 1,2. Latihan: Dua prediktor &#x27;luas tanah&#x27; dan &#x27;luas bangunan&#x27; memiliki korelasi r = 0,94 dan VIF &gt; 12; tentukan 2 opsi mitigasi domain sebelum beralih ke regularisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>PCA/PCR (Principal Component Regression) tidak dibahas rinci di bab ini agar tetap fokus pada ruang fitur asli.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup diagnostik OLS sekaligus jembatan ke regresi logistik (Bab 9) dan regularisasi (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus prediktor utama yang secara teori wajib ada hanya demi menekan VIF di bawah 2.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html">statsmodels Documentation: variance_inflation_factor</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Fondasi Regresi Logistik dan Fungsi Sigmoid</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pemodelan respons biner melalui probabilitas bersyarat, fungsi sigmoid, log-odds (logit), serta keterbatasan fundamental linear probability model (LPM).</p>

  <details>
  <summary><h3>A. Keterbatasan Linear Probability Model (LPM) untuk target biner</h3></summary>

  <p><strong>Brief:</strong> Keterbatasan Linear Probability Model (LPM) untuk target biner — Menjelaskan mengapa OLS gagal menjadi model probabilitas umum pada respons Y in {0, 1}.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Menjelaskan mengapa OLS gagal menjadi model probabilitas umum pada respons Y in {0, 1}.</p>

  <h4>Poin bahasan</h4>
  <p>Prediksi keluar rentang [0, 1]; heteroskedastisitas bawaan p(1-p); residual tidak normal; efek marginal konstan tak realistis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Y ~ Bernoulli(p), Var(Y | X) = p(X) * (1 - p(X)), yang berubah mengikuti X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Demonstrasikan kegagalan LPM dengan mengevaluasi nilai prediksi pada titik ekstrem x_0 di luar rentang pusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika LPM p_hat = -0,10 + 0,04x dievaluasi pada x = 30, diperoleh p_hat = 1,10 (&gt; 1), yang tidak sah sebagai probabilitas. Latihan: Pada LPM P_hat = -0,10 + 0,03X, hitung nilai prediksi pada X = 0 dan X = 40 lalu tunjukkan mengapa keduanya melanggar batas probabilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>LPM kadang dipakai sebagai aproksimasi cepat di tengah distribusi, tetapi bukan fokus utama bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan beralih dari OLS Bab 2-8 ke link logistik Bab 9-11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong (clipping) keluaran OLS menjadi [0, 1] dan menganggap inferensi SE standarnya tetap sah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>B. Fungsi sigmoid (logistik) dan batas probabilitas</h3></summary>

  <p><strong>Brief:</strong> Fungsi sigmoid (logistik) dan batas probabilitas — Memformulasikan transformasi yang memetakan kombinasi linear real ke rentang probabilitas (0, 1).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Memformulasikan transformasi yang memetakan kombinasi linear real ke rentang probabilitas (0, 1).</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan sigma(z); bentuk kurva S; titik belok z = 0; turunan sederhana sigma&#x27;(z) = sigma(z)(1 - sigma(z)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(x) = sigma(z) = 1 / (1 + exp(-z)), dengan z = beta_0 + beta_1 x_1 + ... + beta_p x_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung skor linear z; (2) hitung exp(-z); (3) hitung p = 1 / (1 + exp(-z)); (4) verifikasi 0 &lt; p &lt; 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk z = 0, p = 0,50; untuk z = +2,0, exp(-2) = 0,1353, sehingga p = 1 / 1,1353 = 0,8808 (88,08%). Latihan: Hitung nilai fungsi sigmoid p = 1/(1 + exp(-z)) untuk z = -2,0, z = 0, dan z = +2,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Model logistik multikelas (softmax/multinomial) hanya disinggung ringkas sebagai perluasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jantung model skor risiko kredit dan churn di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan 1 unit pada skor z selalu menghasilkan kenaikan probabilitas yang konstan di sepanjang kurva.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>C. Odds, log-odds (logit), dan linearitas pada ruang logit</h3></summary>

  <p><strong>Brief:</strong> Odds, log-odds (logit), dan linearitas pada ruang logit — Mengubah probabilitas menjadi odds dan logit agar model kembali linear terhadap parameter.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Mengubah probabilitas menjadi odds dan logit agar model kembali linear terhadap parameter.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi odds p/(1-p); domain odds (0, +inf); fungsi link logit ln(p/(1-p)); hubungan kebalikan dengan sigmoid.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>odds = p / (1 - p); logit(p) = ln(p / (1 - p)) = beta_0 + beta_1 x_1 + ... + beta_p x_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi dua arah: dari p = 0,80 ke odds = 0,80 / 0,20 = 4,0 dan logit = ln(4,0) = 1,3863; balik dengan sigmoid(1,3863) = 0,80.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika p = 0,25, maka odds = 0,25 / 0,75 = 1/3 approx 0,3333 dan logit(0,25) = ln(1/3) = -1,0986. Latihan: Ubah probabilitas p = 0,80 menjadi nilai odds dan log-odds (logit).</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan linearitas dalam regresi logistik berlaku pada ruang log-odds, bukan ruang probabilitas mentah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan interpretasi Odds Ratio pada Subbab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai probabilitas 0,50 dengan odds 0,50 (seharusnya odds = 1,0 dan log-odds = 0,0).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Asumsi model regresi logistik dan separasi data</h3></summary>

  <p><strong>Brief:</strong> Asumsi model regresi logistik dan separasi data — Memeriksa prasyarat independensi, linearitas logit, dan absennya separasi sempurna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Memeriksa prasyarat independensi, linearitas logit, dan absennya separasi sempurna.</p>

  <h4>Poin bahasan</h4>
  <p>Independensi observasi; ketiadaan multikolinearitas berat; ukuran sampel per kejadian (EPV); fenomena separasi sempurna dan kuasi-sempurna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Separasi sempurna terjadi bila satu kombinasi linear prediktor memisahkan seluruh y=1 dari y=0 tanpa tumpang tindih, sehingga koefisien MLE menuju +/- tak terhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit awal: (1) periksa rasio event per variabel (EPV &gt;= 10 sebagai patokan konservatif); (2) periksa tabel silang kategori untuk sel nol; (3) gunakan regularisasi bila muncul separasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 100 data dengan hanya 10 kejadian gagal bayar (y=1), memasukkan 8 prediktor menghasilkan EPV = 10 / 8 = 1,25 (berisiko overfitting berat). Latihan: Jika seluruh observasi kelas 1 memiliki X &gt; 10 dan kelas 0 memiliki X &lt;= 10, jelaskan apa yang terjadi pada estimasi MLE koefisien beta_1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi Firth bias-reduction secara mendalam; mitigasi diarahkan ke regularisasi L2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa scikit-learn LogisticRegression menerapkan regularisasi L2 secara bawaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pesan peringatan konvergensi solver pada data terpisah sempurna sebagai bug perangkat lunak.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>E. Perbandingan regresi logistik biner vs OLS dalam konteks bisnis</h3></summary>

  <p><strong>Brief:</strong> Perbandingan regresi logistik biner vs OLS dalam konteks bisnis — Memilih antara target kontinu dan biner dengan mempertimbangkan biaya kesalahan keputusan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Memilih antara target kontinu dan biner dengan mempertimbangkan biaya kesalahan keputusan.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi masalah nyata ke target biner vs kontinu; konsekuensi hilangnya informasi saat membinarisasi skor; kasus penggunaan tepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Binarisasi memetakan variabel kontinu Y ke I(Y &gt; c), sehingga menghilangkan variasi magnitudo di kedua sisi ambang c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: jika nilai numerik aktual penting (misalnya jumlah kerugian rupiah), modelkan dengan regresi linear; jika keputusan ya/tidak berdasarkan probabilitas, gunakan logistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memprediksi besar klaim asuransi (Rp) tepat memakai regresi linear/teregularisasi, sedangkan memprediksi apakah polis mengajukan klaim (ya/tidak) tepat memakai logistik. Latihan: Pada tingkat gagal bayar 2%, bandingkan 1 kelebihan operasional regresi logistik dibanding OLS dan 1 syarat ukuran sampel minimum agar koefisien stabil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan Tweedie atau two-part hurdle model tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan arsitektur model pada studi kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang data skor kontinu lalu mengubahnya ke 0/1 tanpa alasan operasional yang jelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Estimasi Likelihood Maksimum dan Interpretasi Odds Ratio</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana parameter regresi logistik diestimasi melalui fungsi log-likelihood (log-loss), serta cara menafsirkan koefisien secara benar melalui Odds Ratio dan efek marginal.</p>

  <details>
  <summary><h3>A. Fungsi likelihood Bernoulli, log-loss, dan optimasi numerik</h3></summary>

  <p><strong>Brief:</strong> Fungsi likelihood Bernoulli, log-loss, dan optimasi numerik — Merumuskan fungsi objektif regresi logistik dan menjelaskan mengapa tidak ada solusi bentuk tertutup.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Merumuskan fungsi objektif regresi logistik dan menjelaskan mengapa tidak ada solusi bentuk tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Likelihood gabungan Bernoulli; negative log-likelihood (binary cross-entropy/log-loss); metode Newton-Raphson/IRLS dan L-BFGS.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>l(beta) = sum_{i=1}^n [y_i ln(p_i) + (1 - y_i) ln(1 - p_i)], dan Log-Loss = -l(beta) / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan p_i = sigmoid(x_i^T beta); (2) hitung log-loss tiap baris; (3) perbarui beta secara iteratif dengan gradien dan Hessian hingga ||Delta beta|| &lt; tol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk y = 1 dan p = 0,80, kontribusi log-loss = -ln(0,80) = 0,2231; jika p turun ke 0,20, log-loss melonjak ke -ln(0,20) = 1,6094. Latihan: Hitung kontribusi log-loss untuk satu observasi y = 1 dengan probabilitas prediksi p_hat = 0,80 dan bandingkan jika p_hat = 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan matematis Hessian multivariabel diberikan ringkas; optimasi stokastik dalam deep learning dibahas di rumpun lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman parameter solver=&#x27;lbfgs&#x27; dan &#x27;saga&#x27; pada scikit-learn di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi biaya kuadrat (MSE) untuk mengestimasi parameter sigmoid sehingga fungsi objektif menjadi non-konveks.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>B. Interpretasi koefisien log-odds dan Odds Ratio (OR)</h3></summary>

  <p><strong>Brief:</strong> Interpretasi koefisien log-odds dan Odds Ratio (OR) — Menerjemahkan estimasi beta_j menjadi rasio peluang yang dipahami pemangku kepentingan non-teknis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Menerjemahkan estimasi beta_j menjadi rasio peluang yang dipahami pemangku kepentingan non-teknis.</p>

  <h4>Poin bahasan</h4>
  <p>Makna exp(beta_j) sebagai pengganda odds; OR &gt; 1 vs OR = 1 vs OR &lt; 1; interval kepercayaan asimetris pada skala OR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OR_j = exp(beta_j); CI_{95%}(OR_j) = [exp(b_j - 1,96 * SE_j), exp(b_j + 1,96 * SE_j)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung OR = exp(b_j), lalu nyatakan perubahan persen odds sebagai 100 * (OR - 1)% untuk kenaikan 1 satuan x_j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b_1 = 0,4055 dan SE = 0,10, maka OR = exp(0,4055) = 1,50 (+50% odds) dengan CI 95% = [exp(0,2095), exp(0,6015)] = [1,233; 1,825]. Latihan: Jika koefisien log-odds suatu fitur adalah b_1 = 0,693, hitung Odds Ratio (OR) dan tafsirkan untuk kenaikan 1 unit fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Odds Ratio bukan Relative Risk (RR), terutama ketika kejadian respons umum terjadi (&gt; 10%).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi odds dari Subbab 9C ke pelaporan model risiko Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan OR = 1,50 sebagai probabilitas kejadian naik sebesar 50% secara langsung.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>C. Efek marginal pada probabilitas (AME dan MEM)</h3></summary>

  <p><strong>Brief:</strong> Efek marginal pada probabilitas (AME dan MEM) — Menghitung dampak kenaikan 1 satuan x_j langsung dalam poin persentase probabilitas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Menghitung dampak kenaikan 1 satuan x_j langsung dalam poin persentase probabilitas.</p>

  <h4>Poin bahasan</h4>
  <p>Turunan dp/dx_j = beta_j * p * (1 - p); nilai maksimum di p = 0,50; Marginal Effect at the Mean vs Average Marginal Effect.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ME_j(x) = beta_j * p(x) * (1 - p(x)); karena p(1-p) &lt;= 0,25, berlaku batas praktis |ME_j| &lt;= |beta_j| / 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk taksiran cepat dampak terbesar (aturan bagi 4), bagi beta_j dengan 4; untuk estimasi akurat, rata-ratakan ME_j pada seluruh sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika beta_1 = 0,80, maka batas maksimum efek marginal di p = 0,50 adalah 0,80 * 0,25 = +0,20 (+20 poin persentase); di p = 0,10 efeknya hanya 0,80 * 0,09 = +0,072. Latihan: Diketahui beta_1 = 0,80 dan probabilitas prediksi pada titik rata-rata p_hat = 0,50; hitung efek marginal pada probabilitas (MEM) menggunakan beta_1 * p_hat * (1 - p_hat).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku lokal untuk perubahan kecil x_j; untuk variabel dummy gunakan selisih diskrit P(Y=1|d=1) - P(Y=1|d=0).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi interpretasi OR pada Subbab 10B agar tidak menyesatkan pengambil keputusan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efek marginal sebuah prediktor sama pada nasabah berisiko rendah (p=0,02) dan menengah (p=0,50).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>D. Uji Wald, Likelihood Ratio Test (LRT), dan Deviance</h3></summary>

  <p><strong>Brief:</strong> Uji Wald, Likelihood Ratio Test (LRT), dan Deviance — Menguji signifikansi parameter tunggal maupun blok variabel pada regresi logistik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Menguji signifikansi parameter tunggal maupun blok variabel pada regresi logistik.</p>

  <h4>Poin bahasan</h4>
  <p>Statistik Wald z = b_j / SE_j; deviance D = -2 * l(beta); uji selisih deviance (LRT) dengan distribusi chi-square.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LRT = D_red - D_full = -2 * [l(beta_red) - l(beta_full)] ~ chi^2_q di bawah H0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan model bersarang dengan q parameter tambahan, hitung selisih deviance dan bandingkan terhadap distribusi chi-square berderajat bebas q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika l_red = -320,0 dan l_full = -314,5 dengan q = 2, maka LRT = -2 * (-320,0 - (-314,5)) = 11,0 (p &lt; 0,005 pada chi^2_2). Latihan: Jika Deviance model null = 400 dan Deviance model penuh = 340 dengan selisih 3 parameter, hitung statistik LRT dan bandingkan dengan chi-kuadrat kritis df=3 (7,81).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada kasus separasi kuasi-sempurna, uji Wald dapat gagal (Hauck-Donner effect), sehingga LRT lebih tepercaya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan uji-F parsial (Subbab 4C) pada domain likelihood regresi logistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji-t dengan derajat bebas n - p - 1 sebagai pengganti chi-square/z pada output standar logistik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://www.statsmodels.org/">statsmodels Documentation</a></p>
  </details>

  <details>
  <summary><h3>E. Pseudo R^2 (McFadden) dan batasnya dibanding R^2 OLS</h3></summary>

  <p><strong>Brief:</strong> Pseudo R^2 (McFadden) dan batasnya dibanding R^2 OLS — Mengukur peningkatan likelihood relatif terhadap model nol tanpa menyalahartikannya sebagai varians terjelaskan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Mengukur peningkatan likelihood relatif terhadap model nol tanpa menyalahartikannya sebagai varians terjelaskan.</p>

  <h4>Poin bahasan</h4>
  <p>Log-likelihood model penuh vs model null; rumus McFadden R^2; rentang praktis 0,20-0,40 yang sering sudah sangat baik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R^2_McFadden = 1 - (l_model / l_null).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung l_null (hanya intersep) dan l_model, lalu hitung rasio pengurangan log-likelihood; gunakan hanya untuk membandingkan model pada data yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika l_null = -500 dan l_model = -375, maka R^2_McFadden = 1 - (-375 / -500) = 1 - 0,75 = 0,25. Latihan: Dengan log-likelihood model null = -200 dan model penuh = -140, hitung nilai Pseudo R^2 McFadden dan jelaskan mengapa nilainya tidak sebanding langsung dengan R^2 OLS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memiliki makna proporsi varians respons terjelaskan seperti R^2 pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan perbandingan model dan seleksi fitur sebelum evaluasi klasifikasi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak model logistik ber-McFadden R^2 = 0,28 karena mengira nilai tersebut buruk dibanding standar R^2 = 0,80 di OLS.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/">statsmodels Documentation</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Evaluasi, Kalibrasi, dan Ambang Keputusan Model Logistik</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi 6 subbab yang membahas metrik evaluasi probabilitas dan klasifikasi untuk model logistik: matriks kebingungan, ROC-AUC, PR-AUC, Brier Score, kalibrasi, serta optimasi ambang berbasis biaya.</p>

  <details>
  <summary><h3>A. Matriks kebingungan, akurasi, presisi, recall, dan F1-score</h3></summary>

  <p><strong>Brief:</strong> Matriks kebingungan, akurasi, presisi, recall, dan F1-score — Menghitung metrik kinerja diskrit dari prediksi probabilitas yang dipotong pada ambang tertentu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Menghitung metrik kinerja diskrit dari prediksi probabilitas yang dipotong pada ambang tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Empat sel TP, FP, TN, FN; jebakan akurasi pada kelas timpang; trade-off presisi vs recall; rata-rata harmonik F1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Precision = TP / (TP + FP); Recall = TP / (TP + FN); F1 = 2 * Precision * Recall / (Precision + Recall).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang tau (default 0,50), susun tabel 2x2 TP/FP/TN/FN, lalu hitung Precision, Recall, Specificity, dan F1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari TP = 80, FP = 20, FN = 20, TN = 880: Akurasi = 96%, Precision = 80/100 = 0,80, Recall = 80/100 = 0,80, dan F1 = 0,80. Latihan: Dari TP = 40, FP = 10, FN = 20, dan TN = 130, hitung akurasi, presisi, recall, dan F1-score.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan akurasi sebagai metrik tunggal pada dataset tidak seimbang (misalnya fraud &lt; 2%).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengambilan keputusan berbasis ambang pada Subbab 11F.</p>

  <h4>Kesalahan umum</h4>
  <p>Membanggakan akurasi 98% pada model penipuan padahal model hanya menebak semua transaksi sebagai normal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>B. Kurva ROC dan area di bawah kurva (ROC-AUC)</h3></summary>

  <p><strong>Brief:</strong> Kurva ROC dan area di bawah kurva (ROC-AUC) — Mengukur kemampuan pemeringkatan (diskriminasi) model di seluruh kemungkinan ambang batas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Mengukur kemampuan pemeringkatan (diskriminasi) model di seluruh kemungkinan ambang batas.</p>

  <h4>Poin bahasan</h4>
  <p>TPR (Sensitivity) vs FPR (1 - Specificity); makna probabilistik AUC; acuan 0,50 (acak) hingga 1,00 (sempurna).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AUC = P(p_hat(positif) &gt; p_hat(negatif)); FPR = FP / (FP + TN).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan skor probabilitas dari tinggi ke rendah, geser ambang tau dari 1 ke 0 untuk membentuk kurva ROC, lalu hitung luas di bawah kurva.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model scoring dengan AUC = 0,84 berarti jika dipilih satu gagal bayar dan satu lancar secara acak, skor gagal bayar lebih tinggi 84% dari waktu. Latihan: Jika suatu model menghasilkan TPR = 0,80 pada FPR = 0,20 (satu titik ambang), sketsakan posisinya relatif terhadap garis acak dan jelaskan makna ROC-AUC = 0,85.</p>

  <h4>Batas Cakupan</h4>
  <p>AUC tinggi tidak menjamin probabilitas terkalibrasi baik dan dapat tampak terlalu optimistis pada kelas sangat timpang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap kurva Precision-Recall pada Subbab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ROC-AUC sebagai persentase prediksi yang benar pada ambang 0,50.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>C. Kurva Precision-Recall (PR-AUC) untuk kelas tidak seimbang</h3></summary>

  <p><strong>Brief:</strong> Kurva Precision-Recall (PR-AUC) untuk kelas tidak seimbang — Mengevaluasi kinerja deteksi kelas minoritas ketika nilai TN sangat mendominasi dataset.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Mengevaluasi kinerja deteksi kelas minoritas ketika nilai TN sangat mendominasi dataset.</p>

  <h4>Poin bahasan</h4>
  <p>Sensitivitas kurva PR terhadap prevalensi kelas; baseline acak sama dengan rasio positif; perbandingan ROC vs PR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline Precision = pi = N_pos / N_total; PR-AUC merangkum trade-off presisi dan recall tanpa dipengaruhi TN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika prevalensi kelas positif di bawah 10%, wajib laporkan kurva PR dan Average Precision bersama ROC-AUC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada populasi fraud 1%, model acak memberi ROC-AUC = 0,50 tetapi baseline PR-AUC = 0,01; model dengan PR-AUC = 0,35 bekerja 35 kali lebih baik dari acak. Latihan: Pada dataset dengan prevalensi positif 5% (95% negatif), hitung baseline PR-AUC model acak dan jelaskan mengapa PR-AUC lebih informatif dari ROC-AUC.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai PR-AUC antar-dataset berbeda tidak bisa dibandingkan langsung bila prevalensi kelas positifnya berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi ROC-AUC pada aplikasi deteksi risiko di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghakimi PR-AUC = 0,30 sebagai gagal tanpa membandingkannya dengan prevalensi kelas dasar 0,01.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>D. Brier Score dan evaluasi kualitas probabilitas langsung</h3></summary>

  <p><strong>Brief:</strong> Brier Score dan evaluasi kualitas probabilitas langsung — Menilai akurasi numerik probabilitas tanpa memerlukan pemotongan ambang diskrit.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Menilai akurasi numerik probabilitas tanpa memerlukan pemotongan ambang diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Mean squared error antara probabilitas prediksi dan label biner; dekomposisi kalibrasi dan ketajaman; perbandingan dengan log-loss.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Brier = (1 / n) * sum_{i=1}^n (p_hat_i - y_i)^2, berada pada rentang [0, 1] (makin kecil makin baik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kuadrat selisih tiap probabilitas dengan label y in {0, 1}, rata-ratakan, dan bandingkan terhadap baseline konstan pi*(1-pi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p_hat = [0,9; 0,2; 0,7; 0,1] dan y = [1, 0, 1, 0], Brier = (0,01 + 0,04 + 0,09 + 0,01) / 4 = 0,15 / 4 = 0,0375. Latihan: Hitung Brier Score untuk 3 observasi dengan (y, p_hat) = {(1; 0,9), (0; 0,2), (1; 0,6)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Brier Score lebih halus terhadap prediksi ekstrem yang salah dibanding log-loss yang memberi penalti tak terbatas saat p menuju 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani evaluasi diskriminasi (Subbab 11B) dan kurva kalibrasi (Subbab 11E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Brier Score sendiri tanpa membandingkannya terhadap prevalensi dasar p(1-p).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>E. Kurva kalibrasi dan pemeriksaan reliabilitas probabilitas</h3></summary>

  <p><strong>Brief:</strong> Kurva kalibrasi dan pemeriksaan reliabilitas probabilitas — Memastikan estimasi probabilitas 20% benar-benar berkorespondensi dengan frekuensi kejadian aktual sekitar 20%.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Memastikan estimasi probabilitas 20% benar-benar berkorespondensi dengan frekuensi kejadian aktual sekitar 20%.</p>

  <h4>Poin bahasan</h4>
  <p>Reliability diagram (binning desil); under-confidence vs over-confidence; uji kecocokan Hosmer-Lemeshow dan batasannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model terkalibrasi baik apabila E[Y | p_hat = c] approx c untuk seluruh rentang c in (0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan skor ke 10 bin kuantil, hitung rata-rata p_hat dan proporsi aktual y pada tiap bin, lalu plot terhadap garis diagonal y = x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bin prediksi rata-rata 0,30 mencatat tingkat gagal bayar aktual 0,42 (12 poin lebih tinggi), model mengalami under-prediction risiko. Latihan: Dalam satu desil berisi 200 sampel, rata-rata prediksi probabilitas adalah 0,35 namun rasio kejadian aktual 0,22; hitung galat kalibrasi absolut pada desil tersebut dan tentukan apakah model overconfident.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode kalibrasi non-parametrik lanjut (isotonic regression) berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin output model logistik layak dipakai untuk perhitungan Expected Loss (PD x LGD x EAD) di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skor terkalibrasi buruk dari model dengan class_weight=&#x27;balanced&#x27; langsung sebagai probabilitas gagal bayar riil.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>F. Optimasi ambang keputusan berbasis matriks biaya bisnis</h3></summary>

  <p><strong>Brief:</strong> Optimasi ambang keputusan berbasis matriks biaya bisnis — Menentukan ambang batas klasifikasi optimal tau* yang meminimalkan total kerugian diharapkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Menentukan ambang batas klasifikasi optimal tau* yang meminimalkan total kerugian diharapkan.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya False Positive (C_FP) vs False Negative (C_FN); rasio biaya asimetris; formula ambang Bayes optimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tau* = C_FP / (C_FP + C_FN) dengan asumsi probabilitas terkalibrasi baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan biaya moneter FP dan FN bersama tim bisnis; (2) hitung tau* teoritis; (3) verifikasi total biaya pada data validasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya salah menolak nasabah baik C_FP = Rp1.000.000 dan biaya meloloskan gagal bayar C_FN = Rp9.000.000, maka tau* = 1 / (1 + 9) = 0,10. Latihan: Jika biaya False Negative (FN) adalah Rp10 juta dan biaya False Positive (FP) adalah Rp2 juta, hitung ambang probabilitas optimal teoretis p* = C_FP / (C_FP + C_FN).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan probabilitas model sudah terkalibrasi dengan baik (Subbab 11E).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus evaluasi logistik sebelum masuk ke regularisasi pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu membiarkan ambang klasifikasi pada nilai bawaan 0,50 meski biaya FN sepuluh kali lipat biaya FP.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Bias-Variance Tradeoff dan Motivasi Regularisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun landasan teoretis mengapa estimator OLS tak bias sering kalah akurat di luar sampel dibanding estimator teregularisasi yang menerima sedikit bias demi menekan varians.</p>

  <details>
  <summary><h3>A. Dekomposisi galat prediksi: Bias^2, Variance, dan Irreducible Error</h3></summary>

  <p><strong>Brief:</strong> Dekomposisi galat prediksi: Bias^2, Variance, dan Irreducible Error — Menguraikan ekspektasi kuadrat galat prediksi di luar sampel menjadi tiga komponen saling bersaing.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Menguraikan ekspektasi kuadrat galat prediksi di luar sampel menjadi tiga komponen saling bersaing.</p>

  <h4>Poin bahasan</h4>
  <p>Sumber bias akibat model terlalu sederhana; sumber varians akibat kepekaan terhadap sampel latih; batas bawah sigma^2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[(y_0 - f_hat(x_0))^2] = [Bias(f_hat(x_0))]^2 + Var(f_hat(x_0)) + Var(epsilon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi model pada set latih dan set validasi: jika galat latih sangat kecil tetapi galat validasi besar, model berada pada rezim varians tinggi (overfitting).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Bias = 1,0, Var = 4,0, dan Var(epsilon) = 2,0, total MSE prediksi = 1,0^2 + 4,0 + 2,0 = 7,0. Latihan: Jika Bias = 1,5, Variance = 4,0, dan Irreducible Error (sigma^2) = 2,25, hitung total galat prediksi yang diharapkan (MSE).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada regresi parametrik; analisis ensemble bagging/boosting dibahas di Buku 06-11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan matematis utama bagi Ridge, Lasso, dan Elastic Net di Bab 13-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat prediksi dapat ditekan hingga tepat nol jika dataset diperbanyak terus.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>B. Overfitting, underfitting, dan kondisi dimensi tinggi (p mendekati n)</h3></summary>

  <p><strong>Brief:</strong> Overfitting, underfitting, dan kondisi dimensi tinggi (p mendekati n) — Mengenali mengapa OLS meledak saat jumlah prediktor besar relatif terhadap jumlah sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Mengenali mengapa OLS meledak saat jumlah prediktor besar relatif terhadap jumlah sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Penurunan derajat bebas n - p - 1; singularitas saat p &gt; n; fenomena R^2 latih mencapai 1,0 palsu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika p &gt;= n, matriks X^T X berukuran (p+1)x(p+1) pasti singular sehingga estimator OLS tidak unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau rasio n/p dan selisih RMSE latih vs validasi; bila p besar atau selisih melebar tajam, wajib tambahkan penalti regularisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n = 30 dan p = 29, OLS biasa mencapai R^2 latih = 1,00 secara matematis meskipun seluruh prediktor murni derau acak. Latihan: Diberikan galat latih R^2 = 0,98 dan galat validasi silang R^2 = 0,41 pada p = 85 dan n = 95; diagnosis fenomena yang terjadi dan usulkan 2 langkah perbaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas double descent pada jaringan saraf dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat temuan kolinearitas Bab 8 dengan kasus dimensi tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai R^2 latih sebagai alasan mempertahankan semua fitur berjumlah hampir sama dengan jumlah baris.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>C. Prinsip penalti norm koefisien dan kendala ekuivalen</h3></summary>

  <p><strong>Brief:</strong> Prinsip penalti norm koefisien dan kendala ekuivalen — Memahami regularisasi sebagai optimasi RSS ditambah penalti besarnya vektor koefisien.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Memahami regularisasi sebagai optimasi RSS ditambah penalti besarnya vektor koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk Lagrangian (RSS + lambda * penalti) vs bentuk kendala bola norm; makna geometri L2 (lingkaran) vs L1 (belah ketupat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Lagrangian: min_beta { Loss(y, X*beta) + lambda * Omega(beta) }, dengan lambda &gt;= 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati efek lambda: saat lambda = 0 solusi kembali ke OLS; saat lambda meningkat menuju tak terhingga seluruh koefisien menyusut menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk beta = [3, 4], norm L1 = |3| + |4| = 7 sedangkan kuadrat norm L2 = 3^2 + 4^2 = 25. Latihan: Untuk vektor koefisien b = [3, -4], hitung penalti norm L1 dan kuadrat norm L2.</p>

  <h4>Batas Cakupan</h4>
  <p>Intersep beta_0 tidak pernah ikut dikenai penalti regularisasi agar prediksi tidak bergeser terhadap rata-rata target.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi geometri untuk perbandingan langsung Ridge (Bab 13) dan Lasso (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Ikut mengenakan penalti regularisasi pada suku intersep beta_0.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>D. Kewajiban standardisasi fitur sebelum regularisasi</h3></summary>

  <p><strong>Brief:</strong> Kewajiban standardisasi fitur sebelum regularisasi — Menunjukkan mengapa perbedaan satuan fitur membuat penalti regularisasi menjadi tidak adil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Menunjukkan mengapa perbedaan satuan fitur membuat penalti regularisasi menjadi tidak adil.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi OLS terhadap skala vs kepekaan Ridge/Lasso/Elastic Net; z-score scaling hanya dari set latih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_std = (x - mu_train) / sigma_train, dengan rata-rata 0 dan simpangan baku 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib di pipeline: (1) split train-test; (2) StandardScaler fit pada X_train; (3) transform X_train dan X_test; (4) fit model teregularisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gaji dalam rupiah (skala 10^7) dan jumlah anak (skala 10^0) tidak distandardisasi, koefisien gaji otomatis kecil sehingga nyaris tidak terkena penalti dibanding jumlah anak. Latihan: Fitur A berskala 0–1 (sd = 0,2) dan fitur B berskala 0–100.000 (sd = 25.000); jelaskan fitur mana yang jauh lebih berat dikenai penalti Ridge jika tidak distandardisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi balik koefisien ke satuan asli dapat dilakukan secara aljabar untuk pelaporan bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan aturan pipa scikit-learn pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan standardisasi fitur lalu langsung membandingkan besar absolut koefisien Ridge atau Lasso.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>E. Validasi silang K-fold untuk menilai generalisasi secara stabil</h3></summary>

  <p><strong>Brief:</strong> Validasi silang K-fold untuk menilai generalisasi secara stabil — Menggunakan K-fold cross-validation untuk mengestimasi galat luar sampel tanpa membocorkan set uji.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Menggunakan K-fold cross-validation untuk mengestimasi galat luar sampel tanpa membocorkan set uji.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian K lipatan acak/berstrata; metrik rata-rata dan simpangan baku CV; stratified K-fold untuk target biner.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CV_K = (1 / K) * sum_{k=1}^K L_k, dengan L_k adalah galat pada lipatan validasi ke-k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kunci set uji; (2) jalankan K-fold (umumnya K=5 atau K=10) di dalam set latih; (3) masukkan scaler di dalam tiap lipatan CV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 5-fold CV menghasilkan RMSE = [2,1; 2,3; 2,0; 2,2; 2,4], rata-rata CV RMSE = 11,0 / 5 = 2,20. Latihan: Pada K = 5 fold dengan RMSE tiap fold [4,2; 3,8; 4,5; 4,0; 3,5], hitung rata-rata RMSE dan simpangan bakunya.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk data deret waktu diperlukan time-series split berurutan, bukan pengacakan acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin pemilih nilai alpha/lambda optimal pada Bab 13-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan standardisasi fitur sebelum loop K-fold sehingga informasi mean/std lipatan validasi bocor ke pelatihan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Regresi Ridge (Regularisasi L2) dan Stabilitas Solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas formulasi tertutup Ridge, bagaimana penalti L2 memperbaiki pengondisian matriks X^T X, serta perilaku penyusutan koefisien terhadap lambda/alpha.</p>

  <details>
  <summary><h3>A. Fungsi objektif dan solusi bentuk tertutup Ridge</h3></summary>

  <p><strong>Brief:</strong> Fungsi objektif dan solusi bentuk tertutup Ridge — Menurunkan estimator Ridge melalui penambahan penalti kuadrat norm L2.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Menurunkan estimator Ridge melalui penambahan penalti kuadrat norm L2.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi biaya scikit-learn vs notasi buku teks; sifat konveks ketat; keterbalikan mutlak (X^T X + alpha I) untuk alpha &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>min_w ||y - Xw||_2^2 + alpha * ||w||_2^2 menghasilkan w_hat_ridge = (X^T X + alpha * I)^{-1} X^T y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pusatkan y dan standardisasi X; (2) tambahkan alpha pada diagonal X^T X; (3) selesaikan sistem linear (ideal dengan SVD atau Cholesky).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X^T X = [[4, 0], [0, 1]], X^T y = [8, 4]^T, dan alpha = 1: diagonal menjadi [5, 2], sehingga w_hat_ridge = [8/5, 4/2]^T = [1,60; 2,00]^T (menyusut dari OLS [2, 4]). Latihan: Untuk matriks diagonal X^T X = diag(4, 1) dan alpha = 2, hitung faktor penyusutan pada tiap dimensi (d_j / (d_j + alpha)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan konvensi faktor 1/(2n) di pustaka berbeda saat membandingkan besaran alpha antar-alat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbaiki masalah singularitas matriks yang ditemukan pada Bab 4 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira alpha = 0 pada objek Ridge selalu setara numerik dengan LinearRegression padahal dokumentasi scikit-learn tidak menganjurkannya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>B. Jalur koefisien Ridge dan penyusutan proporsional</h3></summary>

  <p><strong>Brief:</strong> Jalur koefisien Ridge dan penyusutan proporsional — Menganalisis bagaimana koefisien menyusut secara halus menuju nol tanpa pernah tepat nol.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Menganalisis bagaimana koefisien menyusut secara halus menuju nol tanpa pernah tepat nol.</p>

  <h4>Poin bahasan</h4>
  <p>Ridge trace; efek alpha pada prediktor berkorelasi (pembagian bobot serupa); mengapa Ridge mempertahankan semua p fitur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain ortogonal X^T X = I, berlaku w_j_ridge = w_j_OLS / (1 + alpha).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot nilai tiap koefisien terhadap log(alpha) untuk memantau titik di mana arah dan proporsi koefisien mulai stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada desain ortogonal dengan w_OLS = 4,0 dan alpha = 3,0, koefisien Ridge menjadi 4,0 / (1 + 3,0) = 1,00. Latihan: Jika koefisien OLS b_1 = 6,0 dan nilai eigen tunggal X^T X = 10, hitung nilai koefisien Ridge pada alpha = 2 dan alpha = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Ridge tidak melakukan seleksi variabel otomatis menjadi nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama terhadap seleksi jarang (sparse) Lasso di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap meningkatkan alpha setinggi mungkin akan secara otomatis menyingkirkan fitur tidak relevan menjadi nol tepat.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>C. Derajat bebas efektif (effective degrees of freedom) pada Ridge</h3></summary>

  <p><strong>Brief:</strong> Derajat bebas efektif (effective degrees of freedom) pada Ridge — Mengukur kompleksitas model Ridge yang menyusut kontinu seiring kenaikan alpha.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Mengukur kompleksitas model Ridge yang menyusut kontinu seiring kenaikan alpha.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks hat Ridge H_alpha; rumus trace(H_alpha); hubungan dengan nilai singular d_j^2 / (d_j^2 + alpha).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>df(alpha) = tr(X (X^T X + alpha I)^{-1} X^T) = sum_{j=1}^p [d_j^2 / (d_j^2 + alpha)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai singular d_j dari X terpusat, substitusi ke rumus untuk tiap kandidat alpha, lalu amati penurunan df dari p menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan dua nilai singular d_1 = 4 (d_1^2=16), d_2 = 2 (d_2^2=4), dan alpha = 4: df = 16/20 + 4/8 = 0,80 + 0,50 = 1,30 (turun dari 2,00). Latihan: Diberikan nilai eigen X^T X = {9, 4, 1} dan alpha = 1, hitung derajat bebas efektif df(alpha) = sum(lambda_j / (lambda_j + alpha)).</p>

  <h4>Batas Cakupan</h4>
  <p>Komponen kecil (d_j kecil) disusutkan jauh lebih kuat dibanding komponen utama bervarians besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas spektral Subbab 8C dengan kompleksitas model di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung AIC/BIC Ridge menggunakan jumlah kolom penuh p alih-alih derajat bebas efektif df(alpha).</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>D. Pilihan solver komputasi Ridge untuk dataset besar dan jarang</h3></summary>

  <p><strong>Brief:</strong> Pilihan solver komputasi Ridge untuk dataset besar dan jarang — Memilih algoritma penyelesaian numerik yang tepat berdasarkan bentuk dan ukuran matriks X.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Memilih algoritma penyelesaian numerik yang tepat berdasarkan bentuk dan ukuran matriks X.</p>

  <h4>Poin bahasan</h4>
  <p>Solver SVD, Cholesky, sparse_cg, lsqr, sag, dan saga; kompromi akurasi numerik vs kecepatan dan memori.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SVD paling stabil untuk matriks hampir singular; Cholesky cepat untuk n &gt;= p padat; lsqr/sparse_cg cocok untuk matriks sparse raksasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan solver=&#x27;auto&#x27; sebagai default, beralih ke &#x27;svd&#x27; saat condition number tinggi, atau &#x27;lsqr&#x27;/&#x27;sag&#x27; untuk jutaan baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada matriks 500.000 baris x 5.000 kolom yang 98% kosong (sparse), solver &#x27;lsqr&#x27; menghindari pembentukan matriks X^T X padat 5.000x5.000. Latihan: Pilih solver Ridge paling cocok antara &#x27;cholesky&#x27;, &#x27;sag&#x27;, dan &#x27;lsqr&#x27; untuk matriks jarang (sparse) berukuran 200.000 x 15.000 serta jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter sag/saga memerlukan penyetaraan skala fitur agar konvergensi terjamin cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung ke dokumentasi resmi scikit-learn Ridge pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan solver &#x27;cholesky&#x27; pada matriks sparse besar sehingga memakan habis RAM.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a></p>
  </details>

  <details>
  <summary><h3>E. Penyetelan alpha dengan RidgeCV dan Generalized Cross-Validation (GCV)</h3></summary>

  <p><strong>Brief:</strong> Penyetelan alpha dengan RidgeCV dan Generalized Cross-Validation (GCV) — Menemukan nilai alpha optimal secara efisien menggunakan grid logaritmik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Menemukan nilai alpha optimal secara efisien menggunakan grid logaritmik.</p>

  <h4>Poin bahasan</h4>
  <p>Kandidat alpha pada skala logspace; GCV leave-one-out bentuk tertutup; pengecekan kurva galat validasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>GCV(alpha) = [(1/n) * sum (y_i - y_hat_i)^2] / [1 - df(alpha)/n]^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat grid np.logspace(-3, 4, 50); (2) jalankan RidgeCV di dalam pipeline terstandardisasi; (3) periksa apakah optimum tidak menempel di ujung grid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai alpha optimal ditemukan di 10.000 (batas atas grid), perluas grid ke 10^6 agar minimum sejati tertangkap. Latihan: Dari 3 kandidat alpha = [0,1; 1,0; 10,0] dengan MSE validasi silang [18,4; 16,9; 19,2], pilih alpha optimal dan sebutkan alasan memakai skala logaritmik.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk data berkelompok atau deret waktu, gunakan K-fold khusus alih-alih GCV standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola tuning yang seragam bersama LassoCV dan ElasticNetCV di Bab 14-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai grid linear sempit seperti [0,1; 0,2; 0,3] sehingga melewatkan orde besaran optimal di alpha = 100.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Regresi Lasso (Regularisasi L1) dan Seleksi Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penalti L1 yang mendorong koefisien kurang relevan menjadi tepat nol (sparsity), menyajikan algoritma coordinate descent, serta memetakan kelebihan dan batas Lasso.</p>

  <details>
  <summary><h3>A. Fungsi objektif Lasso dan sifat solusi jarang (sparse)</h3></summary>

  <p><strong>Brief:</strong> Fungsi objektif Lasso dan sifat solusi jarang (sparse) — Menjelaskan bagaimana penalti nilai absolut menghasilkan model ringkas yang mudah diinterpretasikan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Menjelaskan bagaimana penalti nilai absolut menghasilkan model ringkas yang mudah diinterpretasikan.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi objektif (1/2n)||y - Xw||_2^2 + alpha * ||w||_1; sudut tajam geometri L1; tiadanya solusi bentuk tertutup umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>min_w (1 / (2n)) * ||y - Xw||_2^2 + alpha * ||w||_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan Ridge: titik singgung elips kontur RSS lebih sering jatuh tepat di sudut sumbu (w_j = 0) pada kendala belah ketupat L1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 30 kandidat fitur Lasso menyusutkan 22 koefisien menjadi tepat 0,0, model akhir hanya memakai 8 fitur aktif yang lebih mudah diaudit. Latihan: Pada 10 fitur dengan hanya 3 fitur benar-benar berpengaruh, jelaskan mengapa penalti L1 dapat membuat 7 koefisien tepat bernilai 0 sementara Ridge tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat solusi jarang membuat Lasso unggul untuk seleksi fitur, tetapi bisa kurang stabil saat fitur sangat berkorelasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap penyusutan halus Ridge pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda koefisien Lasso nol sebagai bukti bahwa fitur tersebut pasti tidak punya nilai guna saat berdiri sendiri.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html">scikit-learn Documentation: Lasso</a></p>
  </details>

  <details>
  <summary><h3>B. Operator soft-thresholding dan intuisi coordinate descent</h3></summary>

  <p><strong>Brief:</strong> Operator soft-thresholding dan intuisi coordinate descent — Menghitung pembaruan koefisien satu per satu pada metode coordinate descent secara analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Menghitung pembaruan koefisien satu per satu pada metode coordinate descent secara analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Turunan subgradien di titik nol; rumus soft-thresholding S(z, gamma); pembaruan siklik vs acak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S(z, gamma) = sign(z) * max(|z| - gamma, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap fitur j terstandardisasi: (1) hitung korelasi parsial rho_j terhadap residual tanpa j; (2) terapkan soft-thresholding dengan ambang alpha.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi parsial rho_j = 0,25 dan alpha = 0,10, maka w_j = 0,25 - 0,10 = 0,15; jika rho_j = 0,08 (&lt; 0,10), maka w_j = 0,00 tepat. Latihan: Hitung hasil operator soft-thresholding S(z, gamma) untuk z = 3,5, z = -1,2, dan z = 0,4 jika gamma = 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk data tidak ortogonal, proses diulang hingga celah dualitas (duality gap) di bawah tol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan cara kerja internal scikit-learn Lasso dan parameter selection=&#x27;random&#x27;.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Lasso mengestimasi semua parameter dalam satu langkah matriks seperti OLS.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html">scikit-learn Documentation: Lasso</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>C. Kepekaan Lasso terhadap prediktor yang sangat berkorelasi</h3></summary>

  <p><strong>Brief:</strong> Kepekaan Lasso terhadap prediktor yang sangat berkorelasi — Memahami keterbatasan utama Lasso ketika sekelompok fitur mengandung informasi yang hampir identik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Memahami keterbatasan utama Lasso ketika sekelompok fitur mengandung informasi yang hampir identik.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan acak satu fitur dari gugus berkorelasi; batas jumlah fitur aktif maksimum n saat p &gt; n; ketidakstabilan antar-sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika p &gt; n, Lasso memilih paling banyak n variabel aktif sebelum penalti L1 berhenti membedakan kontribusi tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji stabilitas seleksi fitur dengan menjalankan Lasso pada beberapa pembagian CV dan menghitung frekuensi tiap fitur terpilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua fitur identik X_1 dan X_2 (r = 0,99), sampel A mungkin memilih X_1 (0,8) dan X_2 (0), sementara sampel B berbalik memilih X_1 (0) dan X_2 (0,8). Latihan: Jika fitur X_1 dan X_2 memiliki korelasi r = 0,98, jelaskan risiko ketidakstabilan pemilihan fitur pada Lasso dan sebutkan 1 model alternatifnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah ini diselesaikan langsung oleh Elastic Net pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi penggabungan penalti L1 + L2 pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan kausal bahwa fitur terpilih oleh Lasso adalah satu-satunya penyebab sejati mengalahkan fitur kembarnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a></p>
  </details>

  <details>
  <summary><h3>D. Jalur regularisasi Lasso dan batas atas alpha_max</h3></summary>

  <p><strong>Brief:</strong> Jalur regularisasi Lasso dan batas atas alpha_max — Memahami rentang nilai alpha yang bermakna dari model nol hingga mendekati OLS.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Memahami rentang nilai alpha yang bermakna dari model nol hingga mendekati OLS.</p>

  <h4>Poin bahasan</h4>
  <p>Formula alpha_max di mana semua koefisien tepat nol; aturan grid logaritmik dari alpha_max; pembacaan lasso_path.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha_max = (1 / n) * max_j |X_j^T (y - y_bar)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung alpha_max dari korelasi fitur-target; (2) bangun lintasan nilai alpha menurun (misalnya rasio eps = 1e-3); (3) amati urutan masuknya variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n = 100 dan hasil maksimum |X_j^T (y - y_bar)| = 50, maka alpha_max = 50 / 100 = 0,50 (untuk alpha &gt;= 0,50 seluruh bobot bernilai 0). Latihan: Diberikan n = 100 dan nilai maksimum |X_j^T y| = 150 pada data terpusat/terstandar, hitung batas atas alpha_max = (1/n) * max |X_j^T y|.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada alpha = 0 jangan memakai kelas Lasso karena masalah konvergensi numerik; gunakan LinearRegression.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin pemilihan grid yang selaras dengan Subbab 13E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai alpha = 1,0 default scikit-learn pada target berskala kecil (misalnya probabilitas atau rasio 0,0-0,5) sehingga semua koefisien menjadi nol.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html">scikit-learn Documentation: Lasso</a></p>
  </details>

  <details>
  <summary><h3>E. Debiasing pasca-seleksi (Relaxed Lasso) untuk inferensi hati-hati</h3></summary>

  <p><strong>Brief:</strong> Debiasing pasca-seleksi (Relaxed Lasso) untuk inferensi hati-hati — Menghindari bias penyusutan L1 ketika estimasi besar efek diperlukan setelah penyaringan fitur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Menghindari bias penyusutan L1 ketika estimasi besar efek diperlukan setelah penyaringan fitur.</p>

  <h4>Poin bahasan</h4>
  <p>Bias ke arah nol akibat soft-thresholding; bahaya p-value naif pasca-seleksi (post-selection inference); strategi split data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relaxed Lasso melakukan fit ulang OLS pada subset fitur aktif yang dipilih Lasso menggunakan data terpisah untuk menghindari overfitting seleksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) gunakan separuh data untuk seleksi fitur dengan Lasso; (2) estimasi ulang OLS dan uji-t pada separuh data sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fitur X_3 terpilih Lasso dengan koefisien tersusut 0,45 akibat alpha = 0,10, estimasi ulang OLS pada data baru memberi estimasi tak bias sekitar 0,55. Latihan: Setelah Lasso memilih 4 dari 30 fitur pada data latih, jelaskan urutan pemisahan data (sample splitting) agar inferensi OLS pasca-seleksi tidak terlalu optimistis.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji-t standar pada data yang sama tempat Lasso dijalankan menghasilkan p-value yang terlalu optimistis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani tujuan prediktif Lasso ke tujuan eksplanatori Bab 1-4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan Lasso lalu membuang fitur nol dan menghitung p-value OLS di dataset latih yang persis sama seolah seleksi tidak pernah terjadi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Elastic Net dan Pemilihan Hiperparameter Regularisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan kekuatan penalti L1 dan L2 dalam Elastic Net untuk menangani fitur berkorelasi dalam jumlah besar, sekaligus menetapkan protokol perbandingan objektif antar-model.</p>

  <details>
  <summary><h3>A. Formulasi Elastic Net dan parameter pencampur l1_ratio</h3></summary>

  <p><strong>Brief:</strong> Formulasi Elastic Net dan parameter pencampur l1_ratio — Merumuskan fungsi biaya gabungan L1-L2 serta memetakan kasus khusus Ridge dan Lasso.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Merumuskan fungsi biaya gabungan L1-L2 serta memetakan kasus khusus Ridge dan Lasso.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk objektif scikit-learn; peran alpha dan l1_ratio (rho); sifat grouping effect untuk fitur berkorelasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>min_w (1/(2n))||y - Xw||_2^2 + alpha * l1_ratio * ||w||_1 + 0,5 * alpha * (1 - l1_ratio) * ||w||_2^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan l1_ratio = 1 untuk Lasso murni, mendekati 0 untuk efek Ridge, dan rentang 0,1-0,9 untuk kombinasi seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika alpha = 0,20 dan l1_ratio = 0,70, bobot penalti L1 = 0,20 * 0,70 = 0,14 dan koefisien kuadrat L2 = 0,5 * 0,20 * 0,30 = 0,03. Latihan: Dengan b = [2, -3], alpha = 0,5, dan l1_ratio = 0,4, hitung total nilai penalti Elastic Net: alpha * [rho * ||b||_1 + 0,5 * (1 - rho) * ||b||_2^2].</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi scikit-learn mencatat nilai l1_ratio &lt;= 0,01 kurang andal secara numerik tanpa rangkaian alpha khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi keterbatasan Subbab 14C sekaligus tetap menawarkan seleksi variabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar arti l1_ratio di scikit-learn dengan parameter alpha pada paket glmnet di R.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>B. Efek pengelompokan (grouping effect) pada fitur berkorelasi</h3></summary>

  <p><strong>Brief:</strong> Efek pengelompokan (grouping effect) pada fitur berkorelasi — Membuktikan secara intuitif mengapa komponen L2 menarik koefisien fitur kembar bersama-sama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Membuktikan secara intuitif mengapa komponen L2 menarik koefisien fitur kembar bersama-sama.</p>

  <h4>Poin bahasan</h4>
  <p>Konveksitas ketat dari suku L2; stabilitas seleksi grup fitur; kemampuan memilih lebih dari n variabel saat p &gt; n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan penalti L2 menjaga agar variabel yang sangat berkorelasi cenderung masuk atau keluar bersama dengan bobot hampir setara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji grouping effect dengan membandingkan besar bobot dua fitur berkorelasi tinggi r &gt; 0,90 di bawah Lasso vs Elastic Net.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua indikator keuangan berkorelasi r = 0,95 mendapat bobot [0,52; 0,49] pada Elastic Net dibanding [0,99; 0,00] yang labil pada Lasso. Latihan: Jelaskan perbedaan perilaku koefisien Elastic Net (l1_ratio = 0,5) vs Lasso murni (l1_ratio = 1,0) pada 3 fitur yang saling berkorelasi r = 0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil grouping tetap dipengaruhi penyetaraan skala fitur sebelum estimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penanganan multikolinearitas Bab 8 untuk kasus prediktor banyak.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih l1_ratio = 0,99 ketika tujuan utamanya adalah menstabilkan gugus fitur berkorelasi kuat.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>C. Pemilihan model: aturan satu simpangan baku (one-standard-error rule)</h3></summary>

  <p><strong>Brief:</strong> Pemilihan model: aturan satu simpangan baku (one-standard-error rule) — Memilih nilai alpha yang lebih sederhana ketika kinerjanya setara secara statistik dengan titik minimum CV.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Memilih nilai alpha yang lebih sederhana ketika kinerjanya setara secara statistik dengan titik minimum CV.</p>

  <h4>Poin bahasan</h4>
  <p>Rata-rata dan SE galat CV; prinsip parsimoni; pengurangan risiko overfitting terhadap variasi acak lipatan CV.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih alpha terbesar (model paling sederhana) yang rata-rata galat CV-nya memenuhi CV(alpha) &lt;= CV_min + SE(CV_min).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) temukan CV_min dan SE-nya pada alpha*; (2) tarik ambang horizontal CV_min + SE; (3) ambil alpha terbesar di bawah ambang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika CV_min RMSE = 2,00 dengan SE = 0,10, batas atas adalah 2,10; jika alpha = 0,50 memberi RMSE = 2,08 dengan 6 fitur (vs 14 fitur pada alpha = 0,10), pilih alpha = 0,50. Latihan: Jika MSE minimum validasi silang adalah 12,0 (SE = 0,8) pada alpha = 0,1, kandidat alpha manakah yang dipilih aturan 1-SE antara alpha = 0,5 (MSE = 12,6) dan alpha = 2,0 (MSE = 13,5)?</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk kompetisi prediksi murni dengan sinyal kuat, kadang minimum absolut lebih disukai daripada one-SE rule.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan pemilihan model di Bab 13-15 lebih kokoh terhadap derau sampel.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih model 25 fitur hanya karena RMSE CV-nya 0,001 lebih rendah dibanding model 8 fitur.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>D. Regularisasi pada regresi logistik (alpha, C, dan l1_ratio)</h3></summary>

  <p><strong>Brief:</strong> Regularisasi pada regresi logistik (alpha, C, dan l1_ratio) — Menerapkan penalti L2, L1, dan Elastic Net langsung pada fungsi biaya log-loss regresi logistik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Menerapkan penalti L2, L1, dan Elastic Net langsung pada fungsi biaya log-loss regresi logistik.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter regularisasi scikit-learn C = 1/alpha pada rilis stabil umum (serta penyesuaian ke alpha pada rilis terbaru yang memigrasikan antarmuka C); solver saga untuk Elastic Net.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Objektif: (1/n) * sum logloss + alpha * l1_ratio / n * ||w||_1 + 0,5 * alpha * (1 - l1_ratio) / n * ||w||_2^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameter alpha &gt;= 0 pada versi scikit-learn modern (atau catat C = 1/alpha pada kode lama); gunakan solver=&#x27;saga&#x27; bila memakai Elastic Net.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai alpha = 0,10 bersesuaian dengan C = 1 / 0,10 = 10 (regularisasi lebih lemah); alpha = 10 bersesuaian dengan C = 0,10 (regularisasi lebih kuat). Latihan: Konversikan nilai kekuatan regularisasi alpha = 0,25 menjadi parameter kebalikan C pada LogisticRegression scikit-learn stabil (C = 1 / alpha) dan jelaskan arah penyusutannya saat C diperkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan versi sangat penting: pada scikit-learn v1.10, parameter C dinyatakan deprecated dan digantikan alpha.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10-11 (logistik) dengan seluruh teknik regularisasi Bab 12-15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai alpha yang lebih besar berarti regularisasi lebih lemah (terbalik dengan perilaku parameter lama C).</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>E. Matriks perbandingan komprehensif OLS, Ridge, Lasso, dan Elastic Net</h3></summary>

  <p><strong>Brief:</strong> Matriks perbandingan komprehensif OLS, Ridge, Lasso, dan Elastic Net — Merangkum keputusan pemilihan estimator berdasarkan kondisi data, interpretabilitas, dan metrik tujuan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Merangkum keputusan pemilihan estimator berdasarkan kondisi data, interpretabilitas, dan metrik tujuan.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel trade-off bias, varians, sparsity, ketahanan kolinearitas, dan kebutuhan scaling.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OLS: tak bias namun rentan kolinearitas; Ridge: stabil tanpa sparsity; Lasso: sparse namun labil pada grup kolinear; Elastic Net: kompromi keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks perbandingan untuk membenarkan secara tertulis mengapa satu model dipilih atas alternatif lainnya pada laporan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi kasus p = 40 fitur transaksi yang saling berkorelasi (VIF &gt; 15), Elastic Net mengungguli OLS (RMSE 0,68 vs 0,94) dan lebih stabil dari Lasso. Latihan: Tentukan model terbaik (OLS, Ridge, Lasso, atau Elastic Net) untuk kondisi p = 500, n = 120, fitur mengelompok dalam klaster berkorelasi tinggi, dan sertakan 1 alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan langsung terhadap Gradient Boosting atau Random Forest (Buku 06-11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan konseptual sebelum masuk ke praktik kode Python di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu jenis regularisasi secara dogmatis untuk semua dataset tanpa menjalankan benchmark pembanding OLS/Ridge.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html">scikit-learn Documentation: Lasso</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Implementasi Komputasi di Python dengan statsmodels dan scikit-learn</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori Bab 1-15 ke alur kode Python yang bersih, teruji, dan bebas kebocoran data menggunakan statsmodels (inferensi) dan scikit-learn (prediksi &amp; regularisasi).</p>

  <details>
  <summary><h3>A. Pemilihan pustaka: statsmodels untuk inferensi vs scikit-learn untuk prediksi</h3></summary>

  <p><strong>Brief:</strong> Pemilihan pustaka: statsmodels untuk inferensi vs scikit-learn untuk prediksi — Memahami perbedaan filosofi API antara kedua pustaka statistik utama di ekosistem Python.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Memahami perbedaan filosofi API antara kedua pustaka statistik utama di ekosistem Python.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan tabel inferensi (SE, t, p, CI) di statsmodels vs antarmuka fit/predict/Pipeline di scikit-learn; default intersep dan penalti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>statsmodels tidak menambahkan intersep otomatis (wajib sm.add_constant); scikit-learn menambahkan intersep dan pada LogisticRegression menerapkan penalti L2 default.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan statsmodels.formula.api (smf.ols / smf.logit) saat audit p-value dan residual dibutuhkan; gunakan sklearn.pipeline.Pipeline untuk validasi silang dan produksi skor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lupa memanggil sm.add_constant(X) di sm.OLS(y, X) memaksa garis melewati titik (0,0) dan mengubah nilai R^2 secara drastis. Latihan: Pilih pustaka utama (statsmodels atau scikit-learn) untuk (a) mengaudit p-value dan interval kepercayaan kebijakan publik, serta (b) menyetel alpha dengan Pipeline untuk prediksi produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pustaka Python statsmodels dan scikit-learn rilis stabil terkini (mencatat perbedaan minor parameter antar-versi bila ada); tidak membahas ekosistem R atau Julia secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan teknis langsung bagi implementasi Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan koefisien default LogisticRegression scikit-learn langsung dengan sm.Logit tanpa menonaktifkan penalti regularisasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a>; <a href="https://www.statsmodels.org/">statsmodels Documentation</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>B. Membangun model OLS dan audit tabel summary() di statsmodels</h3></summary>

  <p><strong>Brief:</strong> Membangun model OLS dan audit tabel summary() di statsmodels — Menjalankan regresi linear berganda, membaca seluruh statistik diagnostik, dan mengaktifkan SE robust.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Menjalankan regresi linear berganda, membaca seluruh statistik diagnostik, dan mengaktifkan SE robust.</p>

  <h4>Poin bahasan</h4>
  <p>Pembacaan coef, std err, t, P&gt;|t|, [0.025, 0.975], R-squared, Adj. R-squared, F-stat, Durbin-Watson, Jarque-Bera, dan Cond. No.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Opsi cov_type=&#x27;HC3&#x27; pada .fit(cov_type=&#x27;HC3&#x27;) menghasilkan standard error robust terhadap heteroskedastisitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan formula atau matriks X dengan konstanta; (2) panggil .fit() dan cetak .summary(); (3) bandingkan SE klasik vs HC3 bila heteroskedastisitas terdeteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model pendapatan dengan heteroskedastisitas, SE b_1 naik dari 0,12 (klasik) menjadi 0,19 (HC3), mengubah t dari 2,50 menjadi 1,58 (tidak lagi signifikan pada 5%). Latihan: Dari cuplikan output summary() dengan R^2 = 0,68, Prob(F-statistic) = 0,0002, dan Condition No. = 450, tuliskan 2 temuan utama yang wajib dilaporkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model campuran (MixedLM) atau deret waktu state-space statsmodels.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh uji Bab 4 dan Bab 6 ke keluaran nyata perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pesan peringatan &#x27;Notes: [2] The condition number is large&#x27; pada bagian bawah tabel summary().</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a>; <a href="https://www.statsmodels.org/">statsmodels Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Menghitung VIF dan jarak Cook secara terprogram</h3></summary>

  <p><strong>Brief:</strong> Menghitung VIF dan jarak Cook secara terprogram — Mengotomatiskan pemeriksaan multikolinearitas dan observasi berpengaruh dalam satu fungsi audit.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Mengotomatiskan pemeriksaan multikolinearitas dan observasi berpengaruh dalam satu fungsi audit.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan variance_inflation_factor(exog, exog_idx) setelah menyertakan kolom konstanta (sm.add_constant) dan/atau menstandardisasi matriks exog bila diperlukan; akses influence = model.get_influence().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>statsmodels.stats.outliers_influence.variance_inflation_factor(exog, exog_idx). Catatan kompatibilitas: standar rilis statsmodels seri 0.14.x hanya menerima (exog, exog_idx) tanpa parameter standardize; pastikan kolom konstanta ditambahkan dengan sm.add_constant sebelum menghitung VIF (beberapa rilis lebih baru dapat menyediakan opsi tambahan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan exog memuat kolom konstanta, hitung VIF tiap prediktor non-konstanta, lalu ekstrak cooks_distance dari get_influence().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi audit menandai kolom x_3 karena VIF = 12,4 (&gt; 10) dan baris ke-47 karena Cook&#x27;s Distance = 1,18 (&gt; 1). Latihan: Tuliskan 3 baris kode Python yang memanggil variance_inflation_factor(X_const, i) dengan sm.add_constant(X) terlebih dahulu serta mengekstrak cooks_distance dari get_influence().</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk model logistik, VIF dari matriks eksogen memeriksa kolinearitas fitur asli, bukan matriks berbobot IRLS.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan konsep Bab 7 dan Bab 8 dalam bentuk skrip uji otomatis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung VIF di statsmodels tanpa menambahkan kolom intersep sehingga nilai VIF melambung ratusan kali lipat palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html">statsmodels Documentation: variance_inflation_factor</a></p>
  </details>

  <details>
  <summary><h3>D. Merakit Pipeline bebas kebocoran untuk Ridge, Lasso, dan Elastic Net</h3></summary>

  <p><strong>Brief:</strong> Merakit Pipeline bebas kebocoran untuk Ridge, Lasso, dan Elastic Net — Menggabungkan pra-pemrosesan dan tuning hiperparameter dalam satu objek Pipeline yang aman.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Menggabungkan pra-pemrosesan dan tuning hiperparameter dalam satu objek Pipeline yang aman.</p>

  <h4>Poin bahasan</h4>
  <p>ColumnTransformer untuk fitur numerik/kategorikal; StandardScaler dan OneHotEncoder; GridSearchCV / CV estimator bawaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pipeline([(&#x27;prep&#x27;, preprocessor), (&#x27;model&#x27;, Ridge())]) menjamin seluruh transformasi dihitung murni dari lipatan latih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bungkus scaler/encoder dan estimator di Pipeline; (2) jalankan GridSearchCV atau RidgeCV/ElasticNetCV; (3) evaluasi sekali saja di X_test.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menentukan param_grid = {&#x27;model__alpha&#x27;: np.logspace(-3, 3, 25)} mencari 25 titik alpha across 5-fold CV (125 fit total) tanpa kebocoran skala. Latihan: Rancang urutan langkah Pipeline scikit-learn berisi SimpleImputer, StandardScaler, dan RidgeCV lalu jelaskan mengapa fit() tidak boleh dipanggil pada data uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelacakan eksperimen MLOps (MLflow/W&amp;B).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin standar reproduksibilitas Subbab 1D dan Subbab 12E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil StandardScaler().fit_transform(X) sebelum memanggil train_test_split.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html">scikit-learn Documentation: Lasso</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a></p>
  </details>

  <details>
  <summary><h3>E. Pengujian unit model dan validasi konsistensi prediksi</h3></summary>

  <p><strong>Brief:</strong> Pengujian unit model dan validasi konsistensi prediksi — Memastikan model regresi yang disimpan aman dipakai ulang dan menghasilkan angka stabil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Memastikan model regresi yang disimpan aman dipakai ulang dan menghasilkan angka stabil.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan NaN/Inf pada input; uji bentuk dan rentang keluaran; pengujian deterministik; pelacakan versi pustaka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Assertion kunci: tidak ada nilai prediksi NaN, seluruh probabilitas logistik berada di [0, 1], dan selisih prediksi ulang &lt; 1e-12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis skrip verifikasi yang memeriksa satu baris referensi, menguji input batas ekstrem, dan menyimpan koefisien/metadata versi paket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit test gagal secara cepat ketika kolom input baru bertukar urutan atau memuat nilai tak terhingga sebelum skor kredit dikirim ke layanan produksi. Latihan: Tuliskan 2 asersi pengujian unit (assert) untuk memastikan keluaran model probabilitas berada di rentang [0, 1] dan tidak mengandung nilai NaN.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian perangkat lunak menyeluruh (CI/CD, mocking) dibahas pada rumpun Pengujian Perangkat Lunak dan QA (Buku 24-29).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas model statistik dengan prinsip testing dari Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendeploy bobot koefisien ke sistem produksi tanpa menyimpan parameter mean/std dari scaler pelatihan.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi Industri: Prediksi, Credit Scoring, dan Pemodelan Risiko</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana regresi linear, logistik, dan teregularisasi diterapkan secara nyata pada tiga domain inti: peramalan nilai kontinu, penilaian risiko kredit, dan pemodelan retensi/klaim.</p>

  <details>
  <summary><h3>A. Prediksi harga dan permintaan dengan regresi teregularisasi</h3></summary>

  <p><strong>Brief:</strong> Prediksi harga dan permintaan dengan regresi teregularisasi — Memodelkan target bernilai positif miring kanan menggunakan transformasi log dan Elastic Net.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Memodelkan target bernilai positif miring kanan menggunakan transformasi log dan Elastic Net.</p>

  <h4>Poin bahasan</h4>
  <p>Pemodelan properti atau harga sewa; evaluasi MAE, RMSE, dan MAPE; stabilitas saat fitur lokasi dan fasilitas berkorelasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MAPE = (100% / n) * sum |(y_i - y_hat_i) / y_i| (waspadai nilai y_i mendekati nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) uji log(Y) untuk meredam skewness; (2) tangani fitur fasilitas dengan Elastic Net; (3) laporkan galat dalam satuan rupiah asli (RMSE/MAE).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model log-harga properti menurunkan RMSE validasi dari Rp185 juta (OLS mentah dengan VIF 18) menjadi Rp132 juta (Elastic Net). Latihan: Pada prediksi harga properti dengan RMSE log-harga = 0,12, perkirakan kisaran persentase galat harga pada skala asli (sekitar exp(0,12) - 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Peramalan deret waktu musiman ARIMA/Prophet berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan transformasi Bab 5 dan regularisasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan MAPE pada data permintaan yang memuat banyak nilai aktual 0 sehingga terjadi pembagian dengan nol.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html">scikit-learn Documentation: ElasticNet</a></p>
  </details>

  <details>
  <summary><h3>B. Credit scoring dan transformasi logit menjadi poin skor</h3></summary>

  <p><strong>Brief:</strong> Credit scoring dan transformasi logit menjadi poin skor — Membangun kartu skor risiko kredit transparan dari koefisien regresi logistik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Membangun kartu skor risiko kredit transparan dari koefisien regresi logistik.</p>

  <h4>Poin bahasan</h4>
  <p>Probability of Default (PD); skala Points to Double the Odds (PDO); interpretabilitas bagi audit regulator; pemetaan tier risiko.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Score = Offset + Factor * ln((1 - PD) / PD), dengan Factor = PDO / ln(2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan target skor (misalnya 600 pada odds 20:1) dan PDO (misalnya 20 poin), lalu hitung Factor = 20 / 0,6931 = 28,85 dan Offset = 600 - Factor * ln(20) = 513,56.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika odds lancar terhadap gagal bayar naik dua kali lipat dari 20:1 ke 40:1, skor kredit naik tepat sebesar 20 poin dari 600 menjadi 620. Latihan: Dengan parameter PDO = 20, base score = 600 pada base odds = 50:1, hitung Factor = PDO / ln(2) dan Offset untuk konversi log-odds ke poin skor.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik binning Weight of Evidence (WoE) tingkat lanjut dibahas ringkas sebagai pelengkap standar industri perbankan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung konsep odds dan log-odds dari Bab 9-10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah probabilitas menjadi skor tanpa memeriksa kalibrasi aktual di tiap pita risiko.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a></p>
  </details>

  <details>
  <summary><h3>C. Pemodelan Expected Loss dan ambang persetujuan berisiko</h3></summary>

  <p><strong>Brief:</strong> Pemodelan Expected Loss dan ambang persetujuan berisiko — Mengintegrasikan keluaran probabilitas logistik ke perhitungan risiko keuangan terukur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Mengintegrasikan keluaran probabilitas logistik ke perhitungan risiko keuangan terukur.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen PD, LGD (Loss Given Default), dan EAD (Exposure at Default); strategi cutoff persetujuan; simulasi trade-off volume vs NPL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EL = PD * LGD * EAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PD dari regresi logistik terkalibrasi, kalikan dengan estimasi LGD dan EAD tiap pinjaman, lalu bandingkan terhadap margin keuntungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pinjaman EAD = Rp100.000.000, LGD = 40%, dan PD prediksi = 5%, Expected Loss = 0,05 * 0,40 * 100.000.000 = Rp2.000.000. Latihan: Jika PD = 0,04, LGD = 0,45, dan EAD = Rp200 juta, hitung Expected Loss (EL) per fasilitas kredit tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Model estimasi LGD penuh dengan distribusi beta/two-stage berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan prinsip ambang biaya optimal dari Subbab 11F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas persetujuan pinjaman hanya untuk memaksimalkan ROC-AUC tanpa menghitung nilai rupiah kerugian.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>D. Prediksi churn dan alokasi anggaran retensi berbasis risiko</h3></summary>

  <p><strong>Brief:</strong> Prediksi churn dan alokasi anggaran retensi berbasis risiko — Mengoptimalkan kampanye retensi dengan memeringkat pelanggan berdasarkan probabilitas berhenti.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Mengoptimalkan kampanye retensi dengan memeringkat pelanggan berdasarkan probabilitas berhenti.</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran lift dan decile chart; pemilihan top-K% pelanggan; kalkulasi ROI intervensi retensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lift pada desil teratas = (Tingkat churn desil 1) / (Tingkat churn rata-rata populasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan pelanggan dari PD/churn tertinggi, bagi menjadi 10 desil, hitung jumlah churn yang tertangkap pada 20% pelanggan teratas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika churn rata-rata 5% dan desil teratas mencatat 20% churn, maka Lift = 20% / 5% = 4,0x (empat kali lebih efisien dari target acak). Latihan: Sebuah kampanye retensi menargetkan 500 pelanggan dengan peluang churn rata-rata 0,30, margin Rp1 juta/pelanggan, dan biaya insentif Rp150 ribu/pelanggan; hitung ekspektasi nilai bersih jika tingkat keberhasilan retensi 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan uplift/kausal kuesioner eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan evaluasi PR-AUC dan pemeringkatan dari Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim kupon diskon retensi ke seluruh pelanggan alih-alih fokus ke segmen berisiko tinggi dengan nilai ekonomi besar.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>E. Pemantauan stabilitas model skor pasca-produksi</h3></summary>

  <p><strong>Brief:</strong> Pemantauan stabilitas model skor pasca-produksi — Mendeteksi penurunan performa atau pergeseran distribusi fitur dan prediksi seiring waktu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Mendeteksi penurunan performa atau pergeseran distribusi fitur dan prediksi seiring waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Population Stability Index (PSI) fitur/skor; pemantauan tingkat kejadian aktual vs prediksi; pemicu kalibrasi ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PSI = sum_b (Actual_b - Expected_b) * ln(Actual_b / Expected_b); ambang umum: &lt; 0,10 stabil, 0,10-0,25 pantau, &gt; 0,25 pergeseran besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan distribusi skor bulanan produksi terhadap distribusi validasi awal menggunakan binning kuantil tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu bin memiliki Expected = 0,10 dan Actual = 0,20, kontribusinya adalah (0,20 - 0,10) * ln(0,20 / 0,10) = +0,0693. Latihan: Jika proporsi aktual di suatu bin adalah 0,18 dan proporsi referensi 0,10, hitung kontribusi bin tersebut terhadap PSI: (0,18 - 0,10) * ln(0,18 / 0,10).</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi alerting otomatis pada pipeline data dibahas pada Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kendali kualitas data (Buku 17) dengan pemodelan risiko regresi buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan model skor kredit berjalan bertahun-tahun tanpa memeriksa apakah populasi pemohon sudah bergeser.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu End-to-End dan Pelaporan Model</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh siklus kerja dari eksplorasi awal, diagnostik asumsi, perbandingan model, hingga penyusunan laporan teknis dan ringkasan eksekutif yang dapat diaudit.</p>

  <details>
  <summary><h3>A. Merancang eksperimen end-to-end regresi linear vs teregularisasi</h3></summary>

  <p><strong>Brief:</strong> Merancang eksperimen end-to-end regresi linear vs teregularisasi — Menjalankan alur lengkap untuk memprediksi respons kontinu dari data mentah hingga evaluasi set uji.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menjalankan alur lengkap untuk memprediksi respons kontinu dari data mentah hingga evaluasi set uji.</p>

  <h4>Poin bahasan</h4>
  <p>Audit awal &amp; EDA; split train-test; baseline rata-rata; OLS + diagnostik residual/VIF; perbandingan Ridge, Lasso, dan Elastic Net.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline konstan (prediksi selalu y_bar_train) menetapkan batas bawah kinerja yang wajib dilampaui seluruh model regresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bangun baseline dan OLS; (2) audit VIF, Cook&#x27;s Distance, Q-Q plot, dan HC3; (3) latih Ridge/Lasso/Elastic Net via CV; (4) pilih pemenang dan uji sekali di test set.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi kasus p = 18 fitur, baseline RMSE = 14,5, OLS RMSE = 6,8 (tapi 4 fitur VIF &gt; 10), dan Ridge optimal RMSE = 5,4 (penurunan 20,6% dari OLS). Latihan: Rancang tabel pembanding akhir 4 model (OLS, Ridge, Lasso, Elastic Net) yang mencantumkan RMSE validasi silang, jumlah fitur aktif, dan parameter regularisasi terpilih.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh langkah menggunakan pustaka statistik standar tanpa beralih ke algoritma tree-based (Buku 06-11).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 2-8 dan Bab 12-16 dalam satu proyek utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan model Ridge hasil CV langsung pada set uji untuk memilih nilai alpha.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a>; <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html">scikit-learn Documentation: Ridge</a>; <a href="https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html">statsmodels Documentation: OLS Linear Regression</a></p>
  </details>

  <details>
  <summary><h3>B. Merancang eksperimen end-to-end regresi logistik biner</h3></summary>

  <p><strong>Brief:</strong> Merancang eksperimen end-to-end regresi logistik biner — Menjalankan alur penuh pemodelan risiko biner dari pra-pemrosesan hingga penetapan ambang biaya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Menjalankan alur penuh pemodelan risiko biner dari pra-pemrosesan hingga penetapan ambang biaya.</p>

  <h4>Poin bahasan</h4>
  <p>Stratified split; pemeriksaan EPV dan separasi; sm.Logit untuk Odds Ratio; LogisticRegression teregularisasi untuk prediksi; kalibrasi &amp; tau*.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Stratified split mempertahankan rasio kelas positif yang identik antara set latih dan set uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) audit prevalensi dan EPV; (2) bandingkan model logistik L2/L1/Elastic Net dengan 5-fold Stratified CV; (3) laporkan ROC-AUC, PR-AUC, Brier Score, dan kurva kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model logistik L2 terpilih meraih ROC-AUC = 0,83, PR-AUC = 0,44 (prevalensi 8%), Brier = 0,061, dan menurunkan biaya salah klasifikasi 28% pada ambang tau* = 0,15. Latihan: Susun daftar periksa 4 item evaluasi akhir model regresi logistik (ROC-AUC, PR-AUC, Brier Score, dan ambang biaya optimal) beserta alasan memilih ambang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Model multikelas hanya disebut sebagai opsi ekstensi masa depan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 9-11 dan Subbab 15D dalam satu alur produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan ROC-AUC tinggi saja tanpa menyertakan Brier Score atau uji kalibrasi pada model risiko.</p>

  <p><strong>Sumber:</strong> <a href="https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html">scikit-learn Documentation: LogisticRegression</a>; <a href="https://www.statsmodels.org/">statsmodels Documentation</a></p>
  </details>

  <details>
  <summary><h3>C. Audit reproduksibilitas dan daftar periksa kendali mutu</h3></summary>

  <p><strong>Brief:</strong> Audit reproduksibilitas dan daftar periksa kendali mutu — Memverifikasi bahwa kode, data, asumsi, dan keluaran angka memenuhi standar audit independen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Memverifikasi bahwa kode, data, asumsi, dan keluaran angka memenuhi standar audit independen.</p>

  <h4>Poin bahasan</h4>
  <p>Checklist 10 butir (split terkunci, scaler dalam pipeline, VIF/residual dicek, SE robust dipertimbangkan, seed tetap, versi paket tercatat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas tercapai apabila pihak ketiga dengan data dan kode yang sama memperoleh angka koefisien serta metrik identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit pra-rilis dengan mencentang setiap butir sebelum menyerahkan laporan kepada pemangku kepentingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguncian random_state = 42 serta penyimpanan tabel koefisien dan parameter scaler memungkinkan reproduksi skor tepat hingga 6 angka desimal. Latihan: Tuliskan 3 butir verifikasi reproduksibilitas (seed acak tetap, versi pustaka tercatat, dan pemisahan train/test terkunci) untuk paket eksperimen n = 5.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola arsip enterprise berskala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan tradisi disiplin mutu dari Buku 17 dan Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter atau menghapus outlier secara manual di notebook tanpa mencatat alasannya di laporan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a></p>
  </details>

  <details>
  <summary><h3>D. Struktur laporan teknis dan ringkasan eksekutif</h3></summary>

  <p><strong>Brief:</strong> Struktur laporan teknis dan ringkasan eksekutif — Menyajikan temuan statistik secara tajam untuk dua audiens berbeda: tim teknis dan manajemen bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Menyajikan temuan statistik secara tajam untuk dua audiens berbeda: tim teknis dan manajemen bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan eksekutif berbasis dampak rupiah/risiko; tabel koefisien + CI/OR; grafik diagnostik kunci; bagian keterbatasan eksplisit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan dua lapis: 1 halaman keputusan bisnis di depan diikuti lampiran metodologi, asumsi, dan diagnostik lengkap di belakang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan tiga elemen wajib di bagian depan: (1) kinerja dibanding baseline; (2) faktor pendorong utama beserta rentang ketidakpastian; (3) batas domain penerapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan menyatakan: model memangkas potensi gagal bayar Rp1,4 miliar/kuartal dengan tingkat penolakan nasabah lancar tetap di bawah 6%. Latihan: Ringkas temuan model regresi (R^2 uji = 0,74, RMSE = Rp12 juta, fitur teratas = luas &amp; lokasi) dalam 2 kalimat eksekutif non-teknis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menulis kode HTML laporan dashboard interaktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan komunikasi analitik dengan standar pelaporan Buku 18-19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh tabel output mentah summary() statsmodels di halaman pertama laporan manajemen.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/">NIST/SEMATECH e-Handbook of Statistical Methods</a>; <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

  <details>
  <summary><h3>E. Jembatan konseptual menuju Pembelajaran Mesin Klasik (Buku 06-11)</h3></summary>

  <p><strong>Brief:</strong> Jembatan konseptual menuju Pembelajaran Mesin Klasik (Buku 06-11) — Menutup cakupan statistik regresi klasik dan memetakan kapan pembaca perlu beralih ke model non-linear.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Menutup cakupan statistik regresi klasik dan memetakan kapan pembaca perlu beralih ke model non-linear.</p>

  <h4>Poin bahasan</h4>
  <p>Tanda sinyal bahwa hubungan non-linear terlalu kuat bagi regresi parametrik; perbandingan filosofis parametrik vs algoritma pohon/kernel; peta buku lanjutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan buku: regresi linear, logistik, dan regularisasi parametrik selesai di sini; model non-parametrik (k-NN, SVM, Decision Tree, Random Forest, Boosting) dibahas di Buku 06-11 rumpun Pembelajaran Mesin Klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan residual sistematis yang tetap kuat setelah transformasi dan interaksi sebagai kriteria objektif untuk menjajaki model non-linear pada rumpun lanjutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila hubungan antara fitur dan target berbentuk interaksi berlapis kompleks tanpa bentuk analitik jelas, tim beralih menguji Random Forest sebagai pembanding di proyek terpisah. Latihan: Identifikasi 1 pola hubungan non-linear atau interaksi tingkat tinggi yang membuat tim perlu beralih dari regresi linear/logistik ke metode pohon keputusan di Buku 06–11.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan algoritma pelatihan pohon keputusan atau SVM di buku ini demi menjaga batas cakupan ketat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seri Sains Data dan Statistika Terapan (Buku 18-20) secara utuh dan terarah.</p>

  <h4>Kesalahan umum</h4>
  <p>Beralih ke model kotak hitam kompleks tanpa terlebih dahulu membuat baseline regresi linear/logistik teregularisasi yang bersih.</p>

  <p><strong>Sumber:</strong> <a href="https://www.statlearning.com/">An Introduction to Statistical Learning (ISLR/ISLP Official Site)</a></p>
  </details>

</details>
