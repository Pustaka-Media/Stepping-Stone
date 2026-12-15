<h1>Aproksimasi Numerik dalam Kalkulus</h1>

<p><strong>Catatan:</strong> Batas: metode numerik untuk akar, turunan, integral, dan PDB orde satu beserta analisis galat, pemilihan langkah, dan verifikasi hasil; metode Newton-Raphson dibahas sebagai satu di antara metode akar pada bab awal lalu pengembangannya menjadi milik Buku 08, deret sebagai aproksimasi fungsi menjadi milik Buku 32, dan implementasi komputer menjadi milik cabang Ilmu Komputer.</p>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyatukan cara memperoleh nilai hampiran ketika jawaban eksak tidak terjangkau. Rangkaiannya meliputi klasifikasi galat, tiga metode akar, iterasi titik tetap, perbandingan dan kegagalan metode akar, aturan trapesium dan jumlah Riemann, aturan Simpson, analisis galat integrasi, selisih terhingga untuk turunan, pemilihan lebar langkah, interpolasi polinomial, langkah Euler untuk PDB, kestabilan iterasi, propagasi galat, pertimbangan memilih metode analitik, dua bab latihan terpadu, kesalahan umum, peta metode, latihan aplikasi, studi kasus pemilihan langkah, serta verifikasi hasil terhadap penyelesaian eksak.</p>

