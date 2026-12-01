<h1>Model Evaluation: Cross-Validation dan Metrics</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Evaluasi model (cross-validation: k-fold, stratified; metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; overfitting/underfitting); aplikasi (ML produksi). TIDAK membahas feature engineering (dibahas di Buku 08)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini; Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bukti dan data mengenai overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata; Batas keabsahan dan kegagalan model overfitting/underfitting); Teknik pengukuran yang terkait dengan overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") dan subbab berikutnya ("Sintesis sementara mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai overfitting/underfitting) dalam bukti dan data mengenai overfitting/underfitting)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai overfitting/underfitting). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified; Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified; Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata; Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok hubungan dasar evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada kasus nyata pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan evaluasi model (cross-validation: k-fold, stratified pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai evaluasi model (cross-validation: k-fold dalam parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme overfitting/underfitting) langkah demi langkah; Salah tafsir yang lazim mengenai overfitting/underfitting); Pertanyaan terbuka terkait overfitting/underfitting); Sejarah singkat pemahaman tentang overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam teknik analisis terkait overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait overfitting/underfitting). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sejarah perkembangan pemahaman tentang overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme overfitting/underfitting) langkah demi langkah; Penerapan overfitting/underfitting) pada kasus nyata; Batas keabsahan dan kegagalan model overfitting/underfitting); Salah tafsir yang lazim mengenai overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting/underfitting)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting/underfitting) dalam sejarah perkembangan pemahaman tentang overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting/underfitting). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (ML produksi); Batas keabsahan dan kegagalan model aplikasi (ML produksi); Pertanyaan terbuka terkait aplikasi (ML produksi); Sejarah singkat pemahaman tentang aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Pokok kegagalan model aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (ML produksi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam parameter penentu dan sensitivitasnya pada aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Overfitting/underfitting)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian overfitting/underfitting) dan kedudukannya dalam bab ini; Mekanisme overfitting/underfitting) langkah demi langkah; Bukti, data, dan contoh pendukung overfitting/underfitting); Batas keabsahan dan kegagalan model overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan overfitting/underfitting) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme overfitting/underfitting) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam overfitting/underfitting)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini overfitting/underfitting) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam overfitting/underfitting)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam overfitting/underfitting)</li>
    <li>Pokok kegagalan model overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam overfitting/underfitting). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting/underfitting)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting/underfitting) dalam overfitting/underfitting)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam overfitting/underfitting). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui mekanisme aplikasi (ML produksi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (ML produksi); Penerapan aplikasi (ML produksi) pada kasus nyata; Teknik pengukuran yang terkait dengan aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (ML produksi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (ML produksi) langkah demi langkah dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Mekanisme aplikasi (ML produksi) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (ML produksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (ML produksi) pada kasus nyata dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (ML produksi) dalam pertanyaan terbuka seputar aplikasi (ML produksi)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (ML produksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai aplikasi (ML produksi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (ML produksi); Salah tafsir yang lazim mengenai aplikasi (ML produksi); Teknik pengukuran yang terkait dengan aplikasi (ML produksi); Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (ML produksi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (ML produksi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (ML produksi) dalam bukti dan data mengenai aplikasi (ML produksi)</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (ML produksi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified; Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified; Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified; Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok hubungan dasar evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok kegagalan model evaluasi model (cross-validation: k-fold pada subbab ini</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai evaluasi model (cross-validation: k-fold, stratified") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold, stratified</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam evaluasi model (cross-validation: k-fold dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified</li>
    <li>Pokok stratified pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan evaluasi model (cross-validation: k-fold, stratified. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang evaluasi model (cross-validation: k-fold, stratified") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi kasus: overfitting/underfitting) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar overfitting/underfitting); Mekanisme overfitting/underfitting) langkah demi langkah; Bukti, data, dan contoh pendukung overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: overfitting/underfitting) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme overfitting/underfitting) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme overfitting/underfitting) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting/underfitting) langkah demi langkah dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme overfitting/underfitting) langkah demi langkah") dan subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam studi kasus: overfitting/underfitting) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: overfitting/underfitting) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: aplikasi (ML produksi) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (ML produksi); Penerapan aplikasi (ML produksi) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (ML produksi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (ML produksi) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (ML produksi) pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (ML produksi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (ML produksi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (ML produksi) pada kasus nyata dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (ML produksi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (ML produksi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (ML produksi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (ML produksi) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (ML produksi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (ML produksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (ML produksi) dalam studi kasus: aplikasi (ML produksi) pada sistem nyata</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (ML produksi) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (ML produksi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pengertian metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Penerapan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; kerangka kerja terkait: SVM efektif pada ruang berdimensi tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metrics: accuracy dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: XGBoost dan LightGBM unggul di kompetisi data; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Mekanisme metrics: accuracy, precision, recall, F1, ROC-AUC, log loss langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui pengertian overfitting/underfitting) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar overfitting/underfitting); Penerapan overfitting/underfitting) pada kasus nyata; Salah tafsir yang lazim mengenai overfitting/underfitting). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SVM efektif pada ruang berdimensi tinggi; kerangka kerja terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar overfitting/underfitting) pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian overfitting/underfitting) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan overfitting/underfitting) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan overfitting/underfitting) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting/underfitting) pada kasus nyata dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting/underfitting)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan overfitting/underfitting) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang overfitting/underfitting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting/underfitting) dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: data tak seimbang menilai dengan precision, recall, F1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan overfitting/underfitting) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting/underfitting)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss; Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok hubungan dasar metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metrics: accuracy pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok kegagalan model metrics: accuracy pada subbab ini</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Kerangka: residual adalah selisih prediksi dan nilai sebenarnya; dimensi hitung terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: Ridge dan Lasso menahan multikolinearitas dan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") dan subbab berikutnya ("Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metrics: accuracy, precision, recall, F1, ROC-AUC, log loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metrics: accuracy dalam studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata</li>
    <li>Pokok precision pada subbab ini</li>
    <li>Pokok recall pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metrics: accuracy, precision, recall, F1, ROC-AUC, log loss pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metrics: accuracy, precision, recall, F1, ROC-AUC, log loss") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Evaluation: Cross-Validation dan Metrics" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pembelajaran Mesin Klasik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: XGBoost dan LightGBM unggul di kompetisi data</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: nilai K optimal dipilih lewat validasi silang; kerangka kerja terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Ridge dan Lasso menahan multikolinearitas dan overfitting; kerangka kerja terkait: nilai K optimal dipilih lewat validasi silang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data tak seimbang menilai dengan precision, recall, F1; dimensi hitung terkait: residual adalah selisih prediksi dan nilai sebenarnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: model Evaluation: Cross-Validation dan Metrics dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
