<h1>Blueprint Buku 27 — Kompresi Gambar: JPEG, PNG, dan WebP</h1>

<h2>Daftar Bab Buku 27</h2>
<p><strong>Batas Cakupan:</strong> Kompresi gambar diam (JPEG: lossy DCT, Huffman, progresif; PNG: lossless filter &amp; DEFLATE, APNG, HDR; WebP: VP8/VP8L; AVIF dan HEIC/HEIF; metadata EXIF/IPTC/XMP); aplikasi (web, foto, mobile); aplikasi industri (CDN, e-commerce, Core Web Vitals). TIDAK membahas kompresi video antar-bingkai (dibahas pada Buku 25) dan TIDAK membahas video editing/compositing (dibahas pada Buku 26).</p>

<details open><summary><h2>Bab 1: Fondasi Kompresi Gambar dan Teori Informasi</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip dasar reduksi redundansi, entropi Shannon, pembedaan lossless dan lossy, serta metrik distorsi objektif pada citra digital.</p>
<details open><summary><h3>A. Jenis Redundansi dalam Citra Digital</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi redundansi pengodean, spasial, dan psikovisual yang memungkinkan ukuran berkas gambar ditekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan ketiga jenis redundansi citra dan menentukan metode kompresi yang sesuai untuk masing-masing redundansi.</p>
<h4>Poin bahasan</h4>
<p>Redundansi pengodean akibat distribusi simbol tidak seragam; redundansi spasial antar-piksel bertetangga; redundansi psikovisual akibat batas sensitivitas mata manusia (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Redundansi data adalah bagian representasi bit yang dapat dihapus atau disingkat tanpa menghilangkan informasi yang relevan. Rasio kompresi R = S_asli / S_kompresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Redundansi relatif Rd = 1 - 1/R. Penghematan ruang = (1 - S_kompresi / S_asli) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah citra mentah 1.000 x 800 piksel RGB 24-bit berukuran 2.400.000 byte. Setelah kompresi menjadi 300.000 byte, rasio R = 2.400.000 / 300.000 = 8:1 dan redundansi relatif Rd = 1 - 1/8 = 0,875 (87,5%). Latihan: Hitung rasio kompresi R dan redundansi relatif Rd untuk citra 1.600.000 byte yang dipadatkan menjadi 200.000 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas redundansi temporal antar-bingkai video karena dikaji pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi seluruh teknik prediksi PNG, DCT JPEG, dan pengodean modern WebP/AVIF.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kompresi data biner umum dengan pemanfaatan redundansi psikovisual khusus citra.</p>
</details>
<details open><summary><h3>B. Entropi Shannon dan Batas Bawah Kompresi Lossless</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan batas teoretis rata-rata panjang kode bit per simbol berdasarkan peluang kemunculan nilai intensitas piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung entropi orde nol suatu distribusi intensitas piksel dan menafsirkan batas bawah ukuran berkas lossless.</p>
<h4>Poin bahasan</h4>
<p>Distribusi probabilitas histogram piksel; rumus entropi Shannon orde nol; perbandingan panjang kode tetap 8-bit terhadap entropi; makna efisiensi pengodean (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Entropi H adalah rata-rata informasi minimum per simbol dalam satuan bit/simbol. Probabilitas simbol i adalah p_i dengan jumlah seluruh p_i sama dengan 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>H = -sum(p_i x log2(p_i)). Efisiensi kode eta = H / L_rata, dengan L_rata adalah rata-rata panjang bit per simbol hasil pengodean.</p>
<h4>Contoh &amp; latihan</h4>
<p>Citra 4 tingkat keabuan memiliki peluang p = (0,50; 0,25; 0,125; 0,125). Entropi H = -(0,50(-1) + 0,25(-2) + 0,125(-3) + 0,125(-3)) = 0,50 + 0,50 + 0,375 + 0,375 = 1,75 bit/piksel. Dibanding kode tetap 2 bit/piksel, efisiensi tanpa entropi hanya 1,75 / 2 = 87,5%. Latihan: Hitung entropi H untuk citra dengan probabilitas simbol p = (0,40; 0,30; 0,20; 0,10).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas entropi bersyarat orde tinggi atau proses Markov non-stasioner mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi pengodean Huffman pada Bab 6 dan DEFLATE pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompresi lossless dapat selalu mengecilkan berkas acak berentropi maksimum mendekati nol.</p>
</details>
<details open><summary><h3>C. Perbandingan Kompresi Lossless dan Lossy</h3></summary>
<p><strong>Catatan:</strong> Membandingkan sifat rekonstruksi bit-akurat terhadap pendekatan aproksimasi perseptual pada berbagai skenario penggunaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memutuskan penggunaan skema lossless atau lossy secara tepat berdasarkan jenis konten citra dan toleransi distorsi.</p>
<h4>Poin bahasan</h4>
<p>Jaminan rekonstruksi identik bit pada lossless; kehilangan informasi permanen terkontrol pada lossy; pengaruh pada teks, diagram, foto alamiah, dan citra medis; risiko generation loss (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lossless berarti citra hasil dekompresi I_hat memenuhi I_hat(x,y) = I(x,y) untuk semua piksel. Lossy mengizinkan selisih galat e(x,y) = I(x,y) - I_hat(x,y) tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat absolut maksimum = maks |I(x,y) - I_hat(x,y)|. Untuk lossless, galat absolut maksimum wajib bernilai 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tangkapan layar antarmuka 1.280 x 720 berformat PNG lossless berukuran 95 KB dengan galat 0. Jika dikonversi ke JPEG kualitas 50 berukuran 68 KB, muncul artefak kabur di sekitar huruf tajam sehingga tidak ideal untuk dokumentasi UI. Sebaliknya pada foto pemandangan, JPEG 80 turun dari 2,6 MB ke 210 KB tanpa gangguan visual berarti. Latihan: Klasifikasikan 5 aset berikut ke lossless atau lossy: X-ray diagnostik, logo merek, foto berita, ikon SVG raster, dan banner promo fotografi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas standar kompresi medis DICOM secara khusus.</p>
<h4>Keterkaitan</h4>
<p>Memandu pemilihan jalur format PNG (Bab 7–10) dibanding JPEG/WebP/AVIF (Bab 3–6, 12–14).</p>
<h4>Kesalahan umum</h4>
<p>Mengonversi berkas JPEG lossy yang sudah terkompresi menjadi PNG dengan harapan memulihkan detail yang hilang.</p>
</details>
<details open><summary><h3>D. Ukuran Berkas Mentah, Laju Bit, dan Bit per Piksel</h3></summary>
<p><strong>Catatan:</strong> Menghitung ukuran citra tak terkompresi dan menstandarkan perbandingan ukuran antarformat melalui metrik bit per piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung ukuran bitmap mentah untuk berbagai kedalaman bit dan mengonversi ukuran berkas terkompresi ke bpp.</p>
<h4>Poin bahasan</h4>
<p>Resolusi spasial lebar x tinggi; kedalaman bit kanal warna (8-bit, 10-bit, 16-bit); kanal alfa; konversi KB/MB biner vs desimal; normalisasi laju bit dengan bpp (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>bpp (bits per pixel) adalah rata-rata jumlah bit terkompresi yang dipakai untuk mewakili satu piksel citra.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S_mentah (byte) = lebar x tinggi x jumlah_kanal x (bit_per_kanal / 8). bpp = (S_berkas_byte x 8) / (lebar x tinggi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Citra 1.920 x 1.080 RGBA 8-bit memiliki ukuran mentah 1.920 x 1.080 x 4 = 8.294.400 byte (sekitar 7,91 MiB). Jika dikompresi menjadi berkas 207.360 byte, maka bpp = (207.360 x 8) / 2.073.600 = 0,80 bpp. Latihan: Hitung ukuran mentah RGB 10-bit (dipaketkan tanpa padding) dan nilai bpp untuk citra 1.000 x 600 jika berkas terkompresi berukuran 90.000 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas overhead header sistem berkas disk atau alokasi blok penyimpanan SSD.</p>
<h4>Keterkaitan</h4>
<p>Menjadi satuan baku sumbu horizontal kurva Rate-Distortion pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung bpp tanpa mengalikan ukuran byte dengan 8 terlebih dahulu.</p>
</details>
<details open><summary><h3>E. Metrik Distorsi Dasar: MAE, MSE, dan PSNR</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan pengukuran selisih piksel kuantitatif antara citra asli dan citra hasil rekonstruksi kompresi lossy.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung MAE, MSE, dan PSNR secara akurat serta menjelaskan keterbatasan metrik berbasis selisih piksel.</p>
<h4>Poin bahasan</h4>
<p>Mean Absolute Error (MAE); Mean Squared Error (MSE); Peak Signal-to-Noise Ratio (PSNR) skala logaritmik desibel; kasus batas MSE nol; pengantar keterbatasan korelasi perseptual (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>MAX adalah nilai intensitas maksimum piksel (255 untuk citra 8-bit). MSE mengukur rata-rata kuadrat galat piksel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>MAE = (1/N) x sum|I - I_hat|. MSE = (1/N) x sum((I - I_hat)^2). PSNR = 10 x log10(MAX^2 / MSE) dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah blok kecil 4 piksel memiliki nilai asli (100, 120, 140, 160) dan rekonstruksi (98, 123, 139, 156). Galat masing-masing (2, -3, 1, 4). Maka MAE = (2 + 3 + 1 + 4) / 4 = 2,50; MSE = (4 + 9 + 1 + 16) / 4 = 7,50; PSNR = 10 x log10(65.025 / 7,50) = 10 x log10(8.670) = 39,38 dB. Latihan: Hitung MAE, MSE, dan PSNR untuk vektor piksel asli (80, 90, 100, 110) dan hasil kompresi (82, 88, 103, 109).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metrik berbasis deep learning seperti LPIPS.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi oleh analisis kurva Rate-Distortion SSIM pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa perbedaan PSNR 0,2 dB selalu tampak jelas di mata manusia tanpa verifikasi visual.</p>
</details>
<details open><summary><h3>F. Prinsip Kerja Codec Encoder dan Decoder</h3></summary>
<p><strong>Catatan:</strong> Menyajikan arsitektur umum pipeline pemampatan dari data piksel masuk hingga aliran bit tersimpan dan direkonstruksi kembali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memetakan tahapan transformasi, kuantisasi, pengodean entropi, serta pembungkusan kontainer pada sebuah codec gambar.</p>
<h4>Poin bahasan</h4>
<p>Pipeline encoder (praproses, transformasi/prediksi, kuantisasi opsional, entropy coding, container muxing); pipeline decoder terbalik; simetri vs asimetri waktu komputasi encoder-decoder (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Codec adalah pasangan algoritma encoder (pengode) dan decoder (pengurai). Asimetri codec adalah rasio waktu encode terhadap waktu decode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor asimetri A = t_encode / t_decode. Total latensi end-to-end = t_encode + t_kirim + t_decode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pengujian satu foto 4 MP, encoder AVIF membutuhkan 600 ms dan decoder membutuhkan 20 ms sehingga faktor asimetri A = 600 / 20 = 30:1. Karena satu foto di-encode sekali di server lalu di-decode ribuan kali di browser pengguna, asimetri tinggi tetap menguntungkan. Latihan: Hitung faktor asimetri A jika waktu encode WebP adalah 150 ms dan waktu decode 12 ms, serta total latensi jika waktu kirim jaringan 85 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan pipeline perangkat keras ASIC encoder khusus.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta besar sebelum mendalami JPEG (Bab 3–6), PNG (Bab 7–10), WebP (Bab 12–13), dan AVIF/HEIC (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan langkah kuantisasi pada pipeline lossy dapat dibalikkan secara eksak oleh decoder.</p>
</details>
</details>

<details open><summary><h2>Bab 2: Model Warna, Persepsi Visual, dan Subsampling Kroma</h2></summary>
<p><strong>Catatan:</strong> Membahas karakteristik sistem penglihatan manusia (HVS), konversi RGB ke YCbCr, serta teknik pengurangan resolusi warna tanpa merusak ketajaman luminansi.</p>
<details open><summary><h3>A. Sensitivitas Sistem Visual Manusia (HVS)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana sel batang dan kerucut mata merespons terang-gelap (luminansi) lebih peka dibanding warna (krominansi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghubungkan fungsi sensitivitas kontras mata manusia dengan strategi kuantisasi frekuensi tinggi dan pemisahan warna.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan ketajaman spasial luminansi dan krominansi; kurva Contrast Sensitivity Function (CSF); efek masking pada area bertekstur padat dibanding area rata (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>HVS (Human Visual System) adalah model psikofisika penglihatan manusia. CSF menggambarkan ambang kontras minimum yang terdeteksi terhadap frekuensi spasial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi spasial f (siklus/derajat) = (pi x d x f_piksel) / 180 dengan d jarak pandang dalam satuan piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jarak pandang 50 cm di monitor 96 dpi (sekitar 37,8 piksel/cm), 1 derajat sudut pandang mencakup sekitar 0,873 cm atau 33 piksel. Pola kotak-kotak 2 piksel memiliki frekuensi 16,5 siklus/derajat, area di mana mata mulai kurang sensitif terhadap perubahan warna halus. Latihan: Hitung jumlah piksel per 1 derajat sudut pandang pada jarak 40 cm di layar 120 dpi (47,2 piksel/cm).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas anatomi retina biologi atau kelainan penglihatan warna klinis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis subsampling kroma Bab 2.C dan tabel kuantisasi luminansi-kroma JPEG Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan resolusi luminansi sama agresifnya dengan krominansi sehingga ketajaman tepi objek hancur.</p>
</details>
<details open><summary><h3>B. Transformasi Ruang Warna RGB ke YCbCr</h3></summary>
<p><strong>Catatan:</strong> Memisahkan kanal kecerahan (Y) dari komponen perbedaan warna biru (Cb) dan merah (Cr) untuk memaksimalkan efisiensi kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung nilai Y, Cb, dan Cr dari piksel RGB 8-bit menggunakan standar ITU-R BT.601 dan memverifikasi transformasi baliknya.</p>
<h4>Poin bahasan</h4>
<p>Korelasi tinggi antarkanal R, G, dan B; persamaan konversi forward YCbCr BT.601 full-range JPEG (JFIF); inverse YCbCr ke RGB dan clipping rentang 0–255 (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Y adalah luminansi (rentang 0–255), Cb adalah krominansi biru dengan offset +128, dan Cr adalah krominansi merah dengan offset +128.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Y = 0,299R + 0,587G + 0,114B; Cb = 128 - 0,168736R - 0,331264G + 0,5B; Cr = 128 + 0,5R - 0,418688G - 0,081312B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk piksel RGB (200, 100, 50): Y = 0,299(200) + 0,587(100) + 0,114(50) = 59,8 + 58,7 + 5,7 = 124,2; Cb = 128 - 33,747 - 33,126 + 25,0 = 86,1; Cr = 128 + 100,0 - 41,869 - 4,066 = 182,1. Setelah pembulatan diperoleh YCbCr (124, 86, 182). Latihan: Konversikan piksel RGB (50, 150, 200) menjadi nilai Y, Cb, dan Cr menggunakan persamaan BT.601 full-range.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi gamut warna profesional CIELAB atau ACES untuk industri film.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung sebelum blok subsampling kroma pada Bab 2.C dan DCT JPEG pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan offset 128 pada Cb dan Cr sehingga nilai negatif terpotong menjadi nol.</p>
</details>
<details open><summary><h3>C. Subsampling Kroma: 4:4:4, 4:2:2, dan 4:2:0</h3></summary>
<p><strong>Catatan:</strong> Mengurangi laju sampel komponen warna secara terukur dengan memanfaatkan kepekaan rendah mata terhadap resolusi krominansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung penghematan jumlah sampel piksel mentah akibat skema subsampling 4:2:2 dan 4:2:0 dibanding 4:4:4.</p>
<h4>Poin bahasan</h4>
<p>Notasi J:a:b; pemetaan blok 4 x 2 piksel; dampak visual 4:2:0 pada foto alamiah vs teks merah di atas latar biru; kapan wajib memakai 4:4:4 (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Subsampling 4:2:0 mempertahankan seluruh sampel Y namun mengambil satu sampel Cb dan satu Cr untuk setiap blok 2 x 2 piksel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total sampel rata-rata per piksel: 4:4:4 = 3,0 sampel; 4:2:2 = 2,0 sampel; 4:2:0 = 1,5 sampel. Rasio data mentah 4:2:0 vs 4:4:4 = 1,5 / 3,0 = 50%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra 1.920 x 1.080 (2.073.600 piksel), format 4:4:4 memakai 2.073.600 x 3 = 6.220.800 byte. Dengan 4:2:0, kanal Y tetap 2.073.600 byte sedangkan Cb dan Cr masing-masing 518.400 byte, total menjadi 3.110.400 byte (hemat tepat 50,0%). Latihan: Hitung ukuran total kanal Y, Cb, dan Cr dalam byte untuk citra 1.280 x 720 pada skema 4:2:2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penataan letak kroma (chroma siting) interlace televisi analog.</p>
<h4>Keterkaitan</h4>
<p>Menentukan ukuran blok Minimum Coded Unit (MCU) pada encoder JPEG Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan subsampling 4:2:0 untuk gambar infografis atau diagram berteks merah-biru sehingga tepi huruf tampak berdarah.</p>
</details>
<details open><summary><h3>D. Gamma Encoding dan Linearisasi Intensitas</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan distribusi nilai piksel 8-bit dalam ruang non-linear sRGB memaksimalkan ketajaman persepsi pada area gelap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung transformasi gamma encoding dan decoding serta menjelaskan pentingnya linearisasi sebelum proses resampling.</p>
<h4>Poin bahasan</h4>
<p>Hukum Weber-Fechner pada persepsi terang; kurva gamma kira-kira 2,2 pada sRGB; artefak penggelapan tepi saat resize di ruang non-linear; hubungan dengan bit depth 8-bit (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Gamma encoding memetakan intensitas cahaya linear L (0–1) menjadi nilai kode terkompresi V = L^(1/gamma).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aproksimasi decoding: L = V^gamma (gamma sekitar 2,2). Aproksimasi encoding: V = L^(1/2,2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cahaya fisik setengah terang L = 0,50 jika di-encode dengan gamma 2,2 menghasilkan V = 0,50^(1/2,2) = 0,7297 (sekitar level 186 dari 255). Apabila dua piksel hitam (0) dan putih (255) dirata-ratakan langsung di ruang gamma, hasilnya 127,5 yang setara cahaya linear (0,5)^2,2 = 0,218—jauh lebih gelap dari rata-rata fisik 0,50 (level 186). Latihan: Hitung nilai kode V dalam skala 0–255 untuk intensitas linear L = 0,25 dengan gamma 2,2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva transfer PQ/HLG HDR secara matematis mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat manajemen warna ICC dan metadata cICP/gAMA pada PNG Bab 10 dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan rata-rata atau downsampling piksel langsung pada nilai sRGB ter-encode tanpa linearisasi terlebih dahulu.</p>
</details>
<details open><summary><h3>E. Color Banding dan Teknik Dithering</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kemunculan garis bertingkat pada gradasi halus saat kedalaman warna berkurang dan cara menyamarkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menjelaskan penyebab posterization/banding dan membandingkan efek ordered dithering dibanding error diffusion Floyd-Steinberg.</p>
<h4>Poin bahasan</h4>
<p>Banding akibat kuantisasi kasar gradasi langit atau bayangan; perbedaan kuantisasi seragam dan adaptif; konsep ordered dithering (matriks Bayer); error diffusion Floyd-Steinberg (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Color banding adalah batas diskrit terlihat jelas pada gradasi mulus ketika jumlah level warna tidak cukup. Dithering menyebarkan galat kuantisasi sebagai pola derau frekuensi tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribusi galat Floyd-Steinberg ke piksel tetangga: kanan 7/16, kiri-bawah 3/16, bawah 5/16, kanan-bawah 1/16 (jumlah = 16/16).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada piksel bernilai 130 yang dikuantisasi ke kelipatan 32 menjadi 128, galat e = +2 disebarkan sebagai: kanan +0,875 (7/16 x 2), kiri-bawah +0,375 (3/16 x 2), bawah +0,625 (5/16 x 2), dan kanan-bawah +0,125 (1/16 x 2). Total distribusi = 2,00 sehingga kecerahan rata-rata lokal terjaga. Latihan: Hitung distribusi galat Floyd-Steinberg jika nilai piksel 140 dikuantisasi ke 128 (e = +12).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas halftoning cetak offset CMYK komersial.</p>
<h4>Keterkaitan</h4>
<p>Berperan penting pada kuantisasi palet PNG-8 di Bab 9 dan optimasi WebP lossless.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan dithering terlalu agresif pada area datar sehingga meningkatkan entropi dan memperbesar ukuran berkas PNG/WebP.</p>
</details>
</details>

<details open><summary><h2>Bab 3: JPEG: Fondasi dan Transformasi Kosinus Diskrit (DCT)</h2></summary>
<p><strong>Catatan:</strong> Membahas tahapan awal standar JPEG klasik (ISO/IEC 10918-1) mulai dari pemecahan blok 8 x 8 hingga transformasi domain frekuensi DCT.</p>
<details open><summary><h3>A. Sejarah dan Arsitektur Standar ISO/IEC 10918-1</h3></summary>
<p><strong>Catatan:</strong> Menguraikan latar belakang lahirnya standar JPEG serta mode operasi utamanya dalam ekosistem citra digital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan mode Baseline Sequential, Extended Progressive, Lossless, dan Hierarchical dalam standar JPEG.</p>
<h4>Poin bahasan</h4>
<p>Kolaborasi ISO/IEC dan ITU-T (T.81); adopsi luas mode Baseline 8-bit; kegunaan mode progresif untuk web; pembatasan format JFIF/Exif sebagai wadah berkas (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>JPEG (Joint Photographic Experts Group) mendefinisikan algoritma kompresi aliran bit, bukan tata letak berkas tingkat tinggi; JFIF atau Exif menambahkan penanda header praktis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah blok 8 x 8 = ceil(lebar / 8) x ceil(tinggi / 8). Setiap blok memuat 64 sampel komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk citra 1.000 x 750 piksel, lebar membutuhkan ceil(1.000 / 8) = 125 blok dan tinggi membutuhkan ceil(750 / 8) = 94 blok (padding 2 baris bawah). Total blok kanal Y = 125 x 94 = 11.750 blok atau 752.000 sampel. Latihan: Hitung jumlah blok 8 x 8 kanal Y dan jumlah baris/kolom padding untuk citra 645 x 483 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar turunan JPEG 2000 berbasis wavelet secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar bagi tahapan DCT (Bab 3), kuantisasi (Bab 4), entropi (Bab 5), dan progresif (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh berkas berekstensi .jpg mendukung transparansi alfa.</p>
</details>
<details open><summary><h3>B. Partisi Blok 8 x 8 dan Level Shifting</h3></summary>
<p><strong>Catatan:</strong> Mempersiapkan sampel piksel tak bertanda menjadi nilai simetris di sekitar nol sebelum memasuki transformasi frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu melakukan level shifting dan penanganan padding tepi blok pada gambar berdimensi bukan kelipatan 8.</p>
<h4>Poin bahasan</h4>
<p>Pemecahan citra menjadi blok 8 x 8 atau MCU 16 x 16 untuk 4:2:0; pengurangan nilai 128 pada sampel 8-bit; alasan replikasi piksel tepi lebih baik daripada zero-padding (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Level shifting mengubah rentang intensitas [0, 255] menjadi rentang simetris [-128, 127]. Padding tepi memperluas dimensi menjadi kelipatan ukuran MCU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>f'(x,y) = f(x,y) - 128 untuk sampel 8-bit. Untuk dimensi MCU 16 x 16, lebar_pad = ceil(W/16) x 16.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra 1.005 x 700 dengan subsampling 4:2:0 (MCU 16 x 16), lebar dipad menjadi ceil(1.005/16) x 16 = 63 x 16 = 1.008 (+3 piksel) dan tinggi menjadi ceil(700/16) x 16 = 44 x 16 = 704 (+4 piksel). Nilai piksel sudut 210 setelah level shifting berubah menjadi 210 - 128 = +82. Latihan: Tentukan dimensi ter-pad MCU 16 x 16 untuk citra 802 x 610 dan nilai level-shifted untuk sampel 45, 128, dan 255.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembagian superblock CTU pada standar video HEVC/AV1.</p>
<h4>Keterkaitan</h4>
<p>Output blok level-shifted diteruskan langsung ke persamaan 2D-DCT pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan zero-padding hitam di tepi citra yang memicu koefisien frekuensi tinggi palsu dan artefak ringing.</p>
</details>
<details open><summary><h3>C. Persamaan 2D-DCT dan Dekomposisi Basis Kosinus</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana transformasi kosinus diskrit memadatkan energi piksel spasial ke sejumlah kecil koefisien frekuensi rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung koefisien DC dan memahami sifat separabilitas 2D-DCT menjadi dua kali 1D-DCT.</p>
<h4>Poin bahasan</h4>
<p>Fungsi basis kosinus 64 pola; koefisien DC sebagai rata-rata energi blok; 63 koefisien AC; sifat separabilitas untuk mempercepat komputasi dari O(N^4) ke O(N^3) (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>2D-DCT (Two-Dimensional Discrete Cosine Transform) mengubah matriks spasial 8 x 8 menjadi matriks frekuensi F(u,v) berukuran sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koefisien DC: F(0,0) = (1/8) x sum_x sum_y f'(x,y). Total perkalian 2D langsung = 64 x 64 = 4.096; separabel 1D baris+kolom = 2 x 8 x 64 = 1.024.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan blok 8 x 8 seragam seluruhnya bernilai piksel 160. Setelah level shift, setiap elemen bernilai 160 - 128 = +32. Koefisien DC F(0,0) = (1/8) x (64 x 32) = 256, sedangkan seluruh 63 koefisien AC bernilai 0. Energi citra terpadatkan 100% hanya pada 1 koefisien. Latihan: Hitung F(0,0) dan seluruh AC untuk blok 8 x 8 seragam bernilai piksel awal 112.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas turunan algoritma Fast DCT AAN (Arai-Agui-Nakajima) level assembly.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan bagi matriks kuantisasi pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira koefisien DCT sendiri sudah menghilangkan informasi gambar; padahal DCT pada presisi eksak bersifat dapat dibalik.</p>
</details>
<details open><summary><h3>D. Inverse DCT (IDCT) dan Galat Pembulatan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan proses rekonstruksi domain spasial di sisi decoder serta potensi perbedaan tipis antar implementasi IDCT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kompleksitas rekonstruksi IDCT dan menjelaskan sumber perbedaan kecil antar decoder integer vs floating-point.</p>
<h4>Poin bahasan</h4>
<p>Persamaan 2D-IDCT; penambahan kembali offset +128 dan clamping [0, 255]; perbedaan implementasi fixed-point cepat dibanding float IEEE-754 (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>IDCT mengubah koefisien frekuensi terkuantisasi kembali menjadi perkiraan nilai spasial blok 8 x 8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>f_hat(x,y) = clip(round(IDCT(F_hat(u,v)) + 128), 0, 255).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila hasil IDCT di suatu piksel bernilai +131,4, penambahan offset +128 menghasilkan 259,4 yang kemudian dipotong (clamp) ke batas maksimum 255. Jika di piksel lain bernilai -130,2, hasilnya -2,2 yang dipotong ke 0. Latihan: Tentukan nilai piksel akhir setelah penambahan offset +128 dan clamping untuk keluaran IDCT sebesar -135,8; 0,4; dan +129,2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sertifikasi kesesuaian presisi IEEE-1180 untuk perangkat keras decoder.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi transformasi forward DCT di Bab 3.C untuk membentuk pasangan kompresi-dekompresi utuh.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan operasi modulo 256 alih-alih clamping sehingga area sangat terang berubah menjadi piksel hitam.</p>
</details>
<details open><summary><h3>E. Konsentrasi Energi dan Distribusi Frekuensi AC/DC</h3></summary>
<p><strong>Catatan:</strong> Menganalisis mengapa sebagian besar koefisien frekuensi tinggi pada foto alamiah mendekati nol sehingga mudah dikuantisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung persentase energi blok yang tersimpan pada koefisien frekuensi rendah menggunakan teorema Parseval.</p>
<h4>Poin bahasan</h4>
<p>Teorema kekekalan energi Parseval antara domain spasial dan DCT; konsentrasi energi di sudut kiri atas matriks 8 x 8; perbedaan spektrum foto mulus vs tekstur tajam (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Energi total blok E = sum(f'(x,y)^2) = sum(F(u,v)^2) pada DCT ortonormal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fraksi energi k koefisien terbesar = sum_(i=1..k) F_i^2 / sum_(semua) F^2 x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu blok DCT memiliki total energi sum(F^2) = 10.000. Nilai DC adalah F(0,0) = 90 (energi 8.100) dan 3 koefisien AC rendah bernilai (25, 20, 15) dengan energi (625 + 400 + 225 = 1.250). Hanya dengan 4 dari 64 koefisien (6,25%), energi yang terwakili sudah (8.100 + 1.250) / 10.000 = 93,5%. Latihan: Hitung persentase energi yang diwakili oleh 3 koefisien terbesar (80, 30, 20) jika energi total seluruh blok adalah 8.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dekomposisi paket wavelet diskrit.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan efektivitas pemindaian zig-zag Bab 5.B dan Run-Length Encoding Bab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Membuang seluruh koefisien AC secara seragam tanpa mempertimbangkan apakah blok berisi tepi kontras tinggi.</p>
</details>
</details>

<details open><summary><h2>Bab 4: JPEG: Kuantisasi, Faktor Kualitas, dan Artefak Visual</h2></summary>
<p><strong>Catatan:</strong> Menguraikan inti mekanisme lossy pada JPEG melalui pembagian matriks kuantisasi, penskalaan faktor kualitas, dan analisis artefak khas.</p>
<details open><summary><h3>A. Matriks Kuantisasi Luminansi dan Krominansi</h3></summary>
<p><strong>Catatan:</strong> Membedakan desain tabel kuantisasi kanal terang (Y) yang lebih halus dari kanal warna (Cb/Cr) yang lebih kasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu melakukan kuantisasi dan dekuantisasi koefisien DCT menggunakan matriks standar JPEG serta menghitung galat per koefisien.</p>
<h4>Poin bahasan</h4>
<p>Tabel kuantisasi standar Annex K JPEG; bobot kecil di kiri atas untuk mempertahankan frekuensi rendah; bobot besar di kanan bawah untuk memangkas frekuensi tinggi; alasan tabel kroma lebih agresif (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuantisasi adalah pembagian setiap koefisien F(u,v) oleh langkah kuantisasi Q(u,v) diikuti pembulatan ke bilangan bulat terdekat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>F_Q(u,v) = round(F(u,v) / Q(u,v)). Dekuantisasi: F_hat(u,v) = F_Q(u,v) x Q(u,v). Galat koefisien = F - F_hat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk koefisien F(0,0) = 185 dengan Q(0,0) = 16, nilai terkuantisasi F_Q = round(185 / 16) = round(11,56) = 12, dan dekuantisasi F_hat = 12 x 16 = 192 (galat -7). Untuk koefisien frekuensi tinggi F(7,7) = 22 dengan Q(7,7) = 99, F_Q = round(22 / 99) = 0 sehingga koefisien tersebut lenyap menjadi nol. Latihan: Kuantisasi dan dekuantisasi nilai koefisien F = (140, 35, 18) berturut-turut dengan Q = (16, 14, 56), lalu hitung galat masing-masing.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan tabel kuantisasi trellis adaptif tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti tahapan DCT Bab 3 dan menentukan kerapatan nol sebelum pengodean zig-zag Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pembulatan ke bawah (floor) alih-alih pembulatan terdekat sehingga menyebabkan bias kecerahan sistematis.</p>
</details>
<details open><summary><h3>B. Skala Faktor Kualitas JPEG (Q = 1 hingga 100)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana parameter kualitas tunggal diskalakan menjadi faktor pengali matriks kuantisasi pada pustaka seperti libjpeg.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung tabel kuantisasi ter-skala dari nilai Q tertentu menggunakan rumus standar libjpeg.</p>
<h4>Poin bahasan</h4>
<p>Konvensi non-linear faktor kualitas Q pada rentang 1–100; sifat non-standar makna Q antar perangkat lunak; ambang diminishing returns di atas Q = 92 (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor skala S menghubungkan parameter kualitas Q pilihan pengguna ke matriks kuantisasi dasar Q_base.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika Q kurang dari 50 maka S = 5.000 / Q; jika Q &amp;ge; 50 maka S = 200 - 2Q. Q_baru(u,v) = clip(floor((S x Q_base + 50) / 100), 1, 255).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kualitas Q = 75, S = 200 - 2(75) = 50. Elemen dasar Q_base(0,0) = 16 menjadi floor((50 x 16 + 50) / 100) = 8. Pada kualitas rendah Q = 25, S = 5.000 / 25 = 200 sehingga Q_baru(0,0) = floor((200 x 16 + 50) / 100) = 32 (empat kali lebih kasar dari Q = 75). Latihan: Hitung faktor skala S dan nilai Q_baru untuk Q_base = 24 pada Q = 40 dan Q = 85.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemetaan skala kualitas khusus Photoshop Save-for-Web 0–12.</p>
<h4>Keterkaitan</h4>
<p>Menentukan titik operasi kurva Rate-Distortion pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Q = 100 untuk seluruh gambar web sehingga ukuran berkas membengkak besar tanpa manfaat visual nyata.</p>
</details>
<details open><summary><h3>C. Artefak Blocking dan Diskontinuitas Tepi Blok</h3></summary>
<p><strong>Catatan:</strong> Menganalisis penyebab munculnya batas kotak-kotak 8 x 8 akibat kuantisasi independen antarblok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mendiagnosis tingkat keparahan blocking pada area gradasi halus dan mengusulkan mitigasi pada sisi encoder maupun decoder.</p>
<h4>Poin bahasan</h4>
<p>Pemutusan korelasi di perbatasan blok 8 x 8; lonjakan nilai DC antarblok bertetangga; filter deblocking pasca-proses; pencegahan dengan menaikkan kualitas atau beralih ke WebP/AVIF (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Blocking artifact adalah pola kisi 8 x 8 piksel terlihat nyata akibat perbedaan kuantisasi DC dan AC rendah antarblok yang saling bersebelahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih tepi blok D_tepi = |f_hat(7,y) - f_hat_kanan(0,y)|. Indeks rasio blocking = rata-rata D_tepi / rata-rata D_dalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada langit biru dengan gradasi mulus, selisih rata-rata antar-piksel di dalam blok adalah 1,2, sedangkan selisih di batas blok 8 x 8 melonjak menjadi 6,6 akibat kuantisasi DC kasar. Rasio blocking = 6,6 / 1,2 = 5,5 (sangat terlihat mata). Setelah deblocking filter ringan, selisih tepi turun ke 1,8 sehingga rasio menjadi 1,5. Latihan: Hitung rasio blocking jika rata-rata selisih tepi blok 4,8 dan rata-rata selisih dalam blok 1,6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur jaringan saraf artifact removal pasca-dekode.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keunggulan filter in-loop deblocking pada WebP (Bab 12) dan AVIF (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan penajaman (sharpening) pada gambar JPEG berkualitas rendah yang justru memperjelas garis kotak-kotak blocking.</p>
</details>
<details open><summary><h3>D. Artefak Ringing, Halo, dan Mosquito Noise</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan efek gelombang palsu di sekitar tepi tajam akibat pemotongan koefisien frekuensi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan artefak ringing dari blocking serta memilih strategi format yang tepat untuk grafis bertepi tajam.</p>
<h4>Poin bahasan</h4>
<p>Fenomena Gibbs akibat pemotongan spektrum DCT; kemunculan halo di sekitar teks hitam pada latar putih; ketajaman berkurang pada tepi kontras tinggi (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ringing (efek Gibbs) adalah osilasi gelombang intensitas di sekitar transisi tajam setelah koefisien frekuensi tinggi dikuantisasi menjadi nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lebar zona gangguan visual umumnya mencakup 2–4 piksel di kiri dan kanan tepi transisi tajam pada blok 8 x 8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah ikon teks hitam (0) di atas latar putih (255) memiliki lonjakan gradien 255 pada 1 piksel. Saat dikompresi ke JPEG Q = 60, piksel tepat di samping huruf berfluktuasi menjadi (242, 255, 249, 255) dengan simpangan maksimum 13 level yang terlihat sebagai kabut abu-abu halus. Latihan: Jelaskan mengapa mengalihkan gambar logo bertulisan tajam dari JPEG Q = 60 ke PNG-8 atau WebP lossless menghilangkan galat tepi tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mosquito noise temporal pada bingkai bergerak video.</p>
<h4>Keterkaitan</h4>
<p>Mendukung rekomendasi format katalog e-commerce berlatar putih pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan tangkapan layar kode program atau dokumen teks pindaian hitam-putih ke format JPEG kualitas sedang.</p>
</details>
<details open><summary><h3>E. Generation Loss pada Penyimpanan Ulang Lossy</h3></summary>
<p><strong>Catatan:</strong> Mengukur degradasi kumulatif ketika berkas JPEG dibuka, disunting ringan, dan disimpan ulang berkali-kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memodelkan penurunan kualitas generasi dan menerapkan alur kerja edit non-destruktif.</p>
<h4>Poin bahasan</h4>
<p>Pergeseran posisi blok saat pemotongan (crop) bukan kelipatan 8; penurunan PSNR tiap siklus encode-decode; konsep penyimpanan master lossless; rotasi lossless berbasis koefisien DCT (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Generation loss adalah akumulasi kehilangan informasi akibat siklus decode dan re-encode lossy berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aproksimasi penurunan PSNR setelah k generasi identik (dengan crop acak): PSNR_k sekitar PSNR_1 - c x log2(k) dB untuk faktor empiris c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto master JPEG Q = 85 memiliki PSNR 40,2 dB. Setelah 5 kali dibuka, digeser 3 piksel, dan disimpan ulang dengan Q = 85, ukuran berkas naik sedikit namun PSNR turun menjadi 35,8 dB (hilang 4,4 dB). Menggunakan format lossless selama pengeditan menjaga PSNR tetap konstan sampai ekspor akhir. Latihan: Hitung selisih MSE bila PSNR turun dari 40,0 dB ke 34,0 dB (petunjuk: setiap penurunan 3 dB hampir menggandakan MSE).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur undo/history internal perangkat lunak desain grafis.</p>
<h4>Keterkaitan</h4>
<p>Mendasari kebijakan arsip jangka panjang vs distribusi pada Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Membagikan foto berulang kali melalui aplikasi pesan yang mengompresi ulang berkas JPEG pada setiap penerusan.</p>
</details>
</details>

<details open><summary><h2>Bab 5: JPEG: Zig-Zag, Run-Length, dan Pengodean Entropi Huffman</h2></summary>
<p><strong>Catatan:</strong> Membahas kompresi lossless akhir di dalam standar JPEG yang memadatkan matriks koefisien terkuantisasi menjadi aliran bit.</p>
<details open><summary><h3>A. Pengodean Diferensial (DPCM) untuk Koefisien DC</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan kemiripan kecerahan rata-rata antarblok bertetangga untuk memperkecil nilai DC yang dikodekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung nilai selisih DPCM dan kategori ukuran bit (SIZE) untuk deretan koefisien DC.</p>
<h4>Poin bahasan</h4>
<p>Korelasi tinggi DC antarblok berurutan; pengodean DIFF = DC_i - DC_(i-1); tabel kategori magnitudo bit; mekanisme reset prediktor pada Restart Marker (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>DPCM (Differential Pulse Code Modulation) menyimpan selisih koefisien DC blok sekarang terhadap blok sebelumnya, bukan nilai absolutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>DIFF_i = DC_i - DC_(i-1), dengan DC_0 = 0. Jumlah bit tambahan amplitudo = kategori SSSS (DIFF = 0 maka SSSS = 0; |DIFF| rentang 1..1 maka 1; 2..3 maka 2; 4..7 maka 3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Empat blok bertetangga memiliki koefisien DC: 120, 125, 123, 123. Deretan selisih DPCM menjadi: 120 (SSSS = 7), +5 (SSSS = 3), -2 (SSSS = 2), 0 (SSSS = 0). Total bit tambahan magnitudo hanya 7 + 3 + 2 + 0 = 12 bit dibanding pengodean langsung 4 x 11 = 44 bit. Latihan: Tentukan deretan DIFF dan kategori SSSS untuk urutan koefisien DC: 90, 96, 92, 92, 100.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prediksi intra spasial arah halus seperti VP8/AV1.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian pertama aliran data tiap blok sebelum daftar koefisien AC.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan koefisien DC blok baris atas sebagai prediktor langsung dalam mode Baseline JPEG yang hanya memakai prediktor blok kiri.</p>
</details>
<details open><summary><h3>B. Pemindaian Zig-Zag Matriks 8 x 8</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan koefisien dua dimensi dari frekuensi terendah ke tertinggi menjadi vektor satu dimensi sepanjang 64 elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengonversi posisi baris-kolom (u,v) ke indeks vektor zig-zag dan menjelaskan manfaat pengelompokan nol di akhir vektor.</p>
<h4>Poin bahasan</h4>
<p>Pola diagonal bolak-balik zig-zag; pengumpulan nol di bagian ekor vektor; simbol End-of-Block (EOB) untuk menghentikan pembacaan nol tersisa (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemindaian zig-zag adalah permutasi tetap 64 elemen matriks 8 x 8 yang memprioritaskan diagonal dengan jumlah indeks u + v kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk 6 elemen pertama zig-zag: indeks 0=(0,0), 1=(0,1), 2=(1,0), 3=(2,0), 4=(1,1), 5=(0,2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika setelah kuantisasi hanya 5 koefisien pertama zig-zag yang tidak nol yaitu [42, -5, 3, 0, 2] diikuti 59 angka nol, maka seluruh 59 nol terakhir cukup diwakili satu simbol EOB (0,0). Penghematan representasi simbol mencapai 59 / 64 = 92,2%. Latihan: Tuliskan urutan nilai vektor zig-zag 9 elemen pertama dari blok 3 x 3 sudut kiri atas: baris 0 = [50, -8, 2], baris 1 = [6, -1, 0], baris 2 = [1, 0, 0].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemindaian alternatif non-zig-zag pada JPEG progresif khusus.</p>
<h4>Keterkaitan</h4>
<p>Vektor hasil zig-zag langsung diumpankan ke Run-Length Encoding pada Bab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Memindai matriks secara baris per baris (raster scan) yang memecah klaster nol frekuensi tinggi.</p>
</details>
<details open><summary><h3>C. Run-Length Encoding (RLE) untuk Koefisien AC</h3></summary>
<p><strong>Catatan:</strong> Memadatkan deretan koefisien nol di antara koefisien AC bukan nol menggunakan pasangan (RUNLENGTH, SIZE).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun deretan pasangan (RUN, SIZE) serta penanganan deretan lebih dari 15 nol berturut-turut dengan simbol ZRL.</p>
<h4>Poin bahasan</h4>
<p>Format pasangan (RUNLENGTH, SIZE) dengan RUNLENGTH 4-bit (0..15) dan SIZE 4-bit (0..10); simbol khusus ZRL (15,0) untuk 16 nol berurutan; simbol EOB (0,0) (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>RUNLENGTH mencatat jumlah angka nol yang mendahului koefisien AC bukan nol berikutnya. ZRL adalah Zero Run Length yang menyatakan 16 angka nol berturut-turut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Satu byte simbol AC Huffman = (RUNLENGTH dikali 16) + SIZE. Rentang representasi amplitudo untuk SIZE k adalah [-2^k + 1, -2^(k-1)] atau [2^(k-1), 2^k - 1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Vektor AC [0, 0, -3, 0, 5, 0, ..., 0] diubah menjadi pasangan: (2, 2) dengan amplitudo -3; (1, 3) dengan amplitudo 5; lalu EOB (0, 0) untuk seluruh nol tersisa. Hanya diperlukan 3 simbol Huffman dibanding 63 nilai terpisah. Latihan: Ubah deretan AC [0, 4, 0, 0, 0, -1, 0, ..., 0] menjadi pasangan (RUN, SIZE) beserta simbol penutup EOB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas Run-Length Encoding sederhana untuk citra biner faks.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan simbol masukan bagi tabel Huffman pada Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengodekan 18 nol berurutan sebagai satu pasangan (18, SIZE) yang melampaui batas 4-bit RUNLENGTH.</p>
</details>
<details open><summary><h3>D. Pengodean Entropi Huffman pada JPEG</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kode biner panjang variabel bebas-awalan sehingga simbol paling sering memperoleh representasi bit terpendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membangun pohon Huffman sederhana dan menghitung panjang rata-rata bit kode terhadap entropi.</p>
<h4>Poin bahasan</h4>
<p>Sifat kode prefix-free; konstruksi pohon Huffman berbasis frekuensi simbol; tabel Huffman default Annex K vs tabel optimal dua-lintasan (two-pass); segmen marker DHT (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kode Huffman adalah kode prefix-free optimal untuk distribusi probabilitas simbol diskrit yang diketahui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Panjang rata-rata L = sum(p_i x l_i) dengan l_i panjang bit kode simbol i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan 4 simbol memiliki peluang: EOB = 0,50 (kode 0, 1 bit), (0,1) = 0,25 (kode 10, 2 bit), (0,2) = 0,15 (kode 110, 3 bit), (1,1) = 0,10 (kode 111, 3 bit). Panjang rata-rata L = 0,50(1) + 0,25(2) + 0,15(3) + 0,10(3) = 1,75 bit/simbol, jauh lebih hemat dibanding 2 bit tetap tanpa kode variabel. Latihan: Hitung L_rata untuk distribusi simbol p = (0,45; 0,25; 0,20; 0,10) jika panjang kode Huffman berturut-turut (1, 2, 3, 3) bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma Arithmetic Coding adaptif MQ-coder secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mengakhiri proses pengodean entropi sebelum pengemasan segmen marker berkas Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tabel Huffman tetap bawaan Annex K ketika optimasi two-pass mampu memangkas ukuran berkas tambahan 5–10%.</p>
</details>
<details open><summary><h3>E. Byte Stuffing dan Restart Markers</h3></summary>
<p><strong>Catatan:</strong> Menjaga integritas sinkronisasi aliran bit terkompresi agar tidak disalahartikan sebagai penanda segmen JPEG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menjelaskan mekanisme penyisipan byte 0x00 setelah 0xFF dan fungsi RSTm untuk pemulihan galat transmisi.</p>
<h4>Poin bahasan</h4>
<p>Pencegahan tabrakan pola byte 0xFF di dalam entropy-coded data melalui penyisipan 0x00; fungsi Restart Interval (DRI) dan marker RST0–RST7; paralelisasi decoding parsial (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Byte stuffing menyisipkan byte nol (0x00) tepat sesudah setiap kemunculan byte 0xFF dalam data terkompresi. Decoder membuang 0x00 tersebut untuk memulihkan data asli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead byte stuffing pada data acak seragam kira-kira 1 / 256 atau sekitar 0,39% dari panjang aliran entropy.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aliran data terkompresi memuat urutan byte [0x3A, 0xFF, 0xC4], encoder wajib menulisnya menjadi [0x3A, 0xFF, 0x00, 0xC4] agar decoder tidak salah membacanya sebagai marker Define Huffman Table (0xFFC4). Pada berkas 200.000 byte, peluang munculnya 0xFF menambah sekitar 200.000 / 256 = 781 byte overhead. Latihan: Tuliskan urutan byte hasil byte stuffing dari aliran data [0xFF, 0x12, 0xFF, 0xFF, 0x00].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas koreksi galat forward Reed-Solomon pada lapisan jaringan.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan struktur marker segmen JPEG pada Bab 6.A.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus byte 0x00 sesudah 0xFF saat memodifikasi payload JPEG mentah sehingga mematahkan sinkronisasi decoder.</p>
</details>
</details>

<details open><summary><h2>Bab 6: JPEG: Struktur Berkas, Mode Progresif, dan Optimasi</h2></summary>
<p><strong>Catatan:</strong> Membahas susunan marker biner berkas JPEG, mekanisme penampilan bertahap mode progresif, serta teknik optimasi tanpa penurunan kualitas.</p>
<details open><summary><h3>A. Struktur Segmen Marker JPEG (SOI, SOF, DHT, DQT, SOS, EOI)</h3></summary>
<p><strong>Catatan:</strong> Memetakan urutan penanda biner dua-byte yang menyusun kepala dan isi aliran data berkas JPEG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membaca peta marker berkas JPEG dan menghitung overhead header terhadap ukuran total berkas.</p>
<h4>Poin bahasan</h4>
<p>SOI (0xFFD8) dan EOI (0xFFD9); DQT (0xFFDB) tabel kuantisasi; DHT (0xFFC4) tabel Huffman; SOF0/SOF2 frame header; SOS (0xFFDA) awal scan (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Marker JPEG adalah pasangan byte diawali 0xFF diikuti byte pengenal non-nol dan umumnya field panjang 16-bit big-endian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran payload segmen = nilai_panjang_16bit - 2 byte. Total overhead header = jumlah seluruh segmen non-SOS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas JPEG Baseline berukuran 180.000 byte memuat 2 DQT (masing-masing 69 byte), 4 DHT (total 420 byte), SOF0 (19 byte), APP0 JFIF (18 byte), dan SOS (14 byte). Total header adalah 138 + 420 + 19 + 18 + 14 + 4 (SOI/EOI) = 613 byte, sehingga overhead hanya 613 / 180.000 = 0,34%. Latihan: Hitung persentase overhead header jika berkas JPEG berukuran 12.000 byte memiliki segmen non-SOS total sebesar 720 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas segmen metadata APP1 EXIF secara mendalam karena diulas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menyambung hasil pengodean entropi Bab 5 ke dalam kontainer berkas siap baca.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bahwa panjang field segmen sudah mencakup 2 byte field panjang itu sendiri saat menulis parser biner.</p>
</details>
<details open><summary><h3>B. Mode Baseline Sequential dibanding Progressive JPEG</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pengiriman baris demi baris dari atas ke bawah dengan pengiriman bertahap dari buram ke tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang skema scan progresif melalui Spectral Selection dan Successive Approximation serta mengevaluasi manfaat persepsinya.</p>
<h4>Poin bahasan</h4>
<p>SOF0 Baseline vs SOF2 Progressive; pemindaian Spectral Selection (SS/SE); pemindaian Successive Approximation (AH/AL); dampak ukuran berkas dan pengalaman muat web (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Progressive JPEG memecah koefisien DCT ke dalam beberapa lintasan (scan) dari frekuensi rendah atau bit paling signifikan menuju detail penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total data terkirim pada scan awal = porsi_byte_DC / total_ukuran_berkas x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Foto 200 KB disimpan sebagai Progressive JPEG dengan 5 scan. Scan pertama (hanya DC) berukuran 24 KB (12% dari total berkas), sudah cukup menampilkan pratinjau penuh kabur saat jaringan lambat. Pada Baseline, 24 KB pertama hanya menampilkan 12% bagian atas gambar secara tajam sementara 88% sisanya kosong. Latihan: Jika Progressive JPEG 320 KB memuat scan 1 (DC) 32 KB dan scan 2 (AC 1–5) 64 KB, hitung persentase data yang sudah diterima setelah scan 2 selesai.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengodean hierarkis multi-resolusi ISO/IEC 10918-1 Annex I.</p>
<h4>Keterkaitan</h4>
<p>Menentukan strategi pemuatan cepat gambar pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan terlalu banyak scan (lebih dari 10) yang menambah beban CPU dekoder pada ponsel berdaya rendah.</p>
</details>
<details open><summary><h3>C. Optimasi Tabel Huffman dan Trellis Quantization</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan teknik kompresi modern ala mozjpeg yang tetap 100% kompatibel dengan decoder JPEG lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung penghematan ukuran berkas dari optimasi Huffman dua-lintasan dan menjelaskan prinsip trellis quantization.</p>
<h4>Poin bahasan</h4>
<p>Two-pass Huffman coding; pemangkasan koefisien DCT bernilai kecil melalui optimasi rate-distortion trellis; konsistensi kompatibilitas decoder standar (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Trellis quantization memilih nilai kuantisasi F_Q menggunakan pemrograman dinamis untuk meminimalkan fungsi biaya J = D + lambda x R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya Rate-Distortion J = distorsi_MSE + lambda x jumlah_bit. Penghematan persen = (S_awal - S_opt) / S_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gambar foto berukuran 240 KB dioptimalkan tanpa mengubah piksel memakai two-pass Huffman menjadi 221 KB (hemat 7,9%). Dengan penambahan trellis quantization pada mozjpeg pada PSNR setara, ukuran turun menjadi 198 KB (hemat total 17,5%). Latihan: Hitung persentase penghematan jika berkas 360 KB turun menjadi 324 KB sesudah optimasi Huffman dan 297 KB sesudah trellis.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi algoritma Viterbi lengkap di dalam libjpeg.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kuantisasi Bab 4 dengan kurva Rate-Distortion Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan penghematan besar dari two-pass Huffman pada gambar berukuran sangat kecil di bawah 5 KB karena tabel DHT ikut membebani header.</p>
</details>
<details open><summary><h3>D. Transformasi Lossless pada Domain Koefisien DCT</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara memutar, membalik, atau memotong berkas JPEG tanpa melakukan decode-reencode piksel penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan syarat keselarasan blok MCU agar pemotongan dan rotasi JPEG dapat berjalan lossless tanpa generation loss.</p>
<h4>Poin bahasan</h4>
<p>Rotasi 90, 180, 270 derajat dengan menukar posisi dan tanda koefisien DCT; pemotongan tepat batas MCU (8 atau 16 piksel); utilitas jpegtran (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lossless DCT transform memanipulasi langsung matriks F_Q(u,v) hasil entropy decoding tanpa menjalankan IDCT maupun kuantisasi ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat crop lossless pada subsampling 4:2:0: koordinat asal (x0, y0) harus memenuhi x0 mod 16 = 0 dan y0 mod 16 = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang editor memotong foto 1.600 x 1.200 (4:2:0) mulai dari titik (64, 48) dengan ukuran 800 x 600. Karena 64 dan 48 habis dibagi 16, pemotongan berlangsung 100% lossless dalam domain DCT dengan nol penurunan PSNR. Sebaliknya, jika mulai dari (65, 48), batas MCU terpotong sehingga perlu re-encode penuh. Latihan: Tentukan apakah titik asal crop (128, 88) valid untuk operasi lossless pada JPEG 4:2:0 dan pada JPEG 4:4:4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyuntingan warna atau filter blur yang memodifikasi nilai piksel spasial.</p>
<h4>Keterkaitan</h4>
<p>Mencegah terjadinya generation loss seperti yang dibahas pada Bab 4.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira rotasi 90 derajat dengan pustaka gambar umum otomatis bersifat lossless tanpa memakai transformasi domain DCT.</p>
</details>
<details open><summary><h3>E. Pengodean Arithmetic dan Batasan Adopsi JPEG Klasik</h3></summary>
<p><strong>Catatan:</strong> Menguraikan alasan pengodean aritmetika yang lebih efisien tidak banyak diadopsi di web dibanding Huffman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan efisiensi kompresi dan kompatibilitas peramban antara JPEG Huffman dan JPEG Arithmetic.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan marker SOF1/SOF9 arithmetic vs SOF0/SOF2 Huffman; efisiensi tambahan sekitar 5–10%; sejarah paten yang menghambat adopsi; absennya dukungan di banyak peramban web modern (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Arithmetic coding memetakan seluruh urutan simbol menjadi satu bilangan pecahan presisi tinggi di dalam interval [0, 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi penghematan arithmetic atas Huffman = (S_huff - S_arith) / S_huff x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas JPEG Baseline Huffman berukuran 400 KB menghasilkan 368 KB jika dikodekan ulang dengan Arithmetic Coding (penghematan 8,0%). Meski lebih kecil, sebagian besar peramban menolak merendernya sehingga standar web tetap memakai Huffman atau beralih ke WebP/AVIF. Latihan: Hitung penghematan byte dan persen jika foto 550 KB turun menjadi 506 KB menggunakan arithmetic coding.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi aritmetika biner CABAC pada standar video.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju teknik pengodean entropi modern pada WebP (Bab 12) dan AVIF (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan berkas JPEG arithmetic ke situs web publik tanpa memverifikasi dukungan dekoder klien.</p>
</details>
</details>

<details open><summary><h2>Bab 7: PNG: Struktur Kontainer, Chunk, dan Jenis Warna</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur dasar format Portable Network Graphics (PNG) edisi terbaru W3C Third Edition (2025) sebagai format lossless utama.</p>
<details open><summary><h3>A. Tanda Tangan Biner dan Anatomi Chunk PNG</h3></summary>
<p><strong>Catatan:</strong> Menguraikan format blok-blok terstruktur (chunk) yang memudahkan pembacaan streaming dan validasi integritas data PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menguraikan field Length, Type, Data, dan CRC-32 pada setiap chunk PNG serta membedakan chunk kritis dari ancillary.</p>
<h4>Poin bahasan</h4>
<p>Tanda tangan 8 byte (89 50 4E 47 0D 0A 1A 0A); aturan huruf besar/kecil pada 4 karakter nama chunk; chunk kritis IHDR, PLTE, IDAT, IEND; verifikasi integritas CRC-32 (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Chunk adalah unit data berstruktur di dalam berkas PNG. Total ukuran satu chunk = 4 (Length) + 4 (Type) + Length (Data) + 4 (CRC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran total chunk (byte) = Length + 12. Total berkas = 8 + sum(Length_i + 12).</p>
<h4>Contoh &amp; latihan</h4>
<p>Chunk IHDR selalu memiliki Length = 13 byte sehingga memakan tepat 13 + 12 = 25 byte. Sebuah berkas PNG minimal berisi 8 byte signature + IHDR (25 byte) + IDAT data 500 byte (512 byte) + IEND (12 byte) = 557 byte. Latihan: Hitung total ukuran byte berkas PNG jika terdiri dari signature, IHDR (13 B data), PLTE (48 B data), IDAT (1.200 B data), dan IEND (0 B data).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi aritmetika polinomial CRC-32 tingkat gerbang logika.</p>
<h4>Keterkaitan</h4>
<p>Menjadi wadah bagi data terfilter Bab 8, payload DEFLATE, serta metadata eXIf/cICP Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memodifikasi data chunk tanpa menghitung ulang CRC-32 sehingga decoder menolak berkas sebagai korup.</p>
</details>
<details open><summary><h3>B. Header IHDR dan Lima Jenis Warna PNG</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan parameter dimensi, kedalaman bit, serta konfigurasi kanal warna yang diizinkan pada spesifikasi PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kebutuhan byte baris piksel (scanline) untuk kelima jenis warna PNG dan berbagai bit depth.</p>
<h4>Poin bahasan</h4>
<p>Jenis warna 0 (Grayscale), 2 (Truecolor RGB), 3 (Indexed-color), 4 (Grayscale+Alpha), 6 (Truecolor+Alpha); kombinasi bit depth valid (1, 2, 4, 8, 16); metode kompresi 0 dan interlace (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Scanline adalah satu baris piksel gambar yang diawali tepat 1 byte penanda tipe filter sebelum data piksel baris tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran scanline (byte) = 1 + ceil(lebar x jumlah_kanal x bit_depth / 8). Total mentah sebelum DEFLATE = tinggi x ukuran_scanline.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk gambar RGBA 8-bit (color type 6, 4 kanal) berukuran 800 x 600 piksel, tiap scanline memuat 1 + (800 x 4 x 8 / 8) = 3.201 byte. Total data pra-DEFLATE = 600 x 3.201 = 1.920.600 byte (600 byte di antaranya adalah byte filter). Latihan: Hitung ukuran satu scanline dan total pra-DEFLATE untuk citra Truecolor RGB 16-bit (color type 2) berukuran 400 x 300 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi ruang warna CMYK yang memang tidak didukung spesifikasi PNG.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan langsung bagi tahap prediksi filter scanline pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan 1 byte penanda filter di awal setiap scanline saat menghitung ukuran buffer pra-DEFLATE.</p>
</details>
<details open><summary><h3>C. Mode Indexed-Color (PLTE) dan Transparansi tRNS</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara PNG menyimpan gambar palet 256 warna secara sangat hemat lengkap dengan dukungan transparansi halus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung ukuran tabel palet PLTE dan membandingkan data mentah PNG-8 terhadap PNG-24/RGBA.</p>
<h4>Poin bahasan</h4>
<p>Batas maksimum 256 entri RGB pada chunk PLTE (maks 768 byte); pengurangan bit depth ke 1, 2, atau 4 bit untuk palet kecil; chunk tRNS untuk nilai alfa tiap indeks palet (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>PNG-8 (color type 3) menyimpan indeks ke dalam tabel warna PLTE alih-alih nilai RGB penuh pada tiap piksel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran data chunk PLTE = 3 x N_warna byte. Ukuran scanline indeks = 1 + ceil(lebar x bit_depth / 8).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah logo 512 x 512 dengan hanya 16 warna unik disimpan dalam mode Indexed 4-bit (2 piksel per byte). Scanline = 1 + (512 x 4 / 8) = 257 byte; total data gambar = 512 x 257 = 131.584 byte ditambah PLTE 48 byte (total 131.632 byte). Bandingkan dengan RGBA 8-bit yang mencapai 1.049.088 byte (penghematan mentah 87,5%). Latihan: Hitung ukuran data mentah pra-DEFLATE + PLTE untuk ikon 256 x 256 dengan 64 warna unik (bit depth 6 tidak valid, pakai 8-bit).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma median cut atau neuquant secara rinci karena dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menyambung konsep dithering Bab 2.E dan optimasi palet Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ikon datar berjumlah 12 warna sebagai RGBA 32-bit alih-alih PNG-8 berpalet + tRNS.</p>
</details>
<details open><summary><h3>D. Transparansi Kanal Alfa Penuh dan Straight Alpha</h3></summary>
<p><strong>Catatan:</strong> Membedakan penyimpanan nilai alfa tidak ter-premultiplied (straight alpha) di PNG dibanding premultiplied alpha pada GPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu melakukan konversi kompositing alpha-over dari piksel straight alpha PNG ke warna latar belakang solid.</p>
<h4>Poin bahasan</h4>
<p>Definisi straight (unassociated) alpha pada PNG; alasan menjaga warna asli piksel transparan untuk editing; risiko kebocoran warna latar tersembunyi (ghost pixels) (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Straight alpha menyimpan komponen RGB murni terpisah dari nilai opasitas alfa A dalam rentang [0, 1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompositing di atas latar B: C_keluar = A x C_depan + (1 - A) x B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Piksel merah terang (255, 0, 0) dengan alfa A = 0,40 (102/255) dikompositkan di atas latar putih (255, 255, 255). Kanal R = 0,40(255) + 0,60(255) = 255; kanal G = 0,40(0) + 0,60(255) = 153; kanal B = 153. Hasilnya merah muda lembut (255, 153, 153). Latihan: Hitung warna hasil kompositing piksel (40, 120, 200) dengan A = 0,25 di atas latar hitam (0, 0, 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas blending mode lanjutan seperti multiply atau overlay di perangkat lunak desain.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan penanganan piksel transparan pada katalog e-commerce Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan nilai RGB acak tak terhapus pada piksel dengan alfa 0 sehingga menurunkan efisiensi kompresi filter PNG.</p>
</details>
<details open><summary><h3>E. Interlacing Adam7 pada PNG</h3></summary>
<p><strong>Catatan:</strong> Menganalisis metode penampilan bertahap 7 lintasan (pass) pada PNG dan kompromi terhadap ukuran berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung fraksi piksel pada lintasan awal Adam7 dan menilai kapan interlacing layak diaktifkan.</p>
<h4>Poin bahasan</h4>
<p>Pola grid 8 x 8 dengan 7 pass Adam7; tampilan awal resolusi kasar lebih cepat dibanding interlacing baris biasa; peningkatan ukuran berkas akibat terpecahnya korelasi filter (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Adam7 adalah pola interlacing dua dimensi 7 lintasan yang mengirimkan subset piksel jarang terlebih dahulu pada setiap blok 8 x 8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah piksel kumulatif dalam blok 8 x 8 (64 piksel): Pass 1 = 1 (1,56%), Pass 2 = 2, Pass 3 = 4, Pass 4 = 8, Pass 5 = 16, Pass 6 = 32, Pass 7 = 64 (100%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah Pass 1 hingga Pass 4 selesai dikirim, hanya 8 dari 64 piksel per blok (12,5% data piksel) yang sudah tiba, namun citra sudah tampak dalam resolusi efektif setengah arah horizontal dan seperempat vertikal. Namun karena prediksi filter melemah, ukuran berkas akhir sering membengkak 5–15%. Latihan: Hitung berapa persen piksel total yang sudah diterima setelah Pass 5 selesai pada citra 1.024 x 1.024.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mode progresif DCT pada JPEG yang dibahas pada Bab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Berbeda pendekatan dengan Progressive JPEG Bab 6.B; berkaitan dengan Bab 8 tentang filter prediksi.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan interlacing Adam7 pada seluruh aset ikon kecil yang justru memperbesar ukuran berkas tanpa manfaat UX berarti.</p>
</details>
</details>

<details open><summary><h2>Bab 8: PNG: Filter Prediksi Scanline dan Kompresi DEFLATE</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme inti yang membuat PNG mampu mencapai kompresi lossless tinggi melalui prediksi spasial dan algoritma LZ77+Huffman.</p>
<details open><summary><h3>A. Lima Tipe Filter Prediksi PNG (None, Sub, Up, Average, Paeth)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara encoder memprediksi nilai setiap byte piksel dari tetangganya lalu menyimpan selisih (residual) modulo 256.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung keluaran residual kelima filter PNG termasuk prediktor Paeth untuk sebuah piksel uji.</p>
<h4>Poin bahasan</h4>
<p>Filter 0 None, 1 Sub (tetangga kiri a), 2 Up (atas b), 3 Average (floor((a+b)/2)), 4 Paeth (p = a + b - c memilih nilai terdekat); aritmetika modulo 256 (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Filter PNG adalah transformasi pra-kompresi dapat dibalik (reversible) yang mengubah nilai byte x menjadi residual r = (x - pred) mod 256.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prediktor Paeth: p = a + b - c; hitung pa = |p-a|, pb = |p-b|, pc = |p-c|; pilih a jika pa &amp;le; pb dan pa &amp;le; pc, else b jika pb &amp;le; pc, else c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan byte saat ini x = 105, tetangga kiri a = 100, atas b = 102, kiri-atas c = 100. Maka p = 100 + 102 - 100 = 102; jarak pa = 2, pb = 0, pc = 2, sehingga prediktor Paeth memilih b = 102. Residual = (105 - 102) mod 256 = 3. Pada Sub: residual = 5. Pada Average: pred = floor(202/2) = 101, residual = 4. Latihan: Hitung prediktor dan residual Paeth untuk x = 200, a = 190, b = 185, c = 180.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas filter adaptif berbasis jaringan saraf non-standar.</p>
<h4>Keterkaitan</h4>
<p>Residual dari kelima filter diteruskan langsung ke pemilihan heuristik Bab 8.B lalu DEFLATE Bab 8.C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menerapkan pembungkusan modulo 256 sehingga menghasilkan nilai residual negatif.</p>
</details>
<details open><summary><h3>B. Heuristik Pemilihan Filter Per-Scanline</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan strategi cepat memilih tipe filter terbaik untuk setiap baris piksel tanpa menjalankan DEFLATE penuh lima kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung skor Sum of Absolute Differences (SAD) bertanda untuk menentukan filter optimal pada satu scanline.</p>
<h4>Poin bahasan</h4>
<p>Heuristik Minimum Sum of Absolute Differences (min-sum); konversi byte residual [0..255] ke nilai bertanda [-128..127]; alasan filter berbeda per baris mengungguli filter tunggal (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor min-sum mengukur jumlah nilai absolut residual setelah dipetakan ke rentang bertanda: byte b &amp;ge; 128 dihitung sebagai 256 - b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor = sum(min(b_i, 256 - b_i)) untuk semua byte b_i pada scanline.</p>
<h4>Contoh &amp; latihan</h4>
<p>Baris residual 5 byte hasil Filter Sub bernilai [0, 2, 254, 1, 255]. Setelah pemetaan bertanda nilainya [0, 2, -2, 1, -1] sehingga skor min-sum = 0 + 2 + 2 + 1 + 1 = 6. Jika Filter Up menghasilkan skor 18, encoder memilih Filter Sub. Latihan: Hitung skor min-sum untuk baris residual [3, 252, 0, 250, 4].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi exhaustive trial encoding zopflipng penuh.</p>
<h4>Keterkaitan</h4>
<p>Menentukan distribusi simbol byte yang masuk ke kompresor LZ77 pada Bab 8.C.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan byte 254 dan 255 apa adanya sebagai nilai besar alih-alih -2 dan -1.</p>
</details>
<details open><summary><h3>C. Algoritma Sliding Window LZ77 dalam DEFLATE</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan pengulangan deretan byte secara cepat menggunakan pasangan referensi mundur (panjang, jarak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengkodekan deretan byte berulang menjadi pasangan (length, distance) sesuai batasan spesifikasi RFC 1951.</p>
<h4>Poin bahasan</h4>
<p>Jendela geser (sliding window) 32 KB; batas panjang kecocokan 3 hingga 258 byte; efisiensi tinggi pada pola teks dan latar datar UI (RFC 1951, 1996).</p>
<h4>Definisi &amp; notasi</h4>
<p>LZ77 mengganti kemunculan ulang suatu substring dengan penunjuk mundur (distance d, length l) ke posisi sebelumnya dalam jendela 32.768 byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan token = panjang_asli_byte / ukuran_token_rata2. Untuk pengulangan 20 byte yang diwakili 1 token ~2 byte, penghematan mencapai 90%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam data scanline RGBA, piksel putih (255, 255, 255, 255) muncul 16 kali berturut-turut (64 byte). LZ77 menuliskan 4 byte pertama sebagai literal lalu mengganti 60 byte sisanya dengan token (distance = 4, length = 60). Latihan: Jika suatu blok 128 byte terdiri dari 4 byte pola dasar yang diulang 32 kali, tuliskan representasi literal dan token (distance, length) pertama untuk 124 byte sisanya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas variasi kamus LZMA atau Zstandard.</p>
<h4>Keterkaitan</h4>
<p>Bekerja berdampingan dengan pengodean Huffman DEFLATE pada Bab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira parameter distance pada DEFLATE dapat merujuk ke byte di luar batas jendela 32 KB.</p>
</details>
<details open><summary><h3>D. Pengodean Huffman Statis dan Dinamis pada DEFLATE</h3></summary>
<p><strong>Catatan:</strong> Memampatkan token literal, panjang, dan jarak hasil LZ77 menggunakan pohon Huffman kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan tiga tipe blok DEFLATE dan menjelaskan mengapa blok Huffman dinamis paling lazim dipakai pada PNG.</p>
<h4>Poin bahasan</h4>
<p>Tipe blok 0 (stored/tanpa kompresi), tipe 1 (fixed Huffman), tipe 2 (dynamic Huffman); pembungkusan zlib header + Adler-32 checksum di dalam chunk IDAT (RFC 1951, 1996).</p>
<h4>Definisi &amp; notasi</h4>
<p>DEFLATE (RFC 1951) membagi aliran data menjadi blok-blok independen yang masing-masing dapat memilih mode penyimpanan paling ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead pembungkus zlib di dalam IDAT = 2 byte header + 4 byte Adler-32 trailer = 6 byte per aliran IDAT gabungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah ikon menghasilkan 3.000 byte data terfilter. Jika dikodekan sebagai blok Stored (tipe 0), ukurannya menjadi 3.005 byte + 6 byte zlib = 3.011 byte. Dengan blok Dynamic Huffman (tipe 2), header pohon memakan ~80 byte namun payload menyusut menjadi 720 byte sehingga total 806 byte (penghematan 73,2%). Latihan: Hitung ukuran total aliran zlib jika data terkompresi DEFLATE berukuran 1.450 byte dengan header zlib 2 byte dan Adler-32 4 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengodean entropy FSE/tANS pada format kompresi modern lainnya.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi chunk IDAT pada arsitektur berkas Bab 7.A.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan checksum Adler-32 milik zlib di dalam IDAT dengan checksum CRC-32 milik pembungkus chunk PNG.</p>
</details>
<details open><summary><h3>E. Tingkat Kompresi (Level 0–9) dan Pengaruh Waktu Encode</h3></summary>
<p><strong>Catatan:</strong> Menganalisis trade-off antara kedalaman pencarian kecocokan LZ77 dan kecepatan pemrosesan encoder PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih tingkat kompresi zlib yang sesuai untuk pipeline dinamis waktu-nyata dibanding aset statis.</p>
<h4>Poin bahasan</h4>
<p>Pengaruh max_chain dan lazy_match pada level 1–9; perbandingan ukuran vs waktu CPU; peran Zopfli/oxipng untuk kompresi aset produksi (RFC 1951, 1996).</p>
<h4>Definisi &amp; notasi</h4>
<p>Level kompresi zlib (0 hingga 9) mengatur seberapa agresif LZ77 mencari kecocokan terpanjang; level 9 selalu menghasilkan berkas terkecil namun paling lambat, sedangkan kecepatan decode hampir tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi tambahan = (S_level6 - S_level9) / S_level6 x 100%. Rasio waktu = t_level9 / t_level6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tangkapan layar UI 1.920 x 1.080 dikompresi dengan zlib level 1 menjadi 185 KB dalam 22 ms, level 6 menjadi 142 KB dalam 65 ms, dan level 9 menjadi 138 KB dalam 210 ms. Kenaikan waktu dari level 6 ke 9 sebesar 3,2 kali hanya menghemat 4 KB (2,8%). Latihan: Hitung rasio waktu dan penghematan persen bila level 3 berukuran 210 KB (30 ms) dibanding level 9 berukuran 189 KB (240 ms).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas akselerasi paralel zlib-ng atau libdeflate level SIMD.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemilihan strategi optimasi PNG Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menaikkan level kompresi zlib dari 6 ke 9 memperlambat waktu decode pengguna akhir; padahal waktu decode hampir identik.</p>
</details>
</details>

<details open><summary><h2>Bab 9: PNG: Optimasi Lossless, Kuantisasi Palet, dan Perkakas</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik memperkecil ukuran berkas PNG untuk kebutuhan web dan aplikasi baik secara bit-akurat maupun lossy berpalet (PNG-8).</p>
<details open><summary><h3>A. Kuantisasi Warna Median Cut untuk PNG-8</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara mereduksi jutaan warna Truecolor menjadi palet optimal 256 warna atau kurang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu melakukan satu langkah pembagian kotak warna (color cube splitting) menggunakan algoritma Median Cut.</p>
<h4>Poin bahasan</h4>
<p>Pemetaan piksel ke ruang RGB tiga dimensi; pemilihan kanal dengan rentang nilai terbesar; pemotongan kotak di titik median; perbedaan kualitas pada foto vs ikon (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Median Cut adalah algoritma kuantisasi vektor yang membagi ruang warna secara rekursif hingga terbentuk sebanyak K kotak (maksimal 256 warna untuk PNG-8).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencapai K = 2^m warna palet, dibutuhkan m tingkat pembagian rekursif kotak warna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 warna berbeda pada grafik sederhana dengan rentang R = 180, G = 90, B = 40, kanal terluas adalah R sehingga kotak dibelah tepat pada median nilai R menjadi 2 kotak masing-masing 8 warna. Untuk membentuk 64 warna palet dibutuhkan log2(64) = 6 tingkat pembelahan. Latihan: Tentukan berapa tingkat pembelahan rekursif yang diperlukan untuk membangun palet 256 warna serta kanal mana yang dibelah terlebih dahulu jika rentang R = 60, G = 210, B = 140.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma k-means clustering penuh berbasis jarak perseptual OKLab.</p>
<h4>Keterkaitan</h4>
<p>Mendukung fitur pengurangan ukuran drastis dengan palet PLTE Bab 7.C.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan pengurangan 256 warna secara seragam (uniform palette) alih-alih adaptif Median Cut sehingga warna penting foto hilang.</p>
</details>
<details open><summary><h3>B. Pembersihan Nilai RGB di Balik Piksel Transparan Penuh</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan rasio kompresi lossless PNG dengan menormalisasi data warna tak terlihat pada piksel ber-alfa nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung potensi penghematan byte ketika nilai RGB piksel transparan penuh diseragamkan ke nol.</p>
<h4>Poin bahasan</h4>
<p>Keberadaan sisa warna latar pada piksel A = 0; teknik dirty transparency cleaning (menyetel RGB menjadi 0,0,0 saat A = 0); nol dampak visual pada perender standar (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dirty transparency adalah kondisi di mana piksel dengan alfa 0 tetap menyimpan variasi nilai RGB acak yang tidak tampak namun membebani filter dan DEFLATE.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase area transparan penuh = N_alfa_nol / (lebar x tinggi) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah stiker 500 x 500 piksel memiliki 60% area luar ber-alfa 0 yang masih membawa sisa tekstur foto acak sehingga berukuran 145 KB. Setelah seluruh 150.000 piksel transparan dinolkan RGB-nya, ukuran PNG turun menjadi 82 KB (hemat 43,4%) tanpa mengubah tampilan visual sedikit pun. Latihan: Hitung jumlah piksel dan persentase area yang dapat dibersihkan jika sebuah ikon 640 x 480 memiliki 184.320 piksel ber-alfa 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak boleh dipakai pada berkas yang membutuhkan data RGB di area alfa 0 untuk shader tekstur game (bleeding).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan konsep straight alpha Bab 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus data warna RGB di balik alfa 0 pada atlas sprite 3D/2D game yang dapat memicu garis tepi hitam saat interpolasi mipmap.</p>
</details>
<details open><summary><h3>C. Optimasi Multi-Pass dengan Oxipng dan ZopfliPNG</h3></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana perkakas optimasi modern menemukan kombinasi bit depth, color type, filter, dan DEFLATE paling ringkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan strategi kompresi cepat (optipng/oxipng) dengan optimasi maksimal berbasis Zopfli.</p>
<h4>Poin bahasan</h4>
<p>Penurunan otomatis bit depth jika warna unik cukup; penghapusan chunk ancillary tak terpakai; trial multi-filter paralel di oxipng; algoritma iterative DEFLATE Zopfli (RFC 1951, 1996).</p>
<h4>Definisi &amp; notasi</h4>
<p>Oxipng adalah pengoptimal PNG lossless multi-thread berbasis Rust. Zopfli menghasilkan aliran DEFLATE yang 100% kompatibel zlib tetapi 3–8% lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan agregat = (sum S_awal - sum S_opt) / sum S_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kumpulan 50 aset ikon UI awalnya berukuran total 1.250 KB. Setelah diproses oxipng (reduksi color type + filter optimal) ukuran turun menjadi 980 KB (hemat 21,6%). Dengan tambahan Zopfli, ukuran turun menjadi 915 KB (hemat total 26,8%) namun waktu proses naik 12 kali lipat. Latihan: Jika 120 aset PNG berjumlah 4.800 KB menyusut ke 3.600 KB setelah optimasi, hitung penghematan rata-rata per berkas dalam KB dan persentasenya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penggunaan opsi lossy pada perkakas kuantisasi pngquant.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan teori filter dan DEFLATE dari Bab 8 secara praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Zopfli secara sinkron di jalur permintaan HTTP pengguna yang memicu timeout server.</p>
</details>
<details open><summary><h3>D. Pemilihan PNG-8, PNG-24, atau PNG-32 dalam Praktik</h3></summary>
<p><strong>Catatan:</strong> Memandu pengambilan keputusan praktis varian PNG untuk logo, ikon, tangkapan layar, dan ilustrasi kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih varian PNG paling hemat tanpa mengorbankan gradasi maupun tepi transparansi.</p>
<h4>Poin bahasan</h4>
<p>Kapan PNG-8 dengan tRNS cukup; kapan gradasi alfa halus menuntut PNG-32; perbandingan visual pngquant (lossy palette) vs lossless truecolor (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Istilah populer PNG-24 merujuk pada Truecolor RGB 8-bit/kanal tanpa alfa (color type 2), sedangkan PNG-32 menyertakan kanal alfa 8-bit (color type 6).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran piksel mentah PNG-32 = 4/3 x ukuran mentah PNG-24.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah banner ilustrasi 1.200 x 600 tanpa transparansi berukuran 540 KB dalam PNG-32, 420 KB dalam PNG-24, dan hanya 135 KB dalam PNG-8 terkuantisasi (pngquant kualitas 70–85). Untuk kasus ini, PNG-8 menghemat 75,0% dibanding PNG-32 awal dengan perbedaan visual sangat minim. Latihan: Hitung penghematan persen bila sebuah ilustrasi turun dari 640 KB (PNG-32) menjadi 192 KB (PNG-8).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alternatif WebP/AVIF yang dibandingkan menyeluruh pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan matriks pemilihan format pada Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan gambar buram atau bayangan halus semi-transparan ke PNG-8 biner (1-bit alfa) sehingga pinggiran tampak bergerigi.</p>
</details>
<details open><summary><h3>E. Audit Pipeline Aset PNG pada Proyek Web dan Aplikasi</h3></summary>
<p><strong>Catatan:</strong> Menetapkan ambang batas ukuran dan aturan konversi otomatis agar berkas PNG besar tidak lolos ke rilis produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang daftar periksa audit PNG mencakup pemeriksaan metadata, bit depth, dan deteksi foto salah format.</p>
<h4>Poin bahasan</h4>
<p>Deteksi berkas PNG berukuran lebih besar dari 200 KB yang sebenarnya adalah foto; konversi otomatis aset alfa tak terpakai; pelacakan penghematan di CI/CD (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kepadatan byte = ukuran_berkas_byte / (lebar x tinggi). Foto alamiah dalam PNG sering kali melampaui 1,0 byte/piksel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kepadatan b = S_byte / (W x H). Bila b lebih dari 1,0 dan jumlah warna unik tinggi, aset sangat layak dialihkan ke lossy JPEG/WebP/AVIF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit pada 1.000 x 600 PNG menemukan ukuran 960 KB (983.040 byte) sehingga kepadatan b = 983.040 / 600.000 = 1,64 byte/piksel. Karena gambar tersebut foto produk tanpa transparansi, pengalihan ke WebP Q = 82 menurunkan ukuran menjadi 78 KB (0,13 byte/piksel, hemat 92,1%). Latihan: Hitung kepadatan b (byte/piksel) untuk berkas PNG 1.280 x 720 berukuran 1.382.400 byte dan tentukan rekomendasinya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alat pemindai keamanan celah libpng yang diulas pada Bab 18.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi audit kebijakan optimasi gambar menyeluruh pada Bab 18.E.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan desainer mengekspor foto hero halaman utama langsung sebagai PNG sehingga merusak skor kecepatan muat.</p>
</details>
</details>

<details open><summary><h2>Bab 10: PNG Lanjutan: APNG, HDR, dan Metadata Modern</h2></summary>
<p><strong>Catatan:</strong> Membahas pembaruan penting pada spesifikasi W3C PNG Third Edition (Juni 2025) termasuk animasi APNG serta penanda warna HDR.</p>
<details open><summary><h3>A. Animasi PNG (APNG): Chunk acTL, fcTL, dan fdAT</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara W3C PNG Third Edition (2025) menyematkan banyak bingkai animasi lossless dengan kompatibilitas mundur terhadap dekoder PNG statis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menguraikan peran chunk acTL, fcTL, dan fdAT serta menghitung perkiraan ukuran animasi APNG dengan optimasi crop bingkai.</p>
<h4>Poin bahasan</h4>
<p>acTL (animation control: jumlah bingkai dan loop); fcTL (frame control: dimensi, offset, delay, dispose/blend); fdAT (frame data); kompatibilitas mundur bingkai pertama sebagai IDAT (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>APNG (Animated PNG) adalah ekstensi resmi PNG yang menyimpan urutan bingkai animasi lossless 24-bit warna plus 8-bit alfa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi satu frame (detik) = delay_num / delay_den. Total durasi = sum(durasi_frame_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah stiker APNG 256 x 256 terdiri dari 12 frame masing-masing delay_num = 1, delay_den = 10 (0,1 detik/frame) sehingga total durasi 1,2 detik. Karena hanya area mata 64 x 48 piksel yang bergerak pada 11 frame berikutnya, area yang disimpan per frame turun menjadi (64 x 48) / (256 x 256) = 4,69% dari ukuran penuh. Latihan: Hitung total durasi animasi (detik) dan frame rate (fps) untuk APNG 24 frame dengan delay_num = 1 dan delay_den = 24.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas animasi berbasis vektor Lottie atau kompresi video MP4/WebM.</p>
<h4>Keterkaitan</h4>
<p>Dibandingkan dengan animasi WebP pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan seluruh peramban lama selalu memainkan APNG alih-alih hanya menampilkan bingkai statis IDAT pertama.</p>
</details>
<details open><summary><h3>B. Dukungan HDR pada W3C PNG Third Edition (2025): cICP, mDCV, cLLI</h3></summary>
<p><strong>Catatan:</strong> Menguraikan chunk baru untuk membawa sinyal warna gamut lebar dan rentang dinamis tinggi pada berkas PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memetakan fungsi chunk cICP, mDCV, dan cLLI serta membedakannya dari metadata gAMA/cHRM klasik.</p>
<h4>Poin bahasan</h4>
<p>cICP (Coding-Independent Code Points: primary, transfer PQ/HLG, matrix); mDCV (Mastering Display Color Volume); cLLI (Content Light Level Information MaxCLL/MaxFALL) (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>cICP mendefinisikan ruang warna dan fungsi transfer menggunakan kode numerik ringkas 4 byte sesuai standar ITU-T H.273.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran total 3 chunk HDR baru: cICP (4+12 = 16 B), mDCV (24+12 = 36 B), cLLI (8+12 = 20 B); total overhead = 72 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tangkapan layar game HDR 4K (3.840 x 2.160) 16-bit disimpan dalam PNG Third Edition dengan tambahan chunk cICP (PQ Rec.2100), mDCV, dan cLLI. Overhead ketiga chunk HDR tersebut hanya 72 byte pada berkas sebesar 8,5 MB (kurang dari 0,001%). Latihan: Hitung rasio persentase overhead 72 byte metadata HDR terhadap berkas PNG berukuran 360 KB (368.640 byte).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proses color grading video HDR di perangkat lunak penyuntingan film.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan bahasan gamma encoding Bab 2.D dan terhubung dengan manajemen warna Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyertakan profil cICP PQ tanpa merender nilai piksel 16-bit sehingga rentang kecerahan HDR tampak patah-patah (banding).</p>
</details>
<details open><summary><h3>C. Manajemen Warna ICC Profile dan Chunk sRGB/gAMA</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan prioritas pembacaan informasi warna ketika beberapa chunk profil disematkan sekaligus dalam satu berkas PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan urutan prioritas pembacaan cICP, iCCP, sRGB, dan gAMA/cHRM menurut spesifikasi W3C PNG.</p>
<h4>Poin bahasan</h4>
<p>Ukuran chunk iCCP dibanding penanda sRGB 1 byte; aturan prioritas cICP mengalahkan iCCP, iCCP mengalahkan sRGB, dan sRGB mengalahkan gAMA/cHRM (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>ICC Profile (chunk iCCP) adalah tabel pemetaan warna presisi yang terkompresi zlib untuk memastikan konsistensi warna lintas monitor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan penghapusan iCCP mubazir = ukuran_iCCP_byte / ukuran_berkas_byte x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah ikon sRGB kecil berukuran 2.400 byte ternyata menyertakan chunk iCCP profil monitor sebesar 3.144 byte (sehingga total 5.544 byte). Karena gambar memang berada di ruang sRGB standar, mengganti iCCP dengan chunk sRGB (1 byte data + 12 byte pembungkus = 13 byte) memangkas ukuran berkas menjadi 2.413 byte (hemat 56,5%). Latihan: Hitung persentase penghematan jika gambar 15 KB membuang chunk iCCP sRGB 4 KB dan menggantinya dengan chunk sRGB 13 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi kolorimeter perangkat keras monitor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar manajemen profil warna lintas format pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus chunk iCCP profil Display P3 tanpa mengonversi piksel ke sRGB sehingga warna merah tampak kusam.</p>
</details>
<details open><summary><h3>D. Chunk Metadata Teks (tEXt, zTXt, iTXt) dan eXIf</h3></summary>
<p><strong>Catatan:</strong> Membedakan mekanisme penyimpanan teks tak terkompresi, terkompresi zlib, UTF-8 internasional, dan blok EXIF di dalam PNG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih jenis chunk teks atau eXIf yang tepat dan menghitung overhead penyematan metadata.</p>
<h4>Poin bahasan</h4>
<p>tEXt (Latin-1 mentah), zTXt (Latin-1 terkompresi zlib), iTXt (UTF-8 untuk XMP/teks multibahasa), dan eXIf (metadata kamera/EXIF langsung) (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Chunk iTXt memungkinkan penyimpanan karakter Unicode penuh serta opsi kompresi zlib, ideal untuk paket metadata XMP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran chunk teks = 12 + panjang_keyword + 1 (null) + panjang_data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyematkan teks lisensi XMP sepanjang 2.000 byte ke dalam berkas PNG melalui iTXt tak terkompresi memakan sekitar 2.025 byte. Dengan mengaktifkan kompresi zlib pada iTXt, payload menyusut ke ~650 byte (hemat 67,9%). Latihan: Hitung total ukuran chunk tEXt (termasuk 12 byte pembungkus dan 1 byte pemisah null) untuk keyword 'Author' (6 byte) dan isi 'Pustaka Media' (13 byte).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas struktur IFD biner EXIF mendalam yang dikaji pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan sanitasi metadata privasi pada Bab 15 dan Bab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh metadata XML atau hak cipta panjang dalam chunk tEXt mentah ketika iTXt terkompresi jauh lebih hemat.</p>
</details>
<details open><summary><h3>E. Validasi Kompatibilitas APNG dan Perbandingan Ringkas dengan GIF</h3></summary>
<p><strong>Catatan:</strong> Menilai keunggulan teknis APNG atas format animasi lawas GIF dari sisi jumlah warna, alfa, dan efisiensi ukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun perbandingan objektif antara APNG dan GIF untuk animasi UI pendek.</p>
<h4>Poin bahasan</h4>
<p>Batas 256 warna dan alfa 1-bit GIF vs 16 juta warna dan alfa 8-bit APNG; kompresi LZW GIF vs filter+DEFLATE APNG; syarat fallback browser (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>GIF (Graphics Interchange Format) adalah format animasi lawas 8-bit berbasis kompresi LZW tanpa dukungan gradasi transparansi halus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan ukuran APNG vs GIF = (S_GIF - S_APNG) / S_GIF x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah animasi ikon loading 128 x 128 dengan bayangan semi-transparan berukuran 48 KB sebagai GIF (dengan tepi kasar bergerigi) dan hanya 29 KB sebagai APNG ber-alfa 8-bit mulus. Penghematan ukuran sebesar (48 - 29) / 48 = 39,6% disertai mutu visual jauh lebih bersih. Latihan: Hitung penghematan persen dan byte bila animasi UI turun dari 120 KB (GIF) menjadi 72 KB (APNG).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format video pendek MP4/WebM untuk animasi panjang berdurasi lebih dari 5 detik.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani pembahasan PNG menuju WebP animasi pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Tetap memakai GIF untuk animasi transparan berukuran besar yang membebani bandwidth dan memori dekode.</p>
</details>
</details>

<details open><summary><h2>Bab 11: Transisi ke Format Modern dan Kontainer RIFF</h2></summary>
<p><strong>Catatan:</strong> Membahas keterbatasan format warisan JPEG/PNG untuk web modern serta arsitektur wadah biner RIFF yang mendasari WebP.</p>
<details open><summary><h3>A. Keterbatasan JPEG dan PNG untuk Kebutuhan Web Modern</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi kesenjangan fitur dan efisiensi antara standar 1990-an dengan tuntutan performa aplikasi web masa kini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi keterbatasan struktural JPEG dan PNG yang mendorong pengembangan WebP, HEIC, dan AVIF.</p>
<h4>Poin bahasan</h4>
<p>JPEG tanpa kanal alfa dan terbatas 8-bit Baseline; PNG kurang efisien untuk foto alamiah; kebutuhan satu format terpadu lossy/lossless + alfa + animasi; beban data gambar terhadap Core Web Vitals (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Format generasi modern menggabungkan prediksi spasial adaptif, transformasi blok variabel, dan pengodean entropi probabilistik untuk menekan laju bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Potensi penghematan agregat = (S_warisan - S_modern) / S_warisan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu halaman pendaratan berisi 3 foto JPEG (total 450 KB) dan 2 ilustrasi produk PNG-32 berlatar transparan (total 650 KB) sehingga berat awal 1.100 KB. Dengan konversi ke WebP, foto turun ke 310 KB dan ilustrasi transparan ke 190 KB (total 500 KB), menghasilkan penghematan 54,5% tanpa mengubah tata letak. Latihan: Hitung persentase penghematan halaman bila total gambar 800 KB (JPEG+PNG) dipadatkan menjadi 440 KB dengan format modern.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sejarah HTML/CSS atau perancangan server HTTP/3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari Bab 3–10 menuju WebP (Bab 12–13) dan AVIF/HEIC (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus dukungan fallback JPEG/PNG terlalu dini sebelum memeriksa kompatibilitas perangkat klien lawas.</p>
</details>
<details open><summary><h3>B. Struktur Kontainer RIFF pada WebP (RFC 9649)</h3></summary>
<p><strong>Catatan:</strong> Menguraikan tata letak biner Resource Interchange File Format (RIFF) yang membungkus chunk data WebP secara rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membaca header 12 byte RIFF-WEBP dan menghitung padding genap pada setiap chunk.</p>
<h4>Poin bahasan</h4>
<p>Header 12 byte: 'RIFF' (4 B), ukuran berkas dikurangi 8 (4 B little-endian), 'WEBP' (4 B); struktur chunk FourCC + size + payload + 1 byte padding jika size ganjil (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>FourCC adalah penanda empat karakter ASCII seperti 'VP8 ', 'VP8L', 'VP8X', 'ALPH', 'ANIM', 'EXIF', dan 'ICCP'.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran berkas total = 8 + nilai_field_size_RIFF. Ukuran satu chunk = 8 + payload + (payload mod 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas WebP sederhana memiliki header 12 byte diikuti satu chunk 'VP8 ' dengan panjang payload 1.003 byte (ganjil). Karena ganjil, ditambahkan 1 byte padding 0x00 sehingga chunk memakan 8 + 1.003 + 1 = 1.012 byte. Total ukuran berkas = 12 + 1.012 = 1.024 byte, dan field size RIFF bernilai 1.024 - 8 = 1.016. Latihan: Hitung total ukuran berkas WebP dan nilai field size RIFF bila payload chunk 'VP8L' sebesar 2.501 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penggunaan kontainer RIFF pada berkas audio WAV atau video AVI.</p>
<h4>Keterkaitan</h4>
<p>Menjadi wadah biner untuk Bab 12 (VP8 lossy) dan Bab 13 (VP8L lossless, alfa, animasi).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan 1 byte padding genap ketika ukuran payload chunk WebP bernilai ganjil.</p>
</details>
<details open><summary><h3>C. Chunk VP8X (Extended WebP) dan Peta Fitur Berkas</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara chunk opsional VP8X menandai keberadaan alfa, animasi, profil ICC, serta metadata EXIF/XMP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menafsirkan flag bit pada VP8X serta dimensi kanvas 24-bit yang disimpan sebagai nilai dikurangi satu.</p>
<h4>Poin bahasan</h4>
<p>Panjang payload tetap 10 byte pada VP8X; bit flag R, I (ICC), L (Alpha), E (EXIF), X (XMP), A (Animation); dimensi kanvas maksimum 16.777.216 x 16.777.216 piksel (secara praktis dibatasi 16.383 pada VP8) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>VP8X adalah chunk kepala ekstensi yang wajib berada pertama setelah signature 'WEBP' apabila berkas mengandung alfa, animasi, atau metadata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Canvas Width = nilai_24bit_le + 1; Canvas Height = nilai_24bit_he + 1. Batas produk dimensi standar RFC 9649 = 2^32 - 1 piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gambar berdimensi 1.920 x 1.080 yang disimpan dalam Extended WebP menulis Canvas Width = 1.919 (0x00077F little-endian: 7F 07 00) dan Canvas Height = 1.079 (0x000437: 37 04 00). Chunk VP8X sendiri memakan 8 byte header + 10 byte payload = 18 byte tetap. Latihan: Tentukan nilai numerik yang disimpan pada field 24-bit Canvas Width dan Height untuk gambar 1.280 x 720 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas flag cadangan masa depan yang diwajibkan bernilai nol pada RFC 9649.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pengemasan metadata EXIF/XMP pada Bab 15 dan batas dimensi keamanan pada Bab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Menulis lebar dan tinggi asli tanpa dikurangi 1 sehingga kanvas WebP melebar 1 piksel dan gagal validasi.</p>
</details>
<details open><summary><h3>D. Dukungan Peramban dan Negosiasi Konten HTTP (Accept Header)</h3></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme server web dan CDN menyajikan format paling efisien yang didukung peramban pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menulis aturan negosiasi elemen HTML picture dan header HTTP Accept/Vary untuk menyajikan WebP/AVIF dengan aman.</p>
<h4>Poin bahasan</h4>
<p>Header Accept (image/avif,image/webp,*/*); header respons Vary: Accept; elemen HTML picture dengan urutan source dari paling modern ke fallback JPEG/PNG (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Content negotiation adalah mekanisme pemilihan varian format di sisi server atau peramban berdasarkan kemampuan dekoder klien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan efektif populasi = f_AVIF x H_AVIF + f_WebP x H_WebP + f_JPEG x 0, dengan f menyatakan pangsa trafik peramban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 70% trafik mendukung AVIF (hemat 50%), 25% hanya WebP (hemat 30%), dan 5% JPEG lama (hemat 0%), maka penghematan bandwidth rata-rata populasi adalah 0,70(50%) + 0,25(30%) + 0,05(0%) = 35% + 7,5% = 42,5%. Latihan: Hitung penghematan bandwidth populasi jika 60% trafik memakai AVIF (hemat 48%), 35% memakai WebP (hemat 28%), dan 5% JPEG lama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi Nginx atau Apache sintaks penuh per modul.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada arsitektur transformasi dinamis Edge CDN pada Bab 17.A.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh source JPEG sebelum AVIF/WebP di dalam tag picture sehingga peramban selalu mengunduh JPEG.</p>
</details>
<details open><summary><h3>E. Pengaruh Ukuran Gambar terhadap Core Web Vitals (LCP dan CLS)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan keputusan kompresi gambar langsung ke pengalaman pengguna nyata dan pemeringkatan performa web.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung estimasi perbaikan waktu muat LCP dari pengurangan ukuran berkas hero image serta pencegahan CLS.</p>
<h4>Poin bahasan</h4>
<p>Batas baik LCP (&amp;le; 2,5 detik); pengaruh langsung ukuran berkas gambar utama terhadap transfer jaringan dan waktu decode; penetapan atribut width/height untuk mencegah Cumulative Layout Shift (CLS) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>LCP (Largest Contentful Paint) mengukur kapan elemen visual terbesar pada viewport selesai ditampilkan. CLS mengukur pergeseran tata letak tak terduga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi waktu unduh gambar t_dl (detik) = (ukuran_KB x 8) / kecepatan_kbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada koneksi mobile 4G lambat 1.600 kbps (200 KB/s), hero image JPEG 420 KB memakan waktu unduh (420 x 8) / 1.600 = 2,10 detik ditambah RTT dan render 0,90 detik sehingga LCP = 3,00 detik (di atas ambang 2,5 s). Setelah dikompresi ke WebP/AVIF 160 KB, waktu unduh turun ke 0,80 detik sehingga LCP menjadi 1,70 detik (status baik). Latihan: Hitung estimasi waktu unduh dan LCP total (asumsi overhead render 0,80 detik) pada koneksi 2.000 kbps untuk gambar 350 KB dibanding 125 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi JavaScript render-blocking atau CSS kritis secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi metrik keberhasilan eksperimen A/B kualitas visual di Bab 17.E.</p>
<h4>Kesalahan umum</h4>
<p>Memasang atribut loading='lazy' pada hero image utama sehingga justru menunda nilai LCP.</p>
</details>
</details>

<details open><summary><h2>Bab 12: WebP Lossy: Prediksi Intra VP8 dan Pengodean Aritmetika</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur kompresi lossy WebP yang diturunkan dari keyframe codec video VP8 sebagaimana distandarkan dalam RFC 9649 (2024).</p>
<details open><summary><h3>A. Partisi Macroblock 16 x 16 dan Sub-blok 4 x 4 pada VP8</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana WebP lossy membagi citra menjadi blok luminansi dan kroma yang lebih fleksibel dibanding kisi 8 x 8 JPEG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung jumlah macroblock dan sub-blok prediksi pada citra uji dengan ruang warna YUV420.</p>
<h4>Poin bahasan</h4>
<p>Macroblock Y 16 x 16 plus Cb 8 x 8 dan Cr 8 x 8; pemecahan menjadi 16 sub-blok 4 x 4 untuk area berdetail tinggi; keunggulan dibanding blok tetap JPEG (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Macroblock adalah unit pemrosesan dasar 16 x 16 piksel luminansi beserta pasangan blok krominansi 8 x 8 pada format YUV420 VP8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah macroblock = ceil(lebar / 16) x ceil(tinggi / 16). Total sub-blok Y 4 x 4 = 16 x jumlah_macroblock.</p>
<h4>Contoh &amp; latihan</h4>
<p>Citra 640 x 480 terdiri dari ceil(640/16) x ceil(480/16) = 40 x 30 = 1.200 macroblock. Apabila encoder memecah 25% macroblock (300 macroblock) menjadi mode sub-blok 4 x 4 untuk area tepi tajam, maka dihasilkan 300 x 16 = 4.800 blok prediksi halus sementara 900 macroblock mulus tetap memakai blok 16 x 16. Latihan: Hitung jumlah macroblock untuk citra 1.000 x 600 piksel dan jumlah piksel padding kanvasnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prediksi gerak antar-bingkai (inter-prediction) video VP8 yang dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi wadah bagi prediksi intra spasial pada Bab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan transformasi VP8 yang berbasis blok 4 x 4 dengan transformasi DCT 8 x 8 milik JPEG.</p>
</details>
<details open><summary><h3>B. Mode Prediksi Intra Spasial VP8 (DC, V, H, TM)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara VP8 memprediksi piksel dalam blok saat ini dari piksel tepi atas dan kiri yang sudah direkonstruksi sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung nilai prediksi TrueMotion (TM), vertikal, horizontal, dan DC pada sebuah blok contoh.</p>
<h4>Poin bahasan</h4>
<p>Empat mode prediksi utama 16 x 16 (DC_PRED, V_PRED, H_PRED, TM_PRED); 10 mode terarah untuk blok 4 x 4; alasan penyimpanan residual kecil lebih hemat bit dibanding nilai asli (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>TrueMotion (TM_PRED) memperkirakan piksel (x,y) menggunakan rumus gradien dari tepi atas T, kiri L, dan sudut kiri-atas TL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>TM_PRED(x,y) = clip(L[y] + T[x] - TL, 0, 255). Residual e(x,y) = piksel_asli(x,y) - pred(x,y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada posisi piksel (x,y) dengan nilai asli 142, piksel kiri L = 135, atas T = 140, dan sudut kiri-atas TL = 134. Prediksi TM menghasilkan 135 + 140 - 134 = 141, sehingga residual hanya 142 - 141 = +1 (hampir nol). Bandingkan bila tanpa prediksi nilai yang harus ditransformasi adalah 142. Latihan: Hitung nilai prediksi TM_PRED dan residual untuk piksel asli 95 bila L = 90, T = 98, dan TL = 92.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas 56 mode prediksi arah sudut halus pada codec AV1.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan blok residual yang akan ditransformasikan pada Bab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan clamping hasil TM_PRED ke rentang [0, 255] ketika L + T melebihi TL + 255.</p>
</details>
<details open><summary><h3>C. Transformasi Integer 4 x 4 dan Walsh-Hadamard (WHT)</h3></summary>
<p><strong>Catatan:</strong> Menguraikan transformasi integer cepat VP8 pada residual 4 x 4 serta transformasi lapis kedua untuk koefisien DC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan peran transformasi DCT integer 4 x 4 dan Walsh-Hadamard Transform (WHT) 4 x 4 pada blok macroblock.</p>
<h4>Poin bahasan</h4>
<p>Aproksimasi integer bebas floating-point DCT 4 x 4; penghapusan masalah ketidaksesuaian IDCT antar perangkat keras; penggunaan WHT untuk mengumpulkan 16 koefisien DC dari blok 16 x 16 (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>WHT (Walsh-Hadamard Transform) adalah transformasi linear ortogonal berbasis koefisien +1 dan -1 yang sangat cepat dihitung hanya dengan penjumlahan dan pengurangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk matriks 2 x 2 sederhana: W_0 = a + b + c + d, W_1 = a - b + c - d, W_2 = a + b - c - d, W_3 = a - b - c + d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan 4 koefisien DC blok bertetangga bernilai seragam [12, 12, 12, 12]. WHT menghasilkan [48, 0, 0, 0] tanpa satu pun operasi perkalian. Seluruh energi DC terkumpul di elemen pertama sehingga 3 elemen sisanya bernilai nol dan terkompresi sangat efisien. Latihan: Hitung keluaran WHT 2 x 2 untuk empat koefisien DC [10, 14, 10, 14].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transformasi variabel hingga 64 x 64 atau DST asimetris pada AV1.</p>
<h4>Keterkaitan</h4>
<p>Diteruskan ke tahap kuantisasi adaptif dan loop filtering pada Bab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira transformasi integer 4 x 4 VP8 selalu memicu galat drift antar decoder seperti DCT float JPEG.</p>
</details>
<details open><summary><h3>D. Kuantisasi Adaptif Segmentasi dan Filter In-Loop Deblocking</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana WebP lossy menekan artefak kotak-kotak secara langsung di dalam loop pengodean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan efek segmentasi kualitas lokal dan in-loop deblocking terhadap PSNR dan persepsi visual.</p>
<h4>Poin bahasan</h4>
<p>Hingga 4 segmen kuantisasi berbeda dalam satu gambar (misal area langit vs wajah); perbedaan in-loop filter dibanding post-filter; penekanan blocking pada bitrate rendah (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>In-loop deblocking filter menghaluskan tepi blok 4 x 4 dan 16 x 16 sebelum blok dipakai sebagai acuan prediksi intra oleh blok di kanan atau bawahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kondisi penyaringan tepi: |p0 - q0| kurang dari batas_filter dan gradien internal blok landai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada langit bergradasi halus di laju bit rendah 0,3 bpp, perbedaan batas blok |p0 - q0| = 7 piksel dengan gradien dalam blok hanya 1. Filter in-loop memodifikasi dua piksel perbatasan masing-masing sebesar 2 level ke arah tengah sehingga lonjakan turun dari 7 menjadi 3 tanpa mengaburkan tepi objek kontras tinggi. Latihan: Jelaskan perbedaan dampak jika tepi blok memiliki |p0 - q0| = 40 (tepi gedung tajam) dibanding |p0 - q0| = 6 (langit mulus) pada kondisi ambang batas filter 15.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas filter CDEF dan Loop Restoration pada AV1.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi keterbatasan blocking JPEG yang dibahas pada Bab 4.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel kekuatan filter deblocking terlalu tinggi pada foto bertekstur kulit sehingga wajah tampak plastik dan kehilangan pori.</p>
</details>
<details open><summary><h3>E. Pengodean Boolean Arithmetic dan Pengendalian Kualitas WebP</h3></summary>
<p><strong>Catatan:</strong> Menguraikan kompresor entropi biner VP8 dan cara parameter kualitas -q 0..100 memengaruhi ukuran serta waktu proses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan efisiensi boolean range coder terhadap Huffman serta memilih parameter -q dan -m (-method) yang sesuai.</p>
<h4>Poin bahasan</h4>
<p>Boolean arithmetic coder berbasis probabilitas adaptif 8-bit (0..255); perbandingan terhadap kode panjang bit bulat Huffman; parameter cwebp -q (kualitas 0–100) dan -m (effort 0–6) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Range coder memetakan simbol biner bernilai 0 dengan peluang p = prob / 256 sehingga mampu menghabiskan pecahan bit per simbol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kandungan informasi ideal simbol berpeluang p = -log2(p) bit. Jika p = 0,875 (224/256), bit ideal = -log2(0,875) = 0,193 bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketika koefisien nol muncul dengan peluang p = 0,875 (224/256), kode Huffman minimal tetap wajib memakai 1 bit penuh per simbol. Boolean coder VP8 mendekati 0,193 bit per simbol—lebih dari 5 kali lebih efisien untuk blok-blok jarang (sparse). Latihan: Hitung kandungan informasi ideal (-log2(p)) dalam bit bila peluang munculnya simbol nol adalah p = 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengodean multisymbol ANS pada format generasi lebih baru.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi arsitektur VP8 sebelum beralih ke WebP lossless VP8L pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan langsung skala kualitas -q 80 pada WebP dengan Q = 80 pada JPEG tanpa membandingkan PSNR/SSIM.</p>
</details>
</details>

<details open><summary><h2>Bab 13: WebP Lossless (VP8L), Kanal Alfa, dan Animasi</h2></summary>
<p><strong>Catatan:</strong> Membahas mode kompresi tanpa kehilangan VP8L yang dirancang khusus mengungguli PNG, beserta dukungan transparansi dan animasi.</p>
<details open><summary><h3>A. Arsitektur dan Empat Transformasi Reversibel VP8L</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan empat transformasi pra-kompresi pada WebP lossless yang menurunkan entropi citra sebelum pengodean entropi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menguraikan tujuan transformasi Predictor, Color, Subtract Green, dan Color Indexing pada aliran bit VP8L.</p>
<h4>Poin bahasan</h4>
<p>Signature byte 0x2F pada chunk VP8L; 14 mode Predictor spasial; Color Transform (dekorrelasi antar kanal); Subtract Green (R-G, B-G); Color Indexing (palet hingga 256 warna) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Subtract Green Transform menggantikan kanal merah R dengan (R - G) mod 256 dan biru B dengan (B - G) mod 256, menjaga G tetap utuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Forward Subtract Green: R' = (R - G) mod 256; B' = (B - G) mod 256. Inverse: R = (R' + G) mod 256; B = (B' + G) mod 256.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada piksel abu-abu terang RGB (180, 182, 179), Subtract Green menghasilkan R' = (180 - 182) mod 256 = 254 (-2), G = 182, dan B' = (179 - 182) mod 256 = 253 (-3). Nilai R' dan B' bergeser sangat dekat ke nol sehingga lebih mudah dimampatkan oleh entropi. Latihan: Hitung hasil forward Subtract Green dan buktikan inverse-nya untuk piksel RGB (210, 205, 195).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi SIMD transformasi VP8L di libwebp.</p>
<h4>Keterkaitan</h4>
<p>Berbeda pendekatan dengan 5 filter baris PNG (Bab 8.A) namun melayani tujuan lossless serupa.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan opsi lossy VP8 untuk tangkapan layar UI ketika VP8L jauh lebih tajam dan sering lebih kecil.</p>
</details>
<details open><summary><h3>B. Color Cache dan Pengodean Prefix Meta-Huffman VP8L</h3></summary>
<p><strong>Catatan:</strong> Menguraikan fitur unik VP8L yang mengingat warna baru diakses dan menggunakan kode Huffman lokal per wilayah gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung jumlah entri Color Cache dari parameter color_cache_bits dan menjelaskan efisiensi pengodean LZ77 2D.</p>
<h4>Poin bahasan</h4>
<p>Hash table Color Cache ukuran 2^k (maks 2.048 entri, k = 1..11); referensi jarak 2D LZ77 (dx, dy); pengelompokan tabel meta-Huffman per ubin (tile) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Color Cache menyimpan warna ARGB yang baru saja didekode agar kemunculan ulang cukup dirujuk dengan indeks hash ringkas alih-alih 32 bit penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran tabel Color Cache = 2^color_cache_bits. Fungsi hash VP8L: (0x1e35a7bd x warna_ARGB) geser kanan (32 - k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika gambar UI memakai color_cache_bits = 8, tabel cache memuat 2^8 = 256 warna terbaru. Untuk merujuk warna yang sudah ada di cache hanya diperlukan 8 bit indeks (ditambah penanda) dibanding 32 bit nilai ARGB penuh—penghematan mentah sekitar 75% per kemunculan ulang. Latihan: Hitung jumlah entri tabel Color Cache untuk nilai color_cache_bits sebesar 6, 9, dan 11.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail penulisan bitstream kanonik per simbol pada decoder.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan efisiensi atas jendela linear LZ77 DEFLATE pada Bab 8.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira WebP lossless tidak menggunakan Huffman padahal VP8L memakai multiple prefix code groups.</p>
</details>
<details open><summary><h3>C. Kompresi Kanal Alfa Terpisah (Chunk ALPH) pada WebP Lossy</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara WebP lossy mendukung transparansi halus 8-bit dengan memampatkan bidang alfa secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan metode kompresi alfa tanpa kompresi vs lossless VP8L dan menghitung penghematan atas PNG-32.</p>
<h4>Poin bahasan</h4>
<p>Chunk ALPH berdampingan dengan chunk VP8 lossy; filter pra-proses (None, Horizontal, Vertical, Gradient); opsi kompresi lossless VP8L pada kanal alfa (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Chunk ALPH menyimpan nilai opasitas 8-bit terpisah sehingga foto produk transparan dapat memakai kompresi lossy untuk RGB sambil menjaga tepi potongan tajam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran total gambar transparan WebP = VP8X (18 B) + ALPH + VP8 + header RIFF (12 B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Foto produk transparan 1.000 x 1.000 piksel berukuran 840 KB sebagai PNG-32. Saat dikonversi ke WebP lossy Q = 82 dengan alfa lossless, payload VP8 hanya 62 KB dan chunk ALPH terkompresi 28 KB, sehingga total 90 KB (penghematan 89,3% dibanding PNG-32). Latihan: Hitung ukuran total berkas WebP dan persentase penghematan terhadap PNG-32 1.200 KB jika chunk VP8 berukuran 85 KB dan ALPH berukuran 35 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alpha premultiplied pada pipeline rendering WebGL.</p>
<h4>Keterkaitan</h4>
<p>Menjadi solusi utama untuk foto katalog e-commerce berlatar transparan pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan kanal alfa saat memproses gambar stiker memakai preset JPEG-style yang tidak mendukung transparansi.</p>
</details>
<details open><summary><h3>D. Animasi WebP: Chunk ANIM dan ANMF</h3></summary>
<p><strong>Catatan:</strong> Menguraikan struktur bingkai animasi WebP yang mendukung pencampuran bingkai lossy dan lossless dalam satu berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membaca parameter ANIM/ANMF serta menghitung estimasi ukuran animasi WebP dibanding GIF.</p>
<h4>Poin bahasan</h4>
<p>Chunk ANIM (warna latar belakang dan jumlah loop); chunk ANMF per bingkai (offset X/Y, lebar/tinggi, durasi ms, disposal/blending method); efisiensi atas GIF (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap bingkai ANMF dapat menyimpan sub-persegi panjang perubahan saja (delta crop) dengan pengodean VP8 lossy maupun VP8L lossless.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi total (detik) = sum(durasi_frame_ms) / 1.000. Ukuran rata-rata per detik = total_ukuran_KB / durasi_total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah banner animasi 600 x 200 terdiri dari 20 frame berdurasi masing-masing 100 ms (total 2,0 detik). Sebagai GIF ukurannya 460 KB (230 KB/s), sedangkan sebagai WebP animasi lossy Q = 75 ukurannya hanya 115 KB (57,5 KB/s)—penghematan 75,0%. Latihan: Hitung durasi total dan laju ukuran KB/s jika WebP animasi berisi 30 frame masing-masing 80 ms dengan total ukuran berkas 180 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transcoding otomatis GIF ke video MP4/WebM HTML5.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perbandingan animasi web dengan APNG pada Bab 10.E.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan klip video panjang berdurasi 15 detik sebagai WebP animasi alih-alih MP4/WebM yang jauh lebih hemat.</p>
</details>
<details open><summary><h3>E. Benchmark Praktis WebP Lossless dibanding PNG</h3></summary>
<p><strong>Catatan:</strong> Menyajikan metodologi pengukuran ukuran dan kecepatan decode antara WebP lossless (VP8L) dan PNG teroptimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang skenario pengujian objektif VP8L terhadap oxipng/zopflipng pada beragam kelas gambar grafis.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan tipikal ukuran WebP lossless (sekitar 20–26% lebih kecil dari PNG); perbedaan pada foto vs tangkapan layar vs ikon kecil; biaya waktu encode -q 100 -m 6 (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio efisiensi relatif lossless R_rel = (S_PNG - S_WebPL) / S_PNG x 100% pada galat piksel nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rata-rata tertimbang penghematan = (sum S_PNG - sum S_WebPL) / sum S_PNG x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji 3 aset grafis: tangkapan layar turun dari 180 KB (PNG) ke 132 KB (VP8L, hemat 26,7%); logo datar turun dari 18 KB ke 14 KB (hemat 22,2%); ilustrasi kompleks turun dari 420 KB ke 315 KB (hemat 25,0%). Secara agregat turun dari 618 KB menjadi 461 KB (rata-rata tertimbang 25,4%). Latihan: Hitung penghematan agregat tertimbang dari 2 aset: PNG 250 KB -&gt; VP8L 190 KB, dan PNG 150 KB -&gt; VP8L 120 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metrik distorsi lossy karena kedua format menjamin galat piksel nol.</p>
<h4>Keterkaitan</h4>
<p>Memberikan data nyata bagi matriks keputusan Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan WebP lossless default terhadap PNG tak teroptimasi tanpa menjalankan optimasi PNG terlebih dahulu.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Format Generasi Berikutnya: AVIF dan HEIC/HEIF</h2></summary>
<p><strong>Catatan:</strong> Membahas dua format kompresi gambar efisiensi tinggi berbasis standar codec video modern (AV1 dan HEVC) dalam wadah ISOBMFF.</p>
<details open><summary><h3>A. Arsitektur Kontainer HEIF/MIAF (ISO/IEC 23008-12)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan struktur berbasis box pada kontainer modern yang mampu menyimpan gambar tunggal, sekuens, maupun thumbnail dalam satu berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menguraikan peran box utama ftyp, meta, iinf, iloc, iprp, dan mdat pada berkas HEIC dan AVIF.</p>
<h4>Poin bahasan</h4>
<p>Basis ISO Base Media File Format (ISOBMFF); identifikasi brand ftyp ('heic' atau 'avif'); penyimpanan item dan properti terpisah; dukungan koleksi burst dan thumbnail tertanam (ISO/IEC 23008-12, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>HEIF (High Efficiency Image File Format) adalah wadah generik; disebut HEIC bila payload menggunakan HEVC dan disebut AVIF bila payload menggunakan AV1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran box ISOBMFF = 4 byte (size) + 4 byte (type) + payload (atau +8 byte extended size jika ukuran melebihi 4 GiB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas foto ponsel memuat 1 item gambar utama (1.100 KB), 1 item thumbnail (18 KB), dan 1 item gain map HDR (45 KB) di dalam satu kontainer HEIF. Overhead struktur metadata box sekitar 1,2 KB sehingga total berkas 1.164,2 KB (overhead kurang dari 0,11%). Latihan: Hitung persentase overhead struktur box 2,4 KB terhadap total berkas AVIF sebesar 240 KB (245.760 byte).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran video MP4 ber-track audio dalam ISOBMFF.</p>
<h4>Keterkaitan</h4>
<p>Menjadi wadah bersama bagi HEIC (Bab 14.B) dan AVIF (Bab 14.C).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ekstensi .heic dan .avif memiliki decoder gambar yang identik padahal codec videonya berbeda.</p>
</details>
<details open><summary><h3>B. HEIC (HEVC Intra): Fitur dan Ekosistem Lisensi</h3></summary>
<p><strong>Catatan:</strong> Menganalisis karakteristik kompresi HEIC yang populer pada perangkat mobile serta implikasi patennya di web terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menjelaskan keunggulan teknis HEIC (10-bit, efisiensi ruang) dan kendala lisensi yang membatasi dukungannya di peramban web.</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan frame intra H.265/HEVC; Coding Tree Unit (CTU) hingga 64 x 64; kedalaman warna 10-bit dan HDR; adopsi dominan pada ekosistem perangkat Apple/iOS; fragmentasi lisensi paten HEVC (ISO/IEC 23008-12, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>HEIC mengodekan gambar diam menggunakan fitur intra-coding standar HEVC/H.265 dengan efisiensi sekitar 40–50% di atas JPEG klasik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi penghematan ruang simpan ponsel = N_foto x (S_JPEG - S_HEIC).</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang pengguna memotret 4.000 foto per tahun. Dalam format JPEG (rata-rata 3,2 MB), ruang simpan yang dibutuhkan 12,8 GB. Dengan HEIC 10-bit (rata-rata 1,5 MB), ruang simpan turun menjadi 6,0 GB (hemat 6,8 GB atau 53,1% per tahun). Latihan: Hitung ruang simpan yang dihemat dalam GB untuk 10.000 foto apabila ukuran rata-rata turun dari 2,8 MB (JPEG) menjadi 1,3 MB (HEIC).</p>
<h4>Batas Cakupan</h4>
<p>Tidak memberikan nasihat hukum mengenai perjanjian royalti pool paten HEVC.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada alur fotografi mobile Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim berkas HEIC mentah langsung ke web publik tanpa konversi ke JPEG/WebP/AVIF sehingga gagal tampil di sebagian besar peramban.</p>
</details>
<details open><summary><h3>C. AVIF v1.2.0: Keunggulan Teknis dan Status Bebas Royalti</h3></summary>
<p><strong>Catatan:</strong> Menguraikan spesifikasi resmi Alliance for Open Media AVIF v1.2.0 (Oktober 2025) berbasis codec AV1 intra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menjelaskan fitur unggulan AVIF (superblock 128 x 128, HDR 10/12-bit, grain synthesis) dan posisi adopsinya di web modern.</p>
<h4>Poin bahasan</h4>
<p>Standar terbuka bebas royalti Alliance for Open Media; pembaruan v1.2.0 (Oktober 2025); superblock hingga 128 x 128; dukungan 4:4:4/4:2:2/4:2:0; dukungan HDR PQ/HLG dan kanal alfa terpisah (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>AVIF adalah format gambar berbasis intra-frame AV1 di dalam wadah HEIF/MIAF dengan lisensi bebas royalti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan bpp AVIF terhadap JPEG pada SSIM setara = (bpp_JPEG - bpp_AVIF) / bpp_JPEG x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra fotografi 2.000 x 1.333 (2,66 MP) dengan skor kualitas setara SSIM 0,96, JPEG membutuhkan 380 KB (1,14 bpp), WebP 275 KB (0,83 bpp), sedangkan AVIF hanya 175 KB (0,53 bpp). Penghematan AVIF terhadap JPEG mencapai 53,9% dan terhadap WebP 36,4%. Latihan: Hitung persentase penghematan AVIF (140 KB) terhadap JPEG (320 KB) dan WebP (210 KB).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur inter-frame video AV1 yang dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen utama strategi optimasi CDN Bab 17 dan benchmark Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memilih preset AVIF paling lambat (effort 9) untuk jutaan unggahan dinamis sehingga melampaui anggaran CPU server.</p>
</details>
<details open><summary><h3>D. Dukungan HDR, Kedalaman Bit 10/12-bit, dan Subsampling pada AVIF</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana kedalaman warna 10-bit mengurangi banding pada foto langit atau gradien gelap sekaligus menghemat laju bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung jumlah tingkat intensitas 8-bit dibanding 10-bit dan 12-bit serta memahami keunggulan koding internal 10-bit.</p>
<h4>Poin bahasan</h4>
<p>256 level (8-bit) vs 1.024 level (10-bit) vs 4.096 level (12-bit); penghilangan banding pada gradien halus; profil warna BT.2020 dengan transfer PQ/HLG; pilihan subsampling 4:4:4 untuk teks UI tajam (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman bit b menyediakan 2^b tingkat diskrit per kanal warna sehingga galat kuantisasi antarlevel menyusut eksponensial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kombinasi warna RGB 3 kanal = (2^b)^3. Untuk 8-bit = 16.777.216; untuk 10-bit = 1.073.741.824 warna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah gradien abu-abu halus dari gelap ke terang hanya memiliki 256 tangga nilai pada 8-bit sehingga mudah tampak bergaris (banding). Saat dikodekan ulang dalam AVIF 10-bit, tersedia 1.024 tangga (4 kali lebih rapat per kanal), dan ukuran berkas pada PSNR setara sering justru 5–10% lebih kecil karena efisiensi presisi prediksi. Latihan: Hitung jumlah tingkat diskrit per kanal dan total kombinasi warna RGB untuk kedalaman 12-bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi nits layar OLED atau HDR10+ dinamis.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan chunk HDR W3C PNG Third Edition pada Bab 10.B.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh gambar SDR kecil memakai 12-bit 4:4:4 pada perangkat yang tidak memiliki akselerasi dekode.</p>
</details>
<details open><summary><h3>E. Pertimbangan Waktu Encode, Decode, dan Kompatibilitas Ekosistem</h3></summary>
<p><strong>Catatan:</strong> Menilai kapan AVIF dan HEIC layak digunakan langsung dibanding WebP atau JPEG berdasarkan biaya komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merumuskan kebijakan hibrida encode AVIF untuk aset populer (hot assets) dan WebP/JPEG untuk aset jarang diakses (cold assets).</p>
<h4>Poin bahasan</h4>
<p>Biaya encode AVIF lebih tinggi dibanding JPEG/WebP; dukungan perangkat keras dekode pada chipset baru; penjadwalan encoding asinkron di antrean latar belakang; dukungan peramban terkini (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Strategi hot/cold encoding memprioritaskan format berbiaya encode tinggi (AVIF) hanya pada gambar dengan jumlah tayangan di atas ambang impas (break-even views).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Break-even views N_be = biaya_encode_USD / ((S_lama_GB - S_baru_GB) x tarif_egress_per_GB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Encoding satu gambar ke AVIF memakan biaya komputasi USD 0,0002. Penghematan ukuran dari JPEG ke AVIF sebesar 150 KB (0,000143 GB). Dengan tarif egress CDN USD 0,08/GB, penghematan per tayangan adalah USD 0,00001144. Maka titik impas N_be = 0,0002 / 0,00001144 = sekitar 18 tayangan. Gambar yang dilihat lebih dari 18 kali langsung untung. Latihan: Hitung titik impas tayangan N_be jika biaya encode USD 0,0003, penghematan ukuran 200 KB (0,000191 GB), dan tarif CDN USD 0,08/GB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi message broker RabbitMQ atau Kafka untuk antrean encoding.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan analisis biaya CDN pada Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengodekan seluruh gambar sekali pakai di ruang obrolan sementara ke AVIF effort maksimum.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Metadata Gambar, Profil Warna, dan Privasi</h2></summary>
<p><strong>Catatan:</strong> Membahas standar metadata EXIF, IPTC, dan XMP yang melekat di dalam berkas gambar beserta risikonya terhadap ukuran dan privasi pengguna.</p>
<details open><summary><h3>A. Struktur Metadata EXIF, Orientasi, dan Koordinat GPS</h3></summary>
<p><strong>Catatan:</strong> Menguraikan data teknis kamera, waktu pengambilan, flag rotasi orientasi, dan koordinat lokasi yang disematkan otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membaca arti tag orientasi EXIF 1–8 dan mengidentifikasi tag sensitif yang wajib dibersihkan sebelum publikasi.</p>
<h4>Poin bahasan</h4>
<p>Penyimpanan di segmen APP1 JPEG, chunk eXIf PNG, atau chunk EXIF WebP; tag kamera (aperture, ISO, shutter speed); tag Orientation (1–8); tag GPS dan nomor seri perangkat (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>EXIF (Exchangeable Image File Format) adalah standar metadata berbasis struktur TIFF IFD (Image File Directory) untuk menyimpan informasi pemotretan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran overhead metadata = S_berkas_dengan_EXIF - S_berkas_tanpa_EXIF. Rasio bloat = overhead / S_berkas_dengan_EXIF x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto thumbnail web berukuran 45 KB ternyata masih membawa blok EXIF lengkap beserta thumbnail internal 18 KB (sehingga total 63 KB). Persentase bloat metadata mencapai 18 / 63 = 28,6%. Selain memperbesar ukuran, metadata tersebut membocorkan koordinat GPS rumah pemotret. Latihan: Hitung persentase bloat metadata jika sebuah ikon/foto 80 KB membawa 16 KB metadata EXIF yang tidak dibutuhkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas analisis forensik manipulasi EXIF di ranah hukum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar rancangan proyek Capstone 2 alat sanitasi privasi pada Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus tag Orientation EXIF saat membuang metadata tanpa memutar piksel secara fisik sehingga foto tampil terbalik.</p>
</details>
<details open><summary><h3>B. Metadata IPTC dan XMP untuk Hak Cipta serta Alur Redaksi</h3></summary>
<p><strong>Catatan:</strong> Membedakan metadata teknis kamera dari informasi deskriptif hak cipta, nama kreator, kata kunci, dan lisensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan metadata hak cipta mana yang perlu dipertahankan saat optimasi produksi untuk keperluan atribusi dan SEO.</p>
<h4>Poin bahasan</h4>
<p>IPTC Photo Metadata (kredit, keterangan, lisensi); format berbasis XML terbuka XMP (Extensible Metadata Platform); keterkaitan dengan hak cipta aset kreatif; kompresi metadata XMP (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>IPTC dan XMP adalah standar metadata deskriptif dan hukum yang melacak kepemilikan karya, keterangan foto, dan izin pemakaian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih ukuran sanitasi selektif = ukuran_total_metadata - ukuran_whitelist_IPTC_ICC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto jurnalistik memiliki 28 KB metadata (22 KB EXIF kamera + thumbnail, 4 KB profil ICC, 2 KB hak cipta IPTC). Dengan sanitasi selektif yang hanya mempertahankan ICC dan IPTC, 22 KB terbuang (penghematan metadata 78,6%) sambil menjaga kepatuhan atribusi fotografer. Latihan: Hitung sisa ukuran metadata dan persentase yang dibuang bila dari 40 KB metadata, profil warna 5 KB dan lisensi IPTC 3 KB dipertahankan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas regulasi hak cipta internasional secara legal formal.</p>
<h4>Keterkaitan</h4>
<p>Menyambung penanganan chunk teks iTXt PNG pada Bab 10.D.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus seluruh blok metadata tanpa membedakan data privasi pengguna dari kredit hak cipta berlisensi wajib.</p>
</details>
<details open><summary><h3>C. Manajemen Profil Warna ICC (sRGB, Display P3, Adobe RGB)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara menjaga akurasi warna lintas layar smartphone, monitor standar, dan perangkat cetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung risiko pergeseran warna saat profil gamut lebar dihapus tanpa konversi ruang warna piksel.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan cakupan gamut sRGB, Display P3 (~25% lebih luas dari sRGB), dan Adobe RGB; aturan konversi aman gamut lebar ke sRGB untuk web; ukuran profil ICC v2 vs v4 (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Gamut adalah himpunan seluruh warna fisik yang dapat direpresentasikan suatu ruang warna atau ditampilkan suatu layar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase overhead profil = ukuran_ICC_byte / ukuran_berkas_gambar_byte x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto produk berukuran 60 KB diekspor dengan profil Adobe RGB 560 byte dan terlihat tajam di layar luas. Namun saat profil ICC dihapus paksa oleh script optimasi tanpa mengonversi nilai RGB ke sRGB, foto yang sama tampil pudar dan kehilangan saturasi merah pada peramban standar. Latihan: Hitung persentase overhead jika profil ICC Display P3 berukuran 548 byte disematkan pada gambar 12 KB (12.288 byte) dibanding 250 KB (256.000 byte).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas profil cetak CMYK FOGRA atau SWOP untuk mesin percetakan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan bahasan prioritas profil warna PNG pada Bab 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus profil Display P3 dari foto iPhone modern sehingga warna kulit dan merah tampak kusam di web.</p>
</details>
<details open><summary><h3>D. Strip Metadata Selektif tanpa Re-Encode Piksel</h3></summary>
<p><strong>Catatan:</strong> Menguraikan teknik memangkas segmen metadata sensitif langsung pada tingkat wadah berkas agar kualitas piksel tetap utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memetakan segmen yang dihapus dan dipertahankan pada JPEG, PNG, dan WebP secara lossless.</p>
<h4>Poin bahasan</h4>
<p>Pembuangan APP1–APP15 kecuali profil warna pada JPEG; penghapusan chunk eXIf/tEXt non-esensial pada PNG; pembuangan chunk EXIF pada WebP; jaminan nol penurunan PSNR (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Selective lossless stripping memotong blok biner metadata yang tidak masuk daftar putih (whitelist) dan menulis ulang pointer panjang atau CRC wadah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kecepatan proses = ukuran_total_MB / durasi_detik (umumnya ratusan MB/detik karena tidak menjalankan DCT/IDCT).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pipeline membersihkan 500 foto produk masing-masing 200 KB (total 100 MB) tanpa melakukan re-encode. Proses selesai dalam 0,4 detik dengan kecepatan 250 MB/detik, memangkas rata-rata 14 KB metadata per foto (total hemat 7.000 KB atau ~6,84 MB) dan mempertahankan 100% nilai piksel asli. Latihan: Hitung total penghematan MB dan kecepatan pemrosesan (MB/s) jika 1.000 foto berukuran 300 KB kehilangan rata-rata 12 KB metadata dalam 1,2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemulihan metadata yang sudah terhapus.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada utilitas baris perintah Capstone 2 di Bab 19.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan perintah konversi gambar penuh hanya untuk menghapus metadata sehingga menimbulkan generation loss.</p>
</details>
<details open><summary><h3>E. Kepatuhan Privasi dan Sanitasi Unggahan Pengguna</h3></summary>
<p><strong>Catatan:</strong> Menetapkan standar operasional agar data sensitif pengunggah seperti lokasi rumah atau waktu pasti tidak tersebar secara publik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang kebijakan sanitasi otomatis berbasis risiko privasi untuk aplikasi web dan mobile.</p>
<h4>Poin bahasan</h4>
<p>Risiko kebocoran koordinat GPS, nama pemilik perangkat, dan timestamp pada forum/e-commerce; prinsip minimisasi data; pemisahan salinan internal terautentikasi vs salinan publik CDN (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Minimisasi metadata adalah praktik menghapus semua atribut identitas atau lokasi yang tidak diperlukan bagi fungsi utama aplikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kebocoran = jumlah_gambar_publik_ber_GPS / total_gambar_publik x 100%. Target produksi = 0,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada audit keamanan sebuah situs pasar daring, ditemukan 42 dari 300 foto barang bekas unggahan pengguna mengandung koordinat GPS presisi (14,0%). Setelah kebijakan sanitasi otomatis diaktifkan di server ingest, kebocoran turun menjadi 0 dari 300 foto (0,0%). Latihan: Jika audit menemukan 18 foto ber-GPS dari 450 unggahan publik, hitung tingkat kebocoran awal dan target pengurangan mutlak yang harus dicapai.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penafsiran hukum GDPR atau UU Pelindungan Data Pribadi secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 16.D tentang kompresi sisi klien dan Bab 18.D tentang keamanan file.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengandalkan pembersihan metadata di sisi aplikasi mobile tanpa menerapkan sanitasi ulang di server backend.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Aplikasi pada Fotografi Digital dan Perangkat Mobile</h2></summary>
<p><strong>Catatan:</strong> Membahas penerapan kompresi gambar diam dalam alur pemotretan digital, pengelolaan sumber daya perangkat mobile, mekanisme cache galeri, unggah klien, dan strategi pengarsipan.</p>
<details open><summary><h3>A. Alur Pemrosesan RAW ke JPEG, HEIC, dan AVIF</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan tahapan Image Signal Processor (ISP) dari data sensor Bayer mentah hingga menjadi berkas gambar terkompresi siap pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang tahapan konversi data sensor RAW ke format keluaran JPEG, HEIC, atau AVIF dengan mempertimbangkan kedalaman bit, ruang warna, dan anggaran ukuran berkas.</p>
<h4>Poin bahasan</h4>
<p>Demosaicing pola Bayer; koreksi white balance dan matriks warna; tone mapping HDR ke SDR/HDR; konversi ruang warna RGB ke YCbCr; subsampling kroma 4:2:0 atau 4:4:4; pengodean akhir JPEG 8-bit, HEIC 10-bit, atau AVIF 10-bit (ISO/IEC 23008-12, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>RAW adalah data linear langsung dari sensor sebelum kompresi lossy dan koreksi warna penuh. ISP (Image Signal Processor) adalah subsistem perangkat keras yang mengubah RAW menjadi citra terproses. Bit-depth keluaran b adalah jumlah bit per komponen warna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran RAW tak terkompresi = lebar x tinggi x b_sensor / 8. Rasio kompresi R = ukuran_RAW / ukuran_terkompresi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto 12 MP (4.000 x 3.000 piksel) disimpan sebagai RAW 12-bit sehingga berukuran 4.000 x 3.000 x 12 / 8 = 18.000.000 byte (18 MB). Jika dikodekan ke JPEG kualitas 85 berukuran 2,5 MB, rasio kompresi R = 18 / 2,5 = 7,2:1. Jika dikodekan ke HEIC 10-bit berukuran 1,2 MB, rasio R = 18 / 1,2 = 15:1. Latihan: Hitung ukuran RAW 14-bit untuk sensor 24 MP (6.000 x 4.000) dan rasio kompresinya jika diekspor menjadi AVIF berukuran 1,8 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisika lensa, optik sensor CMOS, atau perancangan sirkuit analog ISP.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 2 mengenai ruang warna YCbCr dan Bab 14 mengenai format HEIF/HEIC serta AVIF.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap berkas JPEG menyimpan dinamika cahaya penuh setara RAW 12-bit sehingga melakukan koreksi eksposur ekstrem pasca-pemotretan.</p>
</details>
<details open><summary><h3>B. Trade-off Penyimpanan, RAM, dan Baterai pada Perangkat Mobile</h3></summary>
<p><strong>Catatan:</strong> Menganalisis keseimbangan konsumsi memori, ruang simpan flash, serta daya prosesor saat mengodekan dan mendekodekan gambar di ponsel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengevaluasi pilihan format kompresi gambar mobile berdasarkan batas kapasitas flash, puncak RAM dekode, dan konsumsi energi CPU/GPU.</p>
<h4>Poin bahasan</h4>
<p>Biaya RAM bitmap terdekode (RGBA 4 byte/piksel); akselerasi perangkat keras JPEG/HEIC dibanding dekode perangkat lunak AVIF; dampak suhu perangkat pada burst mode; penghematan ruang simpan galeri lokal (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>RAM dekode adalah memori kerja untuk menampung piksel mentah hasil dekompresi. Energi per foto E = P x t dengan P daya rata-rata (watt) dan t durasi proses (detik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>RAM bitmap RGBA8888 = lebar x tinggi x 4 byte. Total energi batch = jumlah_foto x P x t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Foto kamera 48 MP (8.000 x 6.000 piksel) ketika didekode penuh ke bitmap RGBA8888 membutuhkan 8.000 x 6.000 x 4 = 192.000.000 byte (sekitar 183,1 MiB RAM). Bila layar ponsel hanya 1.080 x 2.400, downsampling saat dekode (rasio 1:4) menurunkan RAM menjadi 2.000 x 1.500 x 4 = 12.000.000 byte (11,4 MiB). Jika enkoder AVIF perangkat lunak memakai daya 3,5 W selama 1,2 detik per foto, energi per foto E = 4,2 joule. Latihan: Hitung konsumsi RAM penuh dan konsumsi setelah downsampling 1:2 untuk citra 12 MP (4.000 x 3.000) dalam format RGBA8888.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penjadwalan kernel sistem operasi mobile atau manajemen daya sel baterai kimiawi.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 18 tentang benchmark waktu encode/decode dan footprint RAM.</p>
<h4>Kesalahan umum</h4>
<p>Mendekode seluruh foto resolusi penuh 48 MP ke RAM hanya untuk menampilkan pratinjau kecil berukuran 200 x 200 piksel.</p>
</details>
<details open><summary><h3>C. Thumbnail Caching dan Paging Galeri Foto</h3></summary>
<p><strong>Catatan:</strong> Merancang struktur penyimpanan thumbnail dan pemuatan bertahap (paging) agar pengguliran ribuan foto tetap mulus pada 60–120 fps.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kapasitas cache disk dan memori untuk thumbnail galeri serta menerapkan strategi eviction LRU.</p>
<h4>Poin bahasan</h4>
<p>Resolusi grid thumbnail adaptif; cache dua tingkat (L1 memori LRU dan L2 disk); prefetching baris berikutnya saat scroll; pembatalan decode task ketika sel keluar layar; integrasi EXIF orientation saat membuat thumbnail (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Cache hit rate h adalah rasio permintaan thumbnail yang dilayani dari cache tanpa dekode ulang berkas asli. LRU (Least Recently Used) menghapus entri paling lama tidak diakses saat cache penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas disk cache = N_thumb x ukuran_rata2_thumb. Waktu akses efektif = h x t_cache + (1 - h) x t_disk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah galeri menyimpan 5.000 foto dengan thumbnail WebP lossy berukuran 240 x 240 piksel dan rata-rata 12 KB per berkas. Total cache disk = 5.000 x 12 KB = 60.000 KB (sekitar 58,6 MB). Jika cache L1 RAM menampung 150 thumbnail terdekode RGBA8888, kebutuhannya = 150 x 240 x 240 x 4 = 34.560.000 byte (33,0 MB). Dengan h = 0,92, t_cache = 0,5 ms, dan t_disk = 8 ms, waktu akses efektif = 0,92 x 0,5 + 0,08 x 8 = 1,10 ms. Latihan: Hitung ukuran total cache disk untuk 8.000 foto jika rata-rata thumbnail berukuran 18 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi UI RecyclerView/UICollectionView spesifik platform atau database SQLite galeri.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 15 mengenai metadata orientasi EXIF yang harus diterapkan sebelum thumbnail disimpan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan thumbnail dalam format PNG tak terkompresi optimal sehingga menghabiskan ratusan megabita untuk beberapa ribu foto.</p>
</details>
<details open><summary><h3>D. Resize dan Kompresi di Sisi Klien saat Unggah Foto Mobile</h3></summary>
<p><strong>Catatan:</strong> Menentukan batas dimensi maksimum dan tingkat kualitas sebelum foto dikirim melalui jaringan seluler untuk menekan kuota serta latensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang pipeline kompresi sisi klien yang aman terhadap rotasi EXIF, meminimalkan waktu unggah, dan menjaga ketajaman visual.</p>
<h4>Poin bahasan</h4>
<p>Penetapan dimensi maksimum (misal sisi terpanjang 1.920 atau 2.048 piksel); konversi ke sRGB; penghapusan metadata GPS opsional demi privasi; retry unggah adaptif pada jaringan lambat; penghindaran double compression (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Double compression adalah proses mendekode lalu mengodekan ulang gambar lossy yang sudah terkompresi. Upload latency t_up = ukuran_berkas_bit / bandwidth_unggah_bps.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran piksel baru jika dimensi melebihi maks: skala = maks / maks(w, h). Waktu unggah t_up = (ukuran_MB x 8) / kecepatan_Mbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Foto asli berukuran 4.032 x 3.024 (4,2 MB) diresize ke sisi terpanjang 1.920 piksel menjadi 1.920 x 1.440 piksel (penurunan jumlah piksel sebesar 77,3%). Setelah dikompresi ulang ke JPEG kualitas 82, ukurannya turun menjadi 0,38 MB. Pada jaringan seluler dengan unggah efektif 2 Mbps, waktu unggah turun dari (4,2 x 8) / 2 = 16,8 detik menjadi (0,38 x 8) / 2 = 1,52 detik. Latihan: Jika foto 3,6 MB dioptimalkan menjadi 0,45 MB, hitung penghematan kuota persen dan waktu unggahnya pada koneksi 1,5 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas protokol chunked multipart upload HTTP atau manajemen antrean latar belakang sistem operasi.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 15 mengenai sanitasi metadata EXIF dan Bab 17 tentang alur distribusi ke CDN.</p>
<h4>Kesalahan umum</h4>
<p>Membuang informasi orientasi EXIF saat melakukan resize tanpa terlebih dahulu memutar piksel secara fisik.</p>
</details>
<details open><summary><h3>E. Arsip Jangka Panjang dibanding Distribusi Media Sosial</h3></summary>
<p><strong>Catatan:</strong> Membedakan kebutuhan retensi bit-akurat tanpa degradasi generasi untuk arsip dengan optimasi ukuran agresif untuk konsumsi media sosial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun kebijakan penyimpanan dua jalur antara master arsip lossless dan salinan distribusi lossy.</p>
<h4>Poin bahasan</h4>
<p>Pemilihan master lossless (PNG, TIFF lossless, DNG, atau WebP lossless); pencegahan generation loss pada media sosial; aturan checksum SHA-256 untuk verifikasi bit-rot; profil warna sRGB untuk distribusi publik vs Display P3/Adobe RGB untuk arsip (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Generation loss adalah penurunan kualitas kumulatif akibat siklus decode-reencode lossy berulang. Bit-rot adalah kerusakan diam-diam pada media simpan digital.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total ruang tahunan = N_foto x (ukuran_master + ukuran_distribusi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah studio memotret 10.000 foto per tahun. Setiap master lossless PNG/DNG rata-rata 15 MB, sementara salinan distribusi WebP kualitas 80 hanya 0,35 MB. Kebutuhan penyimpanan tahunan master = 10.000 x 15 MB = 150 GB, sedangkan seluruh salinan distribusi hanya 10.000 x 0,35 MB = 3,5 GB (rasio 42,9:1). Dengan checksum SHA-256, integritas 10.000 master dapat diaudit berkala tanpa kehilangan satu bit pun. Latihan: Jika seorang fotografer menyimpan 2.500 foto arsip dengan rata-rata 22 MB per berkas dan 1 salinan JPEG 1,4 MB per foto, hitung total penyimpanan dalam GB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem pencadangan fisik 3-2-1, pita magnetik LTO, atau regulasi retensi dokumen hukum.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 9 mengenai pengodean PNG lossless dan Bab 13 tentang WebP lossless VP8L.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus berkas master setelah mengunggah foto ke media sosial, lalu mengunduh ulang salinan terkompresi sebagai arsip resmi.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Aplikasi Industri: CDN Gambar dan E-Commerce</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur pengiriman gambar berskala produksi pada Content Delivery Network (CDN), optimalisasi katalog e-commerce, efisiensi biaya egress, serta pengujian dampak bisnis.</p>
<details open><summary><h3>A. Transformasi Gambar On-the-Fly pada Edge CDN</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara node tepi CDN mengubah ukuran, memotong, dan menegosiasikan format secara dinamis berdasarkan header HTTP permintaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang alur transformasi gambar dinamis menggunakan negosiasi header Accept dan parameter URL terstruktur.</p>
<h4>Poin bahasan</h4>
<p>Pembacaan header HTTP Accept (image/avif, image/webp); normalisasi cache key (Vary: Accept atau pemetaan URL); fallback otomatis ke JPEG/PNG; pemisahan origin storage dan layer transformasi edge; batas konkurensi worker transformasi (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Origin adalah penyimpanan master asli. Edge node adalah server CDN dekat pengguna akhir. Cache key adalah pengenal unik varian gambar hasil transformasi di cache edge.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah varian per aset = N_lebar x N_format x N_rasio.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah situs memiliki 10.000 gambar produk master (rata-rata 2 MB, total origin 20 GB). Edge CDN menyediakan transformasi otomatis untuk 5 breakpoint lebar (320, 640, 960, 1.280, 1.920) dan 3 format (AVIF, WebP, JPEG). Jumlah maksimum varian cache adalah 10.000 x 5 x 3 = 150.000 varian. Jika rata-rata varian berukuran 75 KB, ruang cache tepi penuh membutuhkan sekitar 10,7 GB. Latihan: Hitung jumlah maksimum varian cache untuk 4.000 gambar jika tersedia 6 ukuran lebar, 2 format, dan 1 rasio aspek.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik vendor CDN tertentu seperti sintaks Terraform atau aturan DNS Anycast.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 14 tentang kompatibilitas AVIF/HEIC dan Bab 15 mengenai manajemen profil warna pada transformasi.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan header Vary: Accept sehingga CDN menyajikan berkas AVIF dari cache kepada peramban lama yang tidak mendukungnya.</p>
</details>
<details open><summary><h3>B. Rasio Cache Hit, Smart Cropping, dan URL Signing</h3></summary>
<p><strong>Catatan:</strong> Mengamankan layanan transformasi gambar dari penyalahgunaan parameter tak terbatas sambil mempertahankan efisiensi cache dan kualitas pemotongan subjek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung dampak rasio cache hit terhadap beban origin serta menerapkan validasi HMAC URL signing untuk mencegah serangan Denial of Wallet.</p>
<h4>Poin bahasan</h4>
<p>Pencegahan cache busting melalui whitelist dimensi; HMAC-SHA256 URL signing; smart cropping berbasis deteksi wajah atau titik fokus (focal point); header Cache-Control immutable; TTL panjang untuk aset berversi (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Cache Hit Ratio (CHR) = jumlah_hit / total_permintaan. URL signing menambahkan tanda tangan kriptografis pada parameter transformasi agar klien tidak bisa meminta lebar acak tanpa izin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beban permintaan origin = total_permintaan x (1 - CHR).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah platform menerima 2.000.000 permintaan gambar per hari. Tanpa whitelist dimensi, bot meminta lebar acak sehingga CHR turun ke 0,62 dan origin menerima 760.000 transformasi/hari. Setelah whitelist 5 ukuran dan URL signing HMAC diterapkan, CHR naik ke 0,96 sehingga beban origin turun menjadi 2.000.000 x 0,04 = 80.000 permintaan/hari (pengurangan 89,5%). Latihan: Hitung jumlah permintaan yang lolos ke origin per jam jika trafik 360.000 req/jam dengan CHR meningkat dari 0,80 menjadi 0,95.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori kriptografi mendalam fungsi hash HMAC atau perancangan jaringan saraf deteksi objek.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 18 mengenai mitigasi risiko keamanan pada pipeline pemrosesan gambar.</p>
<h4>Kesalahan umum</h4>
<p>Membuka endpoint resize dinamis tanpa batas ukuran dan tanpa signature sehingga penyerang bisa meminta jutaan varian unik yang menguras biaya komputasi.</p>
</details>
<details open><summary><h3>C. Optimasi Katalog Produk E-Commerce: Zoom, Latar Putih, dan Alfa</h3></summary>
<p><strong>Catatan:</strong> Menyesuaikan strategi format dan kualitas khusus kebutuhan foto produk seperti latar belakang putih murni, transparansi produk, dan kemampuan zoom detail.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih kombinasi format dan kompresi tepat untuk gambar utama, gambar detail zoom, serta badge atau ikon transparan pada toko daring.</p>
<h4>Poin bahasan</h4>
<p>Latar belakang putih murni pada JPEG kualitas 82–85 untuk menekan artefak halo; PNG-8/WebP lossless untuk ikon dan label promo; progressive/tiled zoom untuk inspeksi tekstur kain; pengelolaan alfa pada foto produk tanpa latar belakang (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Artefak halo adalah derau gelombang (ringing) di sekitar tepi kontras tinggi antara produk dan latar belakang putih. Latar transparan memerlukan kanal alfa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran halaman katalog = N_produk x ukuran_thumbnail + ukuran_banner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah halaman kategori e-commerce menampilkan 30 thumbnail produk berukuran 400 x 400 piksel. Awalnya semua disimpan sebagai PNG-24 transparan dengan rata-rata 220 KB (total 6,6 MB). Karena kartu produk berada di latar putih solid, tim meratakan latar (flattening) dan mengonversi ke WebP lossy kualitas 80 seukuran rata-rata 28 KB. Total ukuran gambar turun menjadi 30 x 28 KB = 840 KB (penghematan 87,3%). Latihan: Hitung total penghematan data untuk 100.000 kunjungan halaman jika setiap halaman berisi 20 gambar yang turun dari 110 KB menjadi 32 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem manajemen inventaris e-commerce, SEO schema markup, atau antarmuka pembayaran.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 13 mengenai WebP dengan kanal alfa dan Bab 9 mengenai optimasi palet PNG.</p>
<h4>Kesalahan umum</h4>
<p>Memakai PNG-24 untuk seluruh foto pakaian berlatar putih hanya karena berkas asal dari studio memiliki kanal alfa kosong.</p>
</details>
<details open><summary><h3>D. Penghematan Bandwidth Egress dan Biaya Operasional CDN</h3></summary>
<p><strong>Catatan:</strong> Memodelkan dampak finansial dari pengurangan ukuran rata-rata berkas gambar terhadap tagihan transfer data keluar bulanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung proyeksi penghematan biaya egress bulanan dan tahunan dari migrasi format JPEG/PNG ke WebP/AVIF.</p>
<h4>Poin bahasan</h4>
<p>Struktur harga egress CDN per GB berjenjang; perhitungan rasio penghematan terhadap biaya komputasi encode awal; dampak penurunan beban terhadap paket data pengguna; break-even point implementasi pipeline (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Bandwidth egress adalah volume data keluar dari server/CDN ke perangkat pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Volume bulanan (GB) = (total_unduhan x ukuran_rata2_KB) / (1.024 x 1.024). Penghematan = (V_lama - V_baru) x tarif_per_GB - biaya_encode_bulanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah portal melayani 80.000.000 permintaan gambar per bulan dengan ukuran rata-rata awal 150 KB (JPEG/PNG). Volume egress = 80.000.000 x 150 / 1.048.576 = 11.444 GB/bulan. Dengan tarif USD 0,08 per GB, biaya awal USD 915,52/bulan. Setelah optimasi ke WebP/AVIF menurunkan rata-rata ke 62 KB (volume 4.730 GB/bulan), biaya egress turun menjadi USD 378,40. Dikurangi biaya worker komputasi USD 60/bulan, penghematan bersih adalah USD 477,12/bulan (USD 5.725,44/tahun). Latihan: Hitung penghematan bersih per bulan untuk 25.000.000 permintaan jika ukuran rata-rata turun dari 180 KB menjadi 90 KB dengan tarif USD 0,09/GB dan biaya komputasi USD 40/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas negosiasi kontrak volume enterprise CDN atau akuntansi penyusutan perangkat keras on-premise.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 18 mengenai evaluasi kurva rate-distortion untuk memilih titik operasi biaya paling efisien.</p>
<h4>Kesalahan umum</h4>
<p>Memilih tingkat kompresi paling lambat untuk aset yang hanya dilihat sekali sehingga biaya CPU melebihi penghematan egress.</p>
</details>
<details open><summary><h3>E. Pengujian A/B Kualitas Visual terhadap Tingkat Konversi</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan metrik teknis ukuran dan kecepatan gambar (seperti LCP) dengan metrik bisnis nyata seperti rasio klik dan konversi pembelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang eksperimen A/B untuk memvalidasi apakah penurunan kualitas lossy yang moderat meningkatkan konversi melalui percepatan muat halaman.</p>
<h4>Poin bahasan</h4>
<p>Pembagian trafik kontrol (JPEG lama) vs perlakuan (WebP/AVIF agresif); pengukuran metrik LCP (Largest Contentful Paint), bounce rate, dan conversion rate; uji signifikansi statistik proporsi (z-test); guardrails keluhan visual pengguna (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>LCP adalah waktu hingga elemen visual terbesar pada viewport selesai dirender. Conversion Rate (CR) = jumlah_transaksi / jumlah_sesi. Lift relatif = (CR_B - CR_A) / CR_A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbedaan proporsi d = CR_B - CR_A. Galat baku gabungan SE = sqrt(p_gab x (1 - p_gab) x (1/n_A + 1/n_B)), dengan z = d / SE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Eksperimen A/B membagi 50.000 sesi ke varian A (JPEG, rata-rata LCP 3,4 s) dan 50.000 sesi ke varian B (AVIF, rata-rata LCP 2,3 s). Varian A menghasilkan 1.600 transaksi (CR = 3,20%) dan varian B menghasilkan 1.720 transaksi (CR = 3,44%). Lift relatif adalah (3,44 - 3,20) / 3,20 = +7,5%. Proporsi gabungan p_gab = 3.320 / 100.000 = 0,0332, SE = sqrt(0,0332 x 0,9668 x 2 / 50.000) = 0,001133, sehingga z = 0,0024 / 0,001133 = 2,12 (signifikan pada taraf alfa 0,05 dua sisi). Latihan: Hitung lift relatif dan nilai z jika dari 40.000 sesi per varian, kontrol meraih 1.000 transaksi dan perlakuan meraih 1.080 transaksi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan infrastruktur platform eksperimen A/B atau inferensi kausal multivariat.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 18 mengenai metrik SSIM/PSNR sebagai pagar pengaman kualitas sebelum eksperimen dijalankan.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan pengujian A/B terlalu dini pada hari pertama saat jumlah sampel belum cukup untuk mencapai signifikansi statistik.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Evaluasi Perbandingan Format, Benchmark, dan Keamanan File</h2></summary>
<p><strong>Catatan:</strong> Membahas metodologi pengukuran objektif efisiensi kompresi, profil kinerja komputasi, otomatisasi seleksi format, serta mitigasi kerentanan keamanan berkas gambar.</p>
<details open><summary><h3>A. Kurva Rate-Distortion: PSNR dan SSIM terhadap bpp</h3></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi kompresi berbagai codec gambar secara adil menggunakan bit per piksel dan metrik distorsi objektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun dan menginterpretasikan kurva Rate-Distortion (RD) serta menghitung perbedaan laju bit rata-rata antarformat.</p>
<h4>Poin bahasan</h4>
<p>Pengukuran bpp (bits per pixel) pada beberapa level kualitas; perhitungan MSE, PSNR, dan SSIM terhadap gambar acuan lossless; perbandingan kurva JPEG, WebP, HEIC, dan AVIF; pemahaman batas metrik objektif terhadap persepsi manusia (Wallace, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>bpp = (ukuran_berkas_byte x 8) / (lebar x tinggi). PSNR = 10 x log10(255^2 / MSE) dalam satuan dB. SSIM mengukur kesamaan luminansi, kontras, dan struktur pada rentang 0 hingga 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>MSE = (1/N) x sum((I_asli - I_rekon)^2). PSNR = 10 x log10(65.025 / MSE). Penghematan bit = (bpp_ref - bpp_uji) / bpp_ref x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra uji 1.920 x 1.080 (2.073.600 piksel), JPEG kualitas 75 menghasilkan 260.000 byte sehingga bpp = 260.000 x 8 / 2.073.600 = 1,00 bpp dengan MSE = 16,2 (PSNR = 10 x log10(65.025 / 16,2) = 36,04 dB). Pada PSNR yang sama (36,0 dB), AVIF membutuhkan 125.000 byte atau 0,48 bpp, sehingga menghemat laju bit sebesar (1,00 - 0,48) / 1,00 = 52,0%. Latihan: Hitung bpp dan PSNR untuk berkas 1.280 x 720 berukuran 92.160 byte jika nilai MSE terhadap citra asli sebesar 10,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metrik berbasis jaringan saraf dalam seperti LPIPS atau model visual VMAF video.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 1 tentang metrik kualitas dasar dan Bab 14 tentang efisiensi kompresi AVIF/HEIC.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan ukuran berkas JPEG kualitas 80 langsung dengan AVIF kualitas 80 tanpa menyamakan tingkat PSNR atau kualitas visualnya.</p>
</details>
<details open><summary><h3>B. Waktu Encode, Decode, dan Footprint RAM</h3></summary>
<p><strong>Catatan:</strong> Mengukur biaya komputasi nyata ketika memproses gambar di server backend maupun peramban pengguna agar tidak menimbulkan hambatan latensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu melakukan benchmark terukur untuk waktu encode, waktu decode, dan konsumsi memori puncak lintas format gambar.</p>
<h4>Poin bahasan</h4>
<p>Pengukuran latensi p50, p95, dan p99 dengan warm-up; perbedaan preset kecepatan encode (effort/speed); dampak dekode single-thread dibanding multi-thread; perhitungan throughput server dalam gambar/detik (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Throughput adalah jumlah gambar selesai diproses per detik. Footprint RAM puncak (peak RSS) adalah memori maksimum yang dialokasikan proses selama encode atau decode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Throughput T = N_inti_efektif / t_encode_detik. Kapasitas per jam = T x 3.600.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah worker server dengan 4 inti CPU menjalankan benchmark pada citra 2 MP. Encoding JPEG (libjpeg-turbo) selesai dalam 18 ms/inti sehingga throughput 4 x (1 / 0,018) = 222 gambar/detik. Encoding AVIF preset speed 4 selesai dalam 420 ms/inti sehingga throughput 4 x (1 / 0,420) = 9,52 gambar/detik (23,3 kali lebih lambat). Untuk memproses 10.000 gambar, JPEG membutuhkan sekitar 45 detik sedangkan AVIF preset 4 membutuhkan sekitar 1.050 detik (17,5 menit). Latihan: Hitung throughput per detik dan total waktu pemrosesan 6.000 gambar pada server 8 inti jika waktu encode WebP adalah 80 ms per gambar per inti.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman paralel SIMD AVX-512 atau kompilasi modul native WebAssembly.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan Bab 16 mengenai trade-off baterai mobile dan Bab 17 mengenai biaya komputasi transformasi CDN.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur waktu encode hanya dari satu kali eksekusi tanpa warm-up sehingga hasil terdistorsi oleh beban inisialisasi cache OS.</p>
</details>
<details open><summary><h3>C. Pemilihan Format Otomatis Berbasis Klasifikasi Konten</h3></summary>
<p><strong>Catatan:</strong> Merancang logika heuristik ringan untuk mendeteksi jenis gambar (foto, grafis datar, teks, transparansi) dan memilih format paling hemat otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun aturan seleksi otomatis berdasarkan jumlah warna unik, keberadaan kanal alfa, dan rasio tepi tajam.</p>
<h4>Poin bahasan</h4>
<p>Deteksi keberadaan piksel transparan (alfa kurang dari 255); estimasi entropi dan jumlah warna unik; klasifikasi foto kontinu vs tangkapan layar/logo; uji cepat ukuran kandidat PNG/WebP/JPEG/AVIF (Sayood, 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Klasifikasi konten citra memetakan fitur statistik sederhana (entropi H, kerapatan tepi E, rasio piksel transparan A) ke kategori codec optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Entropi warna H = -sum(p_i x log2(p_i)). Rasio piksel transparan A = jumlah_piksel_alfa_kurang_255 / total_piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan otomasi memindai 4 gambar: (1) ikon 256 x 256 dengan 18 warna unik dan A = 0,42 diarahkan ke PNG-8/WebP lossless (2,1 KB); (2) tangkapan layar UI dengan 64 warna unik dan A = 0 diarahkan ke WebP lossless (18 KB vs JPEG 44 KB); (3) foto lanskap 1.600 x 900 dengan 95.000 warna unik dan A = 0 diarahkan ke AVIF/WebP lossy (65 KB); (4) stiker transparan bergradasi diarahkan ke WebP lossy+alfa (24 KB vs PNG-24 140 KB). Latihan: Jika suatu gambar berukuran 800 x 600 memiliki 120.000 piksel dengan nilai alfa kurang dari 255 dan 24 warna unik, tentukan nilai A dan format optimalnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelatihan model klasifikasi gambar deep learning CNN yang berat.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 8 tentang filter PNG dan Bab 13 tentang perbedaan mode VP8 dan VP8L pada WebP.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh unggahan pengguna menggunakan JPEG tanpa memeriksa kanal alfa sehingga latar transparan berubah menjadi hitam solid.</p>
</details>
<details open><summary><h3>D. Mitigasi Ancaman Keamanan: Decompression Bomb, Parser Exploit, dan Kebocoran EXIF</h3></summary>
<p><strong>Catatan:</strong> Mengamankan server pemrosesan gambar dari berkas jahat berukuran kecil yang membengkak di memori, celah parser biner, dan kebocoran privasi lokasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menerapkan validasi header, batas dimensi aman, sandboxing proses dekoder, dan sanitasi metadata pada pipeline unggah.</p>
<h4>Poin bahasan</h4>
<p>Pencegahan decompression bomb (zip/PNG bomb); verifikasi magic bytes alih-alih ekstensi nama berkas; pembatasan jumlah piksel maksimum sebelum alokasi RAM; pembaruan rutin pustaka libpng/libjpeg/libwebp/libheif; penghapusan GPS dan serial perangkat dari EXIF (RFC 1951, 1996).</p>
<h4>Definisi &amp; notasi</h4>
<p>Decompression bomb adalah berkas gambar terkompresi berukuran kilobita yang mendeklarasikan dimensi puluhan ribu piksel sehingga memicu kehabisan memori (OOM) saat didekode. Magic bytes adalah penanda tanda tangan biner awal berkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas rasio ekspansi R_eks = (lebar x tinggi x 4) / ukuran_berkas_byte. Jika lebar x tinggi melebihi batas_piksel atau R_eks melebihi ambang_aman, tolak berkas sebelum dekode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang penyerang mengunggah berkas PNG berukuran hanya 45 KB yang di header IHDR mendeklarasikan dimensi 32.000 x 32.000 piksel (1,024 miliar piksel). Jika didekode penuh ke RGBA8888, alokasi memori yang dibutuhkan adalah 1.024.000.000 x 4 = 4.096.000.000 byte (4,0 GB RAM), dengan rasio ekspansi R_eks = 4.096.000.000 / 45.000 = 91.022:1. Dengan aturan validasi dini batas maks 40 MP (40.000.000 piksel), berkas langsung ditolak dalam kurang dari 1 ms tanpa mengalokasikan bitmap. Latihan: Hitung kebutuhan RAM dekode RGBA8888 dan rasio ekspansi R_eks untuk sebuah berkas WebP 60 KB yang mendeklarasikan dimensi 16.383 x 16.383 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengujian penetrasi jaringan eksternal atau konfigurasi firewall aplikasi web (WAF).</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 15 mengenai sanitasi metadata EXIF/XMP/IPTC dan Bab 17 tentang keamanan URL signing.</p>
<h4>Kesalahan umum</h4>
<p>Mempercayai header Content-Type HTTP dari klien tanpa membaca tanda tangan magic bytes biner dan batas dimensi pada berkas asli.</p>
</details>
<details open><summary><h3>E. Audit Kebijakan Optimasi Gambar Produksi</h3></summary>
<p><strong>Catatan:</strong> Menyusun daftar periksa dan metrik berkala untuk menjaga kualitas, ukuran, serta kepatuhan keamanan aset gambar di lingkungan produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengaudit repositori aset web atau aplikasi secara terukur menggunakan anggaran ukuran halaman dan persentase adopsi format modern.</p>
<h4>Poin bahasan</h4>
<p>Pemantauan image weight budget per halaman; persentase aset dengan dimensi sesuai viewport; deteksi aset tanpa atribut lazy-loading atau width/height; audit berkala keberadaan metadata GPS pada gambar publik; otomatisasi CI/CD gatekeeper aset (W3C PNG Third Edition, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Image weight budget adalah batas maksimum total kilobita gambar pada satu halaman. Skor kepatuhan = jumlah_aset_patuh / total_aset x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih budget = total_KB_aktual - budget_KB. Persentase adopsi modern = (N_WebP + N_AVIF) / N_total x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit pada 200 gambar aktif menemukan 110 WebP, 30 AVIF, 45 JPEG belum terkompresi optimal, dan 15 PNG-24 besar. Adopsi format modern saat ini = (110 + 30) / 200 = 70,0%. Anggaran halaman utama ditetapkan 500 KB, sedangkan ukuran aktual adalah 740 KB (kelebihan 240 KB atau +48,0%). Setelah 60 aset warisan dimigrasi, ukuran turun menjadi 430 KB (di bawah anggaran) dan adopsi format modern mencapai 100%. Latihan: Dari 320 gambar di sebuah situs, 192 berformat WebP, 64 berformat AVIF, dan sisanya JPEG. Hitung persentase adopsi format modern dan berapa aset JPEG yang tersisa.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tata kelola CI/CD lintas repositori besar atau audit aksesibilitas teks alternatif WCAG menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis hasil Bab 15, Bab 17, dan Bab 18 untuk memantau kesehatan optimasi gambar sepanjang siklus produk.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan optimasi gambar hanya sekali saat peluncuran tanpa mekanisme pemantauan otomatis terhadap unggahan aset baru.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Sintesis Proyek Akhir, Matriks Keputusan, dan Katalog Referensi</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh konsep kompresi gambar diam ke dalam dua proyek akhir aplikatif, matriks pemilihan format, tinjauan masa depan, dan katalog referensi primer resmi.</p>
<details open><summary><h3>A. Capstone 1: Pipeline Optimasi Aset E-Commerce Multi-Format</h3></summary>
<p><strong>Catatan:</strong> Merancang sistem pemrosesan menyeluruh dari unggahan produk master hingga distribusi responsif JPEG, WebP, dan AVIF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengintegrasikan validasi keamanan, klasifikasi konten, resize multi-breakpoint, pengodean paralel, dan verifikasi kualitas dalam satu alur produksi.</p>
<h4>Poin bahasan</h4>
<p>Tahap ingest dan validasi magic bytes/batas piksel; pembuatan varian ukuran (320, 640, 1.080, 1.920 piksel); enkoding paralel WebP, AVIF, serta fallback JPEG; pemeriksaan kualitas minimum SSIM &amp;ge; 0,95; penyimpanan metadata manifest JSON di origin (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pipeline multi-format adalah rangkaian transformasi otomatis yang menghasilkan set varian teroptimasi beserta manifest ukuran dan checksum per aset produk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total berkas keluaran = N_produk x N_ukuran x N_format. Rasio efisiensi = total_KB_asli / total_KB_varian_terpilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah proyek akhir memproses 500 foto produk master (rata-rata 3,0 MB, total 1.500 MB) ke dalam 4 ukuran dan 3 format (JPEG, WebP, AVIF). Total varian yang dihasilkan = 500 x 4 x 3 = 6.000 berkas. Jika ukuran rata-rata varian AVIF 640 piksel adalah 24 KB dibanding JPEG 640 piksel 58 KB, efisiensi ruang distribusi AVIF adalah 58 / 24 = 2,42:1, dengan seluruh 500 aset lolos ambang mutu SSIM &amp;ge; 0,95. Latihan: Hitung total berkas keluaran dan estimasi waktu eksekusi total (menit) untuk 300 produk dengan 3 ukuran dan 2 format jika rata-rata waktu pembuatan 1 berkas varian adalah 0,25 detik pada 2 worker paralel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi Kubernetes skala klaster global atau desain antarmuka dashboard admin.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis materi Bab 1–18 ke dalam satu proyek produksi menyeluruh.</p>
<h4>Kesalahan umum</h4>
<p>Meluncurkan varian AVIF hasil pipeline tanpa menyertakan fallback JPEG/WebP atau tanpa mengecek skor distorsi minimum.</p>
</details>
<details open><summary><h3>B. Capstone 2: Alat Audit Metadata EXIF dan Sanitasi Privasi</h3></summary>
<p><strong>Catatan:</strong> Membangun utilitas baris perintah untuk memindai, melaporkan, dan membersihkan metadata sensitif dari koleksi gambar tanpa menurunkan kualitas piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengimplementasikan alur pembacaan segmen metadata JPEG/PNG/WebP, pemisahan tag wajib (orientasi dan profil warna) dari tag sensitif (GPS), serta penghapusan lossless.</p>
<h4>Poin bahasan</h4>
<p>Pemindaian marker APP1 (EXIF/XMP) JPEG, chunk eXIf PNG, dan chunk EXIF/XMP WebP; pelaporan keberadaan koordinat GPS, merek kamera, dan timestamp; whitelist tag Orientasi dan ICC Profile; penulisan ulang berkas tanpa re-encode data piksel; pencatatan log audit sebelum dan sesudah (ISO/IEC 10918-1, 1992).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lossless metadata stripping adalah penghapusan blok metadata sensitif tanpa mendekode dan mengodekan ulang data piksel terkompresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase risiko = N_berkas_ber_GPS / N_total_berkas x 100%. Penghematan metadata = sum(ukuran_sebelum - ukuran_sesudah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Utilitas memindai 1.200 foto katalog dan menemukan 216 foto mengandung koordinat GPS EXIF serta 450 foto membawa thumbnail EXIF internal rata-rata 14 KB. Tingkat risiko privasi awal = 216 / 1.200 x 100% = 18,0%. Setelah sanitasi lossless dijalankan sambil mempertahankan profil ICC dan orientasi, seluruh 216 risiko GPS terhapus (0,0%) dan total ruang berkas menyusut 450 x 14 KB = 6.300 KB (sekitar 6,15 MB) tanpa perubahan sedikit pun pada data piksel utama. Latihan: Jika pemindaian 800 foto menemukan 96 foto berisi GPS dan metadata rata-rata yang dibuang sebesar 22 KB per foto pada 500 foto, hitung persentase risiko awal dan total byte yang dihemat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemulihan data forensik atau analisis steganografi tingkat lanjut di dalam piksel.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan Bab 15 mengenai struktur metadata serta Bab 18 mengenai kepatuhan privasi dan keamanan berkas.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus seluruh segmen APP termasuk ICC Profile sehingga warna foto berubah kusam di peramban modern.</p>
</details>
<details open><summary><h3>C. Matriks Keputusan Pemilihan Format: JPEG, PNG, WebP, AVIF, dan HEIC</h3></summary>
<p><strong>Catatan:</strong> Menyajikan panduan perbandingan sistematis agar insinyur dan desainer dapat memilih format paling tepat untuk setiap skenario produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih format gambar terbaik berdasarkan kebutuhan transparansi, kompresi lossy atau lossless, kedalaman warna HDR, dukungan peramban, dan efisiensi ukuran.</p>
<h4>Poin bahasan</h4>
<p>JPEG (kompatibilitas universal 8-bit foto); PNG (lossless grafis tajam, ikon, transparansi, APNG, HDR W3C 2025); WebP (serbaguna web lossy/lossless + alfa + animasi); AVIF (efisiensi tinggi modern, HDR 10/12-bit, bebas royalti); HEIC/HEIF (ekosistem perangkat Apple/mobile, efisiensi tinggi, pertimbangan lisensi HEVC) (RFC 9649, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks keputusan berbobot menghitung skor akhir S_format = sum(w_i x nilai_i) dengan sum(w_i) = 1 untuk membandingkan kandidat format secara transparan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S = w_efisiensi x n_efisiensi + w_kompat x n_kompat + w_kecepatan x n_kecepatan + w_fitur x n_fitur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk situs web berita dengan bobot efisiensi 0,35, kompatibilitas 0,35, kecepatan 0,15, dan fitur HDR/alfa 0,15, skor (skala 1–5): WebP (4, 5, 4, 4) memperoleh S = 1,40 + 1,75 + 0,60 + 0,60 = 4,35; JPEG (2, 5, 5, 1) memperoleh S = 0,70 + 1,75 + 0,75 + 0,15 = 3,35; AVIF (5, 3, 2, 5) memperoleh S = 1,75 + 1,05 + 0,30 + 0,75 = 3,85. Untuk kondisi ini WebP menjadi pilihan utama dengan AVIF sebagai optimasi progresif. Latihan: Hitung skor ulang untuk JPEG, WebP, dan AVIF jika bobot berubah menjadi efisiensi 0,50, kompatibilitas 0,20, kecepatan 0,10, dan fitur 0,20.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format vektor SVG atau format tekstur GPU seperti KTX2/ASTC untuk game 3D.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis seluruh karakteristik format yang diulas dari Bab 3 hingga Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan satu format tunggal secara dogmatis untuk seluruh jenis aset tanpa membedakan foto, logo, tangkapan layar, dan kebutuhan HDR.</p>
</details>
<details open><summary><h3>D. Tren Masa Depan Kompresi Gambar</h3></summary>
<p><strong>Catatan:</strong> Mengamati arah perkembangan teknologi kompresi gambar diam generasi berikutnya dari format hibrida berbasis gelombang hingga kompresi neural.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi peluang serta tantangan adopsi teknologi kompresi gambar baru seperti dukungan HDR luas, progressive lossless upgrade, dan learned compression.</p>
<h4>Poin bahasan</h4>
<p>Adopsi luas HDR gain map pada fotografi mobile dan web; peningkatan kecepatan decoder dan encoder AVIF/HEIF; potensi format berbasis transformasi lanjutan seperti JPEG XL (transcoding lossless JPEG warisan); riset kompresi berbasis jaringan saraf (neural image compression); efisiensi energi pipeline hijau (AOMedia AVIF v1.2.0, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Gain map adalah peta rasio luminansi sekunder yang disematkan di samping gambar SDR sehingga layar HDR dapat merekonstruksi puncak kecerahan tanpa merusak tampilan layar SDR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran berkas SDR+GainMap = ukuran_SDR + ukuran_gain_map.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah foto HDR modern disimpan sebagai JPEG SDR dasar berukuran 920 KB dengan gain map 8-bit berukuran 38 KB (resolusi setengah). Overhead ukuran untuk mendukung tampilan HDR adalah 38 / 920 x 100% = 4,13%. Dibanding menyimpan dua berkas penuh terpisah (920 KB SDR + 1.150 KB HDR = 2.070 KB), pendekatan gain map menghemat (2.070 - 958) / 2.070 = 53,7% ruang simpan. Latihan: Hitung persentase overhead dan penghematan terhadap dua berkas terpisah jika citra SDR 800 KB, gain map 50 KB, dan citra HDR penuh 1.050 KB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas riset arsitektur transformer generatif atau standar kompresi video masa depan VVC/AV2.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan bahasan Bab 14 mengenai ekosistem AVIF/HEIF dan Bab 15 mengenai metadata HDR.</p>
<h4>Kesalahan umum</h4>
<p>Mengadopsi format eksperimental di lingkungan produksi tanpa memverifikasi dukungan decoder bawaan sistem operasi dan peramban mayoritas.</p>
</details>
<details open><summary><h3>E. Katalog Referensi Primer dan Standar Resmi</h3></summary>
<p><strong>Catatan:</strong> Daftar rujukan akademik dan spesifikasi standar resmi yang telah diverifikasi sebagai fondasi seluruh bab dalam Blueprint Buku 27.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa dan penulis memiliki daftar lengkap sumber primer tepercaya untuk mendalami teori, rumus, serta spesifikasi biner JPEG, PNG, WebP, HEIC, dan AVIF.</p>
<h4>Poin bahasan</h4>
<p>(1) Wallace, G. K. (1992). The JPEG Still Picture Compression Standard. IEEE Trans. Consumer Electronics, 38(1), DOI 10.1109/30.125072. (2) ISO/IEC 10918-1 (1992). Digital Compression and Coding of Continuous-Tone Still Images (JPEG / ITU-T Rec. T.81). (3) Sayood, K. (2017). Introduction to Data Compression, ed. ke-5, Morgan Kaufmann/Elsevier, ISBN 978-0-12-809474-7. (4) W3C PNG Third Edition (2025). Portable Network Graphics (PNG) Specification (Third Edition), W3C Recommendation 24 Juni 2025. (5) Deutsch, P. / RFC 1951 (1996). DEFLATE Compressed Data Format Specification version 1.3, IETF RFC 1951. (6) RFC 9649 (2024). WebP Image Format, IETF RFC 9649, November 2024. (7) ISO/IEC 23008-12 (2017). High Efficiency Image File Format (HEIF/HEIC), MPEG-H Part 12, Cor. 1 2020. (8) AOMedia AVIF v1.2.0 (2025). AV1 Image File Format (AVIF) Specification v1.2.0, Alliance for Open Media, 16 Oktober 2025.</p>
<h4>Definisi &amp; notasi</h4>
<p>Standar resmi (ISO/IEC, W3C Recommendation, IETF RFC, AOMedia Specification) adalah dokumen normatif yang mengatur format bit dan perilaku dekoder agar interoperabilitas antarperangkat terjamin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan verifikasi sitasi = jumlah_referensi_primer_terverifikasi / jumlah_target_referensi x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 8 sumber primer terdaftar, 2 sumber terbit pada 1992 (fondasi JPEG: Wallace 1992 dan ISO/IEC 10918-1), 1 sumber pada 1996 (DEFLATE RFC 1951), 2 sumber pada 2017 (teori kompresi Sayood dan standar HEIF/HEIC), 1 sumber pada 2024 (RFC 9649 WebP), dan 2 sumber pada 2025 (W3C PNG Third Edition dan AOMedia AVIF v1.2.0). Rentang pemutakhiran standar mencakup 33 tahun dari 1992 hingga 2025, dengan 3 dari 8 sumber (37,5%) merupakan spesifikasi terkini 2024–2025. Latihan: Kelompokkan ke-8 referensi primer di atas ke dalam tiga kategori yaitu teori dasar, format lossless/klasik, dan format modern, lalu hitung persentase masing-masing kategori.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencantumkan dokumentasi blog informal atau tutorial pihak ketiga yang tidak normatif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan bibliografi resmi untuk seluruh sitasi inline pada Bab 1 hingga Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip spesifikasi usang seperti draf WebP lama sebelum RFC 9649 (2024) atau PNG edisi lama sebelum pembaruan APNG dan HDR pada W3C PNG Third Edition (2025).</p>
</details>
</details>