<details>
<summary><h2>Bab 1: Pengantar Metode Numerik dan Klasifikasi Galat</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar dan tidak menuntut analisis galat formal yang ketat. Setiap jenis galat diperkenalkan lewat contoh hitung yang dapat diperiksa.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan metode numerik sebagai cara memperoleh nilai hampiran ketika jawaban eksak tidak terjangkau, lalu mengelompokkan galat yang menyertainya.</p>

  <details>
  <summary><h3>A. Mengapa metode numerik diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan situasi yang menuntut metode numerik dan situasi yang tidak memerlukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tanpa rumus tertutup</li>
    <li>Integral tanpa antiturunan elementer</li>
    <li>Perhitungan berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah disebut tidak memiliki solusi bentuk tertutup (closed-form solution) apabila penyelesaiannya tidak dapat dinyatakan dalam kombinasi terhingga operasi aljabar dan fungsi elementer. Metode numerik menghasilkan barisan hampiran p_0, p_1, ..., p_n yang konvergen ke nilai eksak p dengan galat terkendali |p - p_n| &lt;= epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ketersediaan antiturunan atau akar eksak secara analitik. 2. Jika tidak tersedia, pilih skema numerik (akar, kuadratur, atau PDB). 3. Tetapkan toleransi galat epsilon &gt; 0 dan batas iterasi N_maks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan transendental x - cos(x) = 0 tidak memiliki akar bentuk tertutup; dengan metode numerik diperoleh p ≈ 0.739085 (radian). Latihan: Selidiki apakah integral tentu I = integral dari 0 sampai 1 untuk exp(-x^2) dx dan J = integral dari 0 sampai 1 untuk x*exp(-x^2) dx memerlukan metode numerik. Kunci: I memerlukan metode numerik karena exp(-x^2) tidak memiliki antiturunan elementer; J dapat diselesaikan eksak dengan substitusi u = -x^2 menghasilkan (1 - e^-1)/2 ≈ 0.316060.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan membatasi ruang lingkup pada fungsi satu peubah bernilai real; sistem persamaan nonlinear multipeubah dibahas di cabang Aljabar Linear Numerik dan Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan aproksimasi deret Taylor pada Buku 32 dan menjadi landasan seluruh Buku 33. Sumber: Burden &amp; Faires, Numerical Analysis (ed. ke-9, 2011), Bab 1 (§1.1); Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap metode numerik selalu lebih baik daripada penyelesaian eksak.</p>

  </details>

  <details>
  <summary><h3>B. Galat pemotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal galat pemotongan dan membedakannya dari galat pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghentian proses tak hingga</li>
    <li>Pengabaian suku sisa</li>
    <li>Perbaikan dengan menambah langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan (truncation error) E_t adalah selisih antara nilai eksak model matematis dan nilai hampiran akibat mengganti proses takhingga (deret, limit, integral) dengan proses terhingga, misalnya memotong deret Taylor pada suku berderajat n: R_n(x) = f^(n+1)(xi) * (x - x_0)^(n+1) / (n+1)!.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_t = nilai_eksak - nilai_hampiran_takhingga_dipotong; untuk deret Taylor orde n di sekitar x_0, |E_t| &lt;= M * |x - x_0|^(n+1) / (n+1)! dengan M = maks |f^(n+1)(t)| pada selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghampiri e^0.2 dengan Polinom Taylor orde 2 memberi P_2(0.2) = 1 + 0.2 + 0.04/2 = 1.22, sedangkan nilai eksak e^0.2 ≈ 1.221403, sehingga E_t ≈ 0.001403 (dan batas sisa |R_2| &lt;= e^0.2 * (0.2)^3 / 6 ≈ 0.001629). Latihan: Hitung galat pemotongan hampiran cos(0.3) memakai P_2(x) = 1 - x^2/2 terhadap nilai eksak cos(0.3) ≈ 0.955336. Kunci: P_2(0.3) = 1 - 0.045 = 0.955000, sehingga E_t = 0.955336 - 0.955000 = 0.000336.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau galat pemotongan matematis sebelum pembulatan mesin; galat representasi biner dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat dari Buku 32 tentang sisa deret Taylor dan menjadi dasar analisis orde galat pada Bab 6-12. Sumber: Burden &amp; Faires (2011), §1.1-1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan galat pemotongan dengan galat pembulatan.</p>

  </details>

  <details>
  <summary><h3>C. Galat pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana pembulatan angka menimbulkan galat dan bagaimana galat itu menjalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas angka yang disimpan</li>
    <li>Penjalaran melalui operasi</li>
    <li>Perbesaran pada pembagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan (round-off error) terjadi karena komputer atau kalkulator merepresentasikan bilangan real dalam ketelitian titik-ambang terhingga (floating-point k-digit atau IEEE 754). Jika fl(x) adalah representasi k-digit dari x, maka fl(x) = x(1 + delta) dengan |delta| &lt;= epsilon_m (epsilon mesin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemotongan (chopping) k digit desimal basis 10: |fl(x) - x| / |x| &lt;= 10^(1-k). Untuk pembulatan ke terdekat (rounding): |fl(x) - x| / |x| &lt;= 0.5 * 10^(1-k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan pembulatan 4 angka signifikan, pi = 3.14159265... dibulatkan menjadi fl(pi) = 3.142; galat mutlak |3.141593 - 3.142| = 0.000407 dan galat relatif ≈ 1.30e-4 (&lt;= 0.5 * 10^-3). Latihan: Bulatkan bilangan e = 2.7182818 ke 3 angka signifikan dan hitung galat pembulatan mutlak serta relatifnya. Kunci: fl(e) = 2.72; galat mutlak = |2.7182818 - 2.72| = 0.001718; galat relatif ≈ 0.001718 / 2.7182818 ≈ 6.32e-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur bit mantissa/eksponen IEEE 754 secara rinci (cakupan cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab B dan menjadi kunci memahami hilangnya angka signifikan pada Bab 8, Bab 10, dan Bab 14. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan angka selalu memperbaiki hasil tanpa memeriksa galat yang sudah ada.</p>

  </details>

  <details>
  <summary><h3>D. Galat mutlak dan galat relatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat mutlak dan galat relatif serta menafsirkan bedanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih terhadap nilai acuan</li>
    <li>Perbandingan dengan nilai acuan</li>
    <li>Penafsiran ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p* adalah hampiran bagi nilai eksak p, maka galat mutlak didefinisikan sebagai E_abs = |p - p*| dan galat relatif (untuk p != 0) sebagai E_rel = |p - p*| / |p|. Galat relatif mengukur ketelitian relatif terhadap skala besaran p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_abs = |p - p*|; E_rel = |p - p*| / |p| (untuk p != 0); persentase galat relatif = E_rel * 100%. Hampiran p* akurat sampai t angka signifikan jika E_rel &lt;= 5 * 10^(-t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika p = 0.000012 dan p* = 0.000010, maka E_abs = 2e-6 (tampak kecil), tetapi E_rel = 2e-6 / 1.2e-5 ≈ 0.1667 (16.67%, sangat besar). Latihan: Hitung E_abs dan E_rel jika p = 1/3 dan p* = 0.333. Kunci: E_abs = |1/3 - 0.333| = 1/3000 ≈ 3.333e-4; E_rel = (1/3000)/(1/3) = 0.001 = 0.1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk p = 0, galat relatif tidak terdefinisi sehingga hanya galat mutlak atau galat terimbangi yang digunakan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada kriteria penghentian iterasi di Bab 2-5 dan pelaporan hasil Bab 18-22. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai galat mutlak untuk membandingkan ketelitian pada nilai berukuran sangat berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Ketelitian yang dapat dijamin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hasil perhitungan bersama jaminan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat</li>
    <li>Angka yang dijamin</li>
    <li>Pembulatan yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian yang dapat dijamin menyatakan batas atas galat |p - p_n| &lt;= B yang terbukti berlaku secara matematis berdasarkan turunan fungsi atau penyusutan selang, bukan sekadar kecilnya perubahan antarlangkah |p_n - p_(n-1)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan syarat keteraturan fungsi (kekontinuan, turunan ke-k terbatas M_k) terpenuhi. 2. Hitung batas atas teoretis B. 3. Laporkan hasil sebagai p_n plus-minus B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada metode bagi dua di selang [1, 2] setelah 10 langkah, panjang selang adalah (2 - 1)/2^10 = 1/1024 ≈ 0.000977, sehingga titik tengah c_10 dijamin memiliki galat mutlak &lt;= 1/2048 ≈ 0.000488. Latihan: Berapa jumlah langkah minimum n pada metode bagi dua di selang [0, 4] agar galat mutlak dijamin kurang dari 10^-3? Kunci: 4 / 2^(n+1) &lt; 10^-3 berarti 2^(n+1) &gt; 4000, sehingga n + 1 &gt;= 12, jadi n = 11 langkah (atau 12 jika memakai panjang selang 4/2^n &lt; 10^-3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis probabilistik galat; hanya batas deterministik terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar ke metode pencarian akar Bab 2-5. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil dengan banyak angka tanpa menyebut batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendekatan Akar Persamaan: Metode Sekan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut mekanisme iterasi dan penghentiannya. Pembandingan kecepatan dengan metode lain dibahas pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode sekan, yaitu iterasi yang memakai dua tebakan awal dan garis potong di antara keduanya untuk menaksir akar persamaan.</p>

  <details>
  <summary><h3>A. Gagasan garis potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana garis potong dua titik dipakai menaksir akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua tebakan awal</li>
    <li>Garis melalui dua titik</li>
    <li>Titik potong dengan sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis potong (sekan) melalui titik (x_(n-1), f(x_(n-1))) dan (x_n, f(x_n)) memiliki kemiringan m_n = [f(x_n) - f(x_(n-1))] / (x_n - x_(n-1)). Perpotongan garis ini dengan sumbu-x menjadi taksiran akar berikutnya x_(n+1), menghindari kebutuhan turunan analitik f'(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y - f(x_n) = m_n (x - x_n). Tetapkan y = 0 untuk memperoleh x_(n+1) = x_n - f(x_n) * (x_n - x_(n-1)) / [f(x_n) - f(x_(n-1))].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 dengan x_0 = 1 dan x_1 = 2, f(1) = -1, f(2) = 2, maka kemiringan sekan m = (2 - (-1))/(2 - 1) = 3 dan x_2 = 2 - 2/3 = 4/3 ≈ 1.3333. Latihan: Tentukan x_2 untuk f(x) = x^3 - 5 dengan x_0 = 1 dan x_1 = 2. Kunci: f(1) = -4, f(2) = 3, sehingga x_2 = 2 - 3*(2 - 1)/(3 - (-4)) = 2 - 3/7 = 11/7 ≈ 1.5714.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau fungsi bernilai real satu peubah kontinu; variasi metode regula falsi (posisi palsu) dibedakan secara singkat tanpa pembahasan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan dua titik awal seperti gagasan kemiringan di Kalkulus Diferensial dan mendahului Bab 3 (Newton-Raphson) yang mengganti garis sekan dengan garis singgung. Sumber: Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu tebakan saja lalu menyusun garis potong yang tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Rumus iterasi sekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus iterasi sekan secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dengan dua suku sebelumnya</li>
    <li>Pembagi selisih nilai fungsi</li>
    <li>Penggantian tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus iterasi sekan adalah skema dua-titik berorde konvergensi superlinear (rasio emas phi ≈ 1.618) yang menghitung x_(n+1) dari dua iterat sebelumnya x_n dan x_(n-1) dengan syarat f(x_n) != f(x_(n-1)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>x_(n+1) = x_n - f(x_n)*(x_n - x_(n-1)) / [f(x_n) - f(x_(n-1))] (atau bentuk ekuivalen [x_(n-1)*f(x_n) - x_n*f(x_(n-1))] / [f(x_n) - f(x_(n-1))], namun bentuk pertama lebih tahan terhadap pembatalan angka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan f(x) = x^2 - 2 dari x_1 = 2 (f=2) dan x_2 = 4/3 (f=-2/9 = -0.2222): x_3 = 1.3333 - (-0.2222)*(1.3333 - 2)/(-0.2222 - 2) = 1.3333 + 0.0667 = 1.4000 (akar eksak sqrt(2) ≈ 1.4142). Latihan: Hitung x_3 untuk f(x) = x^3 - 5 dengan x_1 = 2 (f=3) dan x_2 = 11/7 ≈ 1.5714 (f ≈ -1.1195). Kunci: x_3 = 1.5714 - (-1.1195)*(1.5714 - 2)/(-1.1195 - 3) ≈ 1.6879.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian aljabar orde phi = (1 + sqrt(5))/2 secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai bentuk selisih tahan pembatalan yang diperdalam pada Bab 14 Subbab D. Sumber: Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pasangan tebakan yang sama pada langkah berikutnya sehingga iterasi berhenti bergerak.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria penghentian iterasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kriteria penghentian yang sah dan menerapkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua tebakan</li>
    <li>Nilai fungsi kecil</li>
    <li>Kombinasi keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria penghentian iterasi adalah kondisi logis untuk menghentikan proses saat hampiran cukup dekat dengan akar atau saat batas iterasi tercapai, meliputi kriteria selisih langkah mutlak, selisih relatif, dan nilai sisa fungsi |f(x_n)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan iterasi jika salah satu terpenuhi: (1) |x_n - x_(n-1)| &lt; tol_x, (2) |x_n - x_(n-1)| / |x_n| &lt; tol_rel, (3) |f(x_n)| &lt; tol_f, atau (4) n &gt;= N_maks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika x_3 = 1.4141 dan x_4 = 1.4142 dengan tol_x = 5e-4, maka |x_4 - x_3| = 1e-4 &lt; 5e-4 dan |f(1.4142)| = |1.4142^2 - 2| ≈ 3.8e-5, sehingga iterasi berhenti. Latihan: Mengapa syarat |f(x_n)| &lt; 10^-4 saja belum cukup menjamin |x_n - p| &lt; 10^-4 untuk f(x) = 10^-5 (x - 1)? Kunci: Karena f(2) = 10^-5 &lt; 10^-4 padahal |x - p| = |2 - 1| = 1, sangat jauh dari akar p = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kriteria penghentian pada akar satu dimensi tanpa metode adaptif multi-tahap.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada Bab 3, 4, dan 5 untuk membandingkan metode akar secara adil. Sumber: Burden &amp; Faires (2011), §2.1 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi karena jumlah langkah habis, bukan karena kriteria terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan metode sekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang membuat metode sekan gagal atau melambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi nol</li>
    <li>Dua tebakan terlalu dekat</li>
    <li>Akar ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan metode sekan terjadi ketika penyebut f(x_n) - f(x_(n-1)) mendekati nol (garis sekan hampir mendatar), sehingga x_(n+1) melonjak jauh dari akar atau pembagian oleh nol terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa |f(x_n) - f(x_(n-1))| &lt; delta_min atau |x_(n+1) - x_n| melampaui batas wajar; jika terjadi, ganti tebakan awal atau beralih ke metode bagi dua pada selang berlawanan tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 dengan tebakan simetris x_0 = -1 dan x_1 = 1, f(-1) = -1 dan f(1) = -1 sehingga f(x_1) - f(x_0) = 0 dan rumus sekan gagal terdefinisi. Latihan: Jelaskan apa yang terjadi pada iterasi sekan untuk f(x) = (x - 1)^2 + 0.01 dengan x_0 = 0 dan x_1 = 2. Kunci: f(0) = 1.01 dan f(2) = 1.01, penyebut f(2) - f(0) = 0 sehingga iterasi langsung gagal pada langkah pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi Brent atau Dekkers untuk menyelamatkan metode sekan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar untuk Bab 5 yang membandingkan kegagalan berbagai metode akar. Sumber: Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan iterasi setelah pembagi nol muncul sehingga hasilnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan sekan pada persamaan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode sekan pada persamaan yang mencampur fungsi trigonometri dan polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x = cos x</li>
    <li>Penulisan f(x) = 0</li>
    <li>Pemilihan tebakan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan campuran menggabungkan fungsi aljabar dan transendental (trigonometri, eksponensial, atau logaritma) yang tidak dapat diselesaikan secara aljabar murni. Metode sekan cocok bila turunan f'(x) rumit atau mahal dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan ke bentuk f(x) = 0 (pastikan satuan sudut radian). 2. Cari selang [a, b] dengan f(a)*f(b) &lt; 0. 3. Jalankan iterasi sekan hingga |x_(n+1) - x_n| &lt; tol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^x - 3x = 0 pada [0, 1], f(0) = 1, f(1) = e - 3 ≈ -0.2817; dengan x_0 = 0, x_1 = 1 diperoleh x_2 = 1 - (-0.2817)*(1 - 0)/(-0.2817 - 1) ≈ 0.7802 (akar eksak ≈ 0.6191, iterasi berlanjut). Latihan: Hitung x_2 dengan metode sekan untuk f(x) = cos(x) - x = 0 menggunakan x_0 = 0 dan x_1 = 1 (dalam radian, cos(1) ≈ 0.5403). Kunci: f(0) = 1, f(1) = -0.4597, sehingga x_2 = 1 - (-0.4597)*(1 - 0)/(-0.4597 - 1) ≈ 0.6851.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji satu atau dua akar real utama pada selang terbatas; penelusuran seluruh akar periodik di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menjadi pembanding langsung untuk metode Newton-Raphson pada Bab 3 Subbab E. Sumber: Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua tebakan pada sisi yang sama tanpa memeriksa tanda fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendekatan Akar Persamaan: Metode Newton-Raphson</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas mekanisme dan syarat keberhasilan, bukan analisis kecepatan yang formal. Perbandingan kecepatan dengan metode sekan ada pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode Newton-Raphson yang memakai garis singgung di satu tebakan untuk menaksir akar, beserta syarat agar iterasinya berhasil.</p>

  <details>
  <summary><h3>A. Gagasan garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana garis singgung di satu titik menaksir akar fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan tunggal</li>
    <li>Garis singgung di titik itu</li>
    <li>Titik potong dengan sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton-Raphson menghampiri fungsi terdiferensialkan f(x) di sekitar tebakan x_n menggunakan garis singgungnya L_n(x) = f(x_n) + f'(x_n)(x - x_n), lalu mengambil perpotongan garis singgung dengan sumbu-x sebagai x_(n+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan L_n(x_(n+1)) = 0, sehingga f(x_n) + f'(x_n)(x_(n+1) - x_n) = 0, menghasilkan x_(n+1) = x_n - f(x_n)/f'(x_n) dengan syarat f'(x_n) != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 dengan x_0 = 1, f'(x) = 2x, maka f(1) = -1, f'(1) = 2, dan garis singgung memotong sumbu-x di x_1 = 1 - (-1)/2 = 1.5. Latihan: Tentukan x_1 dengan metode Newton untuk f(x) = x^3 - 7 dari tebakan awal x_0 = 2. Kunci: f(2) = 1, f'(x) = 3x^2, f'(2) = 12, sehingga x_1 = 2 - 1/12 = 23/12 ≈ 1.9167.</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan f terdiferensialkan secara analitik; fungsi tak mulus atau tidak memiliki turunan mudah ditangani metode sekan (Bab 2).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep hampiran linear dari Kalkulus Diferensial. Sumber: Strang &amp; Herman, Calculus Volume 1 (OpenStax, 2016), §4.9 Newton's Method; Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai garis potong padahal metode Newton menuntut garis singgung.</p>

  </details>

  <details>
  <summary><h3>B. Rumus iterasi Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus iterasi Newton secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x − f(x)/f'(x)</li>
    <li>Syarat turunan bukan nol</li>
    <li>Perbaruan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi Newton-Raphson memetakan setiap x_n menjadi x_(n+1) = g(x_n) = x_n - f(x_n)/f'(x_n) secara berulang sampai perubahan antarlangkah dan nilai |f(x_n)| memenuhi toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung f(x_n) dan f'(x_n). 2. Periksa |f'(x_n)| &gt; delta_min. 3. Hitung x_(n+1) = x_n - f(x_n)/f'(x_n). 4. Ulangi hingga |x_(n+1) - x_n| &lt; tol dan |f(x_(n+1))| &lt; tol_f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan f(x) = x^2 - 2 dari x_1 = 1.5: x_2 = 1.5 - (2.25 - 2)/(2*1.5) = 1.5 - 0.25/3 ≈ 1.416667; lalu x_3 = 1.416667 - (2.006944 - 2)/(2.833333) ≈ 1.414216 (akurat 5 desimal). Latihan: Hitung x_2 untuk f(x) = x^3 - 7 dari x_1 = 1.9167. Kunci: f(1.9167) ≈ 0.04146, f'(1.9167) ≈ 11.0212, sehingga x_2 ≈ 1.9167 - 0.04146/11.0212 ≈ 1.91294 (nilai eksak 7^(1/3) ≈ 1.91293).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu persamaan skalar; metode Newton multivariabel memakai matriks Jacobian (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus khusus iterasi titik tetap pada Bab 4 Subbab E. Sumber: Strang &amp; Herman, Calculus Volume 1 (OpenStax, 2016), §4.9; Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan turunan yang bernilai nol sehingga iterasinya meloncat tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi cepat pada akar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa iterasinya cepat menyusutkan galat pada akar sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kuadratik</li>
    <li>Jumlah angka yang berlipat</li>
    <li>Perbandingan dengan sekan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar p disebut akar sederhana (simple root) jika f(p) = 0 dan f'(p) != 0. Pada akar sederhana dengan f dua kali terdiferensialkan kontinu, metode Newton memiliki konvergensi kuadratik: |e_(n+1)| ≈ C |e_n|^2 dengan C = |f''(p)| / (2|f'(p)|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>e_(n+1) = p - x_(n+1) = -[f''(xi_n) / (2 f'(x_n))] * e_n^2; jika |e_n| ≈ 10^-2 dan C ≈ 0.5, maka |e_(n+1)| ≈ 5e-5 (jumlah angka benar kira-kira berlipat dua setiap iterasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 di p = sqrt(2), C = |2|/(2*2*sqrt(2)) = 1/(2*sqrt(2)) ≈ 0.3536. Dengan x_1 = 1.5 (e_1 ≈ -0.0858), |e_2| ≈ 0.3536*(0.0858)^2 ≈ 0.0026 (aktual |1.41421 - 1.41667| = 0.00245). Latihan: Bandingkan jumlah angka benar x_1 = 1.5, x_2 = 1.4167, dan x_3 = 1.414216 terhadap sqrt(2) ≈ 1.41421356. Kunci: x_1 akurat 1 angka (1.), x_2 akurat 2-3 angka (1.41), x_3 akurat 6 angka (1.41421), memperlihatkan pelipatan dua ketelitian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada akar ganda (f(p) = f'(p) = 0), konvergensi merosot menjadi linear dan tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perbandingan laju konvergensi pada Bab 5 Subbab C. Sumber: Burden &amp; Faires (2011), §2.4 Theorem 2.6 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kecepatan dari dua langkah saja tanpa memeriksa penyusutan galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan metode Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang membuat metode Newton gagal atau melenceng.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Tebakan jauh dari akar</li>
    <li>Siklus berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton dapat gagal akibat (1) f'(x_n) = 0 (garis singgung sejajar sumbu-x), (2) osilasi atau siklus tak terbatas di antara dua titik, (3) divergensi akibat titik belok di sekitar akar, atau (4) keluar dari domain fungsi (misalnya ln x atau sqrt(x)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa f'(x_n) != 0 dan pastikan |x_(n+1) - x_n| mengecil serta x_(n+1) berada di dalam domain f. Jika divergensi terdeteksi, kombinasikan dengan pengamanan selang (bracketing).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^(1/3) (akar p = 0), f'(x) = (1/3)x^(-2/3), maka x_(n+1) = x_n - x_n / (1/3) = -2 x_n, sehingga |x_n| membesar dua kali lipat tiap langkah dan divergen untuk setiap x_0 != 0. Latihan: Periksa apa yang terjadi pada metode Newton untuk f(x) = x^3 - 2x + 2 dengan tebakan x_0 = 0. Kunci: f(0)=2, f'(0)=-2 menghasilkan x_1 = 1; lalu f(1)=1, f'(1)=1 menghasilkan x_2 = 0, sehingga terjebak dalam siklus 0 -&gt; 1 -&gt; 0 selamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Newton teredam (damped Newton) atau metode Trust-Region.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kajian kegagalan utama yang dirangkum bersama metode lain di Bab 5. Sumber: Strang &amp; Herman, Calculus Volume 1 (OpenStax, 2016), §4.9 (When Newton's Method Fails); Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang iterasi dengan tebakan yang sama setelah turunannya nol.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan Newton pada persamaan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode Newton pada persamaan yang memuat eksponen dan trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan f(x) = 0</li>
    <li>Turunan yang mudah dihitung</li>
    <li>Pemilihan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan Newton-Raphson pada persamaan campuran menuntut penentuan turunan f'(x) yang cermat (aturan rantai, hasil kali, eksponensial, trigonometri) dan tebakan awal x_0 yang dekat dengan akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan f(x) = 0 dan turunan analitik f'(x). 2. Sketsa atau uji tanda untuk memilih x_0. 3. Hitung x_(n+1) = x_n - f(x_n)/f'(x_n) dalam radian hingga toleransi terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^x - 3x = 0, f'(x) = e^x - 3. Dengan x_0 = 0.5, f(0.5) ≈ 1.6487 - 1.5 = 0.1487 dan f'(0.5) ≈ 1.6487 - 3 = -1.3513, sehingga x_1 = 0.5 - 0.1487/(-1.3513) ≈ 0.6100 (akar eksak ≈ 0.61906). Latihan: Hitung satu langkah Newton x_1 untuk f(x) = cos(x) - x = 0 dari x_0 = 0.7 (cos 0.7 ≈ 0.7648, sin 0.7 ≈ 0.6442). Kunci: f(0.7) = 0.0648, f'(0.7) = -sin(0.7) - 1 = -1.6442, maka x_1 = 0.7 - 0.0648/(-1.6442) ≈ 0.7394.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencari satu akar pada selang yang dipilih; akar ganda atau kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan langsung kecepatan Newton terhadap Sekan (Bab 2 Subbab E) pada persamaan yang sama. Sumber: Strang &amp; Herman, Calculus Volume 1 (OpenStax, 2016), §4.9; Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan ulang dengan rumus yang salah pada langkah berikutnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Metode Titik Tetap dan Kajiannya secara Numerik</h2></summary>

<p><strong>Batas bab:</strong> Syarat konvergensi diperiksa secara numerik lewat pengamatan selisih, bukan lewat pembuktian teoretis. Landasan formalnya berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membahas iterasi berbentuk x_{n+1} = g(x_n) sebagai cara paling sederhana memperoleh hampiran, sekaligus menunjukkan mengapa tidak semua penulisan ulang persamaan berhasil.</p>

  <details>
  <summary><h3>A. Menulis ulang persamaan menjadi x = g(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan menjadi bentuk titik tetap yang dapat diiterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindahan suku</li>
    <li>Pemilihan bentuk g(x)</li>
    <li>Kesetaraan akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap (fixed point) suatu fungsi g adalah bilangan p sehingga g(p) = p. Mengubah persamaan akar f(x) = 0 menjadi bentuk x = g(x) bersifat tidak tunggal; setiap pilihan g(x) memiliki perilaku konvergensi yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari f(x) = 0, bentuk g(x) dapat disusun secara aljabar dengan memisahkan x pada satu ruas atau memakai bentuk umum g(x) = x - phi(x) f(x) dengan phi(x) != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan x^2 - x - 2 = 0 dapat ditulis menjadi (1) x = x^2 - 2, (2) x = sqrt(x + 2) (untuk x &gt; 0), atau (3) x = 1 + 2/x. Semuanya memiliki titik tetap p = 2 karena g(2) = 2. Latihan: Susun dua bentuk x = g(x) yang berbeda untuk persamaan x^3 + 4x^2 - 10 = 0. Kunci: Misalnya (1) x = 0.5 * sqrt(10 - x^3) dan (2) x = sqrt(10/(x + 4)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau titik tetap pada bilangan real 1D; teorema Banach pada ruang metrik abstrak tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas perspektif pencarian akar dari Bab 2-3 dan menyiapkan skema iterasi pada Subbab B. Sumber: Burden &amp; Faires (2011), §2.2 Fixed-Point Iteration.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan g(x) yang akarnya tidak sama dengan akar persamaan asli.</p>

  </details>

  <details>
  <summary><h3>B. Iterasi dan pemeriksaan selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan iterasi titik tetap dan memeriksa penyusutan selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan awal</li>
    <li>Penerapan g berulang</li>
    <li>Selisih antar tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi titik tetap menghasilkan barisan p_n = g(p_(n-1)) untuk n = 1, 2, ... dari tebakan awal p_0. Jika g kontinu dan barisan konvergen ke p, maka p = lim p_n = g(lim p_(n-1)) = g(p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih p_0. 2. Hitung p_n = g(p_(n-1)). 3. Periksa selisih berurutan |p_n - p_(n-1)| dan sisa |p_n - g(p_n)| hingga lebih kecil dari toleransi epsilon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk g(x) = sqrt(x + 2) dengan p_0 = 1: p_1 = sqrt(3) ≈ 1.7321, p_2 = sqrt(3.7321) ≈ 1.9319, p_3 = sqrt(3.9319) ≈ 1.9829, menuju p = 2. Latihan: Hitung p_1, p_2, dan p_3 untuk g(x) = cos(x) dari p_0 = 0.5 (radian). Kunci: p_1 = cos(0.5) ≈ 0.8776, p_2 = cos(0.8776) ≈ 0.6390, p_3 = cos(0.6390) ≈ 0.8027.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas percepatan Aitken delta-kuadrat atau metode Steffensen.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan mendasari syarat konvergensi turunan pada Subbab C. Sumber: Burden &amp; Faires (2011), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi setelah jumlah langkah tertentu tanpa memeriksa selisihnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa satu bentuk berhasil dan yang lain gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan keberhasilan dua bentuk titik tetap lewat kemiringan g.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan g di dekat akar</li>
    <li>Penyusutan atau pembesaran selisih</li>
    <li>Contoh dua bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Teorema Titik Tetap (Fixed-Point Theorem), jika g memetakan [a, b] ke [a, b] dan terdapat konstanta k dengan 0 &lt; k &lt; 1 sehingga |g'(x)| &lt;= k untuk semua x di (a, b), maka g memiliki tepat satu titik tetap p di [a, b] dan iterasi p_n = g(p_(n-1)) konvergen ke p untuk setiap p_0 di [a, b].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konvergensi lokal: hitung |g'(p)| atau maks |g'(x)| pada selang di sekitar akar. Konvergen jika |g'(x)| &lt;= k &lt; 1; divergen jika |g'(p)| &gt; 1. Batas galat: |p_n - p| &lt;= k^n / (1 - k) * |p_1 - p_0|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x^2 - x - 2 = 0 (akar p = 2), bentuk g_1(x) = x^2 - 2 memiliki g_1'(2) = 2(2) = 4 &gt; 1 (divergen), sedangkan g_2(x) = sqrt(x + 2) memiliki g_2'(2) = 1/(2*sqrt(4)) = 0.25 &lt; 1 (konvergen). Latihan: Uji apakah g(x) = 1 + 2/x konvergen di sekitar p = 2. Kunci: g'(x) = -2/x^2, sehingga |g'(2)| = |-2/4| = 0.5 &lt; 1, jadi konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus batas |g'(p)| = 1 bersifat tidak menentukan dan tidak dianalisis secara asimtotik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena konvergensi/divergensi pada Subbab B dan menjadi dasar Bab 13 tentang kestabilan iterasi. Sumber: Burden &amp; Faires (2011), §2.2 Theorem 2.3 &amp; Corollary 2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keberhasilan dari dua langkah awal yang kebetulan menyusut.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil iterasi yang berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala berayun dan menentukan langkah perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai bergantian</li>
    <li>Kemiringan mendekati satu negatif</li>
    <li>Pilihan bentuk lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika -1 &lt; g'(p) &lt; 0, tanda selisih p_n - p berganti-ganti setiap iterasi sehingga barisan berayun (oscillating) sambil mendekati p (konvergensi spiral/cobweb). Ketika g'(p) &lt; -1, ayunan membesar dan divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati tanda (p_(n+1) - p_n) dan rasio r_n = (p_(n+1) - p_n) / (p_n - p_(n-1)) ≈ g'(p). Jika -1 &lt; r_n &lt; 0, ayunan meredam dan titik tetap berada di antara p_n dan p_(n+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada g(x) = cos(x) di sekitar p ≈ 0.7391, g'(p) = -sin(0.7391) ≈ -0.6736 (berada di (-1, 0)). Iterasi 0.5 -&gt; 0.8776 -&gt; 0.6390 -&gt; 0.8027 berayun naik-turun di sekitar 0.7391. Latihan: Tentukan sifat iterasi g(x) = 1 + 2/x di sekitar p = 2 (monoton atau berayun?) dari p_0 = 1.5. Kunci: g'(2) = -0.5 &lt; 0, sehingga berayun meredam: p_1 = 2.3333, p_2 = 1.8571, p_3 = 2.0769.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram bifurkasi atau perilaku kacau untuk parameter non-kontraktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda turunan g'(p) dengan kestabilan iterasi di Bab 13. Sumber: Burden &amp; Faires (2011), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ayunan sebagai konvergensi karena nilainya tetap dekat akar.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan titik tetap dengan Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara iterasi titik tetap dan metode Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Newton sebagai bentuk khusus</li>
    <li>Kemiringan nol</li>
    <li>Pilihan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton x_(n+1) = x_n - f(x_n)/f'(x_n) adalah iterasi titik tetap dengan g(x) = x - f(x)/f'(x). Jika p akar sederhana, maka g'(p) = f(p)f''(p)/[f'(p)]^2 = 0, yang menjelaskan mengapa Newton berorde kuadratik sementara titik tetap umum berorde linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>g_Newton(x) = x - f(x)/f'(x); g_Newton'(x) = [f(x) f''(x)] / [f'(x)]^2. Saat f(p) = 0 dan f'(p) != 0, g_Newton'(p) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 di p = sqrt(2), g(x) = (x + 2/x)/2 memiliki g'(x) = (1 - 2/x^2)/2 sehingga g'(sqrt(2)) = 0; galat menyusut kuadratik (10^-1 -&gt; 10^-2 -&gt; 10^-4), jauh lebih cepat dari titik tetap linear dengan |g'(p)| = 0.5. Latihan: Hitung g'(2) untuk skema Newton pada f(x) = x^2 - x - 2 = 0. Kunci: g(x) = x - (x^2 - x - 2)/(2x - 1) = (x^2 + 2)/(2x - 1), sehingga g'(2) = 0 (berorde kuadratik).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan terbatas pada akar sederhana satu dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi jembatan langsung menuju perbandingan lengkap di Bab 5. Sumber: Burden &amp; Faires (2011), §2.2 &amp; §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua iterasi titik tetap sama cepatnya dengan Newton.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan Cepat-Lambat dan Kegagalan Metode Akar</h2></summary>

<p><strong>Batas bab:</strong> Perbandingan dilakukan lewat jumlah langkah untuk mencapai toleransi tertentu, bukan lewat analisis orde secara formal. Pembuktian laju konvergensi berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan metode bagi dua, sekan, dan Newton pada soal yang sama, lalu mengumpulkan pola kegagalan yang muncul pada masing-masing metode.</p>

  <details>
  <summary><h3>A. Menyiapkan tabel perbandingan yang adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel perbandingan dengan soal, tebakan, dan toleransi yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal tunggal</li>
    <li>Toleransi seragam</li>
    <li>Kolom jumlah langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan adil (fair benchmark) menilai metode akar pada persamaan f(x) = 0 yang sama dengan kriteria penghentian identik, mencatat jumlah iterasi, jumlah evaluasi fungsi/turunan, serta jarak terhadap akar acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat per iterasi: n, x_n, |f(x_n)|, |x_n - x_(n-1)|, dan total evaluasi fungsi (Bagi Dua: 1 per langkah; Sekan: 1 per langkah setelah awal; Newton: 2 per langkah untuk f dan f').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = x^3 + 4x^2 - 10 = 0 di [1, 2] untuk tol = 10^-4: Bagi Dua butuh ~14 iterasi (14 eval), Sekan butuh ~6 iterasi (7 eval), Newton butuh ~4 iterasi (8 eval). Latihan: Jika 1 evaluasi f'(x) membutuhkan waktu 3 kali lipat evaluasi f(x), metode mana yang lebih hemat antara Sekan (6 iterasi) dan Newton (4 iterasi)? Kunci: Sekan = 7 satuan biaya, Newton = 4*(1 + 3) = 16 satuan biaya, sehingga Sekan lebih hemat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengukur waktu CPU dalam milidetik karena bergantung pada bahasa pemrograman (cakupan Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan metode Bab 2, Bab 3, Bab 4, dan metode bagi dua pada Subbab B. Sumber: Burden &amp; Faires (2011), §2.1-2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan metode dengan toleransi berbeda sehingga hasilnya menyesatkan.</p>

  </details>

  <details>
  <summary><h3>B. Metode bagi dua sebagai pembanding aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelebihan dan kekurangan metode bagi dua dalam perbandingan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan konvergensi</li>
    <li>Lambat tetapi pasti</li>
    <li>Syarat tanda berlawanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode bagi dua (bisection) memanfaatkan Teorema Nilai Antara pada fungsi kontinu f dengan f(a)*f(b) &lt; 0: setiap langkah membelah selang di titik tengah c = (a + b)/2 dan memilih subselang yang mempertahankan perubahan tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c_n = (a_n + b_n)/2; jika f(a_n)*f(c_n) &lt; 0 tetapkan b_(n+1) = c_n, selain itu a_(n+1) = c_n. Batas galat pasti: |p - c_n| &lt;= (b - a) / 2^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 - 2 pada [1, 2]: c_1 = 1.5 (f=0.25 &gt; 0, selang baru [1, 1.5]), c_2 = 1.25 (f=-0.4375 &lt; 0, selang baru [1.25, 1.5]), c_3 = 1.375. Galat c_3 &lt;= 1/8 = 0.125. Latihan: Tentukan selang ke-3 dan batas galat metode bagi dua untuk f(x) = x^3 - 5 pada [1, 2]. Kunci: c_1 = 1.5 (f=-1.625, selang [1.5, 2]), c_2 = 1.75 (f=0.359, selang [1.5, 1.75]), c_3 = 1.625 dengan batas galat 1/8 = 0.125.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendeteksi akar yang menyinggung sumbu-x tanpa berganti tanda (akar berorder genap seperti (x - 1)^2 = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan keamanan bagi metode terbuka pada Subbab C-G. Sumber: Burden &amp; Faires (2011), §2.1 The Bisection Method.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bagi dua pada selang yang kedua ujungnya bertanda sama.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur laju lewat penyusutan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju metode dari perbandingan galat berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat berurutan</li>
    <li>Nisbah penyusutan</li>
    <li>Pembacaan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde konvergensi alpha suatu barisan {x_n} menuju p didefinisikan bila terdapat konstanta asimtotik lambda &gt; 0 sehingga lim |x_(n+1) - p| / |x_n - p|^alpha = lambda. Nilai alpha = 1 adalah linear (Bagi Dua/Titik Tetap), alpha ≈ 1.618 superlinear (Sekan), dan alpha = 2 kuadratik (Newton).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengestimasi orde dari tabel galat e_n = |x_n - p|: alpha ≈ ln(|e_(n+1)/e_n|) / ln(|e_n/e_(n-1)|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika galat berurutan adalah e_1 = 0.1, e_2 = 0.01, e_3 = 0.0001, maka rasio ln(0.0001/0.01)/ln(0.01/0.1) = ln(0.01)/ln(0.1) = 2 (konvergensi kuadratik). Latihan: Tentukan apakah barisan galat e_1 = 0.2, e_2 = 0.1, e_3 = 0.05, e_4 = 0.025 bersifat linear atau kuadratik beserta konstanta lambda-nya. Kunci: Linear (alpha = 1) dengan lambda = e_(n+1)/e_n = 0.5.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis orde dibatasi pada akar sederhana dengan tabel galat numerik tanpa pembuktian analisis fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan pengamatan kecepatan Newton pada Bab 3 Subbab C dan Sekan pada Bab 2. Sumber: Burden &amp; Faires (2011), §2.4 Error Analysis for Iterative Methods.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nisbah dari galat bertanda sehingga tandanya mengaburkan penyusutan.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan karena tebakan awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana tebakan awal menjatuhkan metode yang tampak unggul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan di titik stasioner</li>
    <li>Tebakan jauh dari akar</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode terbuka (Newton, Sekan, Titik Tetap) bersifat konvergen lokal: hanya dijamin konvergen jika tebakan awal cukup dekat ke akar. Tebakan awal yang jauh dapat melampaui titik ekstrem lokal dan mengarah ke akar lain atau divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi pengamanan: lakukan 3-5 langkah bagi dua pada selang [a, b] yang mengapit akar untuk memperoleh tebakan awal yang aman sebelum beralih ke Newton atau Sekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = x^3 - 5x = 0 (akar 0, +sqrt(5), -sqrt(5)), tebakan Newton x_0 = 1 dekat ke titik ekstrem x = sqrt(5/3) ≈ 1.291 dan dapat melompat ke akar negatif. Latihan: Untuk f(x) = arctan(x) = 0, mengapa x_0 = 2 pada metode Newton divergen sedangkan x_0 = 0.5 konvergen? Kunci: Pada |x_0| &gt; 1.3917, garis singgung arctan(x) memotong sumbu-x di titik yang besarannya semakin menjauh dari 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kelanjutan (homotopy/continuation methods).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian kegagalan Bab 2 Subbab D dan Bab 3 Subbab D. Sumber: Burden &amp; Faires (2011), §2.1 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode terbaik dari satu tebakan yang kebetulan berhasil.</p>

  </details>

  <details>
  <summary><h3>E. Kegagalan karena bentuk fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk fungsi yang menyulitkan metode tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ganda</li>
    <li>Turunan nol di akar</li>
    <li>Fungsi berosilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk fungsi yang memicu kegagalan meliputi akar kelipatan (multiplicity m &gt; 1 di mana f'(p) = 0), kelengkungan tajam, asimtot vertikal, serta fungsi datar di sekitar akar sehingga f(x) hampir nol pada selang lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk akar kelipatan m yang diketahui, modifikasi Newton menjadi x_(n+1) = x_n - m * f(x_n)/f'(x_n), atau gunakan u(x) = f(x)/f'(x) yang hanya memiliki akar sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = (x - 1)^3 memiliki akar rangkap 3 di p = 1. Newton standar memberi x_(n+1) - 1 = (2/3)(x_n - 1) (konvergensi linear lambat), sedangkan Newton termodifikasi dengan m = 3 langsung menghasilkan x_1 = 1. Latihan: Tunjukkan laju penyusutan galat Newton standar pada f(x) = (x - 2)^2 dari x_0 = 3. Kunci: x_1 = 3 - 1/2 = 2.5, x_2 = 2.25, x_3 = 2.125; galat berkurang setengah setiap langkah (linear dengan lambda = 0.5).</p>
  <h4>Batas Cakupan</h4>
  <p>Modifikasi akar ganda tanpa mengetahui m (rumus u = f/f') hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 13 tentang divergensi iterasi. Sumber: Burden &amp; Faires (2011), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lambatnya Newton sebagai kesalahan hitung, bukan sifat akar ganda.</p>

  </details>

  <details>
  <summary><h3>F. Memilih metode untuk pekerjaan nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode akar berdasarkan jaminan, kecepatan, dan kemudahan turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan jaminan</li>
    <li>Ketersediaan turunan</li>
    <li>Batas waktu hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode akar praktis menyeimbangkan keamanan (jaminan konvergensi), ketersediaan turunan f'(x), dan efisiensi evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan: (1) Turunan f' mudah &amp; tebakan baik -&gt; Newton; (2) Turunan f' sulit/mahal -&gt; Sekan; (3) Fungsi hanya kontinu tanpa jaminan awal -&gt; Bagi Dua atau hibrida Bagi Dua + Sekan/Newton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mencari akar fungsi hasil eksperimen yang tidak punya rumus f'(x) pada selang [2, 3] dengan f(2)f(3) &lt; 0, gunakan Bagi Dua lalu Sekan. Latihan: Pilih metode terbaik untuk menyelesaikan x - 0.8 sin(x) = 0.2 di [0, pi/2] dengan ketelitian 10^-6 bila turunan tersedia. Kunci: Newton-Raphson (turunan 1 - 0.8 cos(x) &gt;= 0.2 &gt; 0 pada seluruh selang, sehingga dijamin konvergen cepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma hibrida Brent secara kode lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari peta metode keseluruhan pada Bab 19. Sumber: Burden &amp; Faires (2011), §2.1-2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode tercepat tanpa memeriksa apakah tebakan awalnya masuk akal.</p>

  </details>

  <details>
  <summary><h3>G. Membaca hasil akhir bersama batas galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil perbandingan dengan batas galat yang jujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dari kriteria</li>
    <li>Angka yang dijamin</li>
    <li>Penyajian tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan hasil akhir numerik wajib menyertakan nilai hampiran x_n, selisih langkah terakhir, nilai sisa |f(x_n)|, serta batas galat yang dapat dipertanggungjawabkan sesuai aturan pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format pelaporan: p ≈ x_n plus-minus Delta_x dengan |f(x_n)| &lt;= epsilon_f, dan pembulatan x_n disesuaikan pada angka signifikan yang dijamin oleh Delta_x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika metode bagi dua berhenti dengan selang [1.4140625, 1.4143066], titik tengah 1.4141846 memiliki batas galat 0.0001221, sehingga hasil dilaporkan sebagai 1.4142 plus-minus 0.0002 (bukan 1.4141846). Latihan: Laporkan hasil akar dengan selang akhir [2.2360, 2.2362]. Kunci: Titik tengah 2.2361 plus-minus 0.0001 (atau 2.2361 dengan ketidakpastian 1e-4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pelaporan skalar satu dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan disambung langsung oleh Bab 18 Subbab A tentang penyajian angka signifikan. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh angka keluaran iterasi tanpa memeriksa batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendekatan Integral: Aturan Trapesium dan Jumlah Riemann</h2></summary>

<p><strong>Batas bab:</strong> Semua taksiran dihitung dengan lebar langkah seragam. Pemilihan langkah yang tidak seragam tidak dibahas pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menaksir nilai integral tentu ketika antiturunannya sulit diperoleh, mulai dari jumlah Riemann sampai aturan trapesium.</p>

  <details>
  <summary><h3>A. Mengapa integral perlu ditaksir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keadaan yang menuntut taksiran integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan bukan fungsi elementer</li>
    <li>Data pengukuran diskret</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi numerik (kuadratur numerik) menaksir integral tentu I = integral_a^b f(x) dx menggunakan kombinasi linear nilai fungsi sum_{i=0}^n w_i f(x_i) ketika antiturunan F(x) tidak elementer atau f(x) hanya diketahui pada titik data diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_a^b f(x) dx ≈ sum_{i=0}^n w_i f(x_i) dengan titik simpul x_i di [a, b] dan bobot w_i tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Integral int_0^1 sin(x^2) dx (integral Fresnel) tidak memiliki antiturunan elementer, sehingga nilainya ≈ 0.310268 ditaksir secara numerik. Latihan: Tentukan mana yang memerlukan integrasi numerik: int_0^2 x/(x^2+1) dx atau int_0^2 sqrt(1 + x^4) dx. Kunci: int_0^2 sqrt(1 + x^4) dx memerlukan integrasi numerik; integral pertama memiliki antiturunan eksak 0.5 ln(x^2 + 1) = 0.5 ln(5).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi selang [a, b] hingga dan f terbatas; integral tak wajar (improper integrals) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok integrasi numerik (Bab 6-8) yang melanjutkan konsep jumlah Riemann di Kalkulus Integral. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6 Numerical Integration.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran numerik lebih rendah mutunya daripada hasil eksak dalam segala hal.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah kiri, kanan, dan titik tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah Riemann kiri, kanan, dan titik tengah untuk fungsi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi selang</li>
    <li>Titik wakil</li>
    <li>Pengaruh kemonotonan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membagi [a, b] menjadi n subselang selebar h = (b - a)/n dan titik bagi x_i = a + i*h, jumlah Riemann Kiri L_n, Kanan R_n, dan Titik Tengah M_n menggunakan nilai fungsi di ujung kiri, ujung kanan, atau titik tengah m_i = (x_(i-1) + x_i)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>L_n = h sum_{i=0}^{n-1} f(x_i); R_n = h sum_{i=1}^n f(x_i); M_n = h sum_{i=1}^n f((x_(i-1)+x_i)/2). Batas galat titik tengah: |E_M| &lt;= M_2 (b - a)^3 / (24 n^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^2 x^2 dx dengan n = 2 (h = 1): L_2 = 1*(0 + 1) = 1, R_2 = 1*(1 + 4) = 5, M_2 = 1*(0.5^2 + 1.5^2) = 2.5 (nilai eksak 8/3 ≈ 2.6667; E_M = 0.1667). Latihan: Hitung L_2, R_2, dan M_2 untuk int_1^3 (1/x) dx dengan n = 2 (h = 1). Kunci: L_2 = 1*(1 + 0.5) = 1.5, R_2 = 1*(0.5 + 1/3) = 0.8333, M_2 = 1*(1/1.5 + 1/2.5) = 2/3 + 2/5 = 16/15 ≈ 1.0667 (eksak ln 3 ≈ 1.0986).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk partisi seragam h konstan; partisi adaptif tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konstruksi aturan trapesium pada Subbab C karena T_n = (L_n + R_n)/2. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik kiri pada fungsi menurun lalu menyebutnya taksiran atas.</p>

  </details>

  <details>
  <summary><h3>C. Aturan trapesium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium dan menjelaskan mengapa ia lebih baik daripada jumlah kiri atau kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata dua jumlah</li>
    <li>Rumus dengan faktor seperdua</li>
    <li>Bentuk geometri trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium komposit T_n menghampiri f(x) pada setiap subselang [x_(i-1), x_i] dengan garis lurus (polinom derajat 1), yang ekuivalen dengan rata-rata jumlah kiri dan kanan: T_n = (L_n + R_n)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_n = (h/2) * [f(x_0) + 2 sum_{i=1}^{n-1} f(x_i) + f(x_n)] dengan h = (b - a)/n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^2 x^2 dx dengan n = 2 (h = 1): T_2 = (1/2)*[0 + 2(1) + 4] = 3.0 (eksak 2.6667, galat -0.3333, dua kali besar galat M_2 dan berlawanan tanda). Latihan: Hitung T_4 untuk int_0^2 x^2 dx dengan n = 4 (h = 0.5). Kunci: T_4 = (0.5/2)*[0 + 2(0.25 + 1 + 2.25) + 4] = 0.25*(0 + 7 + 4) = 2.75 (galat menyusut 4 kali lipat menjadi -0.0833).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstrapolasi Romberg berbasis aturan trapesium secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan aturan Simpson pada Bab 7 dan batas galatnya diturunkan pada Bab 8. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai ujung dengan bobot penuh sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh lebar langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana lebar langkah mempengaruhi ketelitian taksiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemangkasan lebar langkah</li>
    <li>Perbaikan hasil</li>
    <li>Batas praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium memiliki galat orde O(h^2): memperkecil lebar langkah h menjadi h/2 (menggandakan n) akan menyusutkan galat pemotongan kira-kira menjadi seperempatnya (faktor 1/4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_T(h) ≈ C h^2, sehingga E_T(h/2) ≈ (1/4) E_T(h) dan T_(2n) - T_n ≈ 3 * E_T(2n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada int_0^2 x^2 dx di atas, saat n naik dari 2 (h=1) ke 4 (h=0.5), galat |T_n - 8/3| turun dari 1/3 = 0.3333 menjadi 1/12 = 0.0833, tepat rasio 4:1. Latihan: Jika T_10 memiliki galat 0.04, berapakah perkiraan galat T_20 dan T_40? Kunci: T_20 sekitar 0.04/4 = 0.01 dan T_40 sekitar 0.01/4 = 0.0025.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku selama f'' kontinu pada [a, b] dan galat pembulatan belum dominan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penaksiran galat dua tingkat pada Subbab E. Sumber: Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecilan langkah selalu memperbaiki hasil tanpa batas.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir galat dari selisih dua taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai selisih dua taksiran sebagai penaksir galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua lebar langkah</li>
    <li>Faktor koreksi</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika nilai eksak tidak diketahui, selisih dua taksiran pada kisi h dan h/2 memberi taksiran galat empiris dan nilai perbaikan (ekstrapolasi Richardson satu langkah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran galat pada T_(2n): E_T(2n) ≈ (T_(2n) - T_n)/3. Nilai perbaikan orde O(h^4): T_perbaikan = T_(2n) + (T_(2n) - T_n)/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada int_0^2 x^2 dx, T_2 = 3.0 dan T_4 = 2.75. Taksiran galat T_4 adalah (2.75 - 3.0)/3 = -0.0833 (tepat!), dan nilai perbaikannya 2.75 - 0.0833 = 2.6667 = 8/3. Latihan: Untuk int_1^2 (1/x) dx, diketahui T_2 = 0.70833 dan T_4 = 0.69702. Taksir galat T_4 dan nilai perbaikannya. Kunci: Taksiran galat ≈ (0.69702 - 0.70833)/3 = -0.00377; nilai perbaikan ≈ 0.69702 - 0.00377 = 0.69325 (eksak ln 2 ≈ 0.69315).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus pembagi 3 mengasumsikan galat didominasi suku h^2 tanpa galat pembulatan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Pola yang sama diterapkan pada aturan Simpson di Bab 7 Subbab E (pembagi 15). Sumber: Burden &amp; Faires (2011), §4.5 (konsep dasar ekstrapolasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selisih dua taksiran sebagai batas galat yang pasti.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan trapesium pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium pada data yang hanya tersedia di sejumlah titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Tidak ada rumus fungsi</li>
    <li>Tafsiran luas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada data hasil pengukuran diskret dengan jarak seragam h (misalnya laju aliran atau kecepatan tiap selang waktu), aturan trapesium dapat langsung diterapkan tanpa memerlukan rumus fungsi f(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integral ≈ (h/2)*[y_0 + 2(y_1 + ... + y_(n-1)) + y_n]; jika jarak antar titik tidak seragam, jumlahkan luas tiap trapesium individu sum 0.5*(y_(i-1) + y_i)*(x_i - x_(i-1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kecepatan mobil (m/s) tiap 2 detik pada t = 0, 2, 4, 6 adalah 0, 6, 10, 8. Jarak tempuh dengan T_3 (h=2): (2/2)*[0 + 2(6 + 10) + 8] = 1*(0 + 32 + 8) = 40 meter. Latihan: Data debit air (liter/menit) pada t = 0, 5, 10 menit adalah 12, 18, 16. Taksir total volume air dalam 10 menit dengan aturan trapesium. Kunci: (5/2)*[12 + 2(18) + 16] = 2.5 * 64 = 160 liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi data berderau dengan regresi atau spline.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar ke aturan Simpson berderajat lebih tinggi pada Bab 7. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai data berjarak tidak sama dengan rumus trapesium berjarak seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aturan Simpson dan Ketepatannya</h2></summary>

<p><strong>Batas bab:</strong> Aturan Simpson menuntut jumlah subselang genap. Penurunan rumus lewat polinomial penginterpolasi hanya ditampilkan ringkas, tidak dibuktikan penuh.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan aturan Simpson yang menaksir integral dengan busur parabola pada setiap pasangan subselang, lalu menjelaskan mengapa ketepatannya melampaui aturan trapesium.</p>

  <details>
  <summary><h3>A. Gagasan busur parabola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana busur parabola menggantikan garis lurus pada aturan trapesium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik per pasangan</li>
    <li>Parabola melalui tiga titik</li>
    <li>Luas di bawah busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson 1/3 menghampiri fungsi f(x) pada setiap pasang subselang bersebelahan [x_(2k), x_(2k+2)] dengan satu busur parabola (polinom Lagrange derajat 2) yang melalui tiga titik simpul berjarak sama h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu pasang subselang [a, b] dengan c = (a+b)/2 dan h = (b-a)/2: integral_a^b f(x) dx ≈ (h/3)*[f(a) + 4f(c) + f(b)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^2 x^2 dx dengan n = 2 (h = 1): S_2 = (1/3)*[0 + 4(1) + 4] = 8/3 ≈ 2.6667 (tepat sama dengan nilai eksak!). Latihan: Hitung S_2 untuk int_0^2 x^3 dx dengan n = 2 (h = 1). Kunci: S_2 = (1/3)*[0 + 4(1)^3 + 2^3] = (1/3)*(0 + 4 + 8) = 4.0 (tepat sama dengan eksak [x^4/4]_0^2 = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aturan Simpson 1/3 (n genap); aturan Simpson 3/8 (n kelipatan 3) tidak dibahas secara terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan pendekatan garis lurus aturan trapesium (Bab 6) menjadi pendekatan kuadratik. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6 Numerical Integration.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah subselang ganjil sehingga satu subselang tidak mendapat pasangan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Simpson dan bobot 1, 4, 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus Simpson dengan bobot berselang-seling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar langkah h/3</li>
    <li>Bobot 4 pada indeks ganjil</li>
    <li>Bobot 2 pada indeks genap dalam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson komposit S_n membagi [a, b] menjadi n subselang (n wajib genap) selebar h = (b-a)/n dengan pola bobot ujung 1, indeks ganjil 4, dan indeks genap dalam 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_n = (h/3)*[f(x_0) + 4 sum_{ganjil} f(x_i) + 2 sum_{genap, dalam} f(x_i) + f(x_n)], untuk n genap dan h = (b-a)/n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^2 (1/(1+x)) dx dengan n = 4 (h = 0.5): f = [1, 2/3, 1/2, 2/5, 1/3], maka S_4 = (0.5/3)*[1 + 4(2/3 + 2/5) + 2(1/2) + 1/3] = (1/6)*[1 + 4(16/15) + 1 + 1/3] = 1.09926 (eksak ln 3 ≈ 1.09861). Latihan: Hitung S_4 untuk int_1^3 (1/x) dx dengan h = 0.5. Kunci: x = [1, 1.5, 2, 2.5, 3], S_4 = (0.5/3)*[1 + 4(2/3 + 2/5) + 2(1/2) + 1/3] = 1.09926.</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan jumlah subselang n genap; pemakaian n ganjil merupakan kesalahan prosedural (Bab 18 Subbab B).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan dipakai pada perbandingan ketepatan polinomial di Subbab C. Sumber: Burden &amp; Faires (2011), §4.4 Theorem 4.4; Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar bobot 2 dan 4 sehingga hasilnya menyimpang tanpa terlihat jelas.</p>

  </details>

  <details>
  <summary><h3>C. Ketepatan pada polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa aturan Simpson tepat untuk polinomial sampai derajat tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji polinomial derajat satu sampai tiga</li>
    <li>Hasil eksak</li>
    <li>Perbandingan dengan trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat ketepatan (degree of precision) kuadratur adalah pangkat polinomial tertinggi yang diintegralkan secara eksak. Aturan Simpson memiliki derajat ketepatan 3: eksak untuk semua polinomial berderajat &lt;= 3 karena suku galat melibatkan turunan keempat f^(4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena f^(4)(x) = 0 untuk setiap polinomial berderajat &lt;= 3, maka E_S = -[(b-a)h^4 / 180] f^(4)(xi) = 0 secara identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada int_0^2 (x^3 - 3x^2 + 2) dx dengan n = 2 (h = 1), nilai f(0)=2, f(1)=0, f(2)= -2, sehingga S_2 = (1/3)*[2 + 4(0) - 2] = 0 (eksak [x^4/4 - x^3 + 2x]_0^2 = 4 - 8 + 4 = 0). Latihan: Hitung S_2 untuk int_-1^1 x^4 dx (derajat 4) dan bandingkan dengan eksaknya 2/5 = 0.4. Kunci: S_2 = (1/3)*[1 + 4(0) + 1] = 2/3 ≈ 0.6667, tidak eksak (galat = -4/15) karena derajat 4 memiliki f^(4) = 24 != 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji polinomial satu peubah; sifat ortogonal kuadratur Gauss tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan orde O(h^4) Simpson dibanding O(h^2) trapesium. Sumber: Burden &amp; Faires (2011), §4.3-4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa Simpson tepat untuk semua polinomial tanpa batas derajat.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan Simpson dan trapesium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua aturan pada jumlah titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah titik sama</li>
    <li>Selisih galat</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jumlah titik evaluasi fungsi yang sama (n+1 titik), aturan Simpson (orde O(h^4)) menyusutkan galat sebesar faktor 1/16 saat h dibelah dua, sedangkan aturan trapesium (orde O(h^2)) hanya menyusut faktor 1/4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio galat saat n digandakan: E_T(2n)/E_T(n) ≈ 1/4, sedangkan E_S(2n)/E_S(n) ≈ 1/16 (selama f^(4) kontinu dan dominan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 e^x dx (eksak e - 1 ≈ 1.7182818) dengan n = 4: T_4 ≈ 1.72722 (galat -0.00894), sedangkan S_4 ≈ 1.71832 (galat -0.000037, sekitar 240 kali lebih teliti!). Latihan: Jika S_4 untuk fungsi mulus memiliki galat 1.6e-4, perkirakan galat S_8. Kunci: Sekitar 1.6e-4 / 16 = 1.0e-5.</p>
  <h4>Batas Cakupan</h4>
  <p>Keunggulan ini mensyaratkan f memiliki turunan keempat kontinu; jika f tidak mulus, orde Simpson turun.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas perbandingan Bab 6 ke tingkat ketelitian orde tinggi. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan Simpson n = 4 dengan trapesium n = 8 lalu menyimpulkan Simpson lebih buruk.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir galat Simpson dan memperbaiki hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat Simpson dan memperbaiki taksiran dengan selisih dua langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua langkah</li>
    <li>Faktor lima belas</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih antara dua taksiran Simpson S_n dan S_(2n) pada kisi h dan h/2 memberi taksiran galat empiris dan nilai perbaikan berorde O(h^6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_S(2n) ≈ (S_(2n) - S_n) / 15; nilai perbaikan S_perbaikan = S_(2n) + (S_(2n) - S_n) / 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_1^2 (1/x) dx, S_2 = 0.694444 dan S_4 = 0.693254. Taksiran galat S_4 adalah (0.693254 - 0.694444)/15 = -0.0000793, sehingga S_perbaikan ≈ 0.693175 (eksak ln 2 ≈ 0.693147). Latihan: Jika S_4 = 1.718319 dan S_8 = 1.718284 untuk int_0^1 e^x dx, hitung taksiran galat S_8 dan S_perbaikan. Kunci: Taksiran galat ≈ (1.718284 - 1.718319)/15 = -0.0000023; S_perbaikan ≈ 1.7182817.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi orde O(h^4) gagal jika f^(4) tidak kontinu pada selang integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan penaksiran galat trapesium pada Bab 6 Subbab E (pembagi 3 vs 15). Sumber: Burden &amp; Faires (2011), §4.4-4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih dengan lima, bukan lima belas, sehingga koreksinya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>F. Memilih aturan untuk ketelitian yang diminta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara trapesium dan Simpson berdasarkan ketelitian dan usaha hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian yang diminta</li>
    <li>Jumlah titik tersedia</li>
    <li>Kemudahan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan aturan integrasi (Titik Tengah, Trapesium, atau Simpson) ditentukan oleh syarat kelulusan turunan, jumlah titik data (genap/ganjil), dan target toleransi galat epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kemulusan f hingga turunan ke-4. 2. Jika mulus dan n boleh genap, pilih Simpson (n paling kecil untuk target epsilon). 3. Jika hanya ada data diskret ganjil titiknya atau f hanya C^2, pilih Trapesium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menaksir int_0^1 cos(x^2) dx dengan galat &lt; 10^-5, Simpson hanya butuh n = 8, sedangkan Trapesium butuh ratusan subselang. Latihan: Mengapa data pengukuran kecepatan dengan 6 titik (n = 5 subselang) tidak dapat langsung dihitung seluruhnya dengan aturan Simpson 1/3? Kunci: Karena n = 5 ganjil; solusinya memakai Trapesium untuk seluruh selang, atau Simpson untuk 4 subselang pertama ditambah Trapesium pada subselang terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuadratur adaptif otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen pemilihan metode integrasi di Bab 19 dan Bab 21. Sumber: Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Simpson untuk data yang titiknya tidak berjarak sama.</p>

  </details>

  <details>
  <summary><h3>G. Fungsi berpuncak tajam dan batas keberlakuan Simpson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk fungsi yang membuat keunggulan Simpson berkurang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak sempit di dalam selang</li>
    <li>Turunan keempat besar</li>
    <li>Pilihan aturan lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi berpuncak tajam (narrow peak) atau fungsi berosilasi cepat atau tak terdiferensialkan (seperti |x|), turunan keempat f^(4) bernilai sangat besar atau tidak ada, sehingga Simpson pada kisi kasar dapat kalah teliti dari Trapesium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lebar puncak w &lt;&lt; h, kisi seragam dapat melompati puncak seluruhnya; perkecil h hingga h &lt; w/4 atau pecah selang di titik puncak/diskontinuitas turunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/(1 + 100(x - 0.5)^2) pada [0, 1] dengan n = 2 (h = 0.5), nilai di x=0, 0.5, 1 adalah 1/26, 1, 1/26. S_2 = (0.5/3)*(0.0385 + 4 + 0.0385) ≈ 0.6795, jauh meleset dari nilai eksak 0.2747! Latihan: Mengapa int_-1^1 |x| dx lebih tepat dipecah menjadi dua selang [-1, 0] dan [0, 1] sebelum memakai Simpson? Kunci: Karena |x| tidak terdiferensialkan di x = 0, sehingga memecah di x = 0 memulihkan kemulusan C^infinity pada masing-masing subselang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi adaptif maupun kuadratur singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan mengantar analisis batas galat formal pada Bab 8. Sumber: Burden &amp; Faires (2011), §4.4; Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas galat Simpson selalu terpenuhi tanpa memeriksa kemulusan fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Galat Pembulatan dan Galat Pemotongan dalam Integrasi</h2></summary>

<p><strong>Batas bab:</strong> Rumus batas galat dipakai sebagai alat taksir, bukan dibuktikan. Turunan yang muncul dalam rumus diambil nilai maksimumnya pada selang integrasi.</p>

<p><strong>Catatan:</strong> Bab ini memisahkan dua sumber galat pada integrasi numerik, yaitu galat pemotongan yang berasal dari rumus hampiran dan galat pembulatan yang berasal dari penyimpanan angka.</p>

  <details>
  <summary><h3>A. Dua sumber galat pada satu taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan galat pemotongan dan galat pembulatan pada satu perhitungan integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal galat pemotongan</li>
    <li>Asal galat pembulatan</li>
    <li>Arah pengaruh langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total galat numerik integrasi adalah jumlah galat pemotongan E_t (menurun saat h mengecil) dan galat pembulatan E_r (membesar saat jumlah penjumlahan n bertambah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_total = E_t + E_r; untuk n sangat besar, E_r ≈ n * epsilon_m * |f|_rata-rata mulai menyaingi atau melampaui E_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketelitian mesin ~10^-16, saat n = 10^8, E_r dapat mencapai ~10^-8 sementara E_t trapesium masih ~10^-16, sehingga menambah n justru memperburuk hasil. Latihan: Jelaskan mengapa pada kalkulator 6 digit, menghitung T_10000 tidak selalu lebih akurat daripada T_1000. Kunci: Penjumlahan 10.000 suku mengakumulasi galat pembulatan hingga ~10^-3, melampaui penyusutan galat pemotongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis berfokus pada kuadratur Newton-Cotes berlangkah seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan klasifikasi galat Bab 1 dengan aturan integrasi Bab 6-7. Sumber: Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecilan langkah selalu memperkecil galat total.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat trapesium dengan turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas galat trapesium yang memuat turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus batas galat</li>
    <li>Nilai maksimum turunan kedua</li>
    <li>Pengaruh n kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f kontinu pada [a, b] dan f'' kontinu pada (a, b) dengan M_2 = maks_{x in [a,b]} |f''(x)|, maka galat pemotongan aturan trapesium memenuhi batas atas ketat berbasis M_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|E_T| &lt;= M_2 * (b - a)^3 / (12 n^2) = M_2 * (b - a) * h^2 / 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 e^x dx, f''(x) = e^x sehingga M_2 = e^1 ≈ 2.7183. Dengan n = 10, |E_T| &lt;= 2.7183 * 1^3 / (12 * 100) ≈ 0.002265 (galat aktual 0.00143 &lt;= 0.002265). Latihan: Hitung batas atas galat trapesium untuk int_1^2 ln(x) dx dengan n = 4. Kunci: f''(x) = -1/x^2, maka M_2 = maks_{[1,2]} |1/x^2| = 1. Jadi |E_T| &lt;= 1 * 1^3 / (12 * 16) = 1/192 ≈ 0.00521.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila f'' tidak terbatas pada [a, b] (misalnya sqrt(x) di x = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Subbab D untuk mencari n minimum. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6 Theorem 3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan kedua di titik ujung saja, padahal yang diperlukan nilai maksimumnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas galat Simpson dengan turunan keempat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas galat Simpson yang memuat turunan keempat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan keempat</li>
    <li>Pengaruh n pangkat empat</li>
    <li>Perbandingan dengan trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f^(4) kontinu pada [a, b] dengan M_4 = maks_{x in [a,b]} |f^(4)(x)| dan n genap, maka galat pemotongan aturan Simpson memenuhi batas atas berbasis M_4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|E_S| &lt;= M_4 * (b - a)^5 / (180 n^4) = M_4 * (b - a) * h^4 / 180.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 e^x dx, M_4 = e ≈ 2.7183. Dengan n = 4, |E_S| &lt;= 2.7183 * 1^5 / (180 * 256) ≈ 5.90e-5 (galat aktual 3.7e-5). Latihan: Hitung batas atas galat Simpson untuk int_1^2 (1/x) dx dengan n = 4. Kunci: f^(4)(x) = 24/x^5, sehingga M_4 = 24/1^5 = 24. Jadi |E_S| &lt;= 24 * 1^5 / (180 * 256) = 24/46080 = 1/1920 ≈ 5.21e-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan perhitungan turunan keempat f^(4); untuk fungsi sangat rumit, taksiran dua tingkat (Bab 7E) lebih praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab B dan dipakai pada Subbab D. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6 Theorem 3.7; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus batas Simpson untuk n ganjil yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan jumlah subselang dari batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah subselang terkecil yang memenuhi ketelitian yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian pertidaksamaan</li>
    <li>Pembulatan ke atas</li>
    <li>Syarat genap untuk Simpson</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan jumlah subselang minimum n dilakukan dengan menyelesaikan pertidaksamaan batas galat terhadap toleransi epsilon yang diinginkan, lalu membulatkan n ke atas (dan ke bilangan genap untuk Simpson).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trapesium: n &gt;= sqrt(M_2 (b - a)^3 / (12 epsilon)). Simpson: n &gt;= (M_4 (b - a)^5 / (180 epsilon))^(1/4), bulatkan ke bilangan genap terdekat di atasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 e^x dx dengan epsilon = 10^-4: Trapesium butuh n &gt;= sqrt(2.7183 / (12 * 10^-4)) = sqrt(2265.25) ≈ 47.6 -&gt; n = 48. Simpson butuh n &gt;= (2.7183 / (180 * 10^-4))^(1/4) = (151.02)^(1/4) ≈ 3.51 -&gt; n = 4 (genap). Latihan: Tentukan n genap minimum untuk Simpson pada int_0^pi sin(x) dx agar galat &lt;= 10^-4. Kunci: M_4 = maks |sin(x)| = 1, b-a = pi ≈ 3.1416; n &gt;= (pi^5 / (180 * 10^-4))^(1/4) = (306.02 / 0.018)^(1/4) ≈ 11.42 -&gt; n = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghasilkan batas aman terburuk; di praktik jumlah n sebenarnya bisa sedikit lebih kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti prosedur studi kasus Bab 21. Sumber: Strang &amp; Herman (2016), §3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah sehingga batas galat justru terlampaui.</p>

  </details>

  <details>
  <summary><h3>E. Ketika galat pembulatan mendominasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika galat pembulatan menjadi lebih besar daripada galat pemotongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah penjumlahan besar</li>
    <li>Selisih bilangan hampir sama</li>
    <li>Batas praktis langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila setiap evaluasi fungsi f(x_i) mengandung galat pembulatan |delta_i| &lt;= e_r, maka pada aturan trapesium maupun Simpson total akumulasi galat pembulatan pada [a, b] terbatas oleh (b - a)*e_r, kecuali jika pembagian langkah h memicu pembatalan angka di dalam rumus f(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|E_r,kuadratur| &lt;= sum_{i=0}^n |w_i| e_r = (b - a) * e_r (karena bobot kuadratur Newton-Cotes dasar positif dan berjumlah b - a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f(x) dibulatkan hingga e_r = 5e-6 pada [0, 2], maka |E_r| &lt;= 2 * 5e-6 = 1e-5; oleh sebab itu menuntut |E_T| &lt;= 10^-8 dengan menaikkan n menjadi ribuan sia-sia karena galat pembulatan tetap ~10^-5. Latihan: Jika tabel nilai f(x) hanya diketahui sampai 3 angka di belakang koma (e_r = 0.0005) pada [0, 4], berapakah batas galat pembulatan pada integralnya? Kunci: (4 - 0) * 0.0005 = 0.002.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk bobot kuadratur positif; kuadratur derajat sangat tinggi yang memiliki bobot negatif tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan membandingkan kestabilan integrasi dengan sensitivitas turunan di Bab 9-10. Sumber: Burden &amp; Faires (2011), §4.1 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memperhalus langkah setelah hasil berhenti berubah secara berarti.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendekatan Turunan melalui Selisih Terhingga</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada turunan pertama di titik dalam. Turunan orde tinggi hanya disinggung pada satu contoh dan tidak diturunkan rumusnya.</p>

<p><strong>Catatan:</strong> Bab ini menaksir turunan dengan hasil bagi selisih, membandingkan tiga bentuk selisih, dan menjelaskan sumber galat pada masing-masing bentuk.</p>

  <details>
  <summary><h3>A. Turunan sebagai limit hasil bagi selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan definisi turunan dengan taksiran selisih berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi selisih</li>
    <li>Pemilihan h kecil</li>
    <li>Batas pemilihan h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan f'(x_0) didefinisikan sebagai limit [f(x_0 + h) - f(x_0)] / h saat h -&gt; 0. Diferensiasi numerik mengganti limit tersebut dengan nilai langkah terhingga h != 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f'(x_0) ≈ [f(x_0 + h) - f(x_0)] / h untuk h kecil tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^x di x_0 = 0 (eksak f'(0) = 1), dengan h = 0.1 diperoleh (e^0.1 - 1)/0.1 ≈ (1.10517 - 1)/0.1 = 1.0517 (galat 0.0517). Latihan: Taksir f'(1) untuk f(x) = x^3 memakai h = 0.05 dan hitung galatnya terhadap nilai eksak 3. Kunci: [(1.05)^3 - 1]/0.05 = (1.157625 - 1)/0.05 = 3.1525; galat = 0.1525.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan limit analitik, dalam komputasi numerik h tidak boleh diambil terlalu kecil karena pembatalan pembilang.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok turunan numerik (Bab 9-10) yang berakar pada definisi turunan Kalkulus I. Sumber: Burden &amp; Faires (2011), §4.1 Numerical Differentiation; Dawkins, Paul's Online Math Notes (Calculus I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap h yang sangat kecil selalu memberi hasil paling baik.</p>

  </details>

  <details>
  <summary><h3>B. Selisih maju dan selisih mundur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran turunan dengan selisih maju dan mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus maju</li>
    <li>Rumus mundur</li>
    <li>Perbedaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus selisih maju (forward difference) memakai titik x_0 dan x_0 + h (h &gt; 0), sedangkan selisih mundur (backward difference) memakai x_0 - h dan x_0. Keduanya berorde galat pemotongan O(h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih maju: D_+ f(x_0) = [f(x_0 + h) - f(x_0)] / h. Selisih mundur: D_- f(x_0) = [f(x_0) - f(x_0 - h)] / h. Keduanya memiliki galat -(h/2) f''(xi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = ln(x) di x_0 = 2 (eksak 0.5) dengan h = 0.1: D_+ = (ln 2.1 - ln 2)/0.1 ≈ 0.4879 (galat +0.0121), D_- = (ln 2 - ln 1.9)/0.1 ≈ 0.5129 (galat -0.0129). Latihan: Hitung D_+ dan D_- untuk f(x) = x^2 di x_0 = 3 dengan h = 0.2. Kunci: D_+ = (3.2^2 - 9)/0.2 = 6.2; D_- = (9 - 2.8^2)/0.2 = 5.8 (eksak 6.0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya skema dua-titik orde satu; rumus tiga-titik titik ujung tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di tepi kiri dan tepi kanan tabel data pengukuran (Subbab F) serta dibandingkan dengan selisih tengah (Subbab C). Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus maju untuk titik di ujung kanan selang sehingga titik yang diperlukan berada di luar data.</p>

  </details>

  <details>
  <summary><h3>C. Selisih tengah dan keunggulannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selisih tengah lebih teliti daripada selisih satu sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kiri dan kanan</li>
    <li>Penghapusan suku galat</li>
    <li>Orde dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus selisih tengah (central difference) menggunakan dua titik simetris x_0 - h dan x_0 + h. Suku orde h pada ekspansi Taylor saling meniadakan sehingga galat pemotongan menyusut menjadi orde O(h^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>D_0 f(x_0) = [f(x_0 + h) - f(x_0 - h)] / (2h), dengan galat pemotongan -(h^2 / 6) f'''(xi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = ln(x) di x_0 = 2 dengan h = 0.1: D_0 = (ln 2.1 - ln 1.9)/0.2 ≈ (0.741937 - 0.641854)/0.2 = 0.500417 (galat hanya -0.000417, 30 kali lebih teliti dari D_+ dan D_-!). Latihan: Hitung D_0 untuk f(x) = x^3 di x_0 = 1 dengan h = 0.1 dan bandingkan dengan eksak 3. Kunci: (1.1^3 - 0.9^3)/0.2 = (1.331 - 0.729)/0.2 = 3.01 (galat = -0.01, tepat -(0.1^2/6)*6 = -0.01).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan data di kedua sisi x_0 sehingga tidak langsung dipakai di titik ujung selang.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab B dan dianalisis lebih tajam pada Bab 10. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah di titik ujung selang yang salah satu sisinya tidak tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh pemilihan h</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan adanya h terbaik dan menjelaskan mengapa h terlalu kecil merugikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan awal</li>
    <li>Pemburukan karena pembulatan</li>
    <li>Nilai h yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil langkah h mengurangi galat pemotongan (sebanding h pada maju/mundur dan h^2 pada tengah), tetapi memperbesar pembagian oleh h sehingga memperkuat galat pembulatan data sebesar ~e_r / h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat total: |E_maju| &lt;= e_r/h + (h/2) M_2; |E_tengah| &lt;= e_r/h + (h^2/6) M_3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data f dibulatkan hingga e_r = 5e-4, pada h = 0.01 komponen galat pembulatan mencapai 5e-4 / 0.01 = 0.05, yang jauh lebih besar daripada h = 0.1 (5e-3). Latihan: Untuk D_0 f dengan e_r = 10^-4 dan M_3 = 6, bandingkan batas galat total pada h = 0.1 dan h = 0.01. Kunci: h = 0.1 -&gt; 10^-3 + 0.01 = 0.011; h = 0.01 -&gt; 0.01 + 10^-4 = 0.0101.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pengaruh h secara langsung; optimasi h* analitik dibahas di Bab 10 Subbab D-E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi seluruh analisis langkah di Bab 10. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih h sekecil mungkin tanpa memeriksa apakah hasilnya masih membaik.</p>

  </details>

  <details>
  <summary><h3>E. Turunan orde dua secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir turunan kedua dengan selisih tengah orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus selisih kedua</li>
    <li>Pembagi h kuadrat</li>
    <li>Kegunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua f''(x_0) ditaksir melalui rumus selisih tengah tiga titik yang diperoleh dari penjumlahan ekspansi Taylor f(x_0 + h) dan f(x_0 - h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f''(x_0) ≈ [f(x_0 + h) - 2 f(x_0) + f(x_0 - h)] / h^2, dengan galat pemotongan -(h^2 / 12) f^(4)(xi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^x di x_0 = 0 (eksak f''(0) = 1) dengan h = 0.1: (e^0.1 - 2 + e^-0.1)/0.01 ≈ (1.105171 - 2 + 0.904837)/0.01 = 1.00083 (galat -0.00083). Latihan: Taksir f''(2) untuk f(x) = x^3 (eksak 12) dengan h = 0.5. Kunci: (2.5^3 - 2*2^3 + 1.5^3)/0.25 = (15.625 - 16 + 3.375)/0.25 = 3/0.25 = 12 (eksak karena f^(4) = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat sensitif terhadap derau karena penyebutnya h^2; turunan orde tiga ke atas tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus turunan orde satu dan dipakai pada batas galat trapesium jika M_2 ditaksir secara numerik. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan h, bukan h kuadrat, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan taksiran turunan pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju perubahan dari tabel data pengukuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Titik ujung</li>
    <li>Tafsiran laju</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel data pengukuran diskret berjarak h, titik ujung kiri memakai selisih maju, titik dalam memakai selisih tengah, dan titik ujung kanan memakai selisih mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik awal i=0: (y_1 - y_0)/h; titik dalam 0 &lt; i &lt; n: (y_(i+1) - y_(i-1))/(2h); titik akhir i=n: (y_n - y_(n-1))/h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data posisi s(t) (meter) pada t = 0, 2, 4 detik adalah 0, 10, 28. Kecepatan sesaat di t=0 (maju): (10-0)/2 = 5 m/s; di t=2 (tengah): (28-0)/4 = 7 m/s; di t=4 (mundur): (28-10)/2 = 9 m/s. Latihan: Data suhu T (C) pada menit ke 0, 5, 10 adalah 20, 32, 40. Taksir laju pemanasan pada t = 0, 5, dan 10 menit. Kunci: t=0: 2.4 C/menit; t=5: (40-20)/10 = 2.0 C/menit; t=10: (40-32)/5 = 1.6 C/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan jarak antar pengamatan seragam h dan derau pengukuran kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar analisis galat langkah Bab 10. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah di titik ujung sehingga memerlukan data yang tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Langkah dan Galat Pendekatan Turunan</h2></summary>

<p><strong>Batas bab:</strong> Analisis dilakukan lewat tabel galat, bukan lewat penurunan rumus umum. Turunan yang ditinjau dianggap cukup mulus.</p>

<p><strong>Catatan:</strong> Bab ini menelaah hubungan antara lebar langkah dan galat taksiran turunan, termasuk cara membaca orde galat dari tabel hasil hitung.</p>

  <details>
  <summary><h3>A. Membaca orde galat dari tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde galat suatu rumus dengan membandingkan galat pada dua lebar langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggandaan atau pembagian h</li>
    <li>Nisbah galat</li>
    <li>Penentuan pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde galat p suatu rumus turunan dapat diverifikasi secara empiris dari tabel taksiran pada langkah h, h/2, h/4 dengan menghitung rasio pengurangan galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika e(h) ≈ C h^p, maka e(h)/e(h/2) ≈ 2^p; rasio ~2 menandakan O(h) dan rasio ~4 menandakan O(h^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D_+ f(0) untuk e^x, galat pada h=0.2 adalah 0.1070 dan pada h=0.1 adalah 0.0517; rasio 0.1070/0.0517 ≈ 2.07 ≈ 2^1 (O(h)). Pada D_0 f(0), galat h=0.2 adalah 0.00668 dan h=0.1 adalah 0.00167; rasio ≈ 4.00 = 2^2 (O(h^2)). Latihan: Jika selisih galat saat h dibelah dua turun dari 0.024 menjadi 0.006, berapa orde galatnya? Kunci: Rasio 0.024/0.006 = 4 = 2^2, jadi orde galat adalah O(h^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan orde hanya berlaku pada rentang h sebelum galat pembulatan muncul.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan uji orde pada integrasi (Bab 6-7) dan memperdalam Bab 9. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan orde dari satu pasang h yang kebetulan berdekatan.</p>

  </details>

  <details>
  <summary><h3>B. Galat selisih maju secara terperinci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat selisih maju dan memeriksa kesesuaiannya dengan hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku galat seperdua h</li>
    <li>Turunan kedua</li>
    <li>Kesesuaian taksiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi Taylor f(x_0 + h) = f(x_0) + h f'(x_0) + (h^2/2) f''(xi) membuktikan bahwa galat pemotongan selisih maju tepat sama dengan -(h/2) f''(xi) dengan xi di antara x_0 dan x_0 + h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f'(x_0) - [f(x_0 + h) - f(x_0)]/h = -(h/2) f''(xi), sehingga |E_maju| &lt;= (h/2) maks |f''(x)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) di x_0 = 0 dengan h = 0.1, |f''(x)| = |sin(x)| &lt;= sin(0.1) ≈ 0.0998, sehingga batas galat (0.1/2)*0.0998 ≈ 0.0050 (galat aktual |1 - 0.99833| = 0.00167). Latihan: Hitung batas atas galat pemotongan selisih maju untuk f(x) = e^x di x_0 = 0 dengan h = 0.05. Kunci: Pada [0, 0.05], M_2 = e^0.05 ≈ 1.0513, maka |E_maju| &lt;= (0.05/2)*1.0513 ≈ 0.0263.</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan f'' kontinu pada selang [x_0, x_0 + h].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding formal terhadap selisih tengah pada Subbab C. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda galat sehingga arah penyimpangan hasil tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>C. Galat selisih tengah secara terperinci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat selisih tengah dan membandingkannya dengan selisih maju.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku galat seperenam h kuadrat</li>
    <li>Turunan ketiga</li>
    <li>Perbandingan langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengurangkan ekspansi Taylor orde 3 untuk f(x_0 + h) dan f(x_0 - h), suku f(x_0) dan (h^2/2)f''(x_0) saling hapus sehingga galat pemotongan selisih tengah tepat bernilai -(h^2/6) f'''(xi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f'(x_0) - [f(x_0 + h) - f(x_0 - h)]/(2h) = -(h^2/6) f'''(xi), sehingga |E_tengah| &lt;= (h^2/6) maks |f'''(x)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) di x_0 = 0 (f'''(x) = -cos(x), M_3 = 1) dengan h = 0.1, |E_tengah| &lt;= (0.01/6)*1 ≈ 0.00167 (aktual |1 - 0.998334| = 0.001666). Latihan: Hitung batas galat selisih tengah untuk f(x) = e^x di x_0 = 0 dengan h = 0.1 (pakai M_3 = e^0.1 ≈ 1.1052). Kunci: |E_tengah| &lt;= (0.01/6)*1.1052 ≈ 0.00184.</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan f''' kontinu pada [x_0 - h, x_0 + h].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar mengapa selisih tengah lebih akurat daripada selisih maju (Subbab B). Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan kedua pada rumus galat selisih tengah.</p>

  </details>

  <details>
  <summary><h3>D. Memilih h untuk ketelitian yang diminta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan h yang memenuhi toleransi galat taksiran turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian pertidaksamaan</li>
    <li>Pengaruh orde</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ketelitian epsilon diminta dan batas turunan M_2 atau M_3 diketahui (dengan asumsi pembulatan mesin diabaikan), lebar langkah h dipilih agar batas galat pemotongan &lt;= epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih maju: h &lt;= 2*epsilon / M_2. Selisih tengah: h &lt;= sqrt(6*epsilon / M_3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar galat pemotongan taksiran turunan sin(x) di x_0 = 1 memenuhi epsilon = 10^-4 (M_2 &lt;= 1, M_3 &lt;= 1): selisih maju butuh h &lt;= 2e-4, sedangkan selisih tengah cukup h &lt;= sqrt(6e-4) ≈ 0.0245. Latihan: Tentukan h maksimum untuk selisih tengah pada f(x) = cos(x) agar galat pemotongan &lt;= 1.5e-5 (gunakan M_3 = 1). Kunci: h &lt;= sqrt(6 * 1.5e-5 / 1) = sqrt(9e-5) ≈ 0.00949.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku bila h hasil perhitungan masih jauh lebih besar dari batas optimal pembulatan (Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab B-C dan dibatasi oleh Subbab E. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus galat selisih maju untuk menentukan h pada selisih tengah.</p>

  </details>

  <details>
  <summary><h3>E. Batas praktis ketika h terlalu kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa h sangat kecil memberi hasil yang memburuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih bilangan hampir sama</li>
    <li>Kehilangan angka berarti</li>
    <li>Nilai h yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil h di bawah ambang optimal h_opt memicu ledakan galat pembulatan e_r/h akibat pembatalan angka pada f(x_0 + h) - f(x_0). Pada titik optimal h_opt, galat pembulatan dan pemotongan seimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Meminimumkan E(h) = e_r/h + (h/2)M_2 memberi h_opt = sqrt(2 e_r / M_2) untuk selisih maju; untuk selisih tengah, meminimumkan e_r/h + (h^2/6)M_3 memberi h_opt = (3 e_r / M_3)^(1/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aritmetika presisi tunggal/kalkulator dengan e_r ≈ 10^-7 dan M_3 = 1, selisih tengah mencapai ketelitian terbaik di h_opt = (3e-7)^(1/3) ≈ 0.0067; mengecilkan h ke 10^-7 justru membuat galat menjadi 100%! Latihan: Hitung h_opt untuk selisih maju bila e_r = 5e-5 dan M_2 = 1. Kunci: h_opt = sqrt(2 * 5e-5 / 1) = sqrt(10^-4) = 0.01.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai e_r dianggap konstan di sekitar x_0.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan terhubung langsung ke Bab 14 Subbab D (pembatalan angka). Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa h terkecil selalu memberi taksiran terbaik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Interpolasi Polinomial sebagai Penaksir Nilai</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada interpolasi linear dan kuadratik yang dihitung langsung. Rumus pembagi selisih Newton ditampilkan sebagai alat bantu, bukan diturunkan penuh.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan mencocokkan polinomial pada sejumlah titik data agar nilai di antaranya dapat ditaksir, lalu membandingkannya dengan pendekatan Taylor.</p>

  <details>
  <summary><h3>A. Gagasan mencocokkan polinomial pada titik data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa polinomial dipakai untuk menaksir nilai di antara titik data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik data</li>
    <li>Polinomial pencocok</li>
    <li>Penaksiran di antaranya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan n+1 titik data berbeda (x_0, y_0), ..., (x_n, y_n), terdapat tepat satu polinomial P_n(x) berderajat paling tinggi n sehingga P_n(x_i) = y_i untuk semua i = 0, ..., n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk umum P_n(x) = sum_{i=0}^n c_i x^i atau bentuk basis Lagrange P_n(x) = sum_{i=0}^n y_i L_i(x) dengan L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melalui (0, 1) dan (2, 5), terdapat tepat satu polinomial derajat &lt;= 1, yaitu P_1(x) = 1 + 2x. Latihan: Mengapa himpunan titik {(1, 2), (1, 4)} tidak dapat diinterpolasi oleh fungsi polinomial y = P(x)? Kunci: Karena absis x = 1 berulang dengan dua nilai y berbeda (melanggar syarat absis berbeda).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau interpolasi polinomial pada simpul x_i yang berbeda; interpolasi Hermite (dengan turunan) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai Bab 11 yang menjadi dasar integrasi Newton-Cotes dan penaksiran tabel. Sumber: Burden &amp; Faires (2011), §3.1 Interpolation and the Lagrange Polynomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai polinomial berderajat lebih rendah daripada jumlah titik yang harus dicocokkan.</p>

  </details>

  <details>
  <summary><h3>B. Interpolasi linear antara dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai dengan interpolasi linear dan menaksir galatnya secara kasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik terdekat</li>
    <li>Rumus garis</li>
    <li>Taksiran galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear menghubungkan dua titik berurutan (x_0, y_0) dan (x_1, y_1) dengan garis lurus P_1(x), yang galatnya sebanding dengan (x - x_0)(x - x_1) f''(xi)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_1(x) = y_0 + [(y_1 - y_0)/(x_1 - x_0)] * (x - x_0); batas galat |f(x) - P_1(x)| &lt;= (h^2 / 8) maks_{[x_0,x_1]} |f''(t)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui ln(2) ≈ 0.6931 dan ln(3) ≈ 1.0986. Taksiran ln(2.5) adalah P_1(2.5) = 0.6931 + (1.0986 - 0.6931)/(3 - 2) * (2.5 - 2) = 0.89585 (eksak ln 2.5 ≈ 0.91629; galat 0.0204 &lt;= (1/8)*(1/4) = 0.03125). Latihan: Taksir sqrt(2.5) dari titik (2, 1.4142) dan (3, 1.7321) memakai interpolasi linear. Kunci: P_1(2.5) = 1.4142 + (1.7321 - 1.4142)*0.5 = 1.57315 (eksak sqrt(2.5) ≈ 1.58114).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dua titik berdekatan; ekstrapolasi di luar [x_0, x_1] tidak dijamin akurat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan mendasari interpolasi kuadratik pada Subbab C. Sumber: Burden &amp; Faires (2011), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik yang tidak mengapit nilai yang dicari sehingga taksirannya jauh melenceng.</p>

  </details>

  <details>
  <summary><h3>C. Interpolasi kuadratik melalui tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan parabola pada tiga titik dan memakainya menaksir nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik</li>
    <li>Parabola pencocok</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi kuadratik membentuk polinomial derajat paling tinggi 2 melalui tiga titik (x_0, y_0), (x_1, y_1), dan (x_2, y_2) menggunakan bentuk Newton selisih terbagi atau bentuk Lagrange.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk Newton: P_2(x) = b_0 + b_1(x - x_0) + b_2(x - x_0)(x - x_1), dengan b_0 = y_0, b_1 = (y_1 - y_0)/(x_1 - x_0), dan b_2 = [(y_2 - y_1)/(x_2 - x_1) - b_1] / (x_2 - x_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk titik (1, 0), (2, 0.6931), (3, 1.0986) dari f(x) = ln x: b_0 = 0, b_1 = 0.6931, b_2 = (0.4055 - 0.6931)/2 = -0.1438. Maka P_2(2.5) = 0 + 0.6931(1.5) - 0.1438(1.5)(0.5) = 1.03965 - 0.10785 = 0.9318 (lebih dekat ke 0.9163 daripada linear). Latihan: Bentuk P_2(x) melalui (0, 1), (1, 3), (2, 9) dan hitung P_2(1.5). Kunci: b_0 = 1, b_1 = 2, b_2 = (6 - 2)/2 = 2, sehingga P_2(x) = 1 + 2x + 2x(x - 1) = 2x^2 + 1; P_2(1.5) = 5.5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai derajat dua (tiga titik); algoritma umum tabel selisih terbagi orde n disinggung ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan interpolasi dengan busur parabola pada aturan Simpson (Bab 7). Sumber: Burden &amp; Faires (2011), §3.1 &amp; §3.3 Divided Differences.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun persamaan dari titik yang salah urut sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan interpolasi dengan pendekatan Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan titik acuan antara interpolasi dan deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taylor memusat di satu titik</li>
    <li>Interpolasi mencocokkan banyak titik</li>
    <li>Pilihan pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor berpusat di satu titik x_0 memakai nilai fungsi dan turunan di x_0 (sangat teliti dekat x_0 tetapi buruk di jauh x_0), sedangkan polinomial interpolasi mencocokkan nilai fungsi di beberapa titik berbeda pada selang [a, b] tanpa butuh turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa Taylor: (x - x_0)^(n+1) f^(n+1)(xi)/(n+1)!; Sisa Interpolasi: prod_{i=0}^n (x - x_i) * f^(n+1)(xi)/(n+1)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1] untuk f(x) = e^x, P_1 Taylor di x_0 = 0 memberi 1 + x (galat di x=1 adalah e - 2 ≈ 0.718), sedangkan interpolasi linear di x=0 dan x=1 memberi 1 + (e-1)x (galat maksimum di tengah ≈ 0.21). Latihan: Mengapa untuk menghampiri f(x) di seluruh [0, 2] dari data tabel eksperimen, interpolasi lebih sesuai daripada deret Taylor di x = 0? Kunci: Karena data eksperimen tidak menyediakan turunan eksak di x = 0 dan interpolasi mendistribusikan galat merata di antara titik simpul pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polinomial Chebyshev yang meminimumkan faktor perkalian simpul.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 32 (Deret Taylor) dengan Bab 11 Buku 33. Sumber: Burden &amp; Faires (2011), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret Taylor ketika yang tersedia hanya tabel data tanpa turunan.</p>

  </details>

  <details>
  <summary><h3>E. Bahaya polinomial berderajat tinggi pada data berderau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala ayunan pada interpolasi berderajat tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ayunan di antara titik</li>
    <li>Data berderau</li>
    <li>Derajat rendah lebih aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fenomena Runge terjadi ketika interpolasi polinomial berderajat tinggi pada titik berjarak seragam menghasilkan osilasi liar di dekat ujung selang, dan pada data berderau polinomial tinggi akan mencocokkan derau alih-alih pola utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika data berjumlah banyak atau berderau, hindari P_n dengan n besar; gunakan interpolasi sepotong-sepotong berderajat rendah (linear/kuadratik lokal) pada titik terdekat di sekitar x target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fungsi Runge f(x) = 1/(1 + 25x^2) di [-1, 1], interpolasi derajat 10 pada 11 titik seragam menghasilkan nilai P_10(0.9) ≈ 1.97 padahal f(0.9) ≈ 0.047! Latihan: Jika tersedia 8 titik pengukuran suhu yang mengandung derau plus-minus 0.5 C dan Anda ingin menaksir suhu di antara titik ke-4 dan ke-5, strategi mana yang lebih aman: polinomial derajat 7 atau interpolasi linear/kuadratik lokal? Kunci: Interpolasi linear/kuadratik lokal pada titik terdekat karena menghindari ayunan Runge dan amplifikasi derau.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi spline kubik maupun regresi kuadrat terkecil (cakupan Statistika/Aljabar Linear).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan praktis utama sebelum menerapkan tabel fungsi di Subbab F. Sumber: Burden &amp; Faires (2011), §3.1 &amp; §3.5 (fenomena Runge pada simpul seragam).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan derajat polinomial setiap kali data bertambah tanpa memeriksa ayunannya.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan interpolasi pada tabel fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai fungsi dari tabel dengan interpolasi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai yang dicari di antara dua baris</li>
    <li>Pemilihan dua atau tiga titik</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam menggunakan tabel fungsi (seperti tabel trigonometri, logaritma, atau uap termodinamika), pilih 2 atau 3 titik tabel terdekat yang mengapit nilai x yang dicari untuk meminimalkan suku galat (x - x_0)...(x - x_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari selang tabel [x_k, x_(k+1)] yang memuat x. 2. Untuk interpolasi kuadratik, pilih x_k-1, x_k, x_(k+1) sehingga x dekat ke tengah tiga titik. 3. Hitung P_1(x) atau P_2(x) dan cek kewajaran terhadap nilai tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaksir sin(0.25) dari tabel sin(0.2)=0.1987, sin(0.3)=0.2955, sin(0.4)=0.3894: interpolasi linear pada 0.2 dan 0.3 memberi 0.2471 (eksak 0.2474), kuadratik pada 0.2, 0.3, 0.4 memberi 0.2475. Latihan: Taksir e^0.15 dengan interpolasi linear dari e^0.1 ≈ 1.1052 dan e^0.2 ≈ 1.2214, lalu bandingkan dengan e^0.15 ≈ 1.1618. Kunci: P_1(0.15) = (1.1052 + 1.2214)/2 = 1.1633 (galat -0.0015).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi invers untuk mencari x dari nilai y diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan dipakai kembali pada soal terpadu Bab 17. Sumber: Burden &amp; Faires (2011), §3.1 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik yang berjauhan sehingga taksirannya menyimpang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penyelesaian Numerik PDB Orde Satu (Pendahuluan Euler)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan orde satu dengan nilai awal yang diketahui. Penyelesaian bentuk tertutup dan metode orde tinggi tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan Euler untuk persamaan diferensial orde satu, yaitu penelusuran solusi langkah demi langkah mengikuti kemiringan yang diberikan persamaan.</p>

  <details>
  <summary><h3>A. Masalah nilai awal dan medan kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca masalah nilai awal dan menghubungkannya dengan medan kemiringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan y' = f(x, y)</li>
    <li>Nilai awal</li>
    <li>Arah kemiringan di tiap titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal (IVP) orde satu berbentuk y' = f(t, y) dengan syarat awal y(t_0) = y_0. Medan kemiringan (direction field) memetakan kemiringan f(t, y) pada tiap titik bidang (t, y) yang menyinggung kurva solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IVP: dy/dt = f(t, y), y(t_0) = y_0 pada selang [t_0, T]. Kemiringan garis singgung di (t_i, y_i) adalah m_i = f(t_i, y_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = t + y dengan y(0) = 1, kemiringan awal di (0, 1) adalah f(0, 1) = 0 + 1 = 1, sehingga garis singgung lokal bergerak naik dengan gradien 1. Latihan: Tentukan kemiringan awal di (1, 2) untuk IVP y' = y^2 - 2t dengan y(1) = 2. Kunci: f(1, 2) = 2^2 - 2(1) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada satu PDB orde satu skalar; sistem PDB dan metode Runge-Kutta masuk Buku 35-37.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok PDB numerik dan mengantar buku lanjutan Buku 35. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.2 Direction Fields and Numerical Methods; Burden &amp; Faires (2011), §5.1-5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai awal sehingga solusi yang ditelusuri tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Langkah Euler dan tabel iterasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah Euler dan menyusun tabel iterasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar langkah h</li>
    <li>Perbaruan y</li>
    <li>Tabel x dan y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Euler menaksir kurva solusi y(t) secara bertahap pada kisi t_i = t_0 + i*h dengan mengikuti garis singgung lokal sepanjang langkah h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y_(i+1) = y_i + h * f(t_i, y_i), t_(i+1) = t_i + h, untuk i = 0, 1, ..., N - 1 dengan h = (T - t_0)/N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = y, y(0) = 1 dengan h = 0.5 menuju t = 1: i=0 -&gt; y_1 = 1 + 0.5*(1) = 1.5; i=1 -&gt; y_2 = 1.5 + 0.5*(1.5) = 2.25 (eksak e^1 ≈ 2.7183). Latihan: Hitung y(0.4) dengan metode Euler untuk y' = t + y, y(0) = 1 memakai h = 0.2 (dua langkah). Kunci: y_1 = 1 + 0.2*(0 + 1) = 1.2 di t_1 = 0.2; y_2 = 1.2 + 0.2*(0.2 + 1.2) = 1.48 di t_2 = 0.4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya metode Euler eksplisit (maju); metode Euler implisit dan Heun tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung medan kemiringan Subbab A dan diuji galatnya pada Subbab C. Sumber: Strang &amp; Herman (2016), §4.2; Burden &amp; Faires (2011), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kemiringan di titik baru untuk memajukan nilai di titik lama.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur galat Euler terhadap solusi eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil Euler dengan solusi eksak dan menghitung galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksak pembanding</li>
    <li>Galat di titik akhir</li>
    <li>Pengaruh h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Euler memiliki galat pemotongan lokal O(h^2) per langkah, tetapi karena melangkah sebanyak N = (T - t_0)/h kali, galat pemotongan global di titik akhir T berorde O(h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat global di t_i: |y(t_i) - y_i| &lt;= [h * M / (2L)] * (e^(L(t_i - t_0)) - 1), dengan M = maks |y''(t)| dan L konstanta Lipschitz |df/dy|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = y, y(0) = 1 di t = 1 (eksak 2.7183): h=0.5 memberi y_2 = 2.25 (galat 0.4683), h=0.25 memberi y_4 = 1.25^4 = 2.4414 (galat 0.2769, hampir setengahnya!). Latihan: Jika galat Euler pada h = 0.1 di t = 1 adalah 0.129, perkirakan galat pada h = 0.05. Kunci: Karena orde global O(h), memperkecil h menjadi setengahnya menyusutkan galat kira-kira menjadi setengahnya, sekitar 0.065.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian rumus eksponensial penuh Burden &amp; Faires hanya dirujuk tanpa derivasi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa Euler lebih lambat menyusut dibanding Trapesium/Simpson. Sumber: Burden &amp; Faires (2011), §5.2 Theorem 5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.</p>

  </details>

  <details>
  <summary><h3>D. Euler selalu menaksir terlalu rendah pada fungsi cekung ke atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arah penyimpangan Euler pada solusi yang cekung ke atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan di awal langkah</li>
    <li>Solusi sebenarnya makin menanjak</li>
    <li>Arah galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena metode Euler mengikuti garis singgung di awal tiap langkah, bila kurva solusi eksak cekung ke atas (y'' &gt; 0) garis singgung selalu berada di bawah kurva sehingga Euler menaksir terlalu rendah (underestimate); sebaliknya bila cekung ke bawah (y'' &lt; 0), Euler menaksir terlalu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa Taylor satu langkah: y(t_i + h) - [y(t_i) + h y'(t_i)] = (h^2/2) y''(xi). Tanda y'' menentukan apakah taksiran di bawah (&gt; 0) atau di atas (&lt; 0) kurva eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = y, y(0) = 1, y'' = y' = y &gt; 0 (cekung ke atas), sehingga hasil Euler 2.25 selalu di bawah eksak 2.7183. Latihan: Untuk model pendinginan y' = -0.5(y - 20) dengan y(0) = 80, apakah metode Euler menaksir terlalu rendah atau terlalu tinggi pada langkah pertama? Kunci: y'(0) = -30, dan y'' = -0.5 y' = +15 &gt; 0 (cekung ke atas), sehingga metode Euler menaksir terlalu rendah (y_1 &lt; y(h)).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada selang di mana kecekungan y'' tidak berganti tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan arah galat geometris Euler sebelum membahas batas pengecilan langkah di Subbab E. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat Euler selalu positif tanpa memeriksa kecekungan solusi.</p>

  </details>

  <details>
  <summary><h3>E. Memperkecil langkah dan batas praktisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan langkah yang memadai dan mengenali batas praktisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah langkah</li>
    <li>Perbaikan galat</li>
    <li>Kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena galat global Euler hanya O(h), menuntut ketelitian 10^-4 memerlukan ribuan hingga puluhan ribu langkah, yang menaikkan biaya hitung dan risiko akumulasi galat pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah langkah N = (T - t_0)/h berbanding terbalik dengan h; untuk toleransi kecil, metode orde lebih tinggi (seperti Runge-Kutta orde 4 berorde O(h^4)) jauh lebih efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = y, y(0) = 1 di t = 1 agar galat &lt; 0.001, Euler butuh h ≈ 0.0007 (lebih dari 1.400 langkah!). Latihan: Jika 10 langkah Euler (h = 0.1) memberi galat 0.13, kira-kira berapa langkah yang dibutuhkan Euler untuk menekan galat di bawah 0.0013? Kunci: Galat perlu turun 100 kali lipat, sehingga h harus 100 kali lebih kecil (h ≈ 0.001), membutuhkan sekitar 1.000 langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan metode Runge-Kutta dan metode implisit diserahkan ke lanjutan PDB (Buku 35-37).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar ke kestabilan langkah di Bab 13. Sumber: Burden &amp; Faires (2011), §5.2 &amp; §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih h sangat kecil tanpa mempertimbangkan penumpukan galat pembulatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kestabilan, Divergensi, dan Pengendalian Iterasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat gejala dan pengendalian praktis. Analisis kestabilan formal dengan bilangan kompleks berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membahas keadaan ketika iterasi numerik menghasilkan nilai yang makin jauh dari solusi, beserta cara mengenali dan mengendalikannya.</p>

  <details>
  <summary><h3>A. Tanda-tanda divergensi pada iterasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala divergensi dari tabel iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai membesar</li>
    <li>Tanda berganti-ganti</li>
    <li>Selisih antar langkah membesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi dikatakan divergen apabila selisih antarlangkah |x_(n+1) - x_n| tidak menuju nol, nilai iterat membesar tak terbatas, atau berosilasi dengan amplitudo membesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau rasio R_n = |x_(n+1) - x_n| / |x_n - x_(n-1)|; jika R_n &gt;= 1 secara konsisten atau |x_n| melampaui batas wajar M_batas, hentikan iterasi sebagai divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada iterasi titik tetap x_(n+1) = x_n^2 - 2 dari x_0 = 3: x_1 = 7, x_2 = 47, x_3 = 2207; rasio membesar cepat sehingga divergen. Latihan: Periksa tanda divergensi pada barisan 1.0, 1.5, 0.75, 2.25, -0.75, 4.5. Kunci: Amplitudo selisih (0.5, 0.75, 1.5, 3.0, 5.25) membesar tiap langkah (rasio &gt; 1), menandakan divergensi berosilasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau deteksi numerik praktis tanpa analisis ruang Banach.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengamatan kegagalan di Bab 2-5 dan Bab 12. Sumber: Burden &amp; Faires (2011), §2.2 &amp; §5.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai yang berganti tanda sebagai osilasi solusi, bukan gejala divergensi.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh langkah terhadap kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa langkah terlalu besar merusak hasil meskipun metodenya benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas langkah</li>
    <li>Contoh h kecil dan besar</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode Euler eksplisit untuk persamaan uji y' = lambda y (lambda &lt; 0), faktor penguatan per langkah adalah (1 + h*lambda). Agar solusi numerik meluruh seperti solusi eksak (stabil mutlak), wajib dipenuhi |1 + h*lambda| &lt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y_(n+1) = (1 + h*lambda) y_n; syarat kestabilan mutlak untuk lambda &lt; 0 adalah 0 &lt; h &lt;= 2 / |lambda| (dan bebas osilasi jika h &lt;= 1 / |lambda|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = -10 y, y(0) = 1: jika h = 0.25, maka 1 + h*lambda = 1 - 2.5 = -1.5, sehingga y_1 = -1.5, y_2 = +2.25, y_3 = -3.375 (meledak berosilasi!); kestabilan menuntut h &lt;= 2/10 = 0.2. Latihan: Tentukan batas maksimum h agar metode Euler pada y' = -4 y stabil (dan batas agar tidak berosilasi). Kunci: Stabil jika h &lt;= 2/4 = 0.5; bebas osilasi jika h &lt;= 1/4 = 0.25.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis persamaan uji linear skalar; sistem kaku (stiff systems) dibahas pada cabang PDB lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12 (Euler) dengan persamaan laju besar pada Subbab C. Sumber: Burden &amp; Faires (2011), §5.10-5.11 (Stiff Differential Equations &amp; Stability).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode Euler selalu buruk padahal yang salah adalah pilihan langkah.</p>

  </details>

  <details>
  <summary><h3>C. Kestabilan pada persamaan dengan laju besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa persamaan dengan laju besar menuntut langkah sangat kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien laju</li>
    <li>Kebutuhan langkah</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dengan laju peluruhan sangat besar (|lambda| besar, dikenal sebagai gejala kekakuan/stiffness ringan) memaksa metode eksplisit memakai langkah h yang amat kecil demi kestabilan meskipun kurva solusinya sudah mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas langkah kestabilan h &lt; 2/|lambda| menentukan ukuran h maksimum terlepas dari kehalusan solusi di daerah tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y' = -50 y + 50, y(0) = 2 (solusi eksak 1 + e^(-50t) cepat menuju 1 setelah t = 0.2), metode Euler eksplisit tetap mewajibkan h &lt; 2/50 = 0.04 di seluruh selang [0, 10] agar tidak meledak. Latihan: Untuk y' = -100 y, apa yang terjadi pada Euler dengan h = 0.03? Kunci: Faktor penguatan 1 + 0.03(-100) = -2; karena |-2| &gt; 1, solusi numerik berosilasi dan meledak tak terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode implisit (Backward Euler) hanya disebut sebagai solusi konseptual tanpa pengembangan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab B untuk kasus laju peluruhan cepat. Sumber: Burden &amp; Faires (2011), §5.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langkah yang sama untuk semua persamaan tanpa memeriksa koefisiennya.</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian iterasi dengan pemeriksaan mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemeriksaan mandiri pada iterasi yang dijalankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua langkah</li>
    <li>Pemeriksaan tanda</li>
    <li>Penghentian dini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian iterasi mandiri menggabungkan pemeriksaan batas langkah, pemeriksaan tanda/domain, dan pengawasan nilai sisa pada setiap iterasi sebelum hasil diteruskan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di setiap langkah n: (1) Cek nilai terdefinisi/bukan NaN; (2) Cek batas langkah maksimum; (3) Cek apakah sisa |f(x_n)| atau perbedaan antar kisi h vs h/2 menurun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mencari akar ln(x) + x - 2 = 0 dengan Newton dari x_0 = 0.5, jika langkah Newton menghasilkan x_1 &lt;= 0 (di luar domain ln x), pengendali otomatis memotong langkah (damping) ke 0.25 agar tetap positif. Latihan: Sebutkan dua pemeriksaan mandiri yang wajib dipasang pada loop metode Newton untuk f(x) = sqrt(x) - 2. Kunci: (1) Pastikan x_n &gt;= 0 agar sqrt(x_n) terdefinisi real; (2) pastikan |f'(x_n)| = |1/(2 sqrt(x_n))| tidak nol/sangat kecil serta n &lt;= N_maks.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan sebagai pseudocode logika matematis, bukan implementasi bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyusunan prosedur pengendalian terstruktur pada Subbab F. Sumber: Burden &amp; Faires (2011), §2.1-2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan iterasi setelah hasilnya jelas tidak wajar.</p>

  </details>

  <details>
  <summary><h3>E. Divergensi pada iterasi akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali divergensi pada metode akar dan membedakannya dari divergensi PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan menjauh</li>
    <li>Nilai fungsi membesar</li>
    <li>Perbaikan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi pada iterasi akar terjadi ketika |g'(p)| &gt; 1 pada titik tetap, garis singgung Newton hampir mendatar di titik ekstrem, atau tebakan masuk ke daerah cekung/kelengkungan yang menolak akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pada iterasi akar |f(x_(n+1))| &gt; 2 |f(x_n)| berturut-turut 3 kali, hentikan metode terbuka dan kembali ke pengapitan selang [a, b] (Bagi Dua).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Iterasi Newton pada f(x) = x e^(-x^2) = 0 (akar p = 0) dari x_0 = 1: f'(1) = e^-1 (1 - 2) = -e^-1, sehingga x_1 = 1 - 1/(-1) = 2; lalu x_2 = 2 - 2/(1 - 8) ≈ 2.286, terus menjauh menuju takhingga! Latihan: Mengapa x_0 = 0.8 pada f(x) = x e^(-x^2) menyimpang sedangkan x_0 = 0.3 konvergen ke 0? Kunci: Titik puncak fungsi berada di x = 1/sqrt(2) ≈ 0.707; di sebelah kanan puncak (x_0 = 0.8), garis singgung memotong sumbu-x ke arah kanan menjauhi 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fraktal Newton pada bidang kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kegagalan Bab 3-4 dengan konsep kestabilan umum Bab 13. Sumber: Burden &amp; Faires (2011), §2.2-2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan divergensi PDB dengan divergensi iterasi akar karena keduanya berganti tanda.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun prosedur pengendalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur kerja yang mencegah hasil menyesatkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan langkah awal</li>
    <li>Pemeriksaan hasil</li>
    <li>Pencatatan batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur pengendalian adalah daftar syarat awal, pemantau selama iterasi, dan mekanisme cadangan (fallback) yang ditetapkan sebelum perhitungan dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan N_maks, tol_x, tol_f, dan domain valid. 2. Jalankan pemantau rasio penyusutan setiap langkah. 3. Aktifkan metode aman (Bagi Dua / pengecilan h) jika penyusutan gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mencari akar pada [0, 2], jalankan maksimum 20 langkah Newton dengan syarat x_n in [0, 2]; jika keluar selang, otomatis ganti ke Bagi Dua pada [0, 2]. Latihan: Rancang 3 aturan pengendalian untuk menghitung int_0^2 f(x) dx dengan Simpson adaptif sederhana. Kunci: (1) Pastikan n genap; (2) bandingkan S_(2n) dengan S_n lewat |S_(2n) - S_n|/15 &lt;= tol; (3) batasi n_maks agar pembulatan tidak mendominasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat kerangka prosedural matematis tanpa kode pustaka perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar analisis propagasi galat Bab 14. Sumber: Burden &amp; Faires (2011), §2.1-2.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil iterasi tanpa pernah membandingkannya dengan langkah lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Propagasi Galat dalam Rangkaian Perhitungan</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan galat memakai pendekatan diferensial orde pertama. Penjalaran galat pada rangkaian panjang dengan korelasi antar masukan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini membahas bagaimana galat pada besaran masukan menjalar ke hasil akhir, dan operasi mana yang paling memperbesar galat itu.</p>

  <details>
  <summary><h3>A. Diferensial sebagai alat taksir galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai diferensial untuk menaksir galat hasil perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dy = f'(x) dx</li>
    <li>Tafsiran galat masukan</li>
    <li>Batas galat hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika besaran x memiliki ketidakpastian kecil dx = Delta_x, maka propagasi galat pada fungsi terdiferensialkan y = f(x) ditaksir oleh diferensial linear Delta_y ≈ |f'(x)| Delta_x (dan untuk multivariabel sum |df/dx_i| Delta_x_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Delta_f ≈ |f'(x)| Delta_x; galat relatif: Delta_f / |f| ≈ |x f'(x) / f(x)| * (Delta_x / |x|), dengan kappa = |x f'(x)/f(x)| sebagai bilangan kondisi lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jari-jari r = 10 cm diukur dengan galat Delta_r = 0.1 cm (1%), luas lingkaran A = pi r^2 memiliki Delta_A ≈ 2 pi r Delta_r = 2 pi (10)(0.1) = 2 pi ≈ 6.28 cm^2 (galat relatif 2%). Latihan: Taksir galat mutlak dan relatif pada sin(x) jika x = pi/3 radian diukur dengan Delta_x = 0.01 radian. Kunci: Delta_sin ≈ |cos(pi/3)|*0.01 = 0.5*0.01 = 0.005; galat relatif ≈ 0.005 / 0.8660 ≈ 0.00577 (0.58%).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan orde satu mengasumsikan Delta_x cukup kecil sehingga suku kuadratik diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep diferensial dari Kalkulus I untuk analisis galat numerik. Sumber: Burden &amp; Faires (2011), §1.2; Strang &amp; Herman, Calculus Volume 1 (OpenStax, 2016), §4.2 Linear Approximations and Differentials.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan galat masukan dengan turunan yang salah tanda sehingga batasnya kurang.</p>

  </details>

  <details>
  <summary><h3>B. Penjalaran pada penjumlahan dan perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat hasil penjumlahan dan perkalian dari galat masukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat mutlak pada penjumlahan</li>
    <li>Galat relatif pada perkalian</li>
    <li>Penambahan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penjumlahan z = x + y, galat mutlak menjumlah (Delta_z = Delta_x + Delta_y), sedangkan pada perkalian z = x * y, galat relatif menjumlah (Delta_z/|z| ≈ Delta_x/|x| + Delta_y/|y|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penjumlahan/pengurangan: Delta_(x +/- y) &lt;= Delta_x + Delta_y. Perkalian: Delta_(x*y) / |x*y| &lt;= Delta_x/|x| + Delta_y/|y|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika x = 5.0 plus-minus 0.1 (2%) dan y = 4.0 plus-minus 0.1 (2.5%), maka x + y = 9.0 plus-minus 0.2 (2.2%), sedangkan x * y = 20.0 dengan galat relatif 2% + 2.5% = 4.5% (plus-minus 0.9). Latihan: Hitung hasil beserta batas galat mutlak untuk (12.0 plus-minus 0.2) * (3.0 plus-minus 0.1). Kunci: Nilai = 36.0; galat relatif = 0.2/12 + 0.1/3 = 1/60 + 1/30 = 0.05 (5%); galat mutlak = 0.05 * 36 = 1.8, jadi 36.0 plus-minus 1.8.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas batas atas terburuk deterministik, bukan kombinasi kuadratik acak (akar jumlah kuadrat) dari Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan mendasari pembagian serta pemangkatan di Subbab C. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat relatif pada penjumlahan, padahal yang dijumlahkan galat mutlaknya.</p>

  </details>

  <details>
  <summary><h3>C. Penjalaran pada pembagian dan pemangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat hasil pembagian dan pemangkatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif pembagian</li>
    <li>Pengaruh pangkat</li>
    <li>Contoh hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembagian z = x / y (y != 0), galat relatif juga menjumlah seperti perkalian; pada pemangkatan z = x^k, galat relatif dikalikan dengan |k|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian: Delta_(x/y) / |x/y| &lt;= Delta_x/|x| + Delta_y/|y|. Pemangkatan: Delta_(x^k) / |x^k| ≈ |k| * (Delta_x/|x|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Volume kubus V = s^3 dengan sisi s = 2.00 plus-minus 0.02 cm (galat relatif 1%) memiliki galat relatif volume 3 * 1% = 3%, sehingga V = 8.00 plus-minus 0.24 cm^3. Latihan: Jika massa m = 100 plus-minus 1 g dan volume V = 20.0 plus-minus 0.4 cm^3, hitung massa jenis rho = m/V beserta batas galatnya. Kunci: rho = 5.0 g/cm^3; galat relatif = 1% + 2% = 3%; galat mutlak = 0.03 * 5 = 0.15, jadi 5.00 plus-minus 0.15 g/cm^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian dengan bilangan sangat mendekati nol di luar rentang toleransi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi operasi aritmetika dasar dari Subbab B dan dipakai pada studi kasus Subbab F. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan galat relatif pada pembilang karena hanya memeriksa penyebut.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya pengurangan bilangan hampir sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengurangan dapat merusak ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan angka berarti</li>
    <li>Pembesaran galat relatif</li>
    <li>Contoh hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatalan angka signifikan (catastrophic cancellation) terjadi ketika dua bilangan hampir sama x ≈ y dikurangkan: digit depan yang sama saling hapus, menyisakan galat pembulatan lama sebagai digit utama selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk z = x - y dengan x ≈ y, galat relatif menjadi (Delta_x + Delta_y) / |x - y|, yang meledak besar saat |x - y| kecil. Atasi dengan penulisan ulang aljabar (rasionalisasi akar, identitas trigonometri, atau deret Taylor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam aritmetika 4 digit, 1 - cos(0.01) dengan cos(0.01) ≈ 0.99995 dibulatkan ke 1.000 memberi 1 - 1.000 = 0 (galat relatif 100%!), sedangkan bentuk 2 sin^2(0.005) ≈ 2*(0.005)^2 = 5.000e-5 akurat 4 digit! Latihan: Ubah bentuk sqrt(x^2 + 1) - x untuk x = 1000 agar terhindar dari pembatalan angka. Kunci: Kalikan sekawan menjadi 1 / (sqrt(x^2 + 1) + x); untuk x = 1000 hasilnya ≈ 1 / 2000.0005 ≈ 4.999999e-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada manipulasi aljabar analitik sebelum evaluasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena kehilangan digit pada rumus akar kuadrat dan selisih turunan Bab 10 Subbab E. Sumber: Burden &amp; Faires (2011), §1.2 (Nested Multiplication &amp; Cancellation).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurangan selalu aman karena bilangannya kecil.</p>

  </details>

  <details>
  <summary><h3>E. Menjaga ketelitian pada rangkaian perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkaian perhitungan yang tidak memperbesar galat secara berlebihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan operasi</li>
    <li>Penataan rumus</li>
    <li>Pemeriksaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga ketelitian dalam rangkaian perhitungan panjang dilakukan dengan menyimpan digit ekstra (guard digits) pada langkah antara, menyederhanakan ekspresi untuk mencegah pembatalan, dan membulatkan hanya pada hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika target ketelitian akhir t angka signifikan dan rangkaian memiliki banyak tahap, pertahankan paling sedikit t + 2 hingga t + 4 angka signifikan pada semua nilai antara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung x_2 pada metode sekan atau rumus kuadrat dengan membulatkan nilai antara ke 2 desimal sering mengubah hasil akhir hingga 20%, sedangkan menyimpan 6 desimal lalu membulatkan ke 2 desimal di akhir menjaga akurasi penuh. Latihan: Hitung (1.2345 + 2.3456) * 0.4321 dengan (a) pembulatan antara 2 desimal dan (b) penuh lalu dibulatkan ke 2 desimal di akhir. Kunci: (a) (1.23+2.35)*0.43 = 3.58*0.43 = 1.54; (b) 3.5801*0.4321 = 1.54696 -&gt; 1.55.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjumlahan Kahan secara algoritmik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman kerja hitung untuk seluruh bab latihan (Bab 16-21). Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menata ulang rumus tanpa memeriksa apakah hasil akhirnya masih memenuhi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>F. Menaksir galat hasil bagi dua besaran terukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hasil bagi dua besaran terukur dan menafsirkan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif pembilang dan penyebut</li>
    <li>Pembesaran oleh penyebut kecil</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan terpadu aturan propagasi pada hasil bagi dua besaran terukur atau terhitung memadukan batas galat masing-masing komponen untuk melaporkan interval ketidakpastian hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk Q = A / B dengan A = A_0 plus-minus Delta_A dan B = B_0 plus-minus Delta_B: Delta_Q = |Q_0| * (Delta_A/|A_0| + Delta_B/|B_0|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kecepatan rata-rata v = s/t dengan s = 100.0 plus-minus 0.5 m dan t = 12.5 plus-minus 0.2 s: v_0 = 8.00 m/s, galat relatif = 0.005 + 0.016 = 0.021 (2.1%), sehingga v = 8.00 plus-minus 0.17 m/s. Latihan: Taksir hambatan R = V/I beserta batas galatnya jika V = 12.0 plus-minus 0.3 V dan I = 2.00 plus-minus 0.05 A. Kunci: R_0 = 6.00 ohm; galat relatif = 0.3/12 + 0.05/2 = 0.025 + 0.025 = 0.05 (5%); R = 6.00 plus-minus 0.30 ohm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dua besaran saling bebas tanpa korelasi antar galat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan mengantar ke pertimbangan pemilihan metode analitik vs numerik di Bab 15. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat mutlak pada pembagian, padahal yang dijumlahkan galat relatifnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kapan Metode Analitik Lebih Baik daripada Numerik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pertimbangan praktis dan tidak menetapkan aturan mutlak. Kedua cara dianggap saling melengkapi, bukan saling menggantikan.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan penyelesaian analitik dan numerik, lalu memberi patokan memilih di antara keduanya untuk pekerjaan nyata.</p>

  <details>
  <summary><h3>A. Nilai hasil eksak yang tidak dapat digantikan hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan hasil eksak yang tidak dimiliki hampiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk tertutup</li>
    <li>Keberlakuan umum</li>
    <li>Kemungkinan analisis lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi analitik (eksak) mengungkap ketergantungan parameter secara simbolik, perilaku asimtotik saat t -&gt; infinity, dan sifat kualitatif (seperti simetri atau kekekalan), yang tidak dapat digantikan oleh satu titik angka hampiran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila persamaan memiliki solusi bentuk tertutup (misalnya akar kuadrat, substitusi integral, atau PDB terpisahkan), turunkan bentuk simboliknya terlebih dahulu sebelum substitusi angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solusi eksak y(t) = y_0 e^(-kt) langsung memperlihatkan waktu paruh t_(1/2) = (ln 2)/k untuk segala k &gt; 0, sedangkan tabel Euler hanya memberi angka untuk satu nilai k dan y_0 tertentu. Latihan: Mengapa solusi eksak akar a x^2 + b x + c = 0 lebih unggul daripada Newton untuk analisis sensitivitas parameter? Kunci: Rumus kuadrat (-b plus-minus sqrt(b^2 - 4ac))/(2a) langsung menunjukkan kapan akar real ada (b^2 - 4ac &gt;= 0) tanpa mengulang iterasi untuk tiap nilai a, b, c.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kalkulus dan persamaan satu peubah; sistem simbolik komputer (CAS) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengimbangi perspektif Bab 1 Subbab A. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6; Burden &amp; Faires (2011), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hampiran selalu cukup karena hanya memeriksa satu nilai.</p>

  </details>

  <details>
  <summary><h3>B. Kapan hampiran numerik lebih praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan yang membuat hampiran numerik lebih praktis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan tidak elementer</li>
    <li>Data pengukuran</li>
    <li>Ketelitian terbatas yang cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran numerik lebih praktis ketika ekspresi analitik sangat rumit, tidak memiliki bentuk tertutup, atau data hanya tersedia dalam bentuk tabel pengukuran diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih numerik jika: (1) antiturunan non-elementer, (2) persamaan transendental campuran, (3) fungsi didefinisikan dari data diskret, atau (4) solusi analitik terlalu rentan terhadap pembatalan angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Integral int_0^1 sqrt(1 + 9x^4) dx (panjang busur y = x^3) tidak punya antiturunan elementer, sehingga Simpson S_4 ≈ 1.5478 langsung memberi nilai praktis. Latihan: Tentukan apakah int_0^pi sin(x)/x dx (integral sinus) lebih tepat diselesaikan analitik elementer atau numerik. Kunci: Numerik (misalnya Simpson setelah mendefinisikan nilai batas 1 di x = 0), karena sin(x)/x tidak memiliki antiturunan elementer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi khusus seperti fungsi Bessel atau fungsi galat erf(x) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab A. Sumber: Strang &amp; Herman (2016), §3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran untuk fungsi yang antiturunannya sederhana sehingga hasil eksaknya terbuang.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan menyamakan hampiran dengan penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat menyajikan hampiran sebagai penyelesaian eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat yang hilang</li>
    <li>Pemakaian di luar selang</li>
    <li>Penyesatan pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran numerik x_n selalu menyisakan galat |x - x_n| &gt; 0 dan hanya berlaku pada domain atau titik uji tertentu; menyamakannya dengan solusi eksak menyebabkan kesalahan penarikan kesimpulan seperti salah tanda sisa atau hilangnya akar lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pisahkan notasi eksak (x, I, y(t)) dari notasi hampiran (x_n, T_n, S_n, y_n) serta nyatakan batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S_4 untuk int_0^1 e^x dx, hasil 1.718319 bukan sama dengan e - 1; selisih 0.000037 menjadi penting jika hasil itu dipakai lagi untuk mengurangkan 1.718282! Latihan: Mengapa menuliskan int_0^2 x^3 dx = 4.000 dari S_2 benar secara nilai, tetapi secara umum salah jika mengklaim S_2 = eksak untuk semua fungsi? Kunci: S_2 tepat hanya karena derajat ketepatan Simpson adalah 3; untuk x^4, S_2 memberi 2/3 != 2/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menekankan disiplin notasi dan interpretasi matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5 Subbab G dan Bab 18 Subbab A. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran di luar selang yang diuji tanpa memeriksa galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara dua cara lewat perkiraan biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya kedua cara sebelum memutuskan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Usaha memperoleh bentuk tertutup</li>
    <li>Usaha hitung numerik</li>
    <li>Ketelitian yang dicapai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan biaya (computational cost) membandingkan jumlah operasi aljabar, penurunan turunan, dan evaluasi fungsi antara jalur analitik (misalnya integrasi parsial berulang) dan jalur numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya total = (waktu/usaha penurunan simbolik) + (jumlah evaluasi fungsi * biaya per evaluasi) pada ketelitian target epsilon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencari akar x^4 - 3x^3 + 2x - 1 = 0 dengan rumus kuartik Ferrari jauh lebih panjang dan rawan salah hitung manual daripada 4 langkah Newton-Raphson dari x_0 = 3. Latihan: Untuk menghitung int_0^1 e^(-x^2) dx sampai ketelitian 10^-3, bandingkan usaha deret Maclaurin (Buku 32) dengan Simpson S_4. Kunci: Deret Maclaurin e^(-x^2) butuh 6 suku (sampai x^10/5!) yang diintegralkan suku demi suku, sedangkan Simpson S_4 cukup 5 evaluasi fungsi (3 suku bobot).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis biaya bersifat estimasi jumlah langkah dan evaluasi, bukan benchmark perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 32 (deret) dengan Bab 5 dan Bab 7 Buku 33. Sumber: Burden &amp; Faires (2011), §2.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cara yang paling rumit hanya karena tampak lebih canggih.</p>

  </details>

  <details>
  <summary><h3>E. Contoh gabungan: memakai keduanya secara berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hasil eksak dan numerik secara berurutan untuk saling memeriksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil eksak sebagai acuan</li>
    <li>Hasil numerik sebagai pemeriksa</li>
    <li>Penyimpangan yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan hibrida memakai analisis simbolik terlebih dahulu untuk menyederhanakan masalah (menghilangkan singularitas, menurunkan turunan, atau mengekstrak suku utama), lalu memakai metode numerik pada bagian sisanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan bagian elementer atau singular secara analitik. 2. Terapkan kuadratur/akar numerik pada suku sisa yang mulus. 3. Gabungkan kembali kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 (e^x - 1)/x dx, di x = 0 bentuknya 0/0; secara analitik kita tetapkan nilai limit lim_{x-&gt;0} (e^x - 1)/x = 1, barulah Simpson S_4 dapat dijalankan di [0, 1] menghasilkan ≈ 1.3179. Latihan: Sederhanakan int_0^1 (x + cos(x^2)) dx secara analitik sebagian sebelum memakai Simpson pada bagian yang tak elementer. Kunci: int_0^1 x dx = 0.5 (eksak), lalu terapkan Simpson hanya pada int_0^1 cos(x^2) dx ≈ 0.9045, total ≈ 1.4045.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada pemisahan suku aljabar atau limit sederhana di satu titik ujung.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan strategi praktis untuk soal campuran Bab 16-21. Sumber: Burden &amp; Faires (2011), §4.4; Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap selisih sebagai kesalahan, padahal selisih kecil itu wajar.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun catatan keputusan untuk soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan singkat berisi alasan pemilihan cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan antiturunan</li>
    <li>Ketelitian yang diminta</li>
    <li>Catatan batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keputusan (decision checklist) mendokumentasikan alasan memilih analitik, numerik, atau gabungan beserta asumsi kelayakan dan target toleransinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) Cek solusi tertutup; (2) Cek sifat mulus/singularitas; (3) Pilih metode berorde tertinggi yang memenuhi syarat; (4) Tetapkan toleransi &amp; verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal int_0^2 e^(-x) sin(x) dx punya solusi eksak lewat integrasi parsial 2 kali, sehingga dipilih analitik; sebaliknya int_0^2 e^(-x^2) sin(x) dx tidak elementer sehingga dipilih Simpson. Latihan: Buat keputusan dan alasannya untuk menyelesaikan x ln(x) = 1. Kunci: Numerik (Newton-Raphson pada f(x) = x ln(x) - 1, f'(x) = ln(x) + 1) dari x_0 = 2 karena tidak ada solusi aljabar tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi kerangka dokumentasi ringkas untuk satu masalah kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi pembuka blok latihan terpadu Bab 16-17. Sumber: Burden &amp; Faires (2011), §1.1 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis catatan setelah perhitungan selesai sehingga alasannya direkayasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Pendekatan Akar dan Integral</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dengan perhitungan tangan atau tabel. Penyelesaian dituntut menyertakan batas galat, bukan hanya angka akhir.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan metode akar dan integrasi numerik dalam rangkaian soal berjenjang, dari yang langsung sampai yang menuntut pemilihan metode sendiri.</p>

  <details>
  <summary><h3>A. Soal akar dengan pemeriksaan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal akar yang menuntut pemeriksaan tanda sebelum iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda fungsi</li>
    <li>Pemilihan selang</li>
    <li>Iterasi terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan tanda f(a)*f(b) &lt; 0 pada fungsi kontinu menjamin keberadaan minimal satu akar di (a, b) sebelum iterasi cepat (Sekan atau Newton) dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji tanda di titik-titik uji hingga f(a)*f(b) &lt; 0. 2. Lakukan 1-2 langkah Bagi Dua jika perlu. 3. Jalankan Newton/Sekan dan pastikan hasil tetap di (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^3 + x - 5 = 0, f(1) = -3 &lt; 0 dan f(2) = 5 &gt; 0 (akar di (1, 2)). Dengan Newton x_0 = 1.5, f(1.5) = -0.125, f'(1.5) = 7.75 -&gt; x_1 = 1.5161 (tetap di dalam (1, 2), akar eksak ≈ 1.51598). Latihan: Gunakan pemeriksaan tanda lalu 2 langkah Newton untuk f(x) = x^3 - 3x - 1 = 0 pada [1, 2]. Kunci: f(1) = -3, f(2) = 1; dari x_0 = 2: x_1 = 2 - 1/9 ≈ 1.8889; x_2 ≈ 1.8794 (akar eksak ≈ 1.87939).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencari satu akar real tunggal pada selang berlawanan tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2, 3, dan 5 dalam latihan terpadu. Sumber: Burden &amp; Faires (2011), §2.1 &amp; §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih selang tanpa memeriksa tanda sehingga akarnya tidak terkurung.</p>

  </details>

  <details>
  <summary><h3>B. Soal integral dengan antiturunan yang tidak elementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aturan integrasi yang sesuai untuk fungsi tanpa antiturunan elementer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan antiturunan</li>
    <li>Pilihan aturan</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tanpa antiturunan elementer diselesaikan dengan aturan Trapesium atau Simpson disertai perhitungan batas galat M_2 atau M_4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih n genap sesuai toleransi lewat M_4 (b-a)^5 / (180 n^4) &lt;= epsilon, lalu hitung S_n = (h/3)*[f_0 + 4 sum_ganjil + 2 sum_genap + f_n].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 e^(-x^2) dx dengan n = 4 (h = 0.25): f = [1, 0.9394, 0.7788, 0.5698, 0.3679], S_4 = (0.25/3)*[1 + 4(0.9394 + 0.5698) + 2(0.7788) + 0.3679] = 0.74685 (eksak ≈ 0.74682, galat 3e-5). Latihan: Hitung T_2 dan S_2 untuk int_0^1 sqrt(1 + x^3) dx. Kunci: f(0)=1, f(0.5)=sqrt(1.125)≈1.0607, f(1)=sqrt(2)≈1.4142; T_2 = 0.25*(1 + 2.1213 + 1.4142) ≈ 1.1339; S_2 = (0.5/3)*(1 + 4.2426 + 1.4142) ≈ 1.1095.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada integran mulus pada selang tertutup terhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6, 7, dan 8 pada fungsi non-elementer nyata. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih n tanpa memeriksa apakah batas galatnya memenuhi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>C. Soal gabungan: akar di dalam integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal yang menuntut akar lebih dahulu, lalu integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar sebagai batas integral</li>
    <li>Urutan pengerjaan</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah gabungan akar-integral menuntut pencarian batas integrasi atau parameter b sehingga int_a^b f(x) dx = target, dengan memadukan kuadratur numerik dan metode akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan G(b) = int_a^b f(x) dx - target = 0, lalu selesaikan G(b) = 0 dengan Newton (memakai G'(b) = f(b) dari Teorema Dasar Kalkulus) atau Sekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari b &gt; 0 agar int_0^b e^(-x^2) dx = 0.5. Karena G'(b) = e^(-b^2), dari b_0 = 0.5 (G(0.5) ≈ 0.4613 - 0.5 = -0.0387 lewat S_4), satu langkah Newton memberi b_1 = 0.5 - (-0.0387)/e^(-0.25) ≈ 0.5497 (eksak ≈ 0.5514). Latihan: Jika int_0^b cos(x^2) dx ≈ b pada b kecil, terangkan bagaimana mencari b dengan int_0^b cos(x^2) dx = 0.7 memakai satu langkah Newton dari b_0 = 0.7. Kunci: G(b) = S_n(0..b) - 0.7 dan G'(b) = cos(b^2); dengan S_2(0..0.7) ≈ 0.684, b_1 ≈ 0.7 - (-0.016)/cos(0.49) ≈ 0.718.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk masalah satu parameter skalar b.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Teorema Dasar Kalkulus dengan Bab 3 dan Bab 7. Sumber: Strang &amp; Herman (2016), §3.6 &amp; §4.9; Burden &amp; Faires (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung integral dengan batas yang masih berupa hampiran kasar tanpa memperbaruinya.</p>

  </details>

  <details>
  <summary><h3>D. Soal perbandingan dua aturan integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua aturan integrasi pada soal yang sama dan menyimpulkan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel dua aturan</li>
    <li>Selisih terhadap acuan</li>
    <li>Kesimpulan pilihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan Trapesium T_n dan Simpson S_n pada jumlah titik evaluasi yang sama memperlihatkan pengurangan galat akibat menaikkan derajat interpolan dari linear ke kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung T_n, S_n, serta galat masing-masing terhadap nilai eksak (atau taksiran perbaikan S_(2n)) pada kisi yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^pi sin(x) dx (eksak = 2) dengan n = 4 (h = pi/4): T_4 = (pi/8)*(0 + 2(sqrt(2)/2 + 1 + sqrt(2)/2) + 0) = (pi/4)*(1 + sqrt(2)) ≈ 1.8961 (galat 0.1039); S_4 = (pi/12)*(0 + 4(sqrt(2)) + 2(1) + 0) ≈ 2.0046 (galat -0.0046, 22 kali lebih akurat). Latihan: Bandingkan T_2 dan S_2 pada int_0^2 (x^2 + 1) dx (eksak 14/3 ≈ 4.6667). Kunci: f=[1, 2, 5]; T_2 = 1/2*(1 + 4 + 5) = 5.0 (galat -0.3333); S_2 = 1/3*(1 + 8 + 5) = 14/3 = 4.6667 (galat 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan terbatas pada kisi seragam dengan n genap.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 6-7 sebelum masuk ke latihan Bab 17. Sumber: Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua aturan dengan jumlah subselang berbeda tanpa menyebutkannya.</p>

  </details>

  <details>
  <summary><h3>E. Soal mandiri: memilih metode untuk soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sendiri metode untuk soal yang belum pernah dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan soal</li>
    <li>Pemilihan metode</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mandiri melatih pembaca mengidentifikasi jenis masalah (akar vs integral), mengecek syarat keberlakuan, memilih metode, dan memverifikasi hasil tanpa petunjuk awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur mandiri: Klasifikasi masalah -&gt; Cek solusi eksak -&gt; Pilih metode (Bagi Dua/Sekan/Newton atau Trapesium/Simpson) -&gt; Hitung &amp; laporkan galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan masalah mencari akar x + ln(x) = 2 di [1, 2] dengan galat &lt; 10^-3: f(1) = -1, f(2) = ln 2 ≈ 0.693; dipilih Newton dari x_0 = 1.5 dengan f'(x) = 1 + 1/x memberi x_1 ≈ 1.5567, x_2 ≈ 1.5571. Latihan: Tentukan metode dan hitung hampiran int_0^1 (1/(1 + x^4)) dx dengan n = 2. Kunci: Gunakan Simpson S_2 (lebih teliti dari Trapesium untuk fungsi mulus): f(0)=1, f(0.5)=16/17≈0.9412, f(1)=0.5; S_2 = (0.5/3)*(1 + 3.7647 + 0.5) ≈ 0.8775.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal terbuka tanpa batas selang atau toleransi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan berlanjut ke Bab 17 untuk turunan dan interpolasi. Sumber: Burden &amp; Faires (2011), §2.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menghitung sebelum menandai besaran yang dicari sehingga metode terpilih keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Turunan dan Interpolasi</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dari tabel nilai atau rumus sederhana. Galat ditaksir dengan perbandingan terhadap nilai eksak atau dengan taksiran orde yang telah dipelajari.</p>

<p><strong>Catatan:</strong> Bab ini melatih taksiran turunan dan interpolasi dalam rangkaian soal berjenjang, termasuk soal yang menuntut pemilihan bentuk selisih dan pemilihan derajat polinomial.</p>

  <details>
  <summary><h3>A. Menaksir turunan dari tabel nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk selisih yang sesuai dengan posisi titik pada tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dalam dan titik ujung</li>
    <li>Ketersediaan dua sisi</li>
    <li>Perhitungan laju</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran turunan dari tabel nilai diskret memilih rumus maju, tengah, atau mundur sesuai posisi titik terhadap tepi tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tepi kiri: (y_1 - y_0)/h; titik dalam: (y_(i+1) - y_(i-1))/(2h); tepi kanan: (y_n - y_(n-1))/h; turunan kedua titik dalam: (y_(i+1) - 2y_i + y_(i-1))/h^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari tabel x = [1.0, 1.2, 1.4] dengan f(x) = [2.718, 3.320, 4.055], f'(1.2) ≈ (4.055 - 2.718)/0.4 = 3.3425, dan f''(1.2) ≈ (4.055 - 2*3.320 + 2.718)/0.04 = 3.325. Latihan: Dari tabel x = [0, 0.5, 1.0] dengan y = [1.000, 1.649, 2.718], taksir y'(0.5) dan y''(0.5). Kunci: y'(0.5) ≈ (2.718 - 1.000)/1.0 = 1.718; y''(0.5) ≈ (2.718 - 3.298 + 1.000)/0.25 = 1.680.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel berjarak h seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9-10 dalam latihan terstruktur. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah pada titik ujung sehingga memerlukan nilai di luar tabel.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan taksiran turunan dengan nilai eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mutu taksiran turunan dengan membandingkannya pada nilai eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eksak pembanding</li>
    <li>Galat mutlak</li>
    <li>Kesesuaian dengan taksiran orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan taksiran selisih maju dan selisih tengah terhadap turunan analitik pada dua ukuran langkah h dan h/2 mengonfirmasi rasio penyusutan galat 2:1 dan 4:1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E_+ = |f'(x_0) - D_+ f(x_0)| dan E_0 = |f'(x_0) - D_0 f(x_0)| pada h dan h/2, lalu periksa rasio E(h)/E(h/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) di x_0 = 0 (f'(0) = 1): pada h = 0.2, D_0 = sin(0.2)/0.2 ≈ 0.99335 (E_0 = 0.00665); pada h = 0.1, D_0 = sin(0.1)/0.1 ≈ 0.99833 (E_0 = 0.00167, rasio 3.98 ≈ 4). Latihan: Bandingkan D_+ dan D_0 untuk f(x) = x^4 di x = 1 (f'(1) = 4) pada h = 0.1. Kunci: D_+ = (1.1^4 - 1)/0.1 = 4.641 (galat -0.641); D_0 = (1.1^4 - 0.9^4)/0.2 = (1.4641 - 0.6561)/0.2 = 4.040 (galat -0.040, 16 kali lebih teliti).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada fungsi uji dengan turunan eksak diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi teori orde galat Bab 10. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat kecil selalu berarti rumus yang dipakai sudah benar.</p>

  </details>

  <details>
  <summary><h3>C. Soal interpolasi dengan dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal interpolasi linear dan menaksir galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik pengapit</li>
    <li>Persamaan garis</li>
    <li>Batas galat kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan interpolasi linear dua titik menuntut penghitungan nilai hampiran di dalam selang [x_0, x_1] sekaligus penaksiran batas galat (h^2/8) M_2 bila turunan kedua diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_1(x) = y_0 + [(y_1 - y_0)/(x_1 - x_0)](x - x_0); |f(x) - P_1(x)| &lt;= (h^2/8) M_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui cos(0.4) ≈ 0.9211 dan cos(0.6) ≈ 0.8253. Taksiran cos(0.5) = (0.9211 + 0.8253)/2 = 0.8732 (eksak cos(0.5) ≈ 0.8776; galat 0.0044 &lt;= (0.2^2/8)*1 = 0.005). Latihan: Taksir ln(1.2) dari ln(1.0) = 0 dan ln(1.5) ≈ 0.4055, lalu bandingkan dengan ln(1.2) ≈ 0.1823. Kunci: P_1(1.2) = 0 + (0.4055/0.5)*(0.2) = 0.1622 (galat 0.0201).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya interpolasi di dalam selang [x_0, x_1] (bukan ekstrapolasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11 Subbab B. Sumber: Burden &amp; Faires (2011), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik yang keduanya di satu sisi nilai yang dicari.</p>

  </details>

  <details>
  <summary><h3>D. Soal interpolasi dengan tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan parabola pada tiga titik dan menghitung taksiran yang lebih teliti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik</li>
    <li>Penyelesaian koefisien</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan interpolasi kuadratik tiga titik memakai polinomial Newton atau Lagrange derajat 2 dan membandingkan hasilnya dengan interpolasi linear pada dua titik terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_2(x) = y_0 + b_1(x - x_0) + b_2(x - x_0)(x - x_1); batas galat |f(x) - P_2(x)| &lt;= |(x-x_0)(x-x_1)(x-x_2)| M_3 / 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari cos(0.4) = 0.9211, cos(0.6) = 0.8253, cos(0.8) = 0.6967: b_1 = -0.479, b_2 = (-0.643 - (-0.479))/0.4 = -0.410, sehingga P_2(0.5) = 0.9211 - 0.479(0.1) - 0.410(0.1)(-0.1) = 0.8773 (eksak 0.8776, galat turun dari 0.0044 menjadi 0.0003!). Latihan: Bentuk P_2(x) melalui (1, 1), (2, 4), (3, 9) untuk f(x) = x^2 dan hitung P_2(2.5). Kunci: b_0=1, b_1=3, b_2=(5-3)/2=1, P_2(x) = 1 + 3(x-1) + (x-1)(x-2) = x^2; P_2(2.5) = 6.25.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tiga titik simpul yang dipilih dekat x target.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11 Subbab C. Sumber: Burden &amp; Faires (2011), §3.1 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan koefisien tanpa memeriksa apakah parabola yang diperoleh benar-benar melalui ketiga titik.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan: turunan dari hasil interpolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir turunan dengan lebih dahulu menyusun polinomial interpolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial pencocok</li>
    <li>Turunan polinomial</li>
    <li>Tafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan polinomial interpolasi P_2(x) secara aljabar memberikan rumus taksiran turunan pada titik non-seragam atau titik dalam, P_2'(x), yang mendasari rumus beda hingga tiga titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika P_2(x) = b_0 + b_1(x - x_0) + b_2(x - x_0)(x - x_1), maka P_2'(x) = b_1 + b_2(2x - x_0 - x_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data tak seragam (0, 1), (1, 2.718), (3, 20.086) dari e^x: b_1 = 1.718, b_2 = (8.684 - 1.718)/3 = 2.322; maka taksiran turunan di x = 1 adalah P_2'(1) = 1.718 + 2.322*(2 - 0 - 1) = 4.040 (untuk selang lebar ini h=1,2). Latihan: Dengan P_2(x) melalui (0, 0), (1, 1), (2, 4), hitung P_2'(0.5). Kunci: b_1 = 1, b_2 = (3 - 1)/2 = 1, maka P_2'(0.5) = 1 + 1*(1 - 0 - 1) = 1.0 (eksak turunan x^2 di 0.5 adalah 1.0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan turunan polinomial derajat tinggi pada data berderau karena sangat tidak stabil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 (turunan) dan Bab 11 (interpolasi). Sumber: Burden &amp; Faires (2011), §4.1 (Three-Point Formulas from Lagrange Polynomials).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan polinomial yang tidak melalui titik data karena koefisiennya salah.</p>

  </details>

  <details>
  <summary><h3>F. Soal mandiri: memilih bentuk taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk taksiran turunan atau interpolasi untuk soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan data</li>
    <li>Pemilihan bentuk</li>
    <li>Penyajian bersama galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal mandiri turunan-interpolasi melatih memilih jumlah titik dan rumus yang sesuai dengan posisi x pada tabel serta keberadaan derau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek jarak simpul (seragam atau tidak). 2. Cek apakah mencari f(x) atau f'(x). 3. Pilih derajat 1 atau 2 lokal dan hitung hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan data posisi tiap 1 detik dan diminta percepatan di t = 2 s: pakai turunan kedua selisih tengah [s(3) - 2s(2) + s(1)] / 1^2. Latihan: Data tabel hanya punya 3 titik (1.0, 2.0), (1.5, 2.8), (2.5, 4.9). Mengapa taksiran f'(1.5) tidak boleh langsung memakai rumus selisih tengah (4.9 - 2.0)/(2*0.5)? Kunci: Karena jarak kiri h_1 = 0.5 berbeda dari jarak kanan h_2 = 1.0; harus memakai P_2'(1.5) untuk jarak tak seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk masalah satu peubah berderajat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan tinjauan kesalahan umum di Bab 18. Sumber: Burden &amp; Faires (2011), §3.3 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu bentuk taksiran untuk semua titik tanpa memeriksa posisinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum dalam Komputasi Numerik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis, bukan teori galat. Setiap kekeliruan ditampilkan lewat contoh hitung yang menunjukkan akibatnya.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan numerik, mulai dari pemilihan langkah sampai penyajian hasil, beserta cara menghindarinya.</p>

  <details>
  <summary><h3>A. Menyajikan hasil melebihi ketelitiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyajian angka yang melebihi batas galat hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka yang dijamin</li>
    <li>Pembulatan sesuai batas</li>
    <li>Penyesatan pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan hasil perhitungan melebihi ketelitian yang didukung oleh batas galat atau data masukan menciptakan ilusi akurasi palsu (overprecision).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika batas galat adalah Delta, bulatkan hasil hampiran pada posisi desimal pertama atau kedua tempat angka tak nol Delta muncul, dan cantumkan plus-minus Delta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika aturan trapesium memberi T_4 = 1.7272219 dengan batas galat |E_T| &lt;= 0.015, menulis 1.7272219 sebagai hasil pasti salah; penyajian yang benar adalah 1.73 plus-minus 0.02. Latihan: Bagaimana penyajian yang tepat untuk taksiran akar 2.456789 jika diketahui batas galatnya 0.004? Kunci: 2.457 plus-minus 0.004 (atau 2.46 plus-minus 0.01).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan pembulatan pelaporan deterministik; ketidakpastian baku statistik (1-sigma) dibahas di Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum pesan Bab 1 Subbab D-E dan Bab 5 Subbab G. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh angka keluaran kalkulator tanpa memeriksa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Memakai jumlah subselang ganjil pada aturan Simpson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki pemakaian aturan Simpson dengan jumlah subselang ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat genap</li>
    <li>Akibat ganjil</li>
    <li>Perbaikan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson 1/3 membutuhkan pasangan subselang [x_(2k), x_(2k+2)] agar tiap busur parabola melalui 3 titik, sehingga jumlah subselang n wajib genap (jumlah titik n+1 wajib ganjil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika n ganjil, gunakan Simpson pada n - 1 subselang pertama (atau n - 3 jika memakai Simpson 3/8 pada 3 subselang sisa) dan Trapesium pada 1 subselang terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 6 titik data (n = 5 subselang) pada [0, 5] dengan h = 1 dan y = [1, 2, 4, 3, 2, 1]: S_4 pada [0, 4] = (1/3)*(1 + 8 + 8 + 12 + 2) = 31/3 ≈ 10.333, ditambah T_1 pada [4, 5] = 0.5*(2 + 1) = 1.5, total 11.833. Latihan: Hitung integral pada [0, 3] dengan h = 1 untuk y = [0, 1, 4, 9] dengan kombinasi Simpson [0, 2] + Trapesium [2, 3] dan bandingkan dengan eksak int_0^3 x^2 dx = 9. Kunci: S_2[0,2] = (1/3)*(0 + 4 + 4) = 8/3 ≈ 2.6667; T_1[2,3] = 0.5*(4 + 9) = 6.5; total = 9.1667 (galat akibat Trapesium pada [2, 3]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kombinasi Simpson 1/3 + Simpson 3/8 secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan syarat Bab 7 Subbab B. Sumber: Burden &amp; Faires (2011), §4.4; Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n ke bawah agar genap sehingga ketelitian yang diminta tidak tercapai.</p>

  </details>

  <details>
  <summary><h3>C. Menganggap pengecilan langkah selalu memperbaiki hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengecilan langkah tanpa batas justru merugikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pemotongan</li>
    <li>Galat pembulatan</li>
    <li>Titik berhenti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengecilan langkah h hanya mengurangi galat pemotongan; di bawah ambang h_opt, galat pembulatan (pada turunan e_r/h, pada integrasi n*e_r, pada Euler N*e_r) mulai mendominasi dan memperbesar galat total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu apakah perbedaan |Q(h/2) - Q(h)| mulai berfluktuasi acak atau membesar saat h diperkecil; itu tanda galat pembulatan telah mengambil alih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada diferensiasi numerik f(x) = e^x di x=0 dengan presisi 6 digit, pada h = 10^-3 selisih tengah akurat ~10^-6, tetapi pada h = 10^-6, fl(e^(10^-6)) - fl(e^(-10^-6)) kehilangan semua digit dan menghasilkan galat besar. Latihan: Mengapa menaikkan n dari 100 ke 10^9 pada aturan Trapesium di komputer 16-digit tidak membuat hasilnya lebih akurat? Kunci: Pada n = 10^9, galat pembulatan akumulatif ~10^9 * 10^-16 = 10^-7 jauh melampaui galat pemotongan 10^-18.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keterbatasan aritmetika presisi tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 8 Subbab E, Bab 10 Subbab E, dan Bab 12 Subbab E. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap h terkecil selalu memberi hasil terbaik tanpa menguji.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan pemeriksaan tanda dan kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemeriksaan tanda dan kestabilan sebelum menerima hasil iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda</li>
    <li>Pemeriksaan kestabilan</li>
    <li>Penolakan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan pemeriksaan tanda pada akar atau syarat kestabilan |1 + h*lambda| &lt;= 1 pada PDB dapat meloloskan hasil numerik yang melompat ke akar salah atau meledak secara eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib jalankan cek pra-hitung: (1) uji f(a)f(b) &lt; 0 pada akar; (2) uji |g'(x)| &lt; 1 pada titik tetap; (3) uji h &lt;= 2/|df/dy| pada Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai h = 0.5 pada Euler untuk y' = -5 y menghasilkan faktor (1 - 2.5) = -1.5, yang pada 10 langkah membesar menjadi (-1.5)^10 ≈ +57.7 padahal solusi eksaknya e^-25 ≈ 1.4e-11! Latihan: Jika metode Newton pada x^2 - 4 = 0 dimulai dari x_0 = 0, kesalahan pra-hitung apa yang diabaikan? Kunci: Tidak memeriksa f'(x_0) = 0 (pembagian dengan nol pada langkah pertama).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup syarat kestabilan dan domain skalar dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum peringatan Bab 2-5 dan Bab 13. Sumber: Burden &amp; Faires (2011), §2.3 &amp; §5.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil karena angkanya tampak rapi tanpa memeriksa kewajarannya.</p>

  </details>

  <details>
  <summary><h3>E. Menyamakan taksiran galat dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan taksiran galat dari batas galat yang dijamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran galat</li>
    <li>Batas yang dijamin</li>
    <li>Pemakaian yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran galat (error estimate) adalah perkiraan besar galat dari selisih dua kisi (seperti |S_(2n) - S_n|/15), sedangkan batas galat (error bound) adalah jaminan matematis terburuk (seperti M_4(b-a)^5/(180n^4)) yang pasti >= galat aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran galat boleh lebih kecil sedikit dari galat aktual jika asumsi asimtotik belum tercapai; batas galat selalu menjamin |E_aktual| &lt;= Batas_Galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^2 x^4 dx (eksak 6.4), pada S_2 diperoleh 6.667 (galat 0.267); jika seseorang hanya membandingkan T_2 = 10 dan T_4 = 7.375 lalu menaksir galat dengan (7.375-10)/3 = -0.875, itu hanya perkiraan empiris (aktual T_4 - 6.4 = 0.975, lebih besar sedikit dari taksiran 0.875!). Latihan: Mana yang dapat dijadikan jaminan formal pada sertifikat ketelitian: taksiran dua kisi atau batas turunan M_2? Kunci: Batas turunan M_2 = maks |f''(x)| karena bersifat deterministik terburuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas galat posterior adaptif tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan Bab 6E/7E (taksiran) dari Bab 8B/8C (batas). Sumber: Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut taksiran galat sebagai batas galat yang pasti.</p>

  </details>

  <details>
  <summary><h3>F. Memakai rumus yang tidak sesuai dengan datanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus yang sesuai dengan bentuk data yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Data berjarak tidak sama</li>
    <li>Ketersediaan titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memakai rumus yang mengasumsikan simpul seragam h atau kemulusan C^4 pada data yang berjarak tak sama atau tak terdiferensialkan menghasilkan nilai yang keliru meskipun perhitungannya rapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung, verifikasi 3 syarat data: (1) jarak x seragam atau tidak; (2) jumlah subselang genap/ganjil; (3) ada tidaknya loncatan/patahan fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung integral pada data x = [0, 0.5, 2.0, 3.0] dengan rumus komposit (h/2)*[y_0 + 2 y_1 + 2 y_2 + y_3] salah total karena lebar langkahnya tidak sama (0.5, 1.5, 1.0); wajib memakai jumlah luas trapesium individu. Latihan: Perbaiki perhitungan integral untuk x = [0, 1, 3] dengan y = [2, 4, 10] menggunakan jumlah trapesium tak seragam. Kunci: 0.5*(2+4)*(1-0) + 0.5*(4+10)*(3-1) = 3 + 14 = 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup daftar kesalahan umum komputasi numerik satu peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan mengantar ke peta terpadu Bab 19. Sumber: Burden &amp; Faires (2011), §4.1 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus pada data karena rumusnya lebih dikenal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Metode dan Galat dalam Satu Peta</h2></summary>

<p><strong>Batas bab:</strong> Peta bersifat ringkasan dan tidak menggantikan pembahasan tiap metode. Rincian rumus tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh metode pada Buku 33 dalam satu peta: masalah apa yang ditangani, data apa yang diperlukan, dan galat apa yang melekat.</p>

  <details>
  <summary><h3>A. Peta masalah dan metode yang sesuai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis masalah ke metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar persamaan</li>
    <li>Integral tentu</li>
    <li>Turunan di satu titik</li>
    <li>Solusi PDB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta masalah memetakan empat kelas problem Buku 33 (akar f(x)=0, integral int_a^b f(x)dx, turunan f'(x_0), interpolasi P(x), dan IVP y'=f(t,y)) ke metode baku beserta kondisi awal masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akar -&gt; Bagi Dua/Sekan/Newton/Titik Tetap; Integral -&gt; Riemann/Trapesium/Simpson; Turunan -&gt; Selisih Maju/Mundur/Tengah; Nilai antara -&gt; Polinomial P_1/P_2; PDB orde 1 -&gt; Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal mencari laju reaksi dC/dt dari tabel konsentrasi tiap 10 detik masuk ke kelas Turunan Diskret (Selisih Tengah di titik dalam), bukan Integrasi. Latihan: Petakan tiga soal berikut ke kelas metode yang tepat: (a) luas di bawah kurva exp(-x^2), (b) suhu benda T(5) dari dT/dt = -0.1(T - 25), (c) titik potong e^x = 4x. Kunci: (a) Integrasi (Simpson), (b) PDB IVP (Euler), (c) Akar (Newton/Sekan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup metode yang dibahas pada Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1-14 dalam satu peta keputusan. Sumber: Burden &amp; Faires (2011), Daftar Isi Bab 1-5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode integral untuk masalah akar karena keduanya melibatkan partisi.</p>

  </details>

  <details>
  <summary><h3>B. Peta kebutuhan data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan data yang wajib tersedia bagi setiap metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fungsi atau tabel</li>
    <li>Turunan fungsi</li>
    <li>Nilai awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kebutuhan data merinci masukan minimum tiap metode: apakah butuh fungsi analitik, turunan f'(x), turunan batas M_2/M_4, atau cukup tabel pasangan (x_i, y_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Newton butuh (f, f', x_0); Sekan butuh (f, x_0, x_1); Bagi Dua butuh (f, [a,b], f(a)f(b)&lt;0); Trapesium/Simpson/Turunan diskret/Interpolasi cukup tabel (x_i, y_i); Euler butuh (f(t,y), t_0, y_0, h).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya tersedia tabel data sensor tanpa rumus f(x), metode Newton dan batas galat M_4 tidak dapat langsung dihitung secara analitik; yang siap dipakai adalah Trapesium, Simpson (jika n genap &amp; seragam), selisih terhingga, dan interpolasi lokal. Latihan: Metode akar mana yang tetap bisa dijalankan bila Anda hanya bisa mengevaluasi kotak hitam (black-box) f(x) tanpa rumus turunannya? Kunci: Bagi Dua atau Sekan (keduanya tidak memerlukan f'(x)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diferensiasi otomatis (automatic differentiation).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta masalah Subbab A. Sumber: Burden &amp; Faires (2011), §2.1-2.3 &amp; §4.1-4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Newton pada data tabel yang tidak memiliki turunan.</p>

  </details>

  <details>
  <summary><h3>C. Peta galat dan orde penyusutannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan orde galat berbagai metode dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu</li>
    <li>Orde dua</li>
    <li>Orde empat</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta galat membandingkan orde penyusutan galat setiap metode saat langkah h dibelah dua atau iterasi bertambah satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi Dua: faktor 1/2 per iterasi (linear); Titik Tetap: faktor |g'(p)|; Sekan: orde ~1.618; Newton: orde 2 (kuadratik); Euler global: O(h); Selisih Maju: O(h); Trapesium/Selisih Tengah/Interpolasi Linear: O(h^2); Simpson: O(h^4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat h diperkecil 10 kali lipat (h -&gt; h/10), galat Euler turun ~10x, galat Trapesium turun ~100x, dan galat Simpson turun ~10.000x! Latihan: Urutkan metode berikut dari penyusutan galat paling lambat ke paling cepat ketika h dibelah dua: Simpson, Euler, Trapesium. Kunci: Euler (faktor 1/2) &lt; Trapesium (faktor 1/4) &lt; Simpson (faktor 1/16).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku dengan asumsi fungsi memenuhi syarat kemulusan tiap metode dan sebelum batas pembulatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan analisis orde dari Bab 5, 6, 7, 10, dan 12. Sumber: Burden &amp; Faires (2011), §2.4, §4.1, §4.4, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orde lebih tinggi selalu berarti hasil lebih baik tanpa memeriksa kemulusan fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Peta pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemeriksaan yang sesuai untuk setiap metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua langkah</li>
    <li>Perbandingan dengan acuan</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta pemeriksaan hasil menyusun verifikasi spesifik pasca-hitung untuk setiap kelas metode sebelum angka dilaporkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akar: cek |f(x_n)| &lt; tol dan perubahan tanda; Integral: bandingkan T_n vs S_n atau S_(2n) vs S_n; Turunan: cek kestabilan saat h -&gt; h/2; Interpolasi: cek nilai berada di rentang tetangga; Euler: bandingkan h vs h/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menghitung S_8 = 0.746824 untuk int_0^1 e^(-x^2) dx, bandingkan dengan S_4 = 0.746855; selisih |S_8 - S_4|/15 ≈ 2e-6 memverifikasi ketelitian ~5-6 desimal. Latihan: Bagaimana cara memeriksa hasil Euler y_N di t = T ketika solusi eksak tidak tersedia? Kunci: Hitung ulang dengan langkah h/2 (2N langkah) dan periksa apakah |y_(2N)(h/2) - y_N(h)| cukup kecil sesuai toleransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan mandiri numerik tidak menggantikan pembuktian batas galat formal bila diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar Bab 22 tentang verifikasi terhadap solusi eksak uji. Sumber: Burden &amp; Faires (2011), §4.4 &amp; §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil tanpa pemeriksaan karena angkanya tampak masuk akal.</p>

  </details>

  <details>
  <summary><h3>E. Peta biaya hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya hitung berbagai metode secara kasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah evaluasi fungsi</li>
    <li>Kebutuhan turunan</li>
    <li>Kemudahan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta biaya hitung membandingkan jumlah evaluasi fungsi dan langkah kerja untuk mencapai ketelitian yang sama antar metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya total = jumlah evaluasi f + bobot * jumlah evaluasi f'; pilih metode dengan orde tertinggi yang syarat kemulusannya terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ketelitian 10^-4 pada int_0^1 e^x dx, Trapesium butuh n = 48 (49 evaluasi f), sedangkan Simpson cukup n = 4 (5 evaluasi f, hemat ~10 kali lipat!). Latihan: Untuk mencapai galat &lt; 10^-3 pada akar [1, 2] (lebar 1), bandingkan jumlah iterasi Bagi Dua dengan Newton dari x_0 = 1.5 pada f(x) = x^2 - 2. Kunci: Bagi Dua butuh 10 iterasi (1/2^10 &lt; 10^-3), sedangkan Newton hanya butuh 2 iterasi (x_1 = 1.4167, x_2 = 1.414216).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperhitungkan jumlah evaluasi fungsi secara manual/skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 dan mengantar ke aplikasi lintas topik Bab 20. Sumber: Burden &amp; Faires (2011), §2.1, §2.3, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan metode hanya dari jumlah langkah tanpa memperhitungkan evaluasi per langkah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Aplikasi Lintas Topik: Metode dan Langkah Numerik</h2></summary>

<p><strong>Batas bab:</strong> Soal diambil dari model sederhana satu variabel. Pemodelan lanjut dan penyelesaian bentuk tertutup PDB berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini memakai metode numerik pada soal terapan: pertumbuhan, pendinginan, luas, dan laju perubahan, dengan penekanan pada pemilihan langkah dan penyajian batas galat.</p>

  <details>
  <summary><h3>A. Pertumbuhan dengan langkah Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah Euler pada model pertumbuhan sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model y' = ky</li>
    <li>Nilai awal</li>
    <li>Perbandingan dengan eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pertumbuhan eksponensial dP/dt = k P dan pertumbuhan logistik dP/dt = r P (1 - P/K) dengan kondisi awal P(0) = P_0 diselesaikan secara numerik memakai langkah Euler untuk memprediksi populasi pada waktu t tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_(i+1) = P_i + h * r P_i (1 - P_i / K), t_(i+1) = t_i + h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model logistik dP/dt = 0.2 P (1 - P/100) dengan P(0) = 20 dan h = 1 tahun: P_1 = 20 + 1*(0.2*20*(1 - 0.2)) = 20 + 3.2 = 23.2; P_2 = 23.2 + 0.2*23.2*(1 - 0.232) = 23.2 + 3.5635 = 26.7635. Latihan: Hitung P(2) untuk pertumbuhan eksponensial dP/dt = 0.1 P, P(0) = 500 memakai Euler h = 1 (2 langkah) dan bandingkan dengan eksak 500 e^0.2 ≈ 610.70. Kunci: P_1 = 500 + 50 = 550; P_2 = 550 + 55 = 605 (galat 5.70 karena kurva cekung ke atas).</p>
  <h4>Batas Cakupan</h4>
  <p>Model satu populasi tanpa efek tunda atau stokastik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12 dan menjadi jembatan ke model PDB Bab 3-4 Buku 35. Sumber: Strang &amp; Herman, Calculus Volume 2 (OpenStax, 2016), §4.2 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai h besar pada model dengan laju besar sehingga hasilnya menyimpang jauh.</p>

  </details>

  <details>
  <summary><h3>B. Pendinginan dan penaksiran waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir waktu yang diperlukan sampai suhu tertentu dengan iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model pendinginan</li>
    <li>Pencarian waktu</li>
    <li>Ketelitian taksiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pendinginan Newton dT/dt = -k (T - T_lingkungan) memodelkan suhu benda T(t); menentukan waktu t saat T(t) mencapai nilai target menggabungkan simulasi Euler dengan interpolasi linear atau pencarian akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_(i+1) = T_i - h k (T_i - T_env); jika T_target berada di antara T_m dan T_(m+1), taksir waktu lewat t* ≈ t_m + h * (T_target - T_m) / (T_(m+1) - T_m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Benda bersuhu 90 C dalam ruang 20 C dengan k = 0.1/menit, h = 2 menit: T_0 = 90, T_1(t=2) = 90 - 0.2*(70) = 76 C, T_2(t=4) = 76 - 0.2*(56) = 64.8 C. Kapan T = 70 C? Interpolasi di [2, 4]: t* ≈ 2 + 2*(70 - 76)/(64.8 - 76) = 2 + 1.07 = 3.07 menit. Latihan: Dengan data sama, hitung T_3 pada t = 6 menit. Kunci: T_3 = 64.8 - 0.2*(64.8 - 20) = 64.8 - 8.96 = 55.84 C.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suhu lingkungan T_lingkungan konstan dan laju k tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Euler (Bab 12) dan Interpolasi (Bab 11). Sumber: Strang &amp; Herman (2016), §4.2; Burden &amp; Faires (2011), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi pada suhu yang belum melewati sasaran sehingga waktunya ditaksir terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Luas daerah dengan batas hasil taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah yang batasnya ditentukan secara numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar sebagai batas</li>
    <li>Aturan integrasi</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran luas daerah di bawah kurva yang tidak berantiturunan elementer wajib menyertakan batas galat kuadratur sehingga luas dilaporkan sebagai interval terjamin [I_min, I_maks].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Luas = S_n plus-minus |E_S| dengan |E_S| &lt;= M_4 (b-a)^5 / (180 n^4) (atau T_n plus-minus |E_T|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Luas di bawah y = 1/(1 + x^2) pada [0, 1] dengan T_4 (h = 0.25): T_4 ≈ 0.7828; karena f''(x) = (6x^2 - 2)/(1+x^2)^3 memenuhi |f''(x)| &lt;= 2, maka |E_T| &lt;= 2*1/(12*16) ≈ 0.0104, sehingga luas berada di [0.7724, 0.7932] (eksak pi/4 ≈ 0.7854). Latihan: Taksir luas di bawah y = sqrt(4 - x^2) pada [0, 1] dengan T_2 (h = 0.5). Kunci: y = [2, sqrt(3.75)≈1.9365, sqrt(3)≈1.7321]; T_2 = 0.25*(2 + 3.8730 + 1.7321) ≈ 1.9013.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya daerah di antara kurva positif dan sumbu-x pada [a, b].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6-8 pada soal geometri terapan. Sumber: Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas yang masih kasar sehingga luasnya menyimpang melebihi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>D. Laju perubahan dari data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju perubahan dari data terapan dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih terhingga</li>
    <li>Satuan hasil</li>
    <li>Tafsiran fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menaksir laju perubahan sesaat (kecepatan, percepatan, laju reaksi) dari tabel pengukuran memanfaatkan selisih tengah di titik dalam dan selisih maju/mundur di tepi, disertai propagasi galat ukur e_data/h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v(t_i) ≈ (s_(i+1) - s_(i-1))/(2h) dengan ketidakpastian pengukuran <= Delta_s / h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor jarak memiliki galat ukur Delta_s = 0.05 m pada selang h = 0.5 s. Jika s(1.5) = 4.20 m dan s(2.5) = 7.40 m, maka v(2.0) ≈ (7.40 - 4.20)/1.0 = 3.20 m/s dengan ketidakpastian ukur Delta_v <= 0.05/0.5 = 0.10 m/s. Latihan: Dengan data sama, berapa ketidakpastian ukur v jika h diperkecil menjadi 0.05 s? Kunci: Delta_v &lt;= 0.05/0.05 = 1.00 m/s (sangat besar!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulusan derau dengan filter Savitzky-Golay.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 9, 10, dan 14 pada data eksperimen. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laju tanpa satuan sehingga tafsirannya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Memilih langkah untuk ketelitian terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah hitung berdasarkan ketelitian yang dituntut soal terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian yang diminta</li>
    <li>Pengaruh langkah</li>
    <li>Kesetaraan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan lebar langkah h dalam aplikasi terapan mempertimbangkan keseimbangan tiga hal: target ketelitian epsilon, resolusi data yang tersedia, dan batas kestabilan metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih h memenuhi: (1) h &lt;= h_akurasi(epsilon), (2) h &lt;= h_stabilitas (mis. 2/|lambda| untuk Euler), dan (3) h &gt;= h_pembulatan agar tidak merusak digit signifikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk simulasi peluruhan radioaktif y' = -5 y pada [0, 2] agar stabil bebas osilasi dan galat &lt; 0.01: batas bebas osilasi h &lt;= 1/5 = 0.2, sedangkan syarat galat menuntut h ≈ 0.005 (yang otomatis memenuhi syarat kestabilan). Latihan: Jika sensor hanya mencatat setiap 0.5 detik tanpa rumus f(t), apakah kita bebas memilih h = 0.1 detik untuk diferensiasi langsung? Kunci: Tidak, karena data mentah hanya berjarak 0.5 detik (untuk h = 0.1 perlu interpolasi dahulu atau menerima h = 0.5).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan h konstan dalam satu proses.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pertimbangan Bab 8, 10, 12, dan 13. Sumber: Burden &amp; Faires (2011), §4.1 &amp; §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langkah sangat halus untuk ketelitian yang sebenarnya longgar.</p>

  </details>

  <details>
  <summary><h3>F. Menyajikan laporan hasil numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat berisi hasil numerik beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil utama</li>
    <li>Batas galat</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil numerik profesional memuat: formulasi masalah, metode &amp; langkah terpilih, tabel/ringkasan perhitungan, nilai akhir dengan pembulatan wajar, serta bukti verifikasi (batas galat atau perbandingan dua kisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur laporan 5 bagian: (1) Masalah &amp; Toleransi, (2) Metode &amp; Syarat Kelayakan, (3) Hasil Numerik, (4) Batas/Taksiran Galat, (5) Verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan ringkas integrasi int_0^1 sin(x^2) dx mencantumkan metode Simpson S_4 = 0.31028, perbandingan S_2 = 0.31067 dengan |S_4 - S_2|/15 ≈ 2.6e-5, sehingga dilaporkan 0.3103 plus-minus 0.0001. Latihan: Sebutkan item yang kurang jika laporan hanya menulis 'Akar persamaan adalah 1.41421356 dengan metode Newton'. Kunci: Kurang mencantumkan tebakan awal x_0, jumlah iterasi, kriteria penghentian/sisa |f(x_n)|, dan batas galat.</p>
  <h4>Batas Cakupan</h4>
  <p>Format ringkasan akademis satu halaman tanpa kode program.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 20 dan menjadi templat pelaporan untuk studi kasus Bab 21. Sumber: Burden &amp; Faires (2011), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan angka hasil tanpa menyebut cara pemeriksaan atau batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Memilih Metode dan Langkah untuk Ketepatan Tertentu</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu fungsi dan satu tuntutan ketelitian. Pola pengerjaannya dapat dipindahkan ke masalah lain, tetapi tidak dibahas sebagai algoritme umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyelesaian lengkap satu masalah: menaksir nilai integral dengan ketepatan tertentu, mulai dari pemilihan aturan sampai penyajian hasil beserta batas galatnya.</p>

  <details>
  <summary><h3>A. Merumuskan masalah dan tuntutan ketelitian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan masalah hitung beserta tuntutan ketelitian yang jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sasaran</li>
    <li>Selang integrasi</li>
    <li>Ketepatan yang diminta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pertama studi kasus mengubah deskripsi masalah terapan menjadi model matematis baku (fungsi f(x), selang [a, b], atau IVP) beserta target toleransi numerik epsilon yang jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan: besaran target Q, rumus/persamaan matematis, domain valid, serta toleransi mutlak epsilon_abs atau relatif epsilon_rel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung panjang busur parabola y = x^2 pada [0, 1] dengan galat &lt; 10^-3 dirumuskan sebagai I = int_0^1 sqrt(1 + 4x^2) dx dengan epsilon = 0.001. Latihan: Rumuskan masalah mencari waktu t saat peluruhan N(t) = 100 e^(-0.3t) + 10 t mencapai puncak atau bernilai 50 ke dalam bentuk f(t) = 0 dengan toleransi 10^-4. Kunci: Selesaikan f(t) = 100 e^(-0.3t) + 10 t - 50 = 0 untuk t &gt; 0 dengan |t_n - t_(n-1)| &lt; 10^-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya studi kasus satu peubah dengan target ketelitian skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai alur kerja lengkap Bab 21 dari perumusan hingga pelaporan. Sumber: Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut ketepatan sebagai banyak angka tanpa menyatakan batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa ketersediaan antiturunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan perlu tidaknya metode numerik setelah memeriksa antiturunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk elementer</li>
    <li>Percobaan substitusi</li>
    <li>Keputusan pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan ketersediaan antiturunan atau akar tertutup memastikan kita tidak membuang waktu pada metode numerik bila solusi eksak mudah diperoleh, atau sebaliknya segera beralih ke numerik bila terbukti non-elementer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek aturan substitusi dasar, integrasi parsial, dan tabel antiturunan; catat pula apakah fungsi mulus (C^2 atau C^4) pada seluruh selang [a, b].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk I = int_0^1 sqrt(1 + 4x^2) dx, tersedia substitusi trigonometri x = 0.5 tan(theta) yang rumit, sehingga untuk estimasi cepat dengan toleransi 10^-3, kuadratur numerik layak dipakai sebagai pembanding atau pengganti. Latihan: Periksa apakah int_0^1 x*sqrt(1 + 4x^2) dx perlu metode numerik. Kunci: Tidak perlu, karena substitusi u = 1 + 4x^2 langsung memberi antiturunan (1/12)(1 + 4x^2)^(3/2), hasil eksak (5 sqrt(5) - 1)/12 ≈ 0.8484.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada teknik integrasi kalkulus standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 15 dalam alur studi kasus Bab 21. Sumber: Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketiadaan antiturunan hanya karena satu percobaan gagal.</p>

  </details>

  <details>
  <summary><h3>C. Memilih aturan dan menetapkan jumlah subselang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aturan integrasi dan menetapkan jumlah subselang dari batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan aturan</li>
    <li>Rumus batas galat</li>
    <li>Pembulatan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih aturan terbaik dan menetapkan jumlah subselang n (atau jumlah langkah) menggunakan rumus batas galat M_2 atau M_4 agar toleransi epsilon terjamin sebelum perhitungan dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung M_2 (untuk Trapesium) atau M_4 (untuk Simpson), lalu selesaikan pertidaksamaan batas galat untuk memperoleh n minimum (genap untuk Simpson).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk int_0^1 cos(x^2) dx dengan epsilon = 10^-3, pakai Simpson. Turunan keempat f^(4)(x) di [0, 1] terbatas oleh M_4 &lt;= 16 (atau penaksiran aman 20), sehingga n &gt;= (20 / (180 * 10^-3))^(1/4) = (111.1)^(1/4) ≈ 3.25 -&gt; pilih n = 4 (genap). Latihan: Berapa n minimum pada aturan Trapesium untuk int_0^1 e^(-x) dx agar galat &lt;= 10^-3? Kunci: f''(x) = e^(-x), M_2 = 1 di [0, 1]; n &gt;= sqrt(1 / (12 * 10^-3)) = sqrt(83.33) ≈ 9.13 -&gt; n = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika M_4 terlalu rumit diturunkan manual, gunakan perbandingan dua tingkat kisi (S_n dan S_(2n)).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 Subbab D secara penuh. Sumber: Strang &amp; Herman (2016), §3.6; Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n ke bawah sehingga batas galat yang diminta justru terlampaui.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dan memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran dan memeriksanya dengan langkah berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel nilai fungsi</li>
    <li>Penjumlahan berbobot</li>
    <li>Pemeriksaan dua langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap eksekusi menghitung nilai fungsi di setiap titik simpul dengan digit pengaman (guard digits), menyusun tabel bobot, lalu memverifikasi perhitungan ulang pada kisi ganda atau aturan pembanding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal 6 digit desimal di langkah antara; hitung S_n dan bandingkan dengan T_n atau S_(2n) untuk memastikan tidak ada kesalahan aritmetika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada int_0^1 cos(x^2) dx dengan n = 4 (h = 0.25): x = [0, 0.25, 0.5, 0.75, 1.0], cos(x^2) = [1.00000, 0.99805, 0.96891, 0.84592, 0.54030]; S_4 = (0.25/3)*[1 + 4(0.99805 + 0.84592) + 2(0.96891) + 0.54030] = 0.90450. Latihan: Verifikasi kewajaran S_4 = 0.90450 tersebut dengan membandingkannya terhadap jumlah titik tengah M_2 atau batas bawah/atas sederhana. Kunci: Karena cos(x^2) menurun monoton dari 1 ke 0.5403 pada [0, 1], integral pasti berada di antara 0.5403 dan 1.0, dan T_2 = 0.25*(1 + 2*0.96891 + 0.5403) = 0.8695; S_4 = 0.9045 sangat wajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan ketelitian aritmetika manual dan pemeriksaan kewajaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 14 Subbab E dalam eksekusi studi kasus. Sumber: Burden &amp; Faires (2011), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dua aturan berbeda, bukan dua langkah pada aturan yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Menyajikan hasil beserta batas galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil akhir studi kasus secara jujur dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil taksiran</li>
    <li>Batas galat</li>
    <li>Angka yang dijamin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyajian hasil studi kasus menggabungkan hampiran yang sudah dibulatkan wajar bersama batas galat terjamin dan catatan asumsi yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan hasil sebagai Q ≈ Q_n plus-minus Delta_Q dengan menyebut nilai n (atau h) dan rumus batas galat yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil akhir studi kasus int_0^1 cos(x^2) dx disajikan sebagai 0.9045 plus-minus 0.0002 (menggunakan Simpson S_4, dengan |S_4 - S_2|/15 = |0.90450 - 0.90517|/15 ≈ 4.5e-5). Latihan: Laporkan hasil int_0^1 e^(-x) dx dengan T_10 = 0.63265 dan batas galat M_2/(12*100) = 0.00083. Kunci: 0.6327 plus-minus 0.0009 (atau 0.633 plus-minus 0.001, konsisten dengan nilai eksak 1 - e^-1 ≈ 0.63212).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pelaporan satu nilai skalar hasil studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 18 Subbab A dan Bab 20 Subbab F. Sumber: Burden &amp; Faires (2011), §1.2 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil dengan delapan angka padahal batas galatnya hanya menjamin lima.</p>

  </details>

  <details>
  <summary><h3>F. Memindahkan pola ke masalah lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan pola studi kasus ke masalah sejenis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan langkah</li>
    <li>Penyesuaian aturan</li>
    <li>Pemeriksaan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola kerja 5 langkah studi kasus (rumuskan -&gt; cek eksak -&gt; pilih metode &amp; n -&gt; hitung &amp; verifikasi -&gt; laporkan dengan batas galat) dapat langsung dipindahkan ke masalah akar, turunan, maupun PDB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti rumus batas galat sesuai kelas masalah: (b-a)/2^n untuk Bagi Dua, M_4(b-a)^5/(180n^4) untuk Simpson, (h^2/6)M_3 untuk Selisih Tengah, atau cek h/2 untuk Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan pola ke PDB pendinginan: rumuskan IVP + target t = 10, cek eksak (tersedia pemisahan peubah sebagai verifikasi), pilih h &lt;= 1/|lambda| agar bebas osilasi, hitung dengan Euler, laporkan dengan perbandingan h/2. Latihan: Terapkan pola memilih langkah untuk menaksir f'(1) dari f(x) = ln(x) dengan galat &lt; 10^-3 memakai selisih tengah. Kunci: f'''(x) = 2/x^3, di sekitar x=1 ambil M_3 ≈ 2.5; h &lt;= sqrt(6*10^-3 / 2.5) ≈ 0.049, pilih h = 0.04; D_0 = (ln 1.04 - ln 0.96)/0.08 ≈ 1.0005 (galat 0.0005 &lt; 10^-3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk masalah satu dimensi dengan metode dalam Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 21 dan mengantar ke bab verifikasi terakhir Bab 22. Sumber: Burden &amp; Faires (2011), §4.1 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perhitungan tanpa menetapkan batas galat lebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Verifikasi Hasil Numerik terhadap Penyelesaian Eksak Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Verifikasi dilakukan pada fungsi uji sederhana. Pemeriksaan ini menilai kebenaran penerapan rumus, bukan menjamin ketelitian pada semua fungsi.</p>

<p><strong>Catatan:</strong> Bab ini menutup rangkaian metode numerik dengan membiasakan pemeriksaan hasil terhadap kasus yang penyelesaian eksaknya diketahui, sehingga kesalahan rumus dapat ditemukan sebelum dipakai pada masalah sulit.</p>

  <details>
  <summary><h3>A. Mengapa hasil numerik perlu diverifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat verifikasi pada kasus yang jawabannya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kesalahan rumus</li>
    <li>Deteksi kesalahan bobot</li>
    <li>Kepercayaan pada hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi metode numerik (method verification) menguji skema atau kode perhitungan pada masalah uji sederhana yang solusi eksaknya diketahui (manufactured or exact test cases) untuk mendeteksi salah tanda, salah bobot, atau salah langkah h sebelum dipakai pada masalah nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih fungsi uji berderajat rendah yang sesuai. 2. Hitung solusi eksak Q_eksak. 3. Jalankan metode numerik Q_h dan periksa apakah |Q_h - Q_eksak| cocok dengan orde galat teoretis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum memakai aturan Simpson S_n pada fungsi rumit, uji S_2 pada f(x) = x^3 di [0, 2]; jika hasilnya bukan tepat 4.0, pasti ada kesalahan pada bobot (1, 4, 1) atau faktor h/3. Latihan: Mengapa uji f(x) = x^2 saja belum cukup untuk memverifikasi kelengkapan kode Newton-Raphson untuk fungsi non-polinomial? Kunci: Karena x^2 hanya menguji operasi aljabar sederhana, belum menguji evaluasi fungsi transendental atau kondisi penghentian saat f'(x) mendekati nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya verifikasi matematis metode dasar, bukan pengujian unit perangkat lunak (unit testing).</p>
  <h4>Keterkaitan</h4>
  <p>Memulai bab penutup Buku 33 dan merujuk pada seluruh metode Bab 2-12. Sumber: Burden &amp; Faires (2011), §4.4; Strang &amp; Herman (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil yang tampak wajar sudah benar tanpa membandingkannya pada kasus uji.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi uji polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai polinomial sebagai fungsi uji karena integralnya mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral eksak sederhana</li>
    <li>Uji orde ketepatan</li>
    <li>Perbandingan aturan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi uji polinomial berderajat d memverifikasi derajat ketepatan suatu skema: Trapesium harus eksak untuk derajat &lt;= 1, Simpson untuk derajat &lt;= 3, Selisih Tengah turunan pertama untuk derajat &lt;= 2, dan interpolasi P_k untuk derajat &lt;= k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji P(x) = x^d: pastikan |Q_numerik(P) - Q_eksak(P)| = 0 (dalam batas pembulatan mesin) untuk d yang dijamin eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada selisih tengah [f(x+h) - f(x-h)]/(2h) untuk f(x) = x^2 di x = 1 dengan h = 0.5: (1.5^2 - 0.5^2)/1.0 = (2.25 - 0.25)/1 = 2.0 (eksak!). Latihan: Verifikasi aturan Simpson S_2 pada f(x) = 3x^3 - 2x + 1 di [0, 2] (eksak = 10). Kunci: f(0)=1, f(1)=2, f(2)=21; S_2 = (1/3)*[1 + 4(2) + 21] = 30/3 = 10 (tepat sama dengan eksak).</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi uji polinomial tidak mendeteksi kesalahan pada bagian non-polinomial atau singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep derajat ketepatan Bab 7 Subbab C. Sumber: Burden &amp; Faires (2011), §4.1 &amp; §4.3-4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mutu aturan dari satu polinomial derajat rendah saja.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi metode akar pada persamaan berakar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi metode akar pada persamaan yang akarnya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar yang diketahui</li>
    <li>Iterasi terbatas</li>
    <li>Pemeriksaan penyusutan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi metode akar (Bagi Dua, Sekan, Newton, Titik Tetap) memakai persamaan berakar rasional atau bulat sederhana (seperti x^2 - 4 = 0 atau x^3 - 8 = 0) untuk memeriksa konvergensi, sisa |f(x_n)|, serta orde penyusutan galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji x_0 yang tidak langsung tepat di akar, catat galat e_n = |x_n - p| tiap langkah, dan pastikan e_(n+1) / e_n^2 konstan untuk Newton atau e_(n+1)/e_n konstan untuk Titik Tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji Newton pada f(x) = x^2 - 4 = 0 (akar p = 2) dari x_0 = 3: x_1 = 3 - 5/6 = 2.1667 (e_1 = 0.1667), x_2 = 2.1667 - 0.6944/4.3333 = 2.0064 (e_2 = 0.0064 ≈ (0.1667)^2 / 4). Latihan: Verifikasi metode Sekan pada f(x) = x^2 - 9 = 0 dengan x_0 = 2, x_1 = 4 untuk menghitung x_2. Kunci: f(2)=-5, f(4)=7; x_2 = 4 - 7*(4 - 2)/(7 - (-5)) = 4 - 14/12 = 17/6 ≈ 2.8333 (mendekati akar p = 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai akar sederhana yang sudah diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi prosedur akar Bab 2-5. Sumber: Burden &amp; Faires (2011), §2.1-2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memverifikasi hanya nilai akhir tanpa memeriksa penyusutan galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi metode turunan pada fungsi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi taksiran turunan pada fungsi yang turunannya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan eksak</li>
    <li>Tiga bentuk selisih</li>
    <li>Kesesuaian orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi metode turunan memakai fungsi eksponensial e^x (karena semua turunannya sama dengan e^x) pada langkah h dan h/2 untuk memastikan rasio penyusutan galat 2:1 pada selisih maju dan 4:1 pada selisih tengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D_+ f(0) dan D_0 f(0) untuk f(x) = e^x pada h = 0.1 dan h = 0.05; bandingkan dengan eksak f'(0) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk e^x di x = 0: D_0(0.1) = (e^0.1 - e^-0.1)/0.2 ≈ 1.0016675 (galat 0.0016675); D_0(0.05) = (e^0.05 - e^-0.05)/0.1 ≈ 1.0004167 (galat 0.0004167); rasio 0.0016675 / 0.0004167 = 4.001 ≈ 4 (terverifikasi O(h^2)!). Latihan: Hitung galat selisih maju D_+ untuk e^x di x = 0 pada h = 0.1 dan h = 0.05, lalu cek rasionya. Kunci: D_+(0.1) = (1.105171 - 1)/0.1 = 1.05171 (galat 0.05171); D_+(0.05) = (1.051271 - 1)/0.05 = 1.02542 (galat 0.02542); rasio ≈ 2.03 (O(h)).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi terbatas pada x = 0 dengan langkah h yang cukup besar dibanding epsilon mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi rumus Bab 9-10. Sumber: Burden &amp; Faires (2011), §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai h sangat kecil sehingga galat pembulatan mengaburkan hasil verifikasi.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi langkah Euler pada persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi langkah Euler pada persamaan yang solusinya berbentuk eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksak</li>
    <li>Tabel iterasi</li>
    <li>Pemeriksaan arah galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi langkah Euler pada persamaan linear y' = a y dengan y(0) = 1 (solusi eksak y(t) = e^(at)) memeriksa arah kecekungan (under/overestimate), rumus y_(i+1) = y_i + h f(t_i, y_i), serta penyusutan galat global O(h) saat h dibelah dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk y' = a y, y(0) = 1: nilai Euler setelah N langkah di t = T = N h adalah (1 + a h)^N; bandingkan dengan e^(aT) pada h dan h/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y' = -y, y(0) = 1 di t = 1 (eksak e^-1 ≈ 0.36788): h = 0.5 (N=2) memberi (0.5)^2 = 0.25 (galat 0.1179); h = 0.25 (N=4) memberi (0.75)^4 ≈ 0.31641 (galat 0.0515, menyusut ~2.3x menuju faktor 2). Latihan: Verifikasi Euler pada y' = 2y, y(0) = 1 di t = 1 dengan h = 0.5 (N = 2) dan bandingkan dengan eksak e^2 ≈ 7.3891. Kunci: y_1 = 1 + 0.5*(2*1) = 2; y_2 = 2 + 0.5*(2*2) = 4 (di bawah 7.3891 karena e^(2t) cekung ke atas).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya verifikasi skema Euler eksplisit pada satu PDB linear orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi Bab 12-13 dan membuka jalan ke Buku 35 (PDB Orde Satu). Sumber: Strang &amp; Herman (2016), §4.2; Burden &amp; Faires (2011), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun daftar periksa verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa yang dipakai sebelum menerima hasil numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus uji wajib</li>
    <li>Pemeriksaan orde</li>
    <li>Pencatatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa verifikasi (verification checklist) adalah protokol standar empat butir yang dijalankan sebelum menerima hasil numerik dari masalah apa pun: uji kasus eksak, cek orde h -&gt; h/2, cek syarat domain/kestabilan, dan pelaporan galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan 1 fungsi uji eksak (polinomial/eksponensial). 2. Bandingkan hasil kisi h vs h/2. 3. Cek syarat domain, tanda, dan kestabilan. 4. Bulatkan hasil sesuai batas galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daftar periksa siap pakai: (a) Akar: uji x^2 - 4, cek |f(x_n)| &lt; tol; (b) Integral: uji x^3 pada Simpson, cek |S_(2n) - S_n|/15; (c) Turunan: uji e^x di x=0; (d) Euler: uji y' = y dan cek h vs h/2. Latihan: Lengkapi daftar periksa verifikasi untuk interpolasi polinomial kuadratik P_2(x). Kunci: (1) Uji P_2 pada data dari f(x) = x^2 (galat wajib 0); (2) pastikan P_2(x_i) = y_i di ketiga titik simpul; (3) periksa tidak ada osilasi ekstrem di antara titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 33; topik PDB lengkap dilanjutkan pada Buku 35.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 22 dan menghubungkan Buku 33 dengan Buku 34 (Deret Fourier) serta Buku 35 (Pengantar PDB). Sumber: Burden &amp; Faires (2011), §1.2, §2.3, §3.1, §4.4, §5.2; Strang &amp; Herman (2016), §3.6 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun daftar tetapi tidak pernah menjalankannya pada perhitungan nyata.</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Burden, R. L., &amp; Faires, J. D. (2011). <em>Numerical Analysis</em> (ed. ke-9). Brooks/Cole, Cengage Learning. (<a href="https://faculty.ksu.edu.sa/sites/default/files/numerical_analysis_9th.pdf">Tautan PDF Akademik</a>)</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 1</em> (§4.2 Linear Approximations and Differentials; §4.9 Newton's Method). OpenStax, Rice University. (<a href="https://openstax.org/books/calculus-volume-1/pages/4-9-newtons-method">OpenStax Calculus Vol. 1</a>)</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em> (§3.6 Numerical Integration; §4.2 Direction Fields and Numerical Methods). OpenStax, Rice University. (<a href="https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration">OpenStax Calculus Vol. 2</a>)</li>
  <li>Dawkins, P. <em>Paul's Online Math Notes: Calculus I &amp; II, Differential Equations</em>. Lamar University. (<a href="https://tutorial.math.lamar.edu/">tutorial.math.lamar.edu</a>)</li>
</ul>
