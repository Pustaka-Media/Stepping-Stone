<h1>Blueprint Buku 23 — Pengolahan Citra: Sampling, Kuantisasi, dan Histogram</h1>

<p><strong>Seri:</strong> Stepping-Stone · 08. Ilmu Komputer · 03. Grafika, Antarmuka, dan Multimedia · Pengolahan Citra dan Video</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas fondasi pengolahan citra digital mulai dari pembentukan citra, sampling spasial 2D, kuantisasi intensitas, konektivitas piksel, ruang warna dasar, transformasi intensitas titik, analisis dan manipulasi histogram (stretching, equalization, specification, CLAHE), pengambangan (global, Otsu, adaptif), konvolusi dan korelasi spasial, filter penghalus linear (box, Gaussian) serta non-linear (median, bilateral), penajaman (Laplacian, Unsharp Masking, high-boost), deteksi tepi gradien (Roberts, Prewitt, Sobel, Scharr) dan Canny, pengolahan domain frekuensi (DFT 2D, low-pass, high-pass, notch), metrik evaluasi kualitas citra (MSE, PSNR, SSIM), hingga tiga studi kasus pipeline (kamera digital, citra medis, QC industri). Buku ini <strong>tidak</strong> membahas ekstraksi fitur deskriptor, segmentasi semantik, deteksi objek, pelacakan, maupun visi komputer berbasis pembelajaran mendalam (cakupan Buku 24 dan seterusnya).</p>
<p><strong>Prasyarat:</strong> Pemahaman dasar aljabar matriks, kalkulus turunan parsial, probabilitas diskret, serta logika pemrograman array dua dimensi.</p>
<p><strong>Tujuan Pembelajaran Utama:</strong> Setelah mempelajari buku ini, pembaca mampu merancang, menghitung, menerapkan, dan mengaudit pipeline pengolahan citra digital klasik yang bebas luapan tipe data, terukur dengan metrik objektif, serta selaras dengan literatur primer (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022; Szeliski, 2022).</p>

<h2>Daftar Bab Buku 23</h2>

<details open><summary><h2>Bab 1: Peta Pengolahan Citra Digital dan Pembentukan Citra</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ruang lingkup pengolahan citra digital (image processing), hubungan fisis cahaya dan sensor kamera, hierarki operasi titik hingga global, serta menegaskan batas cakupan terhadap visi komputer (Buku 24-29).</p>

