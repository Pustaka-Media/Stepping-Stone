<h1>Kemometrika dan Machine Learning Analitik</h1>
<p><strong>Batas Cakupan:</strong> Buku ini membahas secara menyeluruh kemometrika lanjutan dan pengantar praktis machine learning untuk data kimia analitik (prapemrosesan spektra lanjutan, rekayasa dan seleksi fitur, klasifikasi klasik kNN/LDA/SIMCA/PLS-DA, Support Vector Machine/SVM, Random Forest dan metode ansambel, pengenalan jaringan saraf tiruan dangkal/MLP dan autoencoder spektral, validasi ketat dan pencegahan kebocoran data, ketidakseimbangan kelas, interpretabilitas model, domain keberlakuan/applicability domain, transfer kalibrasi antar-instrumen, klasifikasi spektra, prediksi sifat fisikokimia, autentikasi pangan/farmasi/herbal, serta penerapan di industri dan riset laboratorium). TIDAK membahas teori dan pembuktian matematis machine learning secara mendalam maupun arsitektur deep learning umum (Bidang 08 ILMU KOMPUTER, rumpun Pembelajaran Mesin Klasik), serta tidak mengulang dasar PCA/PLS pengantar (Buku 26) maupun evaluasi ketidakpastian ISO 17025 rinci (Buku 28).</p>

<h2>Referensi Utama</h2>
<ol>
<li>Brereton, R. G. (2007). Applied Chemometrics for Scientists. John Wiley &amp; Sons. ISBN 978-0-470-01686-2.</li>
<li>Varmuza, K., &amp; Filzmoser, P. (2009). Introduction to Multivariate Statistical Analysis in Chemometrics. CRC Press. ISBN 978-1-4200-5947-2.</li>
<li>Hastie, T., Tibshirani, R., &amp; Friedman, J. (2009). The Elements of Statistical Learning: Data Mining, Inference, and Prediction (Ed. 2). Springer. https://hastie.su.domains/ElemStatLearn/</li>
<li>Kuhn, M., &amp; Johnson, K. (2013). Applied Predictive Modeling. Springer. ISBN 978-1-4614-6848-6. https://doi.org/10.1007/978-1-4614-6849-3</li>
<li>Rinnan, Å., van den Berg, F., &amp; Engelsen, S. B. (2009). Review of the most common pre-processing techniques for near-infrared spectra. TrAC Trends in Analytical Chemistry, 28(10), 1201–1222. https://doi.org/10.1016/j.trac.2009.07.007</li>
<li>Breiman, L. (2001). Random Forests. Machine Learning, 45, 5–32. https://doi.org/10.1023/A:1010933404324</li>
<li>Cortes, C., &amp; Vapnik, V. (1995). Support-Vector Networks. Machine Learning, 20(3), 273–297. https://doi.org/10.1007/BF00994018</li>
<li>Wold, S., Sjöström, M., &amp; Eriksson, L. (2001). PLS-regression: a basic tool of chemometrics. Chemometrics and Intelligent Laboratory Systems, 58, 109–130. https://doi.org/10.1016/S0169-7439(01)00155-1</li>
<li>Liu, F. T., Ting, K. M., &amp; Zhou, Z.-H. (2008). Isolation Forest. Proceedings of the 2008 Eighth IEEE International Conference on Data Mining (ICDM), 413–422.</li>
<li>van der Maaten, L., &amp; Hinton, G. (2008). Visualizing Data using t-SNE. Journal of Machine Learning Research, 9, 2579–2605.</li>
<li>McInnes, L., Healy, J., &amp; Melville, J. (2018). UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction. arXiv:1802.03426.</li>
<li>Pomerantsev, A. L., &amp; Rodionova, O. Ye. (2014). Concept and role of extreme objects in PCA/SIMCA. Journal of Chemometrics, 28(5), 429–438.</li>
<li>Chen, T., &amp; Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785–794.</li>
<li>Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., &amp; Liu, T.-Y. (2017). LightGBM: A Highly Efficient Gradient Boosting Decision Tree. Advances in Neural Information Processing Systems (NeurIPS), 30.</li>
<li>Goodfellow, I., Bengio, Y., &amp; Courville, A. (2016). Deep Learning. MIT Press.</li>
<li>Lundberg, S. M., &amp; Lee, S.-I. (2017). A Unified Approach to Interpreting Model Predictions. Advances in Neural Information Processing Systems (NeurIPS), 30.</li>
<li>Shafer, G., &amp; Vovk, V. (2008). A Tutorial on Conformal Prediction. Journal of Machine Learning Research, 9, 371–421.</li>
<li>Wilkinson, M. D., dkk. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018.</li>
<li>World Health Organization (WHO) (2021). Guideline on data integrity. WHO Technical Report Series, No. 1033, Annex 4.</li>
</ol>

