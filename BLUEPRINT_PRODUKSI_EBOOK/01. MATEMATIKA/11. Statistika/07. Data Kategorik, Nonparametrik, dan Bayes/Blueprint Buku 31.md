<h1>Resampling: Bootstrap dan Permutasi</h1>
<h2>Daftar Bab Buku 31</h2>
<p><strong>Batas Cakupan:</strong> bootstrap dan uji permutasi (ide, prosedur, galat baku, selang kepercayaan, serta pengujian hipotesis dua kelompok dan korelasi). Teori peluang ulangnya menjadi milik cabang Probabilitas, pemakaian uji parametrik menjadi milik rumpun 04, komputasi perulangannya menjadi milik Buku 36.</p>
<details>
<summary><h2>Bab 1: Gagasan resampling</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip plug-in empiris dan perbedaan dasar antara bootstrap (penarikan dengan pengembalian) dan permutasi (tanpa pengembalian) (Efron & Tibshirani, 1993, Ch. 4 & 15).</p>
  <details>
  <summary><h3>A. Memakai data sendiri berulang kali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana distribusi empiris F_hat menggantikan distribusi populasi F yang tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme bootstrap vs uji permutasi secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Prinsip plug-in: sampel asli X = (x_1, ..., x_n) bertindak sebagai wakil populasi F_hat (masing-masing peluang 1/n); bootstrap menarik DENGAN pengembalian, permutasi mengacak label TANPA pengembalian (Efron & Tibshirani, 1993, Ch. 4.2-4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>F_hat(x) = (1/n) sum I(x_i ≤ x); B = banyak ulangan resampling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan tujuan terlebih dahulu: bila ingin galat baku/selang kepercayaan pakai bootstrap; bila ingin menguji H_0 pertukaran label pakai permutasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6 data, satu sampel bootstrap dapat memuat nilai yang sama berkali-kali (seperti [80, 80, 100, 110, 120, 160]), sementara permutasi selalu berisi keenam angka asli sekali saja. Latihan: Peluang suatu data asli tidak terpilih sama sekali dalam satu sampel bootstrap n = 6? Kunci: (5/6)^6 = 0,3349 (33,5%).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas resampling i.i.d. sederhana; block bootstrap deret waktu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: statistika deskriptif dan uji hipotesis (rumpun 01 & 04). Menjadi dasar Bab 2-8.</p>
  <h4>Kesalahan umum</h4><p>Mengira resampling menciptakan informasi baru yang tidak ada di sampel asli.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan masalah nyata upah harian dan uji beda dua kelompok kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan resampling lebih unggul dibanding rumus parametrik baku.</p>
  <h4>Poin bahasan</h4><p>Contoh 1: menaksir selang kepercayaan rata-rata/median upah harian yang miring kanan. Contoh 2: menguji beda rata-rata dua kelompok berukuran n_1=n_2=4 (Davison & Hinkley, 1997, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Data upah n=6 (ribu Rp): [80, 90, 100, 110, 120, 160]; mean = 110,0; SD = 28,28.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi statistik target theta_hat (mean, median, korelasi, beda rata-rata) dan jenis inferensi (SE/SK vs p-value).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data upah n=6, galat baku klasik SD/sqrt(6) = 11,55 ribu rupiah tidak otomatis berlaku jika sebaran miring tajam; bootstrap membangun sebaran langsung dari data. Latihan: Hitung median dari [80, 90, 100, 110, 120, 160]. Kunci: (100+110)/2 = 105,0 ribu rupiah.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman perulangan komputer rinci diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1A dan menjadi konteks Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai bootstrap untuk memperbaiki sampel yang diambil dengan cara bias (bukan acak).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang kemunculan elemen unik pada sampel bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa setiap sampel bootstrap memenuhi aturan ukuran n sama dengan sampel asli.</p>
  <h4>Poin bahasan</h4><p>Rata-rata proporsi nilai asli yang absen dalam satu ulangan adalah (1 - 1/n)^n → e^{-1} ≈ 0,3679 (sekitar 36,8%), sehingga rata-rata 63,2% pengamatan asli muncul minimal sekali (Efron & Tibshirani, 1993, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>P(x_i absen) = (1 - 1/n)^n → e^{-1} ≈ 0,3679.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ukuran tiap ulangan wajib tepat n (bukan kurang dari n atau lebih dari n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n=6: P(absen) = 0,3349 (33,5%); pada n=30: 0,3617 (36,2%); pada n besar: 0,3679 (36,8%). Latihan: Jika ada ulangan bootstrap berukuran 4 padahal n asli = 6, apakah valid? Kunci: tidak valid, SE akan membengkak keliru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas subsampling m-out-of-n.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali untuk memeriksa kode/alur di Bab 2 dan Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menarik ulang sampel berukuran m = n/2 tanpa menyadari galat baku berubah sebanding sqrt(n/m).</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan dan batas filosofis metode resampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan secara tegas apa yang dapat dan tidak dapat diselesaikan resampling.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: berlaku hampir untuk statistik apa pun tanpa rumus SE tertutup (median, rasio, korelasi). Keterbatasan: tidak menyelamatkan sampel terlalu kecil yang tidak mewakili populasi (Efron & Tibshirani, 1993, Ch. 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Bootstrap ≈ mengestimasi keragaman; Permutasi ≈ menguji H_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip 'kualitas resampling dibatasi oleh kualitas sampel asli'.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sampel hanya n = 3 dari populasi yang sangat beragam, 10.000 ulangan bootstrap tetap hanya merotasi 3 angka itu saja dan gagal mencerminkan ekor populasi. Latihan: Sebutkan satu statistik yang sulit dihitung SE-nya secara analitik tetapi mudah dengan bootstrap. Kunci: median, IQR, atau rasio dua rata-rata.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan desain pengambilan sampel yang baik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menuju bootstrap rata-rata Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah B = 100.000 ulangan sama dengan menambah ukuran sampel n menjadi 100.000.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih penarikan 5 sampel bootstrap sederhana secara manual dari 6 angka upah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun sampel ulangan x* dengan pengembalian dan menghitung statistik rata-rata x_bar*.</p>
  <h4>Poin bahasan</h4><p>Penarikan acak indeks {1...6} sebanyak 6 kali dengan pengembalian, lalu evaluasi rata-rata tiap ulangan (Efron & Tibshirani, 1993, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>x*_b = (x_{i1}, ..., x_{in}); x_bar*_b = mean(x*_b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat indeks yang terpilih, substitusikan nilainya, lalu hitung rata-ratanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel 1: [80, 80, 90, 100, 100, 120] → mean = 95,0. Sampel 2: [90, 90, 100, 100, 120, 120] → mean = 103,33. Sampel 3: [80, 90, 100, 110, 120, 160] → mean = 110,0. Latihan: Hitung mean ulangan [90, 100, 110, 120, 120, 160]. Kunci: 700/6 = 116,67.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan B = 3 sampai 5 untuk latihan manual; praktik estimasi nyata wajib memakai B ≥ 1.000 pada perangkat lunak (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Mengantar Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih setiap angka tepat sekali (itu permutasi, bukan bootstrap).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan banyak kemungkinan kombinasi unik bootstrap vs permutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ruang sampel kombinatorik C(2n-1, n) dan n! untuk menilai kebutuhan simulasi.</p>
  <h4>Poin bahasan</h4><p>Total sampel bootstrap terurut = n^n; kombinasi unik tak terurut = C(2n-1, n); total permutasi dua kelompok = C(n_1+n_2, n_1) (Efron & Tibshirani, 1993, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>n=6: n^n = 46.656, C(11,6) = 462; (3 vs 3): C(6,3) = 20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hitungan ruang sampel untuk memutuskan apakah enumerasi eksak mungkin dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6, hanya ada 462 sampel bootstrap unik (mudah dicacah komputer); untuk n = 20, C(39,20) sudah puluhan miliar sehingga wajib memakai simulasi Monte Carlo acak. Latihan: Hitung banyak permutasi dua kelompok n_1=4, n_2=4. Kunci: C(8,4) = 70.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci algoritma generator bilangan acak (PRNG).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mendasari Bab 9 (jumlah ulangan).</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya ada 2^n sampel bootstrap unik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Bootstrap untuk rata-rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan bootstrap nonparametrik khusus untuk rata-rata sampel dan membandingkannya dengan galat baku klasik (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan B = 5 ulangan bootstrap pada data upah [80, 90, 100, 110, 120, 160].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata dari tiap ulangan, rata-rata keseluruhan, dan galat baku bootstrap.</p>
  <h4>Poin bahasan</h4><p>Rata-rata 5 ulangan ilustrasi: [95,00; 103,33; 110,00; 116,67; 125,00]; se_boot = simpangan baku dari daftar rata-rata ulangan (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>se_boot = sqrt(sum (theta*_b - theta_bar*)^2 / (B - 1)); hasil ilustrasi = 11,61.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik B sampel berukuran n, hitung x_bar*_b tiap sampel, lalu hitung SD dari {x_bar*_1, ..., x_bar*_B}.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 nilai mean ulangan (rata-rata = 110,00), variansi = (225 + 44,49 + 0 + 44,49 + 225)/4 = 134,75 → se_boot = 11,61 ribu Rp (sangat dekat dengan se klasik 11,55). Latihan: Mengapa di praktik nyata kita memakai B ≥ 1.000 bukan B = 5? Kunci: agar galat Monte Carlo sangat kecil dan stabil.</p>
  <h4>Batas Cakupan</h4><p>Contoh B=5 murni untuk ilustrasi perhitungan tangan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1E dan menjadi dasar Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi rumus variansi bootstrap dengan n (ukuran data) alih-alih B - 1 (jumlah ulangan).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan galat baku bootstrap rata-rata terhadap rumus teoretis s / sqrt(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kewajaran hasil bootstrap dengan tolok ukur analitik pada statistik rata-rata.</p>
  <h4>Poin bahasan</h4><p>Untuk rata-rata sampel, secara teoretis saat B → tak hingga, se_boot → sqrt((n-1)/n) * s / sqrt(n) (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi: sqrt((n-1)/n) = sqrt(5/6) = 0,9129.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan se_boot dengan s/sqrt(n); bila berselisih sangat tajam (misal lebih dari 20% di B=2000), cek kemungkinan salah ukuran sampel ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=6 dan s=28,28: batas teoritis se_boot adalah 0,9129 * 11,55 = 10,54. Latihan: Hitung faktor sqrt((n-1)/n) pada n = 50. Kunci: sqrt(49/50) = 0,9899 (hampir 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk statistik rata-rata sampel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 31 dengan statistika klasik rumpun 02-03.</p>
  <h4>Kesalahan umum</h4><p>Panik saat se_boot pada B=2000 berbeda sedikit (1-3%) dari s/sqrt(n) padahal wajar akibat faktor (n-1)/n dan acakan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menilai bias bootstrap rata-rata dan menyimpulkan kestabilan rata-rata upah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung taksiran bias bootstrap = theta_bar* - theta_hat.</p>
  <h4>Poin bahasan</h4><p>Untuk rata-rata sampel linier, nilai harapan bootstrap tepat sama dengan rata-rata sampel asli (bias teoritis = 0) (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>bias_boot = (1/B) sum theta*_b - theta_hat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |bias_boot| kurang dari 0,1 * se_boot, bias dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ilustrasi Subbab A: theta_bar* = 110,00 dan theta_hat = 110,00 sehingga bias = 0,00. Latihan: Jika B ulangan acak nyata memberi theta_bar* = 110,35 dan se_boot = 10,5, berapa rasio |bias|/se? Kunci: 0,35/10,5 = 0,033 (sangat kecil, murni derau simulasi).</p>
  <h4>Batas Cakupan</h4><p>Bias non-nol umum terjadi pada statistik nonlinier (dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan interpretasi hasil Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi bias bootstrap acak kecil padahal justru menambah variansi estimasi.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan parameter bootstrap: seed acak, B, x_bar asli, se_boot, dan bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin eksperimen resampling dapat diulang secara identik (reproducible).</p>
  <h4>Poin bahasan</h4><p>Format: Statistik | n | B | Seed | Taksiran asli | se_boot | bias_boot (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Seed PRNG wajib dicatat untuk reprodusibilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis seluruh 7 elemen dalam satu baris ringkasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Mean upah | n=6 | B=2.000 | seed=42 | 110,00 | se_boot=10,54 | bias=+0,08. Latihan: Mengapa pencatatan seed penting dalam bootstrap? Kunci: agar rekan sejawat memperoleh angka persis sama saat menjalankan ulang.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas format pencatatan ringkas estimasi bootstrap satu statistik; otomasi skrip pencatatan diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan ulang bootstrap berkali-kali tanpa seed lalu memilih hasil dengan selang paling sempit.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bentuk histogram rata-rata bootstrap (mendekati simetris vs miring).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kemiringan sebaran bootstrap akibat pencilan 160 pada data upah.</p>
  <h4>Poin bahasan</h4><p>Pada n = 6 yang memiliki satu nilai tinggi (160), rata-rata bootstrap berpola sedikit miring kanan tergantung berapa kali 160 ikut terambil (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaruh pencilan: bila 160 muncul 3 kali, x_bar* melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah bentuk histogram mean* sudah mendekati lonceng normal atau masih bergelombang diskret.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika nilai 160 muncul 0 kali (semua dari [80...120]), mean* ≈ 100; muncul 2 kali → mean* ≈ 120; muncul 3 kali → mean* ≈ 130. Latihan: Pada distribusi miring seperti ini, selang kepercayaan mana yang lebih baik: normal simetris atau persentil? Kunci: persentil (Bab 6).</p>
  <h4>Batas Cakupan</h4><p>Visualisasi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 4 (sebaran bootstrap) dan Bab 6 (selang kepercayaan).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sebaran bootstrap selalu simetris normal pada n kecil.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Bootstrap untuk statistik lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan kekuatan sejati bootstrap pada statistik yang tidak memiliki rumus SE sederhana: median, rasio, dan korelasi (Efron & Tibshirani, 1993, Ch. 6.3 & 7).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan bootstrap pada median, rasio dua rata-rata, dan korelasi Pearson (berpasangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan aturan penarikan ulang untuk data univariat vs bivariat (pasangan X_i, Y_i).</p>
  <h4>Poin bahasan</h4><p>Untuk korelasi r(X,Y), wajib menarik ulang PASANGAN (X_i, Y_i) secara utuh agar struktur ketergantungan terjaga; jangan mengacak X dan Y terpisah (Efron & Tibshirani, 1993, Ch. 6.3).</p>
  <h4>Definisi &amp; notasi</h4><p>r*_b = corr(X*_b, Y*_b) dari pasangan (X, Y)*_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang fungsi statistik f(data*) untuk median, rasio sum(Y)/sum(X), atau korelasi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5 pasang [(1,2),(2,4),(3,5),(4,8),(5,9)], bootstrap menarik 5 pasangan utuh (misal [(1,2),(1,2),(3,5),(4,8),(5,9)]), lalu hitung r*. Latihan: Apa yang terjadi jika X dan Y ditarik ulang secara terpisah? Kunci: asosiasi hancur sehingga r* berpusat di sekitar 0 (itu menyerupai permutasi H_0, bukan bootstrap).</p>
  <h4>Batas Cakupan</h4><p>Regresi multivariat residual vs pairs bootstrap dirujuk ke Davison & Hinkley (1997, Ch. 6).</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 2 ke kasus praktis multivariat.</p>
  <h4>Kesalahan umum</h4><p>Menarik ulang kolom X dan kolom Y secara independen saat membootstrap koefisien korelasi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketidakmulusan (granularity) bootstrap pada statistik diskret seperti median.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali loncatan nilai unik pada distribusi bootstrap median n kecil.</p>
  <h4>Poin bahasan</h4><p>Median dari n sampel bootstrap hanya dapat bernilai salah satu data asli (untuk n ganjil) atau rata-rata dua data asli (untuk n genap), sehingga histogram median tampak berjarak/diskret (Efron & Tibshirani, 1993, Ch. 6.3 & 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah nilai unik median* jauh lebih sedikit dibanding mean*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sebaran nilai unik theta* pada statistik kuantil sebelum memakai pendekatan normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data upah n=6 [80, 90, 100, 110, 120, 160], median bootstrap sangat sering mendarat tepat di 95, 100, 105, 110, atau 115. Latihan: Mengapa koreksi se_boot untuk median pada n sangat kecil kadang kurang stabil? Kunci: karena fungsi median tidak mulus (non-smooth).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengidentifikasi ketidakmulusan distribusi median pada sampel kecil; solusi smoothed bootstrap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan histogram bootstrap median mulus seperti kurva lonceng pada n = 7.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan keunggulan bootstrap pada statistik rasio dan koefisien nonlinier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan estimasi SE dan bias pada statistik tanpa rumus bentuk tertutup.</p>
  <h4>Poin bahasan</h4><p>Contoh: bias rasio E[Y]/E[X] biasanya tidak nol dan dapat diperiksa dengan bias_boot = theta_bar* - theta_hat (Efron & Tibshirani, 1993, Ch. 6.3 & 7).</p>
  <h4>Definisi &amp; notasi</h4><p>bias relatif = |bias_boot| / se_boot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |bias_boot|/se_boot lebih dari 0,25, tandai adanya bias substansial pada estimator.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal taksiran rasio R_hat = 2,40, rata-rata 2000 ulangan R_bar* = 2,48, se_boot = 0,20 → |bias|/se = 0,08/0,20 = 0,40 ( lebih dari 0,25, perlu perhatian bias). Latihan: Sebutkan satu statistik lain yang sering bias pada n kecil. Kunci: korelasi r mendekati +-1 atau rasio variansi.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan konsep koreksi bias.</p>
  <h4>Keterkaitan</h4><p>Mengantar Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus s/sqrt(n) untuk menaksir SE dari korelasi atau rasio.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan definisi statistik target theta_hat dan unit resampling (baris tunggal vs pasangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan replikasi saat membootstrap statistik kompleks.</p>
  <h4>Poin bahasan</h4><p>Wajib mencatat: nama statistik, apakah penarikan baris-utuh (pairs) atau satu kolom, nilai B, theta_hat, se_boot, dan bias_boot (Efron & Tibshirani, 1993, Ch. 6.3 & 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Unit resampling: baris i utuh (pasangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis keterangan 'resampling pasangan utuh' pada setiap analisis korelasi atau regresi.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Korelasi r | n=15 pasang utuh | B=2.000 | r_hat=0,74 | se_boot=0,12 | bias=-0,01. Latihan: Mengapa catatan 'pasangan utuh' krusial? Kunci: membedakan bootstrap korelasi dari uji permutasi H_0.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas format pencatatan ringkas estimasi bootstrap satu statistik; otomasi skrip pencatatan diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan catatan apakah nilai pencilan dikeluarkan sebelum resampling.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan rasio sederhana pada 3 sampel bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung theta*_b = sum(Y*)/sum(X*) dari pasangan data terpilih.</p>
  <h4>Poin bahasan</h4><p>Data 4 pasang (X,Y): (2,5), (3,8), (5,12), (6,15); rasio asli = 40/16 = 2,50 (Efron & Tibshirani, 1993, Ch. 6.3 & 7).</p>
  <h4>Definisi &amp; notasi</h4><p>R* = sum Y*_i / sum X*_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga pasangan (X,Y) tetap utuh saat menarik ulang 4 indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika terpilih pasangan [(2,5),(2,5),(5,12),(6,15)], sum X*=15, sum Y*=37 → R* = 37/15 = 2,467. Latihan: Hitung R* jika terpilih [(3,8),(3,8),(5,12),(6,15)]. Kunci: 43/17 = 2,529.</p>
  <h4>Batas Cakupan</h4><p>Hanya melatih perhitungan tangan pada sampel sangat kecil untuk intuisi; simulasi skala penuh diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata dari rasio individual Y_i/X_i alih-alih sum(Y)/sum(X) (berbeda definisi statistik).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Sebaran bootstrap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bentuk, pusat, sebaran, dan kemiringan distribusi bootstrap sebagai pendekatan bagi distribusi sampling sejati (Efron & Tibshirani, 1993, Ch. 5-6).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk sebaran bootstrap dua statistik: rata-rata vs korelasi mendekati batas +1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan sebaran bootstrap tampak normal vs sangat miring.</p>
  <h4>Poin bahasan</h4><p>Statistik dekat batas ruang parameter (seperti r = 0,90 di batas [-1, 1]) menghasilkan sebaran bootstrap miring kiri tajam (Davison & Hinkley, 1997, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas korelasi: -1 ≤ r* ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot atau ringkas kuantil Q1, median, Q3, serta persentil 2,5% dan 97,5% untuk menilai kemiringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika r_hat = 0,90 (se_boot = 0,08), ekor kanan tertahan di 1,00 sementara ekor kiri bisa memanjang hingga 0,68 (miring kiri jelas). Latihan: Mengapa selang r_hat +- 1,96*se = [0,74; 1,06] tidak masuk akal? Kunci: melampaui batas maksimum korelasi +1,00.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi konseptual.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3 dan menyiapkan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh distribusi bootstrap berbentuk lonceng simetris.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek pusat sebaran bootstrap (theta_bar*) dan selisihnya terhadap median bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kemiringan sebaran bootstrap secara numerik sederhana.</p>
  <h4>Poin bahasan</h4><p>Jika mean(theta*) ≈ median(theta*) dan (P97,5 - median) ≈ (median - P2,5), sebaran hampir simetris (Davison & Hinkley, 1997, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks asimetri ekor = (P97,5 - median) / (median - P2,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio ekor kanan terhadap ekor kiri dari persentil distribusi bootstrap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P2,5 = 90, median = 109, P97,5 = 132: ekor kanan = 23, ekor kiri = 19, rasio = 1,21 (miring kanan ringan). Latihan: Jika rasio = 1,02, apa bentuk sebarannya? Kunci: sangat simetris.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik sederhana tanpa uji normalitas formal.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan jenis selang di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata dan SD saja tanpa mengecek persentil ekor.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan hubungan kemiripan antara dunia nyata (F → theta_hat) dan dunia bootstrap (F_hat → theta*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa sebaran bootstrap meniru BENTUK dan SEBARAN fluktuasi sampling, bukan selalu pusat sejati populasi.</p>
  <h4>Poin bahasan</h4><p>Analogi dunia paralel: pusat sebaran bootstrap adalah theta_hat (bukan theta populasi yang tak diketahui); yang ditiru adalah sebaran theta* - theta_hat terhadap theta_hat - theta (Davison & Hinkley, 1997, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>theta* - theta_hat ≈ theta_hat - theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sebaran bootstrap untuk menilai ketidakpastian (SE, bias, lebar SK), bukan untuk 'menggeser' taksiran titik sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata sampel Anda 110, sebaran bootstrap akan selalu berpusat di sekitar 110 walaupun rata-rata populasi asli sebenarnya 125. Latihan: Apa yang salah dari klaim 'rata-rata bootstrap membuktikan mean populasi tepat 110'? Kunci: pusat bootstrap terkunci pada sampel asli.</p>
  <h4>Batas Cakupan</h4><p>Inti filosofis resampling.</p>
  <h4>Keterkaitan</h4><p>Menghindari miskonsepsi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata dari 10.000 ulangan bootstrap lebih dekat ke populasi daripada rata-rata sampel asli.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan 5 angka + persentil ekor dari distribusi bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan bentuk distribusi bootstrap secara padat.</p>
  <h4>Poin bahasan</h4><p>Ringkasan wajib: P2,5 | Q1 | Median | Mean | Q3 | P97,5 | SE | Bias (Davison & Hinkley, 1997, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan distribusi penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan seluruh 8 angka tersebut pada laporan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi upah (ilustrasi B=2000): P2,5=91,7 | Med=108,3 | Mean=110,0 | P97,5=131,7 | SE=10,5. Latihan: Berapa lebar selang persentil 95%? Kunci: 131,7 - 91,7 = 40,0 ribu rupiah.</p>
  <h4>Batas Cakupan</h4><p>Format standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat Mean dan SE pada distribusi bootstrap yang miring tajam.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi statistik mana yang menghasilkan distribusi bootstrap miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi arah kemiringan sebaran bootstrap sebelum simulasi dijalankan.</p>
  <h4>Poin bahasan</h4><p>Tiga contoh: variansi s^2 (miring kanan), korelasi r=0,92 (miring kiri), rata-rata data simetris (simetris) (Davison & Hinkley, 1997, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah s^2 = 0; batas atas r = +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa adanya batas domain dekat taksiran titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk variansi sampel kecil s^2, batas kiri di 0 membuat ekor kanan jauh lebih panjang (miring kanan). Latihan: Prediksi arah kemiringan bootstrap proporsi p_hat = 0,05 pada n = 40. Kunci: miring kanan (tertahan di batas 0).</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menebak arah kemiringan tanpa memperhatikan batas domain parameter.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek kestabilan persentil ekor P2,5 dan P97,5 dibanding mean dan SE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa ekor distribusi membutuhkan ulangan B lebih besar daripada SE.</p>
  <h4>Poin bahasan</h4><p>Untuk SE stabil, B = 200-500 sering cukup; untuk persentil ekor 2,5% dan 97,5% yang stabil, dibutuhkan B = 1.000-2.000+ (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>SE stabil (B≈200-500) kurang dari SK ekor stabil (B≥1.000-2.000).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan B lebih besar ketika melaporkan selang kepercayaan persentil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 100, persentil 2,5% hanya bergantung pada 2-3 nilai terkecil sehingga sangat liar; pada B = 2.000, didasarkan pada 50 nilai terkecil. Latihan: Mengapa P50 (median) lebih cepat stabil daripada P97,5? Kunci: karena kepadatan data paling tinggi berada di tengah distribusi.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan Bab 9 (jumlah ulangan).</p>
  <h4>Keterkaitan</h4><p>Transisi halus ke Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai B = 50 ulangan untuk menghitung selang kepercayaan persentil 95%.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Galat baku bootstrap</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada perhitungan, sifat, dan keterbatasan galat baku bootstrap (se_boot) dibanding galat baku analitik.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung se_boot secara tepat dari daftar nilai ulangan B kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus SD sampel pada himpunan nilai {theta*_1, ..., theta*_B}.</p>
  <h4>Poin bahasan</h4><p>se_boot = sqrt(sum (theta*_b - theta_bar*)^2 / (B - 1)) merupakan inti estimasi ketidakpastian resampling (Efron & Tibshirani, 1993, Ch. 6.2 & 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>se_boot = SD({theta*_1, ..., theta*_B}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata theta_bar*, jumlah kuadrat simpangan, bagi dengan B-1, lalu tarik akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika B=4 ulangan median memberi [100, 105, 110, 105], theta_bar*=105, sum simpangan^2 = 25+0+25+0 = 50, variansi = 50/3 = 16,67 → se_boot = 4,08. Latihan: Hitung se_boot jika ke-4 ulangan memberi [102, 102, 102, 102]. Kunci: tepat 0,00.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai B kecil untuk latihan verifikasi rumus galat baku; simulasi acak ribuan ulangan dikerjakan pada Buku 36.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2A dan mendasari Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi B - 1 diganti n (ukuran sampel asli).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dua sumber ketidakpastian pada se_boot: ukuran data n dan ulangan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa menaikkan B hanya menghilangkan galat Monte Carlo, bukan ketidakpastian sampel asli.</p>
  <h4>Poin bahasan</h4><p>Total variasi se_boot berasal dari variasi sampel asli (skala ~1/sqrt(n)) dan variasi simulasi acak (skala ~1/sqrt(B)) (Efron & Tibshirani, 1993, Ch. 6.2 & 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>n mengatur lebar asli SE; B mengatur ketelitian perkiraan SE tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika nilai se_boot sudah berhenti berubah di angka desimal kedua saat B naik dari 1.000 ke 5.000, berarti B sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data n=6 upah, menaikkan B dari 2.000 ke 100.000 akan tetap mempertahankan se_boot di sekitar 10,5 ribu rupiah (tidak akan turun ke 0). Latihan: Cara apa yang benar-benar menurunkan se_boot dari 10,5 menjadi ~5,2? Kunci: memperbesar ukuran sampel asli n sekitar 4 kali lipat (n ≈ 24).</p>
  <h4>Batas Cakupan</h4><p>Hanya membedakan pengaruh ukuran sampel n terhadap ulangan B; teori konvergensi asimtotik dibuktikan pada cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Mencegah miskonsepsi Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Berharap se_boot menyusut mendekati 0 dengan memperbesar B menjadi jutaan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketepatan penggunaan theta_hat +- 1,96 * se_boot (selang normal bootstrap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat simetri sebelum memakai se_boot untuk selang normal.</p>
  <h4>Poin bahasan</h4><p>Selang normal bootstrap akurat hanya bila sebaran theta* mendekati normal dan bias kecil (Efron & Tibshirani, 1993, Ch. 6.2 & 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>SK normal = theta_hat +- z_{alpha/2} * se_boot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kemiringan distribusi bootstrap (Bab 4B) sebelum melaporkan selang normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mean = 110,0 dan se_boot = 10,54: SK normal 95% = 110 +- 1,96*10,54 = [89,34; 130,66]. Latihan: Mengapa selang ini lebih baik dibandingkan terhadap SK persentil? Kunci: mengecek apakah kemiringan data menggeser batas atas/bawah.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Transisi ke selang kepercayaan.</p>
  <h4>Kesalahan umum</h4><p>Memakai z = 1,96 pada statistik sangat miring atau dekat batas [0, 1].</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format perbandingan berdampingan se_boot vs se_analitik (jika ada).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan keandalan perkiraan galat baku dalam satu tabel.</p>
  <h4>Poin bahasan</h4><p>Kolom: Statistik | se_analitik | se_boot (B) | Selisih relatif (%) (Efron & Tibshirani, 1993, Ch. 6.2 & 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif = |se_boot - se_analitik| / se_analitik * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat bila tidak ada rumus analitik ('Tidak tersedia tertutup').</p>
  <h4>Contoh &amp; latihan</h4><p>Mean upah (n=6): se_analitik (disesuaikan faktor sqrt(5/6)) = 10,54 | se_boot (B=2000) = 10,50 | selisih 0,4%. Latihan: Hitung selisih relatif bila se_boot = 11,00. Kunci: 4,4% (wajar).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas format perbandingan se_boot vs se_analitik tingkat ringkas; diagnosis residu regresi dibahas di rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kolom B saat melaporkan se_boot.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek kestabilan se_boot antar 3 run simulasi berbeda (seed berbeda).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah jumlah ulangan B sudah menghasilkan se_boot yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Jalankan 3 seed independen; jika simpangan baku ketiga nilai se_boot kurang dari 2-3% dari rata-ratanya, B sudah cukup (Efron & Tibshirani, 1993, Ch. 6.2 & 6.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konvergensi 3-seed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kisaran min-max dari 3 run tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Seed 1: 10,52; Seed 2: 10,48; Seed 3: 10,59 → rentang hanya 0,11 (~1% dari rata-rata, sangat stabil). Latihan: Apa tindakan jika Seed 1 = 8,2 dan Seed 2 = 13,5? Kunci: B terlalu kecil, naikkan B minimal 5-10 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai se_boot terkecil dari 3 seed berbeda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Selang kepercayaan bootstrap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tiga metode selang kepercayaan bootstrap utama: normal, persentil, dan dasar (basic/reverse percentile), serta menyinggung BCa (Efron & Tibshirani, 1993, Ch. 12-14).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung SK 95% normal, persentil, dan basic dari nilai P2,5 = 91,7 dan P97,5 = 131,7 (mean = 110,0; se = 10,54).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rumus ketiga jenis selang kepercayaan bootstrap.</p>
  <h4>Poin bahasan</h4><p>Normal: [t - 1,96 se, t + 1,96 se]; Persentil: [P2,5*, P97,5*]; Basic: [2t - P97,5*, 2t - P2,5*] (Davison & Hinkley, 1997, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Basic: bawah = 2*theta_hat - P97,5*; atas = 2*theta_hat - P2,5*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh B nilai theta*, ambil kuantil alpha/2 dan 1-alpha/2, lalu hitung ketiga selang untuk perbandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan theta_hat = 110,0, P2,5*=91,7, P97,5*=131,7: Normal = [89,3; 130,7]; Persentil = [91,7; 131,7]; Basic = [220-131,7; 220-91,7] = [88,3; 128,3]. Latihan: Verifikasi lebar ketiga selang. Kunci: Normal=41,4; Persentil=40,0; Basic=40,0 (Persentil dan Basic sama lebar, terbalik arah kemiringannya).</p>
  <h4>Batas Cakupan</h4><p>BCa (bias-corrected and accelerated) dirujuk ke Efron & Tibshirani (1993, Ch. 14).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan batas bawah dan atas pada rumus SK Basic.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah batas SK persentil menghormati batas alami parameter (misal [0, 1] atau [-1, 1]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keunggulan transformasi/persentil dibanding SK normal pada data terbatas.</p>
  <h4>Poin bahasan</h4><p>Karena setiap ulangan r* berada di [-1, 1], SK persentil otomatis selalu berada di dalam [-1, 1] (range-preserving) (Davison & Hinkley, 1997, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat range-preserving milik SK persentil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan apakah SK normal menghasilkan angka mustahil (misal peluang kurang dari 0 atau lebih dari 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk korelasi r = 0,90 dengan P2,5*=0,70 dan P97,5*=0,98, SK persentil [0,70; 0,98] tetap sah; sementara SK normal bisa melampaui 1,00. Latihan: Apakah SK Basic juga selalu range-preserving? Kunci: tidak selalu (2*0,90 - 0,70 = 1,10 bisa keluar batas).</p>
  <h4>Batas Cakupan</h4><p>Hanya memvalidasi batas domain alami parameter pada SK persentil dan normal; koreksi BCa dibahas sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memakai SK normal atau Basic tanpa cek batas pada korelasi ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis selang bootstrap terbaik untuk keperluan pelaporan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aturan praktis pemilihan antara Persentil, Normal, dan BCa.</p>
  <h4>Poin bahasan</h4><p>Persentil sangat intuitif dan aman domain; jika tersedia di perangkat lunak dan data miring/bias, BCa lebih unggul dalam tingkat cakupan (coverage) (Davison & Hinkley, 1997, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki praktis: BCa lebih dari Persentil ≥ Normal (bila simetris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan secara eksplisit metode SK mana yang dipakai (misal 'SK 95% persentil bootstrap, B=2.000').</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data upah miring kanan n=6, SK persentil [91,7; 131,7] mencerminkan ketidakpastian ekor kanan yang lebih lebar daripada ekor kiri. Latihan: Kapan ketiga selang menghasilkan angka hampir identik? Kunci: ketika distribusi bootstrap simetris normal dan bias nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan faktor akselerasi a pada BCa.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan 'SK 95% bootstrap' tanpa menyebut apakah normal, persentil, atau BCa.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan taksiran titik, metode SK, B, seed, batas bawah, dan batas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalimat laporan SK bootstrap baku.</p>
  <h4>Poin bahasan</h4><p>Format: Parameter = X (SK 95% bootstrap [metode], B=..., seed=...: [bawah; atas]) (Davison & Hinkley, 1997, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar pelaporan lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa taksiran titik asli terletak di dalam selang (wajib untuk normal/persentil lazim).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Rata-rata upah harian = Rp110,0 ribu (SK 95% persentil bootstrap, B=2.000: Rp91,7 ribu sampai Rp131,7 ribu).' Latihan: Cek lebar selang pada contoh tersebut. Kunci: 40,0 ribu rupiah.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur penulisan ringkas selang kepercayaan bootstrap; perbandingan BCa lanjutan merujuk ke Efron &amp; Tibshirani (1993, Ch. 14).</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 2D dan Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan nilai B saat melaporkan batas SK.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengambilan indeks peringkat kuantil P2,5 dan P97,5 dari daftar terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan nilai persentil secara tepat pada B = 1.000 dan B = 2.000.</p>
  <h4>Poin bahasan</h4><p>Pada B = 1.000 terurut, posisi 2,5% = urutan ke-25 dan 97,5% = urutan ke-975; pada B = 2.000, posisi ke-50 dan ke-1.950 (Davison & Hinkley, 1997, Ch. 5.2).</p>
  <h4>Definisi &amp; notasi</h4><p>indeks_bawah = 0,025 * B; indeks_atas = 0,975 * B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh nilai theta* dari terkecil ke terbesar sebelum mengambil indeks kuantil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 1.000 untuk SK 90% (alpha = 0,10): ambil posisi 5% (ke-50) dan 95% (ke-950). Latihan: Untuk SK 99% dengan B = 2.000, urutan ke berapa batas bawah dan atasnya? Kunci: ke-10 (0,5%) dan ke-1.990 (99,5%).</p>
  <h4>Batas Cakupan</h4><p>Interpolasi kuantil linier sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju uji permutasi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengambil posisi ke-5 dan ke-95 untuk SK 95% (itu SK 90%, bukan 95%).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Uji permutasi dua kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan uji permutasi (randomization test) eksak dan Monte Carlo untuk membandingkan dua kelompok bebas tanpa asumsi normalitas (Efron & Tibshirani, 1993, Ch. 15; Davison & Hinkley, 1997, Ch. 4.3).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji permutasi eksak pada dua kelompok kecil n_1 = n_2 = 3 (total 20 permutasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik beda rata-rata teramati dan p-value permutasi eksak.</p>
  <h4>Poin bahasan</h4><p>Di bawah H_0 (kedua kelompok berasal dari distribusi sama), label kelompok dapat ditukar bebas (exchangeability). Hitung selisih untuk seluruh C(6,3) = 20 pembagian label (Efron & Tibshirani, 1993, Ch. 15.2).</p>
  <h4>Definisi &amp; notasi</h4><p>A=[14,16,18] (mean 16), B=[8,10,12] (mean 10), d_obs = +6. Permutasi ekstrem: |d*| ≥ 6 terjadi 2 kali dari 20 (A semua tinggi atau A semua rendah) → p eksak dua sisi = 2/20 = 0,10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabung kedua sampel, pilih n_1 data sebagai kelompok A* tanpa pengembalian, hitung selisih d*, lalu hitung proporsi |d*| ≥ |d_obs|.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n_1=n_2=3, d_obs = +6 adalah selisih paling ekstrem yang mungkin terjadi, namun p eksak dua sisi hanya 0,10 ( lebih dari 0,05). Latihan: Berapa p-value eksak satu sisi (H_1: mu_A lebih dari mu_B)? Kunci: 1/20 = 0,05 (tepat di batas).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan asumsi pertukaran label (exchangeability) di bawah H_0.</p>
  <h4>Keterkaitan</h4><p>Padanan nonparametrik berbasis nilai asli bagi Mann-Whitney (Buku 30 Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengacak dengan pengembalian (bootstrap) alih-alih tanpa pengembalian saat menjalankan uji permutasi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan p-value permutasi Monte Carlo memakai rumus (b + 1) / (B + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah p-value bernilai 0 yang tidak valid secara statistik pada simulasi Monte Carlo.</p>
  <h4>Poin bahasan</h4><p>Rumus koreksi Davison-Hinkley: p = (b + 1) / (B + 1), di mana b adalah jumlah ulangan permutasi acak yang sama/lebih ekstrem dari d_obs (Davison & Hinkley, 1997, Ch. 4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>p_MC = (b + 1) / (B + 1) lebih dari 0 selalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 pada pembilang dan penyebut untuk mewakili sampel teramati asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 999 permutasi acak, bila b = 0 ulangan ekstrem, laporkan p = 1/1000 = 0,001 (bukan 0,000). Latihan: Hitung p_MC jika B = 999 dan b = 24. Kunci: 25/1000 = 0,025.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji Monte Carlo saat C(N, n_1) terlalu besar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 7A.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan p = 0,000 saat b = 0 dari B = 1.000.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan hasil uji permutasi tanpa menyalahartikannya sebagai selang kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan uji permutasi (menguji H_0) dari bootstrap (mengestimasi SE/SK).</p>
  <h4>Poin bahasan</h4><p>Permutasi menguji hipotesis nol kesamaan distribusi/lokasi dan mengembalikan p-value; selang kepercayaan dibuat melalui bootstrap (atau inversi uji permutasi) (Efron & Tibshirani, 1993, Ch. 15.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi → p-value H_0; Bootstrap → SE & SK.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan d_obs, metode (eksak vs Monte Carlo + B), dan p-value.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_1=n_2=4 dengan pemisahan sempurna (A=[22,25,27,30], B=[12,14,16,18], d_obs=11), terdapat C(8,4)=70 permutasi → p eksak dua sisi = 2/70 = 0,0286 ( kurang dari 0,05, tolak H_0). Latihan: Mengapa uji permutasi pada data yang sama juga memberi p_min = 0,0286 sama seperti Mann-Whitney? Kunci: keduanya memiliki ruang kombinatorik C(8,4)=70 yang identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji permutasi bertingkat (stratified).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 14A dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan H_0 salah karena p kurang dari 0,05 namun melupakan besarnya d_obs.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan hasil uji permutasi secara lengkap dan reprodusibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam statistik d_obs, tipe permutasi, B, seed, jumlah ekstrem b, dan p-value.</p>
  <h4>Poin bahasan</h4><p>Format: Perbandingan | n1, n2 | d_obs | Jenis (eksak/MC) | B | b | p-value (Efron & Tibshirani, 1993, Ch. 15.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Sertakan keterangan 'tanpa pengembalian'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk MC, wajib mencantumkan nilai B dan seed acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: A vs B | n=4 vs 4 | d_obs=+11,0 | eksak C(8,4)=70 | ekstrem=2 | p=0,0286 (2 sisi). Latihan: Berapa nilai B minimum yang ideal jika C(N, n_1) lebih dari 100.000? Kunci: B = 999 atau 9.999 agar penyebut (B+1) bulat 1.000 atau 10.000.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas format pencatatan ringkas hasil uji permutasi dua kelompok (eksak maupun Monte Carlo); otomasi skrip pelaporan diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan ekor satu sisi vs dua sisi saat menulis p-value.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencacahan beberapa pembagian permutasi dan evaluasi d*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara fisik pembagian valid permutasi dari sampel bootstrap.</p>
  <h4>Poin bahasan</h4><p>Dari A=[14,16,18] dan B=[8,10,12], buat 3 pembagian label baru lalu hitung d* (Efron & Tibshirani, 1993, Ch. 15.2).</p>
  <h4>Definisi &amp; notasi</h4><p>d* = mean(A*) - mean(B*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jumlah keenam elemen A* gabungan B* sama persis dengan 14+16+18+8+10+12 = 78.</p>
  <h4>Contoh &amp; latihan</h4><p>Permutasi 1: A*=[14,16,12] (mean 14), B*=[18,8,10] (mean 12) → d*=+2. Permutasi 2: A*=[14,10,12] (mean 12), B*=[16,18,8] (mean 14) → d*=-2. Latihan: Hitung d* jika A*=[16,18,12] dan B*=[14,8,10]. Kunci: 15,33 - 10,67 = +4,67.</p>
  <h4>Batas Cakupan</h4><p>Hanya melatih perhitungan tangan pada sampel sangat kecil untuk intuisi; simulasi skala penuh diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 7A.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan angka yang sama dua kali dalam satu permutasi.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sebaran permutasi d* selalu simetris sekitar 0 ketika n_1 = n_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek keabsahan distribusi nol hasil permutasi.</p>
  <h4>Poin bahasan</h4><p>Ketika n_1 = n_2, untuk setiap pembagian (A*, B*) dengan d*, kebalikannya (B*, A*) menghasilkan -d* sehingga rata-rata distribusi nol tepat 0 (Efron & Tibshirani, 1993, Ch. 15.2).</p>
  <h4>Definisi &amp; notasi</h4><p>E[d* | H_0] = 0; simetris saat n_1 = n_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rata-rata distribusi nol; jika jauh dari 0 pada B besar, pasti ada bug dalam pengacakan label.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh n_1=n_2=3, jumlah seluruh 20 nilai d* adalah tepat 0,00. Latihan: Apa batas bawah p-value dua sisi untuk C(N, n_1) = 70? Kunci: 2/70 = 0,0286.</p>
  <h4>Batas Cakupan</h4><p>Cek validitas distribusi nol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 menuju permutasi korelasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggunakan nilai mutlak |d*| ≥ |d_obs| saat menghitung uji dua sisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Uji permutasi untuk korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi logika permutasi untuk menguji asosiasi linear (Pearson r) antara dua peubah berpasangan (X, Y) tanpa asumsi normal bivariat.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menguji H_0: tidak ada asosiasi antara X dan Y dengan mengacak urutan Y sambil menahan urutan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan mengacak hanya satu kolom (Y) untuk memutus pasangan asli.</p>
  <h4>Poin bahasan</h4><p>Jika H_0 benar (X dan Y bebas), setiap pemasangan antara X_i dan Y_{pi(i)} sama peluangnya; ada n! total permutasi (Davison & Hinkley, 1997, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>r*_b = corr(X, permute(Y)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r_obs asli, acak ulang Y sebanyak B kali (tanpa pengembalian), hitung r*_b, lalu evaluasi p = (b+1)/(B+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4 pasangan, terdapat 4! = 24 permutasi urutan Y (sehingga p_min dua sisi = 2/24 = 0,0833, belum bisa menolak alpha=0,05). Pada n = 5, 5! = 120 (p_min dua sisi = 2/120 = 0,0167, sudah bisa menolak). Latihan: Berapa banyak permutasi untuk n = 6? Kunci: 6! = 720.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari bootstrap korelasi (Bab 3A) yang menjaga pasangan tetap utuh.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan Bab 3A (bootstrap SK r) dengan Bab 8 (permutasi H_0 r).</p>
  <h4>Kesalahan umum</h4><p>Mengacak X dan Y sebagai pasangan utuh sehingga nilai r* selalu sama persis dengan r_obs.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan p-value permutasi r terhadap uji t korelasi parametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesesuaian hasil saat data normal vs saat mengandung pencilan tajam.</p>
  <h4>Poin bahasan</h4><p>Pada data mendekati normal bivariat, p permutasi sangat dekat dengan uji t; pada data berpencilan ekstrem, uji permutasi lebih terlindungi dari salah positif (Davison & Hinkley, 1997, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji t parametrik: t = r * sqrt((n-2)/(1-r^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua p-value bila mencurigai adanya satu titik tuas ekstrem (high leverage).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu titik pencilan jauh (misal (50, 50) di tengah klaster (1...5, 1...5)) tetap ikut mengacak secara adil di permutasi sehingga tak mudah memicu p kurang dari 0,01 palsu seperti uji t. Latihan: Apa yang diuji H_0 permutasi korelasi? Kunci: kebebasan antara X dan Y (bukan sekadar korelasi nol).</p>
  <h4>Batas Cakupan</h4><p>Diagnostik perbandingan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan p permutasi lebih dari 0,05 membuktikan X dan Y saling bebas mutlak.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan hasil uji permutasi korelasi dalam bahasa asosiasi dan besar r_obs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan keputusan H_0 beserta kekuatan asosiasi r_obs.</p>
  <h4>Poin bahasan</h4><p>Sebutkan r_obs, n, jumlah permutasi B (atau eksak n!), nilai p dua sisi, serta batas non-kausalitas (Davison & Hinkley, 1997, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>p_MC = (b+1)/(B+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skema 2 kalimat: hasil uji + besar/arah r_obs.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 10 pasang, r_obs = 0,72 dengan B = 9.999 memberi b = 185 → p = 186/10.000 = 0,0186 ( kurang dari 0,05, tolak H_0). Latihan: Jika r_obs = -0,72 dengan distribusi nol simetris, kira-kira berapa p dua sisinya? Kunci: sekitar 0,0186 juga.</p>
  <h4>Batas Cakupan</h4><p>Fokus interpretasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menulis r_obs tanpa menyebutkan tanda positif atau negatifnya.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan parameter uji permutasi korelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan catatan yang dapat direplikasi penuh.</p>
  <h4>Poin bahasan</h4><p>Format: Pasangan | n | r_obs | Metode (eksak n! / MC) | B | Seed | p-value (Davison & Hinkley, 1997, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib mencatat 'pengacakan kolom Y tanpa pengembalian'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan tegas label laporan dari bootstrap SK korelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Jam vs Skor | n=10 | r_obs=0,72 | MC permutasi Y | B=9.999 | seed=7 | p=0,0186 (2 sisi). Latihan: Mengapa n=4 tidak disarankan untuk uji korelasi permutasi 2 sisi alpha=0,05? Kunci: p_min = 2/24 = 0,0833 lebih dari 0,05.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur format ringkasan hasil simulasi satu uji; pelaporan proyek komputasi penuh dibahas di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan laporan p permutasi dengan SK bootstrap.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek pusat distribusi nol r* mendekati 0 dan berada dalam [-1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah kode pengacakan kolom.</p>
  <h4>Poin bahasan</h4><p>Karena X dan permute(Y) saling independen, rata-rata seluruh nilai r* berada tepat di 0 (Davison & Hinkley, 1997, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>E[r* | H_0] = 0; SD[r*] ≈ 1/sqrt(n-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi rata-rata r* ≈ 0 dan tidak ada nilai r* di luar [-1, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 10, SD teoretis dari sebaran permutasi r* adalah sekitar 1/sqrt(9) = 0,333. Latihan: Jika seorang analis mendapat rata-rata r* = 0,72 (sama persis dengan r_obs), bug apa yang terjadi? Kunci: analis tidak memutus pasangan (mengacak baris utuh, bukan kolom Y).</p>
  <h4>Batas Cakupan</h4><p>Cek validitas simulasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju Bab 9 (jumlah ulangan B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus SD bootstrap korelasi pada distribusi nol permutasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Jumlah ulangan yang memadai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi besar galat Monte Carlo (MC SE) agar pembaca dapat menentukan jumlah ulangan B yang tepat sasaran (Efron & Tibshirani, 1993, Ch. 6.4).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat simulasi Monte Carlo dari p_hat = 0,05 pada B = 1.000 vs B = 10.000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai B sesuai ketelitian desimal yang diinginkan pada SE atau p-value.</p>
  <h4>Poin bahasan</h4><p>Untuk p-value permutasi, ketidakpastian simulasi mengikuti binomial: SE_MC(p) = sqrt(p(1-p)/B) (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>p=0,05: B=1.000 → SE_MC = 0,00689; B=10.000 → SE_MC = 0,00218.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung SE_MC; bila p berada sangat dekat ambang 0,05 (misal 0,048 sampai 0,052), naikkan B menjadi 10.000+.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = 1.000 dan p = 0,05, rentang 95% simulasi adalah 0,05 +- 1,96*0,0069 = [0,036; 0,064] (masih bisa menyeberangi 0,05). Pada B = 10.000 menyempit menjadi [0,046; 0,054]. Latihan: Berapa B kira-kira agar SE_MC ≤ 0,001 saat p = 0,05? Kunci: B ≥ 0,05*0,95/0,000001 = 47.500 ulangan.</p>
  <h4>Batas Cakupan</h4><p>Rumus binomial murni untuk proporsi ekor.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan aturan praktis Bab 4F dan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap B = 100 selalu cukup untuk keputusan p ≈ 0,05.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek pedoman praktis Efron-Tibshirani untuk B berdasarkan tujuan estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan B agar efisien secara komputasi namun tetap stabil.</p>
  <h4>Poin bahasan</h4><p>Pedoman: SE cepat cukup B = 200-500; SK persentil cukup B = 1.000-2.000; p-value dekat alpha=0,05 pakai B = 5.000-10.000 (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>SE kurang dari SK persentil kurang dari p-value dekat ambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memilih B terlalu kecil untuk keputusan kritis; perbesar B bila waktu hitung memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dataset kecil n=10 di laptop modern, B = 10.000 berjalan kurang dari 1 detik sehingga tak ada alasan memakai B = 100. Latihan: Kapan B = 500 sudah sangat layak dipakai? Kunci: eksplorasi awal estimasi galat baku sederhana.</p>
  <h4>Batas Cakupan</h4><p>Pedoman komputasi umum.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan B saat p sudah jelas 0,80 atau 0,0001 (buang waktu tanpa mengubah keputusan).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan hubungan hukum akar kuadrat (1/sqrt(B)) pada ketelitian simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa kali lipat B harus dinaikkan untuk memangkas galat simulasi.</p>
  <h4>Poin bahasan</h4><p>Memangkas SE_MC menjadi setengahnya membutuhkan B sebanyak 4 kali lipat; menjadi sepersepuluhnya butuh B 100 kali lipat (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pengurangan galat = 1 / sqrt(rasio B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan B sebelum menjalankan simulasi berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan B dari 1.000 ke 4.000 memangkas SE_MC tepat menjadi setengah (0,00689 ke 0,00345). Latihan: Berapa peningkatan B untuk memangkas SE_MC dari 0,005 ke 0,001? Kunci: (0,005/0,001)^2 = 25 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan disiplin pelaporan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menegaskan prinsip efisiensi komputasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan B akan memangkas galat Monte Carlo menjadi setengahnya.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel keputusan cepat pemilihan nilai B dan SE_MC terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan dasar pemilihan B pada laporan.</p>
  <h4>Poin bahasan</h4><p>Kolom: Tujuan | Rekomendasi B | SE_MC (pada p=0,05) (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>B=1000 (0,0069); B=2000 (0,0049); B=10000 (0,0022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan nilai B pilihan dan perkiraan SE_MC bila p dekat 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh laporan: 'Menggunakan B=9.999 ulangan permutasi (SE_MC ≤ 0,0022 di sekitar p=0,05).' Latihan: Hitung SE_MC untuk B = 2.000 pada p = 0,05. Kunci: sqrt(0,0475/2000) = 0,00487.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum panduan praktis nilai B untuk analisis umum; optimasi komputasi paralel berada di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan angka B yang dipakai dalam analisis.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan B untuk target SE_MC tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rumus B = p(1-p) / SE_target^2.</p>
  <h4>Poin bahasan</h4><p>Pembulatan ke atas agar batas SE_target terpenuhi (Efron & Tibshirani, 1993, Ch. 6.4 & 13.3).</p>
  <h4>Definisi &amp; notasi</h4><p>B = ceil(p(1-p) / SE^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kasus terburuk p = 0,50 bila nilai p belum diketahui sama sekali.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kasus terburuk p = 0,50 dengan target SE_MC = 0,01: B = 0,25 / 0,0001 = 2.500 ulangan. Latihan: Hitung B untuk target SE_MC = 0,005 pada p = 0,05. Kunci: 0,0475 / 0,000025 = 1.900 ulangan.</p>
  <h4>Batas Cakupan</h4><p>Latihan perencanaan simulasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 menuju Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan SE_target di penyebut.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Tafsiran hasil resampling</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tata bahasa pelaporan yang benar untuk hasil bootstrap maupun permutasi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan narasi keliru vs tepat untuk SK bootstrap dan p permutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan temuan resampling secara presisi tanpa istilah menyesatkan.</p>
  <h4>Poin bahasan</h4><p>Pola benar SK bootstrap menekankan rentang ketidakpastian taksiran; pola benar permutasi menekankan bukti terhadap H_0 pertukaran label (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Bootstrap → estimasi; Permutasi → uji H_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan: taksiran asli, B, seed, metode spesifik, dan batas cakupan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tepat: 'Beda rata-rata adalah +11,0 (p permutasi eksak 2-sisi = 0,0286, C(8,4)=70).' Keliru: 'Ada 95% peluang parameter sejati berada di SK bootstrap.' Latihan: Perbaiki kalimat 'Bootstrap membuktikan data bebas pencilan'. Kunci: bootstrap tidak menghapus pencilan, ia hanya memperkirakan dampaknya pada SE/SK.</p>
  <h4>Batas Cakupan</h4><p>Bahasa pelaporan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4C dan Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan SK 95% bootstrap sebagai probabilitas 95% parameter sejati berada di satu selang tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan koherensi antara SK 95% bootstrap dan p-value permutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kedua metode kadang berbeda tipis di sekitar batas 5%.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecil wajar karena bootstrap menilai keragaman dari F_hat penuh sedangkan permutasi memaksa H_0 (penggabungan kelompok) (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan tipis di batas alpha=0,05 bukan selalu bug.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil berlawanan tipis, laporkan keduanya secara transparan beserta efek asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal SK 95% persentil beda rata-rata = [-0,3; 22,3] sementara p permutasi = 0,046; laporkan bahwa bukti berada tepat di sekitar ambang signifikansi sehingga perlu sampel lebih besar. Latihan: Sebutkan 1 hal yang wajib diperiksa bila selisih sangat jauh (p=0,001 tapi SK memuat 0 lebar). Kunci: cek kode resampling (salah pasang kolom/pengembalian).</p>
  <h4>Batas Cakupan</h4><p>Diagnostik konsistensi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kebingungan pembaca.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan salah satu hasil yang tidak sesuai harapan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan keterbatasan keterwakilan sampel asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan pembaca bahwa resampling tidak mengoreksi bias seleksi data.</p>
  <h4>Poin bahasan</h4><p>GIGO (garbage in, garbage out): resampling sampel survei yang hanya mewawancarai kota besar tetap tidak mewakili populasi pedesaan (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas eksternal ditentukan desain sampling awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan keterangan singkat tentang asal data dan apakah acak/representatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski B = 10.000 menghasilkan SE sangat stabil, bias seleksi tetap terbawa penuh ke setiap sampel ulang. Latihan: Kapan resampling paling kuat diandalkan? Kunci: ketika sampel acak independen namun ukuran kecil atau distribusi tak normal.</p>
  <h4>Batas Cakupan</h4><p>Etika inferensi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim metode bootstrap menghilangkan kebutuhan merancang survei acak.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format satu paragraf pelaporan siap publikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh detail teknis resampling secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Isi wajib: statistik target, n, jenis resampling, metode SK/p, B, seed, nilai asli, SE/SK/p (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar pelaporan reproduksibel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan templat tetap untuk tiap proyek analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Templat: 'Menggunakan bootstrap persentil (B=2.000, seed=42) pada n=6, rata-rata upah harian Rp110,0 ribu (se_boot=10,5; SK 95%: Rp91,7-131,7 ribu).' Latihan: Tambahkan 1 informasi jika ini adalah uji permutasi. Kunci: sebut 'tanpa pengembalian' dan nilai b/p eksak.</p>
  <h4>Batas Cakupan</h4><p>Format ringkas.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan jenis SK bootstrap dalam laporan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengaudit satu paragraf laporan resampling fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan 3 kekurangan informasi dari contoh laporan pendek.</p>
  <h4>Poin bahasan</h4><p>Teks uji: 'Dari 10 data, bootstrap memberi SK [12; 28] sehingga pasti berbeda.' Kekurangan: tak ada jenis SK, nilai B, seed, maupun taksiran titik asli (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist kelengkapan 5 item.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap klaim laporan terhadap checklist.</p>
  <h4>Contoh &amp; latihan</h4><p>Teks tersebut juga terlalu pasti ('sehingga pasti berbeda') tanpa menyebut alpha atau hipotesis nol. Latihan: Sebutkan 2 item wajib yang paling kritis hilang. Kunci: nilai B (jumlah ulangan) dan metode SK (persentil/normal/basic).</p>
  <h4>Batas Cakupan</h4><p>Latihan review sejawat.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan resampling tanpa informasi B.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah laporan sudah mencerminkan arah kemiringan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesesuaian jarak batas SK terhadap taksiran titik asli.</p>
  <h4>Poin bahasan</h4><p>Pada data miring kanan, umumnya jarak (atas - t) lebih dari (t - bawah) di SK persentil (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Asimetri: (SK_atas - t) vs (t - SK_bawah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kembali posisi t relatif terhadap batas bawah dan atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada t=110 dan SK persentil [91,7; 131,7]: jarak atas = 21,7 lebih dari jarak bawah = 18,3 (mencerminkan ekor kanan upah 160). Latihan: Bila t = 110 dan SK = [95; 125], apakah simetris? Kunci: ya, sama-sama berjarak 15.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 menuju tabel Bab 11.</p>
  <h4>Keterkaitan</h4><p>Validasi visual angka.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan posisi titik asli di dalam selang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel prosedur resampling</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh prosedur bootstrap dan permutasi ke dalam satu tabel acuan cepat.</p>
  <details>
  <summary><h3>A. Kolom prosedur</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan prosedur berdasarkan tujuan: SE/SK (bootstrap) vs Uji H_0 (permutasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prosedur satu sampel, pasangan, dua kelompok bebas, dan korelasi.</p>
  <h4>Poin bahasan</h4><p>5 prosedur inti: Bootstrap mean, Bootstrap statistik lain/pasangan, SK persentil, Permutasi 2 kelompok, Permutasi korelasi (Efron & Tibshirani, 1993, Ch. 6 & 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori: Estimasi vs Uji Hipotesis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih baris berdasarkan tujuan analisis terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ingin SK 95% median → baris Bootstrap statistik lain + SK persentil. Ingin p-value beda dua kelompok → baris Permutasi 2 kelompok. Latihan: Baris mana dipakai untuk SE korelasi? Kunci: Bootstrap pasangan utuh.</p>
  <h4>Batas Cakupan</h4><p>Peta prosedur ringkas.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2-8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur baris bootstrap dan permutasi.</p>
  </details>
  <details>
  <summary><h3>B. Kolom langkah singkat</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan resep 4 langkah padat untuk setiap prosedur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan panduan eksekusi ringkas tanpa ambigu.</p>
  <h4>Poin bahasan</h4><p>Setiap resep menyebut tegas 'dengan pengembalian' (bootstrap) atau 'tanpa pengembalian' (permutasi) (Efron & Tibshirani, 1993, Ch. 6 & 15).</p>
  <h4>Definisi &amp; notasi</h4><p>4 langkah: Tarik → Hitung → Ulang B → Ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran sampel ulangan selalu sama dengan n asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Permutasi 2 kelompok: (1) gabung N; (2) pilih n_1 tanpa pengembalian; (3) hitung d*; (4) ulang B kali dan hitung (b+1)/(B+1). Latihan: Apa langkah kunci yang membedakan bootstrap korelasi? Kunci: menarik ulang pasangan (X_i, Y_i) secara utuh.</p>
  <h4>Batas Cakupan</h4><p>Instruksi generik lintas perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Referensi kerja.</p>
  <h4>Kesalahan umum</h4><p>Lupa menulis aturan pengembalian vs tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan tabel referensi lengkap 5 prosedur inti Buku 31.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel untuk memverifikasi alur sebelum analisis.</p>
  <h4>Poin bahasan</h4><p>Baris 1: Bootstrap Mean | dengan pengembalian | B≥500 | SE & Bias. Baris 2: Bootstrap Median/Rasio | dengan pengembalian | B≥1000 | SK Persentil. Baris 3: Bootstrap Korelasi | pasangan utuh, dgn pengembalian | B≥1000 | SE & SK. Baris 4: Permutasi 2 Kelompok | gabung & bagi tanpa pengembalian | eksak/B≥999 | p=(b+1)/(B+1). Baris 5: Permutasi Korelasi | acak Y saja tanpa pengembalian | eksak/B≥999 | p=(b+1)/(B+1) (Efron & Tibshirani, 1993, Ch. 6 & 15).</p>
  <h4>Definisi &amp; notasi</h4><p>5/5 prosedur lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ini sebagai checklist saat menyusun skrip/perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 5 prosedur terpetakan tegas bersama rekomendasi B minimum. Latihan: Mana yang menggunakan pengacakan 1 kolom saja? Kunci: Baris 5 (permutasi korelasi).</p>
  <h4>Batas Cakupan</h4><p>Inti Bab 11.</p>
  <h4>Keterkaitan</h4><p>Acuan Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kolom rekomendasi B minimum.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek tidak adanya tumpang tindih antar prosedur di tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris mewakili satu masalah statistik unik.</p>
  <h4>Poin bahasan</h4><p>Audit cakupan: Bab 2, 3, 6, 7, dan 8 masing-masing terwakili jelas (Efron & Tibshirani, 1993, Ch. 6 & 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan 100% prosedur inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan ulang setiap baris ke bab asalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak ada duplikasi antara Baris 3 (bootstrap korelasi) dan Baris 5 (permutasi korelasi) karena tujuannya berbeda. Latihan: Apa perbedaan keluaran utama Baris 3 vs Baris 5? Kunci: Baris 3 menghasilkan SE/SK; Baris 5 menghasilkan p-value H_0.</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa kelengkapan tabel prosedur di dalam buku ini; pengembangan skrip otomatis diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Mendukung keterlacakan buku.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kedua prosedur korelasi menjadi satu baris kabur.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pengingat cek bentuk sebaran (ekor/simetri/pusat nol) di kolom verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hasil simulasi bermasalah lolos tanpa deteksi.</p>
  <h4>Poin bahasan</h4><p>Cek: Bootstrap → pusat dekat theta_hat; Permutasi → pusat nol simetris (bila n1=n2 atau korelasi) (Efron & Tibshirani, 1993, Ch. 6 & 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Saringan cepat kualitas simulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata nilai ulangan terhadap pusat harapan teoretis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permutasi korelasi memberi rata-rata r* = 0,45 bukan ≈ 0, hentikan dan periksa baris pengacakan Y. Latihan: Pada bootstrap mean, di mana pusat sebaran bootstrap seharusnya berada? Kunci: di sekitar mean sampel asli.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 menuju Bab 12.</p>
  <h4>Keterkaitan</h4><p>Kontrol mutu simulasi.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengutip p-value tanpa mengecek distribusi nol.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum resampling</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tiga kesalahan kritis pada bootstrap dan permutasi beserta perbaikannya.</p>
  <details>
  <summary><h3>A. Menarik contoh dengan cara keliru</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi salah mekanisme: tanpa pengembalian pada bootstrap, atau dengan pengembalian pada permutasi, atau memisah pasangan (X,Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis bug penarikan ulang sampel yang merusak hasil.</p>
  <h4>Poin bahasan</h4><p>Bootstrap tanpa pengembalian selalu menghasilkan dataset sama persis sehingga SE = 0. Bootstrap korelasi yang memisah X dan Y merusak asosiasi asli (Efron & Tibshirani, 1993, Ch. 13.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Bootstrap = replace=True; Permutasi = replace=False.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek parameter pengembalian dan unit baris/pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seluruh 1.000 ulangan bootstrap mean menghasilkan nilai persis sama (SE = 0,00), pasti parameter 'dengan pengembalian' lupa diaktifkan. Latihan: Apa gejala jika data waktu (deret waktu berautokorelasi) di-bootstrap baris tunggal acak? Kunci: autokorelasi putus sehingga SE terlalu kecil (butuh block bootstrap).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan bug umum.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1A dan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SE = 0 menandakan sampel sangat presisi padahal itu bug tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>B. Ulangan terlalu sedikit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak buruk memakai B = 50 atau B = 100 untuk SK persentil atau p-value.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan fluktuasi acak besar pada ekor distribusi saat B terlalu kecil.</p>
  <h4>Poin bahasan</h4><p>Pada B = 50, batas P2,5 dan P97,5 hanya ditentukan oleh 1-2 nilai ekstrem acak sehingga SK berubah liar setiap dijalankan (Efron & Tibshirani, 1993, Ch. 13.4).</p>
  <h4>Definisi &amp; notasi</h4><p>B minimal 1.000 untuk SK/p; 5.000-10.000 bila p dekat 0,05.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas dengan 2-3 seed berbeda; jika melonjak lebih dari 5%, naikkan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua analis dengan B = 50 bisa memperoleh SK 95% berbeda jauh ([90; 120] vs [98; 138]) dari data yang persis sama. Latihan: Berapa SE_MC pada p = 0,05 saat B = 50? Kunci: sqrt(0,0475/50) = 0,0308 (terlalu lebar).</p>
  <h4>Batas Cakupan</h4><p>Menguatkan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Transparansi B.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan B kecil hanya karena 'hasilnya sudah keluar cepat'.</p>
  </details>
  <details>
  <summary><h3>C. Memakai bootstrap saat data sangat sedikit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya bootstrap nonparametrik pada n = 3 atau n = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan ruang sampel terlalu sempit sehingga cakupan SK bootstrap jauh di bawah 95%.</p>
  <h4>Poin bahasan</h4><p>Pada n sangat kecil (misal n kurang dari 8), ekor populasi sangat mungkin tidak terwakili sama sekali di sampel asli; akibatnya SK persentil bootstrap terlalu sempit (undercoverage) (Efron & Tibshirani, 1993, Ch. 13.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Undercoverage: cakupan nyata bisa 70-80% bukan 95%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada n kurang dari 8-10, utamakan uji permutasi eksak (untuk uji H_0) atau laporkan keterbatasan eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 data, seluruh nilai bootstrap terkunci di dalam [min(x), max(x)]; peluang sejati populasi jatuh di luar rentang 4 sampel sangat tinggi (2/(n+1) ≈ 40%). Latihan: Mana yang lebih sah di n=4 vs 4: SK persentil bootstrap atau uji permutasi eksak? Kunci: uji permutasi eksak untuk p-value H_0.</p>
  <h4>Batas Cakupan</h4><p>Peringatan n kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim SK persentil bootstrap dari n = 5 memiliki cakupan akurat 95%.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tindakan korektif praktis untuk setiap kesalahan Subbab A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki alur resampling bermasalah secara tuntas.</p>
  <h4>Poin bahasan</h4><p>Tiga perbaikan: (1) pastikan replace=True/False dan pasangan utuh; (2) naikkan B ≥ 1.000-10.000 dan catat seed; (3) pada n sangat kecil, hindari SK persentil sempit dan pakai uji permutasi eksak atau metode parametrik/t (Efron & Tibshirani, 1993, Ch. 13.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist koreksi 3 poin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ulang seluruh analisis setelah memperbaiki kode/parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah bootstrap korelasi dari pengacakan terpisah ke pengacakan pasangan utuh langsung memulihkan pusat distribusi r* ke sekitar r_obs. Latihan: Apa yang dilakukan bila p permutasi jatuh di 0,049 dengan B = 999? Kunci: ulangi dengan B = 9.999 agar SE_MC menyempit.</p>
  <h4>Batas Cakupan</h4><p>Prosedur praktis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 12 untuk blok latihan Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis catatan peringatan tanpa menaikkan B yang jelas terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan audit kesalahan dan bukti perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat jejak perubahan parameter resampling.</p>
  <h4>Poin bahasan</h4><p>Format: Kesalahan | Gejala Awal | Koreksi | Hasil Sesudah (Efron & Tibshirani, 1993, Ch. 13.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Log audit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seed lama dan baru untuk perbandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Log: Replace=False | se_boot=0,00 | ubah ke Replace=True, B=2000 | se_boot=10,54. Latihan: Mengapa bug Replace=False sangat mudah dikenali? Kunci: setiap ulangan menghasilkan nilai statistik identik persis.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 menuju latihan Bab 13-18.</p>
  <h4>Keterkaitan</h4><p>Keterlacakan analisis.</p>
  <h4>Kesalahan umum</h4><p>Menghapus jejak bug kode dari catatan kerja.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan bootstrap rata-rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal terhitung bertingkat untuk bootstrap rata-rata data kecil dan sedang.</p>
  <details>
  <summary><h3>A. Soal data kecil</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung mean, SD klasik, dan se_boot ilustrasi dari n = 4 data [10, 12, 14, 20].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung se_classic dan membandingkannya dengan 5 ulangan bootstrap.</p>
  <h4>Poin bahasan</h4><p>n=4, mean=14,0, SD=4,32, se_classic = 4,32/2 = 2,16; faktor koreksi sqrt(3/4) = 0,866 → se_boot teoritis ≈ 1,87 (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>C(2n-1, n) = C(7, 4) = 35 sampel unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata tiap ulangan yang diberikan lalu hitung SD-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi 5 rata-rata ulangan: [12,0; 13,0; 14,0; 15,0; 16,5] → rata-rata = 14,1; variansi = (4,41+1,21+0,01+0,81+5,76)/4 = 3,05 → se_boot = 1,75. Latihan: Berapa bias pada 5 ulangan tersebut? Kunci: 14,1 - 14,0 = +0,10.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi tangan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membagi variansi 5 ulangan dengan n=4 alih-alih B-1=4.</p>
  </details>
  <details>
  <summary><h3>B. Soal data sedang</h3></summary>
  <p><strong>Catatan:</strong> Latihan membaca ringkasan hasil B = 2.000 bootstrap pada n = 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung SK normal, persentil, dan basic serta membandingkan ketiganya.</p>
  <h4>Poin bahasan</h4><p>Diberi n=30, mean=52,4, se_boot=3,20, P2,5*=46,5, P97,5*=58,9 (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Normal = 52,4 +- 1,96*3,20; Basic = [2*52,4 - 58,9; 2*52,4 - 46,5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga selang dan bandingkan lebarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Normal = [46,13; 58,67] (lebar 12,54); Persentil = [46,50; 58,90] (lebar 12,40); Basic = [45,90; 58,30] (lebar 12,40). Latihan: Arah mana kemiringan sebaran bootstrap ini? Kunci: sedikit miring kanan (atas-t = 6,5 lebih dari t-bawah = 5,9).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi keluaran.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menggunakan P2,5 dan P97,5 pada batas SK Basic.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan menilai kelayakan B, faktor (n-1)/n, dan bias relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan tiga indikator diagnostik bootstrap dalam satu keputusan.</p>
  <h4>Poin bahasan</h4><p>Uji apakah B cukup, apakah |bias|/se kurang dari 0,25, dan apakah SK normal selaras dengan persentil (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 3 indikator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap indikator terhadap ambangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab B, selisih batas SK normal vs persentil kurang dari 0,4 (sangat kecil) sehingga distribusi cukup simetris. Latihan: Hitung faktor koreksi sqrt((n-1)/n) pada n = 30. Kunci: sqrt(29/30) = 0,9832.</p>
  <h4>Batas Cakupan</h4><p>Latihan diagnostik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2, 5, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan bias relatif.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan langkah demi langkah Subbab 13A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap hitungan akar, variansi, dan selang.</p>
  <h4>Poin bahasan</h4><p>Cek ulang jumlah kuadrat simpangan Subbab A dan kesamaan lebar Persentil vs Basic di Subbab B (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar Persentil == Lebar Basic selalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan secara aljabar: (2t - P2,5) - (2t - P97,5) = P97,5 - P2,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab B, 58,30 - 45,90 = 12,40 sama persis dengan 58,90 - 46,50 = 12,40 (terverifikasi). Latihan: Mengapa SK Persentil sedikit bergeser ke kanan dibanding Basic? Kunci: karena data sedikit miring kanan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 13A-C.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan lebar Persentil vs Basic boleh terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Latihan membuat 3 ulangan berukuran 4 dari [10, 12, 14, 20] dan menghitung x_bar*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penarikan dengan pengembalian dilakukan tepat.</p>
  <h4>Poin bahasan</h4><p>Pilih indeks dari {1,2,3,4} dengan pengembalian (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah nilai / 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat baik ulangan yang mengandung pencilan 20 maupun tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Ulangan [10, 10, 12, 14] → mean = 11,5; [10, 14, 20, 20] → mean = 16,0. Latihan: Berapa mean ulangan jika angka 20 terpilih 4 kali? Kunci: tepat 20,0 (maksimum mungkin).</p>
  <h4>Batas Cakupan</h4><p>Hanya melatih perhitungan tangan pada sampel sangat kecil untuk intuisi; simulasi skala penuh diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menulis sampel berukuran 5 padahal n=4.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek rentang mutlak yang mungkin dari x_bar* bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada rata-rata ulangan yang keluar dari [min(x), max(x)].</p>
  <h4>Poin bahasan</h4><p>Sifat konveks rata-rata: min(x) ≤ x_bar* ≤ max(x) selalu berlaku (Efron & Tibshirani, 1993, Ch. 6.2 & 12).</p>
  <h4>Definisi &amp; notasi</h4><p>10,0 ≤ x_bar* ≤ 20,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek nilai ekstrem ulangan terhadap batas data asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A, semua nilai [12,0 sampai 16,5] berada di dalam [10,0; 20,0]. Latihan: Mungkinkah memperoleh x_bar* = 21,5 dari data [10, 12, 14, 20]? Kunci: mustahil.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 menuju Bab 14.</p>
  <h4>Keterkaitan</h4><p>Cek batas valid.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyadari adanya salah ketik jika mean* melampaui max(x).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan uji permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal terhitung uji permutasi dua kelompok dan korelasi beserta pembahasannya.</p>
  <details>
  <summary><h3>A. Soal dua kelompok</h3></summary>
  <p><strong>Catatan:</strong> Latihan dua kelompok n_1 = 4, n_2 = 4 dengan pemisahan sempurna dan satu tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ruang C(8,4)=70, d_obs, dan p-value eksak.</p>
  <h4>Poin bahasan</h4><p>Kelompok A=[22,25,27,30] (mean 26,0), B=[12,14,16,18] (mean 15,0) → d_obs = +11,0 (Davison & Hinkley, 1997, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>C(8,4) = 70; p eksak 2 sisi = 2/70 = 0,0286.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak pembagian ekstrem |d*| ≥ |d_obs| dan bagi dengan 70.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pemisahan sempurna, hanya 2 dari 70 permutasi mencapai |d*| ≥ 11,0 → p eksak 2 sisi = 0,0286 ( kurang dari 0,05, tolak H_0). Latihan: Jika B memiliki 1 angka 23 menggantikan 18 (d_obs turun), apakah p menjadi ≥ 0,0286? Kunci: ya, bisa naik ke 4/70 atau 6/70.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup enumerasi eksak untuk sampel kecil n ≤ 5 per kelompok; sampel lebih besar memakai pendekatan Monte Carlo (Bab 7B).</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan ekor dua sisi sehingga menulis 1/70 = 0,0143.</p>
  </details>
  <details>
  <summary><h3>B. Soal korelasi</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung p_MC dari simulasi permutasi korelasi B = 9.999.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung p_MC = (b+1)/(B+1) dan galat Monte Carlo SE_MC.</p>
  <h4>Poin bahasan</h4><p>Diberi n = 12 pasang, r_obs = 0,68, B = 9.999, diperoleh b = 142 ulangan dengan |r*| ≥ 0,68 (Davison & Hinkley, 1997, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>p_MC = (142+1)/(9999+1) = 0,0143.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi p_MC dan SE_MC, lalu tentukan keputusan pada alpha = 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>p_MC = 143/10.000 = 0,0143 ( kurang dari 0,05, tolak H_0). SE_MC = sqrt(0,0143*0,9857/10000) = 0,0012 (sangat presisi). Latihan: Hitung p_MC bila hanya memakai B = 999 dan b = 14. Kunci: 15/1000 = 0,0150 (SE_MC = 0,0038).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi rumus p-value Monte Carlo untuk korelasi; pembangkitan bilangan acak berkinerja tinggi dibahas di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 8 & 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi b/B = 142/9999 tanpa koreksi +1.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung total permutasi eksak untuk tiga ukuran sampel berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan apakah enumerasi eksak layak atau wajib memakai Monte Carlo.</p>
  <h4>Poin bahasan</h4><p>Tiga kasus: (1) 2 kel n=4 vs 4; (2) 2 kel n=10 vs 10; (3) korelasi n=7 (Davison & Hinkley, 1997, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>C(8,4)=70; C(20,10)=184.756; 7!=5.040.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ruang sampel terhadap ambang praktis komputasi (misal ≤ 10.000).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 1 (70) dan Kasus 3 (5.040) sangat cepat untuk eksak; Kasus 2 (184.756) ideal untuk Monte Carlo B = 9.999. Latihan: Hitung C(10,5) untuk 2 kel n=5 vs 5. Kunci: 252 (sangat mudah eksak).</p>
  <h4>Batas Cakupan</h4><p>Keputusan eksak vs MC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1F dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permutasi eksak manual pada n=10 vs 10.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan cek silang seluruh soal Subbab 14A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketepatan faktorial, kombinasi, dan koreksi +1.</p>
  <h4>Poin bahasan</h4><p>Verifikasi C(8,4) = 8!/(4!4!) = 70 dan C(10,5) = 10!/(5!5!) = 252 (Davison & Hinkley, 1997, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi Davison-Hinkley wajib untuk MC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa p_MC selalu berada dalam (0, 1] dan tidak pernah nol persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh nilai p (0,0286; 0,0143; 0,0150) berada tepat dalam (0, 1] dan konsisten dengan nilai kritis alpha = 0,05. Latihan: Mengapa p_MC tidak memakai rumus koreksi +1 jika seluruh permutasi eksak dicacah? Kunci: karena sampel teramati asli sudah termasuk di dalam ruang eksak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 14A-C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan +1 ke pembilang dan penyebut pada enumerasi eksak.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek batas resolusi p_min pada uji permutasi dua kelompok kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari merencanakan studi dengan n terlalu kecil untuk alpha = 0,05.</p>
  <h4>Poin bahasan</h4><p>2/C(6,3) = 0,10 (terlalu besar); 2/C(8,4) = 0,0286 (mulai bisa menolak) (Davison & Hinkley, 1997, Ch. 4.2–4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>n minimum 2-sisi alpha=0,05: 4 vs 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek p_min sebelum mengumpulkan sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil ini identik dengan batas uji Mann-Whitney di Buku 30 Bab 17A. Latihan: Berapa p_min 1-sisi untuk 3 vs 3? Kunci: 1/20 = 0,05 (tepat pada batas).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 menuju soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4><p>Konsistensi lintas Buku 30-31.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan 3 vs 3 untuk uji permutasi 2 sisi alpha = 0,05.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita selang upah harian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan alur lengkap estimasi bootstrap pada studi kasus upah harian pekerja lepas.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak data upah harian n = 6 (ribu rupiah): [80, 90, 100, 110, 120, 160].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali adanya nilai tinggi 160 yang membuat distribusi sedikit miring kanan.</p>
  <h4>Poin bahasan</h4><p>n = 6, mean = 110,0, median = 105,0, SD = 28,28, min = 80, max = 160 (Efron & Tibshirani, 1993, Ch. 12–13).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih mean - median = +5,0 ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ringkasan deskriptif sebelum melakukan resampling.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pekerja berupah 160 menarik rata-rata 5 ribu di atas median. Latihan: Berapa galat baku klasik SD/sqrt(6)? Kunci: 11,55 ribu rupiah.</p>
  <h4>Batas Cakupan</h4><p>Data ilustrasi latihan.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pencilan 160 dan langsung berasumsi data normal.</p>
  </details>
  <details>
  <summary><h3>B. Membootstrap</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan simulasi bootstrap persentil (B = 2.000, seed = 42) untuk mean dan median.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan SE bootstrap, bias, dan batas SK 95% persentil.</p>
  <h4>Poin bahasan</h4><p>Hasil acuan mean: se_boot = 10,54, bias = +0,08, P2,5* = 91,7, P97,5* = 131,7 (Efron & Tibshirani, 1993, Ch. 12–13).</p>
  <h4>Definisi &amp; notasi</h4><p>B = 2.000, replace = True, n = 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan bootstrap pada nilai asli; catat baik mean maupun median sebagai pembanding ketahanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Median bootstrap menghasilkan estimasi di sekitar 105,0 dengan nilai diskret [95, 100, 105, 110, 115]. Latihan: Mengapa kita juga mencatat median meski target awal rata-rata? Kunci: memberi konteks saat data miring dan n kecil.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kasus.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2, 3B, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat seed sehingga angka tak dapat direproduksi.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan SK 95% persentil rata-rata upah harian [Rp91,7; Rp131,7] ribu secara jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan hasil estimasi beserta peringatan keterbatasan n = 6.</p>
  <h4>Poin bahasan</h4><p>Rentang lebar (Rp40,0 ribu) mencerminkan tingginya ketidakpastian akibat ukuran sampel kecil (Efron & Tibshirani, 1993, Ch. 12–13).</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran = Rp110,0 ribu; SK 95% = [Rp91,7; Rp131,7] ribu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan peringatan undercoverage di n = 6 (lihat Bab 12C).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel 6 pekerja, rata-rata upah memiliki rentang ketidakpastian yang cukup lebar dan berisiko belum mencakup variasi penuh populasi pekerja lepas. Latihan: Apa rekomendasi terpenting untuk survei berikutnya? Kunci: tambah ukuran sampel (misal n ≥ 30) agar SK menyempit dan cakupan lebih akurat.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi realistis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10C dan 12C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas Rp91,7-131,7 ribu menjamin 95% upah seluruh pekerja individu.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan tiga cek kualitas: rentang batas, kesesuaian faktor sqrt(5/6), dan lebar selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tidak ada galat hitung pada hasil kasus Bab 15.</p>
  <h4>Poin bahasan</h4><p>Cek 1: 80 ≤ 91,7 kurang dari 110,0 kurang dari 131,7 ≤ 160 (valid). Cek 2: se_boot = 10,54 == 0,9129*11,55 (tepat). Cek 3: jarak atas 21,7 lebih dari jarak bawah 18,3 (cocok miring kanan) (Efron & Tibshirani, 1993, Ch. 12–13).</p>
  <h4>Definisi &amp; notasi</h4><p>3/3 cek lolos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ketiga cek sebelum menulis laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh tiga cek lolos tanpa anomali. Latihan: Bila se_boot tercatat 2,15 ribu, apa dugaan kesalahan utamanya? Kunci: salah kode rumus atau pembagi.</p>
  <h4>Batas Cakupan</h4><p>Validasi kasus.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5B dan 10F.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan se_boot terhadap batas teoritis mean.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan arsip kasus upah harian dalam satu blok catatan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan seluruh angka, parameter B/seed, dan catatan peringatan n kecil.</p>
  <h4>Poin bahasan</h4><p>Blok: Data | n | B | Seed | Mean | SE_boot | SK 95% Persentil | Catatan (Efron & Tibshirani, 1993, Ch. 12–13).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satu angka tidak bertentangan antar kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Arsip: Upah harian (ribu Rp) | n=6 | B=2000 | seed=42 | mean=110,0 | se_boot=10,54 | SK 95%=[91,7; 131,7] | Catatan: n sangat kecil, rawan undercoverage. Latihan: Sebutkan 1 alternatif selain persentil yang lebih baik di data miring bila tersedia. Kunci: BCa (bias-corrected and accelerated).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 menuju Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan standar laporan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus peringatan ukuran sampel kecil.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir galat baku</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan galat baku bootstrap terhadap rumus analitik di beberapa jenis statistik dan skenario.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan se_boot vs rumus klasik pada data simetris vs data berpencilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kapan se_boot sejalan dengan rumus klasik dan kapan bootstrap memberi nilai tambah.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: mean (rumus klasik tersedia). Kasus 2: median (rumus klasik butuh estimasi densitas f(m) yang rumit). Kasus 3: korelasi r dekat 1 (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan 3 statistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan untuk melatih intuisi besarnya SE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data upah n=6, se_boot mean (10,54) sejalan dengan rumus klasik ber-koreksi, sedangkan untuk rasio/median bootstrap bekerja langsung tanpa rumus densitas. Latihan: Statistik mana yang paling diuntungkan dari SE bootstrap? Kunci: median, IQR, rasio, dan korelasi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung rumus densitas manual untuk median di n=6.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Mengecek skala penurunan se_boot sebanding 1/sqrt(n) saat ukuran sampel bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa se_boot menyusut secara wajar ketika n diperbesar.</p>
  <h4>Poin bahasan</h4><p>Jika n naik 4 kali lipat (dari 10 ke 40) dari populasi serupa, se_boot menyusut sekitar separuhnya (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>SE(4n) ≈ 0,5 * SE(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil se_boot terhadap ekspektasi hukum 1/sqrt(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika n=10 memberi se_boot = 8,0 maka pada n=40 perkiraan se_boot adalah 8,0 / sqrt(4) = 4,0. Latihan: Jika n naik dari 25 ke 100, berapa faktor penurunan SE? Kunci: 1/sqrt(4) = 0,50 (setengahnya).</p>
  <h4>Batas Cakupan</h4><p>Cek skala logis.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan SE menyusut seperempat saat n naik 4 kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan keandalan se_boot berdasarkan kestabilan antar-seed dan besar bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah se_boot siap digunakan sebagai dasar inferensi.</p>
  <h4>Poin bahasan</h4><p>Kriteria siap pakai: B memadai, variasi antar 3 seed kurang dari 3%, dan unit resampling sudah sesuai struktur data (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan 3 syarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan status kestabilan SE bersama angkanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 3 seed (B=2.000) memberi [10,48; 10,54; 10,59], variasi hanya ~1% sehingga se_boot sangat andal. Latihan: Apa yang paling perlu diperbaiki bila variasi antar seed mencapai 18%? Kunci: naikkan nilai B.</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi SE.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 16A-B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji kestabilan seed.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ringkas perbandingan se_analitik vs se_boot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan tiga statistik sekaligus dalam format seragam.</p>
  <h4>Poin bahasan</h4><p>Kolom: Statistik | n | B | se_analitik | se_boot | Catatan (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkas & jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi 'Tidak tertutup' pada kolom analitik untuk statistik nonlinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Mean: 10,54 vs 10,54 (cocok). Baris Median: tidak tertutup vs se_boot. Latihan: Mengapa kolom B tetap dicatat? Kunci: indikator ketelitian simulasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur format tabel perbandingan se_analitik dan se_boot untuk ringkasan galat baku; pelaporan proyek komputasi penuh dibahas di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan keterangan faktor (n-1)/n saat membandingkan mean.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menarik ulang contoh</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan selisih relatif antara se_boot dan se_analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah selisih masih dalam rentang acakan wajar.</p>
  <h4>Poin bahasan</h4><p>Selisih % = |se_boot - se_analitik| / se_analitik * 100% (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang wajar: kurang dari 5% pada B ≥ 1.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai absolut selisih lalu bagi dengan se_analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika se_analitik = 2,40 dan se_boot = 2,31 → selisih = 0,09/2,40 = 3,75% (wajar). Latihan: Hitung selisih % bila se_boot = 1,20 (setengahnya). Kunci: 50% (curigai salah ukuran sampel ulangan atau bug kode).</p>
  <h4>Batas Cakupan</h4><p>Latihan numerik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan se_boot padahal yang jadi patokan adalah se_analitik.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi antara se_boot dan lebar SK 95% (lebar ≈ 3,92 * se_boot bila normal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah skala atau salah kuantil dengan satu rasio cepat.</p>
  <h4>Poin bahasan</h4><p>Pada distribusi normal, (P97,5 - P2,5) / se_boot ≈ 3,92 (Efron & Tibshirani, 1993, Ch. 6.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio lebar/SE ≈ 3,92 (normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio tersebut untuk memeriksa apakah distribusi hampir normal atau miring/berekor berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 15B: lebar = 131,7 - 91,7 = 40,0; se_boot = 10,54 → rasio = 40,0/10,54 = 3,80 (dekat 3,92, wajar). Latihan: Jika rasio = 1,96, kesalahan apa yang mungkin terjadi? Kunci: tertukar mengambil kuantil SK 68% atau lupa mengali 2.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 menuju Bab 17.</p>
  <h4>Keterkaitan</h4><p>Uji cepat rasio lebar/SE.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah mengecek rasio lebar SK terhadap SE.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Resampling dan data terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti batas praktis resampling pada ukuran sampel sangat kecil (n kurang dari 10) serta strategi mitigasi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku bootstrap SK vs permutasi eksak pada sampel kecil n = 4 vs 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa uji permutasi tetap sah sementara SK bootstrap rapuh di n kecil.</p>
  <h4>Poin bahasan</h4><p>Uji permutasi eksak memiliki tingkat galat Tipe I tepat terkontrol di bawah H_0 meski n = 4 vs 4 (2/70 = 0,0286); sebaliknya SK persentil bootstrap bisa mengalami undercoverage berat (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi = exact finite-sample; Bootstrap = asymptotic.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan permutasi eksak untuk pengujian hipotesis di n kecil, dan berhati-hatilah memakai SK bootstrap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4 per kelompok, permutasi eksak selalu jujur memberi p_min = 0,0286; sementara bootstrap persentil rata-rata sering meleset mencakup parameter populasi. Latihan: Kapan bootstrap SK mulai cukup andal secara umum? Kunci: umumnya disarankan n ≥ 20-30 untuk distribusi yang tidak terlalu miring.</p>
  <h4>Batas Cakupan</h4><p>Panduan kehati-hatian.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menyetarakan keabsahan sampel kecil antara permutasi dan bootstrap.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang bahwa rentang sampel asli [min, max] gagal memuat median populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas fisik keterwakilan sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk median populasi m dan sampel acak kontinu berukuran n, P(m kurang dari min atau m lebih dari max) = 2 * (0,5)^n = 0,5^{n-1} (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>P(median di luar [min, max]) = 1 / 2^{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rumus untuk n = 4, 6, dan 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n=4: P = 1/8 = 12,5% sampel bahkan tidak mengapit median populasi; pada n=6: P = 1/32 = 3,1%; pada n=10: P = 1/512 = 0,2%. Latihan: Hitung untuk n = 5. Kunci: 1/16 = 6,25%.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi matematis tajam.</p>
  <h4>Keterkaitan</h4><p>Mendukung Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Mengira 5 data acak pasti sudah mencakup median dan ekor populasi.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rekomendasi analisis untuk data terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alternatif terbaik ketika n kurang dari 10.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi: (1) uji H_0 pakai permutasi eksak atau uji nonparametrik eksak (Buku 30); (2) sajikan seluruh titik data mentah; (3) perlakukan estimasi SK sebagai indikasi eksploratif (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi titik data mentah di n kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot/cantumkan seluruh angka mentah bila n ≤ 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laporan n = 6 upah, menampilkan keenam angka [80, 90, 100, 110, 120, 160] jauh lebih informatif daripada hanya menampilkan SK. Latihan: Sebutkan 1 alternatif SK selain bootstrap jika normalitas masuk akal di n=6. Kunci: selang t Student klasik.</p>
  <h4>Batas Cakupan</h4><p>Etika pelaporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan n kecil di balik simulasi B = 10.000.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist 4 item untuk laporan data terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca memahami batas keandalan.</p>
  <h4>Poin bahasan</h4><p>Checklist: (1) cantumkan semua nilai mentah; (2) pakai p eksak; (3) tandai peringatan undercoverage jika memakai SK bootstrap; (4) sarankan ukuran sampel replikasi (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>4/4 poin peringatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan blok peringatan ini tepat di bawah tabel hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh catatan: 'Karena n=4 vs 4, digunakan uji permutasi eksak (C(8,4)=70); seluruh data mentah ditampilkan untuk transparansi.' Latihan: Mengapa peringatan undercoverage tidak dibutuhkan pada uji permutasi eksak? Kunci: karena sifat eksak permutasi mengontrol galat Tipe I pada ukuran sampel berhingga.</p>
  <h4>Batas Cakupan</h4><p>Format standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak menuliskan peringatan keterbatasan pada n kurang dari 10.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sebaran hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek jumlah kombinasi unik C(2n-1, n) vs B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak memboroskan komputasi pada ruang sampel sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Pada n=4 hanya ada 35 sampel bootstrap unik; menjalankan B=10.000 acak hanya mengulang-ulang 35 kombinasi itu (Davison & Hinkley, 1997, Ch. 2 & 4).</p>
  <h4>Definisi &amp; notasi</h4><p>n=4 → 35 unik; n=5 → 126 unik; n=6 → 462 unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai B terhadap C(2n-1, n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=4, enumerasi eksak 35 kombinasi (berbobot multinomial) jauh lebih rapi daripada acakan B=10.000. Latihan: Berapa banyak sampel bootstrap unik untuk n = 5? Kunci: C(9,5) = 126.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Kontrol efisiensi.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan B pada n=4 menghasilkan kombinasi data yang benar-benar baru.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus uji beda dua kelompok kecil</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai analisis penuh uji permutasi eksak dan bootstrap pelengkap pada dua kelompok kecil (n_1 = n_2 = 4).</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan data skor kinerja dua metode pelatihan kecil (A dan B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek desain independen, seluruh titik data mentah, mean, dan median.</p>
  <h4>Poin bahasan</h4><p>Metode A=[22, 25, 27, 30] (n1=4, mean=26,0, median=26,0); Metode B=[12, 14, 16, 18] (n2=4, mean=15,0, median=15,0); selisih mean d_obs = +11,0 (Efron & Tibshirani, 1993, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>N = 8; d_obs = +11,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan 8 peserta berbeda (bukan 4 peserta diukur dua kali) dan tidak ada data hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh skor Metode A berada di atas rentang Metode B (pemisahan penuh). Latihan: Jika 4 peserta yang sama mengikuti A lalu B, berapa total permutasi tanda? Kunci: 2^4 = 16 (p_min 2-sisi = 2/16 = 0,125).</p>
  <h4>Batas Cakupan</h4><p>Data ilustrasi latihan.</p>
  <h4>Keterkaitan</h4><p>Memakai contoh Bab 7C dan 14A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan permutasi dua kelompok bebas pada desain berpasangan.</p>
  </details>
  <details>
  <summary><h3>B. Menguji</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji permutasi eksak penuh C(8,4) = 70 beserta pelaporan bootstrap selisih sebagai konteks eksploratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung p-value eksak dua sisi dan memverifikasi kesamaan dengan Mann-Whitney.</p>
  <h4>Poin bahasan</h4><p>Dari 70 pembagian label, tepat 2 pembagian memberi |d*| ≥ 11,0 (seluruh A di atas B, atau sebaliknya) → p eksak 2 sisi = 2/70 = 0,0286 ( kurang dari 0,05, tolak H_0) (Efron & Tibshirani, 1993, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>p eksak = 2/70 = 0,0286 (setara Mann-Whitney U=0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_obs, cacah permutasi ekstrem, laporkan p eksak, lalu tampilkan titik data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak ada asumsi normalitas yang diperlukan dan tingkat galat Tipe I tepat terkontrol pada alpha = 0,05. Latihan: Jika nilai 22 di Metode A turun jadi 17 (tumpang tindih ringan dengan 18 di B), apakah p tetap 0,0286? Kunci: tidak, ada permutasi lain yang menyamai/melampaui d_obs sehingga p naik.</p>
  <h4>Batas Cakupan</h4><p>Eksak berhingga.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7, 14, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan Z normal tanpa peringatan pada n = 4 vs 4.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun simpulan operasional hati-hati dari pemisahan sempurna n = 4 vs 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan bukti statistik signifikan (p = 0,0286) dengan ukuran sampel sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Terdapat bukti awal bahwa Metode A unggul (+11,0 poin rata-rata), namun sampel 4 vs 4 tetap rentan terhadap perubahan individu sehingga perlu replikasi skala lebih besar (Efron & Tibshirani, 1993, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Tolak H_0 (p = 0,0286); bukti awal kuat namun perlu validasi ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari klaim kepastian absolut pada uji coba pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi praktis: uji coba Metode A dapat diperluas ke kelompok lebih besar (misal n ≥ 20 per metode) sebelum kebijakan penuh diterapkan. Latihan: Mengapa kita tidak mengandalkan SK persentil bootstrap di n=4 vs 4 ini sebagai bukti utama? Kunci: rawan undercoverage di sampel sangat kecil (Bab 12C & 17A).</p>
  <h4>Batas Cakupan</h4><p>Keputusan berbasis bukti proporsional.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10C dan Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kebijakan mahal ke seluruh organisasi hanya dari uji coba n = 4 vs 4.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif satu halaman hasil uji beda dua kelompok kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tabel data mentah, statistik d_obs, p permutasi eksak, dan rekomendasi replikasi.</p>
  <h4>Poin bahasan</h4><p>Isi laporan: tujuan, seluruh 8 data mentah, hasil mean/median, uji permutasi eksak C(8,4)=70, p=0,0286, serta rekomendasi uji ulang n lebih besar (Efron & Tibshirani, 1993, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka utama: d_obs=+11,0 | p_eksak=0,0286 | n=4 vs 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan catatan bahwa uji permutasi eksak dipilih karena n kecil dan tanpa asumsi normalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan ringkas memaparkan keunggulan Metode A sebesar +11,0 poin dengan p = 0,0286 dan menandai status temuan sebagai bukti awal yang layak diuji pada sampel konfirmasi. Latihan: Mengapa menuliskan 'tanpa pengembalian' di metodologi membantu reviewer? Kunci: menegaskan ini adalah uji permutasi, bukan bootstrap.</p>
  <h4>Batas Cakupan</h4><p>Struktur laporan akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18A-C.</p>
  <h4>Kesalahan umum</h4><p>Menghapus angka data mentah dari laporan n kecil.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menutup Blueprint Buku 31 dengan arsip lengkap dan rujukan ke buku berikutnya di Rumpun 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan kelengkapan struktur, rujukan pustaka, dan posisi dalam rangkaian Statistika.</p>
  <h4>Poin bahasan</h4><p>Arsip: 18 bab, 96 subbab, seluruh contoh bootstrap dan permutasi terverifikasi, rujukan Efron &amp; Tibshirani (1993, Ch. 15) serta Davison &amp; Hinkley (1997, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Lanjutan Rumpun 07: Buku 32 (Pengantar Statistika Bayes).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan data mentah, seed simulasi, dan rujukan buku teks utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Blueprint Buku 31 tuntas dan menjadi jembatan komputasional menuju pendekatan probabilistik penuh di Buku 32 (Statistika Bayes). Latihan: Sebutkan perbedaan utama antara resampling (Buku 31) dan metode nonparametrik peringkat (Buku 30). Kunci: resampling memakai data asli berulang kali, sedangkan uji peringkat mengubah data menjadi urutan 1...N.</p>
  <h4>Batas Cakupan</h4><p>Penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Buku 32 pada Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Menutup arsip tanpa menyebut rujukan utama Efron & Tibshirani (1993).</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Efron, B., &amp; Tibshirani, R. J. (1993). <em>An Introduction to the Bootstrap</em> (Ch. 4, 5, 6, 7, 12, 13, 14, 15). Chapman &amp; Hall/CRC.</li>
<li>Davison, A. C., &amp; Hinkley, D. V. (1997). <em>Bootstrap Methods and Their Application</em> (Ch. 1, 2, 4, 5, 6). Cambridge University Press. DOI: 10.1017/CBO9780511802843.</li>
</ul>