<details open><summary><h3>A. Definisi citra digital sebagai fungsi intensitas diskret dua dimensi</h3></summary>
<p><strong>Catatan:</strong> Membedakan citra kontinu di alam dari matriks sampel diskret yang diproses komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merepresentasikan citra digital sebagai fungsi f(x, y) berdomain diskret dan menghitung kebutuhan memori mentahnya (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Koordinat baris-kolom (x, y), resolusi spasial M x N, jumlah tingkat intensitas L = 2^k, serta perbedaan konvensi sumbu citra vs koordinat Kartesian.</p>
<h4>Definisi & notasi</h4>
<p>Citra digital monokrom adalah matriks dua dimensi f(x, y) berukuran M baris dan N kolom dengan setiap elemen (piksel) menyimpan nilai intensitas diskret dalam rentang [0, L-1]. Pada konvensi citra, titik asal (0, 0) berada di pojok kiri atas (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran penyimpanan mentah (tanpa kompresi) dalam bit adalah b = M x N x k x C, dengan k kedalaman bit per kanal (bit depth) dan C jumlah kanal warna (1 untuk grayscale, 3 untuk RGB).</p>
<h4>Contoh & latihan</h4>
<p>Citra RGB 8-bit berukuran 1.920 x 1.080 (Full HD) membutuhkan b = 1.920 x 1.080 x 8 x 3 = 49.766.400 bit = 6.220.800 byte (sekitar 5,93 MiB) di memori RAM tanpa kompresi. Latihan: hitung kebutuhan memori untuk citra medis grayscale 16-bit berukuran 2.048 x 2.048 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format wadah terkompresi lanjutan seperti HEIF atau video codec (lihat buku lanjutan pengolahan video).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan matematis bagi sampling (Bab 2), kuantisasi (Bab 3), dan indeksasi piksel (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan sumbu (x, y) antara notasi matematis (kolom, baris) dan pengindeksan array NumPy/OpenCV (baris, kolom) sehingga menimbulkan bug indeks di luar batas.</p>
</details>

<details open><summary><h3>B. Model pembentukan citra sederhana: iluminasi dan reflektansi</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan nilai piksel yang tercatat sensor dengan kondisi pencahayaan dan sifat permukaan objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memisahkan komponen iluminasi i(x, y) dan reflektansi r(x, y) pada model pembentukan citra serta menjelaskan dampaknya pada kontras (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perkalian i(x, y) x r(x, y), rentang fisis reflektansi (0 untuk penyerapan total sampai 1 untuk pantulan total), dan rentang dinamis adegan.</p>
<h4>Definisi & notasi</h4>
<p>Menurut model pembentukan citra standar, intensitas f(x, y) merupakan hasil kali komponen iluminasi i(x, y) (jumlah cahaya yang jatuh pada adegan) dan reflektansi r(x, y) (fraksi cahaya yang dipantulkan permukaan objek) (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>f(x, y) = i(x, y) x r(x, y), dengan syarat 0 < i(x, y) < inf dan 0 < r(x, y) < 1. Dalam domain logaritmik, ln f(x, y) = ln i(x, y) + ln r(x, y) sehingga pencahayaan tak merata dapat dimodelkan sebagai komponen frekuensi rendah aditif.</p>
<h4>Contoh & latihan</h4>
<p>Bila kertas putih memiliki r = 0,80 dan teks hitam memiliki r = 0,05 di bawah lampu seragam i = 1.000 lux, rasio kontras objek adalah 0,80 / 0,05 = 16 : 1. Saat bayangan menurunkan i menjadi 200 lux di sebagian halaman, kertas putih di area gelap tampak lebih gelap (160) dibanding batas tertentu area terang. Latihan: jelaskan mengapa pengambangan global tunggal gagal pada dokumen berbayang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model BRDF kompleks dan ray tracing grafika 3D.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan motivasi transformasi logaritmik (Bab 6), CLAHE (Bab 10), dan thresholding adaptif (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dua piksel bernilai intensitas sama pada sebuah foto selalu berasal dari bahan permukaan yang sama tanpa memperhitungkan variasi iluminasi.</p>
</details>

<details open><summary><h3>C. Taksonomi operasi pengolahan citra: titik, lokal, dan global</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan seluruh algoritma buku ke dalam tiga kelas berdasarkan jumlah piksel masukan yang menentukan satu piksel keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan operator seperti koreksi gamma, konvolusi Sobel, dan ekualisasi histogram ke kategori titik, lokal/ketetanggaan, atau global (Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kompleksitas komputasi O(MN) vs O(MN K^2), ketergantungan pada statistik seluruh citra, dan pola akses memori paralel.</p>
<h4>Definisi & notasi</h4>
<p>Operasi titik (point operation) menghitung g(x, y) hanya dari f(x, y). Operasi lokal (neighborhood/window operation) menghitung g(x, y) dari jendela K x K di sekitar (x, y). Operasi global membutuhkan informasi dari seluruh piksel citra f (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Titik: g(x, y) = T(f(x, y)); Lokal: g(x, y) = T_W(f(x+i, y+j) untuk (i,j) in W); Global: g(x, y) = T_G(f(x, y), H_f) dengan H_f sebagai histogram seluruh citra.</p>
<h4>Contoh & latihan</h4>
<p>Konversi grayscale dan koreksi gamma adalah operasi titik (dapat dipercepat dengan lookup table 256 entri untuk citra 8-bit). Blur Gaussian dan Sobel adalah operasi lokal. Histogram equalization global membutuhkan dua lintasan citra. Latihan: kelompokkan 6 operator (negatif, median 3x3, Otsu, Canny, stretching, bilateral) ke tiga kelas tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur GPU/CUDA tingkat perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta navigasi seluruh Bab 6-11 (titik &amp; global) dan Bab 12-17 (lokal/konvolusi).</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan operasi titik 8-bit dengan perhitungan fungsi pangkat float per piksel berulang pada citra jutaan piksel alih-alih lookup table.</p>
</details>

<details open><summary><h3>D. Akuisisi citra, sensor CMOS/CCD, dan filter warna Bayer</h3></summary>
<p><strong>Catatan:</strong> Menguraikan cara foton cahaya diubah menjadi array angka digital di dalam kamera modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan susunan mosaik RGGB Bayer pada sensor kamera tunggal dan peran demosaicing dasar dalam menghasilkan citra RGB (Szeliski, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Sensitivitas spektral fotodioda, pola RGGB (50% hijau, 25% merah, 25% biru), derau tembak (shot noise) dan derau baca (read noise), serta rasio sinyal terhadap derau.</p>
<h4>Definisi & notasi</h4>
<p>Sensor kamera warna umumnya hanya mengukur satu kanal intensitas per fotosit melalui Color Filter Array (CFA) seperti pola Bayer RGGB. Komposisi 50% kanal hijau dipilih karena kepekaan puncak mata manusia terhadap luminansi berada di pita hijau (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Rasio sampling Bayer: dalam setiap blok 2 x 2 piksel terdapat 2 sampel hijau (G), 1 sampel merah (R), dan 1 sampel biru (B). Untuk membentuk citra RGB penuh berukuran M x N, algoritma demosaicing menginterpolasi dua kanal warna yang hilang di setiap piksel.</p>
<h4>Contoh & latihan</h4>
<p>Pada sensor 12 megapiksel (4.000 x 3.000 fotosit), jumlah fotosit hijau adalah 6 juta, merah 3 juta, dan biru 3 juta. Tanpa interpolasi demosaicing, ukuran data RAW hanya 12 juta nilai intensitas (bukan 36 juta). Latihan: hitung ukuran byte file RAW 12-bit tanpa kompresi untuk sensor 12 MP.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optika lensa fisika mendalam seperti aberasi kromatik orde tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori sampling Bab 2 dengan warna aliasing (moiré) pada kamera nyata serta bab studi kasus kamera (Bab 20.A).</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap piksel kamera digital standar menangkap informasi R, G, dan B secara fisik terpisah di lokasi titik yang persis sama.</p>
</details>

<details open><summary><h3>E. Alur kerja standar pemrosesan citra: akuisisi hingga pasca-evaluasi</h3></summary>
<p><strong>Catatan:</strong> Menyusun kerangka kerja teknis yang dapat diulang untuk eksperimen maupun aplikasi produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang pipeline berurutan dari pembacaan citra, pra-pemrosesan, pemrosesan inti, hingga verifikasi metrik kualitas (Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Tahap akuisisi -> pra-pemrosesan (normalisasi/denoising) -> peningkatan kontras/histogram -> ekstraksi fitur lokal/tepi -> evaluasi kuantitatif &amp; visual.</p>
<h4>Definisi & notasi</h4>
<p>Pipeline pengolahan citra yang baik selalu mengendalikan tipe data numerik (uint8 vs float32/float64) di antara tiap tahap untuk mencegah overflow, underflow, dan pemotongan nilai (truncation).</p>
<h4>Rumus & prosedur</h4>
<p>Aturan tipe data aman: konversi citra masukan uint8 [0, 255] ke float32 [0,0, 1,0] sebelum konvolusi atau operasi aritmetika, lakukan clamping [0,0, 1,0] di akhir, lalu kembalikan ke uint8 dengan pembulatan round(255 x I).</p>
<h4>Contoh & latihan</h4>
<p>Jika dua citra uint8 dengan nilai piksel 200 dan 100 langsung dijumlahkan pada aritmetika modulo 8-bit, hasilnya dapat wrap-around menjadi 44 alih-alih tersaturasi ke 255. Latihan: tuliskan alur aman 4 langkah untuk menghitung selisih absolut |I_1 - I_2| pada OpenCV/NumPy.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup arsitektur deployment cloud besar atau MLOps visi komputer.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan rekayasa untuk seluruh contoh kode dan latihan pada Bab 2 sampai Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan clipping/saturasi nilai piksel negatif hasil filter Laplacian atau Sobel saat langsung mengonversi array float kembali ke uint8.</p>
</details>

<details open><summary><h3>F. Batas cakupan buku terhadap visi komputer (Buku 24-29)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan pemisahan tegas antara pengolahan citra (input citra -> output citra/fitur dasar) dan visi komputer tingkat lanjut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan persoalan pengolahan citra (Buku 23) dari klasifikasi objek, deteksi berbasis CNN, segmentasi semantik, dan estimasi pose pada visi komputer (Buku 24-29) (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Batas keluaran citra-ke-citra vs citra-ke-interpretasi semantik, peran Canny/Otsu sebagai pra-pemrosesan visi komputer, dan pemetaan buku tetangga.</p>
<h4>Definisi & notasi</h4>
<p>Pengolahan citra berfokus pada peningkatan kualitas visual, restorasi derau, transformasi intensitas/histogram, serta ekstraksi tepi dan gradien dasar. Visi komputer berfokus pada pemahaman makna objek, pengenalan pola, geometri 3D, dan pembelajaran mendalam.</p>
<h4>Rumus & prosedur</h4>
<p>Uji batas sederhana: operasi dengan masukan citra dan keluaran citra baru atau statistik intensitas/tepi (histogram, peta tepi biner) masuk ke Buku 23. Operasi yang memprediksi label kelas semantik ('kucing', 'tumor ganas', 'rambu lalu lintas') diserahkan ke Buku 24-29.</p>
<h4>Contoh & latihan</h4>
<p>Dalam sistem inspeksi mutu pabrik, meratakan pencahayaan memakai CLAHE dan mengekstrak tepi retakan memakai Canny adalah ranah Buku 23; melatih jaringan saraf untuk mengklasifikasikan jenis cacat produk adalah ranah visi komputer. Latihan: petakan 6 tugas teknis ke Buku 23 atau Buku 24-29.</p>
<h4>Batas Cakupan</h4>
<p>Buku ini tidak membahas CNN, Vision Transformer, YOLO, maupun pelacakan objek multi-frame.</p>
<h4>Keterkaitan</h4>
<p>Mengunci ruang lingkup sebelum masuk ke dasar matematis sampling dan kuantisasi pada Bab 2-3.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan materi pelatihan jaringan klasifikasi gambar ke dalam buku fondasi pengolahan citra klasik sehingga kedalaman sampling, histogram, dan filter tergerus.</p>
</details>

</details>

<details open><summary><h2>Bab 2: Sampling Spasial, Teorema Nyquist-Shannon 2D, dan Aliasing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan proses diskretisasi koordinat ruang kontinu menjadi grid piksel, syarat rekonstruksi tanpa kehilangan informasi menurut Nyquist-Shannon 2D, fenomena aliasing/moiré, serta teknik anti-aliasing dan interpolasi spasial.</p>

<details open><summary><h3>A. Sampling spasial seragam dan representasi grid piksel 2D</h3></summary>
<p><strong>Catatan:</strong> Memodelkan pengambilan nilai intensitas pada titik-titik diskret berjarak tetap (delta_x, delta_y).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan hubungan antara kerapatan sampel (DPI/PPI), ukuran fisik objek, dan dimensi matriks piksel M x N (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Fungsi sisir Dirac 2D (Dirac comb), frekuensi sampling spasial f_(sx) = 1/delta_x dan f_(sy) = 1/delta_y, serta satuan siklus per milimeter atau piksel per inci.</p>
<h4>Definisi & notasi</h4>
<p>Sampling spasial mendiskretkan koordinat kontinu (x, y) menjadi titik grid (m delta_x, n delta_y). Resolusi spasial menyatakan detail terkecil yang masih dapat dibedakan, umumnya dinyatakan dalam DPI (dots per inch), PPI (pixels per inch), atau line pairs per mm (lp/mm).</p>
<h4>Rumus & prosedur</h4>
<p>Jumlah piksel untuk area fisik W_cm x H_cm pada kerapatan R PPI adalah N = round((W_cm / 2,54) x R) dan M = round((H_cm / 2,54) x R).</p>
<h4>Contoh & latihan</h4>
<p>Memindai dokumen A4 (21,0 x 29,7 cm) pada 300 PPI menghasilkan citra selebar round(21,0 / 2,54 x 300) = 2.480 piksel dan setinggi round(29,7 / 2,54 x 300) = 3.508 piksel (~8,70 megapiksel). Latihan: hitung dimensi piksel kartu KTP (8,56 x 5,40 cm) pada resolusi 600 PPI.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sampling non-seragam atau compressed sensing.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan syarat frekuensi Nyquist pada 2.B dan kuantisasi intensitas pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan ukuran piksel total (megapiksel) dengan resolusi spasial sejati tanpa memperhitungkan ketajaman optik lensa dan ukuran fisik adegan.</p>
</details>

<details open><summary><h3>B. Teorema sampling Nyquist-Shannon 2D dan frekuensi Nyquist</h3></summary>
<p><strong>Catatan:</strong> Menetapkan batas bawah kerapatan sampling agar pola periodik citra dapat direkonstruksi tanpa distorsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung frekuensi Nyquist 2D (f_N = f_s / 2) dan menentukan laju sampling minimum untuk mencegah tumpang tindih spektrum (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Replikasi spektrum Fourier 2D pada kelipatan frekuensi sampling, bandlimited image, dan syarat f_sx > 2 u_max serta f_sy > 2 v_max.</p>
<h4>Definisi & notasi</h4>
<p>Suatu citra terbatas pita (bandlimited) dengan frekuensi spasial tertinggi u_max (siklus/mm) dapat direkonstruksi sempurna bila laju sampling memenuhi syarat Nyquist-Shannon: f_s > 2 u_max (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Frekuensi Nyquist f_N = f_s / 2. Dalam satuan siklus per piksel, batas frekuensi tertinggi yang dapat diwakili secara unik tanpa aliasing adalah 0,5 siklus/piksel (pola hitam-putih bergantian tiap satu piksel).</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah pola kisi logam di inspeksi pabrik memiliki 20 garis hitam-putih per milimeter (u_max = 20 lp/mm), kamera harus memiliki laju sampling minimal f_s > 2 x 20 = 40 sampel/mm (ukuran piksel efektif <= 25 mikrometer). Latihan: tentukan batas resolusi maksimum (lp/mm) sensor kamera dengan ukuran piksel efektif 50 mikrometer.</p>
<h4>Batas Cakupan</h4>
<p>Teori sampling sinyal 1D audio tidak diulang (lihat Buku 28).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemahaman fenomena aliasing (2.C) dan filter frekuensi rendah (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Memindai objek bertekstur sangat halus pada laju tepat 2 x u_max dengan fase bergeser setengah periode (90 derajat) sehingga seluruh garis kontras rata menjadi abu-abu.</p>
</details>

<details open><summary><h3>C. Fenomena aliasing spasial, pola moiré, dan filter anti-aliasing optik</h3></summary>
<p><strong>Catatan:</strong> Menganalisis distorsi frekuensi palsu ketika sinyal citra memiliki detail melebihi frekuensi Nyquist.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung frekuensi alias hasil pelipatan spektrum (spectral folding) dan menjelaskan peran optical low-pass filter (OLPF) sebelum sensor (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pelipatan spektrum frekuensi tinggi ke pita rendah, pola moiré pada kain bergaris/jendela gedung, serta efek bergerigi (jaggies) pada tepi miring.</p>
<h4>Definisi & notasi</h4>
<p>Aliasing adalah munculnya pola frekuensi rendah palsu (seperti gelombang moiré) akibat tumpang tindih replika spektrum saat f_s < 2 f_signal. Efek ini tidak dapat dipulihkan setelah proses sampling selesai.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk sinyal kosinus tunggal berfrekuensi f_0 yang disampel pada f_s dengan f_s/2 < f_0 < f_s, frekuensi alias yang muncul adalah f_alias = |f_s - f_0|.</p>
<h4>Contoh & latihan</h4>
<p>Pola kisi berfrekuensi f_0 = 0,7 siklus/piksel pada citra yang didownsampling 2x (setara f_s = 1,0 terhadap kisi baru) akan tampak sebagai gelombang alias berfrekuensi f_alias = |1,0 - 0,7| = 0,3 siklus/piksel. Latihan: hitung frekuensi alias bila f_0 = 18 lp/mm disampel pada f_s = 25 sampel/mm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma demosaicing warna tingkat lanjut penghilang color moiré.</p>
<h4>Keterkaitan</h4>
<p>Langsung melandasi kewajiban menerapkan Gaussian blur sebelum downsampling pada 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghilangkan pola moiré dengan penajaman (sharpening) setelah gambar terlanjur disampel di bawah batas Nyquist.</p>
</details>

<details open><summary><h3>D. Downsampling (subsampling) yang benar dan piramida citra</h3></summary>
<p><strong>Catatan:</strong> Menerapkan pra-pemfilteran Gaussian sebelum memperkecil resolusi citra agar bebas artefak aliasing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melaksanakan prosedur pre-filter + subsampling 2x untuk membangun piramida Gaussian tanpa merusak struktur tepi (Szeliski, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Bahaya membuang piksel ganjil secara langsung, kernel anti-aliasing Gaussian dengan sigma proporsional faktor skala, dan pengurangan ukuran 4x area per tingkat piramida.</p>
<h4>Definisi & notasi</h4>
<p>Downsampling sebesar faktor s (misalnya s = 2 untuk mengecilkan lebar dan tinggi setengahnya) menurunkan frekuensi Nyquist sebesar s kali lipat; maka komponen di atas f_N/s wajib diredam lebih dulu dengan filter low-pass.</p>
<h4>Rumus & prosedur</h4>
<p>Prosedur praktis: untuk faktor pengecilan s > 1, terapkan Gaussian blur dengan sigma sekitar 0,5 x s (misalnya sigma = 1,0 untuk s = 2) sebelum mengambil setiap piksel ke-s pada baris dan kolom.</p>
<h4>Contoh & latihan</h4>
<p>Citra 1.024 x 1.024 yang diperkecil ke piramida 4 tingkat menghasilkan ukuran 512 x 512, 256 x 256, 128 x 128, dan 64 x 64. Total piksel seluruh piramida kurang dari (1 + 1/4 + 1/16 + ...) = 4/3 = 1,333 kali citra asli. Latihan: hitung total memori piramida Gaussian 5 tingkat untuk citra grayscale 8-bit 1.024 x 1.024.</p>
<h4>Batas Cakupan</h4>
<p>Piramida Laplacian untuk blending panoramik hanya disinggung sebagai penerapan lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan filter Gaussian dari Bab 13.B dan menyiapkan konsep resolusi multi-skala.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pemotongan indeks array sederhana I[::2, ::2] pada foto tekstur halus tanpa mengaburkannya terlebih dulu.</p>
</details>

<details open><summary><h3>E. Interpolasi spasial saat upsampling: nearest neighbor, bilinear, dan bicubic</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga metode estimasi nilai piksel baru saat memperbesar atau memutar citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung secara manual nilai piksel hasil interpolasi nearest neighbor dan bilinear serta memilih metode tepat berdasarkan kebutuhan ketajaman vs kehalusan (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Trade-off kecepatan komputasi, artefak kotak (blockiness) nearest neighbor, kehalusan bilinear, dan ringing overshoot bicubic.</p>
<h4>Definisi & notasi</h4>
<p>Interpolasi spasial memperkirakan intensitas pada koordinat non-bulat (x, y) dari tetangga bulat di sekitarnya saat dilakukan resizing, rotasi, atau koreksi geometri.</p>
<h4>Rumus & prosedur</h4>
<p>Interpolasi bilinear pada koordinat fraksional (dx, dy) in [0, 1]^2 di antara 4 tetangga Q_(00), Q_(10), Q_(01), Q_(11): f(x, y) = (1-dx)(1-dy) Q_(00) + dx(1-dy) Q_(10) + (1-dx)dy Q_(01) + dx dy Q_(11).</p>
<h4>Contoh & latihan</h4>
<p>Misalnya 4 piksel tetangga bernilai Q_(00) = 10, Q_(10) = 30, Q_(01) = 50, Q_(11) = 90. Pada titik tengah (dx = 0,5, dy = 0,5), nilai bilinear adalah 0,25 x (10 + 30 + 50 + 90) = 45. Pada dx = 0,25, dy = 0,5, hasilnya 0,375(10) + 0,125(30) + 0,375(50) + 0,125(90) = 3,75 + 3,75 + 18,75 + 11,25 = 37,5. Latihan: hitung nilai interpolasi untuk dx = 0,75, dy = 0,25.</p>
<h4>Batas Cakupan</h4>
<p>Interpolasi Lanczos orde tinggi atau super-resolution neural berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Digunakan kembali pada transformasi spasial halus dan interpolasi antar-bin CLAHE (Bab 10.B).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan interpolasi bilinear/bicubic untuk memperbesar masker label biner/segmentasi sehingga menciptakan nilai label pecahan yang tidak valid di batas objek.</p>
</details>

</details>

<details open><summary><h2>Bab 3: Kuantisasi Intensitas, Bit Depth, dan Galat Kuantisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah diskretisasi nilai amplitudo intensitas cahaya ke dalam jumlah tingkat keabuan terbatas L = 2^k, analisis galat kuantisasi, fenomena false contouring, serta teknik dithering.</p>

<details open><summary><h3>A. Kuantisasi seragam (uniform quantization) dan jumlah level keabuan</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kedalaman bit k dengan lebar langkah kuantisasi Delta dan jumlah level L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan pemetaan intensitas kontinu ke k-bit bulat serta menghitung lebar langkah Delta dan jumlah level L = 2^k (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan bit depth 1-bit (biner), 8-bit (256 level), 10/12-bit (kamera/medis), 16-bit (65.536 level), dan pemetaan nilai maksimum.</p>
<h4>Definisi & notasi</h4>
<p>Kuantisasi intensitas memetakan rentang kontinu [I_min, I_max] menjadi L = 2^k nilai diskret. Pada kuantisasi seragam, jarak antar-level bertetangga sama besar sepanjang rentang dinamis (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Lebar langkah kuantisasi Delta = (I_max - I_min) / L. Untuk citra ternormalisasi [0, 1] dengan k bit, indeks kuantisasi q = clip(floor(I x L), 0, L - 1).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 8-bit (L = 256), satu langkah kuantisasi pada rentang [0, 1] sebesar Delta = 1 / 256 = 0,00391. Pada citra DICOM medis 12-bit (L = 4.096), Delta = 1 / 4.096 = 0,000244 (16 kali lebih halus dari 8-bit). Latihan: hitung nilai Delta dan selisih resolusi intensitas antara citra 10-bit dan 16-bit.</p>
<h4>Batas Cakupan</h4>
<p>Kuantisasi vektor/DCT kompresi JPEG dibahas pada buku kompresi multimedia.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi diskretisasi koordinat Bab 2 untuk membentuk citra digital utuh.</p>
<h4>Kesalahan umum</h4>
<p>Mengonversi citra medis 12-bit atau 16-bit langsung ke 8-bit dengan membuang bit teratas atau tanpa windowing sehingga informasi kontras jaringan halus hilang total.</p>
</details>

<details open><summary><h3>B. Galat kuantisasi (quantization error) dan batas SNR teoretis</h3></summary>
<p><strong>Catatan:</strong> Mengukur penyimpangan antara sinyal kontinu asli dan sinyal hasil kuantisasi sebagai derau aditif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung galat maksimum, variansi derau kuantisasi (Delta^2 / 12), dan SQNR (Signal-to-Quantization-Noise Ratio) per penambahan 1 bit (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Model derau seragam [-Delta/2, +Delta/2], aturan praktis +6,02 dB per bit tambahan, serta perbedaan derau kuantisasi vs derau tembak sensor.</p>
<h4>Definisi & notasi</h4>
<p>Galat kuantisasi e = I - I_q pada kuantisasi seragam beresolusi sedang umumnya dimodelkan sebagai variabel acak terdistribusi seragam pada [-Delta/2, +Delta/2] dengan rata-rata nol.</p>
<h4>Rumus & prosedur</h4>
<p>Variansi derau kuantisasi adalah sigma_e^2 = Delta^2 / 12. Untuk sinyal penuh rentang dengan daya rata-rata proporsional terhadap L^2, rasio SQNR meningkat sekitar 6,02 dB untuk setiap penambahan 1 bit: SQNR_dB ≈ 6,02 x k + 1,76 (pada sinyal sinusoidal referensi).</p>
<h4>Contoh & latihan</h4>
<p>Menaikkan kedalaman bit dari 8-bit ke 12-bit menambah 4 bit sehingga meningkatkan SQNR teoretis sekitar 4 x 6,02 = 24,08 dB. Pada Delta = 1/256, sigma_e = (1/256) / sqrt(12) = 0,00113. Latihan: hitung variansi galat kuantisasi saat citra 8-bit dikurangi menjadi 4-bit (L = 16).</p>
<h4>Batas Cakupan</h4>
<p>Keterbatasan fisik kapasitas penuh elektron (full-well capacity) sensor kamera tidak diturunkan mendalam.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan metrik MSE dan PSNR pada Bab 19.A.</p>
<h4>Kesalahan umum</h4>
<p>Menambah kedalaman bit file dari 8-bit ke 16-bit secara perangkat lunak setelah akuisisi dengan mengira hal itu otomatis meningkatkan SNR foto asli.</p>
</details>

<details open><summary><h3>C. False contouring (posterization) dan batas persepsi mata manusia</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan munculnya pita-pita garis palsu pada gradasi halus saat jumlah bit depth terlalu rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali gejala false contouring (banding) pada citra langit atau radiografi serta menentukan bit depth minimal untuk menghindarinya (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Keterbatasan persepsi kontras manusia (Weber ratio), pita diskret pada k = 1..5 bit, dan penyebab munculnya banding ulang setelah stretching/equalization.</p>
<h4>Definisi & notasi</h4>
<p>False contouring (atau posterization/banding) adalah munculnya batas-batas tajam palsu di area gradasi intensitas halus akibat langkah kuantisasi Delta melampaui ambang batas pembeda kontras mata manusia (just noticeable difference).</p>
<h4>Rumus & prosedur</h4>
<p>Bila dua piksel bertetangga di gradasi langit halus seharusnya berubah 0,5 per piksel tetapi terkuantisasi dengan Delta = 16 (4-bit), muncul lompatan tangga besar setiap 32 piksel yang terbaca mata sebagai tepi palsu.</p>
<h4>Contoh & latihan</h4>
<p>Meskipun citra 8-bit (256 level) biasanya bebas banding untuk pengamatan normal, jika kita melakukan peregangan kontras ekstrem (hanya memakai rentang [40, 70] -> 31 level lalu direntangkan ke [0, 255]), efek false contouring langsung muncul sebagai celah kosong pada histogram (comb effect). Latihan: rancang percobaan kuantisasi citra gradasi linear ke k = 8, 6, 4, 2 bit untuk mengamati munculnya false contouring.</p>
<h4>Batas Cakupan</h4>
<p>Penjelasan mendalam psikofisika penglihatan warna dibahas di bidang Psikologi/Optika.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa operasi histogram (Bab 8) membutuhkan input kedalaman bit cukup agar histogram tidak bergerigi.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan penyesuaian kontras berulang kali secara destruktif dalam format uint8 alih-alih menyimpan seluruh tahap pengeditan dalam float32.</p>
</details>

<details open><summary><h3>D. Dithering dan error diffusion (Floyd-Steinberg) untuk mengurangi banding</h3></summary>
<p><strong>Catatan:</strong> Menyebarkan galat kuantisasi ke piksel tetangga untuk menipu mata agar melihat gradasi halus pada bit depth rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan bobot difusi galat Floyd-Steinberg dan menjelaskan perbedaan ordered dithering (Bayer matrix) vs error diffusion (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Penambahan derau terkontrol sebelum kuantisasi, pembobotan galat (7/16, 3/16, 5/16, 1/16), serta pertukaran antara ketiadaan pita banding vs munculnya bintik tekstur.</p>
<h4>Definisi & notasi</h4>
<p>Error diffusion adalah teknik halftoning/dithering yang menghitung selisih e = f(x, y) - q(x, y) pada piksel saat ini lalu mendistribusikan fraksi e tersebut ke piksel-piksel tetangga yang belum diproses.</p>
<h4>Rumus & prosedur</h4>
<p>Pada Floyd-Steinberg: piksel kanan (x+1, y) menerima (7/16)e; kiri-bawah (x-1, y+1) menerima (3/16)e; bawah (x, y+1) menerima (5/16)e; kanan-bawah (x+1, y+1) menerima (1/16)e. Jumlah seluruh bobot = (7+3+5+1)/16 = 16/16 = 1,0.</p>
<h4>Contoh & latihan</h4>
<p>Jika nilai piksel adalah 100 dan hasil kuantisasi terdekatnya 0 (pada biner ambang 128), maka galat e = 100 - 0 = +100 disebarkan: +43,75 ke kanan, +18,75 ke kiri-bawah, +31,25 ke bawah, dan +6,25 ke kanan-bawah. Latihan: lacak nilai 3 piksel berurutan [100, 100, 100] menggunakan aturan 1D sederhana sebelum menjalankan 2D Floyd-Steinberg.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma halftoning percetakan offset industri skala besar.</p>
<h4>Keterkaitan</h4>
<p>Menyambung langsung dari fenomena false contouring (3.C) ke solusi praktis visualisasi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan error diffusion pada citra sebelum masuk ke analisis pengukuran tepi atau thresholding Otsu, yang justru menambah derau frekuensi tinggi yang merusak deteksi tepi.</p>
</details>

<details open><summary><h3>E. Rentang dinamis tinggi (HDR), windowing medis DICOM, dan pemetaan nada dasar</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara menampilkan data 12/16-bit berentang dinamis lebar ke monitor standar 8-bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung transformasi window center (level) dan window width (WL/WW) untuk memetakan nilai piksel medis atau HDR ke rentang tampilan [0, 255] (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Satuan Hounsfield Unit (HU) pada CT scan, pemetaan linear terpotong WL/WW, serta alasan penyimpanan data asli terpisah dari data tampilan.</p>
<h4>Definisi & notasi</h4>
<p>Windowing (intensity windowing) memfokuskan seluruh 256 tingkat tampilan monitor hanya pada satu pita sempit [WL - WW/2, WL + WW/2] yang relevan secara klinis atau inspeksi.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk nilai piksel I: jika I <= WL - WW/2, keluaran = 0; jika I >= WL + WW/2, keluaran = 255; di antaranya, g = 255 x (I - (WL - WW/2)) / WW.</p>
<h4>Contoh & latihan</h4>
<p>Pada CT scan dada, paru-paru umumnya diamati pada WL = -600 HU, WW = 1.500 HU (rentang -1.350 hingga +150 HU), sedangkan jaringan lunak/mediastinum diamati pada WL = +40 HU, WW = 400 HU (rentang -160 hingga +240 HU). Latihan: hitung nilai tampilan 8-bit untuk jaringan bernilai +100 HU pada kedua setelan window tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Protokol jaringan PACS dan diagnosis radiologi berada di luar cakupan buku ini (lihat Bidang 05).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan keterkaitan langsung dengan studi kasus citra medis di Bab 20.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor tampilan 8-bit hasil windowing lalu menggunakannya sebagai pengganti data 12-bit/16-bit asli untuk pemrosesan lebih lanjut.</p>
</details>

</details>

<details open><summary><h2>Bab 4: Representasi Piksel, Ketetanggaan, Konektivitas, dan Metrik Jarak</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan konsep topologi diskret 2D yang diperlukan oleh operasi lokal, pelabelan komponen terhubung, dan penelusuran tepi hysteresis Canny.</p>

<details open><summary><h3>A. Ketetanggaan 4, diagonal, dan 8 pada grid diskret</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan himpunan piksel tetangga langsung di sekitar koordinat (x, y).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan koordinat relatif N_4(p), N_D(p), dan N_8(p) serta mengenali pengaruh pilihan ketetanggaan pada paradoks konektivitas (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Indeks 4 tetangga ortogonal, 4 tetangga diagonal, 8 tetangga gabungan, serta kasus piksel tepi citra.</p>
<h4>Definisi & notasi</h4>
<p>Ketetanggaan 4 (N_4) dari piksel p = (x, y) terdiri atas ((x+1, y), (x-1, y), (x, y+1), (x, y-1)). Ketetanggaan diagonal (N_D) berisi 4 sudut. Ketetanggaan 8 (N_8) = N_4 U N_D (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk citra berukuran M x N dengan M, N >= 3: piksel interior memiliki 8 tetangga valid, piksel tepi bukan sudut memiliki 5 tetangga valid, dan piksel sudut memiliki 3 tetangga valid pada N_8.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah piksel p(5, 7) memiliki N_4 = ((4,7), (6,7), (5,6), (5,8)) dan N_D = ((4,6), (4,8), (6,6), (6,8)). Latihan: gambar matriks 3 x 3 dan tandai piksel mana yang termasuk N_4 vs N_8.</p>
<h4>Batas Cakupan</h4>
<p>Topologi grid heksagonal dan 3D (6/18/26-connectivity) hanya disebutkan sekilas.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar langsung bagi pelacakan tepi Canny (Bab 17.D) dan pengisian lubang/konektivitas.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur asumsi 8-connectivity untuk objek latar depan sekaligus 8-connectivity untuk latar belakang, yang menimbulkan paradoks tepi saling menembus.</p>
</details>

<details open><summary><h3>B. Adjacency, konektivitas-4/8/m, dan komponen terhubung</h3></summary>
<p><strong>Catatan:</strong> Membedakan syarat ketetanggaan geometris dari keterhubungan objek dalam citra biner atau berlabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi dan menghitung jumlah komponen terhubung (connected components) pada matriks biner 5 x 5 memakai 4-connectivity dan 8-connectivity (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Syarat set nilai V, definisi jalur (path), 4-adjacency vs 8-adjacency, dan m-adjacency untuk mencegah ambiguitas diagonal.</p>
<h4>Definisi & notasi</h4>
<p>Dua piksel p dan q dengan nilai dalam himpunan V disebut terhubung (connected) bila terdapat lintasan piksel bernilai dalam V yang menghubungkan p ke q menurut aturan adjacency yang dipilih.</p>
<h4>Rumus & prosedur</h4>
<p>Pada m-adjacency (mixed adjacency), q di N_D(p) dianggap terhubung ke p hanya jika N_4(p) irisan N_4(q) tidak memuat piksel bernilai dalam V.</p>
<h4>Contoh & latihan</h4>
<p>Pada matriks biner diagonal identitas 2 x 2 ([1, 0], [0, 1]), terdapat 2 komponen terhubung di bawah 4-connectivity tetapi hanya 1 komponen terhubung di bawah 8-connectivity. Latihan: hitung jumlah komponen bernilai 1 pada matriks 4 x 4 yang mengandung tiga garis diagonal bersinggungan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma morfologi kompleks seperti skeletonization penuh (lihat Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada langkah hysteresis thresholding Canny (Bab 17) dan perhitungan luas cacat pada inspeksi QC (Bab 20.C).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung objek dalam citra QC tanpa menentukan aturan konektivitas secara eksplisit sehingga hasil hitungan berubah saat berganti pustaka.</p>
</details>

<details open><summary><h3>C. Metrik jarak piksel: Euclidean, City-Block (L1), dan Chessboard (L_inf)</h3></summary>
<p><strong>Catatan:</strong> Mengukur jarak antara dua piksel pada bidang diskret sesuai kebutuhan geometris atau biaya komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jarak D_e, D_4 (Manhattan), dan D_8 (Chebyshev) antara dua piksel p(x, y) dan q(s, t) serta menjelaskan bentuk kontur jarak samanya (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Rumus D_e, D_4, D_8; bentuk lingkaran, belah ketupat, dan persegi; serta ketimpangan D_8 <= D_e <= D_4.</p>
<h4>Definisi & notasi</h4>
<p>Metrik jarak D harus memenuhi syarat non-negatif, simetri, dan ketidaksamaan segitiga. Pilihan metrik menentukan bentuk jendela penyaringan maupun peta jarak (distance transform).</p>
<h4>Rumus & prosedur</h4>
<p>D_e(p, q) = sqrt((x-s)^2 + (y-t)^2); D_4(p, q) = |x-s| + |y-t|; D_8(p, q) = max(|x-s|, |y-t|).</p>
<h4>Contoh & latihan</h4>
<p>Untuk p = (2, 3) dan q = (6, 6): D_e = sqrt(4^2 + 3^2) = 5,0; D_4 = 4 + 3 = 7; D_8 = max(4, 3) = 4. Perhatikan hubungan 4 <= 5,0 <= 7 terpenuhi. Latihan: tentukan semua piksel (x, y) yang berjarak D_4 <= 2 dari pusat (0, 0) (terdapat 13 piksel berbentuk belah ketupat).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas jarak geodesik non-Euclidean pada permukaan 3D.</p>
<h4>Keterkaitan</h4>
<p>Mendasari desain radius jendela pada filter Gaussian/bilateral (Bab 13-14).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jarak L1 sebagai pengganti langsung jarak Euclidean untuk perhitungan posisi diagonal tanpa mengompensasi faktor kesalahan hingga sqrt(2) (41,4%).</p>
</details>

<details open><summary><h3>D. Relasi geometri piksel, wilayah batas (boundary), dan region</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan konsep batas dalam vs batas luar serta cara mengekstraknya melalui pemeriksaan ketetanggaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan piksel interior dari piksel batas suatu wilayah R pada citra biner menggunakan definisi ketetanggaan 4 atau 8 (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Piksel tepi objek (memiliki minimal 1 tetangga latar belakang) vs piksel tepi kanvas gambar, serta beda tepi biner dengan tepi gradien.</p>
<h4>Definisi & notasi</h4>
<p>Batas (boundary) dari sebuah region R adalah himpunan piksel dalam R yang memiliki sedikitnya satu tetangga di luar R (komplemen R^c) berdasarkan konektivitas yang dipilih.</p>
<h4>Rumus & prosedur</h4>
<p>Pemeriksaan piksel batas 4-tetangga: p in R adalah batas bila N_8(p) memuat minimal 1 piksel latar belakang (agar tepi batas diagonal tertutup rapat).</p>
<h4>Contoh & latihan</h4>
<p>Untuk sebuah persegi padat 5 x 5 piksel bernilai 1 yang dikelilingi latar 0, jumlah piksel interior adalah 3 x 3 = 9, dan jumlah piksel batasnya adalah 25 - 9 = 16 piksel. Latihan: hitung rasio keliling terhadap luas untuk persegi 10 x 10 vs 100 x 100.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deskriptor bentuk Fourier atau momen Hu tingkat lanjut (lihat Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Menjadi latar konseptual bagi kontur objek dan ekstraksi tepi gradien (Bab 16-17).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap piksel di bingkai luar citra otomatis merupakan batas fisik objek nyata alih-alih objek yang terpotong bingkai kamera.</p>
</details>

<details open><summary><h3>E. Operasi himpunan dan logika piksel: AND, OR, XOR, dan masker ROI</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan aritmetika biner dan masking untuk membatasi pengolahan citra hanya pada wilayah penting (Region of Interest).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang masker biner ROI untuk menghitung histogram lokal hanya pada objek target serta menggabungkan dua peta tepi memakai operasi logika (Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Operasi bitwise AND/OR/NOT/XOR, penjumlahan dan pengurangan citra untuk latar belakang statis, dan pembatasan perhitungan statistik.</p>
<h4>Definisi & notasi</h4>
<p>Masking menerapkan citra biner M (0 atau 1) untuk memilih sebagian piksel citra f sehingga operasi berikutnya (seperti thresholding atau pengukuran rata-rata) tidak terkontaminasi oleh latar belakang.</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = f(x, y) x M(x, y) untuk M in (0, 1). Pengurangan latar belakang sederhana: d(x, y) = |f_t(x, y) - f_bg(x, y)|.</p>
<h4>Contoh & latihan</h4>
<p>Dalam inspeksi label botol, menempatkan masker ROI 300 x 150 piksel hanya di atas area teks label memangkas jumlah piksel yang harus diolah dari 2.073.600 (Full HD) menjadi 45.000 piksel (percepatan 46 kali lipat). Latihan: hitung keluaran AND dan XOR antara dua masker biner 4 x 4 yang bertumpuk sebagian.</p>
<h4>Batas Cakupan</h4>
<p>Segmentasi semantik otomatis untuk membuat ROI tanpa geometri tetap berada di Buku 24-29.</p>
<h4>Keterkaitan</h4>
<p>Digunakan kembali pada perhitungan histogram ber-masker di Bab 7 dan studi kasus QC Bab 20.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung rata-rata intensitas seluruh piksel setelah masking termasuk piksel bernilai 0 di luar masker, yang menjatuhkan nilai rata-rata objek secara keliru.</p>
</details>

</details>

<details open><summary><h2>Bab 5: Ruang Warna Dasar untuk Pengolahan Citra: RGB, Grayscale, HSV, dan YCbCr</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan representasi warna yang paling sering dipakai dalam pengolahan citra praktis, cara konversi akurat ke grayscale, serta alasan memisahkan luminansi dari krominansi sebelum ekualisasi histogram.</p>

<details open><summary><h3>A. Model warna aditif RGB dan urutan kanal BGR pada pustaka citra</h3></summary>
<p><strong>Catatan:</strong> Memahami kubus warna RGB dan perbedaan penyimpanan kanal memori antar-pustaka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merepresentasikan warna sebagai titik (R, G, B) dalam kubus [0, 1]^3 dan mencegah bug urutan kanal BGR (OpenCV) vs RGB (Matplotlib/PIL) (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Sumbu primer merah-hijau-biru, diagonal keabuan (R=G=B), serta korelasi tinggi antar-kanal R, G, dan B terhadap perubahan cahaya.</p>
<h4>Definisi & notasi</h4>
<p>RGB adalah ruang warna aditif tempat setiap piksel diwakili tiga nilai intensitas cahaya primer. Pada citra 8-bit tiap kanal memiliki 256 level sehingga menghasilkan 256^3 = 16.777.216 kombinasi warna.</p>
<h4>Rumus & prosedur</h4>
<p>Jarak warna Euclidean di RGB adalah d = sqrt((R_1-R_2)^2 + (G_1-G_2)^2 + (B_1-B_2)^2), namun perlu dicatat jarak ini tidak seragam secara perseptual (perbedaan warna sama besar di mata manusia bisa memiliki jarak RGB berbeda).</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah citra RGB dimuat dengan PIL lalu diproses oleh fungsi yang mengharapkan BGR tanpa penukaran kanal, warna merah murni (255, 0, 0) akan berubah menjadi biru murni (0, 0, 255). Latihan: hitung posisi titik tengah warna kuning, cyan, dan magenta pada kubus RGB [0, 1]^3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas profil manajemen warna ICC percetakan CMYK secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar konversi ke Grayscale (5.B), HSV (5.C), dan YCbCr (5.D).</p>
<h4>Kesalahan umum</h4>
<p>Melakukan ekualisasi histogram secara terpisah pada kanal R, G, dan B sehingga keseimbangan warna asli bergeser parah (color cast).</p>
</details>

<details open><summary><h3>B. Konversi RGB ke Grayscale: rata-rata vs luminansi perseptual</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa pembobotan kanal hijau lebih tinggi menghasilkan representasi keabuan yang lebih alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai keabuan menggunakan bobot luminansi standar Rec. 601/Rec. 709 dibandingkan rata-rata aritmetika biasa (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kepekaan sel kerucut mata manusia, bobot 0,299 R + 0,587 G + 0,114 B (BT.601) vs 0,2126 R + 0,7152 G + 0,0722 B (BT.709), serta kasus warna terbalik saat salah bobot.</p>
<h4>Definisi & notasi</h4>
<p>Luminansi (luma) adalah pendekatan skala keabuan berbobot yang mencerminkan sensitivitas mata manusia (paling peka terhadap hijau, sedang terhadap merah, paling rendah terhadap biru).</p>
<h4>Rumus & prosedur</h4>
<p>Rumus standar BT.601: Y = 0,299 R + 0,587 G + 0,114 B. Rumus standar HDTV BT.709: Y = 0,2126 R + 0,7152 G + 0,0722 B. Perhatikan jumlah seluruh bobot tepat sama dengan 1,0.</p>
<h4>Contoh & latihan</h4>
<p>Untuk warna hijau murni (0, 255, 0) dan biru murni (0, 0, 255), rata-rata biasa memberi nilai sama (85). Namun dengan bobot BT.601, hijau menjadi 149,7 (~150) sedangkan biru hanya 29,1 (~29), jauh lebih sesuai dengan persepsi mata bahwa hijau tampak lebih terang. Latihan: hitung nilai luma BT.601 dan BT.709 untuk piksel oranye (255, 128, 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas koreksi matriks XYZ warna linier CIE secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Dipakai di seluruh bab histogram, Otsu, dan deteksi tepi grayscale (Bab 7-17).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil rata-rata (R + G + B) / 3 pada penjumlahan tipe uint8 langsung tanpa cast ke float/uint16 sehingga terjadi overflow modulo 256.</p>
</details>

<details open><summary><h3>C. Ruang warna HSV (Hue, Saturation, Value) dan isolasi warna</h3></summary>
<p><strong>Catatan:</strong> Memisahkan informasi rona warna (Hue) dari kemurnian dan kecerahan untuk analisis berbasis warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi piksel RGB ke HSV serta merancang rentang pengambangan Hue untuk memisahkan objek berwarna di bawah pencahayaan berubah (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Sudut Hue [0, 360) derajat (atau [0, 180) di OpenCV 8-bit), sifat siklik warna merah di dekat 0 dan 360 derajat, serta kelemahan Hue saat saturasi sangat rendah.</p>
<h4>Definisi & notasi</h4>
<p>HSV menggambarkan warna secara intuitif seperti model silinder: Hue (jenis warna, sudut 0-360 derajat), Saturation (kejenuhan/kemurnian 0-1), dan Value (kecerahan maksimum kanal max(R,G,B)).</p>
<h4>Rumus & prosedur</h4>
<p>Dengan r, g, b in [0, 1], C_max = max(r, g, b), C_min = min(r, g, b), Delta = C_max - C_min. V = C_max; S = 0 jika C_max = 0 selain itu Delta / C_max; H dihitung siklik per sektor 60 derajat.</p>
<h4>Contoh & latihan</h4>
<p>Pada piksel RGB (255, 128, 0) -> (1,0, 0,5, 0,0): C_max = 1,0, C_min = 0,0, Delta = 1,0. Maka V = 1,0, S = 1,0, dan H = 60 x ((0,5 - 0,0) / 1,0) = 30 derajat (warna oranye). Di OpenCV 8-bit, H disimpan setengahnya (15). Latihan: hitung H, S, V untuk warna abu-abu (120, 120, 120).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model warna HSL maupun CIE L*a*b* secara detail (disebutkan di 5.E).</p>
<h4>Keterkaitan</h4>
<p>Memungkinkan pemrosesan histogram/kontras hanya pada kanal V tanpa menggeser rona warna.</p>
<h4>Kesalahan umum</h4>
<p>Mencari warna merah di HSV hanya memakai satu rentang [0, 10] sambil melupakan bahwa sebagian warna merah melingkar ke rentang akhir [170, 180] pada OpenCV.</p>
</details>

<details open><summary><h3>D. Ruang warna YCbCr dan pemisahan luminansi-krominansi</h3></summary>
<p><strong>Catatan:</strong> Memahami ruang warna standar kompresi video/JPEG yang memisahkan kecerahan (Y) dari komponen biru (Cb) dan merah (Cr).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan memproses ekualisasi histogram atau penajaman hanya pada kanal Y di YCbCr dan konsep chroma subsampling 4:2:0 (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan YCbCr vs RGB, sensitivitas mata lebih tinggi pada resolusi luminansi dibanding krominansi, serta penghematan memori 4:2:2 dan 4:2:0.</p>
<h4>Definisi & notasi</h4>
<p>YCbCr memisahkan sinyal kecerahan (luma Y) dari dua kanal selisih warna (Cb = biru relatif, Cr = merah relatif) sehingga manipulasi kontras atau penajaman tidak menimbulkan perubahan warna palsu.</p>
<h4>Rumus & prosedur</h4>
<p>Pada transformasi 8-bit rentang penuh (JPEG/BT.601): Y = 0,299 R + 0,587 G + 0,114 B; Cb = 128 - 0,1687 R - 0,3313 G + 0,5 B; Cr = 128 + 0,5 R - 0,4187 G - 0,0813 B.</p>
<h4>Contoh & latihan</h4>
<p>Chroma subsampling 4:2:0 menyimpan 4 sampel Y untuk setiap 1 sampel Cb dan 1 sampel Cr dalam blok 2 x 2 piksel; total data turun dari 12 byte per blok 2x2 menjadi 6 byte (penghematan 50% sebelum kompresi entropi). Latihan: hitung penghematan ukuran frame HD 1.920 x 1.080 pada format YCbCr 4:2:0 dibanding RGB 4:4:4.</p>
<h4>Batas Cakupan</h4>
<p>Standardisasi pengkodean bitstream H.264/HEVC berada di buku pengolahan video.</p>
<h4>Keterkaitan</h4>
<p>Menjadi ruang warna utama yang disarankan saat menerapkan histogram equalization (Bab 8) dan CLAHE (Bab 10) pada foto berwarna.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan ekualisasi histogram langsung pada ketiga kanal Y, Cb, dan Cr sekaligus, yang menyebabkan warna kulit atau langit tampak neon.</p>
</details>

<details open><summary><h3>E. Ringkasan perbandingan ruang warna dan peran CIE L*a*b* perseptual</h3></summary>
<p><strong>Catatan:</strong> Menentukan ruang warna terbaik sesuai tugas pengolahan citra yang dihadapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih di antara RGB, Grayscale, HSV, YCbCr, dan CIE L*a*b* untuk tugas penguatan kontras, deteksi tepi, atau pengukuran beda warna (Burger &amp; Burge, 2022; Tomasi &amp; Manduchi, 1998).</p>
<h4>Poin bahasan</h4>
<p>Kelebihan perseptual uniformitas jarak Delta-E pada CIE L*a*b* (dipakai Tomasi &amp; Manduchi pada bilateral warna), serta matriks pemilihan tugas.</p>
<h4>Definisi & notasi</h4>
<p>CIE L*a*b* dirancang mendekati persepsi manusia secara seragam sehingga jarak Euclidean Delta-E = sqrt((Delta L*)^2 + (Delta a*)^2 + (Delta b*)^2) sebanding dengan perbedaan warna yang benar-benar dirasakan mata.</p>
<h4>Rumus & prosedur</h4>
<p>Panduan pemilihan: pakai Grayscale untuk edge/Otsu; pakai YCbCr atau L*a*b* (kanal Y atau L*) untuk histogram equalization/CLAHE/bilateral filter warna; pakai HSV untuk isolasi rona warna sederhana.</p>
<h4>Contoh & latihan</h4>
<p>Tomasi &amp; Manduchi (1998) menunjukkan bahwa menerapkan filter bilateral pada ruang CIE L*a*b* mencegah munculnya warna bayangan palsu (phantom colors) di sekitar tepi tajam warna kontras tinggi. Latihan: pilih ruang warna paling cocok untuk 4 skenario aplikasi nyata.</p>
<h4>Batas Cakupan</h4>
<p>Rumus konversi non-linear RGB -> XYZ -> L*a*b* tidak diturunkan penuh pada bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pijakan sebelum masuk ke transformasi titik (Bab 6), histogram (Bab 7-10), dan filter bilateral (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Memakai jarak warna RGB mentah untuk menilai toleransi kualitas cat pabrik (QC), padahal mata jauh lebih peka terhadap selisih warna di area netral/kulit.</p>
</details>

</details>

<details open><summary><h2>Bab 6: Transformasi Intensitas Titik: Negatif, Logaritmik, dan Koreksi Gamma</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas operasi titik deterministik s = T(r) yang memodifikasi rentang dinamis dan kecerahan citra tanpa bergantung pada nilai piksel tetangga maupun histogram global.</p>

<details open><summary><h3>A. Fungsi pemetaan titik s = T(r) dan Lookup Table (LUT) 8-bit</h3></summary>
<p><strong>Catatan:</strong> Memahami konsep fungsi transfer intensitas dan optimasi kecepatannya menggunakan tabel pencari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang dan menerapkan fungsi transformasi s = T(r) melalui tabel LUT 256 entri untuk citra 8-bit (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Syarat monotonik untuk menjaga urutan terang-gelap, citra identitas, batas saturasi [0, L-1], dan percepatan komputasi O(256 + MN).</p>
<h4>Definisi & notasi</h4>
<p>Transformasi titik memetakan setiap intensitas masukan r menjadi keluaran s = T(r). Untuk citra 8-bit, seluruh 256 kemungkinan nilai masukan dapat dihitung sekali saja dan disimpan dalam array Lookup Table (LUT) berukuran 256 byte.</p>
<h4>Rumus & prosedur</h4>
<p>Langkah penerapan LUT: bangun tabel lut[r] = clip(round(T(r)), 0, 255) untuk r = 0..255; lalu terapkan g(x, y) = lut[f(x, y)] untuk seluruh piksel citra.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 4K (3.840 x 2.160 = 8.294.400 piksel), menghitung rumus float s = 255 x (r/255)^2,2 langsung membutuhkan 8,3 juta operasi pangkat, sedangkan LUT hanya melakukan 256 operasi pangkat diikuti akses array cepat. Latihan: buat LUT untuk fungsi brightness-contrast s = clip(1,2 r + 15, 0, 255).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transformasi bergantung lokasi spasial (adaptive local curves).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bentuk paling sederhana dari pengolahan citra sebelum melangkah ke transformasi berbasis histogram (Bab 7-10).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan penyesuaian kontras berulang kali dengan fungsi non-invertible sehingga nilai piksel menumpuk di 0 dan 255 (clipping permanen).</p>
</details>

<details open><summary><h3>B. Negatif citra dan penyesuaian kecerahan/kontras linear</h3></summary>
<p><strong>Catatan:</strong> Menguraikan pembalikan intensitas dan fungsi linear sepotong-sepotong (piecewise linear).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan negatif citra untuk memperjelas detail putih/abu-abu di latar gelap serta fungsi kontras linear g = alpha f + beta (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Rumus s = L - 1 - r, penguatan gain alpha vs offset bias beta, dan risiko clipping di atas 255 atau di bawah 0.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi negatif membalik skala keabuan sehingga daerah gelap menjadi terang dan sebaliknya; sangat berguna untuk membaca detail tipis pada mammogram atau citra mikroskopi tertentu (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Negatif: s = (L - 1) - r. Kecerahan dan kontras linear: s = clip(alpha x r + beta, 0, L - 1), dengan alpha > 1 meningkatkan kontras dan beta > 0 meningkatkan kecerahan.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 8-bit, jika piksel bernilai r = 40, negatifnya adalah 255 - 40 = 215. Jika diterapkan alpha = 1,5 dan beta = -20 pada r = 180, maka s = 1,5(180) - 20 = 250 (masih aman), tetapi pada r = 200 hasilnya 280 terpotong menjadi 255. Latihan: tentukan nilai (alpha, beta) untuk memetakan rentang [50, 200] tepat menjadi [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran kecerahan perseptual non-linear dibahas pada 6.D.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan erat dengan Histogram Stretching linear pada Bab 8.A.</p>
<h4>Kesalahan umum</h4>
<p>Menambah beta terlalu tinggi pada foto kurang eksposur sehingga area terang terpotong putih rata (blown highlights) tanpa mengembalikan detail bayangan.</p>
</details>

<details open><summary><h3>C. Transformasi logaritmik untuk kompresi rentang dinamis lebar</h3></summary>
<p><strong>Catatan:</strong> Memperlebar rentang nilai piksel gelap sambil memampatkan nilai piksel sangat terang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan fungsi transformasi logaritmik s = c log(1 + r) dan menerapkannya untuk memvisualisasikan spektrum magnitudo Fourier (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Alasan penambahan +1 untuk menghindari log(0), faktor skala c = (L-1)/log(1 + r_max), dan aplikasi tampilan DFT 2D.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi logaritmik memetakan pita nilai masukan rendah yang sempit menjadi rentang keluaran lebar, dan memampatkan nilai tinggi yang sangat ekstrem agar keduanya terlihat bersamaan dalam 8-bit.</p>
<h4>Rumus & prosedur</h4>
<p>s = c x ln(1 + r) dengan c = (L - 1) / ln(1 + r_max). Pada skala desibel atau log10 untuk spektrum magnitudo |F(u, v)| dipakai c = 255 / log10(1 + max |F|).</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra magnitudo Fourier dengan rentang [0, 1.000.000], nilai c = 255 / ln(1.000.001) = 18,46. Piksel lemah bernilai 100 terangkat menjadi 18,46 x ln(101) = 85,2 (~85), jauh lebih terlihat dibanding skala linear yang akan menjadi 0. Latihan: hitung keluaran untuk r = 0, r = 10, r = 1.000, dan r = 1.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi domain frekuensi sendiri diulas lengkap pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Wajib digunakan saat memvisualisasikan hasil spektrum DFT 2D pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan log(r) tanpa menambah 1 sehingga piksel hitam (r = 0) menghasilkan error -infinity atau NaN.</p>
</details>

<details open><summary><h3>D. Transformasi pangkat (power-law) dan koreksi gamma</h3></summary>
<p><strong>Catatan:</strong> Mengatur kecerahan tengah (midtones) secara halus dan mengompensasi non-linearitas tampilan monitor (sRGB).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan rumus koreksi gamma s = c r^gamma serta membedakan efek gamma < 1 (mencerahkan bayangan) dari gamma > 1 (menggelapkan citra) (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Fungsi transfer sRGB standar, linearisasi sebelum operasi pencahayaan/filter, serta pemilihan gamma untuk foto terlalu gelap vs terlalu silau.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi power-law (koreksi gamma) membentuk kurva cekung untuk gamma < 1 (mengangkat area gelap) dan kurva cembung untuk gamma > 1 (mempertegas area terang/mengurangi kabut) (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Dengan input ternormalisasi r in [0, 1]: s = r^gamma. Untuk citra 8-bit: s = round(255 x (r / 255)^gamma). Kebalikan linearisasi gamma monitor adalah r_lin = r_srgb^2,2.</p>
<h4>Contoh & latihan</h4>
<p>Untuk piksel midtone r = 128 (~0,502): pada gamma = 0,5 (akar kuadrat), s = 255 x (0,502)^0,5 = 180,7 (~181, jauh lebih terang). Pada gamma = 2,2, s = 255 x (0,502)^2,2 = 55,9 (~56, lebih gelap). Perhatikan titik hitam (0) dan putih (255) tetap tidak berubah. Latihan: hitung keluaran untuk r = 64 pada gamma = 0,4, 1,0, dan 2,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas profil kalibrasi kolorimeter perangkat keras monitor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen penting pemrosesan kamera digital pada Bab 20.A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan penghalusan atau penggabungan citra (blending/convolution) pada ruang terenkode gamma tanpa menyadari hasilnya secara fisis berbeda dengan pencahayaan linear.</p>
</details>

<details open><summary><h3>E. Bit-plane slicing dan pemotongan rentang intensitas (intensity slicing)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kontribusi informasi visual tiap bit serta menyorot pita intensitas tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengurai citra 8-bit menjadi 8 bidang bit (MSB hingga LSB) dan merancang intensity-level slicing untuk menyorot objek tertentu (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Kontribusi bit ke-7 (MSB) terhadap struktur utama vs bit ke-0 (LSB) yang mirip derau acak, serta konsep steganografi/watermarking dasar.</p>
<h4>Definisi & notasi</h4>
<p>Bit-plane slicing memisahkan setiap piksel 8-bit menjadi 8 citra biner (bidang 0 sampai bidang 7). Bidang bit paling signifikan (MSB, bit 7 bernilai 128) memuat sebagian besar informasi bentuk visual (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Ekstraksi bidang bit ke-b: B_b(x, y) = (f(x, y) >> b) &amp; 1, dengan b in (0..7). Rekonstruksi dari 4 bit teratas saja (bit 7-4) menggunakan mask biner 0xF0.</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah citra 8-bit direkonstruksi hanya memakai bidang bit 7, 6, 5, dan 4 (16 level), bentuk objek utama tetap dikenali jelas meskipun gradasi halus menampilkan false contouring (Bab 3.C). Latihan: hitung persentase bobot nilai dari bit 7 + bit 6 terhadap total maksimum 255 ((128 + 64)/255 = 75,3%).</p>
<h4>Batas Cakupan</h4>
<p>Teknik kriptografi steganografi lanjutan berada di bidang Keamanan Informasi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kembali ke bahasan kuantisasi Bab 3 dan thresholding biner Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kompresi lossy seperti JPEG untuk menyimpan citra yang memuat data tersembunyi di bidang LSB sehingga seluruh bit LSB langsung hancur.</p>
</details>

</details>

<details open><summary><h2>Bab 7: Perhitungan Histogram Citra, CDF, dan Statistik Intensitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan histogram sebagai ringkasan distribusi global intensitas piksel, fungsi distribusi kumulatif (CDF), momen statistik, serta teknik membaca kondisi eksposur foto langsung dari bentuk histogramnya.</p>

<details open><summary><h3>A. Definisi histogram diskret dan histogram ternormalisasi</h3></summary>
<p><strong>Catatan:</strong> Menghitung frekuensi kemunculan tiap level intensitas dan mengubahnya menjadi estimasi distribusi probabilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung histogram H[k] dan histogram ternormalisasi p(r_k) untuk sebuah matriks citra kecil serta memverifikasi jumlah totalnya (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Jumlah bin L = 2^k, normalisasi terhadap total piksel MN, sifat invariansi terhadap permutasi posisi piksel, dan kehilangan informasi spasial.</p>
<h4>Definisi & notasi</h4>
<p>Histogram diskret dari citra M x N dengan L level adalah fungsi H(r_k) = n_k, di mana n_k adalah jumlah piksel bernilai intensitas r_k. Histogram ternormalisasi p(r_k) = n_k / (M x N) merepresentasikan estimasi peluang kemunculan intensitas tersebut (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Sifat wajib: sum_(k=0)^(L-1) H(r_k) = M x N dan sum_(k=0)^(L-1) p(r_k) = 1,0.</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 4 x 4 (16 piksel) 3-bit (L = 8) dengan frekuensi [0, 2, 4, 5, 3, 2, 0, 0], maka jumlah n_k = 16 dan p(r_k) = [0, 0,125, 0,25, 0,3125, 0,1875, 0,125, 0, 0]. Latihan: periksa apakah dua citra berbeda (misalnya papan catur vs setengah hitam-setengah putih) dapat memiliki histogram identik (ya, karena posisi spasial diabaikan).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas histogram fitur gradien seperti HOG (lihat Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi langsung bagi Bab 8 (HE Global), Bab 9 (Matching), Bab 10 (CLAHE), dan Bab 11 (Otsu).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan dua citra memiliki isi adegan yang sama hanya karena histogram intensitasnya identik.</p>
</details>

<details open><summary><h3>B. Fungsi Distribusi Kumulatif (CDF) dari histogram</h3></summary>
<p><strong>Catatan:</strong> Mengakumulasi peluang intensitas dari level tergelap ke terterang sebagai dasar transformasi ekualisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan tabel CDF dari histogram ternormalisasi dan menjelaskan mengapa kurva CDF selalu monoton tak-turun (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Hubungan integral diskret antara p(r_k) dan CDF(k), sifat CDF(L-1) = 1,0, serta makna kemiringan curam pada kurva CDF.</p>
<h4>Definisi & notasi</h4>
<p>Cumulative Distribution Function (CDF) pada intensitas k adalah jumlah seluruh probabilitas dari level 0 sampai k.</p>
<h4>Rumus & prosedur</h4>
<p>CDF(k) = sum_(j=0)^k p(r_j) = (1 / MN) x sum_(j=0)^k H(j). Karena p(r_j) >= 0, CDF bersifat monoton tak-turun dengan 0 <= CDF(k) <= 1.</p>
<h4>Contoh & latihan</h4>
<p>Melanjutkan contoh p(r_k) = [0, 0,125, 0,25, 0,3125, 0,1875, 0,125, 0, 0], maka CDF = [0, 0,125, 0,375, 0,6875, 0,875, 1,0, 1,0, 1,0]. Titik lonjakan terbesar terjadi di k = 3 (kenaikan +0,3125). Latihan: hitung CDF untuk distribusi seragam L = 8 (naik tetap 0,125 tiap level).</p>
<h4>Batas Cakupan</h4>
<p>CDF kontinu untuk distribusi teoretis dibahas pada statistika umum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi rumus inti Histogram Equalization (Bab 8) dan Histogram Specification (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai frekuensi mentah tanpa normalisasi atau pembagian CDF(L-1) saat membangun pemetaan transformasi sehingga nilai keluar melebihi 255.</p>
</details>

<details open><summary><h3>C. Statistik intensitas: rata-rata, variansi, skewness, dan entropi Shannon</h3></summary>
<p><strong>Catatan:</strong> Mengukur sifat kecerahan, kontras, kemencengan, dan kandungan informasi citra secara kuantitatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung rata-rata (mean), simpangan baku (kontras RMS), dan entropi Shannon citra langsung dari histogram ternormalisasinya (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Momen orde ke-1 (kecerahan global), momen orde ke-2 (variansi kontras), kemiringan distribusi, dan entropi maksimum log_2(L).</p>
<h4>Definisi & notasi</h4>
<p>Entropi Shannon H_S mengukur kekayaan informasi intensitas pada citra: citra satu warna solid memiliki entropi 0 bit, sedangkan citra dengan seluruh L level terisi seragam memiliki entropi maksimum log_2(L) bit.</p>
<h4>Rumus & prosedur</h4>
<p>Mean: mu = sum_k r_k p(r_k). Variansi: sigma^2 = sum_k (r_k - mu)^2 p(r_k). Entropi: H_S = -sum_(k: p>0) p(r_k) log_2(p(r_k)).</p>
<h4>Contoh & latihan</h4>
<p>Citra 8-bit seragam penuh (p = 1/256) memiliki entropi maksimum 8,0 bit/piksel. Jika sebuah citra biner terbagi seimbang 50% hitam dan 50% putih, entropinya tepat 1,0 bit/piksel. Latihan: hitung mean, variansi, dan simpangan baku dari p(r_k) pada contoh 7.A.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas estimasi entropi kondisional atau kompresi aritmetika penuh.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada metrik kuantitatif perbandingan sebelum dan sesudah peningkatan kontras (Bab 8-10).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kondisi p(r_k) = 0 saat menghitung p log_2(p), yang menghasilkan NaN dalam implementasi pemrograman.</p>
</details>

<details open><summary><h3>D. Membaca kondisi eksposur dan kontras dari bentuk histogram</h3></summary>
<p><strong>Catatan:</strong> Mendiagnosis foto gelap, terlalu terang, berkontras rendah, atau terpotong (clipped) hanya dari profil histogram.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi empat profil klasik histogram (underexposed, overexposed, low-contrast, high-contrast) beserta indikasi tindakan perbaikan yang tepat (Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Penumpukan di sisi kiri/kanan (clipping), rentang sempit di tengah (berkabut), histogram bimodal (dokumen/objek kontras), dan sisir histogram (comb gap).</p>
<h4>Definisi & notasi</h4>
<p>Histogram yang terkumpul sempit di tengah menunjukkan citra berkontras rendah (low-contrast). Penumpukan tajam tepat pada bin 0 menandakan shadow clipping (hitam pekat hilang detail), dan pada bin 255 menandakan highlight clipping (putih terbakar).</p>
<h4>Rumus & prosedur</h4>
<p>Indikator cepat otomatis: fraksi_gelap = CDF(10); fraksi_terang = 1 - CDF(245). Jika fraksi_terang > 0,05 (5%), ada risiko highlight clipping besar yang tidak dapat dipulihkan oleh histogram equalization.</p>
<h4>Contoh & latihan</h4>
<p>Foto dokumen kertas putih dengan teks hitam idealnya menampilkan histogram bimodal: puncak sempit rendah untuk tinta gelap (~30) dan puncak lebar tinggi untuk kertas (~225). Latihan: tentukan tindakan perbaikan (gamma, stretching, atau tidak dapat dipulihkan) untuk 4 profil histogram berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas interpretasi kurva RGB parade untuk color grading sinema.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan pengambilan keputusan antara Bab 6 (gamma), Bab 8 (HE), dan Bab 11 (Otsu).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan ekualisasi histogram untuk memulihkan area putih yang sudah terpotong di bin 255, padahal seluruh informasi tekstur di sana sudah bernilai identik 255.</p>
</details>

<details open><summary><h3>E. Histogram warna per kanal dan histogram gabungan berdimensi rendah</h3></summary>
<p><strong>Catatan:</strong> Mengelola distribusi piksel pada citra RGB/HSV serta penggunaan histogram dengan masker ROI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung histogram warna terpisah per kanal, memilih jumlah bin optimal (misalnya 32 atau 64 bin), dan menerapkan histogram ber-masker pada wilayah ROI (Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan bin width, efek smoothing histogram untuk mencegah lonjakan derau saat mencari puncak, dan penerapan masker biner (Bab 4.E).</p>
<h4>Definisi & notasi</h4>
<p>Histogram terpisah menampilkan distribusi tiap kanal (R, G, B) secara independen; perubahan posisi puncak antar-kanal mengindikasikan dominasi warna (color cast), misalnya puncak biru bergeser ke kanan pada foto bernuansa kebiruan.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk menghindari derau hitungan pada histogram bin tunggal, dapat diterapkan pengelompokan (binning) menjadi B bin (lebar w = 256 / B) atau penghalusan 1D Gaussian ringan sebelum mencari lembah ambang batas.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 level, bila B = 16 bin, tiap bin merangkum 16 nilai intensitas (0-15, 16-31, dst.). Jika kamera menyorot papan medis berlatar hitam, memakai masker ROI (Bab 4.E) memastikan puncak raksasa piksel hitam di luar tubuh tidak mendominasi statistik. Latihan: rancang prosedur deteksi color cast sederhana berbasis selisih rata-rata kanal R, G, dan B.</p>
<h4>Batas Cakupan</h4>
<p>Histogram multidimensi (3D joint color histogram) untuk temu kembali citra tidak dibahas penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konsep masker Bab 4.E dan memandu ekualisasi warna aman di Bab 8 dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua histogram dengan ukuran citra berbeda menggunakan frekuensi mentah H[k] tanpa menormalisasinya ke p(r_k) terlebih dahulu.</p>
</details>

</details>

<details open><summary><h2>Bab 8: Histogram Stretching dan Histogram Equalization Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik peningkatan kontras linear (stretching) dan non-linear (equalization) berbasis CDF global beserta kelebihan, batasan penguatan derau, dan varian pelestarian kecerahan.</p>

<details open><summary><h3>A. Histogram stretching (min-max dan percentile clipping)</h3></summary>
<p><strong>Catatan:</strong> Memperlebar rentang intensitas sempit agar memanfaatkan seluruh dinamika [0, 255] secara linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung rumus peregangan linear min-max dan menjelaskan mengapa varian percentile (misalnya 1%-99% atau 2%-98%) jauh lebih tahan terhadap piksel outlier (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Rumus pemetaan linier, kerentanan min/max murni terhadap 1 piksel hot/dead pixel, serta pemangkasan ekstrem persentil.</p>
<h4>Definisi & notasi</h4>
<p>Histogram stretching mempertahankan urutan dan rasio proporsional antar-nilai piksel sambil merentangkan batas bawah r_min dan atas r_max ke rentang penuh [0, L-1].</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = clip((f(x, y) - r_low) x (L - 1) / (r_high - r_low), 0, L - 1). Pada percentile stretching, r_low dipilih dari kuantil bawah (misalnya persentil ke-2) dan r_high dari persentil atas (persentil ke-98).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah citra berkabut memiliki mayoritas piksel di [60, 180], tetapi 1 piksel derau bernilai 0 dan 1 piksel bernilai 255. Min-max murni gagal total (tidak mengubah apa pun). Memakai persentil 2% (60) dan 98% (180) menghasilkan faktor penguatan kontras 255 / 120 = 2,125 kali lipat. Latihan: hitung keluaran untuk f = 60, 120, dan 180.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas peregangan adaptif lokal berbasis blok.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan fungsi kontras linear Bab 6.B dan menjadi pembanding terhadap HE non-linear (8.B).</p>
<h4>Kesalahan umum</h4>
<p>Membagi dengan nol (r_high - r_low = 0) saat menerima citra satu warna solid tanpa menambahkan pengecekan kondisi batas.</p>
</details>

<details open><summary><h3>B. Penurunan matematis Histogram Equalization (HE) diskret</h3></summary>
<p><strong>Catatan:</strong> Memetakan intensitas secara non-linear menggunakan CDF agar distribusi keluaran mendekati seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan perhitungan lengkap tabel transformasi Histogram Equalization diskret 3-bit/8-bit dari frekuensi hingga pemetaan histogram baru (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Rumus s_k = round((L - 1) x CDF(k)), sifat penggabungan bin jarang, dan alasan histogram hasil diskret tidak pernah benar-benar rata sempurna.</p>
<h4>Definisi & notasi</h4>
<p>Histogram Equalization bertujuan meratakan histogram keluaran secara global. Pada domain kontinu transformasi CDF menghasilkan distribusi seragam; pada domain diskret piksel bernilai sama harus tetap dipetakan ke nilai yang sama sehingga hanya mendekati rata.</p>
<h4>Rumus & prosedur</h4>
<p>s_k = round((L - 1) x sum_(j=0)^k p(r_j)) = round((L - 1) x CDF(k)).</p>
<h4>Contoh & latihan</h4>
<p>Menggunakan contoh 3-bit (L = 8) dari Bab 7.B dengan CDF = [0, 0,125, 0,375, 0,6875, 0,875, 1,0, 1,0, 1,0], maka 7 x CDF = [0, 0,875, 2,625, 4,8125, 6,125, 7,0, 7,0, 7,0], dibulatkan menjadi s_k = [0, 1, 3, 5, 6, 7, 7, 7]. Rentang terisi melebar dari [1..5] menjadi [1..7]. Latihan: hitung histogram keluaran baru dengan menjumlahkan frekuensi piksel yang jatuh pada nilai s_k yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas varian bi-histogram kompleks seperti BBHE/DSIHE secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan langsung CDF Bab 7.B dan menjadi dasar Histogram Specification (Bab 9) serta CLAHE (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Mengira histogram hasil HE diskret selalu memiliki tinggi batang persis sama rata di seluruh 256 bin.</p>
</details>

<details open><summary><h3>C. Dampak HE global: pergeseran kecerahan, derau, dan hilangnya detail lokal</h3></summary>
<p><strong>Catatan:</strong> Mendiagnosis kondisi ketika ekualisasi histogram global justru merusak kualitas visual foto.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan tiga efek samping utama HE global (wash-out kecerahan rata-rata, penguatan derau latar homogen, dan kehilangan kontras lokal pada objek kecil) (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Kasus latar belakang gelap sangat luas pada citra medis/astronomi, celah kosong histogram, dan alasan dibutuhkannya metode adaptif.</p>
<h4>Definisi & notasi</h4>
<p>Karena HE global mengalokasikan rentang keluaran sebanding dengan jumlah piksel, area latar belakang seragam yang sangat luas akan memonopoli sebagian besar rentang [0, 255] sambil memperkuat derau halus di area tersebut.</p>
<h4>Rumus & prosedur</h4>
<p>Jika 80% piksel foto malam berada di rentang [5, 15], HE global meregangkan 10 level tersebut menjadi sekitar 204 level (0,8 x 255), membuat derau sensor di langit malam menjadi bintik sangat mencolok dan memampatkan seluruh detail objek terang ke 51 level sisanya.</p>
<h4>Contoh & latihan</h4>
<p>Pada radiografi dada atau foto objek terang berlatar hitam luas, HE global sering membuat citra tampak terlalu pucat (washed-out) dan menenggelamkan detail halus tulang. Latihan: bandingkan secara konseptual perilaku percentile stretching vs HE global pada citra 90% langit hitam dan 10% bulan purnama.</p>
<h4>Batas Cakupan</h4>
<p>Solusi pemotongan puncak histogram adaptif dibahas tuntas pada Bab 10 (CLAHE).</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi kuat kelahiran Histogram Specification (Bab 9) dan CLAHE (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan HE global secara otomatis pada seluruh citra masukan tanpa membedakan apakah latar belakang homogen mendominasi adegan.</p>
</details>

<details open><summary><h3>D. Histogram equalization pada citra berwarna</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pendekatan salah (per kanal RGB) terhadap pendekatan benar (kanal luminansi Y/V/L*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan HE pada kanal luminansi YCbCr, V di HSV, atau L* di CIE L*a*b* lalu menggabungkannya kembali ke RGB tanpa pergeseran rona warna (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Kegagalan visual per-kanal RGB akibat distribusi independen R, G, B; pelestarian warna asli melalui pemisahan krominansi.</p>
<h4>Definisi & notasi</h4>
<p>Menerapkan HE terpisah pada R, G, dan B mengubah rasio antar-kanal warna pada tiap piksel sehingga memicu distorsi warna ekstrem. Pendekatan baku adalah mengonversi RGB ke ruang warna terpisah luminansi (seperti YCbCr), menjalankan HE hanya pada Y, lalu mengonversi balik ke RGB.</p>
<h4>Rumus & prosedur</h4>
<p>Pipeline aman: I_rgb -> I_ycbcr -> Y_eq = HE(Y) -> gabung (Y_eq, Cb, Cr) -> I_rgb_baru. Pastikan clipping ke [0, 255] dilakukan setelah konversi balik ke RGB karena kenaikan ekstrem Y dapat mendorong nilai warna keluar dari gamut RGB.</p>
<h4>Contoh & latihan</h4>
<p>Apabila sebuah foto senja didominasi cahaya oranye (kanal R tinggi, B rendah), HE terpisah per kanal akan mengangkat B secara agresif di area bayangan sehingga langit senja berubah menjadi kebiruan tidak alami. Memakai kanal Y menjaga nuansa hangat oranye tetap utuh. Latihan: terapkan pipeline YCbCr tersebut pada satu citra foto berwarna redup dan bandingkan hasilnya terhadap HE per kanal RGB.</p>
<h4>Batas Cakupan</h4>
<p>Teknik gamut mapping profesional percetakan berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teori ruang warna Bab 5.C-5.D ke operasi histogram.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan konversi balik ruang warna dari YCbCr ke RGB sebelum menampilkan atau menyimpan citra hasil.</p>
</details>

<details open><summary><h3>E. Evaluasi objektif efektivitas peningkatan kontras global</h3></summary>
<p><strong>Catatan:</strong> Mengukur peningkatan kontras dan mengawasi risiko penurunan entropi atau munculnya artefak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan citra sebelum dan sesudah stretching/HE memakai simpangan baku intensitas, entropi Shannon, serta persentase piksel clipped (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Perubahan rentang efektif, penurunan entropi akibat penggabungan bin pada HE diskret, serta perbandingan visual berdampingan.</p>
<h4>Definisi & notasi</h4>
<p>Pada domain diskret, HE tidak pernah dapat menaikkan entropi Shannon citra karena penggabungan dua bin bernilai sama secara matematis hanya dapat mempertahankan atau menurunkan entropi.</p>
<h4>Rumus & prosedur</h4>
<p>Metrik pembanding: Delta_sigma = sigma_sesudah - sigma_sebelum (kenaikan kontras RMS), Delta_H = H_sesudah - H_sebelum (hilangnya informasi bin), dan rasio piksel jenuh (bin 0 + bin 255) / MN.</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah citra berkabut memiliki sigma = 28 dan setelah percentile stretching sigma naik menjadi 64 dengan entropi tetap ~6,4 bit, peningkatan kontras berhasil bersih. Jika setelah HE entropi anjlok drastis dari 6,4 menjadi 4,8 bit, terlalu banyak level tergabung. Latihan: susun tabel evaluasi 4 metrik untuk membandingkan asli, stretching, dan HE global.</p>
<h4>Batas Cakupan</h4>
<p>Metrik penuh kualitas gambar seperti PSNR dan SSIM dibahas khusus pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan metrik Bab 7.C ke validasi hasil Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menilai keberhasilan HE hanya berdasarkan naiknya kontras tanpa mengecek seberapa banyak detail halus yang hancur akibat clipping dan penggabungan bin.</p>
</details>

</details>

<details open><summary><h2>Bab 9: Histogram Specification (Matching) untuk Konsistensi Eksposur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi Histogram Equalization untuk memetakan distribusi intensitas sebuah citra agar menyerupai bentuk histogram target tertentu yang telah ditentukan.</p>

<details open><summary><h3>A. Prinsip Histogram Specification melalui ruang perantara seragam</h3></summary>
<p><strong>Catatan:</strong> Memahami cara menghubungkan dua distribusi berbeda melalui CDF citra sumber dan inversi CDF citra target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan persamaan pemetaan Histogram Specification G^(-1)(T(r)) secara konseptual dan menjelaskan peran ruang seragam perantara z (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Langkah forward s = T(r) pada sumber, langkah forward s = G(z) pada target, pencocokan s yang terdekat, dan inversi pemetaan r -> z.</p>
<h4>Definisi & notasi</h4>
<p>Histogram Specification (matching) bertujuan membentuk citra keluaran yang histogramnya mendekati distribusi target tertentu p_z(z), bukan sekadar rata seperti HE (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Rumus dua tahap: (1) hitung s_k = round((L-1) CDF_src(k)); (2) hitung v_q = round((L-1) CDF_tgt(q)); (3) untuk setiap level k sumber, cari indeks q target yang meminimalkan selisih |v_q - s_k|.</p>
<h4>Contoh & latihan</h4>
<p>Histogram Equalization hanyalah kasus khusus dari Histogram Specification ketika distribusi target p_z(z) dipilih seragam (uniform). Latihan: jelaskan secara intuitif mengapa pemetaan langsung tanpa mencocokkan nilai CDF akan gagal bila skala pencahayaan dua kamera berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimal transport 2D atau Earth Mover's Distance warna penuh.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi langsung rumus HE global Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Mencari pemetaan inversi hanya untuk kesamaan persis v_q == s_k tanpa menangani kasus ketika tidak ada nilai s_k yang persis sama dengan v_q di domain diskret.</p>
</details>

<details open><summary><h3>B. Algoritma diskret Histogram Matching dengan pemecahan seri (tie-breaking)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan perhitungan tabel pencocokan diskret secara eksak menggunakan contoh numerik lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengerjakan tabel pemetaan lengkap sumber -> target 3-bit dan menyelesaikan kondisi beberapa level target memiliki nilai selisih minimum sama (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pembentukan dua array CDF, pencarian argmin |CDF_tgt(q) - CDF_src(k)|, aturan pilih indeks terkecil saat terjadi seri, dan verifikasi histogram hasil.</p>
<h4>Definisi & notasi</h4>
<p>Pada pemetaan diskret, bila dua level target q_1 dan q_2 memiliki jarak |v_q - s_k| yang persis sama, konvensi baku memilih indeks q terkecil agar pemetaan bersifat deterministik dan monoton tak-turun.</p>
<h4>Rumus & prosedur</h4>
<p>LUT pencocokan: untuk setiap k in [0..L-1], LUT[k] = argmin_(q in [0..L-1]) |CDF_tgt(q) - CDF_src(k)|.</p>
<h4>Contoh & latihan</h4>
<p>Misalnya pada citra 3-bit (L=8), jika CDF_src = [0,1, 0,3, 0,7, 1,0, 1,0, 1,0, 1,0, 1,0] dan CDF_tgt = [0,0, 0,0, 0,15, 0,35, 0,65, 0,85, 0,95, 1,0], maka k=0 (0,1) paling dekat ke q=2 (0,15 -> selisih 0,05); k=1 (0,3) paling dekat ke q=3 (0,35); k=2 (0,7) paling dekat ke q=4 (0,65); dan k=3..7 (1,0) ke q=7 (1,0). Latihan: selesaikan seluruh 8 baris tabel pemetaan dan hitung histogram hasil.</p>
<h4>Batas Cakupan</h4>
<p>Implementasi khusus pencocokan warna multi-kanal tingkat lanjut seperti Reinhard color transfer disinggung di 9.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi contoh numerik HE diskret dari Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menerapkan fungsi pemetaan LUT tersebut pada piksel citra sumber setelah tabel selesai dihitung.</p>
</details>

<details open><summary><h3>C. Merancang histogram target analitis (bimodal / Gaussian)</h3></summary>
<p><strong>Catatan:</strong> Membentuk distribusi target sintetis ketika tidak tersedia citra referensi nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang histogram target berbentuk distribusi Gaussian atau campuran dua Gaussian (bimodal) untuk mengatur kecerahan dan kontras citra target (Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Normalisasi diskret kurva analitis p(z), pengaturan mean/std target, serta pengisian bobot dasar kecil agar tidak ada rentang kosong ekstrem.</p>
<h4>Definisi & notasi</h4>
<p>Dalam situasi seperti standardisasi citra mikroskopi atau satelit, sering kali lebih mudah mendefinisikan kurva target p_z(z) secara analitis daripada mencari satu foto acuan sempurna.</p>
<h4>Rumus & prosedur</h4>
<p>Kurva target Gaussian diskret: w(k) = exp(-(k - mu)^2 / (2 sigma^2)) untuk k = 0..L-1, lalu dinormalisasi menjadi p_z(k) = w(k) / sum_j w(j).</p>
<h4>Contoh & latihan</h4>
<p>Untuk menghasilkan foto berkesan cerah seimbang namun kontras tetap tinggi, gunakan kurva Gaussian dengan mu = 128 dan sigma = 55; jika ingin mempertahankan detail bayangan gelap dan latar terang bersamaan, gunakan campuran dua Gaussian pada mu_1 = 60 dan mu_2 = 190. Latihan: hitung perbandingan puncak kurva pada sigma = 20 vs sigma = 60.</p>
<h4>Batas Cakupan</h4>
<p>Teori estimasi densitas kernel lanjutan berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Membantu menyetel target eksposur yang lebih alami daripada HE rata Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai sigma target terlalu sempit (misalnya sigma = 5) sehingga justru memampatkan kontras citra menjadi datar.</p>
</details>

<details open><summary><h3>D. Histogram matching antar-citra untuk konsistensi warna dan pencahayaan</h3></summary>
<p><strong>Catatan:</strong> Menyamakan nuansa eksposur dan keseimbangan warna dari rangkaian foto yang diambil dalam kondisi berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan histogram matching per kanal warna pada foto referensi sejenis (misalnya foto seri waktu atau jahitan panorama) dan memahami batas kegagalannya (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pencocokan seri foto medis/satelit, penyesuaian warna antar-kamera panorama, dan risiko artefak saat komposisi adegan sangat berbeda.</p>
<h4>Definisi & notasi</h4>
<p>Berbeda dari HE global yang merusak keseimbangan warna RGB, histogram matching dari satu citra referensi berwarna yang adegannya serupa mampu mentransfer karakter distribusi cahaya dan warna dengan cukup meyakinkan.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk pencocokan foto seri panorama, hitung histogram hanya pada area tumpang tindih (overlap region) antara citra kiri dan kanan memakai masker ROI (Bab 4.E), bukan seluruh foto.</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah foto siang hari berlatar langit biru dicocokkan dengan referensi foto hutan hijau, pencocokan per kanal RGB langsung akan mengubah warna langit menjadi kehijauan. Latihan: jelaskan dua syarat wajib agar histogram matching berwarna menghasilkan foto yang alami.</p>
<h4>Batas Cakupan</h4>
<p>Color transfer berbasis statistik mean/std di ruang L*a*b* (Reinhard) hanya disebutkan sebagai alternatif ringan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan konsep masking Bab 4.E dan ruang warna Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mencocokkan histogram foto subjek tertutup (close-up) ke foto pemandangan luas tanpa menyeleksi area referensi yang sepadan.</p>
</details>

<details open><summary><h3>E. Keterbatasan pencocokan global dan transisi menuju metode adaptif</h3></summary>
<p><strong>Catatan:</strong> Merangkum mengapa transformasi global (Bab 8 dan 9) tetap tidak mampu mengatasi pencahayaan lokal yang sangat timpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi kasus gagal transformasi histogram global pada citra berbayang separuh dan merumuskan alasan beralih ke CLAHE (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Kasus citra setengah gelap-setengah terang, ketidakmampuan fungsi monotonik tunggal T(r) menaikkan kontras lokal di dua ujung berbeda secara bersamaan, serta kebutuhan pemrosesan berbasis ubin (tile).</p>
<h4>Definisi & notasi</h4>
<p>Seluruh transformasi Bab 6, 8, dan 9 menggunakan satu fungsi pemetaan global T(r) yang sama untuk semua koordinat piksel; maka dua area berbeda yang memiliki intensitas sama pasti mengalami modifikasi identik.</p>
<h4>Rumus & prosedur</h4>
<p>Uji diagnostik: jika sebuah dokumen memiliki bayangan keras di sisi kiri dan lampu silau di sisi kanan, hitung mean lokal tiap kuadran. Bila selisih mean antar-kuadran > 60 level (pada 8-bit), beralihlah ke metode adaptif lokal (CLAHE atau adaptive thresholding).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah foto rontgen yang menampilkan paru-paru gelap dan tulang putih padat memiliki kebutuhan kontras lokal berbeda; satu kurva CDF global akan mengorbankan salah satunya. Latihan: rancang kriteria otomatis pemilih strategi (stretching vs matching vs CLAHE) berdasarkan selisih kuadran citra.</p>
<h4>Batas Cakupan</h4>
<p>Rincian algoritma CLAHE diulas penuh pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung dari Bab 8-9 (global) menuju Bab 10 (adaptif lokal CLAHE).</p>
<h4>Kesalahan umum</h4>
<p>Terus memodifikasi bentuk kurva target histogram global untuk memecahkan masalah pencahayaan lokal yang sebenarnya membutuhkan operasi adaptif spasial.</p>
</details>

</details>

<details open><summary><h2>Bab 10: Ekualisasi Adaptif dan CLAHE (Contrast Limited Adaptive Histogram Equalization)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah algoritma peningkatan kontras lokal terpenting dalam pengolahan citra medis dan fotografi, khususnya CLAHE (Zuiderveld, 1994), termasuk pemotongan puncak histogram, redistribusi, dan interpolasi bilinear antar-ubin.</p>

<details open><summary><h3>A. Adaptive Histogram Equalization (AHE) berbasis ubin dan masalah penguatan derau</h3></summary>
<p><strong>Catatan:</strong> Memahami cara mempertinggi kontras lokal pada blok kecil sekaligus alasan AHE murni meledakkan derau di area polos.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan pembagian citra menjadi grid ubin (tiles) kontekstual dan mendiagnosis penyebab timbulnya bercak derau berat pada AHE tanpa batas klip (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan jendela geser lambat vs grid ubin non-overlapping, kemiringan ekstrem CDF lokal pada latar homogen, serta pengenalan clip limit.</p>
<h4>Definisi & notasi</h4>
<p>AHE membagi citra menjadi wilayah kontekstual kecil (misalnya 8 x 8 ubin) dan menghitung ekualisasi histogram lokal tersendiri pada tiap wilayah sehingga detail tersembunyi di area gelap dan terang muncul bersamaan (Zuiderveld, 1994).</p>
<h4>Rumus & prosedur</h4>
<p>Pada area polos (misalnya langit atau latar belakang x-ray), hampir seluruh piksel ubin menumpuk di sedikit bin sehingga kemiringan CDF lokal dCDF/dr sangat curam dan memperkuat derau sensor kecil menjadi tekstur kasar mencolok.</p>
<h4>Contoh & latihan</h4>
<p>Apabila satu ubin berukuran 64 x 64 (4.096 piksel) memiliki 3.800 piksel di nilai 10 sampai 12, AHE murni memetakan selisih tipis 2 level akibat derau menjadi rentang kontras sangat besar. Latihan: jelaskan perbedaan jumlah komputasi histogram pada metode sliding window per piksel vs grid 8 x 8 ubin.</p>
<h4>Batas Cakupan</h4>
<p>Sejarah perangkat keras paralel MAHEM tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Merupakan evolusi langsung dari HE global Bab 8.B dan dasar penyempurnaan klip pada 10.B.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan AHE murni tanpa batasan klip pada citra medis berderau sehingga tekstur latar polos tampak menyerupai struktur patologis palsu.</p>
</details>

<details open><summary><h3>B. Mekanisme Clip Limit dan redistribusi piksel berlebih pada CLAHE</h3></summary>
<p><strong>Catatan:</strong> Membedah inti algoritma CLAHE: membatasi tinggi maksimum bin histogram lalu membagikan kelebihannya secara merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengerjakan secara manual langkah pemotongan bin (clipping), penjumlahan kelebihan (excess), dan redistribusi merata ke seluruh bin dalam satu ubin (Zuiderveld, 1994).</p>
<h4>Poin bahasan</h4>
<p>Definisi clip limit absolut vs relatif, pembagian kelebihan ke seluruh L bin, iterasi redistribusi bila masih ada bin melewati batas klip, dan pengendalian kemiringan maksimum CDF.</p>
<h4>Definisi & notasi</h4>
<p>CLAHE membatasi kontras lokal dengan memangkas tinggi bin histogram lokal yang melampaui ambang batas clip limit C, sehingga kemiringan maksimum kurva pemetaan CDF terkendali (Zuiderveld, 1994).</p>
<h4>Rumus & prosedur</h4>
<p>Kelebihan total: E = sum_(k: H(k)>C) (H(k) - C). Kenaikan merata per bin: delta = floor(E / L), sisa R = E mod L dibagikan satu per satu dengan jarak langkah merata sepanjang L bin.</p>
<h4>Contoh & latihan</h4>
<p>Untuk histogram H = [10, 80, 5, 5] (total 100 piksel) dengan batas klip C = 40, kelebihan E = 40 dipangkas menjadi [10, 40, 5, 5]. Membagi rata E = 40 ke 4 bin (+10 per bin) menghasilkan [20, 50, 15, 15] (total tetap 100). Karena bin ke-2 kembali melampaui 40 sebesar 10 piksel, redistribusi iteratif membagikan sisa 10 ke 3 bin lainnya menjadi [23, 40, 19, 18] (jumlah tetap 100 piksel, seluruh bin <= 40). Latihan: Hitung hasil redistribusi iteratif jika H = [0, 90, 5, 5] dengan batas klip C = 35.</p>
<h4>Batas Cakupan</h4>
<p>Varian histogram adaptif fuzzy tidak dibahas pada bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jantung teknis CLAHE sebelum penghilangan garis batas ubin (10.C).</p>
<h4>Kesalahan umum</h4>
<p>Membuang piksel yang terpotong di atas clip limit begitu saja tanpa meredistribusikannya sehingga jumlah total probabilitas CDF tidak lagi mencapai 1,0.</p>
</details>

<details open><summary><h3>C. Interpolasi bilinear antar-ubin untuk menghilangkan artefak batas kotak</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara menggabungkan 4 pemetaan CDF ubin tetangga di sekitar setiap piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan rumus interpolasi bilinear dari empat fungsi pemetaan CDF (kiri-atas, kanan-atas, kiri-bawah, kanan-bawah) agar transisi antar-ubin mulus tanpa garis kotak (Zuiderveld, 1994; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan piksel sudut (tanpa interpolasi), tepi (interpolasi linear 2 ubin), dan interior (interpolasi bilinear 4 ubin).</p>
<h4>Definisi & notasi</h4>
<p>Tanpa interpolasi, dua piksel bertetangga yang berada di sisi berlawanan batas ubin mengalami pemetaan CDF berbeda sehingga muncul pola kotak papan catur (blocking artifact) yang jelas.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk piksel interior dengan posisi relatif (a, b) in [0, 1]^2 terhadap pusat 4 ubin terdekat dengan pemetaan T_(00), T_(10), T_(01), T_(11): g = (1-a)(1-b) T_(00)(r) + a(1-b) T_(10)(r) + (1-a)b T_(01)(r) + ab T_(11)(r).</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah piksel bernilai r = 100 tepat berada di titik tengah antara 4 ubin (a = 0,5, b = 0,5) yang masing-masing memetakan r = 100 ke 120, 140, 110, dan 130, nilai keluaran mulusnya adalah 0,25 x (120 + 140 + 110 + 130) = 125. Latihan: hitung nilai keluaran untuk posisi dekat ubin kiri-atas (a = 0,2, b = 0,2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas interpolasi bikubik antar-ubin.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kembali rumus interpolasi bilinear spasial yang telah dibahas pada Bab 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung dan menggabungkan ubin CLAHE secara independen tanpa interpolasi antar-ubin lalu menganggap garis kotak tersebut berasal dari kompresi JPEG.</p>
</details>

<details open><summary><h3>D. Menyetel parameter tileGridSize dan clipLimit pada OpenCV</h3></summary>
<p><strong>Catatan:</strong> Memberikan panduan praktis memilih ukuran ubin dan batas klip sesuai resolusi citra dan tingkat derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan pengaruh membesarkan/mengecilkan tileGridSize dan clipLimit terhadap ketajaman detail lokal, derau latar, serta waktu eksekusi (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Nilai default OpenCV (clipLimit = 2,0..4,0; tileGridSize = (8, 8)), skala proporsional terhadap resolusi 4K vs 512px, serta penerapan pada kanal L* (CIE L*a*b*) atau Y (YCbCr).</p>
<h4>Definisi & notasi</h4>
<p>Parameter clipLimit yang lebih kecil mendekatkan perilaku CLAHE ke citra asli (minim derau, kontras lembut); clipLimit yang sangat besar mendekatkan CLAHE ke AHE murni (kontras sangat tajam, derau kuat). Ukuran tileGridSize lebih besar (misalnya 16 x 16) mempersempit skala lokal.</p>
<h4>Rumus & prosedur</h4>
<p>Untuk citra medis atau foto rendah cahaya bernois tinggi, mulai pengujian dari clipLimit = 1,5 sampai 2,5 dengan tileGridSize = (8, 8). Pada citra berwarna, konversi RGB -> CIE L*a*b*, terapkan CLAHE hanya pada L*, lalu konversi kembali ke RGB.</p>
<h4>Contoh & latihan</h4>
<p>Citra mikroskopi 2.048 x 2.048 yang diberi tileGridSize = (8, 8) memiliki ukuran tiap ubin 256 x 256 piksel. Jika objek sel hanya berdiameter 20 piksel, menaikkan grid ke (16, 16) atau (32, 32) memberi respons lokal lebih spesifik. Latihan: rancang eksperimen grid 3 x 3 (clipLimit 1,5/3,0/6,0 vs tileGridSize 4/8/16) untuk memilih setelan terbaik.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi percepatan SIMD/GPU internal OpenCV tidak diulas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori ruang warna Bab 5.E ke praktik pengolahan citra medis dan kamera di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan CLAHE dengan clipLimit = 40 (batas ekstrem) pada foto ISO tinggi sehingga bintik derau latar menjadi sangat kasar.</p>
</details>

<details open><summary><h3>E. Evaluasi CLAHE pada citra medis dan batasan interpretasi</h3></summary>
<p><strong>Catatan:</strong> Menilai keuntungan visual CLAHE bersama peringatan klinis bahwa pemrosesan kontras dapat mengubah perilaku pembacaan radiolog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merangkum keunggulan dan risiko penggunaan CLAHE pada radiografi/CT serta membedakan peningkatan visibilitas dari penambahan informasi fisis baru (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Temuan peningkatan visibilitas struktur kontras rendah, peringatan kalibrasi pengamat, serta penyimpanan data asli tak tersentuh.</p>
<h4>Definisi & notasi</h4>
<p>CLAHE tidak menciptakan informasi diagnostik baru yang sebelumnya tidak direkam sensor; algoritma ini hanya merentangkan kontras lokal agar struktur lemah masuk ke rentang persepsi mata manusia.</p>
<h4>Rumus & prosedur</h4>
<p>Disiplin audit medis: selalu tampilkan citra asli berdampingan dengan citra CLAHE, catat nilai tepat clipLimit dan tileGridSize pada metadata tampilan, serta jangan pernah menimpa file sumber 12/16-bit asli.</p>
<h4>Contoh & latihan</h4>
<p>Pada evaluasi klinis historis CLAHE (Pizer/Zuiderveld), citra yang diproses memperbaiki persepsi detail rendah tetapi juga dapat mengubah kebiasaan penilaian kategori pengamat jika tidak dilakukan kalibrasi ulang pembaca. Latihan: susun daftar 4 syarat pelaporan parameter CLAHE pada publikasi penelitian atau sistem QC.</p>
<h4>Batas Cakupan</h4>
<p>Aspek regulasi klinis perangkat medis (FDA/CE/Kemenkes) dibahas di Bidang 05.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian pengolahan histogram (Bab 7-10) dan mengantarkan segmentasi biner thresholding (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan gambar hasil CLAHE ekstrem sebagai satu-satunya bukti visual tanpa membandingkannya dengan data mentah asli.</p>
</details>

</details>

<details open><summary><h2>Bab 11: Pengambangan (Thresholding) Global, Metode Otsu, dan Adaptif</h2></summary>
<p><strong>Catatan:</strong> Memisahkan objek latar depan dari latar belakang berdasarkan intensitas global maupun lokal.</p>

<details open><summary><h3>A. Prinsip pengambangan biner global dan pemisahan bimodal</h3></summary>
<p><strong>Catatan:</strong> Mengubah citra grayscale menjadi citra biner menggunakan satu nilai ambang T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan pengambangan global dan mengevaluasi syarat pemisahan histogram bimodal (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Fungsi binerisasi, puncak foreground vs background, lembah histogram, serta pengaruh iluminasi tidak merata.</p>
<h4>Definisi & notasi</h4>
<p>Pengambangan global memetakan setiap piksel f(x, y) menjadi 255 (objek) apabila f(x, y) > T dan 0 (latar) apabila f(x, y) <= T, dengan T konstan untuk seluruh citra (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = 255 jika f(x, y) > T, selain itu 0. Pada iterasi isodata dasar, T baru = 0,5 x (mu_1 + mu_2) hingga perubahan T lebih kecil dari toleransi.</p>
<h4>Contoh & latihan</h4>
<p>Pada dokumen cetak dengan puncak teks gelap di sekitar 45 dan kertas terang di sekitar 220, ambang T = 132 memisahkan teks secara bersih. Jika bayangan lokal menurunkan intensitas kertas menjadi 110, teks dan kertas menyatu menjadi hitam. Latihan: Uji ulang perhitungan contoh di atas dengan menggeser nilai ambang atau parameter bobot sebesar 10% dan amati dampaknya terhadap jumlah piksel objek.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas segmentasi semantik berbasis pembelajaran mendalam atau pengelompokan warna kompleks (dibahas pada rumpun visi komputer).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis statistik histogram pada Bab 7 dan menjadi dasar masker biner untuk evaluasi QC pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan ambang tetap T = 127 selalu efektif untuk semua pencahayaan kamera tanpa memeriksa sebaran histogram aktual.</p>
</details>

<details open><summary><h3>B. Metode Otsu: maksimisasi varians antar-kelas</h3></summary>
<p><strong>Catatan:</strong> Menentukan ambang optimal secara otomatis dari histogram ternormalisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan dan menghitung ambang Otsu untuk meminimalkan varians dalam-kelas (Otsu, 1979; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Probabilitas kelas omega_0 dan omega_1, rata-rata kelas mu_0 dan mu_1, varians antar-kelas sigma_B^2(T), serta pencarian menyeluruh.</p>
<h4>Definisi & notasi</h4>
<p>Metode Otsu mencari nilai ambang T pada rentang [0, L-1] yang memaksimalkan varians antar-kelas antara piksel latar belakang dan latar depan berdasarkan histogram citra (Otsu, 1979).</p>
<h4>Rumus & prosedur</h4>
<p>sigma_B^2(T) = omega_0(T) x omega_1(T) x (mu_0(T) - mu_1(T))^2, dengan omega_0(T) = jumlah p_i untuk i <= T dan mu_T = omega_0 mu_0 + omega_1 mu_1.</p>
<h4>Contoh & latihan</h4>
<p>Misalkan dua kelas memiliki bobot seimbang omega_0 = 0,4 dan omega_1 = 0,6 dengan rata-rata mu_0 = 50 dan mu_1 = 180. Nilai varians antar-kelas pada kandidat T tersebut adalah 0,4 x 0,6 x (130)^2 = 4.056,0. Latihan: Uji ulang perhitungan contoh di atas dengan menggeser nilai ambang atau parameter bobot sebesar 10% dan amati dampaknya terhadap jumlah piksel objek.</p>
<h4>Batas Cakupan</h4>
<p>Otsu mengasumsikan histogram bimodal dan ukuran objek yang tidak terlalu timpang; untuk objek sangat kecil, metode perlu dikombinasikan dengan prapemrosesan lokal.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan distribusi probabilitas intensitas p_i dari Bab 7 dan dapat dipadukan dengan penghalusan derau pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Otsu langsung pada citra dengan gradien iluminasi kuat tanpa koreksi latar belakang atau pengambangan adaptif.</p>
</details>

<details open><summary><h3>C. Pengambangan adaptif lokal: rata-rata, Gaussian, dan Sauvola</h3></summary>
<p><strong>Catatan:</strong> Menghitung ambang berbeda di setiap piksel berdasarkan lingkungan lokalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih rumus ambang lokal untuk dokumen berbayang dan citra pencahayaan tidak seragam (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Jendela tetangga W x W, konstanta offset C, bobot Gaussian, dan normalisasi simpangan baku Sauvola.</p>
<h4>Definisi & notasi</h4>
<p>Pengambangan adaptif menentukan ambang T(x, y) dari statistik lokal di sekitar piksel (x, y) sehingga tahan terhadap perubahan iluminasi lambat lintas bidang citra (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Adaptif rata-rata: T(x, y) = mu_W(x, y) - C. Sauvola: T(x, y) = mu_W(x, y) x (1 + k x (sigma_W(x, y) / R - 1)), dengan R = 128 untuk 8-bit dan k tipikal 0,2 hingga 0,5.</p>
<h4>Contoh & latihan</h4>
<p>Pada area kertas polos berintensitas mu_W = 200 dan simpangan baku rendah sigma_W = 8 dengan k = 0,5 dan R = 128, Sauvola menghasilkan T = 200 x (1 + 0,5 x (8/128 - 1)) = 106,25 sehingga derau kertas tidak berubah menjadi bintik hitam. Latihan: Uji ulang perhitungan contoh di atas dengan menggeser nilai ambang atau parameter bobot sebesar 10% dan amati dampaknya terhadap jumlah piksel objek.</p>
<h4>Batas Cakupan</h4>
<p>Ukuran jendela yang terlalu kecil dapat mengosongkan bagian dalam huruf tebal dan hanya menyisakan garis tepinya.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan filosofi statistik lokal pada CLAHE (Bab 10) dan memakai konvolusi kotak atau Gaussian (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pengambangan adaptif rata-rata dengan C = 0 pada area latar datar sehingga fluktuasi derau acak memicu bercak hitam di seluruh layar.</p>
</details>

<details open><summary><h3>D. Multi-thresholding dan hysteresis thresholding dasar</h3></summary>
<p><strong>Catatan:</strong> Menangani citra lebih dari dua kelas intensitas serta transisi tepi lemah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan multi-thresholding bertingkat dari ambang ganda hysteresis untuk konektivitas piksel (Gonzalez &amp; Woods, 2018; Canny, 1986).</p>
<h4>Poin bahasan</h4>
<p>Vektor ambang T_1 < T_2, pelabelan kelas intensitas, ambang tinggi dan rendah, serta konektivitas piksel kuat-lemah.</p>
<h4>Definisi & notasi</h4>
<p>Multi-thresholding membagi intensitas ke beberapa kelas diskret menggunakan beberapa nilai ambang, sedangkan hysteresis mempertahankan piksel di antara T_rendah dan T_tinggi hanya jika terhubung ke piksel di atas T_tinggi (Canny, 1986).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk 3 kelas: g = 0 jika f <= T_1, g = 127 jika T_1 < f <= T_2, dan g = 255 jika f > T_2. Rasio hysteresis umum pada deteksi tepi adalah T_tinggi : T_rendah = 2 : 1 hingga 3 : 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada inspeksi X-ray las, ambang ganda T_1 = 80 dan T_2 = 175 memisahkan rongga gelap, logam tipis, dan logam padat ke tiga pita abu-abu yang mudah diperiksa operator. Latihan: Uji ulang perhitungan contoh di atas dengan menggeser nilai ambang atau parameter bobot sebesar 10% dan amati dampaknya terhadap jumlah piksel objek.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan konsep intensitas dan konektivitas dasar; penerapan penuh hysteresis untuk tepi gradien dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konsep konektivitas 4 dan 8 dari Bab 4 serta menjadi fondasi langsung tahap akhir deteksi tepi Canny pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan terlalu banyak ambang global pada citra berderau sehingga batas antar-kelas bergetar tanpa makna fisik.</p>
</details>

<details open><summary><h3>E. Evaluasi kualitas binerisasi dan prapemrosesan sebelum ambang</h3></summary>
<p><strong>Catatan:</strong> Mengukur kesesuaian hasil segmentasi ambang dan menekan kesalahan karena derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menilai hasil binerisasi secara kuantitatif dan merancang urutan prapemrosesan penghalusan yang tepat (Burger &amp; Burge, 2022; Otsu, 1979).</p>
<h4>Poin bahasan</h4>
<p>True Positive, False Positive, IoU (Intersection over Union), skor F1, serta urutan blur sebelum thresholding.</p>
<h4>Definisi & notasi</h4>
<p>Kualitas binerisasi dievaluasi dengan membandingkan masker biner prediksi terhadap masker acuan (ground truth) menggunakan rasio tumpang tindih atau keseimbangan presisi dan recall (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>IoU = TP / (TP + FP + FN) dan F1 = 2 x TP / (2 x TP + FP + FN).</p>
<h4>Contoh & latihan</h4>
<p>Jika masker cacat PCB memiliki TP = 900, FP = 100, dan FN = 150 piksel, maka IoU = 900 / 1.150 = 0,7826 dan F1 = 1.800 / 2.050 = 0,8780. Latihan: Uji ulang perhitungan contoh di atas dengan menggeser nilai ambang atau parameter bobot sebesar 10% dan amati dampaknya terhadap jumlah piksel objek.</p>
<h4>Batas Cakupan</h4>
<p>Metrik piksel murni tidak menangkap dampak kegagalan topologis seperti terputusnya satu garis tipis meski nilai IoU tampak tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani segmentasi biner dengan evaluasi kualitas menyeluruh pada Bab 19 dan inspeksi industri pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan akurasi piksel keseluruhan pada objek kecil sehingga latar belakang mendominasi dan menyembunyikan kegagalan deteksi objek.</p>
</details>

</details>

<details open><summary><h2>Bab 12: Konvolusi dan Korelasi Spasial 2D serta Penanganan Batas Citra</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi operator spasial bertetangga untuk seluruh filter linear citra.</p>

<details open><summary><h3>A. Formulasi matematis korelasi dan konvolusi diskret 2D</h3></summary>
<p><strong>Catatan:</strong> Membedakan geseran kernel terbalik dan tidak terbalik pada domain spasial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung keluaran korelasi dan konvolusi 2D secara manual untuk kernel kecil (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kernel berukuran (2a+1) x (2b+1), pembalikan 180 derajat, sifat komutatif dan asosiatif konvolusi, serta operasi perkalian-jumlah.</p>
<h4>Definisi & notasi</h4>
<p>Korelasi mengalikan kernel langsung pada ketetanggaan citra, sedangkan konvolusi terlebih dahulu memutar kernel sebesar 180 derajat (membalik sumbu horizontal dan vertikal) sebelum menjumlahkan hasil kali elemen demi elemen (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Korelasi: (w *corr f)(x, y) = jumlah_s jumlah_t w(s, t) f(x+s, y+t). Konvolusi: (w * f)(x, y) = jumlah_s jumlah_t w(s, t) f(x-s, y-t).</p>
<h4>Contoh & latihan</h4>
<p>Misalkan citra 3x3 adalah baris [1, 2, 3], [4, 5, 6], [7, 8, 9] dan kernel asimetris 3x3 adalah baris [1, 0, 0], [0, 0, 0], [0, 0, -1]. Korelasi di piksel pusat menghasilkan (1 x 1) + (-1 x 9) = -8. Konvolusi memutar kernel 180 derajat menjadi baris [-1, 0, 0], [0, 0, 0], [0, 0, 1], sehingga hasilnya (-1 x 1) + (1 x 9) = +8. Latihan: Hitung keluaran korelasi dan konvolusi pada matriks citra yang sama untuk kernel baris [0, 1, 0], [0, 0, 0], [0, 0, -2].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur konvolusi terpelajari (CNN) yang masuk cakupan visi komputer dan pembelajaran mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tulang punggung Bab 13 (penghalusan), Bab 15 (penajaman), Bab 16 (gradien), dan teorema konvolusi frekuensi di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pustaka perangkat lunak selalu menjalankan konvolusi matematis murni padahal sebagian fungsi filter OpenCV atau SciPy memiliki konvensi korelasi secara bawaan.</p>
</details>

<details open><summary><h3>B. Desain kernel, normalisasi bobot, dan pengawetan kecerahan rata-rata</h3></summary>
<p><strong>Catatan:</strong> Memastikan jumlah bobot kernel selaras dengan tujuan penghalusan atau diferensiasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang dan menormalisasi kernel agar tidak menggeser kecerahan global atau memicu overflow tipe data (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Jumlah bobot sama dengan 1 untuk filter low-pass, jumlah bobot sama dengan 0 untuk operator tepi, serta presisi titik mengambang sementara.</p>
<h4>Definisi & notasi</h4>
<p>Normalisasi kernel membagi setiap elemen bobot dengan faktor skala sehingga jumlah total bobot memenuhi syarat fisis, yaitu 1 agar daerah intensitas konstan tidak berubah kecerahan (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Jika respons daerah konstan bernilai c, maka (w * c)(x, y) = c x jumlah_s jumlah_t w(s, t). Untuk filter penghalus, wajib jumlah bobot = 1; untuk filter deteksi tepi, wajib jumlah bobot = 0.</p>
<h4>Contoh & latihan</h4>
<p>Kernel kotak 3x3 berisi sembilan angka 1 harus dibagi 9 sehingga setiap elemen bernilai 1/9 (0,1111). Tanpa pembagian 9, daerah abu-abu 100 akan melonjak menjadi 900 dan terpotong jenuh ke 255 pada citra 8-bit. Latihan: Verifikasi apakah total bobot kernel pada contoh tersebut tetap menjaga kecerahan rata-rata pada citra konstan bernilai 100.</p>
<h4>Batas Cakupan</h4>
<p>Kernel penajaman high-boost tertentu tetap memiliki jumlah bobot 1 tetapi elemen negatifnya tetap bisa menghasilkan keluaran di luar [0, 255] di sekitar tepi tajam.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemotongan jenuh (clipping) uint8 pada Bab 3 dan evaluasi energi spektral pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan hasil konvolusi berujung negatif (misalnya Laplacian) langsung ke array uint8 sehingga nilai negatif melingkar (wrap-around) menjadi terang.</p>
</details>

<details open><summary><h3>C. Strategi penanganan batas citra (padding)</h3></summary>
<p><strong>Catatan:</strong> Menangani piksel tepi yang jendela kernelnya melampaui dimensi citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih mode padding sesuai dampak artefak tepi dan dimensi keluaran (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Zero padding, replicate (clamp), reflect (mirror), wrap (circular), serta perbandingan ukuran valid vs same.</p>
<h4>Definisi & notasi</h4>
<p>Padding menambahkan piksel sintetis selebar a baris dan b kolom di sekeliling batas citra agar kernel dapat dipusatkan pada seluruh piksel asli tanpa kehilangan dimensi (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk citra M x N dan kernel K_h x K_w (ganjil), ukuran keluaran mode valid adalah (M - K_h + 1) x (N - K_w + 1), sedangkan mode same dengan padding p_h = (K_h - 1)/2 mempertahankan ukuran M x N.</p>
<h4>Contoh & latihan</h4>
<p>Pada sudut kiri atas area konstan 3x3 berisi [100, 100, 100] (semua elemen 100) dengan kernel rata-rata 3x3, mode zero-padding hanya menerima 4 piksel bernilai 100 dan 5 piksel bernilai 0 sehingga keluarannya 400 / 9 = 44,44 (gelap). Mode replicate mengisi seluruh 5 piksel luar dengan 100 sehingga keluarannya 900 / 9 = 100,00 (tanpa bingkai hitam). Latihan: Hitung keluaran piksel pojok untuk kernel rata-rata 5x5 dengan mode zero-padding pada area konstan bernilai 200.</p>
<h4>Batas Cakupan</h4>
<p>Mode wrap/circular hanya cocok untuk citra periodik atau ketika mensimulasikan konvolusi melingkar dari DFT pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keselarasan antara konvolusi spasial dan perkalian DFT di Bab 18 serta meminimalkan tepi palsu pada detektor Sobel di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan zero padding pada citra medis berlatar terang lalu menganggap bingkai gelap artifisial di tepi sebagai kontur jaringan.</p>
</details>

<details open><summary><h3>D. Kompleksitas komputasi dan verifikasi linearitas operator</h3></summary>
<p><strong>Catatan:</strong> Mengukur biaya aritmetika konvolusi langsung dan memvalidasi sifat sistem linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah operasi perkalian-penjumlahan konvolusi langsung dan menguji sifat superposisi operator (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Biaya O(M N K^2), sifat linearitas dan invarian-geser (LSI), serta respons impuls (point spread function).</p>
<h4>Definisi & notasi</h4>
<p>Operator konvolusi diskret merupakan sistem linear invarian-geser (LSI) sehingga keluaran terhadap kombinasi linear dua citra sama dengan kombinasi linear keluaran masing-masing citra (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jumlah perkalian konvolusi langsung satu kanal adalah M x N x K_h x K_w.</p>
<h4>Contoh & latihan</h4>
<p>Citra 1.920 x 1.080 yang dikonvolusi dengan kernel 11x11 secara langsung memerlukan 2.073.600 x 121 = 250.905.600 perkalian per kanal (lebih dari 752 juta perkalian untuk citra RGB). Latihan: Verifikasi apakah total bobot kernel pada contoh tersebut tetap menjaga kecerahan rata-rata pada citra konstan bernilai 100.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi SIMD, GPU, dan integral image khusus hanya disinggung sebagai pembanding performa, bukan fokus desain perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar alasan pemisahan kernel (separabilitas) pada Bab 13 dan percepatan berbasis FFT pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan konvolusi 2D kernel besar secara naif pada video waktu nyata tanpa mengecek apakah kernel dapat dipisahkan menjadi dua lintasan 1D.</p>
</details>

<details open><summary><h3>E. Implementasi bertipe presisi aman dan pengujian kernel dengan citra impuls</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kebenaran implementasi konvolusi memakai unit impulse 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji indeksasi dan arah pembalikan kernel dengan matriks impuls serta menghindari kehilangan presisi (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Citra impuls delta(x, y), ekstraksi kembali bobot kernel, konversi float32 ke uint8 dengan pembulatan, serta uji kekekalan rata-rata.</p>
<h4>Definisi & notasi</h4>
<p>Uji impuls memasukkan citra bernilai 0 di seluruh posisi kecuali satu piksel tengah bernilai 1; keluaran konvolusi harus mereproduksi bobot kernel secara presisi pada lokasi yang sesuai (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>delta(x - x_0, y - y_0) = 1 jika (x, y) = (x_0, y_0), selain itu 0; sehingga (w * delta)(x, y) = w(x - x_0, y - y_0).</p>
<h4>Contoh & latihan</h4>
<p>Misalkan citra impuls 5x5 memiliki nilai 1 tepat di (2, 2) dan 0 di posisi lain, lalu dikonvolusi dengan kernel 3x3 berposisi (0, 0) = 5 dan (2, 2) = -2 (lainnya 0). Karena pembalikan 180 derajat, keluaran menampilkan -2 di koordinat (1, 1) dan 5 di koordinat (3, 3). Latihan: Tentukan koordinat keluaran bernilai 7 bila kernel memiliki bobot 7 pada posisi relatif (-1, 0) terhadap pusat.</p>
<h4>Batas Cakupan</h4>
<p>Uji impuls memvalidasi operator linear tetapi tidak cukup untuk menguji perilaku filter non-linear seperti median pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman korelasi vs konvolusi di Subbab A dan memastikan keakuratan pipeline praktis pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pembulatan ke bilangan bulat di tengah rantai beberapa filter berurutan sehingga kesalahan pembulatan terakumulasi.</p>
</details>

</details>

<details open><summary><h2>Bab 13: Filter Penghalus Linear (Box, Gaussian, Separabilitas Kernel)</h2></summary>
<p><strong>Catatan:</strong> Meredam derau frekuensi tinggi menggunakan perataan bobot spasial yang terukur.</p>

<details open><summary><h3>A. Filter rata-rata (box filter) dan efek pelebaran tepi</h3></summary>
<p><strong>Catatan:</strong> Memahami sifat penghalusan seragam dan keterbatasan respons frekuensi box filter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan box filter, menghitung pengurangan varians derau Gaussian putih, dan mengenali efek ringing/blur kotak (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Bobot seragam 1/K^2, atenuasi derau independen, efek tepi persegi, dan fenomena sidelobe pada domain frekuensi.</p>
<h4>Definisi & notasi</h4>
<p>Box filter mengganti nilai setiap piksel dengan rata-rata aritmetika dari K x K piksel di sekitarnya dengan bobot sama besar (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk derau aditif independen bervarians sigma^2, box filter berukuran K x K menurunkan varians derau menjadi sigma_baru^2 = sigma^2 / K^2, sehingga simpangan baku turun sebesar faktor K.</p>
<h4>Contoh & latihan</h4>
<p>Box filter 3x3 pada citra dengan derau sigma = 15 secara teoretis menurunkan simpangan baku derau di area datar menjadi 15 / 3 = 5, tetapi tepi kontras tajam ikut melebar selebar 2 piksel. Latihan: Bandingkan jumlah perkalian per piksel antara konvolusi 2D langsung dan dua lintasan 1D separabel untuk kernel berukuran 9x9.</p>
<h4>Batas Cakupan</h4>
<p>Tidak efektif untuk derau impuls (salt-and-pepper) yang ekstrem karena satu piksel pencilan menggeser rata-rata seluruh lingkungan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung terhadap Gaussian di Subbab B dan filter median non-linear di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memperbesar ukuran box filter terus-menerus untuk membersihkan derau berat hingga detail tekstur halus hilang sepenuhnya.</p>
</details>

<details open><summary><h3>B. Filter Gaussian 2D dan pengaruh parameter sigma</h3></summary>
<p><strong>Catatan:</strong> Memberi bobot lebih besar pada piksel pusat untuk penghalusan isotropis alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangkitkan kernel Gaussian diskret ternormalisasi dan memilih ukuran jendela terhadap sigma (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Fungsi distribusi Gaussian isotropis, aturan 3-sigma untuk lebar kernel, isotropi rotasional, dan tidak adanya osilasi berlebih.</p>
<h4>Definisi & notasi</h4>
<p>Filter Gaussian memberi bobot piksel berdasarkan fungsi lonceng eksponensial terhadap kuadrat jarak dari pusat, sehingga piksel terdekat berkontribusi paling besar dan artefak kotak diminimalkan (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>G(x, y) = (1 / (2 x pi x sigma^2)) x exp(-(x^2 + y^2) / (2 x sigma^2)). Ukuran kernel ganjil praktis minimal K = 2 x ceil(3 x sigma) + 1 agar mencakup sekitar 99,7% energi.</p>
<h4>Contoh & latihan</h4>
<p>Untuk sigma = 1,0, lebar minimum adalah 2 x 3 + 1 = 7 (kernel 7x7). Kernel 3x3 dengan sigma = 1,0 memotong ekor Gaussian terlalu dini sehingga profilnya mendekati box filter. Latihan: Bandingkan jumlah perkalian per piksel antara konvolusi 2D langsung dan dua lintasan 1D separabel untuk kernel berukuran 9x9.</p>
<h4>Batas Cakupan</h4>
<p>Gaussian tetap mengaburkan tepi tajam objek karena tidak membedakan beda intensitas antar-piksel bertetangga.</p>
<h4>Keterkaitan</h4>
<p>Mendasari prapenghalusan pada Unsharp Masking (Bab 15), deteksi tepi Canny (Bab 17), serta pembanding filter Gaussian frekuensi (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Memilih kernel 3x3 tetap sambil menaikkan sigma menjadi 5,0 tanpa menyadari kernel terpotong dan hampir tidak lagi menyerupai Gaussian.</p>
</details>

<details open><summary><h3>C. Separabilitas kernel 2D menjadi dua lintasan 1D</h3></summary>
<p><strong>Catatan:</strong> Menurunkan kompleksitas komputasi dari kuadratik terhadap ukuran kernel menjadi linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memfaktorkan kernel Gaussian dan box menjadi dua vektor 1D serta menghitung penghematan operasi aritmetika (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Sifat rank-1 matriks kernel, konvolusi baris lalu kolom, faktor percepatan K/2, serta syarat separabilitas.</p>
<h4>Definisi & notasi</h4>
<p>Sebuah kernel 2D berukuran K x K disebut separabel apabila dapat ditulis sebagai hasil kali luar (outer product) dua vektor 1D, yaitu satu vektor kolom dan satu vektor baris (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>G(x, y) = g(x) x g(y). Operasi konvolusi langsung membutuhkan K^2 perkalian per piksel, sedangkan dua lintasan 1D hanya membutuhkan 2K perkalian per piksel (rasio penghematan K / 2).</p>
<h4>Contoh & latihan</h4>
<p>Pada kernel Gaussian 15x15, konvolusi langsung memerlukan 225 perkalian per piksel, sedangkan dua lintasan 1D hanya memerlukan 15 + 15 = 30 perkalian per piksel — penghematan sebesar 7,5 kali lipat. Latihan: Bandingkan jumlah perkalian per piksel antara konvolusi 2D langsung dan dua lintasan 1D separabel untuk kernel berukuran 9x9.</p>
<h4>Batas Cakupan</h4>
<p>Tidak semua kernel 2D bersifat separabel; kernel Gaussian miring (anisotropik berotasi) atau Laplacian 8-tetangga tidak dapat difaktorkan menjadi rank-1 tunggal.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah biaya komputasi pada Bab 12 Subbab D dan diterapkan pada operator Sobel separabel di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pembulatan atau clipping uint8 di antara lintasan horizontal dan vertikal sehingga menimbulkan bias arah.</p>
</details>

<details open><summary><h3>D. Iterasi penghalusan Gaussian dan sifat semigrup</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan beberapa lintasan filter kecil untuk meniru blur berskala besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung sigma efektif dari konvolusi Gaussian beruntun dan menghampiri Gaussian menggunakan box filter berulang (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Penjumlahan varians sigma_eff^2 = sigma_1^2 + sigma_2^2, teorema limit pusat untuk box berulang, dan penghematan memori kernel.</p>
<h4>Definisi & notasi</h4>
<p>Konvolusi dua fungsi Gaussian menghasilkan fungsi Gaussian baru dengan varians sama dengan jumlah kedua varians asalnya, sehingga blur besar dapat dibangun secara bertahap (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>sigma_eff = sqrt(sigma_1^2 + sigma_2^2). Untuk n lintasan identik bersimpangan baku sigma, sigma_eff = sigma x sqrt(n).</p>
<h4>Contoh & latihan</h4>
<p>Menerapkan filter Gaussian dengan sigma = 1,5 sebanyak 4 kali berurutan menghasilkan tingkat penghalusan yang setara dengan satu kali Gaussian bersimpangan baku sigma_eff = 1,5 x sqrt(4) = 3,0. Latihan: Bandingkan jumlah perkalian per piksel antara konvolusi 2D langsung dan dua lintasan 1D separabel untuk kernel berukuran 9x9.</p>
<h4>Batas Cakupan</h4>
<p>Pada citra diskret berukuran kernel terlalu kecil, pengulangan terlalu banyak menimbulkan akumulasi galat pembulatan dan pergeseran batas padding.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prinsip dasar piramida skala dan analisis resolusi bertingkat pada prapemrosesan citra serta penekanan aliasing di Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua kali blur sigma = 2 menghasilkan blur sigma = 4, padahal nilai efektifnya hanya 2 x sqrt(2) atau sekitar 2,83.</p>
</details>

<details open><summary><h3>E. Perbandingan kuantitatif box vs Gaussian terhadap derau aditif</h3></summary>
<p><strong>Catatan:</strong> Mengukur trade-off peredaman derau terhadap ketajaman tepi objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih filter linear optimal berdasarkan metrik reduksi varians dan preservasi tepi (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Trade-off bias-varians, pengukuran lebar transisi tepi (edge spread), serta waktu eksekusi pada citra besar.</p>
<h4>Definisi & notasi</h4>
<p>Evaluasi penghalusan membandingkan sejauh mana varians derau pada wilayah datar berhasil ditekan terhadap pelebaran lebar transisi tepi langkah (step edge) yang muncul akibat perataan (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Pengurangan derau (dB) pada wilayah datar dinyatakan sebagai 10 x log10(var_awal / var_akhir).</p>
<h4>Contoh & latihan</h4>
<p>Box filter 3x3 menurunkan varians derau putih sebesar faktor 9 (9,54 dB), tetapi respons frekuensinya masih menyisakan kebocoran sidelobe yang tidak dimiliki filter Gaussian dengan lebar transisi setara. Latihan: Bandingkan jumlah perkalian per piksel antara konvolusi 2D langsung dan dua lintasan 1D separabel untuk kernel berukuran 9x9.</p>
<h4>Batas Cakupan</h4>
<p>Filter linear tidak mampu mempertahankan tepi kontras tinggi tanpa mengorbankan penghalusan tepat di sisi tepi tersebut.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi transisi menuju filter non-linear penjaga tepi pada Bab 14 dan evaluasi PSNR/SSIM pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menilai kualitas filter penghalus hanya dari rendahnya varians area datar tanpa memeriksa apakah garis tipis dan tepi objek rusak.</p>
</details>

</details>

<details open><summary><h2>Bab 14: Filter Non-Linear Penjaga Tepi (Median dan Bilateral Filter)</h2></summary>
<p><strong>Catatan:</strong> Membersihkan derau impuls maupun derau Gaussian sambil menjaga ketajaman batas objek.</p>

<details open><summary><h3>A. Statistik urutan (order statistics) dan filter median 2D</h3></summary>
<p><strong>Catatan:</strong> Menghapus piksel pencilan ekstrem tanpa menggeser tepi langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan filter median dan menjelaskan mengapa filter ini unggul atas filter rata-rata terhadap derau salt-and-pepper (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengurutan nilai intensitas jendela, nilai tengah, ketahanan terhadap outlier, serta preservasi tepi step edge.</p>
<h4>Definisi & notasi</h4>
<p>Filter median adalah operator non-linear yang mengurutkan seluruh nilai piksel dalam jendela ketetanggaan lalu mengganti piksel pusat dengan nilai tengah urutan tersebut (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk jendela berukuran n = K x K (ganjil), keluaran median adalah elemen ke-((n + 1) / 2) setelah diurutkan dari terkecil hingga terbesar. Median mampu menolak hingga kurang dari 50% piksel pencilan.</p>
<h4>Contoh & latihan</h4>
<p>Pada jendela 3x3 berisi nilai [98, 100, 100, 101, 255, 99, 102, 100, 101] akibat satu bintik derau putih 255, rata-rata melompat ke 117,3 tetapi median tepat memilih 100. Latihan: Jelaskan perubahan hasil filter pada contoh di atas apabila jendela ketetanggaan diperbesar satu tingkat menjadi 5x5.</p>
<h4>Batas Cakupan</h4>
<p>Kurang optimal untuk derau Gaussian murni intensitas rendah karena sedikit mengikis sudut lancip dan menghasilkan blok intensitas datar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan kelemahan box filter pada Bab 13 dan mendukung pembersihan derau impuls medis di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan filter median bersifat linear sehingga dua jendela kecil berurutan dianggap setara dengan satu jendela besar.</p>
</details>

<details open><summary><h3>B. Varian filter statistik urutan: min, max, dan alpha-trimmed mean</h3></summary>
<p><strong>Catatan:</strong> Memilih operator khusus untuk derau dominan gelap, terang, atau campuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan fungsi filter min, max, midpoint, dan alpha-trimmed mean terhadap profil derau citra (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Filter min untuk salt, filter max untuk pepper, pemangkasan d ekstrem pada alpha-trimmed mean, dan sifat morfologis awal.</p>
<h4>Definisi & notasi</h4>
<p>Alpha-trimmed mean membuang d/2 nilai terendah dan d/2 nilai tertinggi di dalam jendela sebelum menghitung rata-rata sisa piksel, memadukan ketahanan outlier dan kelancaran rata-rata (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = (1 / (n - d)) x jumlah elemen terurut dari indeks d/2 + 1 hingga n - d/2. Jika d = 0 menjadi box filter; jika d = n - 1 menjadi median.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra terkontaminasi campuran derau Gaussian ringan dan bintik impuls jarang, jendela 3x3 (n = 9) dengan d = 2 membuang satu piksel tergelap dan satu terterang lalu merata-ratakan 7 piksel sisanya. Latihan: Jelaskan perubahan hasil filter pada contoh di atas apabila jendela ketetanggaan diperbesar satu tingkat menjadi 5x5.</p>
<h4>Batas Cakupan</h4>
<p>Operasi min dan max menggeser ukuran fisik objek (mengerutkan objek terang atau membesarkannya), sehingga bukan filter penghalus netral.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan pemahaman distribusi intensitas ekstrem pada Bab 7 dan prapemrosesan citra terderau di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan filter min untuk meredam bintik pepper (0) karena justru memperbesar bercak hitam menjadi blok 3x3.</p>
</details>

<details open><summary><h3>C. Bilateral filter: pembobotan ganda domain spasial dan rentang intensitas</h3></summary>
<p><strong>Catatan:</strong> Menghaluskan wilayah seragam sambil menolak kontribusi piksel melintasi tepi kontras.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memformulasikan dan menyetel parameter sigma_s dan sigma_r pada bilateral filter (Tomasi &amp; Manduchi, 1998; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kernel domain spasial (sigma_s), kernel rentang intensitas (sigma_r), faktor normalisasi lokal W_p, dan efek kartun bila sigma_r terlalu besar.</p>
<h4>Definisi & notasi</h4>
<p>Bilateral filter mengalikan bobot Gaussian spasial dengan bobot Gaussian selisih intensitas, sehingga piksel yang jauh atau berbeda kecerahan drastis dari piksel pusat mendapat bobot mendekati nol (Tomasi &amp; Manduchi, 1998).</p>
<h4>Rumus & prosedur</h4>
<p>g(p) = (1 / W_p) x jumlah_q f(q) x G_s(||p - q||) x G_r(|f(p) - f(q)|), dengan W_p adalah jumlah seluruh bobot gabungan di lingkungan p.</p>
<h4>Contoh & latihan</h4>
<p>Di sekitar tepi antara wajah (160) dan latar gelap (30) dengan sigma_r = 25, selisih intensitas 130 menghasilkan bobot rentang exp(-130^2 / (2 x 625)) hampir 0, sehingga piksel latar tidak mengotori tepi wajah. Latihan: Jelaskan perubahan hasil filter pada contoh di atas apabila jendela ketetanggaan diperbesar satu tingkat menjadi 5x5.</p>
<h4>Batas Cakupan</h4>
<p>Bilateral filter tidak separabel secara eksak, sehingga biaya komputasi langsung pada radius besar jauh lebih mahal daripada Gaussian biasa.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan filter Gaussian Bab 13 dan sering menjadi tahap pemulusan pada pipeline kamera digital di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel sigma_r terlalu tinggi (misalnya 200 pada citra 8-bit) sehingga bilateral filter berperilaku identik dengan Gaussian blur biasa dan mengaburkan tepi.</p>
</details>

<details open><summary><h3>D. Bilateral filter untuk citra berwarna dan artefak gradien terbalik</h3></summary>
<p><strong>Catatan:</strong> Menjaga konsistensi krominansi saat memfilter citra RGB tiga kanal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jarak warna vektorial untuk bilateral RGB dan mengenali artefak warna atau halo gradien (Tomasi &amp; Manduchi, 1998; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Jarak Euclidean 3 kanal vs ruang Lab/YCbCr, risiko pergeseran rona, dan keterbatasan bilateral pada derau impuls ekstrem.</p>
<h4>Definisi & notasi</h4>
<p>Pada citra warna, bobot rentang bilateral dihitung dari norma selisih vektor warna antar-piksel sehingga ketiga kanal mendapat bobot penggabungan yang selaras dan tidak memicu tepi pelangi (Tomasi &amp; Manduchi, 1998).</p>
<h4>Rumus & prosedur</h4>
<p>Selisih warna Euclidean ||c(p) - c(q)|| = sqrt((R_p - R_q)^2 + (G_p - G_q)^2 + (B_p - B_q)^2). Untuk ruang perseptual CIE Lab, perbedaan tersebut mendekati persepsi mata.</p>
<h4>Contoh & latihan</h4>
<p>Untuk dua piksel RGB c(p) = (200, 20, 20) (merah) dan c(q) = (20, 200, 20) (hijau), jarak warna vektorial Euclidean adalah sqrt((180)^2 + (-180)^2 + 0^2) = sqrt(64.800) = 254,56. Bobot gabungan bersama mencegah tepi pelangi yang muncul bila kanal R, G, dan B difilter terpisah. Latihan: Hitung jarak Euclidean antara (100, 100, 100) dan (130, 140, 100).</p>
<h4>Batas Cakupan</h4>
<p>Tidak efektif untuk menghapus bintik salt-and-pepper terisolasi karena bobot rentang piksel pencilan membuat piksel tersebut mempertahankan dirinya sendiri.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan pemahaman ruang warna pada Bab 5 dan menjadi pembanding terhadap penghalusan luminansi pada YCbCr.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan bilateral filter tunggal untuk membersihkan derau impuls tanpa melakukan filter median ringan terlebih dahulu.</p>
</details>

<details open><summary><h3>E. Panduan pemilihan filter berdasarkan profil derau dan biaya komputasi</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks keputusan cepat antara box, Gaussian, median, dan bilateral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan filter paling tepat berdasarkan jenis derau, kebutuhan ketajaman tepi, dan anggaran waktu proses (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Derau Gaussian vs salt-and-pepper vs Poisson, kompleksitas median naif vs histogram cepat, dan kebutuhan waktu nyata.</p>
<h4>Definisi & notasi</h4>
<p>Pemilihan filter penghalus memetakan distribusi statistik derau pada citra terhadap karakteristik matematis operator linear maupun non-linear untuk mencapai rasio kualitas-kecepatan terbaik (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Biaya sortir naif median adalah O(M N K^2 log K^2), sedangkan median berbasis histogram 8-bit bisa mendekati O(M N) terhadap ukuran jendela.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 1.000 x 1.000 (1 juta piksel), filter bilateral langsung berjendela 9x9 mengevaluasi 81 bobot spasial-dan-rentang per piksel atau 81 juta evaluasi. Sebaliknya, median 3x3 hanya memproses 9 elemen per piksel (9 juta akses piksel) sehingga jauh lebih ringan untuk membersihkan derau impuls 5% pada kamera industri. Latihan: Hitung total evaluasi jendela untuk bilateral 7x7 pada citra 1.920 x 1.080.</p>
<h4>Batas Cakupan</h4>
<p>Panduan ini berfokus pada filter spasial klasik dan tidak mencakup denoiser berbasis jaringan saraf atau wavelet tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 13–14 dan mengarah langsung ke pengujian kuantitatif PSNR/SSIM pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bilateral filter berukuran besar untuk prapemrosesan video 60 fps pada perangkat tertanam berdaya rendah tanpa mempertimbangkan biaya O(M N K^2).</p>
</details>

</details>

<details open><summary><h2>Bab 15: Penajaman Citra (Laplacian, High-Boost, Unsharp Masking)</h2></summary>
<p><strong>Catatan:</strong> Menegaskan detail halus dan transisi tepi menggunakan turunan kedua maupun pengurangan blur.</p>

<details open><summary><h3>A. Operator turunan kedua isotropis: Laplacian 4 dan 8 tetangga</h3></summary>
<p><strong>Catatan:</strong> Menangkap perubahan cepat intensitas ke segala arah tanpa bias orientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan kernel Laplacian diskret dan menghitung hasil penajaman dasar berbasis Laplacian (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Turunan kedua diskret, invariansi rotasi 90 dan 45 derajat, tanda pusat negatif vs positif, serta jumlah bobot nol.</p>
<h4>Definisi & notasi</h4>
<p>Operator Laplacian 2D adalah jumlah turunan parsial kedua terhadap sumbu x dan y sehingga bernilai nol pada daerah datar maupun lereng linear, dan merespons kuat di sekitar tepi serta titik terisolasi (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Laplacian f = d^2f/dx^2 + d^2f/dy^2. Aproksimasi 4-tetangga memakai pusat -4 dan empat tetangga ortogonal +1; versi 8-tetangga memakai pusat -8 dan delapan tetangga +1.</p>
<h4>Contoh & latihan</h4>
<p>Untuk tepi vertikal dengan intensitas [50, 50, 50, 150, 150, 150], respons 4-tetangga menghasilkan [+100] tepat di sisi gelap dan [-100] tepat di sisi terang (zero-crossing di antara dua piksel tepi). Latihan: Hitung keluaran piksel pada contoh di atas jika faktor penguatan penajaman dinaikkan 50% dan terapkan clipping ke rentang [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Sangat sensitif terhadap derau acak frekuensi tinggi sehingga tidak disarankan diterapkan langsung pada citra berderau tanpa penghalusan awal.</p>
<h4>Keterkaitan</h4>
<p>Menyambung prinsip konvolusi kernel nol-jumlah Bab 12 dan menjadi dasar penapisan frekuensi tinggi di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan respons Laplacian pusat negatif dengan tanda salah sehingga tepi justru menjadi kabur bukan bertambah tajam.</p>
</details>

<details open><summary><h3>B. Penajaman citra menggunakan Laplacian gabungan (composite kernel)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan citra asli dan Laplacian dalam satu lintasan konvolusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merakit kernel penajaman tunggal dan mengatur skala kekuatan penajaman c (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Tanda koefisien c = -1 untuk pusat negatif, kernel 4-tetangga [0,-1,0; -1,5,-1; 0,-1,0], dan jumlah bobot 1.</p>
<h4>Definisi & notasi</h4>
<p>Penajaman Laplacian menambahkan atau mengurangkan citra Laplacian terskala ke citra asli untuk meningkatkan kontras tepat di sisi tepi tanpa mengubah kecerahan area seragam (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = f(x, y) + c x Laplacian(f(x, y)), dengan c = -1 jika elemen tengah kernel Laplacian negatif dan c = +1 jika elemen tengah positif.</p>
<h4>Contoh & latihan</h4>
<p>Menggabungkan identitas 3x3 (pusat 1) dikurangi Laplacian 4-tetangga (pusat -4, tetangga +1) menghasilkan satu kernel penajaman dengan pusat 5 dan empat tetangga ortogonal -1; total bobotnya 5 - 4 = 1. Latihan: Hitung keluaran piksel pada contoh di atas jika faktor penguatan penajaman dinaikkan 50% dan terapkan clipping ke rentang [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Penguatan berlebih memunculkan garis halo terang-gelap yang mengganggu di sepanjang batas objek berkontras tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sifat linearitas dan pengawetan kecerahan Bab 12 untuk meningkatkan kejelasan visual citra medis di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Tidak melakukan clipping ke rentang [0, 255] setelah konvolusi penajaman sehingga terjadi luapan nilai piksel di sekitar tepi tajam.</p>
</details>

<details open><summary><h3>C. Unsharp Masking (USM) dan parameter Amount, Radius, Threshold</h3></summary>
<p><strong>Catatan:</strong> Metode penajaman paling luas pada fotografi dan perangkat lunak penyuntingan citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Unsharp Masking dan menyetel ketiga parameternya secara terukur (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan citra kabur Gaussian, pembentukan mask detail, faktor penguatan Amount (k), radius sigma, serta ambang anti-derau.</p>
<h4>Definisi & notasi</h4>
<p>Unsharp Masking membentuk masker frekuensi tinggi dengan mengurangkan versi kabur citra dari citra aslinya, lalu menambahkan masker tersebut kembali dengan bobot penguatan k (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>g_mask(x, y) = f(x, y) - f_blur(x, y) dan g(x, y) = f(x, y) + k x g_mask(x, y). Bila ambang T diterapkan, g_mask hanya ditambahkan ketika |g_mask| >= T.</p>
<h4>Contoh & latihan</h4>
<p>Jika piksel tepi bernilai 160 dan hasil blur Gaussian radius 1,2 bernilai 135, masker adalah +25. Dengan Amount k = 0,8, keluaran menjadi 160 + 0,8 x 25 = 180 sehingga tepi tampak lebih tegas. Latihan: Hitung keluaran piksel pada contoh di atas jika faktor penguatan penajaman dinaikkan 50% dan terapkan clipping ke rentang [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Radius yang terlalu besar memunculkan kontras halo lebar yang tampak tidak alami pada objek manusia atau langit.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan filter Gaussian dari Bab 13 secara langsung dan selaras dengan high-pass filtering pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan Threshold = 0 pada citra ISO tinggi sehingga bintik derau di kulit atau langit ikut dipertajam secara agresif.</p>
</details>

<details open><summary><h3>D. High-boost filtering dan hubungan matematisnya dengan USM</h3></summary>
<p><strong>Catatan:</strong> Memperkuat frekuensi tinggi sekaligus mempertahankan kontribusi citra asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan persamaan high-boost dan membandingkan faktor k > 1 terhadap USM standar k = 1 (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Faktor penguatan A >= 1, kesetaraan dengan USM saat k = A - 1, dan bentuk kernel langsung 3x3.</p>
<h4>Definisi & notasi</h4>
<p>High-boost filtering memperumum unsharp masking dengan mengizinkan faktor penguatan detail lebih besar dari 1 untuk mengangkat komponen kontras rendah sekaligus mempertahankan detail global (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = A x f(x, y) - f_blur(x, y) = (A - 1) x f(x, y) + (f(x, y) - f_blur(x, y)). Saat A = 1, diperoleh filter high-pass murni.</p>
<h4>Contoh & latihan</h4>
<p>Untuk A = 1,5 dan aproksimasi blur 4-tetangga, hasil konvolusi sebanding dengan f + 0,5 x (f - f_blur). Pada area konstan intensitas 100, keluarannya tetap dikalibrasi menjadi 100 bila dinormalisasi. Latihan: Hitung keluaran piksel pada contoh di atas jika faktor penguatan penajaman dinaikkan 50% dan terapkan clipping ke rentang [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Penguatan A terlalu besar cepat memicu saturasi putih dan hitam pada area bayangan maupun sorotan terang.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan operator frekuensi tinggi domain spasial dan domain frekuensi pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi atau mengkalibrasi komponen asli ketika menuliskan rumus A x f - f_blur sehingga kecerahan global naik drastis.</p>
</details>

<details open><summary><h3>E. Risiko penguatan derau dan strategi penajaman selektif</h3></summary>
<p><strong>Catatan:</strong> Mencegah artefak overshoot dan halo saat menajamkan citra nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengendalikan amplifikasi derau saat penajaman menggunakan prapenghalusan dan penajaman kanal luminansi (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Penajaman pada kanal Y (YCbCr) atau L (Lab), efek overshoot/undershoot, dan pasangan median/bilateral sebelum penajaman.</p>
<h4>Definisi & notasi</h4>
<p>Karena derau acak mendominasi frekuensi tinggi, penajaman selektif membatasi penguatan hanya pada kanal luminansi dan tepi yang melampaui ambang energi agar warna tidak pecah (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Jika derau memiliki varians sigma^2 dan masker menambah bobot k, varians derau frekuensi tinggi meningkat sebanding dengan faktor (1 + k)^2 pada puncak respon.</p>
<h4>Contoh & latihan</h4>
<p>Jika kanal Y memiliki simpangan baku derau sigma = 5 (varians 25) dan diterapkan Unsharp Masking dengan Amount k = 0,6 hanya pada kanal Y, penguatan varians derau puncak mencapai (1 + 0,6)^2 = 2,56 kali (varians menjadi 64, simpangan baku 8), sementara kanal Cb dan Cr tidak mengalami kenaikan derau sama sekali. Latihan: Hitung faktor amplifikasi varians derau bila k dinaikkan menjadi 1,2.</p>
<h4>Batas Cakupan</h4>
<p>Penajaman tidak mampu memulihkan detail sejati yang sudah hilang akibat aliasing (Bab 2) atau blur gerak ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Memakai konversi ruang warna Bab 5, penghalusan penjaga tepi Bab 14, dan menjadi praktik standar kamera digital pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap penajaman pasca-tangkap dapat menciptakan kembali resolusi optik asli yang tidak pernah terekam sensor.</p>
</details>

</details>

<details open><summary><h2>Bab 16: Deteksi Tepi Gradien (Roberts, Prewitt, Sobel, Scharr)</h2></summary>
<p><strong>Catatan:</strong> Mengukur laju perubahan intensitas dan arah tepi menggunakan turunan pertama diskret.</p>

<details open><summary><h3>A. Konsep gradien citra 2D: magnitudo dan sudut orientasi</h3></summary>
<p><strong>Catatan:</strong> Menyatakan kekuatan dan arah perubahan kecerahan lokal sebagai vektor 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung vektor gradien, magnitudo tepi, dan sudut orientasi normal terhadap kontur objek (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Turunan parsial g_x dan g_y, magnitudo Euclidean vs aproksimasi L1, serta sudut arah atan2(g_y, g_x).</p>
<h4>Definisi & notasi</h4>
<p>Gradien citra di titik (x, y) adalah vektor dua dimensi [g_x, g_y] yang mengarah ke peningkatan intensitas tercepat; panjang vektor menunjukkan kekuatan tepi (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Magnitudo eksak M = sqrt(g_x^2 + g_y^2), aproksimasi cepat M_1 = |g_x| + |g_y|. Arah gradien theta = atan2(g_y, g_x) dalam radian atau derajat.</p>
<h4>Contoh & latihan</h4>
<p>Jika pada sebuah piksel diperoleh g_x = 60 dan g_y = 80, magnitudo Euclidean adalah sqrt(3.600 + 6.400) = 100,0 dan sudut arahnya atan2(80, 60) sekitar 53,13 derajat terhadap sumbu x positif. Latihan: Hitung ulang magnitudo dan sudut orientasi gradien apabila komponen g_x dan g_y saling ditukar nilainya.</p>
<h4>Batas Cakupan</h4>
<p>Pada titik yang memiliki derau frekuensi tinggi, turunan pertama tetap memperkuat fluktuasi acak sehingga perlu dipadukan dengan penghalusan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar langsung bagi tahap non-maximum suppression pada detektor Canny di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan arah vektor gradien sejajar dengan garis tepi, padahal vektor gradien selalu tegak lurus terhadap kontur tepi.</p>
</details>

<details open><summary><h3>B. Operator Roberts Cross dan Prewitt</h3></summary>
<p><strong>Catatan:</strong> Membandingkan aproksimasi turunan diagonal 2x2 dan perataan seragam 3x3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan kernel Roberts Cross dan Prewitt serta mengevaluasi kelemahan pusat dan sensitivitas deraunya (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kernel diagonal 2x2 Roberts, pergeseran setengah piksel, kernel 3x3 Prewitt dengan bobot [1,1,1], dan pengurangan derau ortogonal.</p>
<h4>Definisi & notasi</h4>
<p>Roberts Cross menghitung selisih silang 2x2 untuk mendeteksi tepi diagonal cepat, sedangkan Prewitt memperluas menjadi jendela 3x3 yang menggabungkan selisih terpusat dengan perataan seragam (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Prewitt horizontal g_x memakai baris [-1, 0, 1] yang diulang tiga baris. Roberts memakai [1, 0; 0, -1] dan [0, 1; -1, 0].</p>
<h4>Contoh & latihan</h4>
<p>Untuk tepi vertikal tajam dari intensitas 20 ke 120, kernel Prewitt 3x3 menghasilkan respons g_x = 3 x (120 - 20) = 300 dan g_y = 0 pada kolom transisi. Latihan: Hitung ulang magnitudo dan sudut orientasi gradien apabila komponen g_x dan g_y saling ditukar nilainya.</p>
<h4>Batas Cakupan</h4>
<p>Kernel 2x2 Roberts tidak simetris terhadap satu titik pusat sehingga lokasi tepinya bergeser setengah piksel dan sangat rentan derau.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan evolusi desain operator sebelum masuk ke bobot binomial Sobel pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menilai skala keluaran Prewitt dan Sobel dapat dibandingkan memakai nilai ambang yang sama tanpa normalisasi jumlah bobot positif.</p>
</details>

<details open><summary><h3>C. Operator Sobel 3x3 dan sifat separabilitasnya</h3></summary>
<p><strong>Catatan:</strong> Operator gradien klasik paling populer berkat keseimbangan ketajaman dan redaman derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memfaktorkan kernel Sobel ke penghalusan binomial dan selisih terpusat serta menghitung magnitudo tepi Sobel (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Bobot [1, 2, 1] untuk penghalusan ortogonal, bobot [-1, 0, 1] untuk diferensiasi, serta skalabilitas kernel 5x5.</p>
<h4>Definisi & notasi</h4>
<p>Operator Sobel memberi bobot lebih besar (2 kali) pada baris atau kolom tengah yang sejajar dengan piksel pusat sehingga mengurangi derau tanpa merusak ketajaman tepi vertikal maupun horizontal (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>G_x = [1, 2, 1]^T x [-1, 0, 1] menghasilkan baris [-1, 0, 1], [-2, 0, 2], [-1, 0, 1]. G_y adalah transpos dari G_x.</p>
<h4>Contoh & latihan</h4>
<p>Pada tepi vertikal ideal dari 20 ke 120, keluaran Sobel G_x = (1 + 2 + 1) x (120 - 20) = 400 (dengan faktor skala 8 jika dinormalisasi ke beda intensitas per piksel, yakni 400 / 8 = 50). Latihan: Hitung ulang magnitudo dan sudut orientasi gradien apabila komponen g_x dan g_y saling ditukar nilainya.</p>
<h4>Batas Cakupan</h4>
<p>Sobel 3x3 masih memiliki sedikit ketidakisotropian sudut pada tepi miring sekitar 22,5 hingga 45 derajat.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung prinsip separabilitas kernel Bab 13 dan menjadi tahap standar penentuan gradien pada Canny Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pemotongan uint8 pada g_x dan g_y sebelum menghitung magnitudo sehingga respons tepi negatif hilang separuh.</p>
</details>

<details open><summary><h3>D. Operator Scharr untuk akurasi isotropi rotasi yang lebih tinggi</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan bobot kernel 3x3 agar kesalahan estimasi sudut tepi jauh lebih kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan keunggulan isotropi rotasi Scharr terhadap Sobel pada aplikasi estimasi orientasi tepi (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Vektor penghalus [3, 10, 3], selisih [-1, 0, 1], kesalahan arah sudut minimal, serta faktor normalisasi 32.</p>
<h4>Definisi & notasi</h4>
<p>Operator Scharr menggunakan bobot teroptimasi [3, 10, 3] yang dipasangkan dengan diferensiator [-1, 0, 1] sehingga akurasi arah gradien pada berbagai sudut tepi jauh melampaui Sobel 3x3 (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>G_x Scharr memiliki baris [-3, 0, 3], [-10, 0, 10], [-3, 0, 3] dengan total bobot positif 16 (faktor skala diferensial terpusat 32).</p>
<h4>Contoh & latihan</h4>
<p>Pada tepi vertikal ideal dari intensitas 20 ke 120, kernel Scharr G_x dengan kolom [-3, -10, -3] dan [3, 10, 3] menghasilkan (3 + 10 + 3) x (120 - 20) = 1.600. Setelah dibagi faktor normalisasi 32, diperoleh 50,0 — sama persis dengan hasil normalisasi Sobel (400 / 8 = 50,0) tetapi dengan akurasi orientasi sudut miring yang jauh lebih baik. Latihan: Hitung respons Scharr G_x sebelum dan sesudah normalisasi untuk transisi intensitas 40 ke 200.</p>
<h4>Batas Cakupan</h4>
<p>Karena skala angkanya 4 kali lipat Sobel (32 dibanding 8), nilai ambang magnitudo tepi wajib disesuaikan secara proporsional.</p>
<h4>Keterkaitan</h4>
<p>Alternatif langsung untuk tahap gradien Sobel di Bab 17 maupun deteksi orientasi fitur pada visi komputer lanjutan.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti fungsi Sobel ke Scharr di kode produksi tanpa menyesuaikan ambang binerisasi atau faktor normalisasi keluaran.</p>
</details>

<details open><summary><h3>E. Pengambangan magnitudo gradien dan keterbatasan tepi tebal</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi masalah detektor gradien murni sebelum tahap penipisan Canny.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan ambang pada peta magnitudo Sobel dan mendiagnosis penyebab tepi tebal, putus-putus, atau palsu (Gonzalez &amp; Woods, 2018; Canny, 1986).</p>
<h4>Poin bahasan</h4>
<p>Ketebalan garis tepi multi-piksel, sensitivitas pilihan ambang tunggal, serta trade-off kelengkapan kontur dan derau.</p>
<h4>Definisi & notasi</h4>
<p>Deteksi tepi berbasis ambang tunggal menandai setiap piksel sebagai tepi jika M(x, y) >= T; akibatnya lereng tepi landai berubah menjadi pita tebal bukan garis satu piksel (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>E(x, y) = 255 jika M(x, y) >= T, selain itu 0.</p>
<h4>Contoh & latihan</h4>
<p>Misalkan tiga piksel tepi berturut-turut memiliki magnitudo Sobel [85, 130, 72] dan sebuah bintik derau bernilai 70. Pada ambang T = 60, ketiganya membentuk pita tebal 3 piksel dan bintik derau lolos sebagai tepi palsu. Jika T dinaikkan ke 140, baik bintik derau maupun seluruh tepi objek tersebut terhapus. Latihan: Tentukan piksel mana yang bertahan pada rangkaian magnitudo [55, 118, 95, 40] untuk ambang T = 80.</p>
<h4>Batas Cakupan</h4>
<p>Pengambangan tunggal tidak mampu sekaligus menjamin tepi setipis satu piksel dan kelangsungan kontur lemah.</p>
<h4>Keterkaitan</h4>
<p>Secara langsung memotivasi desain empat tahap deteksi tepi Canny pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Berusaha mendapatkan garis tepi setipis satu piksel hanya dengan terus menaikkan ambang Sobel hingga detail tepi objek hilang.</p>
</details>

</details>

<details open><summary><h2>Bab 17: Deteksi Tepi Canny (Non-Maximum Suppression dan Hysteresis)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari detektor tepi optimal multi-tahap yang menghasilkan kontur tipis dan berkesinambungan.</p>

<details open><summary><h3>A. Tiga kriteria optimalitas Canny dan ikhtisar arsitektur empat tahap</h3></summary>
<p><strong>Catatan:</strong> Merumuskan prinsip kualitas deteksi tepi: akurat, terlokalisasi, dan respons tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan ketiga kriteria Canny dan urutan tahap pipelinnya secara menyeluruh (Canny, 1986; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Good detection (SNR tinggi), good localization, single response per edge, dan alur Gaussian -> Gradien -> NMS -> Hysteresis.</p>
<h4>Definisi & notasi</h4>
<p>Detektor tepi Canny dirancang secara matematis untuk meminimalkan rasio galat deteksi, meminimalkan jarak antara tepi terdeteksi dan tepi sejati, serta menekan kemunculan tepi ganda pada satu batas (Canny, 1986).</p>
<h4>Rumus & prosedur</h4>
<p>Rangkaian pipa: f_s = G_sigma * f -> (M, theta) = gradien(f_s) -> M_nms = NMS(M, theta) -> E = hysteresis(M_nms, T_rendah, T_tinggi).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra kalibrasi papan catur 512 x 512 dengan derau Gaussian ringan (sigma_derau = 6), prapenghalusan diikuti Sobel, NMS, dan hysteresis memangkas lebar respons tepi dari pita 3 piksel (sekitar 12.000 piksel tepi) menjadi garis tipis 1 piksel (sekitar 4.000 piksel tepi) tanpa memutus kontur petak. Latihan: Sebutkan tahap Canny mana yang bertanggung jawab langsung memenuhi kriteria single response per edge.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup pelacakan kontur tingkat objek atau pengenalan bentuk (masuk cakupan visi komputer Buku 24–29).</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan penghalusan Gaussian (Bab 13), gradien Sobel (Bab 16), serta konektivitas dan hysteresis (Bab 4 dan Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan tahap prapenghalusan Gaussian sebelum menghitung gradien sehingga kriteria SNR Canny gagal total.</p>
</details>

<details open><summary><h3>B. Tahap prapenghalusan Gaussian dan estimasi gradien terarah</h3></summary>
<p><strong>Catatan:</strong> Menyetel parameter sigma untuk memilih skala detail tepi yang ingin dipertahankan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih sigma penghalusan dan memahami pengaruhnya terhadap lokalisasi tepi pada Canny (Canny, 1986; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Trade-off sigma kecil (detail tajam, rentan derau) vs sigma besar (bersih, sudut membulat), serta normalisasi gradien.</p>
<h4>Definisi & notasi</h4>
<p>Prapenghalusan Gaussian bertindak sebagai filter penekan derau frekuensi tinggi yang menentukan skala spasial minimum tepi yang akan lolos ke tahap estimasi gradien (Canny, 1986).</p>
<h4>Rumus & prosedur</h4>
<p>Semakin besar sigma, puncak turunan pertama tepi tetap akurat untuk garis lurus tetapi sudut tajam bergeser proporsional terhadap sigma.</p>
<h4>Contoh & latihan</h4>
<p>Dengan aturan lebar kernel 3-sigma, penghalusan Gaussian sigma = 1,0 memerlukan kernel minimal K = 2 x ceil(3 x 1,0) + 1 = 7 (7x7) untuk retak rambut halus, sedangkan sigma = 2,0 memerlukan K = 2 x ceil(3 x 2,0) + 1 = 13 (13x13) untuk menekan tekstur kertas pada kemasan di ban berjalan. Latihan: Hitung ukuran kernel ganjil minimal untuk sigma = 1,4.</p>
<h4>Batas Cakupan</h4>
<p>Nilai sigma terlalu besar dapat menggabungkan dua tepi berdekatan menjadi satu respons tunggal atau menggeser posisinya.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan sifat separabilitas Gaussian (Bab 13) dan ketepatan sudut Sobel/Scharr (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Menyetel sigma terlalu besar pada gambar dokumen kecil sehingga karakter huruf menyatu dan hilang kontur dalamnya.</p>
</details>

<details open><summary><h3>C. Non-Maximum Suppression (NMS) sepanjang arah gradien</h3></summary>
<p><strong>Catatan:</strong> Menipiskan pita respons gradien menjadi garis tepi selebar tepat satu piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan kuantisasi sudut 4 arah dan interpolasi tetangga untuk penekanan non-maksimum (Canny, 1986; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kuantisasi sudut 0, 45, 90, 135 derajat, perbandingan magnitudo terhadap dua tetangga di sepanjang gradien, dan penekanan ke nol.</p>
<h4>Definisi & notasi</h4>
<p>Non-Maximum Suppression mempertahankan magnitudo piksel hanya apabila nilainya merupakan maksimum lokal dibandingkan dua piksel tetangga yang berada di sepanjang garis arah gradiennya (Canny, 1986).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk sudut sekitar 0 derajat (tepi vertikal), M(x, y) dipertahankan jika M(x, y) >= M(x, y-1) dan M(x, y) >= M(x, y+1); selain itu diubah menjadi 0.</p>
<h4>Contoh & latihan</h4>
<p>Jika tiga piksel berurutan melintasi tepi vertikal memiliki magnitudo [45, 120, 62], hanya piksel tengah bernilai 120 yang dipertahankan sementara 45 dan 62 ditekan menjadi 0. Latihan: Evaluasi apakah piksel lemah pada contoh di atas tetap dipertahankan jika ambang tinggi T_H dinaikkan melampaui magnitudo tepi terkuat.</p>
<h4>Batas Cakupan</h4>
<p>Pada sudut tepi di dekat batas sektor kuantisasi, versi tanpa interpolasi bilinear kadang memunculkan pola tangga kecil (jaggedness).</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan kelemahan pita tepi tebal pada Bab 16 Subbab E secara sistematis.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan magnitudo dengan tetangga sejajar garis tepi alih-alih tetangga tegak lurus (sepanjang arah gradien), sehingga seluruh tepi justru terhapus.</p>
</details>

<details open><summary><h3>D. Ambang ganda (double thresholding) dan pelacakan hysteresis</h3></summary>
<p><strong>Catatan:</strong> Menjaga kelangsungan segmen tepi lemah yang terhubung ke tepi kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasi tepi kuat, lemah, dan non-tepi serta melacak keterhubungan 8-tetangga untuk keluaran akhir (Canny, 1986; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Ambang tinggi T_H dan ambang rendah T_L, rasio praktis 2:1 hingga 3:1, serta penelusuran BFS/DFS konektivitas 8.</p>
<h4>Definisi & notasi</h4>
<p>Ambang ganda memisahkan piksel NMS menjadi tepi kuat (>= T_H), tepi lemah (T_L <= M < T_H), dan bukan tepi (< T_L); hysteresis kemudian menerima tepi lemah hanya bila terhubung ke minimal satu tepi kuat (Canny, 1986).</p>
<h4>Rumus & prosedur</h4>
<p>Rekomendasi awal klasik adalah rasio T_H : T_L sekitar 2 : 1 hingga 3 : 1, misalnya T_L = 0,66 x median(f) dan T_H = 1,33 x median(f) untuk heuristik cepat.</p>
<h4>Contoh & latihan</h4>
<p>Dengan T_L = 50 dan T_H = 120, sebuah rantai piksel bermagnitudo 85 yang menempel pada ujung garis tepi 140 akan diselamatkan sebagai tepi utuh, sedangkan bintik derau 85 yang terisolasi di latar belakang dibuang. Latihan: Evaluasi apakah piksel lemah pada contoh di atas tetap dipertahankan jika ambang tinggi T_H dinaikkan melampaui magnitudo tepi terkuat.</p>
<h4>Batas Cakupan</h4>
<p>Jika nilai T_H ditetapkan terlalu tinggi sehingga tidak ada piksel kuat sama sekali pada kontur objek redup, seluruh tepi objek hilang.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konektivitas 8 dari Bab 4 dan konsep ambang hysteresis dari Bab 11 secara penuh.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan T_L dan T_H secara acak pada nilai tetap untuk semua citra tanpa mempertimbangkan skala kecerahan dan kontras citra aktual.</p>
</details>

<details open><summary><h3>E. Penyetelan parameter Canny otomatis dan perbandingan terhadap Sobel</h3></summary>
<p><strong>Catatan:</strong> Mempercepat kalibrasi ambang Canny pada berbagai kondisi pencahayaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang strategi pemilihan ambang adaptif berbasis statistik citra dan mengevaluasi keunggulan Canny secara terukur (Burger &amp; Burge, 2022; Canny, 1986).</p>
<h4>Poin bahasan</h4>
<p>Pendekatan median, metode Otsu sebagai rujukan T_H, evaluasi ketipisan tepi, dan profil waktu eksekusi.</p>
<h4>Definisi & notasi</h4>
<p>Penyetelan otomatis parameter Canny menurunkan T_H dan T_L dari distribusi statistik citra (seperti nilai median atau ambang Otsu) agar hasil deteksi tetap stabil saat eksposur berubah (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Heuristik berbasis Otsu sering menggunakan T_H = T_Otsu dan T_L = 0,5 x T_Otsu pada peta citra yang telah dinormalisasi.</p>
<h4>Contoh & latihan</h4>
<p>Jika median intensitas citra adalah 120, heuristik otomatis menghasilkan T_L = 0,66 x 120 = 79,2 dan T_H = 1,33 x 120 = 159,6 (rasio sekitar 2:1). Dengan pendekatan Otsu yang menghasilkan T_Otsu = 140, dipilih pasangan T_L = 70 dan T_H = 140 sehingga kontur tetap konsisten saat eksposur bergeser 20%. Latihan: Hitung pasangan T_L dan T_H menggunakan heuristik median jika median intensitas citra turun menjadi 90.</p>
<h4>Batas Cakupan</h4>
<p>Heuristik otomatis tetap memerlukan uji validasi pada sampel citra tergelap dan terterang dalam domain produksi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung metode Otsu Bab 11 dan langsung diterapkan pada studi kasus inspeksi kualitas (QC) Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan keluaran biner Canny dengan keluaran magnitudo mentah Sobel tanpa menyamakan tahapan penghalusan dan binerisasinya.</p>
</details>

</details>

<details open><summary><h2>Bab 18: Pengolahan Citra dalam Domain Frekuensi (DFT 2D &amp; Filter)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis dan memanipulasi komponen frekuensi spasial citra menggunakan Transformasi Fourier.</p>

<details open><summary><h3>A. Transformasi Fourier Diskret 2D (DFT 2D) dan spektrum magnitudo</h3></summary>
<p><strong>Catatan:</strong> Menguraikan citra spasial menjadi penjumlahan gelombang sinusoidal 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menginterpretasikan komponen frekuensi rendah, tinggi, dan pergeseran spektrum (fftshift) pada DFT 2D (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Bagian riil dan imajiner, magnitudo logaritmik, fase spektral, komponen DC di tengah, serta rotasi simetris spektrum.</p>
<h4>Definisi & notasi</h4>
<p>DFT 2D memetakan citra diskret f(x, y) berukuran M x N menjadi matriks bilangan kompleks F(u, v) yang merepresentasikan amplitudo dan fase frekuensi spasial pada sumbu horizontal u dan vertikal v (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>F(u, v) = jumlah_x jumlah_y f(x, y) x exp(-j x 2 x pi x (ux/M + vy/N)). Visualisasi spektrum memakai log(1 + |F(u, v)|).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 x 256 yang berisi pola garis vertikal berulang setiap periode d = 8 piksel (32 siklus melintasi lebar citra), spektrum DFT 2D setelah fftshift menampilkan dua puncak simetris terang pada koordinat u = +32 dan u = -32 dari pusat DC. Latihan: Tentukan jarak piksel puncak frekuensi dari pusat DC untuk pola garis horizontal dengan periode 16 piksel pada citra 512 x 512.</p>
<h4>Batas Cakupan</h4>
<p>Spektrum magnitudo saja tidak cukup merekonstruksi bentuk objek; informasi fase menyimpan lokasi struktural tepi dan garis.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan langsung mekanisme aliasing frekuensi tinggi Bab 2 dan transformasi logaritmik visualisasi Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan spektrum magnitudo linear tanpa kompresi logaritmik sehingga komponen DC mendominasi dan seluruh frekuensi lain tampak hitam.</p>
</details>

<details open><summary><h3>B. Teorema konvolusi 2D dan percepatan memakai FFT</h3></summary>
<p><strong>Catatan:</strong> Mengubah operasi konvolusi spasial besar menjadi perkalian elemen demi elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memanfaatkan teorema konvolusi untuk membandingkan biaya komputasi konvolusi spasial vs FFT (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Kesetaraan konvolusi melingkar dan perkalian F(u,v)H(u,v), padding anti wrap-around, dan kompleksitas O(MN log(MN)).</p>
<h4>Definisi & notasi</h4>
<p>Teorema konvolusi menyatakan bahwa konvolusi dua fungsi di domain spasial setara dengan perkalian titik-ke-titik transformasi Fourier keduanya di domain frekuensi, diikuti transformasi balik IDFT (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>f * h setara dengan IDFT(DFT(f) x DFT(h)). Untuk menghindari konvolusi melingkar, kedua matriks dipadding minimal ke ukuran P >= M + K_h - 1 dan Q >= N + K_w - 1.</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 1.024 x 1.024, konvolusi langsung non-separabel dengan kernel 31x31 membutuhkan 961 operasi per piksel, sedangkan jalur FFT hanya membutuhkan sekitar 2 x log2(1.024) x konstanta kecil per piksel sehingga jauh lebih cepat. Latihan: Jelaskan bagaimana perubahan ukuran citra dua kali lipat memengaruhi letak relatif komponen frekuensi rendah dan tinggi pada spektrum DFT.</p>
<h4>Batas Cakupan</h4>
<p>Untuk kernel kecil (3x3 atau 5x5) dan kernel separabel, konvolusi spasial langsung tetap lebih cepat karena tanpa overhead transformasi bolak-balik.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan tantangan biaya komputasi konvolusi kernel besar non-separabel pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan DFT citra dan kernel tanpa zero-padding memadai sehingga tepi kanan citra bocor melingkar ke sisi kiri.</p>
</details>

<details open><summary><h3>C. Filter low-pass domain frekuensi: Ideal, Butterworth, dan Gaussian</h3></summary>
<p><strong>Catatan:</strong> Meredam frekuensi tinggi untuk penghalusan sambil mencegah artefak ringing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang fungsi transfer ILPF, BLPF, dan GLPF serta mengevaluasi efek ringing (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Jarak frekuensi D(u, v) dari pusat DC, frekuensi potong D_0, orde Butterworth n, serta ketiadaan ringing pada Gaussian.</p>
<h4>Definisi & notasi</h4>
<p>Filter low-pass meloloskan komponen frekuensi dekat pusat DC (variasi intensitas lambat) dan meredam komponen jauh dari pusat (tepi tajam dan derau halus) sesuai kurva transfer H(u, v) (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Gaussian LPF: H(u, v) = exp(-D(u, v)^2 / (2 x D_0^2)). Butterworth LPF: H(u, v) = 1 / (1 + (D(u, v) / D_0)^(2n)).</p>
<h4>Contoh & latihan</h4>
<p>Pada frekuensi potong D_0 = 40 dan jarak D(u, v) = 40, Gaussian LPF menghasilkan H = exp(-40^2 / (2 x 40^2)) = exp(-0,5) = 0,6065 tanpa osilasi riak, sedangkan Butterworth LPF orde berapa pun tepat bernilai H = 1 / (1 + 1) = 0,5000. Ideal LPF melompat kasar dari 1 ke 0 sehingga memicu ringing Gibbs. Latihan: Hitung nilai H(u, v) Gaussian LPF saat D = 80 dan D_0 = 40.</p>
<h4>Batas Cakupan</h4>
<p>Filter low-pass global memperlakukan derau dan tepi sejati sama rata sehingga selalu mengurangi ketajaman kontur.</p>
<h4>Keterkaitan</h4>
<p>Dual langsung dari filter penghalus Gaussian spasial Bab 13 dengan hubungan lebar terbalik antara sigma spasial dan D_0 frekuensi.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Ideal Low-Pass Filter untuk penghalusan foto nyata tanpa mengantisipasi artefak riak Gibbs di sekitar garis lurus.</p>
</details>

<details open><summary><h3>D. Filter high-pass dan high-frequency emphasis</h3></summary>
<p><strong>Catatan:</strong> Menonjolkan tepi dan detail halus langsung dari spektrum frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membentuk filter high-pass dari komplemen low-pass dan menjaga kecerahan global dengan high-frequency emphasis (Gonzalez &amp; Woods, 2018; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Relasi H_hp = 1 - H_lp, hilangnya rata-rata kecerahan bila DC dinolkan, serta penguatan emphasis a + b x H_hp.</p>
<h4>Definisi & notasi</h4>
<p>Filter high-pass menekan komponen frekuensi rendah di sekitar pusat spektrum dan meloloskan perubahan cepat; high-frequency emphasis menambahkan offset konstanta agar latar belakang tetap utuh (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>H_hp(u, v) = 1 - H_lp(u, v). High-frequency emphasis: H_hfe(u, v) = k_1 + k_2 x H_hp(u, v), dengan k_1 >= 0 dan k_2 > k_1.</p>
<h4>Contoh & latihan</h4>
<p>Untuk Gaussian HPF pada D = D_0 = 40, diperoleh H_hp = 1 - 0,6065 = 0,3935, Bila dipakai High-Frequency Emphasis dengan k_1 = 0,5 dan k_2 = 2,0, nilai transfer menjadi H_hfe = 0,5 + 2,0 x 0,3935 = 1,2869 sehingga detail tepi diperkuat sembari komponen DC tetap bertahan di angka 0,5. Latihan: Hitung nilai H_hfe saat D = 0 (komponen DC) untuk k_1 = 0,5 dan k_2 = 2,0.</p>
<h4>Batas Cakupan</h4>
<p>Bila komponen DC terlalu besar, dinamika hasil IDFT dapat melebar sehingga memerlukan normalisasi atau ekualisasi histogram lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan unsharp masking dan high-boost filtering pada domain spasial Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan filter high-pass murni lalu mengharapkan kecerahan latar belakang tetap sama seperti citra asli.</p>
</details>

<details open><summary><h3>E. Notch reject filter untuk menghapus derau periodik</h3></summary>
<p><strong>Catatan:</strong> Membersihkan pola garis bergelombang atau interferensi listrik secara bedah frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi pasangan puncak simetris derau periodik pada spektrum dan merancang notch filter (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pola moire dan interferensi sinusoidal, titik energi simetris (u_k, v_k) dan (-u_k, -v_k), serta radius tekan notch.</p>
<h4>Definisi & notasi</h4>
<p>Notch reject filter adalah filter selektif yang meredam energi frekuensi hanya di sekitar pasangan koordinat titik sempit pada spektrum DFT, sehingga pola periodik hilang tanpa merusak detail citra lainnya (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>H_NR(u, v) = hasil kali pasangan H_k(u, v) x H_-k(u, v) dengan fungsi transisi Butterworth atau Gaussian berpusat di titik puncak derau.</p>
<h4>Contoh & latihan</h4>
<p>Jika garis interferensi sinusoidal menghasilkan sepasang puncak terang pada offset (+18, -12) dan (-18, +12) dari pusat DC, jarak keduanya dari pusat adalah sqrt(18^2 + 12^2) = 21,63 piksel. Memasang sepasang notch Gaussian beradius 5 tepat di kedua titik tersebut menekan interferensi periodik tanpa mengganggu detail teks lainnya. Latihan: Tentukan koordinat pasangan simetris dari puncak derau di offset (-24, +10).</p>
<h4>Batas Cakupan</h4>
<p>Tidak efektif untuk derau acak tersebar luas (seperti Gaussian putih) karena energinya merata di seluruh bidang frekuensi.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan pola aliasing periodik (Bab 2) yang sulit dibersihkan hanya dengan filter spasial Bab 13–14.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan notch hanya pada satu sisi spektrum tanpa pasangan simetrisnya sehingga keluaran IDFT memiliki komponen imajiner besar.</p>
</details>

</details>

<details open><summary><h2>Bab 19: Evaluasi Kualitas Citra (MSE, PSNR, SSIM, dan Analisis Derau)</h2></summary>
<p><strong>Catatan:</strong> Mengukur kesetiaan rekonstruksi dan persepsi kualitas citra secara kuantitatif dan objektif.</p>

<details open><summary><h3>A. Model derau dasar pada citra digital dan estimasi parameter</h3></summary>
<p><strong>Catatan:</strong> Mengenali karakteristik statistik derau Gaussian, salt-and-pepper, dan Poisson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan dan mengidentifikasi jenis derau dominan dari potongan patch datar citra (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Derau aditif Gaussian putih, derau impuls bipolar, derau tembakan Poisson yang bergantung intensitas, serta pengukuran histogram patch rata.</p>
<h4>Definisi & notasi</h4>
<p>Model derau menggambarkan bagaimana gangguan acak memodifikasi intensitas ideal f(x, y) menjadi citra teramati g(x, y), yang menentukan jenis filter pemulihan paling efektif (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Derau aditif: g(x, y) = f(x, y) + n(x, y). Untuk derau Gaussian bermean nol, simpangan baku sigma dapat diestimasi dari sampel simpangan baku patch latar datar.</p>
<h4>Contoh & latihan</h4>
<p>Misalkan satu patch datar 5 piksel memiliki intensitas [100, 102, 98, 101, 99] dengan rata-rata 100,0, Simpangan baku sampelnya adalah sqrt((0 + 4 + 4 + 1 + 1) / 4) = sqrt(2,5) = 1,581, menandakan derau Gaussian sangat ringan (sigma sekitar 1,6). Latihan: Hitung simpangan baku sampel untuk patch datar [120, 124, 116, 122, 118].</p>
<h4>Batas Cakupan</h4>
<p>Estimasi sigma pada patch bertekstur akan bias terlalu tinggi karena variasi tekstur asli ikut terhitung sebagai derau.</p>
<h4>Keterkaitan</h4>
<p>Mendasari pemilihan antara box/Gaussian (Bab 13) dan median/bilateral (Bab 14) secara berbasis bukti.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan seluruh derau kamera adalah Gaussian homogen padahal pada kondisi gelap derau tembakan Poisson juga signifikan.</p>
</details>

<details open><summary><h3>B. Mean Squared Error (MSE) dan Peak Signal-to-Noise Ratio (PSNR)</h3></summary>
<p><strong>Catatan:</strong> Metrik fidelitas berbasis galat piksel klasik untuk evaluasi filter dan kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung MSE dan PSNR dari dua citra berpasangan serta menafsirkan satuan desibelnya (Gonzalez &amp; Woods, 2018; Wang et al., 2004).</p>
<h4>Poin bahasan</h4>
<p>Rata-rata kuadrat selisih piksel, puncak intensitas MAX_I = 255 untuk 8-bit, skala logaritmik dB, dan kasus citra identik.</p>
<h4>Definisi & notasi</h4>
<p>MSE mengukur rata-rata kuadrat selisih antara citra referensi dan citra hasil pemrosesan, sedangkan PSNR menyatakan rasio daya maksimum sinyal terhadap galat MSE dalam skala logaritmik desibel (Wang et al., 2004).</p>
<h4>Rumus & prosedur</h4>
<p>MSE = (1 / (M x N)) x jumlah (I(x, y) - K(x, y))^2. PSNR = 10 x log10(MAX_I^2 / MSE), dengan MAX_I = 255 untuk citra 8-bit.</p>
<h4>Contoh & latihan</h4>
<p>Jika rata-rata kuadrat selisih MSE antara citra referensi 8-bit dan hasil filter adalah 16,0, maka PSNR = 10 x log10(65.025 / 16) = 10 x log10(4.064,06) = 36,09 dB. Latihan: Hitung ulang metrik evaluasi pada contoh di atas apabila galat kuadrat piksel turun menjadi seperempat dari nilai semula.</p>
<h4>Batas Cakupan</h4>
<p>MSE dan PSNR hanya mengukur perbedaan piksel demi piksel sehingga dua citra yang tampak sangat berbeda secara visual (misalnya blur merata vs pergeseran tipis) dapat memiliki skor PSNR hampir sama.</p>
<h4>Keterkaitan</h4>
<p>Menyambung konsep galat kuantisasi (SQNR) pada Bab 3 dan menjadi pembanding terhadap metrik perseptual SSIM di Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung selisih piksel I - K dalam tipe uint8 sehingga selisih negatif melingkar (underflow) dan merusak hasil MSE.</p>
</details>

<details open><summary><h3>C. Structural Similarity Index Measure (SSIM)</h3></summary>
<p><strong>Catatan:</strong> Mengukur kemiripan kualitas citra berdasarkan luminansi, kontras, dan struktur lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan komponen pembentuk SSIM dan keunggulan korelasinya terhadap persepsi mata manusia (Wang et al., 2004; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Tiga faktor luminansi l(x,y), kontras c(x,y), dan struktur s(x,y), jendela Gaussian 11x11, konstanta stabilisasi C1 dan C2.</p>
<h4>Definisi & notasi</h4>
<p>SSIM menilai kualitas citra secara perseptual dengan membandingkan rata-rata lokal (luminansi), simpangan baku lokal (kontras), dan kovarians ternormalisasi (struktur) antara citra referensi dan uji (Wang et al., 2004).</p>
<h4>Rumus & prosedur</h4>
<p>SSIM(x, y) = ((2 mu_x mu_y + C_1)(2 sigma_xy + C_2)) / ((mu_x^2 + mu_y^2 + C_1)(sigma_x^2 + sigma_y^2 + C_2)), dengan rentang umum [-1, 1] dan 1 berarti identik.</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 8-bit dengan C_1 = (0,01 x 255)^2 = 6,5025 dan C_2 = (0,03 x 255)^2 = 58,5225, misalkan mu_x = 100, mu_y = 110, sigma_x = 20, sigma_y = 20, dan sigma_xy = 380, Hasilnya SSIM = ((22,006,5025) x (818,5225)) / ((22,106,5025) x (858,5225)) = 0,9491 (struktur tetap sangat mirip meski kecerahan bergeser 10 level). Latihan: Hitung nilai SSIM bila kedua patch identik (mu_x = mu_y = 100, sigma_x = sigma_y = 20, sigma_xy = 400).</p>
<h4>Batas Cakupan</h4>
<p>SSIM klasik sensitif terhadap pergeseran geometris satu atau dua piksel meskipun tidak menurunkan kualitas visual secara nyata.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keterbatasan MSE/PSNR pada Subbab B dan dipakai mengevaluasi hasil bilateral filter vs Gaussian.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membandingkan nilai SSIM lintas resolusi atau ukuran jendela berbeda seolah skalanya selalu setara.</p>
</details>

<details open><summary><h3>D. Evaluasi tanpa referensi dasar: ketajaman, kontras, dan entropi</h3></summary>
<p><strong>Catatan:</strong> Menilai kualitas citra saat citra acuan sempurna tidak tersedia di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan varians Laplacian, kontras RMS, dan entropi histogram untuk inspeksi kualitas otomatis (Burger &amp; Burge, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Varians Laplacian untuk deteksi fokus/blur, kontras RMS, entropi Shannon histogram, dan batasan terhadap derau.</p>
<h4>Definisi & notasi</h4>
<p>Metrik tanpa referensi (no-reference) menilai ketajaman dan kekayaan informasi langsung dari statistik internal satu citra tanpa memerlukan gambar asli bebas cacat (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Varians Laplacian = Var(Laplacian(f)). Kontras RMS = simpangan baku intensitas grayscale. Entropi H = -jumlah p_i log2(p_i).</p>
<h4>Contoh & latihan</h4>
<p>Pada kamera inspeksi yang mengalami defokus, varians Laplacian turun dari 480 menjadi 42 sehingga sistem otomatis dapat memberi peringatan fokus buram sebelum citra masuk proses QC. Latihan: Hitung ulang metrik evaluasi pada contoh di atas apabila galat kuadrat piksel turun menjadi seperempat dari nilai semula.</p>
<h4>Batas Cakupan</h4>
<p>Derau acak intensitas tinggi dapat meningkatkan varians Laplacian dan entropi sehingga citra berderau bisa salah dinilai sangat tajam.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan operator Laplacian (Bab 15) dan statistik histogram (Bab 7) ke sistem pemantauan kualitas otomatis Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan entropi maksimum sebagai satu-satunya indikator kualitas foto tanpa mengecek keberadaan derau.</p>
</details>

<details open><summary><h3>E. Metodologi pengujian filter yang adil dan reprodusibel</h3></summary>
<p><strong>Catatan:</strong> Menghindari bias seleksi saat membandingkan dua atau lebih algoritma pengolahan citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang protokol benchmark filter citra dengan himpunan uji beragam, metrik gabungan, dan pencatatan waktu komputasi (Szeliski, 2022; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan citra datar/bertekstur/teks, beberapa tingkat derau, kombinasi PSNR+SSIM+waktu, dan inspeksi visual berdampingan.</p>
<h4>Definisi & notasi</h4>
<p>Benchmark reprodusibel menguji setiap algoritma pada himpunan citra representatif yang sama dengan parameter terbekukan, mencatat baik metrik fidelitas (PSNR), persepsi (SSIM), maupun latensi eksekusi (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Kecepatan throughput dihitung sebagai (jumlah piksel / waktu proses dalam detik), dinyatakan dalam megapiksel per detik (MP/s).</p>
<h4>Contoh & latihan</h4>
<p>Jika filter median memproses citra 2 MP dalam 16 ms dan bilateral dalam 64 ms, throughput masing-masing adalah 125 MP/s dan 31,25 MP/s — informasi krusial untuk memilih metode pada lini produksi 30 fps. Latihan: Hitung ulang metrik evaluasi pada contoh di atas apabila galat kuadrat piksel turun menjadi seperempat dari nilai semula.</p>
<h4>Batas Cakupan</h4>
<p>Metrik tunggal jarang cukup untuk seluruh domain; selalu verifikasi dengan inspeksi visual pada artefak tepi dan teks kecil.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan disiplin pengujian menuju tiga studi kasus end-to-end pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel parameter filter hanya pada satu foto favorit lalu mengklaim performa terbaik untuk seluruh koleksi citra.</p>
</details>

</details>

<details open><summary><h2>Bab 20: Studi Kasus Pipeline (Kamera Digital, Citra Medis, QC) &amp; Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh fondasi Buku 23 dalam tiga alur kerja nyata beserta referensi primer terverifikasi.</p>

<details open><summary><h3>A. Studi kasus 1: Pipeline pengolahan dasar kamera digital (ISP awal)</h3></summary>
<p><strong>Catatan:</strong> Menyusun urutan tahap dari data sensor mentah hingga citra siap tampil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merangkai koreksi gamma, ruang warna, reduksi derau, dan penajaman dalam alur kerja kamera digital (Szeliski, 2022; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Koreksi black level &amp; white balance, konversi ke YCbCr, bilateral/Gaussian ringan pada derau, unsharp masking luminansi, dan encoding gamma.</p>
<h4>Definisi & notasi</h4>
<p>Image Signal Processor (ISP) dasar menjalankan rangkaian transformasi berurutan untuk mengubah sinyal sensor linear menjadi citra yang akurat secara warna, bersih dari derau, dan nyaman dilihat mata manusia (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Alur fungsional: I_linear -> Koreksi Gain/WB -> Filter Derau (YCbCr) -> USM kanal Y -> Transformasi Gamma (sRGB) -> Kuantisasi 8-bit.</p>
<h4>Contoh & latihan</h4>
<p>Pada anggaran waktu ISP awal 10 ms per bingkai (1.280 x 720), alokasi praktis misalnya 2 ms koreksi gain/white balance, 4 ms filter derau kanal Y, 2 ms unsharp masking kanal Y, dan 2 ms transformasi gamma sRGB menuju 8-bit. Latihan: Tentukan persentase anggaran waktu yang dihabiskan oleh tahap reduksi derau tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas demosaicing lanjutan berbasis jaringan saraf, HDR multi-frame fusion, maupun pengenalan wajah kamera.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 3 (kuantisasi), Bab 5 (YCbCr), Bab 6 (gamma), Bab 14 (bilateral), Bab 15 (USM), dan Bab 19 (PSNR/SSIM).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pengambangan atau ekualisasi histogram agresif pada foto kamera biasa sehingga gradasi kulit menjadi kasar.</p>
</details>

<details open><summary><h3>B. Studi kasus 2: Peningkatan kontras citra medis (X-ray dan MRI)</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan keterbacaan jaringan halus tanpa menciptakan artefak diagnostik palsu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih transformasi bit-depth tinggi, CLAHE, dan penghalusan penjaga tepi untuk citra medis grayscale (Zuiderveld, 1994; Gonzalez &amp; Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pengolahan pada presisi 12/16-bit DICOM, windowing/leveling, pembatasan clip limit CLAHE, dan larangan penajaman berlebih.</p>
<h4>Definisi & notasi</h4>
<p>Pada pencitraan medis, peningkatan kontras bertujuan membantu dokter melihat perbedaan kepadatan jaringan tipis (seperti retak tulang halus atau nodul) tanpa mengorbankan integritas fisis intensitas asli (Zuiderveld, 1994).</p>
<h4>Rumus & prosedur</h4>
<p>Alur pipeline medis end-to-end: Citra 12/16-bit DICOM -> Windowing linear (rujuk rumus lengkap pada Bab 3.E) -> CLAHE clip limit rendah (rujuk Bab 10.D) -> Evaluasi visual berdampingan terhadap citra asli (Bab 19).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra rontgen dada 12-bit (0 hingga 4.095) dengan W = 1.500 dan L = 1.800 (rentang jendela 1.050 hingga 2.550), piksel jaringan bernilai f = 2.100 dipetakan memakai rumus windowing Bab 3.E menjadi ((2.100 - 1.050) / 1.500) x 255 = 178,5 (dibulatkan 179), lalu ditingkatkan memakai CLAHE clip limit rendah 2,0. Latihan: Hitung keluaran 8-bit untuk piksel f = 1.425 pada jendela W = 1.500 dan L = 1.800.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan pengolahan visualisasi awal; tidak menggantikan standar klinis DICOM maupun diagnosis medis resmi.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kedalaman bit (Bab 3), transformasi titik (Bab 6), dan CLAHE (Bab 10) dengan kehati-hatian evaluasi Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengonversi citra medis 16-bit ke 8-bit sebelum windowing sehingga informasi detail penting di rentang intensitas sempit hilang permanen.</p>
</details>

<details open><summary><h3>C. Studi kasus 3: Inspeksi kualitas industri (QC) berbasis binerisasi dan tepi</h3></summary>
<p><strong>Catatan:</strong> Merancang alur verifikasi cacat dimensi dan tepi komponen di lini produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun pipeline pra-QC mulai dari koreksi iluminasi, penghalusan, Otsu/adaptif, hingga deteksi tepi Canny (Otsu, 1979; Canny, 1986).</p>
<h4>Poin bahasan</h4>
<p>Normalisasi iluminasi, Gaussian/median pra-filter, binerisasi Otsu untuk luasan objek, Canny untuk kontur presisi, dan ambang lulus/gagal.</p>
<h4>Definisi & notasi</h4>
<p>Pipeline QC industri memproses citra komponen secara deterministik dan cepat untuk mendeteksi cacat goresan, kekurangan dimensi, atau tepi patah sebelum keputusan sortir otomatis diambil (Burger &amp; Burge, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Tahap: Evaluasi fokus (Var Laplacian >= T_fokus) -> Filter Median/Gaussian -> Otsu (luas) atau Canny (kontur) -> Pengukuran rasio cacat terhadap toleransi.</p>
<h4>Contoh & latihan</h4>
<p>Pada inspeksi 100 komponen PCB, pemeriksaan awal varians Laplacian (ambang fokus 150) langsung menolak 4 foto buram (varians < 150). Dari 96 foto tajam, Otsu dan Canny menandai 3 komponen memiliki cacat retak tepi sehingga rasio cacat aktual adalah 3 / 96 = 3,13%. Latihan: Hitung rasio cacat jika 5 komponen gagal dari 125 foto tajam yang lolos uji fokus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas klasifikasi jenis cacat kompleks menggunakan model deteksi objek atau deep learning (dibahas pada buku visi komputer lanjutan).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 11 (Otsu), Bab 13–14 (penghalusan), Bab 17 (Canny), dan Bab 19 (metrik fokus dan throughput).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu ambang global kaku tanpa memeriksa kestabilan lampu latar atau fokus lensa kamera di lini produksi.</p>
</details>

<details open><summary><h3>D. Checklist audit pra-produksi dan transisi menuju visi komputer</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kematangan pipeline pengolahan citra dasar sebelum naik ke tahap pengenalan objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaudit enam titik rawan implementasi (tipe data, padding, skala gradien, bit-depth, warna, dan benchmark) (Burger &amp; Burge, 2022; Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Daftar periksa float32 internal, clipping eksplisit, pemilihan padding, pengujian unit impuls, pemetaan ke Buku 24 dan seterusnya.</p>
<h4>Definisi & notasi</h4>
<p>Audit pra-produksi memastikan seluruh operasi pengolahan citra bebas dari bug numerik (overflow/underflow uint8, pembulatan beruntun, kehilangan fase) sebelum keluarannya dijadikan masukan bagi fitur visi komputer (Szeliski, 2022).</p>
<h4>Rumus & prosedur</h4>
<p>Kriteria kesiapan minimum: 0 bug luapan uint8, verifikasi uji impuls untuk kernel linear, dan evaluasi kombinasi PSNR/SSIM/throughput pada minimal himpunan sampel tergelap dan terterang.</p>
<h4>Contoh & latihan</h4>
<p>Untuk target pemrosesan video waktu nyata 30 fps, anggaran maksimum per bingkai adalah 1.000 ms / 30 = 33,33 ms. Jika gabungan koreksi warna (5 ms), filter bilateral (18 ms), dan Canny (8 ms) memakan 31 ms, masih tersedia margin keamanan 2,33 ms sebelum diteruskan ke tim visi komputer (Buku 24). Latihan: Hitung batas anggaran waktu maksimum per bingkai untuk sistem inspeksi 60 fps.</p>
<h4>Batas Cakupan</h4>
<p>Batas akhir Buku 23 berada pada citra dan peta tepi berkualitas tinggi; ekstraksi fitur deskriptor, segmentasi lanjutan, dan pengenalan objek berada di buku berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian Bab 1 hingga Bab 20 dan membuka jembatan ke rumpun visi komputer Buku 24–27.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melompat ke algoritma visi komputer kompleks untuk menutupi prapemrosesan dasar yang sebenarnya masih mengalami aliasing atau saturasi.</p>
</details>

<details open><summary><h3>E. Daftar pustaka utama dan rujukan primer terverifikasi</h3></summary>
<p><strong>Catatan:</strong> Menghimpun buku teks klasik dan makalah fondasi yang dirujuk di sepanjang Buku 23.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menelusuri sumber asli matematis dan algoritmik untuk setiap bab dalam blueprint ini secara langsung (Gonzalez &amp; Woods, 2018; Burger &amp; Burge, 2022).</p>
<h4>Poin bahasan</h4>
<p>Tiga buku teks primer (Gonzalez &amp; Woods, Burger &amp; Burge, Szeliski) dan lima makalah fondasi (Otsu, Canny, Zuiderveld, Tomasi &amp; Manduchi, Wang et al.).</p>
<h4>Definisi & notasi</h4>
<p>Daftar pustaka terverifikasi berikut menjadi acuan tunggal untuk konsistensi notasi, definisi matematis, parameter standar, dan batas cakupan seluruh 20 bab pada Blueprint Buku 23 (Gonzalez &amp; Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>1) Gonzalez, R. C., &amp; Woods, R. E. (2018). Digital Image Processing, 4th Ed. Pearson. ISBN 978-0-13-335672-4. 2) Burger, W., &amp; Burge, M. J. (2022). Digital Image Processing: An Algorithmic Introduction, 3rd Ed. Springer. ISBN 978-3-031-05743-4. 3) Szeliski, R. (2022). Computer Vision: Algorithms and Applications, 2nd Ed. Springer. ISBN 978-3-030-34371-2. 4) Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. IEEE TSMC, 9(1), 62-66. DOI 10.1109/TSMC.1979.4310076. 5) Canny, J. (1986). A Computational Approach to Edge Detection. IEEE TPAMI, PAMI-8(6), 679-698. DOI 10.1109/TPAMI.1986.4767851. 6) Zuiderveld, K. (1994). Contrast Limited Adaptive Histogram Equalization. Graphics Gems IV, Academic Press. DOI 10.1016/B978-0-12-336156-1.50061-6. 7) Tomasi, C., &amp; Manduchi, R. (1998). Bilateral Filtering for Gray and Color Images. ICCV 1998, IEEE. DOI 10.1109/ICCV.1998.710815. 8) Wang, Z., Bovik, A. C., Sheikh, H. R., &amp; Simoncelli, E. P. (2004). Image Quality Assessment: From Error Visibility to Structural Similarity. IEEE TIP, 13(4), 600-612.</p>
<h4>Contoh & latihan</h4>
<p>Daftar pustaka ini menghimpun 8 rujukan primer (3 buku teks dan 5 makalah jurnal/konferensi) yang dirujuk merata di 101 subbab. Sebagai contoh, untuk penurunan matematis penuh histogram specification rujuk Bab 3 Gonzalez &amp; Woods (2018), sedangkan untuk detail implementasi NMS rujuk Canny (1986). Latihan: Kelompokkan ke-8 rujukan utama berdasarkan dua kategori: buku teks komprehensif dan makalah algoritma spesifik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan referensi blog informal atau sumber sekunder tanpa tinjauan sejawat; seluruh tahun terbit, edisi, ISBN, dan DOI mengikuti verifikasi bibliografi resmi.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan jejak sumber (author, year) yang konsisten di seluruh 101 subbab dari Bab 1 hingga Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip rumus klasik pengolahan citra dari potongan kode anonim di internet tanpa memverifikasi normalisasi, konvensi sumbu, atau penanganan tepinya.</p>
</details>

</details>