<h2>Daftar Bab Buku 29</h2>
<details>
<summary><h2>Bab 1: Lanskap Kemometrika Lanjutan dan Machine Learning Analitik</h2></summary>
<p><em>Konteks bab:</em> Bab pembuka memetakan evolusi kimia analitik dari analisis multivariat klasik menuju pemodelan prediktif modern berbasis pembelajaran mesin, sekaligus menegaskan batas peran kemometrika di laboratorium pengujian dan riset.</p>
<p><strong>Catatan:</strong> Tekankan orientasi data kimiawi (spektra, kromatogram, voltammogram, matriks sifat fisikokimia) dan hindari pembuktian matematis teori pembelajaran mesin umum.</p>
<details>
<summary><h3>A. Posisi Kemometrika dalam Kimia Analitik Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memosisikan kemometrika lanjutan sebagai jembatan antara akuisisi data instrumen multivariat dan pengambilan keputusan analitik.</p>
<h4>Poin bahasan</h4><p>Transformasi data berdimensi tinggi ($p \gg n$); perbedaan penekanan antara inferensi kausal, eksplorasi pola, dan prediksi akurat; sinergi dengan jaminan mutu laboratorium.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks data $\mathbf{X} \in \mathbb{R}^{n \times p}$ dengan $n$ sampel dan $p$ variabel (panjang gelombang, rasio $m/z$, pergeseran kimia); vektor respons $\mathbf{y} \in \mathbb{R}^n$ atau label kelas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pertanyaan analitik (eksplorasi, klasifikasi, atau regresi). 2. Petakan rasio $p/n$ dan korelasi antarvariabel. 3. Pilih paradigma pemodelan yang paling sederhana dan stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dataset NIR 120 sampel kopi dengan 700 kanal gelombang ($p/n = 5{,}83$) membutuhkan reduksi dimensi atau regularisasi. Latihan: Klasifikasikan 4 masalah laboratorium ke ranah eksplorasi, autentikasi, atau kuantifikasi.</p>
<h4>Batas Cakupan</h4><p>Membahas konteks strategis dan struktur data kimia; tidak mengulang aljabar matriks dasar. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi Bab 1.B dan seluruh alur kerja prapemrosesan di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Langsung memilih algoritma kompleks tanpa memeriksa struktur rasio $p/n$ dan kualitas data mentah.</p>
</details>
<details>
<summary><h3>B. Perbandingan Kemometrika Klasik dan Machine Learning Analitik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kekuatan, keterbatasan, dan asumsi utama metode linier kemometrika terhadap model nonlinier machine learning.</p>
<h4>Poin bahasan</h4><p>PCA/PLS/SIMCA versus SVM/Random Forest/MLP; peran kolinearitas spektra; kebutuhan jumlah sampel; kompromi interpretabilitas melawan fleksibilitas.</p>
<h4>Definisi &amp; notasi</h4><p>Bias-variansi: $\mathrm{E}[(y - \hat{f}(x))^2] = \mathrm{Bias}^2(\hat{f}) + \mathrm{Var}(\hat{f}) + \sigma_\varepsilon^2$; model parametrik vs nonparametrik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji linearitas hubungan $\mathbf{X}$ terhadap $\mathbf{y}$ dengan plot residu PLS. 2. Bandingkan galat validasi silang model linier dan nonlinier. 3. Pertahankan model linier bila selisih galat tidak bermakna.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi kadar air tablet memakai NIR sering sudah memadai dengan PLS (RMSEP 0,18%) dibandingkan Random Forest (0,21%) pada $n = 80$. Latihan: Susun matriks keputusan pemilihan metode untuk $n = 40$, $n = 200$, dan $n = 2000$.</p>
<h4>Batas Cakupan</h4><p>Hanya membandingkan pada tataran konseptual analitik; rincian matematis SVM/RF dibahas di Bab 9–11. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Merujuk ke dasar PCA/PLS pada Buku 26 dan mempersiapkan pemodelan terawasi di Bab 6–12.</p>
<h4>Kesalahan umum</h4><p>Menganggap metode machine learning selalu lebih unggul daripada PLS pada sampel kimia berukuran kecil.</p>
</details>
<details>
<summary><h3>C. Anatomi Alur Kerja Pemodelan Prediktif Laboratorium</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang alur kerja ujung-ke-ujung yang dapat direproduksi dari data mentah instrumen hingga penerapan rutin.</p>
<h4>Poin bahasan</h4><p>Tahap audit data, pemisahan data awal, prapemrosesan, seleksi fitur, penyetelan hiperparameter, validasi eksternal, interpretasi, serta pemantauan drift.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan tahapan kerja dari akuisisi data mentah, penguncian set uji, pemodelan tervalidasi, hingga pemantauan rutin.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tujuan dan kunci set uji eksternal sejak awal. 2. Rancang tahapan berurutan mulai prapemrosesan hingga validasi (rincian anti-kebocoran pada Bab 13.D). 3. Dokumentasikan versi perangkat lunak, seed acak, dan metrik penerimaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Skrip evaluasi FTIR yang menyisihkan 25% batch terpisah untuk pengujian akhir mencegah estimasi akurasi semu. Latihan: Gambarkan diagram alir pipeline untuk prediksi kadar gula sari buah.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tata kelola alur kerja analitik; tidak membahas MLOps rekayasa perangkat lunak skala besar. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi kerangka utama yang dirinci ulang secara ketat pada Bab 13 (Validasi) dan Bab 23 (Implementasi).</p>
<h4>Kesalahan umum</h4><p>Melompati tahap penguncian set uji atau tidak mendokumentasikan urutan langkah pemodelan.</p>
</details>
<details>
<summary><h3>D. Jenis Data Kimia Multivariat dan Karakteristik Derau</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali ciri statistik berbagai sumber data instrumen sehingga perlakuan prapemrosesan tepat sasaran.</p>
<h4>Poin bahasan</h4><p>Spektra UV-Vis/NIR/FTIR/Raman, kromatogram GC/HPLC, data LC-MS/GC-MS, voltammogram, serta tabel deskriptor fisikokimia; derau homoskedastik vs heteroskedastik.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau $\mathrm{SNR} = \mu_S / \sigma_N$; artefak pergeseran garis dasar, hamburan cahaya, dan pergeseran waktu retensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot tumpang-tindih seluruh spektra mentah. 2. Estimasi $\sigma_N$ pada jendela tanpa puncak analit. 3. Identifikasi artefak instrumental sebelum membangun model.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Spektra NIR bubuk mengalami efek hamburan multiplikatif akibat variasi ukuran partikel, sedangkan Raman rawan fluoresensi latar. Latihan: Tentukan jenis derau dominan dari tiga contoh spektra.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fisika spektroskopi mendalam; hanya sifat statistik data untuk pemodelan. Sumber: Brereton (2007); Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Mendasari pemilihan koreksi hamburan dan penghalusan di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan struktur derau antara data intensitas puncak kromatografi dan absorbansi kontinu.</p>
</details>
<details>
<summary><h3>E. Rancangan Pengambilan Sampel untuk Dataset Kemometrika</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan dataset mencakup keragaman matriks, konsentrasi, waktu, dan instrumen yang relevan di dunia nyata.</p>
<h4>Poin bahasan</h4><p>Stratifikasi berdasarkan kelas/rentang kadar, representasi variabilitas antar-batch dan musiman, serta prinsip ukuran sampel minimum untuk model terawasi.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio sampel per parameter efektif $n / k_{\text{eff}}$; ruang cakupan desain faktorial atau pengambilan sampel terstratifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan sumber variabilitas utama (asal geografis, pemasok, suhu, hari ukur). 2. Rancang matriks pengambilan sampel berimbang. 3. Sisihkan replikat teknis terpisah dari replikat biologis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Studi autentikasi madu membutuhkan sampel dari beragam musim panen dan lokasi geografis agar model tidak sekadar menghafal batch tunggal. Latihan: Hitung kebutuhan minimum batch untuk 3 asal dan 2 musim.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip rancangan dataset analitik; tidak membahas rancangan eksperimen optimasi reaksi penuh. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Berkaitan erat dengan strategi pemisahan data berkelompok pada Bab 13.C.</p>
<h4>Kesalahan umum</h4><p>Menjadikan replikat injeksi instrumen dari vial yang sama seolah-olah sampel independen di data latih dan uji.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Prapemrosesan Spektra dan Sinyal Multivariat Lanjutan</h2></summary>
<p><em>Konteks bab:</em> Bab ini menguraikan teknik koreksi garis dasar, efek hamburan, pergeseran puncak, dan penskalaan agar variasi kimiawi analit menonjol di atas artefak fisik.</p>
<p><strong>Catatan:</strong> Pastikan setiap metode dikaitkan dengan risiko distorsi informasi kimiawi dan kehilangan rasio sinyal-derau.</p>
<details>
<summary><h3>A. Koreksi Hamburan: MSC, EMSC, dan SNV</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan efek pergeseran aditif dan penguatan multiplikatif akibat variasi ukuran partikel atau panjang lintasan optik.</p>
<h4>Poin bahasan</h4><p>Perbedaan Multiplicative Scatter Correction (MSC) berbasis spektrum acuan versus Standard Normal Variate (SNV) per sampel; perluasan EMSC untuk interferensi kimiawi diketahui.</p>
<h4>Definisi &amp; notasi</h4><p>SNV: $x_{ij}^{\text{SNV}} = (x_{ij} - \bar{x}_i)/s_i$ (syarat $s_i > 0$, spektrum tidak datar); MSC: $x_i \approx a_i + b_i \bar{x}_{\text{ref}}$ sehingga $x_i^{\text{MSC}} = (x_i - a_i)/b_i$ (syarat $b_i \ne 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pada MSC, hitung $\bar{x}_{\text{ref}}$ hanya dari data latih. 2. Pada SNV, standarkan setiap baris spektrum secara mandiri. 3. Evaluasi apakah bentuk puncak utama tidak terbalik atau terdistorsi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Spektrum 4 kanal $[0{,}2; 0{,}4; 0{,}6; 0{,}8]$ memiliki $\bar{x}_i = 0{,}5$ dan simpangan baku sampel $s_i \approx 0{,}258$, menghasilkan $x^{\text{SNV}} \approx [-1{,}16; -0{,}39; +0{,}39; +1{,}16]$ sehingga variasi skala optik tereliminasi. Latihan: Hitung nilai SNV untuk spektrum $[1{,}0; 1{,}5; 2{,}0; 2{,}5]$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi spektra kontinu; tidak menurunkan teori optika hamburan Mie. Sumber: Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan pembandingan strategi prapemrosesan pada pipeline Bab 2.E dan validasi Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menghitung spektrum acuan MSC dari gabungan data latih dan uji sehingga memicu kebocoran informasi.</p>
</details>
<details>
<summary><h3>B. Penghalusan dan Turunan Savitzky-Golay</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan pita puncak yang tumpang tindih dan menghilangkan garis dasar miring melalui polinomial lokal.</p>
<h4>Poin bahasan</h4><p>Pemilihan lebar jendela ($w$ ganjil), orde polinomial ($p$), dan orde turunan ($d = 0, 1, 2$); trade-off resolusi pita melawan amplifikasi derau frekuensi tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Konvolusi koefisien Savitzky-Golay: $x_{i,j}^{(d)} = \sum_{m=-(w-1)/2}^{(w-1)/2} c_m^{(d,p,w)} x_{i,j+m}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji kombinasi $w \in \{7, 11, 15, 21\}$ dan $p \in \{2, 3\}$. 2. Pastikan $w$ tidak melebihi lebar setengah puncak (FWHM) tersempit. 3. Pantau penurunan SNR setelah turunan kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pita NIR overtone kedua C–H dan O–H yang saling tumpang tindih terpisah jelas pada turunan ke-2 Savitzky-Golay ($w=11$, $p=2$). Latihan: Bandingkan bentuk puncak Gaussian sebelum dan sesudah turunan ke-1 dan ke-2.</p>
<h4>Batas Cakupan</h4><p>Membahas penyetelan parameter praktis untuk spektra laboratorium; tidak membahas filter digital sinyal audio. Sumber: Rinnan, van den Berg & Engelsen (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Sering dikombinasikan dengan SNV/MSC sebelum pemodelan PLS-DA (Bab 6) atau SVM (Bab 9).</p>
<h4>Kesalahan umum</h4><p>Menggunakan turunan kedua dengan jendela terlalu sempit sehingga derau acak mendominasi spektrum.</p>
</details>
<details>
<summary><h3>C. Koreksi Garis Dasar: AsLS, AirPLS, dan Detrending</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan latar fluoresensi melengkung pada Raman atau drift termal pada kromatogram dan FTIR.</p>
<h4>Poin bahasan</h4><p>Detrending polinomial orde rendah; Asymmetric Least Squares (AsLS) dengan penalti kelengkungan $\lambda$ dan bobot asimetris $p$; adaptive iteratively reweighted Penalized Least Squares (airPLS).</p>
<h4>Definisi &amp; notasi</h4><p>AsLS meminimalkan $\sum_j w_j (x_j - z_j)^2 + \lambda \sum_j (\Delta^2 z_j)^2$ dengan $w_j = p$ jika $x_j > z_j$ dan $w_j = 1 - p$ jika $x_j \le z_j$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Atur parameter awal $\lambda = 10^5$ dan $p = 0{,}01$ untuk Raman. 2. Iterasikan bobot hingga konvergen. 3. Inspeksi visual agar tidak memotong kaki puncak lebar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Spektra Raman pigmen alami dengan fluoresensi kuat berhasil diratakan memakai AsLS ($\lambda = 10^6, p = 0{,}001$). Latihan: Evaluasi pengaruh mengubah $p$ dari $0{,}001$ ke $0{,}05$ terhadap residu puncak.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan parameter praktis; tidak menurunkan solusi aljabar sparse matriks penuh. Sumber: Rinnan, van den Berg & Engelsen (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Mendahului integrasi puncak dan klasifikasi spektra di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menerapkan koreksi garis dasar terlalu agresif hingga menghapus informasi lebar pita yang relevan secara kimia.</p>
</details>
<details>
<summary><h3>D. Penskalaan Variabel: Autoscaling, Pareto, dan Transformasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan skala pengaruh variabel dengan rentang intensitas berbeda tanpa meledakkan bobot derau.</p>
<h4>Poin bahasan</h4><p>Mean-centering, autoscaling (unit variance), Pareto scaling, vast scaling, transformasi logaritmik/akar kuadrat, dan normalisasi area/vektor $L_2$.</p>
<h4>Definisi &amp; notasi</h4><p>Autoscaling: $z_{ij} = (x_{ij} - \bar{x}_j)/s_j$; Pareto scaling: $z_{ij} = (x_{ij} - \bar{x}_j)/\sqrt{s_j}$ (keduanya mensyaratkan $s_j > 0$; buang variabel bervariansi nol terlebih dahulu).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan mean-centering saja untuk spektra terkalibrasi seragam. 2. Gunakan Pareto pada data metabolomik/LC-MS untuk meredam puncak kecil berderau. 3. Gunakan autoscaling pada tabel sifat fisikokimia berbeda satuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk vektor fitur $[2, 4, 6]$ ($\bar{x}_j = 4$, $s_j = 2$), autoscaling menghasilkan $[-1{,}0; 0; +1{,}0]$ sedangkan Pareto scaling menghasilkan $[-1{,}41; 0; +1{,}41]$; pada campuran pH dan konduktivitas, hal ini mencegah fitur berskala besar mendominasi jarak Euclidean. Latihan: Hitung skor z dan Pareto untuk vektor $[10, 15, 20]$.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk data numerik analitik; tidak membahas encoding teks kompleks. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Wajib dijalankan sebelum PCA/kNN/SVM (Bab 7 dan Bab 9) agar jarak metrik tidak bias skala.</p>
<h4>Kesalahan umum</h4><p>Melakukan autoscaling pada spektra yang memuat wilayah derau murni sehingga derau diberi bobot sama dengan puncak analit.</p>
</details>
<details>
<summary><h3>E. Penjajaran Puncak dan Evaluasi Kombinasi Prapemrosesan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatasi pergeseran posisi puncak antar-run kromatografi serta memilih kombinasi prapemrosesan secara objektif.</p>
<h4>Poin bahasan</h4><p>Correlation Optimized Warping (COW) dan Interval-based alignment untuk kromatogram; desain faktorial perbandingan kombinasi prapemrosesan dengan validasi silang.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan berbasis $\mathrm{RMSECV}$ atau $F_1$-score minimum serta indeks parsimoni jumlah parameter.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi prapemrosesan tunggal lebih dahulu sebagai pembanding. 2. Uji kombinasi urutan logis (misalnya penghalusan → koreksi garis dasar → SNV → centering). 3. Pilih urutan paling sederhana yang konsisten lintas lipatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penjajaran kromatogram GC minyak atsiri mengurangi pergeseran waktu retensi dari $\pm 0{,}15$ menit menjadi $< 0{,}02$ menit. Latihan: Rancang tabel uji 6 kombinasi prapemrosesan tanpa overfitting.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma dynamic time warping skala besar untuk deret waktu umum. Sumber: Rinnan, van den Berg & Engelsen (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menutup fondasi sinyal sebelum masuk ke deteksi pencilan (Bab 3) dan seleksi fitur (Bab 4).</p>
<h4>Kesalahan umum</h4><p>Memilih urutan prapemrosesan yang hanya memberi skor tinggi pada satu kali pembagian data uji.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Deteksi Pencilan, Anomali Spektral, dan Kualitas Data</h2></summary>
<p><em>Konteks bab:</em> Bab ini membahas identifikasi sampel menyimpang secara sistematis agar model prediktif tidak rusak oleh kesalahan preparasi, kontaminasi, atau kerusakan instrumen.</p>
<p><strong>Catatan:</strong> Bedakan dengan tegas antara pencilan analitik yang wajib dihapus dan sampel ekstrem sah yang memperluas rentang kalibrasi.</p>
<details>
<summary><h3>A. Leverage Hotelling $T^2$ dan Jarak Mahalanobis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur seberapa jauh posisi suatu sampel berada di dalam ruang fitur/laten dari pusat distribusi latih.</p>
<h4>Poin bahasan</h4><p>Statistik Hotelling $T^2$ pada ruang skor PCA/PLS; jarak Mahalanobis dengan matriks kovariansi terregulasi; ambang batas berbasis distribusi $F$ atau $\chi^2$.</p>
<h4>Definisi &amp; notasi</h4><p>$T_i^2 = \sum_{a=1}^A t_{ia}^2 / s_a^2$ ($s_a^2 > 0$); jarak Mahalanobis $D_M(\mathbf{x}) = \sqrt{(\mathbf{x} - \boldsymbol{\mu})^\top \mathbf{\Sigma}^{-1} (\mathbf{x} - \boldsymbol{\mu})}$ (syarat $\mathbf{\Sigma}$ definit positif dan dapat dibalik, yang sering gagal pada $p > n$ tanpa reduksi PCA atau regularisasi).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung matriks kovariansi dari data latih. 2. Hitung $T_i^2$ atau $D_M$ setiap sampel. 3. Tandai sampel yang melewati batas kuantil 95% atau 99% untuk inspeksi laboratorium.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk skor 2 komponen $[2{,}0; -1{,}5]$ dengan variansi komponen $[1{,}2; 0{,}5]$, diperoleh $T_i^2 = 2{,}0^2/1{,}2 + (-1{,}5)^2/0{,}5 = 3{,}33 + 4{,}50 = 7{,}83$; sampel salah pengenceran bisa melonjak jauh di atas batas kritis $T^2_{0{,}99} = 9{,}8$. Latihan: Hitung $T_i^2$ untuk skor $[1{,}8; 2{,}4]$ dengan variansi $[1{,}5; 0{,}8]$.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada deteksi multivariat parametrik; tidak membahas uji univariat Dixon/Grubbs rinci. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemetaan domain keberlakuan model pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menghapus sampel dengan $T^2$ tinggi secara otomatis tanpa memverifikasi catatan preparasi laboratorium.</p>
</details>
<details>
<summary><h3>B. Residu Ortogonal $Q$ (SPE) dan Plot Pengaruh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi pola spektral baru atau kontaminan yang tidak dijelaskan oleh ruang komponen utama model.</p>
<h4>Poin bahasan</h4><p>Squared Prediction Error (SPE/$Q$-residual); diagram gabungan $T^2$ vs $Q$ (influence plot); dekomposisi kontribusi variabel terhadap lonjakan residu.</p>
<h4>Definisi &amp; notasi</h4><p>$Q_i = \|\mathbf{e}_i\|^2 = \sum_{j=1}^p (x_{ij} - \hat{x}_{ij})^2$; batas aproksimasi Jackson-Mudholkar atau kuantil empiris.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan spektrum baru ke ruang model PCA/PLS. 2. Hitung $Q_i$ dan plotkan terhadap $T_i^2$. 3. Periksa plot kontribusi variabel untuk menemukan puncak anomali.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel minyak zaitun yang tercemar minyak sawit tampak dengan $Q$ meningkat 6 kali lipat akibat pita trigliserida yang tidak ada pada model acuan. Latihan: Interpretasikan empat kuadran plot $T^2$ vs $Q$.</p>
<h4>Batas Cakupan</h4><p>Berbasis proyeksi linier PCA/PLS; deteksi anomali nonlinier memakai Isolation Forest dibahas di Bab 3.D. Sumber: Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada strategi autentikasi satu kelas SIMCA (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Hanya memantau $T^2$ dan mengabaikan $Q$-residual sehingga kontaminan ortogonal lolos tak terdeteksi.</p>
</details>
<details>
<summary><h3>C. Deteksi Pencilan Residu dan Sampel Berpengaruh pada Regresi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali sampel yang menarik garis regresi multivariat secara tidak proporsional (high leverage + high residual).</p>
<h4>Poin bahasan</h4><p>Residu Studentized, Cook's distance, leverage $h_{ii}$, dan plot prediktif vs observasi; penanganan pencilan label $\mathbf{y}$.</p>
<h4>Definisi &amp; notasi</h4><p>Leverage $h_{ii} = \mathbf{t}_i^\top (\mathbf{T}^\top \mathbf{T})^{-1} \mathbf{t}_i + 1/n$; batas panduan umum $h_{ii} > 2(A+1)/n$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plotkan residu Studentized terhadap leverage $h_{ii}$. 2. Investigasi sampel dengan $|r_i| > 3$ dan $h_{ii}$ tinggi. 3. Uji kestabilan RMSECV dengan dan tanpa sampel tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan ketik nilai konsentrasi referensi dari $12{,}5$ menjadi $125$ mg/L memicu residu Studentized $+5{,}2$ dan menggandakan RMSEP. Latihan: Identifikasi sampel berpengaruh dari tabel 6 nilai $h_{ii}$ dan residu.</p>
<h4>Batas Cakupan</h4><p>Diterapkan pada regresi linier dan PLS; bukan regresi robust teoretis penuh. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Melengkapi langkah pembersihan data sebelum pelatihan Bab 18 (Prediksi Sifat).</p>
<h4>Kesalahan umum</h4><p>Membuang sampel ekstrem yang sebenarnya mewakili batas atas spesifikasi produk.</p>
</details>
<details>
<summary><h3>D. Metode Robust dan Deteksi Anomali Nonparametrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani dataset yang mengandung persentase kontaminasi pencilan tinggi saat mean/kovariansi klasik gagal.</p>
<h4>Poin bahasan</h4><p>Minimum Covariance Determinant (MCD), ROBPCA, Isolation Forest, dan Local Outlier Factor (LOF) pada fitur spektral terkompresi.</p>
<h4>Definisi &amp; notasi</h4><p>Isolation Forest menilai skor anomali $s(\mathbf{x}, n) = 2^{-E(h(\mathbf{x}))/c(n)}$ ($n > 2$), dengan faktor normalisasi $c(n) = 2H(n-1) - 2(n-1)/n$ dan bilangan harmonik $H(i) \approx \ln(i) + 0{,}5772$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kompres spektra dengan PCA agar dimensi terjaga. 2. Terapkan MCD atau Isolation Forest pada skor komponen. 3. Bandingkan daftar kandidat anomali dengan inspeksi $T^2/Q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat 12% sampel batch mengalami degradasi termal selama pengiriman, MCD berhasil mendeteksi seluruh kelompok menyimpang tanpa masking effect. Latihan: Bandingkan risiko masking pada jarak Mahalanobis klasik vs robust.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis metode robust/nonparametrik untuk kimia analitik. Sumber: Varmuza & Filzmoser (2009); Liu, Ting & Zhou (2008).</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan ketahanan model pohon dan SVM di Bab 9–10.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Isolation Forest pada ribuan kanal spektra mentah tanpa reduksi dimensi atau pengurangan kolinearitas.</p>
</details>
<details>
<summary><h3>E. Penanganan Data Hilang dan Nilai di Bawah Batas Deteksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola sel kosong dan nilai tersensor kiri ($<\mathrm{LOD}$) pada matriks data lingkungan atau klinis.</p>
<h4>Poin bahasan</h4><p>Mekanisme MCAR/MAR/MNAR; imputasi median/kNN/NIPALS-PCA vs substitusi $\mathrm{LOD}/2$ atau $\mathrm{LOD}/\sqrt{2}$; efek bias pada variansi.</p>
<h4>Definisi &amp; notasi</h4><p>Indikator kehilangan data $r_{ij} \in \{0, 1\}$; ambang praktis pembuangan variabel jika kehilangan melebihi 30–40%.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan persentase sel kosong per variabel dan per sampel. 2. Terapkan imputasi di dalam lipatan validasi. 3. Lakukan uji sensitivitas hasil prediksi terhadap pilihan metode imputasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analisis residu logam berat air sungai dengan 18% sampel $<\mathrm{LOD}$ menggunakan imputasi berbasis kNN dan dibandingkan terhadap $\mathrm{LOD}/2$. Latihan: Evaluasi dampak imputasi mean terhadap variansi fitur.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penanganan data analitik tersensor dan hilang; tidak membahas teori inferensi Rubin lengkap. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan konsep LOD/LOQ pada Buku 25 dan pemodelan kualitas air di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Mengisi seluruh nilai $<\mathrm{LOD}$ dengan nol mutlak sehingga menciptakan klaster buatan di distribusi data.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Rekayasa dan Seleksi Fitur Spektral</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas strategi mempersempit ribuan variabel instrumen menjadi subset informatif yang relevan secara kimiawi guna menekan variansi dan meningkatkan kecepatan inferensi.</p>
<p><strong>Catatan:</strong> Tekankan kewajiban menjalankan seleksi fitur secara ketat di dalam loop validasi silang untuk menghindari bias seleksi.</p>
<details>
<summary><h3>A. Motivasi Seleksi Fitur dan Kutukan Dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan pengurangan fitur meningkatkan generalisasi, interpretabilitas spektral, dan kestabilan model.</p>
<h4>Poin bahasan</h4><p>Rasio sinyal-ke-derau antar kanal; kolinearitas spektra kontinu; perbedaan pendekatan filter, wrapper, dan embedded.</p>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas efektif model terhadap jumlah fitur aktif $k \ll p$; risiko variansi tinggi pada fitur tak relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pita serapan kimiawi yang secara teoretis relevan. 2. Bandingkan model penuh melawan model terseleksi lewat validasi silang bersarang. 3. Ukur kestabilan subset fitur antar lipatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memangkas 1.200 kanal NIR menjadi 85 kanal pada pita protein dan air menurunkan RMSEP dari 0,42% menjadi 0,29%. Latihan: Kelompokkan 6 teknik seleksi fitur ke kategori filter, wrapper, atau embedded.</p>
<h4>Batas Cakupan</h4><p>Konteks pengurangan dimensi data analitik; bukan optimasi kombinatorial teoretis. Sumber: Kuhn & Johnson (2013); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar bagi teknik filter/wrapper/embedded di Bab 4.B–4.E.</p>
<h4>Kesalahan umum</h4><p>Menyeleksi fitur menggunakan seluruh dataset lalu menjalankan validasi silang hanya pada fitur terpilih.</p>
</details>
<details>
<summary><h3>B. Metode Filter: VIP, Korelasi, dan Uji Statistik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring variabel secara cepat berdasarkan metrik keterkaitan terhadap respons sebelum pelatihan model akhir.</p>
<h4>Poin bahasan</h4><p>Variable Importance in Projection (VIP) pada PLS, koefisien korelasi Pearson/Spearman, mutual information, serta uji $t$/ANOVA dengan koreksi multi-pengujian.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{VIP}_j = \sqrt{p \sum_{a=1}^A \mathrm{SSY}_a (w_{ja}/\|\mathbf{w}_a\|)^2 / \sum_{a=1}^A \mathrm{SSY}_a}$; ambang klasik $\mathrm{VIP}_j > 1{,}0$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang model PLS awal pada data latih. 2. Hitung $\mathrm{VIP}_j$ setiap panjang gelombang. 3. Uji ambang 0,8; 1,0; dan 1,2 dalam validasi silang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penyaringan VIP pada data FTIR minyak nabati menyoroti pita ikatan rangkap C=C di sekitar 3006 cm$^{-1}$ dan 1654 cm$^{-1}$. Latihan: Hitung proporsi kanal yang lolos jika rata-rata kuadrat VIP tepat sama dengan 1.</p>
<h4>Batas Cakupan</h4><p>Membahas penyaringan cepat univariat/proyeksi; tidak membahas seleksi kausal grafis. Sumber: Wold, Sjöström & Eriksson (2001); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Sering dipadukan dengan seleksi interval pada Bab 4.C dan interpretasi Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan koreksi False Discovery Rate (FDR) saat melakukan ribuan uji $t$ serentak pada spektra LC-MS.</p>
</details>
<details>
<summary><h3>C. Seleksi Interval Spektral: iPLS, siPLS, dan SPA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan sifat kontinu spektra dengan menyeleksi jendela pita atau kombinasi titik serapan minim kolinearitas.</p>
<h4>Poin bahasan</h4><p>Interval PLS (iPLS), synergy interval PLS (siPLS), Successive Projections Algorithm (SPA), dan Competitive Adaptive Reweighted Sampling (CARS).</p>
<h4>Definisi &amp; notasi</h4><p>iPLS membagi $p$ kanal menjadi $K$ interval sama lebar lalu membandingkan $\mathrm{RMSECV}_k$ tiap interval terhadap model spektrum penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi spektrum menjadi 10–30 interval bermakna. 2. Evaluasi tiap interval (iPLS) atau pasangan interval (siPLS). 3. Verifikasi pita terpilih dengan tabel vibrasi spektroskopi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: siPLS pada spektra Raman darah berhasil menggabungkan dua jendela pita (800–950 cm$^{-1}$ dan 1350–1500 cm$^{-1}$) sehingga RMSECV turun 28%. Latihan: Rancang pembagian 12 interval untuk rentang NIR 1000–2200 nm.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan pita spektral; tidak membahas algoritma optimasi genetika penuh. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjembatani prapemrosesan kontinu (Bab 2) ke pemodelan klasifikasi spektra (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Memilih interval terlalu sempit sehingga rentan terhadap pergeseran kecil panjang gelombang antar instrumen.</p>
</details>
<details>
<summary><h3>D. Metode Embedded: Lasso, Ridge, dan Elastic Net</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan pelatihan model dan seleksi/penyusutan fitur secara serentak lewat fungsi penalti regularisasi.</p>
<h4>Poin bahasan</h4><p>Penalti $L_2$ (Ridge) untuk kolinearitas, penalti $L_1$ (Lasso) untuk seleksi jarang, dan Elastic Net sebagai kompromi untuk spektra berkorelasi tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>$\min_{\beta} \left\{ \frac{1}{2n}\|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|_2^2 + \lambda \left[ \alpha \|\boldsymbol{\beta}\|_1 + \frac{1-\alpha}{2}\|\boldsymbol{\beta}\|_2^2 \right] \right\}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Standarkan fitur di dalam data latih. 2. Lakukan pencarian grid $(\lambda, \alpha)$ memakai validasi silang. 3. Terapkan aturan 1-SE untuk model paling hemat fitur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada prediksi aktivitas antioksidan ekstrak teh dari spektra UV-Vis, Elastic Net ($\alpha = 0{,}3$) memilih kelompok pita serapan secara stabil dibanding Lasso murni. Latihan: Jelaskan perbedaan perilaku koefisien Ridge dan Lasso saat dua kanal identik.</p>
<h4>Batas Cakupan</h4><p>Pengantar regularisasi regresi linier untuk kimia analitik; tidak menurunkan algoritma coordinate descent. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pembandingan dengan PLS regularisasi dan SVM linear (Bab 9).</p>
<h4>Kesalahan umum</h4><p>Menggunakan Lasso murni pada spektra kolinear tanpa menyadari kecenderungannya memilih satu kanal secara acak.</p>
</details>
<details>
<summary><h3>E. Rekayasa Fitur Domain: Rasio Puncak, Area, dan Indeks Kimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah sinyal instrumen menjadi fitur kimiawi eksplisit yang tahan terhadap variasi intensitas mutlak.</p>
<h4>Poin bahasan</h4><p>Rasio intensitas puncak internal, luas puncak terintegrasi, posisi pusat pita, lebar setengah puncak, serta deskriptor fisikokimia sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio normalisasi internal $R_{a/b} = I(\nu_a)/I(\nu_b)$ yang kebal terhadap variasi ketebalan film atau konsentrasi total.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan puncak acuan internal yang stabil terhadap variasi matriks. 2. Hitung rasio atau area puncak setelah koreksi garis dasar. 3. Evaluasi peningkatan ketahanan antar-batch.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rasio pita karbonil terhadap metilen FTIR ($A_{1745}/A_{2920}$) membedakan minyak goreng segar dan teroksidasi bahkan saat ketebalan sampel bervariasi. Latihan: Usulkan 3 fitur rasio untuk kromatogram dua komponen.</p>
<h4>Batas Cakupan</h4><p>Menekankan rekayasa fitur berbasis pengetahuan kimia; tidak membahas ekstraksi fitur citra mikroskop mendalam. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendukung interpretabilitas kimiawi pada Bab 15 dan autentikasi produk di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menggunakan puncak acuan yang ikut berubah akibat reaksi degradasi atau interferensi matriks.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Strategi Reduksi Dimensi Linier dan Nonlinier</h2></summary>
<p><em>Konteks bab:</em> Bab ini memperluas pemahaman ruang laten melampaui PCA pengantar dengan menyajikan teknik proyeksi terawasi maupun nonlinier untuk visualisasi dan ekstraksi fitur kimia.</p>
<p><strong>Catatan:</strong> Jaga batas dengan Buku 26: fokus di sini pada pemilihan metode lanjutan, perbandingan struktur manifold, dan evaluasi distorsi proyeksi.</p>
<details>
<summary><h3>A. Rekap Singkat PCA dan Penentuan Jumlah Komponen Laten</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jumlah komponen optimal secara objektif agar sinyal kimia tertangkap tanpa menyertakan derau.</p>
<h4>Poin bahasan</h4><p>Kriteria variansi kumulatif, scree plot, validasi silang PRESS, uji paralel Horn, serta pembacaan plot skor dan loading secara bersamaan.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathbf{X} = \mathbf{T}\mathbf{P}^\top + \mathbf{E}$ dengan $\mathrm{PRESS}(A) = \sum_{i=1}^n (x_{ij} - \hat{x}_{ij}^{(A)})^2$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pusatkan/skalakan data latih. 2. Hitung kurva variansi dijelaskan dan PRESS validasi silang. 3. Pilih titik siku yang didukung interpretasi kimiawi loading.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Spektra inframerah campuran tiga pelarut membutuhkan 3 komponen utama yang menjelaskan 98,4% variansi. Latihan: Tentukan risiko memilih $A=2$ dan $A=6$ pada sistem tersebut.</p>
<h4>Batas Cakupan</h4><p>Hanya rekap operasional sebagai jembatan menuju metode lanjutan; derivasi penuh ada di Buku 26. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi visualisasi data bagi Bab 5.B–5.E dan diagnostik pencilan Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memilih jumlah komponen hanya agar variansi kumulatif mencapai 99% sehingga derau ikut dimodelkan.</p>
</details>
<details>
<summary><h3>B. Independent Component Analysis (ICA) dan Resolusi Kurva</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan sinyal campuran linear menjadi komponen sumber yang saling independen secara statistik.</p>
<h4>Poin bahasan</h4><p>Asumsi ketidaknormalan komponen (kurtosis/negentropy), perbandingan ortogonalitas PCA vs independensi ICA, serta pengenalan MCR-ALS untuk spektra murni non-negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Model pencampuran $\mathbf{X} = \mathbf{S}\mathbf{A}^\top$ dengan batasan non-negativitas spektra dan konsentrasi pada MCR-ALS.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Estimasi jumlah spesies kimiawi via SVD/PCA. 2. Jalankan FastICA atau MCR-ALS dengan inisialisasi murni. 3. Bandingkan spektra hasil dekonvolusi terhadap pustaka referensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dekonvolusi seri spektra UV-Vis selama pemantauan reaksi kinetika dua tahap memulihkan profil konsentrasi reaktan, intermediet, dan produk. Latihan: Jelaskan mengapa loading PCA sering bernilai negatif sedangkan spektra absorbansi tidak.</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual ICA/MCR-ALS untuk pemisahan sinyal analitik; bukan riset dekonvolusi lanjutan. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Mendukung pemantauan proses industri dan kinetika pada Bab 22.</p>
<h4>Kesalahan umum</h4><p>Menjalankan MCR-ALS tanpa kendala non-negativitas atau dengan perkiraan jumlah spesies yang salah.</p>
</details>
<details>
<summary><h3>C. Kernel PCA untuk Struktur Data Nonlinier</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangkap pola lengkung nonlinier dalam ruang fitur implisit berdimensi tinggi melalui fungsi kernel.</p>
<h4>Poin bahasan</h4><p>Trik kernel (RBF, polinomial), penyetelan lebar kernel $\gamma$, serta pembandingan proyeksi PCA linear vs Kernel PCA pada spektra dengan efek konsentrasi nonlinier.</p>
<h4>Definisi &amp; notasi</h4><p>$K(\mathbf{x}_i, \mathbf{x}_j) = \exp(-\gamma \|\mathbf{x}_i - \mathbf{x}_j\|^2)$ dengan pemusatan matriks kernel di ruang fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Skalakan fitur dengan seragam. 2. Uji rentang $\gamma$ logaritmik terhadap keterpisahan struktur sampel. 3. Gunakan proyeksi sebagai fitur masukan model terawasi bila perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Efek deviasi hukum Beer-Lambert pada konsentrasi tinggi membentuk lengkungan di PCA biasa yang menjadi linier kembali pada Kernel PCA RBF. Latihan: Bandingkan bentuk sebaran jika $\gamma$ terlalu kecil atau terlalu besar.</p>
<h4>Batas Cakupan</h4><p>Membahas penggunaan Kernel PCA di kimia analitik; rincian matematis trik kernel ada di Bab 9. Sumber: Hastie, Tibshirani & Friedman (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju Support Vector Machine nonlinier pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan pemusatan matriks kernel sehingga komponen pertama hanya mencerminkan jarak ke titik asal.</p>
</details>
<details>
<summary><h3>D. Proyeksi Manifold Visual: t-SNE dan UMAP</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan kedekatan lokal dataset analitik kompleks seperti metabolomik LC-MS dalam ruang 2D atau 3D.</p>
<h4>Poin bahasan</h4><p>Perbedaan pelestarian jarak global (PCA) vs struktur ketetanggaan lokal (t-SNE/UMAP); parameter perplexity atau `n_neighbors`; larangan menarik kesimpulan jarak antar-klaster dari t-SNE.</p>
<h4>Definisi &amp; notasi</h4><p>UMAP meminimalkan cross-entropy antara graf fuzzy berdimensi tinggi dan representasi berdimensi rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan reduksi awal PCA (30–50 komponen). 2. Jalankan t-SNE/UMAP dengan beberapa nilai parameter untuk uji kestabilan. 3. Jangan melatih klasifikasi kuantitatif di atas koordinat visual t-SNE.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Peta UMAP 400 profil metabolit tanaman obat memisahkan dengan jelas varietas berbeda lokasi tanam. Latihan: Jelaskan mengapa ukuran klaster t-SNE tidak mencerminkan variansi kimia sebenarnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi visual aman untuk data kimia; tidak membahas optimasi graf teori mendalam. Sumber: van der Maaten & Hinton (2008); McInnes, Healy & Melville (2018).</p>
<h4>Keterkaitan</h4><p>Melengkapi eksplorasi data pada Bab 17 (Klasifikasi Spektra) dan autentikasi di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu hasil t-SNE dengan seed tunggal sebagai bukti pemisahan kelas yang sahih secara statistik.</p>
</details>
<details>
<summary><h3>E. Evaluasi Kualitas Proyeksi dan Pencegahan Over-Interpretasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan struktur klaster atau tren pada plot proyeksi bersifat nyata dan dapat diulang pada sampel baru.</p>
<h4>Poin bahasan</h4><p>Indeks trustworthiness/continuity, uji stabilitas bootstrap skor proyeksi, dan perbandingan dengan label acak untuk mencegah pareidolia visual.</p>
<h4>Definisi &amp; notasi</h4><p>Trustworthiness mengukur proporsi tetangga terdekat di ruang 2D yang benar-benar dekat di ruang asli berdimensi tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa skor trustworthiness/continuity untuk beberapa metode proyeksi. 2. Uji konsistensi klaster lintas subset bootstrap. 3. Verifikasi setiap temuan visual dengan model terawasi tervalidasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Plot skor PCA tampak memisahkan dua kelas pada $n=30, p=800$, namun uji permutasi menunjukkan pemisahan berasal dari overfitting ruang dimensi tinggi. Latihan: Rancang daftar periksa 4 langkah sebelum mengklaim klaster baru.</p>
<h4>Batas Cakupan</h4><p>Fokus pada disiplin ilmiah pelaporan eksplorasi multivariat. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menutup fase eksplorasi dan mempersiapkan klasifikasi terawasi di Bab 6–12.</p>
<h4>Kesalahan umum</h4><p>Menarik kesimpulan diagnostik atau autentikasi semata-mata dari plot 2D tanpa pengujian prediktif.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Klasifikasi Kemometrika Terawasi: PLS-DA dan OPLS-DA</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengupas secara mendalam keluarga Partial Least Squares untuk diskriminasi kelas spektra yang menjadi standar emas di kimia analitik dan metabolomik.</p>
<p><strong>Catatan:</strong> Tekankan kewajiban validasi permutasi dan pemisahan kelas yang ketat agar PLS-DA tidak menghasilkan pemisahan semu pada data $p \gg n$.</p>
<details>
<summary><h3>A. Formulasi Dummy Matrix dan Prinsip PLS-DA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami cara regresi multivariat PLS diadaptasi untuk menyelesaikan tugas klasifikasi biner dan multikelas.</p>
<h4>Poin bahasan</h4><p>Pengkodean one-hot matriks $\mathbf{Y}$; pemaksimalan kovariansi $\mathbf{X}$ dan $\mathbf{Y}$; penentuan ambang kelas berbasis Bayes atau ROC.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks indikator $\mathbf{Y} \in \{0, 1\}^{n \times G}$ dengan $y_{ig} = 1$ jika sampel $i$ milik kelas $g$; aturan klasifikasi $\arg\max_g \hat{y}_{ig}$ atau ambang terkalibrasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kodekan label kelas ke matriks dummy $\mathbf{Y}$. 2. Pasang model PLS dengan validasi silang untuk memilih jumlah komponen laten $A$. 3. Tentukan ambang keputusan berdasarkan kurva ROC atau distribusi Bayes.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diskriminasi tiga varietas kopi Arabika, Robusta, dan Liberika memakai spektra FTIR dengan PLS-DA menghasilkan sensitivitas 96% pada set uji. Latihan: Susun matriks dummy untuk 5 sampel dari 3 kelas.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi diskriminasi spektra; teori dasar regresi PLS ada di Buku 26. Sumber: Wold, Sjöström & Eriksson (2001); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar varian OPLS-DA (Bab 6.C) dan perbandingan terhadap SIMCA (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Menafsirkan keluaran kontinu $\hat{y}$ PLS-DA secara langsung sebagai probabilitas kelas tanpa kalibrasi.</p>
</details>
<details>
<summary><h3>B. Penentuan Jumlah Komponen Laten dan Risiko Overfitting</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah model PLS-DA menghafal derau saat jumlah variabel jauh melampaui jumlah sampel.</p>
<h4>Poin bahasan</h4><p>Kurva galat klasifikasi validasi silang; indeks $R^2Y$ vs $Q^2Y$; selisih $R^2Y - Q^2Y$ sebagai indikator overfitting; aturan parsimoni.</p>
<h4>Definisi &amp; notasi</h4><p>$Q^2 = 1 - \mathrm{PRESS}/\mathrm{SSY}$; selisih $R^2Y - Q^2Y > 0{,}3$ mengindikasikan potensi overfitting kuat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung $R^2Y$ dan $Q^2Y$ untuk $A = 1 \dots 10$. 2. Hentikan penambahan komponen saat $Q^2Y$ mendatar atau menurun. 3. Pastikan pemisahan kelompok replikat terjaga di dalam lipatan CV.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset metabolomik 60 sampel, $A=2$ memberi $Q^2Y = 0{,}68$ dan $R^2Y = 0{,}79$, sedangkan $A=6$ mendorong $R^2Y = 0{,}98$ namun $Q^2Y$ jatuh ke $0{,}41$. Latihan: Pilih $A$ optimal dari tabel evaluasi $R^2Y$/$Q^2Y$.</p>
<h4>Batas Cakupan</h4><p>Membahas diagnostik khusus PLS-DA; prinsip validasi silang umum dibahas lengkap di Bab 13. Sumber: Wold, Sjöström & Eriksson (2001); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berkaitan erat dengan uji permutasi pada Bab 6.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya nilai $R^2Y$ dari data latih untuk mengklaim keberhasilan klasifikasi.</p>
</details>
<details>
<summary><h3>C. OPLS-DA: Pemisahan Variasi Prediktif dan Ortogonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempermudah interpretasi kimiawi dengan memisahkan variasi yang berkorelasi terhadap kelas dari variasi pengganggu.</p>
<h4>Poin bahasan</h4><p>Dekomposisi $\mathbf{X} = \mathbf{T}_p \mathbf{P}_p^\top + \mathbf{T}_o \mathbf{P}_o^\top + \mathbf{E}$; pembacaan S-plot; alasan OPLS-DA memudahkan seleksi biomarker.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen prediktif $\mathbf{t}_p$ menangkap variasi pembeda kelas; komponen ortogonal $\mathbf{t}_o$ menangkap derau/efek batch yang tidak berkorelasi dengan $\mathbf{Y}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan OPLS-DA dengan jumlah komponen ortogonal terseleksi CV. 2. Inspeksi S-plot (kovariansi $p$ vs korelasi $p(\mathrm{corr})$). 3. Verifikasi kandidat penanda dengan uji univariat terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada spektra $^1$H-NMR urin, OPLS-DA menempatkan efek konsentrasi pengenceran pada sumbu ortogonal sehingga penanda biologis tampak jelas di sumbu prediktif. Latihan: Interpretasikan titik di sudut kanan atas S-plot.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penggunaan praktis di kimia analitik dan metabolomik. Sumber: Wold, Sjöström & Eriksson (2001); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke interpretabilitas variabel VIP pada Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap OPLS-DA otomatis meningkatkan akurasi prediksi dibanding PLS-DA (akurasi keduanya umumnya setara).</p>
</details>
<details>
<summary><h3>D. Klasifikasi Multikelas dan Penanganan Kelas Tak Seimbang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga performa PLS-DA saat membedakan lebih dari dua kelas atau ketika salah satu kelas minoritas.</p>
<h4>Poin bahasan</h4><p>Strategi one-vs-rest vs one-vs-one; efek ketidakseimbangan proporsi kelas pada vektor centering PLS-DA; pembobotan ulang kelas.</p>
<h4>Definisi &amp; notasi</h4><p>Pergeseran titik pusat (*centering shift*) pada PLS-DA terjadi saat satu kelas memiliki jauh lebih banyak sampel sehingga vektor rata-rata ditarik mendekati kelas mayoritas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa proporsi setiap kelas di data latih. 2. Gunakan mean-centering berbobot atau pembagian berimbang pada tiap lipatan. 3. Laporkan matriks konfusi penuh dan BER.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada diskriminasi 80 sampel kelas A dan 20 sampel kelas B, mean-centering biasa menggeser titik nol proyeksi ke arah kelas A sehingga ambang batas dummy $0{,}5$ perlu digeser atau memakai pembobotan kelas seimbang. Latihan: Jelaskan mengapa *class-weighted centering* memperbaiki batas PLS-DA tanpa menggandakan sampel.</p>
<h4>Batas Cakupan</h4><p>Pengantar penanganan ketidakseimbangan khusus PLS-DA; teknik SMOTE/pembobotan umum ada di Bab 14. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Melengkapi strategi evaluasi metrik ketidakseimbangan di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan akurasi global untuk menilai PLS-DA pada dataset pemalsuan dengan rasio 9:1.</p>
</details>
<details>
<summary><h3>E. Uji Permutasi Label (Y-Scrambling) pada PLS-DA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa performa diskriminasi model tidak muncul secara kebetulan pada dataset berdimensi tinggi.</p>
<h4>Poin bahasan</h4><p>Prosedur pengacakan label berulang (500–1000 kali); perbandingan distribusi $Q^2$ acak terhadap $Q^2$ model asli; perhitungan nilai $p$ empiris.</p>
<h4>Definisi &amp; notasi</h4><p>$p = (1 + \#\{Q_{\text{perm}}^2 \ge Q_{\text{asli}}^2\}) / (1 + B)$ dengan $B$ jumlah permutasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan nilai $Q^2_{\text{asli}}$ dari validasi silang. 2. Acak label $\mathbf{Y}$ sebanyak $B$ kali sambil mengulang seluruh pemasangan dan seleksi komponen. 3. Tolak model jika $p > 0{,}05$ atau intersep $Q^2 > 0$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset 50 sampel dan 1.000 kanal, $Q^2_{\text{asli}} = 0{,}74$ sedangkan 1.000 permutasi menghasilkan rata-rata $-0{,}12$ (maksimum $0{,}28$, $p < 0{,}001$). Latihan: Hitung nilai $p$ jika 18 dari 500 permutasi menyamai $Q^2$ asli.</p>
<h4>Batas Cakupan</h4><p>Fokus pada protokol pengujian permutasi valid; dibahas lebih luas untuk semua model di Bab 13.E. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Wajib mendampingi setiap klaim autentikasi di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengacak label di luar loop validasi atau memakai kembali jumlah komponen tetap tanpa menyetel ulang.</p>
</details>
<details>
<summary><h3>F. Batas Penerapan dan Alternatif Saat Kelas Berbentuk Kompleks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan PLS-DA tidak memadai dan kapan perlu beralih ke klasifikasi satu kelas atau nonlinier.</p>
<h4>Poin bahasan</h4><p>Keterbatasan batas keputusan linier PLS-DA; masalah kelas terbuka (sampel asing di luar daftar latih); transisi menuju SIMCA, SVM, atau Random Forest.</p>
<h4>Definisi &amp; notasi</h4><p>Model diskriminatif memaksa setiap sampel asing masuk ke salah satu kelas yang diketahui, berbeda dari model pemodelan kelas (one-class).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji apakah sampel uji mungkin berasal dari kelas yang tidak ada di data latih. 2. Evaluasi linearitas batas kelas di ruang skor. 3. Beralih ke SIMCA (Bab 8) untuk kelas terbuka atau SVM/RF (Bab 9–10) untuk batas nonlinier.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem skrining bahan baku farmasi yang harus menolak kontaminan tak dikenal gagal memakai PLS-DA biner dan beralih ke DD-SIMCA. Latihan: Tentukan jenis masalah (tertutup vs terbuka) pada 3 skenario industri.</p>
<h4>Batas Cakupan</h4><p>Menjadi jembatan evaluatif ke Bab 7–10. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mengantar langsung ke klasifikasi berbasis jarak/probabilitas (Bab 7) dan pemodelan kelas (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Memakai PLS-DA tertutup untuk memeriksa keberadaan pemalsu baru yang belum pernah ada di data latih.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Klasifikasi Klasik: kNN, LDA, QDA, dan Naive Bayes</h2></summary>
<p><em>Konteks bab:</em> Bab ini membahas metode klasifikasi berbasis jarak, proyeksi diskriminan linier/kuadratik, serta probabilistik sederhana sebagai pembanding wajib sebelum beralih ke algoritma lebih kompleks.</p>
<p><strong>Catatan:</strong> Tekankan bahwa metode klasik berkinerja sangat baik ketika ruang fitur sudah dikompresi dengan PCA atau seleksi fitur yang tepat.</p>
<details>
<summary><h3>A. k-Nearest Neighbors (kNN) dan Pilihan Metrik Jarak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan sampel spektral baru berdasarkan mayoritas label tetangga terdekat di ruang fitur terstandar.</p>
<h4>Poin bahasan</h4><p>Jarak Euclidean, Manhattan, kosinus, dan korelasi; pemilihan $k$ ganjil melalui validasi silang; pembobotan berbasis invers jarak.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak kosinus $d_{\cos}(\mathbf{x}, \mathbf{z}) = 1 - \frac{\mathbf{x}^\top \mathbf{z}}{\|\mathbf{x}\|\|\mathbf{z}\|}$ yang tahan terhadap perubahan intensitas seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Skalakan fitur atau proyeksi PCA lebih dahulu. 2. Uji $k \in \{1, 3, 5, 7, 9, 11\}$ di dalam CV. 3. Hindari $k = 1$ kecuali derau sangat rendah dan terverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada identifikasi cepat polimer FTIR, kNN dengan jarak korelasi ($k=5$) mengungguli Euclidean saat ketebalan film bervariasi. Latihan: Tentukan efek memilih $k = 1$ terhadap variansi batas keputusan.</p>
<h4>Batas Cakupan</h4><p>Pengantar kNN untuk spektra dan tabel kimia; bukan indeks pencarian tetangga skala jutaan data. Sumber: Hastie, Tibshirani & Friedman (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi pembanding baseline penting bagi SVM (Bab 9) dan Random Forest (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Menerapkan jarak Euclidean pada data berbeda satuan tanpa penskalaan fitur.</p>
</details>
<details>
<summary><h3>B. Linear Discriminant Analysis (LDA) pada Data Kimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memaksimalkan rasio variansi antar-kelas terhadap variansi dalam-kelas pada dimensi tereduksi.</p>
<h4>Poin bahasan</h4><p>Kriteria Fisher; kendala singularitas matriks kovariansi saat $p \ge n$; solusi PCA-LDA dan regularisasi shrinkage LDA.</p>
<h4>Definisi &amp; notasi</h4><p>$J(\mathbf{w}) = \frac{\mathbf{w}^\top \mathbf{S}_B \mathbf{w}}{\mathbf{w}^\top \mathbf{S}_W \mathbf{w}}$; jumlah maksimum sumbu kanonis adalah $G - 1$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Reduksi dimensi dengan PCA sehingga jumlah komponen $A \ll n_{\min}$. 2. Pasang model LDA pada skor PCA. 3. Periksa rasio $A/n$ agar matriks kovariansi tidak hampir singular.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: LDA pada 6 skor PCA data e-nose (array sensor gas) memisahkan empat tingkat kesegaran ikan dengan akurasi uji 94%. Latihan: Jelaskan mengapa LDA tidak bisa dijalankan langsung pada 1.000 kanal spektra dengan 40 sampel.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada PCA-LDA untuk kimia analitik; tidak menurunkan dekomposisi nilai eigen umum panjang. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan pemodelan kelas teratur pada Bab 7.C dan validasi Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memilih jumlah skor PCA mendekati jumlah sampel sehingga LDA menghasilkan overfitting sempurna.</p>
</details>
<details>
<summary><h3>C. Quadratic Discriminant Analysis (QDA) dan Regularisasi Kovariansi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memungkinkan setiap kelas memiliki matriks kovariansi sendiri sehingga batas keputusan berbentuk kuadratik.</p>
<h4>Poin bahasan</h4><p>Perbandingan asumsi kovariansi bersama (LDA) vs berbeda (QDA); risiko estimasi kovariansi tidak stabil pada kelas kecil; Regularized Discriminant Analysis (RDA).</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi diskriminan $\delta_g(\mathbf{x}) = -\frac{1}{2}\log|\boldsymbol{\Sigma}_g| - \frac{1}{2}(\mathbf{x}-\boldsymbol{\mu}_g)^\top \boldsymbol{\Sigma}_g^{-1}(\mathbf{x}-\boldsymbol{\mu}_g) + \log \pi_g$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa perbedaan penyebaran variansi antarkelas pada plot skor PCA. 2. Gunakan QDA hanya jika tiap kelas memiliki cukup banyak sampel ($n_g \gg A$). 3. Pertimbangkan shrinkage $\lambda$ bila jumlah sampel terbatas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kelas produk murni memiliki sebaran sempit sedangkan kelas tercemar tersebar luas; QDA menangkap perbedaan bentuk sebaran tersebut lebih baik daripada LDA. Latihan: Bandingkan jumlah parameter kovariansi LDA vs QDA untuk $G=3, A=5$.</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan praktis LDA/QDA/RDA di kimia analitik. Sumber: Hastie, Tibshirani & Friedman (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman batas kelas kuadratik sebelum membahas SIMCA (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Memakai QDA pada dataset kecil dengan $n_g < 10$ per kelas tanpa regularisasi.</p>
</details>
<details>
<summary><h3>D. Naive Bayes Gaussian sebagai Baseline Cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi peluang kelas secara probabilistik dengan asumsi independensi bersyarat antarfitur.</p>
<h4>Poin bahasan</h4><p>Teorema Bayes; asumsi independensi fitur yang sering dilanggar oleh spektra kolinear; manfaat skor probabilitas cepat pada dataset kecil.</p>
<h4>Definisi &amp; notasi</h4><p>$P(C_g \mid \mathbf{x}) \propto P(C_g) \prod_{j=1}^p \mathcal{N}(x_j \mid \mu_{gj}, \sigma_{gj}^2)$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan pada fitur yang relatif tidak berkorelasi atau skor PCA (yang ortogonal). 2. Lakukan evaluasi kalibrasi probabilitas dengan Brier score atau log-loss. 3. Bandingkan kinerjanya terhadap kNN dan LDA.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan Gaussian Naive Bayes pada skor komponen utama memberikan baseline latih dalam milidetik sebelum optimasi model SVM. Latihan: Jelaskan mengapa fitur spektra tetangga yang sangat berkorelasi membuat probabilitas Naive Bayes terlalu yakin.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas varian Gaussian untuk data numerik laboratorium. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi pembanding baseline pada studi kasus klasifikasi spektra di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan korelasi antar kanal spektra ketika menginterpretasikan keluaran probabilitas posterior.</p>
</details>
<details>
<summary><h3>E. Pemilihan Metode Klasifikasi Klasik Berdasarkan Struktur Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kriteria objektif untuk menentukan apakah kNN, LDA, QDA, atau PLS-DA paling cocok.</p>
<h4>Poin bahasan</h4><p>Matriks perbandingan sensitivitas skala, batas linier vs lokal, kebutuhan sampel per kelas, dan ketahanan terhadap kolinearitas.</p>
<h4>Definisi &amp; notasi</h4><p>Evaluasi berbasis validasi silang berulang: rata-rata dan simpangan baku akurasi berimbang serta AUC-ROC.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun seluruh baseline klasik dengan protokol CV identik. 2. Bandingkan performa dan kestabilan lintas lipatan. 3. Jadikan model klasik terbaik sebagai tolok ukur bagi SVM dan Random Forest.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset 75 sampel ekstrak herbal, PCA-LDA meraih balanced accuracy 91% $\pm$ 4%, menetapkan tolok ukur ketat bagi model nonlinier berikutnya. Latihan: Tentukan dua metode klasik terbaik untuk dataset $n=45, p=600$ berkorelasi tinggi.</p>
<h4>Batas Cakupan</h4><p>Sintesis komparatif operasional sebelum memasuki pemodelan satu kelas dan ML nonlinier. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menutup kelompok klasifikasi klasik dan menghubungkan langsung ke Bab 8–10.</p>
<h4>Kesalahan umum</h4><p>Melompati baseline klasik sehingga peningkatan performa model kompleks tidak dapat dibuktikan secara sahih.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pemodelan Kelas Satu Arah (One-Class): SIMCA dan DD-SIMCA</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas paradigma pemodelan kelas (class modeling) yang sangat krusial bagi autentikasi bahan baku, deteksi pemalsuan baru, dan kontrol mutu farmasi.</p>
<p><strong>Catatan:</strong> Bedakan dengan tajam antara class modeling (bisa menolak sampel asing) dan diskriminasi (memaksa sampel masuk ke kelas yang tersedia).</p>
<details>
<summary><h3>A. Filosofi Class Modeling vs Diskriminasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan autentikasi produk asli memerlukan batas penerimaan mandiri bagi kelas target.</p>
<h4>Poin bahasan</h4><p>Skenario kelas terbuka (open-set); kemampuan menerima sampel dari banyak kelas, satu kelas, atau tidak ada kelas sama sekali (anomali).</p>
<h4>Definisi &amp; notasi</h4><p>Daerah penerimaan kelas $\Omega_g = \{\mathbf{x} : d(\mathbf{x}, \mathcal{M}_g) \le d_{\text{crit}}\}$ dengan risiko kesalahan Tipe I ($\alpha$) dan Tipe II ($\beta$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah musuh/kontaminan baru mungkin muncul saat operasi rutin. 2. Bila ya, pilih class modeling. 3. Optimalkan tingkat penerimaan $\alpha$ kelas target terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kontrol masuk eksipien farmasi harus menolak pemasok tak dikenal maupun pengotor sintetis baru, sehingga satu-kelas lebih aman daripada PLS-DA biner. Latihan: Buat dua contoh masing-masing untuk masalah closed-set dan open-set.</p>
<h4>Batas Cakupan</h4><p>Fokus pada paradigma autentikasi kimia analitik. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi studi kasus autentikasi di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Melatih klasifikasi biner hanya dengan satu jenis pemalsu lalu mengklaim model mampu mendeteksi semua jenis pemalsuan.</p>
</details>
<details>
<summary><h3>B. SIMCA Klasik: Jarak Skor dan Jarak Ortogonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun batas penerimaan kotak/silinder PCA terpisah untuk setiap kelas kimiawi.</p>
<h4>Poin bahasan</h4><p>Konstruksi PCA mandiri per kelas; perhitungan jarak skor ($h_i$) dan jarak ortogonal ($v_i$); batas penerimaan gabungan; pembacaan plot Coomans.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak gabungan SIMCA menggunakan rasio $h_i / h_0$ dan $v_i / v_0$ terhadap batas kritis kelas pada taraf signifikansi $\alpha$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun model PCA terpisah bagi setiap kelas target dengan jumlah komponen terseleksi CV. 2. Hitung batas jarak skor dan residu ortogonal. 3. Plotkan hasil uji pada diagram Coomans untuk melihat tumpang tindih atau penolakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada autentikasi dua asal kopi, plot Coomans memisahkan sampel asli ke kuadran masing-masing dan menolak sampel campuran di kuadran kanan atas. Latihan: Interpretasikan keempat kuadran plot Coomans dua kelas.</p>
<h4>Batas Cakupan</h4><p>Fokus pada alur operasional SIMCA klasik di laboratorium. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Disempurnakan secara statistik oleh DD-SIMCA pada Bab 8.C.</p>
<h4>Kesalahan umum</h4><p>Memakai terlalu banyak komponen PCA pada kelas kecil sehingga batas penerimaan menjadi terlalu longgar.</p>
</details>
<details>
<summary><h3>C. Data-Driven SIMCA (DD-SIMCA) dan Batas Penerimaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas penerimaan secara analitis berbasis pendekatan distribusi $\chi^2$ yang diestimasi dari data.</p>
<h4>Poin bahasan</h4><p>Transformasi jarak skor ($h_i$) dan jarak ortogonal ($v_i$) menjadi statistik gabungan $c_i$; estimasi derajat kebebasan $N_h, N_v$ dari sampel latih; pemisahan ekstrem vs outlier.</p>
<h4>Definisi &amp; notasi</h4><p>$c_i = N_h \frac{h_i}{h_0} + N_v \frac{v_i}{v_0} \sim \chi^2(N_h + N_v)$ dengan batas penerimaan $c_{\text{crit}} = \chi^{-2}(1-\alpha, N_h + N_v)$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang PCA pada kelas target murni. 2. Estimasi $(h_0, N_h)$ dan $(v_0, N_v)$ secara klasik atau robust. 3. Tetapkan $\alpha$ (misalnya 0,01 atau 0,05) dan periksa plot penerimaan $\ln(1+v/v_0)$ vs $\ln(1+h/h_0)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: DD-SIMCA pada spektra NIR minyak zaitun murni ($\alpha = 0{,}01$) mencapai sensitivitas 98,5% dan menolak 96% sampel campuran 5% minyak nabati lain. Latihan: Jelaskan perbedaan sampel ekstrem dan outlier pada batas $\gamma$.</p>
<h4>Batas Cakupan</h4><p>Membahas penerapan praktis DD-SIMCA; tidak menurunkan pembuktian distribusi kuadrat penuh. Sumber: Pomerantsev & Rodionova (2014); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi pilihan utama autentikasi produk bernilai tinggi pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengestimasi batas penerimaan memakai sampel kelas target yang masih terkontaminasi pencilan.</p>
</details>
<details>
<summary><h3>D. One-Class SVM (OC-SVM) sebagai Alternatif Nonlinier</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempelajari batas tertutup fleksibel mengelilingi populasi kelas target saat sebarannya tidak elipsoidal.</p>
<h4>Poin bahasan</h4><p>Parameter $\nu$ sebagai batas atas fraksi pencilan latih sekaligus batas bawah fraksi support vector; parameter kernel RBF $\gamma$; perbandingan terhadap DD-SIMCA.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi keputusan $f(\mathbf{x}) = \mathrm{sgn}\left(\sum_i \alpha_i K(\mathbf{x}_i, \mathbf{x}) - \rho\right)$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Reduksi derau spektra dan skalakan fitur. 2. Setel $(\nu, \gamma)$ menggunakan sampel target dan validasi silang. 3. Verifikasi sensitivitas target dan spesifisitas terhadap sampel asing uji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat spektra sampel asli membentuk dua sub-populasi musiman yang terpisah, OC-SVM RBF menangkap keduanya tanpa membesarkan wilayah kosong di tengah. Latihan: Bandingkan risiko $\gamma$ terlalu besar (overfitting batas) pada OC-SVM.</p>
<h4>Batas Cakupan</h4><p>Pengantar aplikasi OC-SVM di kimia analitik. Sumber: Cortes & Vapnik (1995); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan teori margin SVM di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menyetel $\gamma$ terlampau tinggi sehingga batas melingkari setiap titik latih dan menolak sampel asli baru.</p>
</details>
<details>
<summary><h3>E. Evaluasi Sensitivitas, Spesifisitas, dan Efisiensi Kelas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai performa model satu kelas secara adil saat sampel asing beragam jenis dan kadar pemalsuannya.</p>
<h4>Poin bahasan</h4><p>Sensitivitas (laju penerimaan kelas target $\approx 1-\alpha$), spesifisitas terhadap berbagai tingkat pencampuran (5%, 10%, 20%), dan kurva penolakan terhadap kadar adulteran.</p>
<h4>Definisi &amp; notasi</h4><p>Efisiensi model satu kelas $\mathrm{Eff} = \sqrt{\mathrm{Sensitivitas} \times \mathrm{Spesifisitas}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung sensitivitas pada set uji independen kelas target. 2. Hitung spesifisitas secara terpisah per jenis dan kadar pemalsu. 3. Laporkan efisiensi dan batas deteksi pemalsuan praktis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika model DD-SIMCA memiliki sensitivitas $0{,}95$ dan spesifisitas $0{,}88$ pada campuran kadar 5%, efisiensinya adalah $\mathrm{Eff} = \sqrt{0{,}95 \times 0{,}88} \approx 0{,}914$ ($91{,}4\%$); laporkan pula terpisah pada kadar 2% dan 10%. Latihan: Hitung efisiensi jika sensitivitas $0{,}98$ dan spesifisitas $0{,}82$.</p>
<h4>Batas Cakupan</h4><p>Menekankan pelaporan performa jujur untuk autentikasi laboratorium. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung dengan Bab 19 (Autentikasi Pangan, Farmasi, dan Herbal).</p>
<h4>Kesalahan umum</h4><p>Menyatakan sensitivitas model 100% padahal diuji menggunakan sampel latih yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Support Vector Machine (SVM) dan SVR untuk Data Analitik</h2></summary>
<p><em>Konteks bab:</em> Bab ini memperkenalkan konsep margin maksimum, trik kernel, serta penyetelan hiperparameter Support Vector Machine untuk klasifikasi dan Support Vector Regression untuk kuantifikasi nonlinier.</p>
<p><strong>Catatan:</strong> Jaga kedalaman praktis bagi analis kimia; pembuktian dualitas Lagrangian penuh dirujuk ke Bidang 08.</p>
<details>
<summary><h3>A. Intuisi Hyperplane Margin Maksimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan memaksimalkan jarak pemisah ke titik terdekat (support vectors) menghasilkan generalisasi kuat pada data $p \gg n$.</p>
<h4>Poin bahasan</h4><p>Hyperplane pemisah linear; margin keras vs margin lunak (variabel slack $\xi_i$); peran parameter penalti biaya $C$ pada keseimbangan bias-variansi.</p>
<h4>Definisi &amp; notasi</h4><p>$\min_{\mathbf{w}, b, \boldsymbol{\xi}} \frac{1}{2}\|\mathbf{w}\|^2 + C \sum_{i=1}^n \xi_i$ dengan kendala $y_i(\mathbf{w}^\top \mathbf{x}_i + b) \ge 1 - \xi_i$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa hanya sampel support vector yang menentukan batas keputusan. 2. Gunakan $C$ kecil untuk batas lebih mulus (toleran salah klasifikasi). 3. Gunakan $C$ besar untuk meminimalkan galat latih namun rawan overfitting.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset FTIR 60 sampel dengan 500 kanal, SVM linear tahan terhadap kolinearitas dan hanya bertumpu pada sekitar 18 support vectors. Latihan: Jelaskan dampak peningkatan $C$ dari 0,1 menjadi 100 pada data berderau.</p>
<h4>Batas Cakupan</h4><p>Pengantar intuitif tanpa penurunan dualitas QP penuh. Sumber: Cortes & Vapnik (1995); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar trik kernel pada Bab 9.B dan regresi SVR di Bab 9.D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan penskalaan fitur sehingga perhitungan margin didominasi oleh variabel bernilai besar.</p>
</details>
<details>
<summary><h3>B. Trik Kernel: Linear, Polinomial, dan RBF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan data spektral yang tidak terpisahkan secara linear ke ruang berdimensi tinggi tanpa menghitung koordinat eksplisitnya.</p>
<h4>Poin bahasan</h4><p>Kernel linear, polinomial derajat $d$, dan Radial Basis Function (RBF/Gaussian); panduan kapan cukup linear dibanding RBF.</p>
<h4>Definisi &amp; notasi</h4><p>Kernel RBF: $K(\mathbf{x}_i, \mathbf{x}_j) = \exp(-\gamma \|\mathbf{x}_i - \mathbf{x}_j\|^2)$ dengan $\gamma > 0$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu uji kernel linear sebagai baseline terlebih dahulu. 2. Pada spektra $p \gg n$, kernel linear sering setara atau lebih baik dari RBF. 3. Beralih ke RBF jika residu menunjukkan pola lengkung jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klasifikasi tiga jenis plastik dari spektra Raman berhasil dengan akurasi 98% memakai RBF ($C=10, \gamma=0{,}01$), dibanding 91% dengan kernel linear. Latihan: Bandingkan bentuk batas keputusan RBF saat $\gamma$ sangat kecil vs sangat besar.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan kernel analitik; bukan desain kernel khusus teoretis. Sumber: Cortes & Vapnik (1995); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Kernel PCA pada Bab 5.C dan penyetelan grid Bab 9.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan kernel RBF secara membabi buta pada data berukuran sangat kecil sehingga hiperparameter overfit.</p>
</details>
<details>
<summary><h3>C. Penyetelan Hiperparameter $(C, \gamma)$ dan Penskalaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencari pasangan $(C, \gamma)$ optimal secara efisien dan bebas kebocoran data menggunakan pencarian grid logaritmik.</p>
<h4>Poin bahasan</h4><p>Pencarian grid dua tahap (kasar lalu halus) dalam skala logaritmik ($2^k$ atau $10^k$); validasi silang bersarang; pentingnya standardisasi di dalam lipatan.</p>
<h4>Definisi &amp; notasi</h4><p>Kisi awal tipikal: $C \in \{10^{-2}, 10^{-1}, 1, 10, 10^2\}$ dan $\gamma \in \{10^{-4}, 10^{-3}, 10^{-2}, 10^{-1}, 1\}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bungkus `scaler` dan `SVM` dalam satu objek pipeline. 2. Jalankan grid search kasar pada lipatan CV dalam. 3. Persempit kisi di sekitar nilai CV terbaik dan nilai performa pada lipatan luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penyetelan grid bersarang pada dataset NIR susu mengonfirmasi stabilitas di area datar ($C=1$–$10$, $\gamma=0{,}001$–$0{,}01$) alih-alih puncak tajam terisolasi. Latihan: Rancang rentang pencarian halus di sekitar $C=10, \gamma=0{,}01$.</p>
<h4>Batas Cakupan</h4><p>Membahas strategi penyetelan praktis; bukan optimasi Bayesian teoretis lanjut. Sumber: Kuhn & Johnson (2013); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Mengikuti prinsip pencegahan kebocoran data Bab 13.D.</p>
<h4>Kesalahan umum</h4><p>Menampilkan akurasi dari lipatan CV yang dipakai memilih $(C, \gamma)$ sebagai estimasi galat eksternal akhir.</p>
</details>
<details>
<summary><h3>D. Support Vector Regression (SVR) untuk Kuantifikasi Nonlinier</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengadaptasi prinsip margin SVM untuk memprediksi sifat fisikokimia atau konsentrasi kontinu.</p>
<h4>Poin bahasan</h4><p>Fungsi rugi $\varepsilon$-insensitive tube; parameter $C$, $\varepsilon$, dan $\gamma$; perbandingan SVR terhadap PLS pada kalibrasi nonlinier.</p>
<h4>Definisi &amp; notasi</h4><p>Galat prediksi $|y_i - \hat{y}_i| \le \varepsilon$ diberi penalti nol; sampel di luar tabung menjadi support vectors regresi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Skalakan fitur $\mathbf{X}$ dan pertimbangkan penskalaan $\mathbf{y}$. 2. Tetapkan $\varepsilon$ awal sebanding dengan ketidakpastian pengukuran referensi (misalnya $0{,}1\,\text{SD}(y)$). 3. Optimasi $(C, \gamma, \varepsilon)$ dengan validasi silang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi viskositas polimer cair dari spektra NIR nonlinier menghasilkan RMSEP 4,2 cP memakai SVR-RBF dibandingkan 7,1 cP memakai PLS linear. Latihan: Jelaskan efek memperbesar $\varepsilon$ terhadap jumlah support vectors.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kalibrasi kuantitatif analitik. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada studi kasus prediksi sifat di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menyetel $\varepsilon = 0$ pada data laboratorium yang memiliki derau referensi tinggi sehingga model menghafal derau.</p>
</details>
<details>
<summary><h3>E. Kalibrasi Probabilitas dan Kelemahan Interpretabilitas SVM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi jarak margin menjadi probabilitas terkalibrasi serta mengelola sifat kotak hitam model SVM.</p>
<h4>Poin bahasan</h4><p>Platt scaling untuk estimasi probabilitas posterior; evaluasi kalibrasi (Brier score); penggunaan Permutation Importance/SHAP untuk interpretasi spektral.</p>
<h4>Definisi &amp; notasi</h4><p>Skor keputusan $f(\mathbf{x})$ dipetakan lewat sigmoid logistik terpasang pada validasi silang internal.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan probabilitas terkalibrasi bila keputusan laboratorium membutuhkan tingkat keyakinan numerik. 2. Gunakan kurva kalibrasi untuk memeriksa bias probabilitas. 3. Lakukan interpretasi pasca-hoc (Bab 15) untuk mengidentifikasi pita penting.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem skrining kontaminan meminta probabilitas $> 0{,}85$ sebelum memicu uji konfirmasi LC-MS mahal, sehingga Platt scaling terkalibrasi sangat penting. Latihan: Bedakan jarak hyperplane mentah dari probabilitas posterior.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis pasca-pemrosesan SVM di laboratorium. Sumber: Kuhn & Johnson (2013); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Menjembatani Bab 9 ke interpretabilitas fitur pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menganggap keluaran margin SVM langsung sebagai nilai peluang linier antara 0 dan 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pohon Keputusan, Random Forest, dan Metode Ansambel</h2></summary>
<p><em>Konteks bab:</em> Bab ini membahas keluarga model berbasis pohon keputusan—terutama Random Forest dan Gradient Boosting—yang tahan terhadap skala fitur berbeda dan mampu menangkap interaksi kimia kompleks.</p>
<p><strong>Catatan:</strong> Tekankan bahwa model pohon tidak dapat mengekstrapolasi nilai prediksi di luar rentang data latih.</p>
<details>
<summary><h3>A. Pohon Keputusan Tunggal dan Batas Kemampuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pemisahan rekursif berbasis aturan `jika-maka` yang mudah dibaca namun memiliki variansi tinggi.</p>
<h4>Poin bahasan</h4><p>Kriteria pemisahan Gini/entropi (klasifikasi) dan MSE (regresi); pemangkasan (`max_depth`, `min_samples_leaf`); ketidakstabilan pohon tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks Gini $G = 1 - \sum_{g=1}^G p_g^2$; penurunan impuritas berbobot menentukan fitur pemisah terbaik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan pohon dangkal hanya untuk eksplorasi aturan intuitif awal. 2. Periksa ketidakstabilan dengan mengganti sedikit sampel latih. 3. Beralih ke metode ansambel untuk prediksi rutin yang andal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Simpul dengan komposisi kelas $[8, 2]$ ($p_1 = 0{,}8$, $p_2 = 0{,}2$) memiliki indeks Gini $G = 1 - (0{,}8^2 + 0{,}2^2) = 0{,}32$; aturan sederhana semacam ini mudah dibaca teknisi QC tetapi rapuh saat ada batch baru. Latihan: Hitung indeks Gini untuk simpul dengan komposisi $[5, 5]$ dan $[10, 0]$.</p>
<h4>Batas Cakupan</h4><p>Pengantar ringkas pohon keputusan sebagai fondasi ansambel Bab 10.B–10.D. Sumber: Breiman (2001); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi blok bangunan Random Forest (Bab 10.B) dan Gradient Boosting (Bab 10.D).</p>
<h4>Kesalahan umum</h4><p>Membiarkan pohon tumbuh tanpa batas kedalaman sehingga menghasilkan 100% akurasi latih tetapi gagal di data uji.</p>
</details>
<details>
<summary><h3>B. Random Forest: Bagging dan Subsampling Fitur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan variansi pohon keputusan dengan menggabungkan ratusan pohon yang dilatih pada sampel bootstrap dan subset fitur acak.</p>
<h4>Poin bahasan</h4><p>Mekanisme bagging; parameter `n_estimators` dan `max_features` ($m_{\text{try}}$); galat Out-of-Bag (OOB) sebagai estimasi validasi internal cepat.</p>
<h4>Definisi &amp; notasi</h4><p>Prediksi regresi $\hat{y}_{\text{RF}}(\mathbf{x}) = \frac{1}{B}\sum_{b=1}^B T_b(\mathbf{x})$; saran awal $m_{\text{try}} = \sqrt{p}$ (klasifikasi) atau $p/3$ (regresi).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Latih cukup banyak pohon (misalnya 300–1.000) hingga galat OOB stabil. 2. Uji beberapa nilai `max_features` dan `min_samples_leaf`. 3. Pantau agar replikat sampel sama tidak tersebar ke data OOB dan dalam-kantong secara keliru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Random Forest memprediksi titik nyala campuran bahan bakar dari deskriptor kromatografi GC dengan $R^2_{\text{OOB}} = 0{,}93$ tanpa perlu penskalaan fitur. Latihan: Hitung peluang suatu sampel tidak terpilih (OOB) dalam satu bootstrap ($n$ besar $\approx e^{-1} \approx 36{,}8\%$).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada aplikasi kimia analitik; pembuktian batas atas galat generalisasi dirujuk ke Breiman (2001). Sumber: Breiman (2001); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendukung interpretasi fitur pada Bab 10.C dan prediksi sifat Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memercayai galat OOB pada dataset yang memiliki banyak sampel replikat teknis dari batch yang sama.</p>
</details>
<details>
<summary><h3>C. Pentingnya Variabel pada Random Forest: MDI vs MDA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kanal spektra atau deskriptor kimia paling menentukan tanpa terjebak bias kardinalitas atau kolinearitas.</p>
<h4>Poin bahasan</h4><p>Mean Decrease Impurity (MDI) vs Mean Decrease Accuracy/Permutation Importance (MDA); bias MDI pada fitur kontinu dan pengenceran skor pada spektra kolinear.</p>
<h4>Definisi &amp; notasi</h4><p>MDA mengukur kenaikan rata-rata galat (atau penurunan akurasi) pada data OOB/uji ketika nilai fitur ke-$j$ diacak secara acak.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Utamakan Permutation Importance pada set validasi/uji dibandingkan MDI bawaan. 2. Bila fitur sangat berkorelasi, evaluasi kepentingan per kelompok pita spektral. 3. Periksa arah efek memakai PDP atau SHAP (Bab 15).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada spektra inframerah berkorelasi tinggi, 10 kanal bertetangga berbagi skor kepentingan masing-masing 0,04 sehingga tampak kecil secara individu padahal pita tersebut krusial. Latihan: Jelaskan perbedaan bias MDI dan MDA.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kehati-hatian interpretasi fitur pohon. Sumber: Breiman (2001); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Diperluas lebih mendalam dengan SHAP pada Bab 15.C.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan urutan MDI teratas sebagai bukti hubungan sebab-akibat kimiawi.</p>
</details>
<details>
<summary><h3>D. Pengantar Gradient Boosting (XGBoost/LightGBM) untuk Data Tabular</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun pohon berurutan yang setiap pohon barunya memperbaiki residu kesalahan dari gabungan pohon sebelumnya.</p>
<h4>Poin bahasan</h4><p>Prinsip boosting sekuensial vs bagging paralel; parameter `learning_rate`, `max_depth`, regularisasi $L_1/L_2$, dan early stopping; risiko overfitting pada $n$ kecil.</p>
<h4>Definisi &amp; notasi</h4><p>$\hat{f}_m(\mathbf{x}) = \hat{f}_{m-1}(\mathbf{x}) + \eta h_m(\mathbf{x})$ dengan $\eta$ laju pembelajaran ($0{,}01$–$0{,}1$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan pohon dangkal (`max_depth` 2–4) dan $\eta$ kecil. 2. Gunakan early stopping berbasis set validasi terpisah. 3. Bandingkan ketat terhadap Random Forest dan PLS pada validasi silang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset metabolomik tabular berukuran $n = 600$ sampel, Gradient Boosting mencapai AUC 0,94 sedikit di atas Random Forest (0,91). Latihan: Sebutkan kondisi dataset laboratorium saat Random Forest lebih aman daripada boosting.</p>
<h4>Batas Cakupan</h4><p>Pengantar terapan boosting untuk kimia analitik; rincian matematis loss gradient dirujuk ke Bidang 08. Sumber: Hastie, Tibshirani & Friedman (2009); Chen & Guestrin (2016); Ke dkk. (2017).</p>
<h4>Keterkaitan</h4><p>Digunakan sebagai pembanding dalam benchmark industri pada Bab 22.</p>
<h4>Kesalahan umum</h4><p>Menggunakan konfigurasi default boosting tanpa regularisasi pada dataset kecil ($n < 100$).</p>
</details>
<details>
<summary><h3>E. Keterbatasan Ekstrapolasi dan Sensitivitas terhadap Derau Spektra</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari titik lemah utama model pohon pada tugas kalibrasi kuantitatif kontinu.</p>
<h4>Poin bahasan</h4><p>Prediksi datar (piecewise constant) di luar rentang latih; ketidakmampuan mengekstrapolasi kadar lebih tinggi dari standar maksimum; strategi hibrida atau pemantauan domain.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap prediksi pohon berada di dalam rentang $[\min(y_{\text{latih}}), \max(y_{\text{latih}})]$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa rentang konsentrasi sampel rutin terhadap rentang kalibrasi. 2. Tandai otomatis sampel di luar domain memakai uji $T^2/Q$ atau jarak fitur. 3. Pilih PLS/regresi linear bila ekstrapolasi kecil tak terhindarkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Random Forest yang dilatih pada kadar gula 5–15% hanya mampu memprediksi maksimal ~14,8% ketika diberi sampel baru berkadar 19%. Latihan: Identifikasi skenario analitik di mana sifat ini berbahaya bagi keselamatan produk.</p>
<h4>Batas Cakupan</h4><p>Menekankan keselamatan aplikasi kalibrasi kimia. Sumber: Kuhn & Johnson (2013); Breiman (2001).</p>
<h4>Keterkaitan</h4><p>Berkaitan erat dengan Domain Keberlakuan (Applicability Domain) pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Random Forest pada kurva kalibrasi dengan sampel uji melampaui standar tertinggi tanpa peringatan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Pengantar Jaringan Saraf Tiruan Dangkal untuk Kimia Analitik</h2></summary>
<p><em>Konteks bab:</em> Bab ini menyajikan gambaran praktis jaringan saraf tiruan (Multi-Layer Perceptron dan autoencoder spektral sederhana) secara proporsional tanpa mendalami arsitektur deep learning umum.</p>
<p><strong>Catatan:</strong> Jaga porsi sekilas dan berorientasi praktik analitik; teori propagasi balik mendalam dan arsitektur CNN/Transformer dibahas di Bidang 08.</p>
<details>
<summary><h3>A. Arsitektur Multi-Layer Perceptron (MLP) untuk Data Kimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami struktur lapisan masukan, tersembunyi, dan keluaran dalam memodelkan hubungan nonlinier spektra.</p>
<h4>Poin bahasan</h4><p>Neuron buatan, bobot, bias, fungsi aktivasi (ReLU, tanh, sigmoid, softmax); mengapa satu hingga dua lapisan tersembunyi kecil sudah cukup untuk kebanyakan data kimia.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathbf{h} = \phi(\mathbf{W}_1 \mathbf{x} + \mathbf{b}_1)$, $\hat{\mathbf{y}} = \psi(\mathbf{W}_2 \mathbf{h} + \mathbf{b}_2)$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Reduksi dimensi spektra menggunakan PCA terlebih dahulu bila $n$ kecil. 2. Gunakan arsitektur ringkas (misalnya 16–64 neuron). 3. Skalakan fitur masukan dan keluaran regresi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: MLP 1 lapisan tersembunyi (20 neuron tanh) pada 12 skor PCA spektra UV-Vis memprediksi konsentrasi campuran 3 pewarna dengan interferensi spektral tumpang tindih. Latihan: Hitung jumlah parameter bobot+bias untuk input 10, hidden 16, output 1.</p>
<h4>Batas Cakupan</h4><p>Pengantar sekilas arsitektur MLP analitik; tidak membahas deep learning skala besar. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendasari strategi regularisasi di Bab 11.B dan autoencoder Bab 11.C.</p>
<h4>Kesalahan umum</h4><p>Membangun jaringan jutaan parameter untuk memodelkan dataset laboratorium berisi hanya 80 sampel.</p>
</details>
<details>
<summary><h3>B. Regularisasi pada Jaringan Saraf Berukuran Sampel Kecil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah jaringan saraf menghafal data latih melalui pembatasan bobot, penghentian dini, dan pengulangan seed.</p>
<h4>Poin bahasan</h4><p>Weight decay ($L_2$), dropout ringan, early stopping pada set validasi, serta perataan prediksi beberapa seed acak (bagged MLP).</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi biaya terregulasi: $\mathcal{L} = \mathcal{L}_{\text{data}} + \lambda \sum \|W_l\|_F^2$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu sisihkan set validasi internal untuk memantau kurva rugi latih vs validasi. 2. Aktifkan early stopping dengan patience wajar. 3. Jalankan 5–10 seed acak berbeda untuk mengukur variansi hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan prediksi 10 MLP kecil terregulasi $L_2$ memangkas simpangan baku RMSEP dari 0,34% menjadi 0,19%. Latihan: Identifikasi tanda overfitting dari grafik rugi latih dan validasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketahanan pelatihan untuk dataset analitik kecil-menengah. Sumber: Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Menjaga disiplin validasi sesuai Bab 13.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya satu seed acak terbaik yang kebetulan memberi skor tertinggi pada data uji.</p>
</details>
<details>
<summary><h3>C. Autoencoder Spektral untuk Kompresi dan Deteksi Anomali</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenal pemanfaatan jaringan encoder-decoder sederhana sebagai alternatif nonlinier PCA untuk mereduksi dimensi dan mendeteksi spektra menyimpang.</p>
<h4>Poin bahasan</h4><p>Struktur bottleneck laten; galat rekonstruksi sebagai analog nonlinier dari residu $Q$ (SPE); aplikasi deteksi anomali instrumen.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{RE}(\mathbf{x}) = \|\mathbf{x} - \hat{\mathbf{x}}\|_2^2$ dengan $\hat{\mathbf{x}} = D(E(\mathbf{x}))$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Latih autoencoder hanya pada spektra normal/target yang terverifikasi. 2. Tetapkan ambang $\mathrm{RE}$ dari kuantil data validasi normal. 3. Uji deteksi terhadap spektra kontaminan atau gangguan instrumen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Autoencoder bottleneck 5 neuron mengidentifikasi kerusakan lampu sumber spektrometer dari lonjakan galat rekonstruksi spektra harian. Latihan: Bandingkan kelebihan dan kekurangan autoencoder vs PCA untuk deteksi anomali.</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual autoencoder analitik; bukan riset generative deep learning. Sumber: Goodfellow, Bengio & Courville (2016).</p>
<h4>Keterkaitan</h4><p>Melengkapi metode deteksi anomali pada Bab 3 dan DD-SIMCA pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Melatih autoencoder dengan ukuran bottleneck terlalu besar sehingga spektra anomali pun ikut direkonstruksi sempurna.</p>
</details>
<details>
<summary><h3>D. Sekilas CNN 1D untuk Spektra Kontinu Berukuran Besar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami secara garis besar mengapa konvolusi 1D relevan saat tersedia ribuan spektra tanpa prapemrosesan manual berat.</p>
<h4>Poin bahasan</h4><p>Filter konvolusi lokal sepanjang sumbu panjang gelombang; ketahanan terhadap pergeseran puncak kecil; syarat volume data besar ($n \ge 1000+$).</p>
<h4>Definisi &amp; notasi</h4><p>Konvolusi diskrit 1D mengekstrak pola bentuk puncak, bahu, dan kemiringan lokal secara otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah ukuran dataset dan variasi cukup besar untuk CNN 1D. 2. Gunakan augmentasi data fisik yang sah (pergeseran kecil, derau ringan). 3. Selalu bandingkan melawan PLS/SVM yang telah dipraproses baik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pustaka spektra tanah nasional berisi 15.000 sampel NIR dapat memanfaatkan CNN 1D untuk memprediksi beberapa sifat tanah sekaligus. Latihan: Sebutkan 3 alasan mengapa CNN 1D jarang unggul pada $n = 120$.</p>
<h4>Batas Cakupan</h4><p>Hanya tinjauan konseptual sekilas; detail teknis CNN dirujuk ke Bidang 08 ILMU KOMPUTER. Sumber: Goodfellow, Bengio & Courville (2016).</p>
<h4>Keterkaitan</h4><p>Memperlihatkan batas antara kemometrika harian dan proyek deep learning skala besar.</p>
<h4>Kesalahan umum</h4><p>Menganggap CNN 1D dapat menggantikan pemahaman kimiawi dan validasi sampel pada dataset kecil.</p>
</details>
<details>
<summary><h3>E. Kapan Menghindari Jaringan Saraf Tiruan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil keputusan pragmatis memilih model sederhana ketika jaringan saraf tidak memberi keuntungan berarti.</p>
<h4>Poin bahasan</h4><p>Kriteria ambang ukuran sampel, keterbatasan auditabilitas regulatori (misalnya GMP/FDA), biaya komputasi, dan kestabilan pemeliharaan.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip parsimoni: pilih model paling sederhana dengan kinerja validasi eksternal setara dalam margin ketidakpastian.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa selisih performa MLP terhadap PLS/SVM/RF melalui validasi silang berulang. 2. Evaluasi kebutuhan dokumentasi audit regulator. 3. Tolak MLP bila peningkatannya tidak bermakna secara statistik atau praktis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada laboratorium farmasi terakreditasi dengan $n=180$, peningkatan akurasi 0,4% dari MLP tidak sebanding dengan hilangnya kemudahan audit dibanding PLS-DA. Latihan: Susun daftar 5 pertanyaan sebelum menyetujui pemakaian neural network.</p>
<h4>Batas Cakupan</h4><p>Menutup bab pengenalan neural network dengan disiplin pemilihan metode. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan implementasi regulasi pada Bab 22–23.</p>
<h4>Kesalahan umum</h4><p>Memilih jaringan saraf semata-mata demi kesan mutakhir tanpa uji banding objektif.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Fusi Data Multiblok dan Integrasi Multi-Instrumen</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas cara menggabungkan data dari beberapa instrumen analitik (misalnya NIR + Raman + HPLC atau sifat fisikokimia) untuk meningkatkan ketajaman klasifikasi dan prediksi.</p>
<p><strong>Catatan:</strong> Tekankan kewajiban penskalaan blok yang adil agar instrumen dengan jumlah kanal terbanyak tidak menenggelamkan blok lain.</p>
<details>
<summary><h3>A. Tingkatan Fusi Data: Rendah, Menengah, dan Tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih strategi penggabungan data multiblok yang paling sesuai dengan keselarasan dan dimensi instrumen.</p>
<h4>Poin bahasan</h4><p>Low-level fusion (penggabungan matriks mentah), mid-level fusion (penggabungan fitur/skor PCA/PLS), dan high-level fusion (penggabungan keputusan prediksi).</p>
<h4>Definisi &amp; notasi</h4><p>Blok data $\{\mathbf{X}_1, \mathbf{X}_2, \dots, \mathbf{X}_M\}$ dengan $n$ sampel berpasangan sama tetapi jumlah kolom $p_m$ berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi keselarasan urutan baris sampel di semua blok. 2. Mulai uji masing-masing instrumen secara tunggal. 3. Uji low-level, mid-level, lalu high-level fusion dengan CV identik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penggabungan skor PCA dari FTIR (1000 kanal) dan parameter fisikokimia (6 variabel) secara mid-level meningkatkan akurasi klasifikasi kopi dari 86% menjadi 95%. Latihan: Jelaskan mengapa low-level fusion berisiko saat $p_1 = 2000$ dan $p_2 = 5$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada integrasi multi-sensor dan multi-spektra laboratorium. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjadi kerangka bagi normalisasi blok (Bab 12.B) dan evaluasi manfaat fusi (Bab 12.E).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan matriks dengan jumlah kanal timpang secara langsung tanpa penskalaan blok.</p>
</details>
<details>
<summary><h3>B. Normalisasi Blok dan Pembobotan Sumber Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan kontribusi variansi dari masing-masing instrumen agar tidak ada blok yang mendominasi secara buatan.</p>
<h4>Poin bahasan</h4><p>Pembagian norma Frobenius per blok; pembagian akar jumlah variabel blok; pembobotan berbasis keandalan validasi.</p>
<h4>Definisi &amp; notasi</h4><p>$\tilde{\mathbf{X}}_m = \mathbf{X}_m / \|\mathbf{X}_m\|_F$ sehingga setiap blok memiliki variansi total setara ($\|\tilde{\mathbf{X}}_m\|_F = 1$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan prapemrosesan internal per blok (misalnya SNV untuk NIR, autoscaling untuk tabel). 2. Normalisasi setiap blok memakai norma Frobenius data latih. 3. Terapkan pembobotan ulang hanya jika didukung bukti validasi silang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah normalisasi Frobenius, data Raman (500 kanal) dan warna $L^*a^*b^*$ (3 variabel) menyumbang kekuatan setara saat dimodelkan bersama. Latihan: Hitung norma Frobenius sederhana untuk matriks blok 2x2.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penskalaan multiblok kemometrika. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Mendasari metode multiblok MB-PLS di Bab 12.C.</p>
<h4>Kesalahan umum</h4><p>Menghitung norma Frobenius pada gabungan data latih dan uji.</p>
</details>
<details>
<summary><h3>C. Multiblock PLS (MB-PLS) dan Ekstraksi Skor Blok</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana MB-PLS membangun superskor bersama sekaligus mempertahankan visibilitas kontribusi tiap blok.</p>
<h4>Poin bahasan</h4><p>Skor blok ($\mathbf{t}_m$) vs superskor ($\mathbf{T}$); bobot blok ($w_B$) untuk menilai instrumen mana yang paling informatif bagi respons $\mathbf{y}$.</p>
<h4>Definisi &amp; notasi</h4><p>Superskor dihitung sebagai kombinasi linear terbobot dari skor masing-masing blok instrumen.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Normalisasi semua blok pada data latih. 2. Pasang MB-PLS dengan CV untuk memilih jumlah komponen laten. 3. Inspeksi bobot blok guna menentukan apakah ada instrumen mahal yang tidak perlu dipakai rutin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analisis MB-PLS untuk mutu madu menunjukkan blok NIR menyumbang 62% bobot sedangkan blok UV-Vis menyumbang 38%, membantu manajemen menyederhanakan uji rutin. Latihan: Jelaskan manfaat bobot blok untuk efisiensi biaya laboratorium.</p>
<h4>Batas Cakupan</h4><p>Pengantar operasional MB-PLS; bukan penurunan algoritma multiblock CPCA/SO-PLS lengkap. Sumber: Wold, Sjöström & Eriksson (2001); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Melengkapi seleksi fitur domain di Bab 4 dan fusi keputusan di Bab 12.D.</p>
<h4>Kesalahan umum</h4><p>Menambahkan blok instrumen berderau tanpa menguji apakah blok tersebut benar-benar menurunkan RMSEP.</p>
</details>
<details>
<summary><h3>D. High-Level Fusion: Voting dan Stacking Prediksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keluaran model mandiri dari instrumen berbeda secara modular bahkan saat jenis datanya sangat heterogen.</p>
<h4>Poin bahasan</h4><p>Hard voting, soft voting berbobot probabilitas, dan meta-learner stacking sederhana (regresi logistik/ridge pada prediksi out-of-fold).</p>
<h4>Definisi &amp; notasi</h4><p>Soft voting berbobot: $\hat{p}_g = \sum_{m=1}^M \alpha_m \hat{p}_{m,g}$ dengan $\sum \alpha_m = 1, \alpha_m \ge 0$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Latih model optimal mandiri untuk tiap instrumen dengan skema lipatan CV identik. 2. Simpan prediksi out-of-fold tiap model. 3. Pasang meta-learner sederhana pada prediksi out-of-fold tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan probabilitas model FTIR (bobot 0,5), GC-MS (0,3), dan sensor gas (0,2) menekan galat salah tolak hingga separuh dibanding instrumen terbaik tunggal. Latihan: Jelaskan mengapa stacking wajib memakai prediksi out-of-fold.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis fusi keputusan untuk laboratorium. Sumber: Kuhn & Johnson (2013); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan validasi CV di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Melatih meta-learner stacking menggunakan prediksi in-sample dari model dasar sehingga overfitting parah.</p>
</details>
<details>
<summary><h3>E. Audit Nilai Tambah Fusi vs Biaya Instrumen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan fusi data memberi peningkatan yang bermakna secara statistik dan ekonomis dibanding instrumen tunggal.</p>
<h4>Poin bahasan</h4><p>Uji signifikansi selisih galat (paired test/bootstrap); analisis biaya-manfaat operasional penambahan instrumen; penanganan data blok hilang saat operasi.</p>
<h4>Definisi &amp; notasi</h4><p>Peningkatan bermakna menuntut $\Delta \mathrm{RMSEP}$ atau $\Delta \mathrm{AUC}$ melampaui ketidakpastian validasi silang berulang.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan metrik fusi terhadap instrumen tunggal terbaik. 2. Hitung tambahan waktu preparasi dan biaya uji per sampel. 3. Siapkan protokol cadangan jika salah satu instrumen sedang perawatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan data ICP-MS hanya meningkatkan $R^2$ sebesar 0,008 di atas NIR untuk prediksi abu, sehingga diputuskan cukup memakai NIR tunggal. Latihan: Susun kriteria go/no-go untuk adopsi fusi dua instrumen di lab QC.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi pragmatis keputusan laboratorium. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menutup bagian algoritma dan mengantar ke Validasi Ketat (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Mengadopsi fusi tiga instrumen semata karena akurasi latih naik sedikit tanpa uji signifikansi dan biaya.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Validasi Ketat, Pencegahan Kebocoran Data, dan Uji Permutasi</h2></summary>
<p><em>Konteks bab:</em> Bab ini menetapkan disiplin validasi model paling ketat dalam kemometrika agar performa yang dilaporkan benar-benar mencerminkan kinerja di sampel laboratorium baru.</p>
<p><strong>Catatan:</strong> Jadikan bab ini acuan utama audit semua eksperimen pemodelan di Buku 29.</p>
<details>
<summary><h3>A. Pemisahan Data: Acak, Kennard-Stone, dan Duplex</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan data latih dan data uji secara representatif agar seluruh rentang kimia tercakup di ruang kalibrasi.</p>
<h4>Poin bahasan</h4><p>Pemisahan acak terstratifikasi; algoritma Kennard-Stone untuk sebaran merata di ruang $\mathbf{X}$; algoritma Duplex; alasan set uji eksternal wajib dikunci sejak awal.</p>
<h4>Definisi &amp; notasi</h4><p>Kennard-Stone memilih sampel awal terjauh dari pusat lalu menambahkan sampel dengan jarak minimum terbesar ke himpunan terpilih.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kunci 20–30% sampel sebagai set uji eksternal independen. 2. Gunakan pemisahan terstratifikasi atau berbasis batch bila sampel datang dari banyak lot. 3. Jangan pernah mengubah komposisi set uji setelah melihat galat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 100 sampel polimer dengan sebaran kadar tidak merata, Kennard-Stone menjamin rentang titik ekstrem masuk ke himpunan kalibrasi tanpa membiarkan kelas minoritas hilang. Latihan: Jelaskan mengapa Kennard-Stone murni kadang terlalu optimistis dibanding pemisahan berbasis batch.</p>
<h4>Batas Cakupan</h4><p>Membahas strategi pemisahan dataset analitik. Sumber: Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi langkah pertama pipeline Bab 1.C dan Bab 13.C.</p>
<h4>Kesalahan umum</h4><p>Memilih ulang seed pemisahan acak sampai memperoleh skor RMSEP paling rendah di set uji.</p>
</details>
<details>
<summary><h3>B. Validasi Silang: k-Fold, Repeated k-Fold, dan LOO-CV</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi galat generalisasi internal dan memantau kestabilan model selama pengembangan.</p>
<h4>Poin bahasan</h4><p>Perbandingan Leave-One-Out (LOO-CV), 5-fold/10-fold CV, dan Repeated $k$-Fold CV; variansi estimasi; risiko optimisme LOO pada $n$ kecil.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{RMSECV} = \sqrt{\frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_{i,\text{CV}})^2}$ dengan prediksi out-of-fold $\hat{y}_{i,\text{CV}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Utamakan Repeated 5-fold atau 10-fold CV (misalnya 10 ulangan) dibanding LOO-CV tunggal. 2. Laporkan rata-rata beserta simpangan baku metrik lintas ulangan. 3. Hindari penggunaan LOO-CV untuk memilih banyak hiperparameter sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Repeated 10x5-fold CV pada dataset 120 sampel menunjukkan RMSEP internal $0{,}45 \pm 0{,}06\%$, memberi gambaran rentang ketidakpastian yang jauh lebih jujur daripada LOO tunggal. Latihan: Hitung jumlah model yang dilatih pada 5 ulangan 10-fold CV.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pemilihan skema CV analitik. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Diperluas ke skema berkelompok dan bersarang pada Bab 13.C–13.D.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya skor LOO-CV tinggi tanpa menyebutkan simpangan baku atau pengujian eksternal.</p>
</details>
<details>
<summary><h3>C. Validasi Berkelompok (Group CV) dan Berbasis Waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah estimasi akurasi semu akibat replikat teknis, sampel dari batch sama, atau urutan pengukuran berdekatan.</p>
<h4>Poin bahasan</h4><p>GroupKFold per batch/pemasok/pasien; Leave-One-Batch-Out; pemisahan temporal (latihan pada bulan awal, uji pada bulan akhir) untuk menangkap drift instrumen.</p>
<h4>Definisi &amp; notasi</h4><p>Semua pengamatan dengan indeks grup $g_i$ sama wajib berada seluruhnya di lipatan latih atau seluruhnya di lipatan uji.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi struktur ketergantungan (replikat injeksi, lot produksi, tanggal pengukuran). 2. Tetapkan variabel grup pada `GroupKFold`. 3. Tambahkan uji temporal bila model dipakai jangka panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan 3 replikat injeksi HPLC dari 40 vial secara acak memberi akurasi semu 99%, sedangkan GroupKFold per vial mengungkap akurasi nyata 84%. Latihan: Rancang skema validasi yang benar untuk studi 5 hari ukur $\times$ 10 sampel $\times$ 3 ulangan.</p>
<h4>Batas Cakupan</h4><p>Krusial bagi validasi operasional laboratorium pengujian. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menjamin kesiapan penerapan jangka panjang di Bab 22–23.</p>
<h4>Kesalahan umum</h4><p>Menganggap 3 ulangan pengukuran sampel yang sama sebagai 3 sampel independen berbeda.</p>
</details>
<details>
<summary><h3>D. Validasi Silang Bersarang (Nested CV) dan Kebocoran Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan proses pemilihan hiperparameter dari proses evaluasi performa agar bebas bias optimisme seleksi.</p>
<h4>Poin bahasan</h4><p>Anatomi loop dalam (tuning/seleksi fitur) dan loop luar (estimasi galat tak bias); katalog sumber kebocoran data klasik (scaling, SNV/MSC, SMOTE, seleksi fitur).</p>
<h4>Definisi &amp; notasi</h4><p>Semua transformasi $T_{\text{pre}}$, seleksi fitur $T_{\text{sel}}$, dan penyetelan $\theta$ hanya melihat data latih pada lipatan aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bungkus seluruh langkah ke dalam pipeline terpadu. 2. Gunakan loop dalam untuk mencari $(C, \gamma, A)$ atau subset fitur. 3. Evaluasi pemenang loop dalam hanya pada lipatan luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menjalankan seleksi fitur VIP di luar CV menghasilkan $Q^2 = 0{,}88$, namun Nested CV mengungkap performa sesungguhnya hanya $Q^2 = 0{,}52$. Latihan: Temukan 3 potensi kebocoran data dari pseudocode pemrosesan spektra.</p>
<h4>Batas Cakupan</h4><p>Protokol wajib anti-leakage untuk semua publikasi dan validasi industri. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Diterapkan konsisten pada Bab 4, Bab 9, dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menghitung mean, SD, atau oversampling SMOTE sebelum memecah lipatan CV.</p>
</details>
<details>
<summary><h3>E. Uji Permutasi (Y-Scrambling) dan Verifikasi Set Eksternal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji apakah kinerja model melampaui peluang acak murni sekaligus mengonfirmasi stabilitas pada set uji terpisah.</p>
<h4>Poin bahasan</h4><p>Uji permutasi untuk regresi dan klasifikasi ($R^2$, $Q^2$, AUC acak); metrik regresi eksternal ($\mathrm{RMSEP}$, $R^2_{\text{pred}}$, bias, RPD); uji residu sistematis.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai $\mathrm{RPD} = \mathrm{SD}(y_{\text{uji}})/\mathrm{RMSEP}$ sebagai indikator rasio sebaran data terhadap galat prediksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan 500–1.000 permutasi label/respons pada pipeline penuh. 2. Evaluasi model akhir pada set uji eksternal tepat satu kali. 3. Periksa bias rata-rata dan plot prediksi vs aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kalibrasi protein gandum NIR mencapai $\mathrm{RMSEP} = 0{,}31\%$, $R^2_{\text{pred}} = 0{,}94$, bias $+0{,}02\%$, dan $\mathrm{RPD} = 4{,}1$ yang layak untuk skrining cepat. Latihan: Interpretasikan nilai RPD $< 1{,}5$ vs RPD $> 3{,}0$.</p>
<h4>Batas Cakupan</h4><p>Menutup kerangka validasi wajib sebelum membahas metrik khusus dan ketidakseimbangan kelas. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 13 dengan Domain Keberlakuan pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan nilai RPD tinggi semata-mata karena rentang konsentrasi sampel sengaja dibuat sangat ekstrem.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Evaluasi Metrik, Ketidakseimbangan Kelas, dan Ambang Keputusan</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas pemilihan metrik yang tepat untuk masalah klasifikasi dan regresi analitik, penanganan data kelas timpang (seperti kontaminasi langka), serta penyesuaian ambang keputusan sesuai biaya kesalahan.</p>
<p><strong>Catatan:</strong> Pastikan setiap metrik dikaitkan dengan konsekuensi nyata di laboratorium (risiko lolos produk cacat vs biaya uji ulang).</p>
<details>
<summary><h3>A. Matriks Konfusi, Sensitivitas, Spesifisitas, dan F1</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari ilusi akurasi global dengan menilai kinerja tiap kelas secara terpisah dan terukur.</p>
<h4>Poin bahasan</h4><p>TP, TN, FP, FN; presisi, recall/sensitivitas, spesifisitas, $F_1$-score, dan Matthews Correlation Coefficient (MCC).</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{MCC} = \frac{TP\cdot TN - FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}$ dengan rentang $[-1, +1]$ (jika salah satu penyebut bernilai nol karena kelas tak terprediksi/absen, MCC ditetapkan $0$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu laporkan matriks konfusi mentah beserta jumlah sampelnya. 2. Gunakan MCC atau balanced accuracy untuk evaluasi ringkas biner. 3. Pilih presisi atau recall sesuai risiko domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari matriks konfusi $[TP=18, FN=2, FP=4, TN=76]$, diperoleh recall $= 18/20 = 0{,}90$, presisi $= 18/22 \approx 0{,}818$, $F_1 \approx 0{,}857$, dan $\mathrm{MCC} = (1368 - 8)/\sqrt{22 \times 20 \times 80 \times 78} \approx 0{,}821$. Latihan: Hitung metrik serupa untuk $[TP=14, FN=6, FP=3, TN=77]$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi klasifikasi diagnostik laboratorium. Sumber: Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar evaluasi model pada Bab 17 dan Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan akurasi total tanpa menampilkan matriks konfusi.</p>
</details>
<details>
<summary><h3>B. Kurva ROC, PR-AUC, dan Perbandingan Lintas Model</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai daya pisah model secara menyeluruh melintasi seluruh kemungkinan ambang keputusan.</p>
<h4>Poin bahasan</h4><p>Receiver Operating Characteristic (ROC-AUC); Precision-Recall AUC (PR-AUC) saat kelas positif sangat jarang; uji DeLong atau bootstrap perbandingan AUC.</p>
<h4>Definisi &amp; notasi</h4><p>ROC memplot TPR terhadap FPR; kurva PR memplot presisi terhadap recall yang jauh lebih peka terhadap prevalensi rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan ROC-AUC untuk kelas relatif berimbang. 2. Tambahkan PR-AUC ketika proporsi kelas positif $< 15\%$. 3. Plotkan selang kepercayaan bootstrap saat membandingkan dua kurva.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada deteksi residu pestisida langka (prevalensi 4%), dua model sama-sama punya ROC-AUC 0,94 tetapi PR-AUC model pertama 0,79 vs 0,51 sehingga model pertama jauh lebih hemat uji konfirmasi. Latihan: Jelaskan perbedaan baseline acak ROC-AUC (0,5) vs PR-AUC (prevalensi).</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi ranking probabilistik; bukan kurva kalibrasi regresi. Sumber: Kuhn & Johnson (2013); Hastie, Tibshirani & Friedman (2009).</p>
<h4>Keterkaitan</h4><p>Melengkapi optimasi ambang pada Bab 14.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan ROC-AUC semata untuk membandingkan model pada kasus prevalensi sangat rendah.</p>
</details>
<details>
<summary><h3>C. Optimasi Ambang Keputusan Berbasis Biaya Asimetris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan ambang klasifikasi dengan biaya nyata antara false positive (uji ulang) dan false negative (risiko konsumen/regulasi).</p>
<h4>Poin bahasan</h4><p>Indeks Youden; minimisasi expected cost; penyesuaian ambang terpisah pada set validasi agar set uji tetap tak bias.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{Cost}(t) = c_{\text{FP}}\cdot \mathrm{FP}(t) + c_{\text{FN}}\cdot \mathrm{FN}(t)$ dengan $c_{\text{FN}} \gg c_{\text{FP}}$ pada uji keamanan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan rasio biaya kesalahan bersama tim mutu/regulasi. 2. Cari ambang $t^*$ pada prediksi out-of-fold. 3. Kunci $t^*$ dan verifikasi kinerjanya di set uji eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam uji keamanan pangan, menurunkan ambang deteksi dari $0{,}50$ ke $0{,}25$ meningkatkan sensitivitas dari 82% menjadi 97% dengan konsekuensi kenaikan kecil uji konfirmasi ulang. Latihan: Hitung biaya total untuk dua kandidat ambang bila $c_{\text{FN}} = 10 c_{\text{FP}}$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengambilan keputusan operasional laboratorium. Sumber: Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan aturan keputusan risiko di Buku 28 namun pada ranah klasifikasi ML.</p>
<h4>Kesalahan umum</h4><p>Mengoptimalkan ambang keputusan langsung pada set uji akhir.</p>
</details>
<details>
<summary><h3>D. Strategi Resampling Kelas: Oversampling, Undersampling, dan SMOTE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani ketidakseimbangan kelas pada pelatihan tanpa merusak distribusi spektra asli atau memicu kebocoran data.</p>
<h4>Poin bahasan</h4><p>Random undersampling, class weights (lebih aman untuk spektra), SMOTE dan risikonya menciptakan spektra sintetis tidak realistis secara kimia.</p>
<h4>Definisi &amp; notasi</h4><p>SMOTE menginterpolasi titik baru $\mathbf{x}_{\text{baru}} = \mathbf{x}_i + \lambda(\mathbf{x}_{\text{nn}} - \mathbf{x}_i)$ dengan $\lambda \in [0, 1]$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Utamakan pembobotan kelas (`class_weight='balanced'`) sebelum mencoba SMOTE. 2. Bila memakai SMOTE, jalankan hanya di dalam data latih tiap lipatan CV. 3. Verifikasi secara visual apakah spektrum sintetis masih masuk akal secara fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pembobotan kelas pada SVM linear menaikkan sensitivitas kelas tercemar dari 45% menjadi 88% tanpa menghasilkan artefak spektral sintetis. Latihan: Sebutkan bahaya utama menerapkan SMOTE sebelum membagi lipatan validasi.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada ketidakseimbangan data kimia; bukan varian SMOTE lanjut untuk citra. Sumber: Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Melengkapi strategi pemodelan kelas PLS-DA (Bab 6.D).</p>
<h4>Kesalahan umum</h4><p>Menerapkan SMOTE di seluruh dataset lalu menjalankan CV sehingga sampel uji mirip dengan sampel latih sintetis.</p>
</details>
<details>
<summary><h3>E. Metrik Regresi Multivariat dan Analisis Residu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi model kuantitatif secara lengkap melewati satu angka $R^2$ saja.</p>
<h4>Poin bahasan</h4><p>RMSE, MAE, bias rata-rata, $R^2_{\text{pred}}$, SEP (bias-corrected), dan uji pola residu terhadap nilai prediksi (heteroskedastisitas/nonlinieritas).</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{RMSEP} = \sqrt{\mathrm{Bias}^2 + \mathrm{SEP}^2}$ sehingga kesalahan sistematis dan acak dapat dipisahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Laporkan RMSEP, MAE, bias, dan $R^2_{\text{pred}}$ secara bersamaan. 2. Plot residu terhadap nilai prediksi dan waktu ukur. 3. Investigasi pola lengkung atau kipas pada plot residu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kalibrasi kadar air menunjukkan $\mathrm{RMSEP} = 0{,}42\%$ dengan bias $+0{,}31\%$ dan $\mathrm{SEP} = 0{,}28\%$, menandakan koreksi bias tunggal mampu memperbaiki akurasi secara drastis. Latihan: Hitung SEP jika $\mathrm{RMSEP} = 0{,}50$ dan bias $= 0{,}30$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi kuantitatif kalibrasi multivariat. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan prediksi sifat fisikokimia di Bab 18 dan transfer kalibrasi di Bab 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap $R^2$ tinggi otomatis menjamin tidak ada bias sistematis atau residu melengkung.</p>
</details>
<details>
<summary><h3>F. Perbandingan Model secara Statistik dan Prinsip Parsimoni</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah satu model benar-benar mengungguli model lain atau sekadar menang secara acak pada sampel uji.</p>
<h4>Poin bahasan</h4><p>Uji McNemar untuk dua klasifier berpasangan; uji Wilcoxon signed-rank/paired bootstrap pada galat lipatan CV; aturan 1-SE untuk memilih model lebih sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Uji McNemar (syarat $n_{01} + n_{10} > 0$) menilai sel diskordan: $\chi^2 = (|n_{01} - n_{10}| - 1)^2 / (n_{01} + n_{10})$; gunakan uji binomial eksak apabila $n_{01} + n_{10} < 25$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi semua kandidat model pada pembagian lipatan CV yang persis sama. 2. Jalankan uji statistik berpasangan terhadap model terbaik. 3. Jika selisih tidak signifikan ($p > 0{,}05$), pilih model paling sederhana dan mudah ditafsirkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n_{01} = 18$ dan $n_{10} = 10$ ($n_{01}+n_{10}=28 \ge 25$), diperoleh $\chi^2 = (|18-10|-1)^2 / 28 = 49/28 = 1{,}75$ ($p \approx 0{,}19$, selisih belum signifikan) sehingga model lebih sederhana dipilih. Latihan: Tentukan apakah perlu uji binomial eksak bila $n_{01}=6$ dan $n_{10}=2$.</p>
<h4>Batas Cakupan</h4><p>Menjaga objektivitas keputusan pemilihan algoritma. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menutup kerangka evaluasi sebelum memasuki interpretabilitas Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengklaim model A lebih baik daripada model B hanya karena skor CV berbeda 0,3% tanpa uji ketidakpastian.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Interpretabilitas Model dan Keterlacakan Kimiawi</h2></summary>
<p><em>Konteks bab:</em> Bab ini memastikan model prediktif tidak menjadi kotak hitam dengan menghubungkan bobot statistik, nilai VIP, dan skor SHAP kembali ke gugus fungsi atau mekanisme kimia nyata.</p>
<p><strong>Catatan:</strong> Tekankan bahwa interpretasi fitur menjelaskan perilaku model pada data tersebut, bukan bukti kausalitas kimiawi mutlak.</p>
<details>
<summary><h3>A. Mengapa Keterlacakan Kimiawi Penting di Laboratorium</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan prediksi korelatif yang rapuh dari model yang bertumpu pada pita serapan kimiawi sejati (Clever Hans effect).</p>
<h4>Poin bahasan</h4><p>Risiko korelasi semu (spurious correlations) seperti efek hari ukur atau nomor botol; kepercayaan analis dan persyaratan audit regulator.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi domain: kesesuaian puncak fitur terpenting dengan tabel referensi spektroskopi (FTIR, NIR, Raman, $m/z$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak daftar 10–20 fitur atau pita teratas yang menggerakkan model. 2. Cocokkan dengan literatur gugus fungsi analit target. 3. Hapus atau investigasi fitur yang ternyata berkorelasi dengan artefak latar/batch.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model klasifikasi kesegaran ternyata mengandalkan puncak kontaminasi plastik wadah uji, bukan senyawa metabolit sampel; inspeksi fitur langsung mengungkap cacat ini. Latihan: Sebutkan 3 tanda korelasi semu pada dataset laboratorium.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretabilitas berbasis domain kimia analitik. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendasari seluruh teknik penjelasan pada Bab 15.B–15.E.</p>
<h4>Kesalahan umum</h4><p>Menerima model berakurasi tinggi tanpa memeriksa pita panjang gelombang mana yang sebenarnya dipakai memprediksi.</p>
</details>
<details>
<summary><h3>B. Koefisien Regresi, Loading, dan VIP untuk Model Laten</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan bobot model linier dan PLS secara tepat pada spektra kolinear.</p>
<h4>Poin bahasan</h4><p>Selectivity Ratio (SR), koefisien regresi PLS ($\mathbf{b}_{\text{PLS}}$), loading prediktif, S-plot OPLS-DA, dan VIP scores; alasan memeriksa tanda dan besar koefisien sekaligus.</p>
<h4>Definisi &amp; notasi</h4><p>$\hat{\mathbf{y}} = \mathbf{X}\mathbf{b}_{\text{PLS}}$ dengan interpretasi relatif hanya sah jika seluruh variabel berada pada skala sebanding.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plotkan $\mathbf{b}_{\text{PLS}}$ dan VIP secara bertumpuk di atas spektrum rata-rata kelas. 2. Soroti wilayah dengan $\mathrm{VIP} > 1$ dan koefisien konsisten lintas lipatan CV. 3. Waspadai pergeseran tanda akibat kolinearitas ekstrem.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Peninjauan koefisien PLS pada analisis etanol-air menunjukkan puncak positif kuat pada 1045 cm$^{-1}$ (regangan C–O etanol). Latihan: Jelaskan mengapa fitur ber-VIP tinggi belum tentu memiliki korelasi univariat kuat.</p>
<h4>Batas Cakupan</h4><p>Khusus model berbasis proyeksi linier/laten. Sumber: Wold, Sjöström & Eriksson (2001); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan seleksi fitur Bab 4.B dan klasifikasi Bab 6.</p>
<h4>Kesalahan umum</h4><p>Membandingkan langsung magnitudo koefisien mentah pada variabel yang berbeda satuan dan belum terstandar.</p>
</details>
<details>
<summary><h3>C. SHAP (Shapley Additive Explanations) pada Data Kimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan prediksi model nonlinier (RF, Boosting, SVM, MLP) baik secara global maupun per sampel individu.</p>
<h4>Poin bahasan</h4><p>Nilai Shapley aditif; ringkasan global (beeswarm plot) dan penjelasan lokal (waterfall plot); tantangan kolinearitas spektra dan solusi pengelompokan fitur (grouped SHAP).</p>
<h4>Definisi &amp; notasi</h4><p>$f(\mathbf{x}) = \phi_0 + \sum_{j=1}^p \phi_j$ dengan $\phi_j$ kontribusi marginal rata-rata fitur ke-$j$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan TreeSHAP untuk model pohon atau KernelSHAP pada skor PCA/fitur terpilih. 2. Kelompokkan pita spektral berdekatan saat menafsirkan spektra kontinu. 3. Periksa penjelasan lokal pada sampel salah klasifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Waterfall plot SHAP menjelaskan mengapa satu sampel kopi ditolak sebagai Robusta: rendahnya skor pita asam klorogenat dan tingginya rasio kafein mendorong peluang ke kelas Robusta. Latihan: Jelaskan mengapa $\sum \phi_j$ harus sama dengan selisih prediksi terhadap nilai dasar.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis SHAP untuk kimia analitik; tidak menurunkan teori permainan koperatif penuh. Sumber: Lundberg & Lee (2017).</p>
<h4>Keterkaitan</h4><p>Membantu diagnosis kesalahan prediksi pada Bab 17–19.</p>
<h4>Kesalahan umum</h4><p>Menghitung SHAP langsung pada 2.000 kanal spektra mentah berkorelasi tinggi sehingga atribusi terpecah tak stabil.</p>
</details>
<details>
<summary><h3>D. Partial Dependence Plots (PDP) dan ICE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan hubungan marginal antara satu fitur analitik dan keluaran prediksi model nonlinier.</p>
<h4>Poin bahasan</h4><p>Partial Dependence Plot (rata-rata global) vs Individual Conditional Expectation (garis per sampel) untuk mendeteksi interaksi antarvariabel.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{PD}_S(\mathbf{x}_S) = \mathrm{E}_{\mathbf{x}_C}[\hat{f}(\mathbf{x}_S, \mathbf{x}_C)]$ yang diestimasi dengan perataan atas data latih.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih 2–4 fitur paling penting dari VIP/SHAP. 2. Plotkan PDP bersama garis ICE. 3. Waspadai kombinasi fitur tak realistis saat variabel saling berkorelasi kuat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kurva PDP hubungan intensitas puncak karbonil terhadap kadar peroksida memperlihatkan kejenuhan nonlinier di atas 25 meq/kg. Latihan: Jelaskan apa arti jika garis-garis ICE saling bersilangan tajam.</p>
<h4>Batas Cakupan</h4><p>Pengantar visualisasi efek marginal model nonlinier. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman efek nonlinier pada Bab 9–10.</p>
<h4>Kesalahan umum</h4><p>Memaksakan pembacaan PDP di wilayah kombinasi spektra yang tidak mungkin terjadi secara fisik.</p>
</details>
<details>
<summary><h3>E. Stabilitas Atribusi Fitur dan Dokumentasi Kimiawi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan fitur yang dilaporkan sebagai penanda kimiawi muncul konsisten meski data latih berubah sedikit.</p>
<h4>Poin bahasan</h4><p>Indeks stabilitas Jaccard atau Kuncheva antar lipatan CV; pelaporan peta spektra penting beserta pita toleransi panjang gelombang.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks Jaccard $J(S_1, S_2) = |S_1 \cap S_2| / |S_1 \cup S_2|$ antara himpunan fitur terpilih dua lipatan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak daftar 15 fitur teratas di setiap lipatan CV. 2. Hitung rata-rata indeks Jaccard antar pasangan lipatan. 3. Hanya laporkan fitur yang frekuensi kemunculannya tinggi (misalnya $> 70\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika dua lipatan CV masing-masing memilih 10 fitur dengan 6 fitur yang sama, indeks Jaccard-nya adalah $J = 6 / (10 + 10 - 6) = 6/14 \approx 0{,}429$; fitur penanda wajib diuji lintas 50 bootstrap agar frekuensi kemunculannya tinggi. Latihan: Hitung indeks Jaccard bila dua himpunan berukuran 12 memiliki 9 irisan sama.</p>
<h4>Batas Cakupan</h4><p>Menutup kerangka interpretabilitas dengan standar keterulangan ilmiah. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendukung validasi publikasi riset di Bab 21 dan audit regulasi di Bab 23.</p>
<h4>Kesalahan umum</h4><p>Mengumumkan satu panjang gelombang tunggal sebagai penanda universal tanpa uji stabilitas bootstrap.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Domain Keberlakuan (Applicability Domain) dan Ketidakpastian</h2></summary>
<p><em>Konteks bab:</em> Bab ini menetapkan pagar pengaman agar model hanya mengeluarkan prediksi ketika sampel baru masih berada di dalam ruang kimiawi yang dikenali saat pelatihan.</p>
<p><strong>Catatan:</strong> Integrasikan dengan prinsip ketidakpastian pengukuran pada Buku 28 tanpa mengulang ISO/IEC 17025 rinci.</p>
<details>
<summary><h3>A. Konsep Applicability Domain (AD) dalam Kimia Prediktif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami batas sah extrapolasi/interpolasi model agar sistem menolak atau memberi peringatan pada sampel asing.</p>
<h4>Poin bahasan</h4><p>Batas ruang deskriptor/spektral vs batas ruang respons; kategori `dalam domain` (reliable) vs `di luar domain` (warning/reject).</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi indikator domain $I_{\text{AD}}(\mathbf{x}) \in \{0, 1\}$ yang wajib dievaluasi sebelum menampilkan prediksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan definisi ruang AD (berbasis leverage, jarak, atau kepadatan) dari data latih. 2. Uji persentase sampel validasi/asing yang terdeteksi benar. 3. Sediakan aturan tindak lanjut laboratorium untuk sampel di luar AD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model prediksi kadar lemak susu untuk susu sapi menolak sampel susu kambing sebagai `di luar domain` karena struktur asam lemak berada jauh di luar batas kalibrasi. Latihan: Bedakan kesalahan `model salah prediksi` dari `sampel di luar AD`.</p>
<h4>Batas Cakupan</h4><p>Konsep AD untuk model prediktif kimia analitik. Sumber: Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan deteksi pencilan Bab 3 dan implementasi rutin Bab 23.</p>
<h4>Kesalahan umum</h4><p>Membiarkan model mengeluarkan angka prediksi tanpa indikator peringatan untuk setiap sampel baru.</p>
</details>
<details>
<summary><h3>B. Penentuan Batas AD: Leverage, Jarak kNN, dan Q-Residual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan tiga kriteria kuantitatif praktis untuk menilai keabsahan posisi suatu sampel uji.</p>
<h4>Poin bahasan</h4><p>Batas leverage Williams plot ($h^* = 3(A+1)/n$ atau $2(A+1)/n$); rata-rata jarak ke $k$ tetangga terdekat; kombinasi $T^2$ dan $Q$-residual pada spektra.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan gabungan konservatif: sampel masuk AD hanya jika $T^2 \le T^2_{\text{crit}}$ dan $Q \le Q_{\text{crit}}$ (atau $d_{k\text{NN}} \le d_{\text{crit}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung ambang AD dari kuantil 95% atau 99% data latih. 2. Verifikasi pada set uji normal dan sampel asing sengaja. 3. Kalibrasi ambang bila tingkat alarm palsu terlalu tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model dengan $A = 4$ komponen dan $n = 60$ sampel latih, batas kritis leverage Williams adalah $h^* = 3(4+1)/60 = 0{,}25$; senyawa baru dengan $h_i = 0{,}48 > 0{,}25$ ditandai sebagai ekstrapolasi berisiko. Latihan: Hitung batas $h^*$ untuk $A = 5$ dan $n = 90$.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kriteria berbasis ruang fitur. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada sistem pengawasan rutin QC Bab 22.</p>
<h4>Kesalahan umum</h4><p>Hanya menggunakan rentang minimum-maksimum tiap fitur terpisah (bounding box) yang mengabaikan korelasi antarfitur.</p>
</details>
<details>
<summary><h3>C. Ketidakpastian Prediksi Lokal dan Interval Prediksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyertakan ukuran keyakinan atau rentang prediksi di sekitar angka tunggal keluaran model.</p>
<h4>Poin bahasan</h4><p>Aproksimasi interval prediksi berbasis leverage untuk PLS; variansi antar-pohon Random Forest; pengantar conformal prediction yang bebas asumsi distribusi.</p>
<h4>Definisi &amp; notasi</h4><p>Conformal prediction menjamin cakupan marginal $P(Y_{\text{uji}} \in \mathcal{C}(\mathbf{x}_{\text{uji}})) \ge 1 - \alpha$ pada data yang dapat dipertukarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sisihkan himpunan kalibrasi terpisah untuk menghitung skor nonkonformitas $|y_i - \hat{y}_i|$. 2. Ambil kuantil ke-$(1-\alpha)$ sebagai lebar interval $\hat{q}$. 3. Laporkan prediksi sebagai $\hat{y}_{\text{baru}} \pm \hat{q}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi kadar air tablet memakai PLS disertai interval prediksi conformal 95% memberi $4{,}20 \pm 0{,}38\%$, memudahkan keputusan lulus/gagal terhadap batas spesifikasi $5{,}0\%$. Latihan: Jelaskan perbedaan interval kepercayaan rata-rata vs interval prediksi sampel tunggal.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis estimasi ketidakpastian keluaran model ML; ketidakpastian ISO 17025 rinci ada di Buku 28. Sumber: Shafer & Vovk (2008); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menghubungkan keluaran model kemometrika dengan aturan keputusan di Buku 28.</p>
<h4>Kesalahan umum</h4><p>Melaporkan hanya nilai prediksi titik tanpa rentang ketidakpastian saat sampel berada dekat batas spesifikasi.</p>
</details>
<details>
<summary><h3>D. Deteksi Pergeseran Distribusi (Covariate Shift)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali perubahan bertahap spektra sampel produksi akibat bahan baku baru, musim panen, atau penuaan detektor.</p>
<h4>Poin bahasan</h4><p>Pemantauan grafik kendali EWMA/Shewhart pada skor $T^2$ dan $Q$ harian; perbandingan distribusi prediksi bulanan memakai Kolmogorov-Smirnov atau Population Stability Index (PSI).</p>
<h4>Definisi &amp; notasi</h4><p>Lonjakan beruntun rasio sampel di luar batas $Q_{0{,}95}$ melampaui 10–15% menjadi alarm dini covariate shift.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan garis dasar distribusi skor latih. 2. Pantau laju alarm AD mingguan. 3. Lakukan uji konfirmasi referensi acak untuk memisahkan perubahan produk dari drift instrumen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pergantian pemasok pati jagung menaikkan proporsi sampel melewati $Q_{0{,}99}$ dari 2% menjadi 24% dalam seminggu sehingga memicu jadwal kalibrasi ulang. Latihan: Usulkan ambang tindakan kuning dan merah untuk pemantauan laju luar-AD.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengawasan kualitas model berkelanjutan. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung ke transfer kalibrasi dan pemeliharaan model di Bab 20.</p>
<h4>Kesalahan umum</h4><p>Menunggu sampai komplain pelanggan muncul sebelum memeriksa pergeseran distribusi spektra rutin.</p>
</details>
<details>
<summary><h3>E. Protokol Penolakan Aman (Human-in-the-Loop)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang alur eskalasi ketika model menyatakan tidak yakin atau sampel berada di luar AD.</p>
<h4>Poin bahasan</h4><p>Tiga tingkat keputusan otomatis: `terima langsung`, `verifikasi analis`, dan `wajib uji metode referensi`; pencatatan sampel baru untuk pembaruan model terkontrol.</p>
<h4>Definisi &amp; notasi</h4><p>Mekanisme abstensi (selective classification) meningkatkan presisi pada keputusan otomatis dengan mengalihkan kasus ambigu ke pengujian manual.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan kriteria pemicu eskalasi (luar AD atau probabilitas dekat 0,5). 2. Rute sampel tersebut ke uji referensi terakreditasi. 3. Evaluasi berkala apakah sampel baru tersebut perlu dimasukkan ke versi model berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem skrining cepat pelarut meloloskan 88% lot otomatis dengan kesalahan $< 0{,}5\%$ dan mengalihkan 12% lot batas abu-abu ke uji GC referensi. Latihan: Susun SOP singkat penanganan sampel yang ditolak AD.</p>
<h4>Batas Cakupan</h4><p>Tata kelola keselamatan keputusan laboratorium berbasis AI. Sumber: Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menutup kerangka keandalan sebelum masuk ke studi kasus aplikasi Bab 17–22.</p>
<h4>Kesalahan umum</h4><p>Mendesak sistem agar tetap memberi keputusan lulus/gagal otomatis meskipun skor keyakinan di bawah ambang.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi: Klasifikasi Spektra UV-Vis, NIR, FTIR, dan Raman</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengintegrasikan seluruh konsep prapemrosesan, pemodelan, validasi, dan interpretasi ke dalam studi kasus klasifikasi spektra instrumen laboratorium nyata.</p>
<p><strong>Catatan:</strong> Tunjukkan perbedaan pilihan prapemrosesan dan algoritma yang optimal untuk masing-masing modalitas spektroskopi.</p>
<details>
<summary><h3>A. Klasifikasi Spektra NIR untuk Bahan Padat dan Pangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatasi pita overtone lebar yang saling bertumpuk dan efek hamburan partikel pada sampel bubuk atau biji-bijian.</p>
<h4>Poin bahasan</h4><p>Alur baku SNV + turunan ke-1/ke-2 Savitzky-Golay; pembandingan PLS-DA, SVM linear, dan DD-SIMCA; efek kelembapan dan ukuran partikel.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang khas NIR: 4.000–12.500 cm$^{-1}$ (800–2.500 nm) yang didominasi overtone dan kombinasi O–H, N–H, dan C–H.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan koreksi hamburan (SNV/MSC) dan turunan Savitzky-Golay. 2. Evaluasi PLS-DA dan SVM linear memakai Group CV per batch. 3. Verifikasi pita terpenting terhadap tabel overtone kimiawi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klasifikasi mutu biji kopi (premium vs cacat) memakai NIR portabel dengan SNV + SG1 + PLS-DA mencapai akurasi uji 94,5%. Latihan: Tentukan mengapa turunan pertama sering lebih aman daripada turunan kedua pada spektrometer NIR portabel berderau.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi klasifikasi NIR; fisika optik instrumen di luar cakupan. Sumber: Rinnan, van den Berg & Engelsen (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menerapkan alur kerja Bab 2, Bab 6, dan Bab 13 secara terpadu.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan variasi kadar air lingkungan yang sangat kuat mendominasi pita O–H NIR.</p>
</details>
<details>
<summary><h3>B. Klasifikasi Spektra FTIR/ATR untuk Identifikasi Polimer dan Obat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan pita vibrasi fundamental tajam di daerah sidik jari (fingerprint region) untuk identifikasi bahan kimia cepat.</p>
<h4>Poin bahasan</h4><p>Pemilihan daerah sidik jari (600–1.800 cm$^{-1}$); penghapusan gangguan CO$_2$/H$_2$O atmosfer; normalisasi vektor $L_2$; perbandingan korelasi pustaka vs kNN/SVM.</p>
<h4>Definisi &amp; notasi</h4><p>Pita vibrasi fundamental tajam memungkinkan pemisahan jelas antar isomer atau jenis polimer.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Potong wilayah derau atau pita CO$_2$ (2.280–2.400 cm$^{-1}$). 2. Lakukan normalisasi area/vektor dan baseline correction ringan. 3. Gunakan SVM linear atau kNN korelasi dengan validasi silang antar-batch.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Identifikasi 8 jenis mikroplastik laut memakai ATR-FTIR dan SVM linear mencapai macro-$F_1 = 0{,}97$ meski beberapa sampel sedikit teroksidasi. Latihan: Mengapa koreksi garis dasar berlebihan berbahaya bagi wilayah sidik jari padat puncak?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemodelan spektra inframerah tengah. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan autentikasi sediaan farmasi pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Melatih klasifikasi polimer hanya dengan sampel standar murni tanpa variasi pelapukan atau kontaminasi permukaan.</p>
</details>
<details>
<summary><h3>C. Klasifikasi Spektra Raman dan Penanganan Fluoresensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengolah spektra hamburan Raman beresolusi tinggi yang sering tertutup latar fluoresensi melengkung.</p>
<h4>Poin bahasan</h4><p>Penghilangan latar fluoresensi memakai AsLS/airPLS; penghapusan lonjakan sinar kosmik (cosmic ray removal); pembandingan Random Forest vs SVM setelah reduksi PCA.</p>
<h4>Definisi &amp; notasi</h4><p>Sinyal Raman sangat sensitif terhadap ikatan nonpolar (C=C, S–S, cincin aromatik) dan lemah terganggu oleh air.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Singkirkan spike sinar kosmik secara otomatis/manual sebelum prapemrosesan lain. 2. Terapkan AsLS untuk meratakan latar fluoresensi. 3. Normalisasi vektor lalu jalankan PLS-DA atau SVM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klasifikasi pigmen alami dan pewarna sintetis dalam sampel cair memanfaatkan Raman dengan airPLS + normalisasi $L_2$ menghasilkan sensitivitas 96%. Latihan: Jelaskan urutan yang benar antara penghapusan sinar kosmik dan penghalusan Savitzky-Golay.</p>
<h4>Batas Cakupan</h4><p>Fokus pada strategi pengolahan data Raman analitik. Sumber: Rinnan, van den Berg & Engelsen (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 2.C (AsLS/airPLS) dan Bab 17.D.</p>
<h4>Kesalahan umum</h4><p>Melakukan penghalusan sebelum membuang lonjakan sinar kosmik sehingga spike melebar menjadi puncak palsu.</p>
</details>
<details>
<summary><h3>D. Klasifikasi Spektra UV-Vis dan Profil Fluoresensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak pola pembeda halus dari pita serapan elektronik lebar pada larutan, ekstrak tumbuhan, dan pengujian pangan cair.</p>
<h4>Poin bahasan</h4><p>Efek pengenceran/kadar dan kebutuhan normalisasi area; turunan pertama untuk memperjelas bahu pita; penggunaan excitation-emission matrix (EEM) sekilas.</p>
<h4>Definisi &amp; notasi</h4><p>Normalisasi area $x_{ij}^{\text{norm}} = x_{ij} / \sum_k x_{ik}$ memisahkan bentuk spektral dari perbedaan konsentrasi total.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan absorbansi berada di rentang linier Beer-Lambert ($0{,}1$–$1{,}2$). 2. Terapkan normalisasi area atau SNV bila konsentrasi ekstrak bervariasi. 3. Bandingkan PCA-LDA dan PLS-DA pada validasi eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Identifikasi jenis teh herbal dari ekstrak cair memakai spektra UV-Vis 220–450 nm setelah normalisasi area dan SG1 mencapai balanced accuracy 92%. Latihan: Mengapa absorbansi di atas 2,0 merusak pemodelan klasifikasi UV-Vis?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengolahan data spektra UV-Vis cair. Sumber: Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Melengkapi perbandingan modalitas spektroskopi sebelum membahas prediksi sifat di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Mencampur sampel dengan tingkat pengenceran berbeda tanpa normalisasi sehingga model hanya belajar membedakan konsentrasi.</p>
</details>
<details>
<summary><h3>E. Studi Perbandingan Pemilihan Modalitas untuk Kasus QC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang kerangka evaluasi memilih instrumen terbaik dengan mempertimbangkan akurasi, biaya preparasi, kecepatan, dan portabilitas.</p>
<h4>Poin bahasan</h4><p>Perbandingan matriks trade-off UV-Vis, NIR, FTIR, dan Raman berdasarkan kelembapan sampel, kebutuhan preparasi, sensitivitas, dan stabilitas model.</p>
<h4>Definisi &amp; notasi</h4><p>Skor kelayakan berbasis akurasi validasi eksternal, waktu per sampel, dan ketahanan lingkungan uji.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan benchmark kecil memakai protokol validasi identik pada kandidat instrumen. 2. Evaluasi sensitivitas terhadap gangguan matriks nyata. 3. Pilih instrumen yang paling stabil secara operasional.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk uji kadar protein dan lemak biji kedelai basah langsung di gudang, NIR refleksi lebih unggul dibanding FTIR karena penetrasi lebih dalam dan minim preparasi. Latihan: Pilih modalitas paling tepat untuk skrining obat cair dalam botol kaca bening.</p>
<h4>Batas Cakupan</h4><p>Sintesis terapan lintas modalitas spektroskopi. Sumber: Brereton (2007); Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Menjembatani klasifikasi spektra (Bab 17) ke prediksi sifat (Bab 18).</p>
<h4>Kesalahan umum</h4><p>Memilih instrumen semata karena akurasi riset tinggi tanpa menilai kecepatan dan keandalan preparasi QC rutin.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi: Prediksi Sifat Fisikokimia, Kalibrasi, dan QSPR</h2></summary>
<p><em>Konteks bab:</em> Bab ini membahas penggunaan model regresi kemometrika dan ML untuk memprediksi sifat makroskopik bahan, konsentrasi analit majemuk, serta parameter kualitas dari data instrumen atau deskriptor molekul.</p>
<p><strong>Catatan:</strong> Tekankan pembandingan wajib terhadap PLS linear dan penyesuaian ketidakpastian metode referensi.</p>
<details>
<summary><h3>A. Kalibrasi Multivariat Konsentrasi dalam Matriks Kompleks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi kadar banyak komponen secara serentak ketika pita serapan saling tumpang tindih kuat.</p>
<h4>Poin bahasan</h4><p>Perbandingan PLS, SVR, dan Random Forest pada sistem multi-analit; penyusunan rentang kalibrasi representatif; pengaruh kesalahan metode referensi.</p>
<h4>Definisi &amp; notasi</h4><p>Galat total mencakup galat model prediksi dan ketidakpastian metode referensi: $\mathrm{RMSEP}_{\text{terukur}}^2 \approx \mathrm{RMSEP}_{\text{model}}^2 + \mathrm{SE}_{\text{ref}}^2$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi ketelitian metode referensi primer (HPLC/titrasi/gravimetri). 2. Bangun model PLS terlebih dahulu sebagai baseline. 3. Beralih ke SVR/MLP hanya bila residu menunjukkan nonlinieritas jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi serentak kadar protein, lemak, dan air susu bubuk dari satu pindaian NIR menghasilkan RMSEP 0,24%, 0,28%, dan 0,15%—setara dengan batas ketepatan metode acuan laboratorium. Latihan: Hitung batas bawah teoretis RMSEP jika $\mathrm{SE}_{\text{ref}} = 0{,}20\%$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kalibrasi prediktif multivariat; validasi metode ISO 17025 ada di Buku 28. Sumber: Brereton (2007); Wold, Sjöström & Eriksson (2001).</p>
<h4>Keterkaitan</h4><p>Menghubungkan regresi PLS (Buku 26) dengan SVR (Bab 9.D) dan metrik regresi (Bab 14.E).</p>
<h4>Kesalahan umum</h4><p>Berharap model ML mampu mencapai RMSEP jauh lebih kecil daripada ketidakpastian metode referensi yang dipakai melatih.</p>
</details>
<details>
<summary><h3>B. Prediksi Sifat Fisikokimia Bahan Bakar dan Polimer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi sifat makroskopik mahal/lambat diuji (angka oktan, viskositas, indeks leleh) langsung dari spektra cepat.</p>
<h4>Poin bahasan</h4><p>Hubungan tidak langsung antara spektra struktur molekul dan sifat fisikokimia; pentingnya cakupan variasi pemasok; pemodelan nonlinier SVR dan boosting.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan sifat $P = f(\text{spektra komposisi kimia})$ bersifat tidak langsung dan peka terhadap pergeseran distribusi aditif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan sampel dari berbagai kilang/pemasok untuk menghindari korelasi semu lokal. 2. Bandingkan PLS, Elastic Net, SVR-RBF, dan RF pada Group CV per sumber. 3. Tetapkan batas AD ketat sebelum pemakaian operasional.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi angka oktan riset (RON) bensin dari spektra NIR dengan SVR-RBF memangkas waktu uji dari 45 menit (mesin CFR) menjadi $< 1$ menit dengan RMSEP 0,38 unit RON. Latihan: Jelaskan mengapa aditif baru yang tidak ada di data latih merusak prediksi sifat makroskopik.</p>
<h4>Batas Cakupan</h4><p>Studi kasus kalibrasi sifat industri kimia. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berkaitan erat dengan pemantauan proses industri pada Bab 22.</p>
<h4>Kesalahan umum</h4><p>Menggunakan model sifat fisikokimia untuk formulasi aditif generasi baru di luar domain latih.</p>
</details>
<details>
<summary><h3>C. Prediksi Mutu Tanah, Lingkungan, dan Pertanian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola heterogenitas alami tinggi pada sampel lingkungan (tanah, air, daun) untuk pemetaan cepat skala luas.</p>
<h4>Poin bahasan</h4><p>Variabilitas tekstur dan kelembapan; pemisahan data spasial/geografis agar tidak terjadi spatial leakage; evaluasi RPD dan RPIQ.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathrm{RPIQ} = \mathrm{IQR}(y_{\text{uji}})/\mathrm{RMSEP}$ sebagai pengganti RPD untuk distribusi sifat miring (non-normal).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemisahan data berdasarkan lokasi geografis/lahan terpisah. 2. Evaluasi kombinasi prapemrosesan spektra tanah kering vs lembap. 3. Laporkan RPIQ di samping RMSEP.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi karbon organik tanah (SOC) memakai spektra NIR dengan validasi antar-lokasi memberikan RMSEP 0,42% dan RPIQ 3,1 yang memadai untuk pemetaan cepat kesuburan lahan. Latihan: Mengapa membagi sampel tanah dari petak yang sama secara acak melebih-lebihkan akurasi?</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi lingkungan dan agronomi analitik. Sumber: Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menerapkan validasi berkelompok spasial sesuai Bab 13.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan RPD standar pada distribusi logam berat tercemar yang sangat miring ke kanan.</p>
</details>
<details>
<summary><h3>D. Pengantar QSPR: Prediksi Sifat dari Deskriptor Molekul</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi kelarutan, titik didih, atau waktu retensi kromatografi menggunakan deskriptor struktur kimia.</p>
<h4>Poin bahasan</h4><p>Deskriptor fisikokimia dan topologis 1D/2D; penghilangan fitur bervariansi nol dan berkorelasi ekstrem; pemisahan scaffold split untuk senyawa baru.</p>
<h4>Definisi &amp; notasi</h4><p>Scaffold split mengelompokkan molekul berdasarkan kerangka cincin inti sehingga uji benar-benar mengukur generalisasi ke struktur baru.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan deskriptor konstan atau hampir konstan. 2. Lakukan pembagian data berbasis scaffold/klaster kimia. 3. Bandingkan Elastic Net, Random Forest, dan SVR.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi kelarutan air ($\log S$) dari 120 deskriptor 2D memakai Random Forest menghasilkan RMSEP 0,68 unit log pada split scaffold terpisah. Latihan: Jelaskan mengapa random split pada dataset molekul terlalu optimistis.</p>
<h4>Batas Cakupan</h4><p>Pengantar QSPR analitik; tidak membahas desain obat komputasional/docking mendalam. Sumber: Kuhn & Johnson (2013); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman domain keberlakuan Williams plot pada Bab 16.B.</p>
<h4>Kesalahan umum</h4><p>Menyertakan isomer atau analog sangat dekat dari molekul sama di data latih dan uji.</p>
</details>
<details>
<summary><h3>E. Kalibrasi Nonlinier Berbasis Model Hibrida dan Koreksi Residu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keandalan ekstrapolasi model linier dengan keluwesan koreksi nonlinier pada residu.</p>
<h4>Poin bahasan</h4><p>Pendekatan residual modeling ($\hat{y} = \hat{y}_{\text{PLS}} + f_{\text{ML}}(\mathbf{t}_{\text{PLS}})$); syarat penggunaan agar tidak menumpuk overfitting; verifikasi eksternal.</p>
<h4>Definisi &amp; notasi</h4><p>Model utama PLS menangkap tren global linear, sedangkan koreksi nonlinier kecil menangkap lengkungan halus sisa.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang model PLS tervalidasi lebih dahulu. 2. Periksa plot residu terhadap skor laten untuk bukti pola nonlinier sistematis. 3. Pasang model koreksi terregulasi ketat hanya jika tervalidasi menurunkan RMSEP.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kalibrasi kadar sukrosa sirup kental, penambahan koreksi SVR ringan terhadap residu PLS menurunkan galat nonlinier di rentang pekat dari 0,55% menjadi 0,32%. Latihan: Kapan model hibrida justru memperburuk performa dibanding PLS tunggal?</p>
<h4>Batas Cakupan</h4><p>Pengantar strategi hibrida praktis untuk kalibrasi nonlinier. Sumber: Hastie, Tibshirani & Friedman (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menutup bab prediksi sifat dan mengantar ke Autentikasi Produk (Bab 19).</p>
<h4>Kesalahan umum</h4><p>Melatih koreksi nonlinier pada residu acak murni sehingga hanya menghafal derau pengukuran.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi: Autentikasi Pangan, Farmasi, Herbal, dan Forensik</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas strategi pembuktian keaslian asal geografis, deteksi pemalsuan, serta identifikasi bahan baku farmasi/herbal dengan standar validasi yang tahan terhadap kritik regulatori.</p>
<p><strong>Catatan:</strong> Tekankan bahwa klaim autentikasi wajib memodelkan variasi musiman, pemasok, dan metode pencampuran bertingkat.</p>
<details>
<summary><h3>A. Autentikasi Pangan dan Deteksi Pemalsuan (Food Fraud)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang protokol deteksi pengenceran atau substitusi bahan pangan bernilai tinggi secara kuantitatif dan kualitatif.</p>
<h4>Poin bahasan</h4><p>Strategi one-class (DD-SIMCA) untuk pemalsu tak dikenal vs PLS-DA/PLS untuk estimasi kadar pencampuran diketahui; desain sampel campuran (5%, 10%, 20%, 50%).</p>
<h4>Definisi &amp; notasi</h4><p>Batas deteksi pemalsuan praktis (LOD$_{\text{fraud}}$) adalah kadar terendah adulteran yang dapat ditolak dengan sensitivitas dan spesifisitas $\ge 95\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan sampel asli representatif lintas daerah dan musim. 2. Rancang seri pencampuran bertingkat untuk menguji batas deteksi. 3. Laporkan performa penolakan terpisah untuk tiap jenis pemalsu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Autentikasi minyak zaitun extra virgin dengan NIR dan DD-SIMCA mampu menolak pencampuran minyak bunga matahari mulai kadar 5% dengan spesifisitas 96%. Latihan: Jelaskan bahaya menguji model hanya dengan campuran 50:50.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metodologi autentikasi kemometrika; aspek hukum pangan dibahas di luar buku. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menerapkan pemodelan kelas satu arah Bab 8 dan evaluasi Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menguji model dengan pemalsu dari merek tunggal lalu mengklaim perlindungan universal terhadap semua jenis pemalsuan.</p>
</details>
<details>
<summary><h3>B. Verifikasi Asal Geografis dan Ketertelusuran Komoditas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan komoditas unggulan (kopi, teh, madu, rempah) berdasarkan sidik jari spektral atau komposisi unsur.</p>
<h4>Poin bahasan</h4><p>Pengaruh iklim, tanah, dan pascapanen; kewajiban validasi lintas musim panen (temporal split); pencegahan overfitting pada fitur lot tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Uji transfer lintas musim: latih pada musim panen tahun ke-1 dan uji pada musim panen tahun ke-2 untuk menilai daya tahan geografi sejati.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan lokasi GPS, ketinggian, varietas, dan tanggal panen. 2. Gunakan pemisahan per kebun/koperasi saat validasi silang. 3. Evaluasi penurunan akurasi pada sampel musim panen baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klasifikasi asal kopi Arabika menunjukkan akurasi 97% pada split acak satu musim, namun turun menjadi 86% saat diuji pada panen tahun berikutnya—angka kedua yang realistis. Latihan: Usulkan desain sampling dua musim untuk verifikasi asal madu hutan.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada ketahanan geografis/temporal model kemometrika. Sumber: Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Group CV dan temporal split dari Bab 13.C.</p>
<h4>Kesalahan umum</h4><p>Mengklaim model mampu mengenali daerah geografis padahal semua sampel kelas A berasal dari satu panen dan kelas B dari panen lain.</p>
</details>
<details>
<summary><h3>C. Identifikasi Bahan Baku Farmasi dan Deteksi Obat Palsu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani skrining cepat bahan baku masuk (raw material ID) dan obat jadi memakai spektroskopi portabel FTIR/Raman/NIR.</p>
<h4>Poin bahasan</h4><p>Skrining non-destruktif menembus kemasan blister; perbandingan pencocokan korelasi (HQI) vs model terawasi; manajemen risiko salah lolos (false negative).</p>
<h4>Definisi &amp; notasi</h4><p>Hit Quality Index (HQI) mengukur kemiripan korelasi atau sudut kosinus antara spektrum uji dan pustaka standar terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan spektrum acuan mewakili beragam pemasok dan bentuk polimorfisme. 2. Terapkan ambang penolakan ketat sesuai risiko mutu GMP. 3. Konfirmasi setiap hasil gagal dengan metode kompendial (HPLC).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Raman portabel menembus kemasan plastik bening berhasil memisahkan tablet antimalaria asli dan palsu dengan sensitivitas 99%. Latihan: Bandingkan risiko salah terima vs salah tolak pada verifikasi identitas bahan baku aktif.</p>
<h4>Batas Cakupan</h4><p>Berorientasi skrining cepat analitik; regulasi GMP penuh dirujuk ke panduan farmakope resmi. Sumber: Brereton (2007); Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 17.B/C dan protokol human-in-the-loop Bab 16.E.</p>
<h4>Kesalahan umum</h4><p>Melatih model obat asli hanya pada satu lot produksi tanpa memperhitungkan variasi kelembapan atau eksipien.</p>
</details>
<details>
<summary><h3>D. Sidik Jari Kimia Ekstrak Herbal dan Produk Alam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatasi variasi biologis alami tinggi pada tumbuhan obat menggunakan kombinasi kromatografi dan spektroskopi.</p>
<h4>Poin bahasan</h4><p>Penjajaran kromatogram HPLC/GC sebelum pemodelan; pemilihan fitur marker kimiawi aktif; deteksi substitusi spesies tanaman mirip.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan fingerprint combining menyatukan indeks kemiripan profil kromatografi dengan klasifikasi multivariat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Standarkan ekstraksi dan kondisi kromatografi secara ketat. 2. Lakukan penjajaran puncak (COW) dan normalisasi area. 3. Verifikasi marker pembeda memakai standar pembanding murni.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sidik jari HPLC-DAD yang dipadukan PLS-DA membedakan tiga spesies rimpang Zingiberaceae dengan sensitivitas 95% lintas lima lokasi tanam. Latihan: Mengapa ekstrak herbal membutuhkan jumlah sampel latih lebih besar dibanding obat sintetis?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengolahan profil kimia produk alam. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Menggabungkan penjajaran sinyal (Bab 2.E) dan interpretabilitas VIP (Bab 15.B).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan waktu retensi antar kolom kromatografi baru dan lama.</p>
</details>
<details>
<summary><h3>E. Ringkasan Praktik Baik Autentikasi dan Bukti Forensik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin model autentikasi memiliki keterlacakan audit dan ketahanan pembuktian saat dipertanyakan pihak ketiga.</p>
<h4>Poin bahasan</h4><p>Kewajiban dokumentasi asal sampel, rantai pengawasan (chain of custody), uji permutasi, set uji buta eksternal, dan laporan batas ketidakpastian.</p>
<h4>Definisi &amp; notasi</h4><p>Validasi blind test: penguji tidak mengetahui label sampel hingga seluruh prediksi dan indikator AD dikunci.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan tim pembuat model dari penyedia set uji buta. 2. Kunci kode, parameter, dan ambang AD sebelum prediksi buta. 3. Laporkan matriks konfusi beserta rasio sampel ditolak AD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji profisiensi autentikasi melibatkan 30 sampel buta berhasil diselesaikan dengan 29 benar dan 1 ditandai luar-domain (ternyata campuran tak dikenal). Latihan: Susun daftar periksa 5 syarat kelayakan bukti forensik berbasis kemometrika.</p>
<h4>Batas Cakupan</h4><p>Menutup studi kasus autentikasi dengan standar pembuktian ketat. Sumber: Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan kesiapan audit Bab 23.</p>
<h4>Kesalahan umum</h4><p>Menghitung performa autentikasi pada sampel uji yang sudah pernah dilihat saat penyetelan parameter.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Transfer Kalibrasi dan Penanganan Drift Antar-Instrumen</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas metode menjaga agar model mahal yang dibangun pada satu instrumen induk (master) tetap akurat saat dipindahkan ke instrumen cabang (slave) atau setelah perawatan besar.</p>
<p><strong>Catatan:</strong> Tekankan bahwa transfer kalibrasi jauh lebih hemat biaya daripada membangun ulang ratusan sampel kalibrasi di setiap alat baru.</p>
<details>
<summary><h3>A. Sumber Perbedaan Antar-Instrumen dan Drift Temporal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi pergeseran sumbu panjang gelombang, perbedaan resolusi, variasi lampu sumber, dan suhu ruang sebagai pemicu kerusakan model.</p>
<h4>Poin bahasan</h4><p>Pergeseran aditif (offset), multiplikatif (slope), pergeseran posisi piksel/panjang gelombang, dan pelebaran pita instrumen.</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan antara spektrum induk dan cabang: $\mathbf{X}_{\text{slave}} \approx \mathbf{X}_{\text{master}} \mathbf{F} + \mathbf{e}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan spektrum sampel standar transfer yang sama pada instrumen master dan slave. 2. Plotkan selisih intensitas terhadap panjang gelombang. 3. Tentukan apakah perbedaannya hanya offset sederhana atau bergantung pita.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian lampu tungsten pada spektrometer NIR menggeser garis dasar sebesar $+0{,}04$ AU dan menyebabkan bias prediksi protein sebesar $+1{,}1\%$. Latihan: Bedakan gangguan offset global vs pergeseran sumbu panjang gelombang.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnostik praktis transfer spektra. Sumber: Brereton (2007); Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Mendasari pemilihan teknik transfer Bab 20.B–20.D.</p>
<h4>Kesalahan umum</h4><p>Langsung menyalahkan model ketika sebenarnya sumbu panjang gelombang instrumen belum terkalibrasi ulang.</p>
</details>
<details>
<summary><h3>B. Bias/Slope Correction dan Direct Standardization (DS/PDS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan keluaran prediksi atau memetakan langsung spektrum slave ke ruang master memakai subset sampel transfer kecil.</p>
<h4>Poin bahasan</h4><p>Koreksi bias dan slope (SBC) pada prediksi $\hat{y}$; Direct Standardization (DS) global; Piecewise Direct Standardization (PDS) lokal per jendela kanal.</p>
<h4>Definisi &amp; notasi</h4><p>PDS memodelkan tiap kanal master $j$ dari jendela sempit kanal slave $[j-w, j+w]$ memakai regresi PLS lokal: $x_{m,j} \approx \mathbf{x}_{s,[j-w:j+w]} \mathbf{f}_j$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih 10–30 sampel transfer representatif menggunakan Kennard-Stone. 2. Ukur sampel yang sama di master dan slave secara berdekatan waktu. 3. Terapkan SBC bila masalah hanya bias linier, atau PDS bila bentuk pita berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transfer kalibrasi NIR kelembapan tablet memakai PDS (jendela 5 kanal, 20 sampel transfer) menurunkan RMSEP di instrumen kedua dari 0,94% menjadi 0,21%. Latihan: Jelaskan keunggulan PDS dibanding DS ketika jumlah sampel transfer sedikit.</p>
<h4>Batas Cakupan</h4><p>Membahas standar industri transfer kalibrasi spektral. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berkaitan erat dengan pemantauan drift Bab 16.D dan implementasi pabrik Bab 22.</p>
<h4>Kesalahan umum</h4><p>Memakai hanya 3 sampel transfer berdekatan untuk melatih matriks transformasi DS penuh.</p>
</details>
<details>
<summary><h3>C. Orthogonal Signal Correction (OSC) dan EPO</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghapus variasi pengganggu spesifik (seperti suhu sampel atau kelembapan) yang ortogonal terhadap respons target.</p>
<h4>Poin bahasan</h4><p>Prinsip External Parameter Orthogonalization (EPO) untuk memproyeksikan spektra tegak lurus terhadap ruang gangguan terukur.</p>
<h4>Definisi &amp; notasi</h4><p>$\mathbf{X}_{\text{EPO}} = \mathbf{X}(\mathbf{I} - \mathbf{P}_d \mathbf{P}_d^\top)$ dengan $\mathbf{P}_d$ basis komponen gangguan dari spektra sampel sama pada suhu/instrumen berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur subset sampel sama pada berbagai kondisi gangguan (misalnya suhu 15, 25, 35 °C). 2. Bentuk matriks selisih $\mathbf{D}$ dan ekstrak komponen utama $\mathbf{P}_d$. 3. Proyeksikan seluruh spektra latih dan uji memakai operator EPO sebelum pelatihan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penerapan EPO (2 komponen gangguan) pada spektra NIR tanah di lapangan menghilangkan efek variasi kelembapan sehingga RMSEP turun 35%. Latihan: Mengapa komponen EPO tidak boleh diambil terlalu banyak?</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis EPO/OSC untuk penghilangan gangguan lingkungan. Sumber: Rinnan, van den Berg & Engelsen (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik prapemrosesan spektra di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menghitung operator penghapusan gangguan memakai label target uji sehingga terjadi kebocoran informasi.</p>
</details>
<details>
<summary><h3>D. Model Updating dan Recalibration Ringan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperbarui model secara terkontrol ketika variasi bahan baku baru muncul di lapangan tanpa kehilangan performa lama.</p>
<h4>Poin bahasan</h4><p>Penambahan sampel baru berbobot (data augmentation/spiking); global modeling lintas instrumen; pembandingan biaya transfer vs kalibrasi ulang.</p>
<h4>Definisi &amp; notasi</h4><p>Model global memadukan spektra dari beberapa instrumen langsung dalam pelatihan agar mempelajari variasi antar-alat secara alami.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konfirmasi terlebih dahulu nilai referensi sampel baru dengan metode acuan terakreditasi. 2. Uji apakah penambahan sampel baru memperbaiki RMSEP batch terkini sekaligus menjaga performa arsip lama. 3. Simpan nomor versi model baru secara ketat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan 25 sampel terverifikasi dari pemasok bahan baku baru dengan bobot seimbang memulihkan akurasi model pabrik tanpa merusak akurasi pemasok lama. Latihan: Sebutkan bahaya memasukkan sampel rutin tanpa verifikasi nilai referensi.</p>
<h4>Batas Cakupan</h4><p>Tata kelola pemeliharaan siklus hidup model analitik. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke kontrol versi dan audit di Bab 23.</p>
<h4>Kesalahan umum</h4><p>Melakukan pembaruan model otomatis memakai prediksi model itu sendiri (feedback loop berbahaya).</p>
</details>
<details>
<summary><h3>E. Validasi Keberhasilan Transfer Kalibrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan secara objektif bahwa kinerja model pada instrumen cabang telah setara dengan instrumen induk.</p>
<h4>Poin bahasan</h4><p>Uji bias rata-rata (paired $t$-test), pembandingan RMSEP slave vs master terhadap batas toleransi teknis, serta pengecekan kestabilan skor AD.</p>
<h4>Definisi &amp; notasi</h4><p>Transfer dinyatakan berhasil bila $|\mathrm{Bias}|$ tidak bermakna secara praktis dan $\mathrm{RMSEP}_{\text{slave}} \le 1{,}2 \times \mathrm{RMSEP}_{\text{master}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sisihkan minimal 15–20 sampel validasi transfer yang tidak dipakai menghitung PDS/SBC. 2. Bandingkan bias, SEP, dan RMSEP antara kedua alat. 3. Dokumentasikan sertifikat transfer dalam arsip mutu laboratorium.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah PDS divalidasi pada 20 sampel independen, instrumen cabang menunjukkan RMSEP 0,23% vs master 0,20% dengan bias $+0{,}01\%$ sehingga disetujui beroperasi. Latihan: Buat kriteria penerimaan kuantitatif untuk transfer dua spektrometer FTIR.</p>
<h4>Batas Cakupan</h4><p>Protokol penutup transfer kalibrasi sebelum masuk ke konteks riset dan industri. Sumber: Brereton (2007); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan operasi multi-situs Bab 22.</p>
<h4>Kesalahan umum</h4><p>Menguji keberhasilan PDS menggunakan sampel transfer yang sama dengan sampel yang dipakai membentuk matriks transfer.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Aplikasi dalam Riset Ilmiah dan Metabolomik</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengulas tantangan khusus analisis data berdimensi sangat tinggi ($p \gg n$) dalam riset akademik seperti metabolomik LC-MS/NMR, penemuan biomarker, dan pelaporan yang dapat direproduksi.</p>
<p><strong>Catatan:</strong> Tekankan disiplin statistik terhadap koreksi pengujian berganda dan larangan p-hacking.</p>
<details>
<summary><h3>A. Karakteristik Data Omics Kimia (LC-MS dan $^1$H-NMR)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani matriks data ribuan fitur puncak dengan ukuran sampel biologis yang relatif kecil dan efek batch kuat.</p>
<h4>Poin bahasan</h4><p>Struktur tabel fitur hasil *peak picking*; transformasi log/Pareto scaling; koreksi efek batch memakai sampel pooled QC (Quality Control).</p>
<h4>Definisi &amp; notasi</h4><p>Koefisien variasi pada sampel pooled QC ($\%\mathrm{RSD}_{\text{QC}}$) digunakan untuk menyaring fitur tidak stabil (umumnya buang jika $> 20$–$30\%$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sisipkan sampel pooled QC setiap 8–10 injeksi. 2. Saring fitur dengan persentase hilang tinggi atau $\mathrm{RSD}_{\text{QC}} > 30\%$. 3. Terapkan koreksi drift sinyal dan transformasi log + Pareto scaling.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada studi metabolomik LC-MS 60 sampel (3.200 fitur), penyaringan $\mathrm{RSD}_{\text{QC}}$ menyisakan 1.450 fitur bersih dan menghilangkan pola pemisahan semu akibat urutan injeksi. Latihan: Jelaskan fungsi pengacakan urutan injeksi sampel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prapemrosesan analitik data metabolomik; tidak membahas jalur biokimia molekuler. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan penskalaan Bab 2.D dan deteksi pencilan Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menjalankan analisis berurutan per kelas sehingga drift instrumen tersamar menjadi perbedaan biologis.</p>
</details>
<details>
<summary><h3>B. Penemuan Biomarker dan Koreksi Pengujian Berganda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeleksi kandidat penanda kimia secara bertanggung jawab dengan mengendalikan laju temuan palsu.</p>
<h4>Poin bahasan</h4><p>Gabungan analisis multivariat (OPLS-DA VIP/S-plot) dan uji univariat; koreksi Benjamini-Hochberg (FDR) dan Bonferroni; volcano plot.</p>
<h4>Definisi &amp; notasi</h4><p>Adjusted $p$-value ($q$-value) mengendalikan proporsi temuan palsu yang diharapkan di antara semua fitur yang dinyatakan signifikan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung ukuran efek (fold change) dan nilai $p$ per fitur. 2. Terapkan koreksi FDR Benjamini-Hochberg. 3. Prioritaskan kandidat yang lolos sekaligus FDR $< 0{,}05$, fold change bermakna, dan VIP $> 1$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 1.500 fitur LC-MS, 110 fitur tampak memiliki $p < 0{,}05$ mentah, namun setelah koreksi FDR hanya 23 fitur yang bertahan sebagai kandidat biomarker kuat. Latihan: Mengapa koreksi Bonferroni sering terlalu ketat untuk metabolomik eksploratif?</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyaringan statistik biomarker analitik. Sumber: Hastie, Tibshirani & Friedman (2009); Varmuza & Filzmoser (2009).</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan kestabilan fitur bootstrap pada Bab 15.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan daftar biomarker hanya berdasarkan nilai $p$ mentah tanpa koreksi pengujian berganda.</p>
</details>
<details>
<summary><h3>C. Validasi Silang dan Bias Publikasi pada Sampel Kecil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah hasil riset yang tampak luar biasa di makalah tetapi gagal direplikasi oleh laboratorium lain.</p>
<h4>Poin bahasan</h4><p>Mengapa dataset $n < 50$ rawan menghasilkan AUC/Q$^2$ terlalu optimistis; kewajiban uji permutasi dan validasi kohort independen; pelaporan jujur hasil negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Lebar selang kepercayaan akurasi meningkat tajam saat $n$ kecil (sekitar $\pm 10$–$15\%$ pada $n = 40$).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan validasi silang berulang dan bersarang tanpa pengecualian. 2. Hitung selang kepercayaan metrik dengan bootstrap. 3. Cantumkan keterbatasan ukuran sampel secara transparan pada pembahasan riset.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset $n = 36$, satu perubahan kecil pada satu sampel uji menggeser akurasi sebesar $1/12 \approx 8{,}3\%$, menuntut pelaporan jumlah absolut ($10/12$) bukan hanya persentase. Latihan: Hitung selisih akurasi akibat 2 kesalahan pada set uji $n=16$ vs $n=160$.</p>
<h4>Batas Cakupan</h4><p>Disiplin metodologi penelitian kemometrika. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menerapkan seluruh standar validasi Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mempublikasikan akurasi 98,5% pada set uji kecil tanpa melaporkan rentang ketidakpastian atau kohort eksternal.</p>
</details>
<details>
<summary><h3>D. Reproduksibilitas Komputasi dan Berbagi Data Riset</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun paket kode, metadata instrumen, dan data mentah yang dapat diverifikasi ulang oleh penelaah dan peneliti lain.</p>
<h4>Poin bahasan</h4><p>Penggunaan format data terbuka, penguncian versi pustaka perangkat lunak, seed acak tetap, serta dokumentasi parameter prapemrosesan lengkap.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip FAIR (Findable, Accessible, Interoperable, Reusable) untuk arsip spektra dan skrip analitik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan data mentah terpisah dari data hasil olahan. 2. Sediakan skrip/notebook berurutan dari prapemrosesan hingga gambar akhir. 3. Catat semua parameter seperti lebar jendela Savitzky-Golay dan nilai $C, \gamma$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Repositori riset menyertakan berkas CSV spektra anonim, skrip pemodelan, dan berkas lingkungan dependensi sehingga seluruh tabel artikel dapat dibuat ulang persis sama. Latihan: Susun daftar periksa 6 butir untuk paket reproduksibilitas manuskrip.</p>
<h4>Batas Cakupan</h4><p>Praktik terbaik reproduksibilitas riset analitik. Sumber: Wilkinson dkk. (2016); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Mendukung tata kelola implementasi industri di Bab 23.</p>
<h4>Kesalahan umum</h4><p>Hanya menyatakan `dianalisis dengan machine learning` tanpa mencatat metode prapemrosesan dan skema pembagian data.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Ringkas: Eksperimen Kimia Berbasis Desain Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan pemodelan prediktif dengan perencanaan eksperimen iteratif untuk mempercepat penemuan kondisi reaksi atau formulasi.</p>
<h4>Poin bahasan</h4><p>Siklus iteratif eksperimen-model-seleksi kandidat; sekilas active learning untuk meminimalkan jumlah uji laboratorium mahal.</p>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan eksplorasi (mengurangi ketidakpastian di ruang baru) dan eksploitasi (menuju sifat target terbaik).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan eksperimen awal terancang merata. 2. Bangun model prediktif beserta estimasi ketidakpastiannya. 3. Pilih 3–5 eksperimen berikutnya berdasarkan nilai prediksi dan ketidakpastian tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Optimalisasi ekstraksi senyawa bioaktif dari bahan alam menggunakan siklus model iteratif menemukan rendemen optimal dalam 18 percobaan dibandingkan 45 percobaan grid penuh. Latihan: Bedakan tujuan eksplorasi dan eksploitasi saat memilih titik eksperimen baru.</p>
<h4>Batas Cakupan</h4><p>Tinjauan pengantar riset iteratif; tidak membahas optimasi Bayesian lanjut penuh. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menjembatani riset akademik (Bab 21) ke otomasi proses industri (Bab 22).</p>
<h4>Kesalahan umum</h4><p>Hanya memilih titik prediksi tertinggi di sekitar data lama sehingga melewatkan optimum global.</p>
</details>
</details>

<details>
<summary><h2>Bab 22: Aplikasi Industri: Process Analytical Technology (PAT) dan QC</h2></summary>
<p><em>Konteks bab:</em> Bab ini menguraikan penerapan model kemometrika dan ML secara waktu nyata pada jalur produksi kimia, farmasi, dan pangan untuk kontrol mutu berkelanjutan.</p>
<p><strong>Catatan:</strong> Fokus pada ketahanan operasional 24/7, kecepatan inferensi, dan keamanan pengendalian proses.</p>
<details>
<summary><h3>A. Arsitektur Pengukuran: At-Line, On-Line, dan In-Line</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami konsekuensi pemrosesan data dan ketahanan lingkungan berdasarkan posisi sensor analitik di pabrik.</p>
<h4>Poin bahasan</h4><p>Perbedaan at-line (sampling manual di dekat jalur), on-line (aliran cabang otomatis), dan in-line (probe serat optik langsung di reaktor/pipa); variasi gelembung, suhu, dan laju alir.</p>
<h4>Definisi &amp; notasi</h4><p>Latensi inferensi total mencakup waktu akuisisi spektrum, prapemrosesan, proyeksi model, dan evaluasi batas AD.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah kondisi proses (tekanan, getaran, suhu) mengganggu sinyal optik. 2. Tetapkan batas waktu inferensi maksimum sesuai dinamika reaksi. 3. Uji kestabilan model terhadap pergerakan aliran fluida nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Probe NIR in-line di dalam pengering unggun fluida memantau kadar air granulasi setiap 10 detik untuk menentukan titik akhir pengeringan otomatis. Latihan: Bandingkan kelebihan dan tantangan in-line vs at-line pada industri minuman.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konteks data dan pemodelan PAT; tidak membahas rekayasa kontrol PID mekanis. Sumber: Brereton (2007); Rinnan, van den Berg & Engelsen (2009).</p>
<h4>Keterkaitan</h4><p>Menerapkan koreksi sinyal dan transfer kalibrasi dari Bab 2 dan Bab 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap model yang bekerja sempurna pada sampel diam di laboratorium akan langsung akurat di pipa mengalir panas.</p>
</details>
<details>
<summary><h3>B. Pemantauan Proses Multivariat (MSPC) Berbasis $T^2$ dan $Q$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi gangguan proses lebih dini dibanding memantau satu per satu sensor suhu atau tekanan.</p>
<h4>Poin bahasan</h4><p>Pembangunan model PCA dari batch emas (normal operating conditions); grafik kendali multivariat $T^2$ dan $Q$; plot kontribusi untuk diagnosis akar masalah.</p>
<h4>Definisi &amp; notasi</h4><p>Alarm proses dipicu bila $T^2$ atau $Q$ melampaui batas kontrol 99% selama beberapa titik ukur berturut-turut.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan minimal 15–30 batch normal yang terbukti lulus mutu. 2. Bangun model PCA referensi dan tetapkan batas kontrol 95% (peringatan) serta 99% (tindakan). 3. Saat alarm muncul, buka plot kontribusi variabel untuk membimbing operator.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada reaktor polimerisasi, grafik $Q$ naik tajam 25 menit sebelum viskositas akhir meleset akibat masuknya sedikit uap air dari saluran nitrogen. Latihan: Bedakan makna proses ketika $T^2$ naik dengan $Q$ normal vs $Q$ melonjak tajam.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada MSPC operasional berbasis PCA/PLS. Sumber: Varmuza & Filzmoser (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menerapkan diagnostik $T^2$ dan $Q$ dari Bab 3 secara waktu nyata.</p>
<h4>Kesalahan umum</h4><p>Memakai satu titik alarm tunggal tanpa aturan persistensi sehingga memicu terlalu banyak alarm palsu.</p>
</details>
<details>
<summary><h3>C. Soft Sensor untuk Estimasi Variabel Proses Sulit Diukur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi sifat kualitas waktu nyata dari gabungan data sensor murah (suhu, pH, aliran, konduktivitas, spektra).</p>
<h4>Poin bahasan</h4><p>Konsep soft sensor berbasis PLS/SVR/Boosting; masalah jeda waktu (time lag) antara pengukuran proses dan hasil uji lab; pengawasan keandalan sensor input.</p>
<h4>Definisi &amp; notasi</h4><p>Penyelarasan temporal $\mathbf{x}(t - \tau)$ dengan hasil analisis laboratorium $y(t)$ menggunakan lag waktu tinggal reaktor $\tau$.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selaraskan stempel waktu antara data sensor dan hasil uji lab referensi. 2. Tangani sensor rusak atau sinyal beku (stuck signal) sebelum inferensi. 3. Validasi secara prospektif di jalur produksi dalam mode bayangan (shadow mode).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Soft sensor kadar padatan terlarut evaporator menggunakan suhu, tekanan vakum, dan spektra refraksi memangkas frekuensi uji lab manual dari setiap jam menjadi 1 kali per shift. Latihan: Mengapa mode bayangan wajib sebelum menutup loop kendali otomatis?</p>
<h4>Batas Cakupan</h4><p>Pengantar soft sensor kimia analitik dan industri proses. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menghubungkan regresi Bab 18 dan monitoring drift Bab 16.D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan jeda waktu transportasi pipa sehingga fitur dan target uji tidak benar-benar berasal dari batch sama.</p>
</details>
<details>
<summary><h3>D. Kontrol Mutu Cepat (Release Testing) dan Penghematan Biaya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi dampak bisnis dan operasional saat mengganti atau menyaring uji basah lambat dengan model cepat.</p>
<h4>Poin bahasan</h4><p>Strategi skrining bertingkat (tier-1 cepat, tier-2 referensi bila gagal/ragu); metrik waktu tunggu siklus, pengurangan limbah pelarut, dan ROI laboratorium.</p>
<h4>Definisi &amp; notasi</h4><p>Penghematan waktu bersih = selisih waktu uji referensi terhadap waktu uji cepat dikurangi porsi sampel yang tetap wajib dikonfirmasi ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan pengujian paralel antara metode cepat dan metode resmi selama masa transisi. 2. Hitung laju kesesuaian keputusan lulus/gagal. 3. Terapkan pelepasan cepat secara bertahap dimulai dari produk berisiko rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Skrining kadar lemak dan protein pakan ternak memakai NIR mengalihkan 90% sampel rutin dari ekstraksi pelarut 4 jam menjadi pemindaian 45 detik. Latihan: Hitung penghematan waktu untuk 50 sampel/hari jika 15% sampel tetap perlu uji konfirmasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi operasional dan efisiensi mutu. Sumber: Brereton (2007); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan penyusunan proposal implementasi pada Bab 23.</p>
<h4>Kesalahan umum</h4><p>Menghentikan langsung uji metode referensi lama tanpa masa validasi paralel yang memadai.</p>
</details>
<details>
<summary><h3>E. Penanganan Gangguan Instrumen dan Degradasi Sensor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun ketahanan sistem saat terjadi noise mendadak, fouling jendela optik, atau kegagalan satu kanal sensor.</p>
<h4>Poin bahasan</h4><p>Deteksi dini jendela kotor (penurunan intensitas dasar); uji cek standar harian (check sample/reference tile); protokol kalibrasi ulang dan failover ke metode manual.</p>
<h4>Definisi &amp; notasi</h4><p>Sampel cek standar internal wajib melewati uji bias prediksi dan uji $Q$-residual setiap awal shift.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Wajibkan pengukuran standar acuan tetap setiap awal shift. 2. Hentikan inferensi otomatis bila standar acuan gagal batas kendali. 3. Catat jadwal pembersihan probe dan korelasikan dengan lonjakan $Q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penumpukan film tipis protein pada jendela probe ATR terdeteksi lewat kenaikan garis dasar air dan galat $Q$ sebelum memengaruhi hasil batch produksi. Latihan: Susun daftar periksa harian 4 langkah bagi operator sensor in-line.</p>
<h4>Batas Cakupan</h4><p>Menekankan keselamatan operasional sensor analitik. Sumber: Rinnan, van den Berg & Engelsen (2009); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus industri dan mengantar ke Tata Kelola & Implementasi (Bab 23).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan verifikasi check sample harian karena merasa model digital tidak pernah menyimpang.</p>
</details>
</details>

<details>
<summary><h2>Bab 23: Tata Kelola Model, Dokumentasi, dan Penerapan Berkelanjutan</h2></summary>
<p><em>Konteks bab:</em> Bab penutup merangkum praktik terbaik mengubah eksperimen notebook menjadi sistem analitik yang terdokumentasi, aman diaudit, mudah dipelihara, dan bertanggung jawab di laboratorium modern.</p>
<p><strong>Catatan:</strong> Jadikan bab ini peta jalan praktis bagi pembaca dari riset menuju operasi nyata tanpa masuk ke rekayasa infrastruktur cloud kompleks.</p>
<details>
<summary><h3>A. Pengemasan Pipeline Model dan Pengujian Integrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan prapemrosesan, seleksi fitur, model, ambang keputusan, dan kalkulator AD ke dalam satu artefak terpadu yang konsisten.</p>
<h4>Poin bahasan</h4><p>Serialisasi pipeline (bukan hanya bobot model akhir); pengujian konsistensi angka antara lingkungan riset dan lingkungan operasi; validasi kasus batas (NaN, nilai negatif, spektrum datar).</p>
<h4>Definisi &amp; notasi</h4><p>Uji kesetaraan numerik: $|\hat{y}_{\text{produksi}} - \hat{y}_{\text{riset}}| < 10^{-6}$ pada himpunan spektra uji standar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bungkus seluruh langkah transformasi dan estimator dalam satu pipeline teruji. 2. Buat uji unit otomatis untuk data rusak, nilai hilang, dan sampel di luar domain. 3. Pastikan versi pustaka terkunci dan terdokumentasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan pengkodean ulang formula SNV saat migrasi ke perangkat pabrik memicu galat 4%; uji kesetaraan numerik otomatis mencegah rilis tersebut sebelum dipakai. Latihan: Sebutkan 4 kasus input berbahaya yang harus diuji pada pipeline prediksi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keandalan pengemasan model laboratorium; bukan arsitektur DevOps/Kubernetes. Sumber: Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menyempurnakan anatomi pipeline Bab 1.C untuk penggunaan produksi.</p>
<h4>Kesalahan umum</h4><p>Memisahkan kode prapemrosesan secara manual dari objek model sehingga rentan tidak sinkron.</p>
</details>
<details>
<summary><h3>B. Model Card dan Dokumentasi Validasi Laboratorium</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan ringkasan transparan tentang tujuan, batasan, performa, dan kondisi sah pemakaian setiap model analitik.</p>
<h4>Poin bahasan</h4><p>Isi standar Model Card analitik: tujuan dan cakupan matriks, sumber dataset, prapemrosesan, skema validasi, metrik eksternal, batas AD, risiko kegagalan, serta kontak pemilik model.</p>
<h4>Definisi &amp; notasi</h4><p>Dokumen satu hingga dua halaman yang mudah dibaca baik oleh analis laboratorium, manajer mutu, maupun auditor eksternal.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat templat Model Card terstandar untuk semua model aktif. 2. Lampirkan grafik prediksi vs aktual, residu, dan daftar pita spektral penting. 3. Perbarui dokumen setiap kali versi model dinaikkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Auditor mutu dengan cepat memeriksa Model Card untuk memastikan model prediksi kadar air hanya digunakan pada Rentang 2–12% dan bukan untuk produk baru di luar spesifikasi. Latihan: Susun kerangka Model Card 8 butir untuk model autentikasi madu.</p>
<h4>Batas Cakupan</h4><p>Standar dokumentasi praktis model analitik. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Melengkapi dokumentasi reproduksibilitas Bab 21.D.</p>
<h4>Kesalahan umum</h4><p>Menyebarkan model ke teknisi lapangan tanpa dokumentasi batasan matriks dan rentang validasinya.</p>
</details>
<details>
<summary><h3>C. Siklus Pemantauan, Pemicu Pelatihan Ulang, dan Manajemen Versi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga performa model tetap tajam sepanjang waktu lewat jadwal tinjauan berkala dan pembaruan terkendali.</p>
<h4>Poin bahasan</h4><p>Penomoran versi semantik (dataset, kode, model); pemantauan laju alarm AD dan uji banding referensi berkala; kriteria jelas kapan model wajib dikalibrasi ulang atau dipensiunkan.</p>
<h4>Definisi &amp; notasi</h4><p>Jadwal validasi ulang berbasis risiko: misalnya verifikasi sampel referensi setiap kuartal atau segera saat pemasok/instrumen berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang kinerja minimum dan frekuensi cek referensi. 2. Arsipkan model lama beserta seluruh dataset latihnya untuk keperluan jejak audit. 3. Lakukan uji regresi terhadap arsip sampel sebelum mengganti model aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah tinjauan enam bulanan mengungkap kenaikan RMSEP dari 0,25% menjadi 0,41% akibat varietas baru, model v2.0 dilatih ulang dan diuji berdampingan selama 2 minggu. Latihan: Buat matriks keputusan antara koreksi bias, transfer PDS, dan pelatihan ulang penuh.</p>
<h4>Batas Cakupan</h4><p>Tata kelola siklus hidup model kimia analitik. Sumber: Kuhn & Johnson (2013); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Menghubungkan pemantauan drift Bab 16.D dan pembaruan Bab 20.D.</p>
<h4>Kesalahan umum</h4><p>Menimpa berkas model lama tanpa arsip sehingga hasil prediksi historis tidak dapat ditelusuri ulang.</p>
</details>
<details>
<summary><h3>D. Kesiapan Audit, Pelaporan Mutu, dan Kesadaran Regulasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan pemodelan ML analitik dengan prinsip akuntabilitas mutu laboratorium dan keselamatan data.</p>
<h4>Poin bahasan</h4><p>Jejak audit input-versi model-hasil prediksi; pemisahan tugas pembuat model dan pemberi persetujuan; kewajiban verifikasi independen untuk metode berisiko tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip ALCOA+ (Attributable, Legible, Contemporaneous, Original, Accurate) diterapkan pada rekaman spektra dan log prediksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat identitas operator, waktu ukur, versi model, nilai prediksi, serta status AD secara otomatis. 2. Batasi hak akses pengubahan ambang keputusan dan bobot model. 3. Libatkan tim QA sejak tahap desain validasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat terjadi selisih hasil pada satu lot ekspor, log audit membuktikan sampel tersebut memang berstatus `luar domain` dan langsung dialihkan ke metode acuan. Latihan: Sebutkan 3 catatan minimum yang harus tersimpan per prediksi rutin.</p>
<h4>Batas Cakupan</h4><p>Pengantar keselarasan mutu dan audit umum; rincian ISO/IEC 17025 ada di Buku 28. Sumber: World Health Organization (2021); Brereton (2007).</p>
<h4>Keterkaitan</h4><p>Selaras dengan prinsip pelaporan jujur pada Buku 28.</p>
<h4>Kesalahan umum</h4><p>Mengizinkan analis lapangan mengubah ambang klasifikasi langsung tanpa pencatatan dan persetujuan mutu.</p>
</details>
<details>
<summary><h3>E. Peta Jalan Pembelajaran dan Proyek Akhir Terpadu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum lintasan pengembangan kompetensi pembaca dan memberikan cetak biru proyek akhir dari data mentah hingga laporan produksi.</p>
<h4>Poin bahasan</h4><p>Integrasi seluruh tahapan buku: audit data, prapemrosesan, deteksi pencilan, baseline klasik vs ML nonlinier, Nested CV, permutasi, SHAP/VIP, AD, dan Model Card.</p>
<h4>Definisi &amp; notasi</h4><p>Rubrik kelulusan proyek akhir mencakup ketiadaan kebocoran data, keadilan perbandingan baseline, keterlacakan kimiawi, dan kejelasan batasan pemakaian.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih satu dataset spektra/kimia nyata terbuka atau internal. 2. Jalankan pipeline lengkap sesuai disiplin Bab 13 dan Bab 14. 3. Sajikan laporan teknis akhir lengkap dengan Model Card dan rekomendasi implementasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Proyek akhir mengolah 240 spektra NIR pangan dari tiga batch terpisah, membandingkan PLS, SVM, dan RF secara adil lewat Nested Group CV, dan menerbitkan panduan operasional QC. Latihan: Susun rencana kerja 4 minggu untuk mengeksekusi proyek akhir mandiri.</p>
<h4>Batas Cakupan</h4><p>Sintesis penutup seluruh isi Buku 29. Sumber: Brereton (2007); Varmuza & Filzmoser (2009); Kuhn & Johnson (2013).</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–23 dan menutup transisi ke buku berikutnya dalam rumpun Instrumentasi Analitik dan Kemometrika.</p>
<h4>Kesalahan umum</h4><p>Melompati tahap dokumentasi dan validasi eksternal saat mempresentasikan hasil proyek akhir.</p>
</details>
</details>
