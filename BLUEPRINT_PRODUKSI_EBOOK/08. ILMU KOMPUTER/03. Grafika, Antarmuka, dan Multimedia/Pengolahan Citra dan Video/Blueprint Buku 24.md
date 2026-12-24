<h1>Blueprint Buku 24 — Transformasi Citra: Fourier dan Wavelet</h1>
<p>Cabang: Ilmu Komputer — Grafika, Antarmuka, dan Multimedia (Pengolahan Citra dan Video). Buku ini membahas transformasi citra berbasis domain frekuensi dan multiresolusi secara matematis serta terapan, mencakup Transformasi Fourier (DFT 1D/2D dan FFT Cooley-Tukey), Discrete Cosine Transform (DCT) dan kompresi JPEG 8x8, Short-Time Fourier Transform (STFT/Gabor), Continuous Wavelet Transform (CWT), Multiresolution Analysis (MRA), wavelet Haar, Daubechies, Symlets, Coiflets, wavelet biortogonal CDF 5/3 dan 9/7, skema lifting, denoising wavelet, standar JPEG 2000, watermarking domain transformasi, hingga forensik citra digital.</p>
<p>Batas Cakupan Buku: Fokus utama adalah analisis transformasi klasik, kompresi, penyisipan tanda air, dan forensik citra berbasis Fourier, DCT, dan Wavelet. Buku ini tidak membahas arsitektur deep learning seperti CNN, GAN, atau Transformer visi yang tercakup pada seri pembelajaran mendalam terpisah, serta tidak mengulang fondasi sampling, kuantisasi spasial, dan histogram yang sudah dibahas tuntas pada Buku 23.</p>
<p>Konvensi Penulisan: Seluruh uraian menggunakan Bahasa Indonesia baku dengan format angka Indonesia (titik untuk pemisah ribuan dan koma untuk desimal). Setiap subbab memuat contoh perhitungan numerik unik beserta soal latihan kontekstual yang mengacu langsung pada sumber primer terverifikasi.</p>

<h2>Daftar Bab Buku 24</h2>
<p>Bab 1: Peta Transformasi Citra dan Analisis Domain Ganda (6 subbab)</p>
<p>Bab 2: Bilangan Kompleks, Basis Ortogonal, dan Ruang Hilbert Citra (5 subbab)</p>
<p>Bab 3: Transformasi Fourier Diskret 1D (DFT 1D) dan Sifat Fundamentalnya (5 subbab)</p>
<p>Bab 4: Transformasi Fourier Diskret 2D (DFT 2D): Magnitudo, Fase, dan Sifat (5 subbab)</p>
<p>Bab 5: Fast Fourier Transform (FFT) Radix-2 Cooley-Tukey (5 subbab)</p>
<p>Bab 6: Penapisan Domain Frekuensi Lanjutan dan Homomorphic Filtering (5 subbab)</p>
<p>Bab 7: Discrete Cosine Transform (DCT): Formulasi dan Pemadatan Energi (5 subbab)</p>
<p>Bab 8: Arsitektur Kompresi JPEG Berbasis DCT 8x8 (5 subbab)</p>
<p>Bab 9: Kuantisasi, Zig-Zag Scan, RLE, dan Pengodean Entropi pada JPEG (5 subbab)</p>
<p>Bab 10: Keterbatasan Fourier Global dan Windowed Fourier Transform (STFT/Gabor) (5 subbab)</p>
<p>Bab 11: Continuous Wavelet Transform (CWT) dan Analisis Skala-Translasi (5 subbab)</p>
<p>Bab 12: Multiresolution Analysis (MRA) dan Algoritma Mallat (5 subbab)</p>
<p>Bab 13: Wavelet Haar 1D dan 2D: Konstruksi dan Transformasi Citra (5 subbab)</p>
<p>Bab 14: Wavelet Ortogonal Bertumpuan Kompak: Keluarga Daubechies (dbN) (5 subbab)</p>
<p>Bab 15: Wavelet Biortogonal, Ekstensi Simetris, dan Skema Lifting (5 subbab)</p>
<p>Bab 16: DWT 2D Multitingkat dan Dekomposisi Sub-band pada Citra (5 subbab)</p>
<p>Bab 17: Aplikasi Kompresi dan Denoising: Wavelet Thresholding dan JPEG 2000 (5 subbab)</p>
<p>Bab 18: Watermarking Citra Digital di Domain Transformasi (DCT dan DWT) (5 subbab)</p>
<p>Bab 19: Forensik Citra Berbasis Transformasi dan Daftar Pustaka Utama (5 subbab)</p>

<details open>
<summary><h2>Bab 1: Peta Transformasi Citra dan Analisis Domain Ganda</h2></summary>
<p><strong>Catatan:</strong> Memosisikan transformasi Fourier, DCT, dan wavelet di antara domain spasial dan aplikasi modern.</p>
<details open>
<summary><h3>A. Mengapa citra ditransformasi keluar dari domain spasial</h3></summary>
<p>Memahami keunggulan representasi frekuensi dan multiresolusi dibanding nilai piksel mentah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan tujuan pemadatan energi, dekorelasi, dan isolasi pola periodik melalui transformasi citra (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Redundansi spasial antar-piksel, pemisahan komponen frekuensi, representasi jarang (sparse), dan sifat invertibel.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi citra adalah pemetaan linear invertibel yang memproyeksikan matriks intensitas f(x, y) ke ruang basis baru (frekuensi atau skala-ruang) sehingga energi sinyal terkonsentrasi pada sedikit koefisien penting (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Pasangan transformasi maju-balik diskret: T(u, v) = jumlah_x jumlah_y f(x, y) r(x, y, u, v) dan f(x, y) = jumlah_u jumlah_v T(u, v) s(x, y, u, v).</p>
<h4>Contoh & latihan</h4>
<p>Pada blok langit seragam 8x8 berisi nilai 128 di semua piksel, domain spasial menyimpan 64 angka berbeda nol; transformasi DCT mengonsentrasikan 100% energi pada 1 koefisien DC (1.024) dan 63 koefisien AC bernilai 0. Latihan: Tentukan berapa banyak koefisien bernilai nol bila blok 8x8 konstan bernilai 50 ditransformasikan dengan DFT 2D.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas representasi fitur terpelajari menggunakan jaringan saraf tiruan atau autoencoder (dibahas di Buku 12–17).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan fondasi spasial Buku 23 menuju DFT (Bab 3–4), DCT (Bab 7), dan wavelet (Bab 11–16).</p>
<h4>Kesalahan umum</h4>
<p>Mengira transformasi citra otomatis mengompresi ukuran berkas; transformasi hanya mendekorelasi data sebelum tahap kuantisasi dan pengodean entropi.</p>
</details>
<details open>
<summary><h3>B. Perbandingan konseptual Fourier, DCT, dan Wavelet</h3></summary>
<p>Memetakan kekuatan dan kompromi ketiga keluarga transformasi utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih transformasi yang tepat berdasarkan kebutuhan lokalisasi frekuensi, ruang, dan standar kompresi (Mallat, 2009; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Basis kompleks sinusoidal global (DFT), basis kosinus riil blok (DCT), dan basis lokal multiresolusi (DWT).</p>
<h4>Definisi & notasi</h4>
<p>Fourier menguraikan citra memakai gelombang sinusoidal tak terbatas, DCT memakai gelombang kosinus riil berbatas blok dengan pemadatan energi tinggi, sedangkan wavelet memakai fungsi lokal berskala ganda (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Perbandingan keluaran: DFT bernilai kompleks (N x N), DCT bernilai riil (blok 8x8 atau N x N), DWT bernilai riil multitingkat dengan sub-band LL, LH, HL, HH.</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 512 x 512 (262.144 piksel), ketiga transformasi invertibel ini tetap menghasilkan tepat 262.144 koefisien (untuk DFT bernilai kompleks, pasangan simetri konjugat tetap menyimpan 262.144 derajat kebebasan riil). Latihan: Sebutkan transformasi mana yang paling sesuai bila tujuan utama adalah mengisolasi satu pola garis sinusoidal periodik di seluruh citra.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan berfokus pada transformasi klasik ortogonal/biortogonal, belum mencakup curvelet atau ridgelet.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kompas arsitektur untuk memilih bab teknis di sepanjang Buku 24.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan wavelet selalu lebih baik dari DCT pada semua kasus tanpa mempertimbangkan biaya memori dan dukungan perangkat keras JPEG.</p>
</details>
<details open>
<summary><h3>C. Sifat keterpisahan (separabilitas) dan transformasi matriks 2D</h3></summary>
<p>Mengubah transformasi 2D berbiaya tinggi menjadi perkalian matriks baris dan kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyatakan transformasi 2D separabel dalam bentuk matriks F = A f B^T dan menghitung penghematan operasinya (Gonzalez & Woods, 2018; Ahmed et al., 1974).</p>
<h4>Poin bahasan</h4>
<p>Kernel separabel, faktorisasi lintasan baris lalu kolom, serta pengurangan kompleksitas dari O(N^4) menjadi O(N^3) langsung.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi 2D bersifat separabel apabila kernel transformasinya dapat difaktorkan menjadi hasil kali dua fungsi 1D masing-masing pada sumbu horizontal dan vertikal (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jika matriks basis 1D berukuran N x N adalah A, transformasi 2D matriks citra f adalah T = A f A^T dan inversnya (untuk A uniter) adalah f = A^* T A^*T.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 x 256, transformasi langsung non-separabel memerlukan N^4 = 4.294.967.296 operasi perkalian. Dengan separabilitas dua lintasan 1D, biayanya turun menjadi 2 x N^3 = 33.554.432 operasi (hemat 128 kali lipat). Latihan: Hitung penghematan faktor operasi separabilitas 1D pada citra berukuran 64 x 64.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk kernel separabel seperti DFT, DCT, dan DWT tensor-product; transformasi non-separabel seperti radon atau curvelet memerlukan algoritma berbeda.</p>
<h4>Keterkaitan</h4>
<p>Mendasari implementasi cepat FFT 2D (Bab 5), DCT 8x8 (Bab 7), dan DWT 2D (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Melakukan perkalian matriks pada arah yang sama dua kali (misalnya baris lalu baris) alih-alih baris lalu kolom.</p>
</details>
<details open>
<summary><h3>D. Kekekalan energi (Teorema Parseval) dalam transformasi ortogonal</h3></summary>
<p>Menjamin total energi sinyal tidak hilang maupun bertambah akibat rotasi basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi kekekalan energi L2 pada transformasi uniter/ortonormal untuk kontrol kesalahan kuantisasi (Mallat, 2009; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Norma L2 citra, jumlah kuadrat magnitudo koefisien, serta dampak langsung galat kuantisasi terhadap MSE spasial.</p>
<h4>Definisi & notasi</h4>
<p>Teorema Parseval menyatakan bahwa transformasi ortonormal menjaga jumlah kuadrat nilai sinyal tetap sama antara domain spasial dan domain transformasi (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>jumlah_x jumlah_y |f(x, y)|^2 = jumlah_u jumlah_v |T(u, v)|^2 (pada konvensi DFT tidak ternormalisasi, sisi kanan dibagi M x N).</p>
<h4>Contoh & latihan</h4>
<p>Untuk vektor 1D f = [3, 4], energinya 3^2 + 4^2 = 25. Transformasi Haar ortonormal menghasilkan [(3+4)/sqrt(2), (3-4)/sqrt(2)] = [4,9497, -0,7071], yang jumlah kuadratnya 24,5 + 0,5 = 25,0 tepat. Latihan: Verifikasi kekekalan energi Haar ortonormal untuk vektor f = [6, 2].</p>
<h4>Batas Cakupan</h4>
<p>Pada transformasi biortogonal (seperti CDF 9/7 di JPEG 2000), energi tidak kekal secara eksak melainkan terikat oleh konstanta stabilitas bingkai (frame bounds).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi distorsi kuantisasi DCT di Bab 9 dan thresholding wavelet di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan energi domain spasial dengan energi DFT mentah tanpa membagi faktor skala N atau M x N.</p>
</details>
<details open>
<summary><h3>E. Tinjauan aplikasi utama: kompresi, watermark, dan forensik</h3></summary>
<p>Menghubungkan teori transformasi dengan tiga penerapan industri utama pada buku ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan karakteristik domain transformasi ke kebutuhan kompresi, watermarking, dan forensik citra (Taubman & Marcellin, 2002; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pembuangan frekuensi tinggi tak terlihat (kompresi), penyisipan sinyal tahan kompresi (watermark), dan anomali spektral/blok (forensik).</p>
<h4>Definisi & notasi</h4>
<p>Domain transformasi mempermudah manipulasi terarah: kompresi membuang koefisien kecil, watermarking menyisipkan bit di pita menengah, dan forensik mencari jejak manipulasi pada spektrum maupun kisi blok (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Rasio kompresi CR = ukuran_asli / ukuran_terkompresi, dan laju bit bpp = (ukuran_terkompresi_bit) / (M x N).</p>
<h4>Contoh & latihan</h4>
<p>Citra grayscale 8-bit 1.024 x 1.024 berukuran 1.048.576 byte yang dikompresi JPEG menjadi 65.536 byte memiliki rasio CR = 16 : 1 dan laju bit 0,5 bpp. Latihan: Hitung rasio kompresi dan bpp bila citra RGB 24-bit 512 x 512 dikompresi menjadi 98.304 byte.</p>
<h4>Batas Cakupan</h4>
<p>Aplikasi pendeteksian manipulasi berbasis deep learning berada di luar cakupan Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Diuraikan tuntas pada Bab 8–9 (JPEG), Bab 17 (JPEG 2000), Bab 18 (watermarking), dan Bab 19 (forensik).</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan watermark di pita frekuensi paling tinggi karena akan langsung terhapus oleh kompresi JPEG ringan.</p>
</details>
<details open>
<summary><h3>F. Batas cakupan buku dan transisi dari Buku 23</h3></summary>
<p>Menegaskan kesinambungan dari dasar pengolahan citra Buku 23 tanpa mengulang atau melompat ke deep learning.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan topik prasyarat Buku 23, inti transformasi Buku 24, dan topik lanjutan di luar buku ini (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Prasyarat sampling/histogram/DFT pengantar (Buku 23), pendalaman teori transformasi & aplikasi (Buku 24), eksklusi deep learning (Buku 12–17).</p>
<h4>Definisi & notasi</h4>
<p>Buku 24 memperdalam aspek matematis, algoritmik, dan aplikasi transformasi citra (FFT, DCT, JPEG, CWT, MRA, DWT, JPEG 2000, watermarking, forensik) di atas fondasi spasial Buku 23 (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Cakupan berjenjang: Buku 23 (Spasial & Pengantar DFT) -> Buku 24 (Fourier Lanjut, DCT, Wavelet, Kompresi/Watermark/Forensik) -> Rumpun Deep Learning (Buku 12–17).</p>
<h4>Contoh & latihan</h4>
<p>Jika Buku 23 memperkenalkan fungsi transfer Gaussian low-pass sederhana pada DFT, Buku 24 membahas algoritma Cooley-Tukey radix-2, homomorphic filtering, serta kompresi multiresolusi JPEG 2000. Latihan: Tentukan apakah topik deteksi manipulasi duplikat JPEG double-compression termasuk cakupan Buku 23, Buku 24, atau Buku 12–17.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelatihan CNN, Vision Transformer, atau GAN untuk restorasi maupun forensik citra.</p>
<h4>Keterkaitan</h4>
<p>Menyambung langsung penutupan Buku 23 Bab 20.D dan membuka jalan ke seluruh isi Bab 2–19 Buku 24.</p>
<h4>Kesalahan umum</h4>
<p>Mengulang kembali penjelasan dasar sampling Nyquist dan histogram equalization yang sudah tuntas dibahas di Buku 23.</p>
</details>
</details>

<details open>
<summary><h2>Bab 2: Bilangan Kompleks, Basis Ortogonal, dan Ruang Hilbert Citra</h2></summary>
<p><strong>Catatan:</strong> Menyediakan bahasa aljabar linear dan ruang fungsi yang dibutuhkan seluruh transformasi citra.</p>
<details open>
<summary><h3>A. Bilangan kompleks, rumus Euler, dan representasi polar</h3></summary>
<p>Mengaitkan amplitudo dan fase gelombang dengan eksponensial kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi bilangan kompleks antara bentuk Kartesian dan polar serta menerapkan rumus Euler pada DFT (Gonzalez & Woods, 2018; Cooley & Tukey, 1965).</p>
<h4>Poin bahasan</h4>
<p>Bagian riil dan imajiner, magnitudo |z|, sudut fase arg(z), konjugat kompleks z^*, dan identitas exp(j theta).</p>
<h4>Definisi & notasi</h4>
<p>Rumus Euler menghubungkan eksponensial imajiner dengan kombinasi linear kosinus dan sinus, menjadikannya representasi paling ringkas untuk gelombang harmonik dalam transformasi Fourier (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>z = a + jb = |z| exp(j theta), dengan |z| = sqrt(a^2 + b^2), theta = atan2(b, a), dan exp(j theta) = cos(theta) + j sin(theta).</p>
<h4>Contoh & latihan</h4>
<p>Untuk z = 3 + 4j, magnitudo |z| = sqrt(9 + 16) = 5 dan sudut fase atan2(4, 3) = 53,13 derajat (0,9273 rad). Konjugatnya z^* = 3 - 4j memiliki |z^*| = 5 dan fase -53,13 derajat. Latihan: Ubah z = -1 + j ke dalam bentuk polar (magnitudo dan sudut fase dalam derajat).</p>
<h4>Batas Cakupan</h4>
<p>Hanya meninjau sifat aljabar kompleks yang relevan untuk pemrosesan sinyal diskret 1D dan 2D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan akar satuan W_N pada DFT (Bab 3) dan FFT (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Memakai arctan(b/a) biasa tanpa memperhatikan kuadran sehingga sudut bilangan di kuadran II dan III salah sebesar 180 derajat.</p>
</details>
<details open>
<summary><h3>B. Hasil kali dalam (inner product) dan ortogonalitas sinyal</h3></summary>
<p>Mengukur kesamaan proyeksi antara citra dan vektor basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung hasil kali dalam kompleks dan menguji apakah dua fungsi basis saling ortogonal (Mallat, 2009; Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Definisi inner product Hermitian, sifat ortogonal <u, v> = 0, normalisasi unit ||u|| = 1, dan proyeksi koefisien.</p>
<h4>Definisi & notasi</h4>
<p>Dua vektor sinyal u dan v disebut ortogonal apabila hasil kali dalam keduanya bernilai nol; mereka disebut ortonormal bila sekaligus memiliki norma unit sama dengan satu (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p><u, v> = jumlah_n u[n] v^*[n]. Jika (e_k) basis ortonormal, maka setiap sinyal x dapat direkonstruksi sebagai x = jumlah_k <x, e_k> e_k.</p>
<h4>Contoh & latihan</h4>
<p>Untuk dua vektor basis DCT 1D N=2, e_0 = [1/sqrt(2), 1/sqrt(2)] dan e_1 = [1/sqrt(2), -1/sqrt(2)], hasil kali dalamnya <e_0, e_1> = 0,5 - 0,5 = 0 (ortogonal) dan ||e_0|| = 1 (ortonormal). Latihan: Ujilah apakah vektor u = [1, 1, -1, -1] dan v = [1, -1, -1, 1] saling ortogonal.</p>
<h4>Batas Cakupan</h4>
<p>Konsep dibatasi pada ruang dimensi hingga dan L2 diskret untuk citra digital.</p>
<h4>Keterkaitan</h4>
<p>Mendasari ortogonalitas basis DFT (Bab 3), DCT (Bab 7), Haar (Bab 13), dan Daubechies (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengambil konjugat kompleks pada argumen kedua saat menghitung hasil kali dalam sinyal bernilai kompleks.</p>
</details>
<details open>
<summary><h3>C. Matriks uniter dan inversi transformasi tanpa komputasi matriks invers</h3></summary>
<p>Memanfaatkan sifat transpose konjugat untuk rekonstruksi balik yang cepat dan stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan sifat U^* U = I pada matriks transformasi ortonormal dan menghitung invers transformasi (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Transpose konjugat (Hermitian), stabilitas numerik (condition number = 1), serta inversi eksak tanpa eliminasi Gauss.</p>
<h4>Definisi & notasi</h4>
<p>Matriks kompleks persegi U disebut uniter apabila inversnya persis sama dengan transpose konjugatnya, U^(-1) = U^*, sehingga setiap baris dan kolom membentuk basis ortonormal (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jika y = U x dengan U^* U = I, maka x = U^* y. Pada kasus matriks riil ortogonal Q, Q^(-1) = Q^T.</p>
<h4>Contoh & latihan</h4>
<p>Matriks Haar 2x2 ternormalisasi H = (1/sqrt(2)) [[1, 1], [1, -1]] bersifat simetris dan ortogonal: H^T H = (1/2) [[2, 0], [0, 2]] = I, sehingga transformasi maju dan inversnya sama. Latihan: Tunjukkan bahwa matriks transformasi dengan baris [0,6, 0,8] dan [-0,8, 0,6] memenuhi Q^T Q = I.</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku untuk basis biortogonal seperti CDF 5/3 atau 9/7 yang memerlukan pasangan matriks dual berbeda saat rekonstruksi.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan transformasi balik IDFT (Bab 4), IDCT (Bab 7), dan IDWT ortogonal (Bab 13–14).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung invers numerik memakai fungsi inv() umum pada matriks transformasi ortogonal padahal cukup melakukan transpose atau konjugat transpose.</p>
</details>
<details open>
<summary><h3>D. Konsep ruang Hilbert L2 dan penguraian energi bertingkat</h3></summary>
<p>Menyiapkan kerangka matematis untuk analisis multiresolusi wavelet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan arti aproksimasi terbaik dalam norma L2 melalui proyeksi ortogonal pada subruang (Daubechies, 1992; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Ruang sinyal berenergi hingga L2, subruang bersarang V_j, komplemen ortogonal W_j, serta proyeksi aproksimasi optimal.</p>
<h4>Definisi & notasi</h4>
<p>Ruang Hilbert L2(R) adalah ruang vektor fungsi berenergi hingga yang dilengkapi hasil kali dalam lengkap, tempat seluruh deret Fourier dan basis wavelet ortonormal dibangun secara kokoh (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>Sinyal f diuraikan ke aproksimasi dalam V_j ditambah detail dalam W_j: V_(j-1) = V_j (jumlah langsung ortogonal) W_j.</p>
<h4>Contoh & latihan</h4>
<p>Jika energi total sinyal adalah 100 dan proyeksinya pada subruang aproksimasi V_1 bernilai 84, maka energi sinyal detail pada komplemen ortogonal W_1 adalah tepat 100 - 84 = 16. Latihan: Jika energi total citra 500 dan 92% berada di subruang aproksimasi, hitung energi yang tersisa di subruang detail.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan difokuskan pada intuisi geometris proyeksi dan konservasi energi tanpa bukti analisis fungsional berat.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat konseptual langsung bagi MRA Mallat pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan sinyal dapat direkonstruksi sempurna hanya dari subruang V_j setelah proyeksi membuang W_j.</p>
</details>
<details open>
<summary><h3>E. Pemadatan energi (energy compaction) dan ketaksamaan Cauchy-Schwarz</h3></summary>
<p>Mengukur seberapa efisien suatu basis memampatkan informasi citra ke sedikit koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memahami peran korelasi sinyal dalam pengumpulan energi pada koefisien frekuensi rendah (Taubman & Marcellin, 2002; Ahmed et al., 1974).</p>
<h4>Poin bahasan</h4>
<p>Ketaksamaan Cauchy-Schwarz, batas maksimum proyeksi, dan indeks coding gain transformasi.</p>
<h4>Definisi & notasi</h4>
<p>Pemadatan energi mengukur kemampuan suatu transformasi memusatkan sebagian besar varians sinyal ke segelintir koefisien berenergi besar sehingga koefisien sisanya aman dikuantisasi kasar atau diabaikan (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Ketaksamaan Cauchy-Schwarz: |<x, e_k>| <= ||x|| ||e_k||, dengan kesamaan hanya bila x sejajar dengan basis e_k.</p>
<h4>Contoh & latihan</h4>
<p>Untuk sinyal lokal [10, 10, 10, 10], proyeksi pada e_0 = [0,5, 0,5, 0,5, 0,5] menghasilkan 20 (energi 400 dari total 400, yaitu 100% pemadatan energi di 1 koefisien). Latihan: Hitung persentase energi yang terkonsentrasi pada koefisien pertama bila sinyal [8, 8, 8, 12] diproyeksikan ke e_0 = [0,5, 0,5, 0,5, 0,5].</p>
<h4>Batas Cakupan</h4>
<p>Optimalitas pemadatan energi global teoretis dicapai Karhunen-Loeve Transform (KLT) yang bergantung data; DCT mendekati KLT untuk sinyal berkorelasi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Mendasari keunggulan DCT dalam kompresi JPEG (Bab 7–8) dan DWT dalam JPEG 2000 (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap koefisien berenergi kecil selalu tidak mengandung informasi visual tepi penting.</p>
</details>
</details>

<details open>
<summary><h2>Bab 3: Transformasi Fourier Diskret 1D (DFT 1D) dan Sifat Fundamentalnya</h2></summary>
<p><strong>Catatan:</strong> Membedah blok penyusun 1D sebelum melangkah ke DFT 2D dan algoritma cepat FFT.</p>
<details open>
<summary><h3>A. Formulasi DFT 1D dan IDFT serta akar satuan kompleks</h3></summary>
<p>Menulis definisi penjumlahan DFT dan faktor putar (twiddle factor) W_N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung koefisien DFT 1D dan merekonstruksi kembali sinyal memakai IDFT untuk N kecil (Gonzalez & Woods, 2018; Cooley & Tukey, 1965).</p>
<h4>Poin bahasan</h4>
<p>Faktor putar W_N = exp(-j 2 pi / N), komponen DC X[0], indeks frekuensi k, dan konvensi normalisasi 1/N.</p>
<h4>Definisi & notasi</h4>
<p>DFT 1D memetakan barisan diskret panjang N menjadi N koefisien frekuensi kompleks yang mengukur amplitudo dan fase harmonik ke-k dalam jendela panjang N (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>X[k] = jumlah_(n=0)^(N-1) x[n] W_N^(kn), dengan W_N = exp(-j 2 pi / N). IDFT: x[n] = (1/N) jumlah_(k=0)^(N-1) X[k] W_N^(-kn).</p>
<h4>Contoh & latihan</h4>
<p>Untuk x = [1, 0, 1, 0] (N = 4): X[0] = 2, X[1] = 1 - j0 + (-1) - j0 = 0, X[2] = 1 + 0 + 1 + 0 = 2, X[3] = 0. Semua energi tepat berada di DC (k=0) dan frekuensi Nyquist (k=2). Latihan: Hitung keempat koefisien DFT 1D untuk barisan x = [2, 2, 2, 2] (N = 4).</p>
<h4>Batas Cakupan</h4>
<p>DFT mengasumsikan sinyal bersifat periodik dengan periode N, yang memunculkan kebocoran spektral bila ujung awal dan akhir tidak tersambung mulus.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi langsung bagi DFT 2D (Bab 4) dan faktorisasi FFT radix-2 (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor 1/N saat melakukan IDFT sehingga amplitudo sinyal hasil rekonstruksi membesar N kali lipat.</p>
</details>
<details open>
<summary><h3>B. Simetri konjugat Hermitian untuk sinyal bernilai riil</h3></summary>
<p>Memangkas setengah ruang penyimpanan dan komputasi spektrum sinyal riil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan sifat X[N - k] = X^*[k] dan memakainya untuk mengenali redundansi spektrum riil (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Bagian riil simetris genap, bagian imajiner simetris ganjil, magnitudo simetris, serta nilai riil murni pada k=0 dan k=N/2.</p>
<h4>Definisi & notasi</h4>
<p>Untuk setiap barisan input bernilai riil, separuh atas spektrum DFT merupakan cerminan konjugat kompleks dari separuh bawahnya (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jika x[n] riil, maka X[N - k] = X^*[k], sehingga |X[N - k]| = |X[k]| dan fase(X[N - k]) = -fase(X[k]).</p>
<h4>Contoh & latihan</h4>
<p>Pada DFT panjang N = 8 dari sinyal riil, bila X[2] = 3 - 4j, maka X[6] = X[8 - 2] wajib bernilai 3 + 4j (magnitudo sama-sama 5, fase berlawanan tanda). Latihan: Jika X[1] = -2 + 5j pada DFT panjang N = 16 dari sinyal riil, tentukan nilai X[15].</p>
<h4>Batas Cakupan</h4>
<p>Simetri Hermitian hilang apabila sinyal masukan memiliki komponen imajiner tak nol.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan simetri titik puncak spektrum DFT 2D pada Bab 4 dan notch filter di Buku 23.</p>
<h4>Kesalahan umum</h4>
<p>Memodifikasi satu titik frekuensi X[k] tanpa memodifikasi pasangannya X[N - k], sehingga hasil IDFT memiliki bagian imajiner besar.</p>
</details>
<details open>
<summary><h3>C. Pergeseran waktu/ruang, linearitas, dan penskalaan</h3></summary>
<p>Melihat bagaimana translasi sinyal hanya memengaruhi fase spektrum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung perubahan fase spektral akibat pergeseran melingkar sinyal dan memanfaatkan sifat linearitas DFT (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Invariansi magnitudo terhadap geseran melingkar, putaran fase linear, serta superposisi sinyal.</p>
<h4>Definisi & notasi</h4>
<p>Menggeser sinyal secara melingkar sejauh n_0 sampel tidak mengubah magnitudo spektrum DFT sama sekali, melainkan hanya memutar sudut fase sebesar sudut linear terhadap indeks frekuensi k (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jika y[n] = x[(n - n_0) mod N], maka Y[k] = X[k] exp(-j 2 pi k n_0 / N), dan |Y[k]| = |X[k]|.</p>
<h4>Contoh & latihan</h4>
<p>Pada N = 8, menggeser sinyal ke kanan sejauh n_0 = 2 memutar fase frekuensi k = 1 sebesar -2 pi (1)(2) / 8 = -pi/2 (-90 derajat), sementara magnitudo |Y[1]| tetap sama dengan |X[1]|. Latihan: Hitung pergeseran fase dalam derajat untuk frekuensi k = 3 bila sinyal N = 12 digeser sejauh n_0 = 2.</p>
<h4>Batas Cakupan</h4>
<p>Sifat ini berlaku eksak untuk geseran melingkar (modulo N); geseran linear pada sinyal non-periodik memicu efek pemotongan batas.</p>
<h4>Keterkaitan</h4>
<p>Mendukung teknik pemusatan spektrum fftshift pada Bab 4 dan korelasi fase untuk registrasi/forensik citra.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap magnitudo spektrum dua citra yang berbeda posisi objeknya akan berubah drastis meski isi periodiknya sama.</p>
</details>
<details open>
<summary><h3>D. Kebocoran spektral (spectral leakage) dan fungsi windowing</h3></summary>
<p>Menangani diskontinuitas ujung sinyal akibat panjang jendela yang bukan kelipatan periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendiagnosis penyebab penyebaran energi ke bin frekuensi tetangga dan meredamnya dengan jendela Hann/Hamming (Mallat, 2009; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Jendela persegi (rectangular) implisit, sidelobe sinc, fungsi jendela Hann/Hamming, dan trade-off lebar mainlobe vs tinggi sidelobe.</p>
<h4>Definisi & notasi</h4>
<p>Kebocoran spektral terjadi ketika gelombang sinusoidal di dalam jendela DFT tidak membentuk jumlah siklus bulat sehingga lompatan di batas periodik menyebarkan energi ke seluruh bin frekuensi lain (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Jendela Hann panjang N: w[n] = 0,5 x (1 - cos(2 pi n / (N - 1))) untuk 0 <= n <= N - 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada N = 11 sampel, nilai bobot jendela Hann di kedua ujung (n = 0 dan n = 10) adalah 0,0, sedangkan tepat di tengah (n = 5) bernilai 0,5 x (1 - cos(pi)) = 1,0 sehingga diskontinuitas tepi hilang. Latihan: Hitung nilai bobot jendela Hann pada posisi n = 2 apabila panjang jendela N = 9.</p>
<h4>Batas Cakupan</h4>
<p>Windowing memperlebar puncak utama (mengurangi resolusi frekuensi antar-dua gelombang yang sangat berdekatan).</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan utama mengapa DCT (ekstensi genap simetris, Bab 7) memiliki kebocoran lebih rendah daripada DFT pada blok citra 8x8.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan sinyal dengan jendela Hann lalu membandingkan amplitudo puncaknya langsung tanpa koreksi gain rata-rata jendela.</p>
</details>
<details open>
<summary><h3>E. Zero-padding untuk interpolasi spektral vs resolusi sejati</h3></summary>
<p>Membedakan perapatan kisi tampilan frekuensi dari peningkatan daya pisah dua frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jarak antar-bin frekuensi setelah zero-padding dan menghindari salah tafsir resolusi sejati (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Jarak bin Delta f = f_s / N_pad, resolusi fisik tetap ditentukan oleh panjang data asli N, serta manfaat panjang pangkat dua untuk FFT.</p>
<h4>Definisi & notasi</h4>
<p>Zero-padding menambahkan angka nol di akhir sinyal untuk memperhalus kisi sampling DFT dan memenuhi panjang pangkat dua bagi FFT, namun tidak menambah informasi resolusi frekuensi baru (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Jika panjang asli N diperluas ke N_pad dengan nol, jarak antar-bin tampilan menjadi f_s / N_pad, tetapi lebar mainlobe tetap sebanding dengan f_s / N.</p>
<h4>Contoh & latihan</h4>
<p>Sinyal asli N = 64 sampel pada laju f_s = 640 Hz memiliki jarak bin 10 Hz. Setelah zero-padding ke N_pad = 256, jarak bin menyusut menjadi 2,5 Hz (interpolasi 4 kali lebih halus), namun dua gelombang yang berjarak 4 Hz tetap tidak dapat dipisahkan secara fisik. Latihan: Hitung jarak bin baru apabila sinyal N = 128 pada f_s = 1.024 Hz dipadding hingga N_pad = 512.</p>
<h4>Batas Cakupan</h4>
<p>Zero-padding tidak menggantikan kebutuhan perekaman data yang lebih panjang untuk resolusi spektral tinggi.</p>
<h4>Keterkaitan</h4>
<p>Dipakai juga untuk mencegah konvolusi melingkar pada teorema konvolusi FFT 2D (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Mengira zero-padding 4 kali lipat meningkatkan ketajaman pemisahan dua puncak frekuensi yang bertindihan.</p>
</details>
</details>

<details open>
<summary><h2>Bab 4: Transformasi Fourier Diskret 2D (DFT 2D): Magnitudo, Fase, dan Sifat</h2></summary>
<p><strong>Catatan:</strong> Memperluas analisis Fourier ke matriks citra 2D dengan penekanan pada peran kritis fase.</p>
<details open>
<summary><h3>A. Formulasi DFT 2D dan visualisasi spektrum terpusat</h3></summary>
<p>Menerjemahkan rumus DFT 2D menjadi frekuensi spasial horizontal dan vertikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung pasangan DFT/IDFT 2D serta menafsirkan frekuensi spasial (u, v) dan pusat DC (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Pasangan indeks (u, v), komponen DC F(0, 0) = M x N x rata-rata citra, pemusatan kuadran dengan perkalian (-1)^(x+y) atau fftshift, serta skala log.</p>
<h4>Definisi & notasi</h4>
<p>DFT 2D menguraikan citra M x N ke dalam penjumlahan gelombang bidang sinusoidal 2D yang memiliki arah dan kerapatan garis tertentu sesuai pasangan indeks (u, v) (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>F(0, 0) = jumlah_x jumlah_y f(x, y) = M x N x rata_rata(f). Pemusatan dilakukan dengan g(x, y) = f(x, y) x (-1)^(x+y) sebelum DFT.</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 256 x 256 dengan rata-rata intensitas 110, komponen DC bernilai F(0, 0) = 65.536 x 110 = 7.208.960. Tanpa skala logaritmik log(1 + |F|), nilai besar ini membuat semua frekuensi lain tampak hitam. Latihan: Hitung nilai komponen DC F(0, 0) untuk citra 128 x 128 dengan intensitas rata-rata 85.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang seluruh dasar filter low-pass/high-pass pengantar yang sudah ada di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan DFT 1D (Bab 3) dan diterapkan dalam algoritma FFT 2D (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan log(|F|) langsung tanpa menambahkan 1 sehingga bin bernilai nol menghasilkan minus tak terhingga.</p>
</details>
<details open>
<summary><h3>B. Eksperimen klasik dominasi fase atas magnitudo</h3></summary>
<p>Membuktikan mengapa struktur tepi dan bentuk objek tersimpan di fase spektral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan hasil pertukaran fase dan magnitudo antara dua citra berbeda (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Dekomposisi polar |F(u, v)| exp(j phi(u, v)), pertukaran spektrum antar-dua citra, serta sifat struktur tepi di fase.</p>
<h4>Definisi & notasi</h4>
<p>Magnitudo DFT 2D menyimpan distribusi energi global per frekuensi, sedangkan fase menyimpan posisi relatif seluruh gelombang sehingga menentukan lokasi tepi dan bentuk objek yang dikenali mata (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Sintesis hibrida: F_hibrida(u, v) = |F_A(u, v)| x exp(j phi_B(u, v)), lalu f_hibrida = IDFT(F_hibrida).</p>
<h4>Contoh & latihan</h4>
<p>Jika magnitudo foto wajah (A) dipasangkan dengan fase foto bangunan (B), citra hasil rekonstruksi f_hibrida tetap jelas dikenali sebagai struktur garis bangunan (B) dengan kontras kabur menyerupai energi (A). Latihan: Sebutkan struktur visual mana (A atau B) yang mendominasi hasil IDFT dari |F_B| exp(j phi_A).</p>
<h4>Batas Cakupan</h4>
<p>Penjelasan berfokus pada rekonstruksi global Fourier; fase tidak memiliki arti lokal sederhana tanpa jendela STFT atau wavelet.</p>
<h4>Keterkaitan</h4>
<p>Mendasari teknik registrasi citra berbasis korelasi fase dan watermarking fase pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Membuang informasi fase dan menyimpan hanya spektrum magnitudo saat membangun representasi citra yang perlu direkonstruksi.</p>
</details>
<details open>
<summary><h3>C. Sifat rotasi dan penskalaan pada DFT 2D</h3></summary>
<p>Menghubungkan perubahan geometri spasial dengan geometri spektrum frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memprediksi arah rotasi dan pelebaran spektrum ketika citra diputar atau diperkecil (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Rotasi spasial sebesar theta merotasi spektrum sebesar theta, serta penskalaan spasial faktor a menskalakan frekuensi faktor 1/a.</p>
<h4>Definisi & notasi</h4>
<p>Apabila citra spasial diputar sebesar sudut theta, spektrum DFT 2D ikut berputar sebesar sudut theta yang sama; memperbesar ukuran objek sebesar faktor a memadatkan spektrumnya sebesar faktor 1/a (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Penskalaan: f(a x, b y) bertransformasi ke (1 / |a b|) F(u/a, v/b).</p>
<h4>Contoh & latihan</h4>
<p>Memperbesar citra garis pagar dua kali lipat (a = 2, jarak garis menjadi lebih renggang) memindahkan puncak energi spektrumnya mendekati pusat DC menjadi setengah jarak semula (0,5 kali). Latihan: Jika sebuah tekstur garis miring 30 derajat diputar 45 derajat berlawanan arah jarum jam, pada sudut berapa orientasi pita energinya di spektrum DFT 2D?</p>
<h4>Batas Cakupan</h4>
<p>Rotasi pada kisi piksel diskret memerlukan interpolasi yang sedikit memperkenalkan energi bocor di luar sumbu rotasi ideal.</p>
<h4>Keterkaitan</h4>
<p>Bermanfaat untuk deteksi rotasi dokumen dan forensik manipulasi penskalaan pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengira memperbesar jarak antar-garis di domain spasial menggeser puncak spektrum lebih jauh dari pusat DC.</p>
</details>
<details open>
<summary><h3>D. Simetri konjugat 2D dan sifat periodisitas kuadran</h3></summary>
<p>Memahami pencerminan spektrum melintasi titik asal pusat DC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan posisi titik simetris konjugat pada bidang 2D dan memanfaatkan sifat tersebut saat merancang filter (Gonzalez & Woods, 2018; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Pencerminan titik asal F(u, v) = F^*(-u, -v), periodisitas modulo M dan N, serta efisiensi penyimpanan setengah bidang.</p>
<h4>Definisi & notasi</h4>
<p>Untuk citra bernilai riil, nilai DFT 2D pada koordinat frekuensi (u, v) merupakan konjugat kompleks dari nilai pada koordinat berlawanan (-u, -v) modulo dimensi citra (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>F(u, v) = F^*((M - u) mod M, (N - v) mod N).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 x 256 tanpa fftshift, nilai koefisien di (20, 35) selalu berpasangan konjugat dengan koordinat (256 - 20, 256 - 35) = (236, 221). Latihan: Tentukan koordinat pasangan simetris konjugat untuk titik frekuensi (15, 42) pada citra 128 x 128 tanpa fftshift.</p>
<h4>Batas Cakupan</h4>
<p>Bentuk simetri sederhana terhadap titik asal berlaku setelah pemusatan spektrum dengan DC di tengah.</p>
<h4>Keterkaitan</h4>
<p>Menjamin desain filter frekuensi riil dan notch filter simetris pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang filter notch hanya pada satu titik (+u, +v) tanpa titik cerminan (-u, -v) sehingga keluaran IDFT tidak riil.</p>
</details>
<details open>
<summary><h3>E. Pengukuran distribusi energi spektral radial dan angular</h3></summary>
<p>Merangkum karakteristik tekstur citra memakai cincin dan baji spektral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung rasio energi frekuensi rendah terhadap total energi spektrum untuk analisis tekstur dan blur (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Cincin konsentris radius R, profil energi radial E(r), profil orientasi baji theta, dan indikator ketajaman spektral.</p>
<h4>Definisi & notasi</h4>
<p>Integrasi energi |F(u, v)|^2 di dalam cincin berjari-jari r merangkum seberapa kuat komponen frekuensi skala tertentu, sedangkan integrasi baji sudut mendeteksi arah dominan tekstur (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Persentase energi dalam radius R: E_R = 100% x (jumlah_(D<=R) |F(u, v)|^2) / (jumlah_semua |F(u, v)|^2).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra alami berresolusi 512 x 512, sering kali lebih dari 95% total energi terkonsentrasi pada radius R <= 32 piksel di sekitar pusat DC; sisa 5% di luar radius tersebut menyimpan detail tepi halus. Latihan: Jika total energi spektrum adalah 400 juta dan energi dalam radius R = 16 adalah 360 juta, hitung persentase energi di luar radius R = 16.</p>
<h4>Batas Cakupan</h4>
<p>Profil radial tidak menangkap lokasi spasial fitur tekstur yang berubah dari satu wilayah gambar ke wilayah lain.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani analisis spektral menuju STFT (Bab 10) dan deteksi blur/manipulasi pada forensik Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung rasio energi memakai magnitudo |F| alih-alih kuadrat magnitudo |F|^2.</p>
</details>
</details>

<details open>
<summary><h2>Bab 5: Fast Fourier Transform (FFT) Radix-2 Cooley-Tukey</h2></summary>
<p><strong>Catatan:</strong> Memahami terobosan algoritmik yang membuat pengolahan frekuensi citra layak secara waktu nyata.</p>
<details open>
<summary><h3>A. Prinsip bagi-dan-taklukkan (divide and conquer) Cooley-Tukey</h3></summary>
<p>Memecah DFT panjang N menjadi dua DFT panjang N/2 secara rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan pemisahan suku indeks genap dan ganjil pada algoritma Cooley-Tukey decimation-in-time (Cooley & Tukey, 1965; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan E[k] (indeks genap) dan O[k] (indeks ganjil), sifat periodisitas W_N^(k+N/2) = -W_N^k, dan pohon rekursi.</p>
<h4>Definisi & notasi</h4>
<p>Algoritma FFT Cooley-Tukey memfaktorkan DFT panjang N (pangkat dua) menjadi penggabungan rekursif sub-DFT panjang N/2 dengan memanfaatkan kesimetrian dan periodisitas akar satuan kompleks (Cooley & Tukey, 1965).</p>
<h4>Rumus & prosedur</h4>
<p>X[k] = E[k] + W_N^k O[k] dan X[k + N/2] = E[k] - W_N^k O[k], untuk k = 0, ..., N/2 - 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada N = 8, menghitung DFT langsung memerlukan 8^2 = 64 operasi perkalian-penjumlahan kompleks. Pemecahan Cooley-Tukey membutuhkannya menjadi hanya (8/2) log2(8) = 4 x 3 = 12 operasi kupu-kupu (butterfly). Latihan: Hitung jumlah operasi kupu-kupu FFT radix-2 untuk panjang sinyal N = 16.</p>
<h4>Batas Cakupan</h4>
<p>Varian radix-2 standar mensyaratkan N adalah pangkat dua; untuk N komposit lain digunakan mixed-radix atau zero-padding.</p>
<h4>Keterkaitan</h4>
<p>Mengakselerasi langsung rumus DFT 1D (Bab 3) dan DFT 2D (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Mengira FFT adalah hampiran (aproksimasi) dari DFT; secara matematis keluaran FFT identik dengan DFT eksak.</p>
</details>
<details open>
<summary><h3>B. Struktur operasi kupu-kupu (butterfly) dan kompleksitas O(N log N)</h3></summary>
<p>Membedah blok aritmetika dasar pada tiap tahap FFT dan menghitung percepatannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai keluaran satu tahap kupu-kupu FFT dan rasio percepatan terhadap DFT langsung (Cooley & Tukey, 1965; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Satu perkalian kompleks twiddle, satu penjumlahan, satu pengurangan, pemrosesan in-place, serta penghematan memori.</p>
<h4>Definisi & notasi</h4>
<p>Operasi kupu-kupu menerima dua bilangan kompleks (a, b) dan menghasilkan pasangan (a + W b, a - W b) dalam satu langkah pembaruan tempat yang sama (in-place) (Cooley & Tukey, 1965).</p>
<h4>Rumus & prosedur</h4>
<p>Jumlah operasi kompleks: DFT langsung = N^2, FFT radix-2 = (N/2) log2(N). Percepatan = 2N / log2(N).</p>
<h4>Contoh & latihan</h4>
<p>Untuk N = 1.024, DFT langsung memerlukan 1.048.576 operasi kompleks sedangkan FFT radix-2 hanya memerlukan 512 x 10 = 5.120 operasi — percepatan sebesar 204,8 kali lipat. Latihan: Hitung rasio percepatan FFT radix-2 dibanding DFT langsung untuk panjang N = 256.</p>
<h4>Batas Cakupan</h4>
<p>Pada implementasi praktis perangkat keras, manajemen cache dan bit-reversal juga memengaruhi waktu eksekusi nyata.</p>
<h4>Keterkaitan</h4>
<p>Menjadikan konvolusi kernel besar via FFT 2D (Subbab D) jauh lebih cepat dari konvolusi spasial langsung.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menghitung dua cabang keluaran sekaligus saat menelusuri diagram kupu-kupu secara manual.</p>
</details>
<details open>
<summary><h3>C. Pengurutan bit-reversal pada implementasi FFT iteratif</h3></summary>
<p>Menyusun urutan masukan agar setiap tahap kupu-kupu bekerja rapi di dalam array yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan pemetaan indeks biner terbalik untuk N = 8 dan N = 16 pada FFT iteratif (Cooley & Tukey, 1965; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Representasi indeks m-bit, pembalikan urutan bit LSB-ke-MSB, dan penukaran posisi simetris.</p>
<h4>Definisi & notasi</h4>
<p>Bit-reversal membalik urutan bit representasi biner setiap indeks sampel sebelum tahap pertama FFT iteratif decimation-in-time sehingga keluaran akhirnya tersusun berurutan dari k = 0 hingga N - 1 (Cooley & Tukey, 1965).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk N = 8 (3 bit), indeks biner b_2 b_1 b_0 dipetakan ke b_0 b_1 b_2.</p>
<h4>Contoh & latihan</h4>
<p>Pada N = 8: indeks 1 (001) bertukar dengan 4 (100), dan indeks 3 (011) bertukar dengan 6 (110), sementara indeks palindrom 0 (000), 2 (010), 5 (101), dan 7 (111) tetap di tempatnya. Latihan: Tentukan indeks tujuan bit-reversal untuk indeks 5 pada FFT panjang N = 16 (4 bit).</p>
<h4>Batas Cakupan</h4>
<p>Diperlukan pada implementasi iteratif standar; pustaka modern seperti FFTW juga menggabungkan metode tanpa bit-reversal eksplisit untuk efisiensi cache.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi struktur butterfly Subbab B agar siap diprogram tanpa rekursi.</p>
<h4>Kesalahan umum</h4>
<p>Membalik bit hanya sebanyak 2 bit pada array panjang N = 8 atau lupa bahwa penukaran bersifat simetris (menukar dua kali mengembalikan urutan awal).</p>
</details>
<details open>
<summary><h3>D. FFT 2D separabel dan konvolusi cepat tanpa wrap-around</h3></summary>
<p>Menerapkan FFT 1D pada seluruh baris lalu seluruh kolom untuk memproses citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung dimensi padding minimum untuk konvolusi linear bebas wrap-around memakai FFT 2D (Gonzalez & Woods, 2018; Cooley & Tukey, 1965).</p>
<h4>Poin bahasan</h4>
<p>Biaya O(MN log(MN)), padding minimal P >= M + K_h - 1, Q >= N + K_w - 1, serta pembulatan ke pangkat dua terdekat.</p>
<h4>Definisi & notasi</h4>
<p>FFT 2D mengeksekusi FFT 1D pada setiap baris citra lalu pada setiap kolom matriks antara; untuk menjalankan konvolusi linear lewat perkalian spektrum, citra dan kernel wajib dipadding agar tidak melingkar (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran kerja FFT 2D pangkat dua: P_fft = 2^(ceil(log2(M + K_h - 1))), Q_fft = 2^(ceil(log2(N + K_w - 1))).</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 500 x 500 dan kernel 25 x 25, ukuran bebas wrap-around minimal adalah 500 + 25 - 1 = 524. Karena 524 > 512, ukuran FFT pangkat dua berikutnya yang dipakai adalah 1.024 x 1.024. Latihan: Tentukan ukuran kerja FFT 2D pangkat dua minimal untuk citra 240 x 240 dan kernel 17 x 17.</p>
<h4>Batas Cakupan</h4>
<p>Jika ukuran kernel sangat kecil (misalnya 3x3 atau 5x5), konvolusi spasial langsung biasanya tetap lebih cepat daripada overhead FFT 2D.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat separabilitas Bab 1.C dengan penapisan domain frekuensi Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai padding 512 x 512 pada contoh citra 500 x 500 dan kernel 25 x 25 sehingga 12 piksel batas saling tumpang tindih melingkar.</p>
</details>
<details open>
<summary><h3>E. Presisi numerik titik mengambang dan verifikasi galat FFT</h3></summary>
<p>Mengendalikan galat pembulatan saat melakukan transformasi maju dan balik beruntun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengukur galat rekonstruksi maksimum dan memahami pemilihan float32 vs float64 pada FFT (Cooley & Tukey, 1965; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Galat pembulatan relatif O(eps sqrt(log N)), uji identitas IFFT(FFT(f)) - f, dan pembersihan bagian imajiner sisa 10^(-15).</p>
<h4>Definisi & notasi</h4>
<p>Meskipun FFT sangat stabil secara numerik, operasi penjumlahan-pengurangan berulang meninggalkan residu pembulatan sangat kecil yang perlu diperiksa dengan uji identitas bolak-balik (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Galat maksimum rekonstruksi e_max = max |real(IFFT(FFT(f))) - f|.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 512 x 512 bertipe float64 (epsilon mesin sekitar 2,2 x 10^(-16)), uji bolak-balik IFFT(FFT(f)) umumnya menghasilkan galat maksimum sekitar 10^(-13) hingga 10^(-12) dan residu imajiner di bawah 10^(-13). Latihan: Sebutkan mengapa kita cukup mengambil bagian riil (real()) setelah memeriksa bahwa magnitudo bagian imajiner residu kurang dari 10^(-10).</p>
<h4>Batas Cakupan</h4>
<p>Pada perangkat tertanam fixed-point 16-bit, skalabilitas dinamis tiap tahap butterfly wajib dijaga agar tidak terjadi overflow.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok teori Fourier cepat sebelum masuk ke penapisan lanjut Bab 6 dan DCT Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan FFT pada citra bertipe integer tanpa mengonversi ke float32 atau float64 terlebih dahulu.</p>
</details>
</details>

<details open>
<summary><h2>Bab 6: Penapisan Domain Frekuensi Lanjutan dan Homomorphic Filtering</h2></summary>
<p><strong>Catatan:</strong> Memperdalam teknik pemisahan iluminasi-reflektansi dan penapisan selektif di bidang frekuensi.</p>
<details open>
<summary><h3>A. Model pencitraan iluminasi-reflektansi dan domain logaritmik</h3></summary>
<p>Mengubah hubungan perkalian cahaya dan objek menjadi penjumlahan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan transformasi logaritmik pada model f(x, y) = i(x, y) r(x, y) sebagai dasar homomorphic filtering (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Komponen iluminasi i(x, y) berfrekuensi rendah, reflektansi r(x, y) berfrekuensi tinggi, serta pemisahan logaritmik.</p>
<h4>Definisi & notasi</h4>
<p>Citra optik terbentuk dari hasil kali komponen iluminasi i(x, y) yang berubah lambat dan reflektansi objek r(x, y) yang berubah cepat; fungsi logaritma alami mengubah perkalian ini menjadi penjumlahan agar dapat dipisah oleh filter linear (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>ln(f(x, y)) = ln(i(x, y)) + ln(r(x, y)), dengan syarat f(x, y) > 0 (praktis memakai ln(1 + f) atau epsilon kecil).</p>
<h4>Contoh & latihan</h4>
<p>Jika piksel bayangan memiliki iluminasi i = 0,2 dan reflektansi r = 0,8 sehingga f = 0,16, maka ln(0,16) = ln(0,2) + ln(0,8) = -1,6094 + (-0,2231) = -1,8326. Latihan: Uraikan ln(f) ke jumlah komponen iluminasi dan reflektansi bila i = 0,5 dan r = 0,6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak cocok untuk citra sintetis yang mengandung banyak piksel bernilai tepat nol tanpa offset penstabil positif.</p>
<h4>Keterkaitan</h4>
<p>Menyambung visualisasi logaritmik DFT Bab 4 menuju desain filter homomorfik pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ln(f) langsung pada citra uint8 berisi piksel hitam 0 sehingga muncul nilai -inf yang merusak seluruh hasil FFT.</p>
</details>
<details open>
<summary><h3>B. Desain filter homomorfik untuk koreksi iluminasi tidak merata</h3></summary>
<p>Menekan variasi bayangan lambat sambil mengangkat detail tekstur permukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kurva transfer filter homomorfik Gaussian dengan parameter gamma_L, gamma_H, c, dan D_0 (Gonzalez & Woods, 2018; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Penguatan frekuensi rendah gamma_L < 1, penguatan tinggi gamma_H > 1, ketajaman lereng c, dan invers eksponensial.</p>
<h4>Definisi & notasi</h4>
<p>Filter homomorfik menekan kontribusi iluminasi (frekuensi rendah) sekaligus memperkuat reflektansi (frekuensi tinggi) di domain Fourier logaritmik, lalu mengembalikan citra ke domain intensitas melalui fungsi eksponensial (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>H(u, v) = (gamma_H - gamma_L) x (1 - exp(-c x D(u, v)^2 / D_0^2)) + gamma_L.</p>
<h4>Contoh & latihan</h4>
<p>Untuk gamma_L = 0,5, gamma_H = 2,0, c = 1, dan D_0 = 40: tepat di pusat DC (D = 0) nilai H = 0,5 (menekan bayangan); pada D = 40 nilai H = 1,5 x (1 - exp(-1)) + 0,5 = 1,4482. Latihan: Hitung nilai transfer H(u, v) pada jarak sangat jauh (D menuju tak hingga) untuk parameter gamma_L = 0,4 dan gamma_H = 1,8.</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan gamma_H terlalu besar (di atas 2,5) memicu penguatan derau sensor di area bayangan gelap.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan FFT 2D (Bab 5) untuk menyelesaikan masalah iluminasi miring yang berbeda dari CLAHE di Buku 23.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menerapkan transformasi eksponensial exp() di akhir pipeline setelah IDFT sehingga citra tetap berada pada skala logaritmik.</p>
</details>
<details open>
<summary><h3>C. Band-reject dan band-pass filter untuk isolasi pita frekuensi</h3></summary>
<p>Menghapus atau mempertahankan komponen yang berada pada rentang jarak radial tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang band-reject filter Gaussian/Butterworth berdasarkan pusat pita D_0 dan lebar pita W (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Lebar pita W, frekuensi tengah D_0, komplemen band-pass H_BP = 1 - H_BR, dan pemilihan orde Butterworth.</p>
<h4>Definisi & notasi</h4>
<p>Band-reject filter menekan seluruh frekuensi spasial di dalam cincin radial berpusat di D_0 selebar W, sedangkan band-pass filter justru hanya meloloskan cincin tersebut (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Gaussian band-reject: H_BR(u, v) = 1 - exp(-((D^2 - D_0^2) / (D W))^2).</p>
<h4>Contoh & latihan</h4>
<p>Untuk cincin interferensi dengan pusat D_0 = 50 dan lebar W = 10, tepat di D = 50 diperoleh H_BR = 1 - exp(0) = 0,0 (tertekan penuh). Pada D = 60, ((3.600 - 2.500) / 600)^2 = 3,3611 sehingga H_BR = 1 - exp(-3,3611) = 0,9653 (hampir lolos utuh). Latihan: Hitung nilai H_BR Gaussian di jarak D = 50 dan D = 70 jika D_0 = 50 dan W = 10.</p>
<h4>Batas Cakupan</h4>
<p>Jika interferensi hanya berupa dua titik frekuensi terisolasi, notch filter jauh lebih hemat detail daripada band-reject satu cincin penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman notch reject filter pada Buku 23 dan deteksi pola cetak/moire pada forensik Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan band-reject cincin penuh untuk pola garis searah sehingga frekuensi sah di arah tegak lurusnya ikut terhapus.</p>
</details>
<details open>
<summary><h3>D. Deconvolution dasar dan filter Wiener di domain frekuensi</h3></summary>
<p>Memulihkan citra kabur akibat gerak atau defokus tanpa meledakkan derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan kelemahan inverse filtering murni dengan stabilitas filter Wiener saat terdapat derau (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Point Spread Function H(u, v), bahaya pembagian oleh nol pada inverse filter, serta rasio derau-terhadap-sinyal K.</p>
<h4>Definisi & notasi</h4>
<p>Filter Wiener meminimalkan galat kuadrat rata-rata (MSE) antara citra asli dan estimasi dengan menambahkan faktor regularisasi K pada penyebut sehingga frekuensi di mana H kecil dan derau dominan ikut diredam (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>F_hat(u, v) = (H^*(u, v) / (|H(u, v)|^2 + K)) x G(u, v), dengan K menghampiri rasio spektrum daya derau terhadap sinyal (S_n / S_f).</p>
<h4>Contoh & latihan</h4>
<p>Jika |H(u, v)| = 0,1 dan K = 0,01, faktor penguatan inverse filter murni melonjak ke 1/0,1 = 10 kali lipat (meledakkan derau 100 kali daya). Filter Wiener meredam penguatan menjadi 0,1 / (0,01 + 0,01) = 5,0 kali lipat. Latihan: Hitung faktor penguatan Wiener (menggunakan nilai H riil) bila H = 0,2 dan K = 0,04.</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan estimasi fungsi degradasi H(u, v) yang cukup akurat; kesalahan besar pada PSF menghasilkan artefak ringing kuat.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan sifat perkalian FFT 2D Bab 5 dan menyiapkan perbandingan dengan wavelet shrinkage denoising di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan inverse filter G / H langsung pada citra nyata berderau sehingga seluruh citra tertutup pola derau teramplifikasi.</p>
</details>
<details open>
<summary><h3>E. Korelasi fase (phase correlation) untuk estimasi translasi citra</h3></summary>
<p>Menghitung pergeseran (dx, dy) antar-dua bingkai citra secara cepat di domain Fourier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung spektrum daya silang ternormalisasi (cross-power spectrum) untuk registrasi translasi (Gonzalez & Woods, 2018; Cooley & Tukey, 1965).</p>
<h4>Poin bahasan</h4>
<p>Normalisasi magnitudo ke 1, impuls Dirac pada lokasi (dx, dy), dan ketahanan terhadap perubahan kecerahan global.</p>
<h4>Definisi & notasi</h4>
<p>Korelasi fase menormalisasi hasil kali silang spektrum dua citra dengan magnitudonya sehingga hanya selisih fase yang tersisa; IDFT-nya menghasilkan satu puncak impuls tajam tepat pada vektor pergeseran (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>R(u, v) = (F_1(u, v) F_2^*(u, v)) / |F_1(u, v) F_2^*(u, v)|, lalu r(x, y) = IDFT(R(u, v)).</p>
<h4>Contoh & latihan</h4>
<p>Jika citra kedua adalah citra pertama yang bergeser sejauh (+12, -7) piksel, peta korelasi fase r(x, y) memunculkan puncak tunggal bernilai mendekati 1 tepat di koordinat pergeseran (+12, -7) dan mendekati 0 di seluruh lokasi lain. Latihan: Jelaskan mengapa korelasi fase tetap tahan apabila kecerahan citra kedua dikalikan faktor 1,5 dibanding citra pertama.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi fase klasik hanya mengukur translasi murni; rotasi dan penskalaan memerlukan transformasi koordinat log-polar terlebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung teorema pergeseran fase Bab 3.C dan sifat dominasi fase Bab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Membagi oleh magnitudo tepat nol pada bin frekuensi kosong tanpa menambahkan konstanta epsilon kecil.</p>
</details>
</details>

<details open>
<summary><h2>Bab 7: Discrete Cosine Transform (DCT): Formulasi dan Pemadatan Energi</h2></summary>
<p><strong>Catatan:</strong> Mempelajari transformasi bernilai riil berpemadatan tinggi yang menjadi jantung standar JPEG.</p>
<details open>
<summary><h3>A. Mengapa DCT unggul atas DFT dalam pemadatan energi citra</h3></summary>
<p>Menghilangkan lompatan periodik di batas blok melalui ekstensi simetris genap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan kaitan ekstensi simetris genap DCT-II dengan berkurangnya koefisien frekuensi tinggi (Ahmed et al., 1974; Wallace, 1991).</p>
<h4>Poin bahasan</h4>
<p>Batas periodik DFT vs ekstensi cermin DCT, ketiadaan komponen imajiner, dan kemiripan terhadap KLT.</p>
<h4>Definisi & notasi</h4>
<p>DCT adalah transformasi linear bernilai riil yang secara implisit mencerminkan sinyal secara simetris genap di batas blok sehingga menghilangkan diskontinuitas lompatan dan memusatkan energi ke sedikit koefisien frekuensi rendah (Ahmed et al., 1974).</p>
<h4>Rumus & prosedur</h4>
<p>Ekstensi simetris genap 8-titik mengubah [x_0, ..., x_7] menjadi barisan kontinu 16-titik [x_0, ..., x_7, x_7, ..., x_0].</p>
<h4>Contoh & latihan</h4>
<p>Untuk gradien linear mulus [10, 20, 30, 40, 50, 60, 70, 80], DFT menganggap lompatan tajam dari 80 kembali ke 10 sehingga menyebarkan energi ke banyak harmonik; DCT menyambungnya sebagai 80 -> 80 tanpa lompatan sehingga lebih dari 99% energi terpusat di dua koefisien pertama. Latihan: Sebutkan jenis ekstensi batas implisit yang digunakan DCT-II agar ujung kanan blok menyambung mulus ke ujung kirinya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menghasilkan informasi fase kompleks terpisah sehingga kurang cocok untuk estimasi pergeseran fase langsung.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah kebocoran spektral Bab 3.D dan mendasari standar JPEG di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira DCT sama dengan mengambil bagian riil saja dari DFT biasa.</p>
</details>
<details open>
<summary><h3>B. Formulasi matematis DCT-II 1D dan IDCT</h3></summary>
<p>Menulis koefisien normalisasi alfa(u) dan menghitung basis kosinus 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung koefisien DCT-II 1D ortonormal dan merekonstruksinya memakai IDCT (Ahmed et al., 1974; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Faktor skala alfa(0) = sqrt(1/N) dan alfa(u) = sqrt(2/N) untuk u > 0, argumen sudut (2x + 1) u pi / (2N).</p>
<h4>Definisi & notasi</h4>
<p>DCT-II merupakan varian DCT paling populer yang memproyeksikan barisan riil panjang N ke basis kosinus ortonormal berpusat setengah sampel sehingga cocok dibagi merata pada blok citra (Ahmed et al., 1974).</p>
<h4>Rumus & prosedur</h4>
<p>C(u) = alfa(u) x jumlah_(x=0)^(N-1) f(x) x cos(((2x + 1) u pi) / (2N)), dengan alfa(0) = 1/sqrt(N) dan alfa(u) = sqrt(2/N) untuk u >= 1.</p>
<h4>Contoh & latihan</h4>
<p>Untuk sinyal konstan N = 4 berisi [10, 10, 10, 10]: C(0) = (1/2) x (40) = 20,0, dan semua koefisien AC C(1) = C(2) = C(3) = 0,0. Energi awal 4 x 100 = 400 tepat sama dengan 20^2 = 400. Latihan: Hitung nilai koefisien DC C(0) untuk barisan konstan N = 8 yang setiap elemennya bernilai 12.</p>
<h4>Batas Cakupan</h4>
<p>Terdapat beberapa varian konvensi (DCT-I hingga DCT-IV); standar JPEG secara spesifik memakai DCT-II.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perluasan separabel DCT 2D pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor skala alfa(0) berbeda dari alfa(u > 0) sehingga matriks transformasi kehilangan sifat ortonormalnya.</p>
</details>
<details open>
<summary><h3>C. DCT 2D separabel dan 64 fungsi basis blok 8x8</h3></summary>
<p>Memahami blok 8x8 sebagai kombinasi linear dari 64 pola catur kosinus 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menginterpretasikan koordinat (u, v) pada matriks DCT 8x8 dari komponen DC (0, 0) hingga AC tertinggi (7, 7) (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Matriks DCT ortogonal 8x8 T, operasi Y = T X T^T, sudut kiri atas (DC), serta pola frekuensi meningkat ke kanan bawah.</p>
<h4>Definisi & notasi</h4>
<p>DCT 2D 8x8 memetakan blok piksel 8x8 menjadi 64 koefisien bobot yang mengukur kekuatan masing-masing dari 64 pola gelombang kosinus 2D ortonormal (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>C(u, v) = alfa(u) alfa(v) jumlah_x jumlah_y f(x, y) cos(((2x + 1) u pi) / 16) cos(((2y + 1) v pi) / 16), atau dalam bentuk matriks C = T f T^T.</p>
<h4>Contoh & latihan</h4>
<p>Pada blok 8x8 seragam bernilai 128 (sebelum level shift), koefisien DC bernilai C(0, 0) = (1/8) x 64 x 128 = 1.024, sedangkan seluruh 63 koefisien AC bernilai 0. Setelah level shift -128 di JPEG, bahkan koefisien DC pun menjadi 0. Latihan: Hitung nilai koefisien DC C(0, 0) untuk blok 8x8 seragam bernilai 64 tanpa level shift.</p>
<h4>Batas Cakupan</h4>
<p>Ukuran blok 8x8 dipilih sebagai kompromi klasik antara efisiensi pemadatan energi, biaya komputasi, dan artefak blok; codec video modern memperluasnya hingga 64x64.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung pada inti pengodean JPEG Bab 8 dan penyisipan watermark DCT Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengira koefisien di pojok kanan bawah (7, 7) lebih penting secara perseptual daripada koefisien di sekitar pojok kiri atas (0, 0).</p>
</details>
<details open>
<summary><h3>D. Hubungan DCT dengan KLT dan pengukuran coding gain</h3></summary>
<p>Mengukur alasan matematis di balik dekatnya performa DCT terhadap batas optimal teoretis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan asumsi proses Markov orde-1 (rho mendekati 0,95) di balik keunggulan DCT atas transformasi lain (Ahmed et al., 1974; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Korelasi piksel tetangga rho, perbandingan terhadap KLT, serta rasio varians rata-rata aritmetika terhadap geometrik.</p>
<h4>Definisi & notasi</h4>
<p>Transform coding gain (G_TC) mengukur berapa banyak distorsi kuantisasi berkurang berkat transformasi dibanding pengodean langsung piksel; untuk citra alami berkorelasi tinggi (rho sekitar 0,95), DCT mendekati batas optimal KLT (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>G_TC = rata_rata_aritmetika(sigma_k^2) / rata_rata_geometrik(sigma_k^2), sering dinyatakan dalam dB sebagai 10 log10(G_TC).</p>
<h4>Contoh & latihan</h4>
<p>Jika 4 sub-koefisien memiliki varians [100, 10, 5, 1], rata-rata aritmetikanya 29,0 dan rata-rata geometriknya (5.000)^0,25 = 8,409, sehingga coding gain G_TC = 29,0 / 8,409 = 3,449 (5,38 dB). Latihan: Hitung coding gain G_TC (rasio dan dB) bila empat koefisien memiliki varians seragam [25, 25, 25, 25].</p>
<h4>Batas Cakupan</h4>
<p>Pada citra sintetis berkorelasi rendah atau derau acak putih, coding gain DCT turun mendekati 1 (0 dB).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi efisiensi kompresi antara DCT (Bab 8) dan DWT (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan DCT selalu melampaui KLT; KLT tetap batas atas teoretis tetapi membutuhkan pengiriman matriks basis berbeda per citra.</p>
</details>
<details open>
<summary><h3>E. Algoritma DCT cepat (Fast DCT) berbasis FFT atau faktorisasi AAN</h3></summary>
<p>Memangkas jumlah perkalian pada blok 8x8 agar hemat daya di kamera dan peramban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan biaya perkalian DCT 8x8 langsung dengan Fast DCT separabel dan faktorisasi kupu-kupu (Ahmed et al., 1974; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Biaya langsung 8x8 (4.096 perkalian), separabel (1.024 perkalian), serta pemanfaatan simetri kosinus genap-ganjil.</p>
<h4>Definisi & notasi</h4>
<p>Fast DCT memanfaatkan sifat simetri kosinus dan hubungan DCT terhadap DFT panjang 2N sehingga memungkinkan perhitungan transformasi 1D 8-titik dengan jauh lebih sedikit perkalian daripada perkalian matriks penuh (Ahmed et al., 1974).</p>
<h4>Rumus & prosedur</h4>
<p>Perhitungan DCT 2D 8x8 langsung = 64 x 64 = 4.096 perkalian; metode separabel = 2 x 8 x 64 = 1.024 perkalian (hemat 4 kali lipat sebelum faktorisasi lanjut).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra Full HD 1.920 x 1.080 terdapat 32.400 blok 8x8 per kanal. Menurunkan biaya dari 4.096 ke 1.024 perkalian per blok menghemat 99.532.800 perkalian per kanal pada setiap bingkai. Latihan: Hitung jumlah blok 8x8 per kanal pada citra berukuran 640 x 480.</p>
<h4>Batas Cakupan</h4>
<p>Implementasi integer skala-tetap (fixed-point) pada chipset kamera harus memperhatikan pembulatan agar kompatibel dengan dekoder lain.</p>
<h4>Keterkaitan</h4>
<p>Menyambung prinsip percepatan FFT (Bab 5) menuju implementasi nyata pipeline JPEG (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Melakukan DCT 8x8 langsung dengan empat perulangan bersarang tanpa separabilitas pada aplikasi pemrosesan video.</p>
</details>
</details>

<details open>
<summary><h2>Bab 8: Arsitektur Kompresi JPEG Berbasis DCT 8x8</h2></summary>
<p><strong>Catatan:</strong> Membahas tahapan awal hingga pengubahan ruang warna dan pembagian blok dalam standar ISO/IEC 10918-1.</p>
<details open>
<summary><h3>A. Diagram blok penuh encoder dan decoder JPEG Baseline</h3></summary>
<p>Menelusuri aliran data piksel hingga bitstream terkompresi dan sebaliknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan urutan enam tahap inti JPEG Baseline beserta komponen lossy dan lossless-nya (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Konversi YCbCr & chroma subsampling, level shift -128, DCT 8x8, kuantisasi (lossy), zig-zag/RLE, dan Huffman (lossless).</p>
<h4>Definisi & notasi</h4>
<p>JPEG Baseline (ITU-T T.81 / ISO/IEC 10918-1) adalah sistem kompresi foto berbasis DCT yang memisahkan kehilangan informasi pada tahap subsampling warna dan kuantisasi koefisien, diikuti pengodean entropi tanpa rugi (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Alur encoder: RGB -> YCbCr (4:2:0) -> Blok 8x8 & (-128) -> FDCT -> Kuantisasi Q(u, v) -> Zig-Zag + RLE + Huffman.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 512 x 512 RGB (786.432 byte), hanya tahap subsampling warna 4:2:0 saja sudah memangkas data sebesar 50% menjadi 393.216 byte sebelum DCT dan kuantisasi dijalankan. Latihan: Sebutkan satu-satunya tahap pada bagian pengodean entropi (setelah kuantisasi) yang bersifat lossy atau lossless.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mode Baseline sequential; varian lossless JPEG dan progressive JPEG hanya disinggung sebagai perbandingan fitur.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan DCT (Bab 7) menuju rincian kuantisasi dan entropi pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap transformasi DCT sendiri adalah tahap yang membuang informasi gambar pada JPEG.</p>
</details>
<details open>
<summary><h3>B. Chroma subsampling (4:4:4, 4:2:2, dan 4:2:0) berbasis persepsi mata</h3></summary>
<p>Memanfaatkan kepekaan mata yang lebih tinggi terhadap kecerahan daripada warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penghematan ukuran data dari skema chroma subsampling 4:4:4, 4:2:2, dan 4:2:0 (Wallace, 1991; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Resolusi penuh kanal Y, pengurangan resolusi horizontal/vertikal Cb dan Cr, serta dampak artefak tepi warna teks merah.</p>
<h4>Definisi & notasi</h4>
<p>Chroma subsampling menurunkan resolusi kanal perbedaan warna Cb dan Cr sambil menjaga resolusi penuh kanal luminansi Y karena sistem visual manusia kurang peka terhadap detail halus warna dibanding terang-gelap (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran relatif terhadap 4:4:4 (3 kanal penuh): 4:2:2 = (1 + 0,5 + 0,5) / 3 = 2/3 (hemat 33,3%); 4:2:0 = (1 + 0,25 + 0,25) / 3 = 1/2 (hemat 50%).</p>
<h4>Contoh & latihan</h4>
<p>Citra 1.000 x 1.000 RGB 24-bit berukuran 3.000.000 byte. Setelah subsampling 4:2:0, kanal Y tetap 1.000.000 byte, sementara Cb dan Cr masing-masing 250.000 byte — total menjadi tepat 1.500.000 byte. Latihan: Hitung ukuran total byte setelah chroma subsampling 4:2:2 untuk citra 1.000 x 1.000 RGB 24-bit.</p>
<h4>Batas Cakupan</h4>
<p>Kurang ideal untuk teks tajam berwarna cerah di atas latar kontras karena tepi warna ikut kabur.</p>
<h4>Keterkaitan</h4>
<p>Menyambung ruang warna YCbCr dari Buku 23 dengan pemisahan kanal MCU pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan chroma subsampling 4:2:0 pada diagram garis tipis berwarna merah-biru dan heran mengapa batas warnanya melebur.</p>
</details>
<details open>
<summary><h3>C. Level shifting -128 dan pemecahan citra menjadi blok 8x8 (MCU)</h3></summary>
<p>Menengahkan distribusi intensitas sekitar nol sebelum FDCT dijalankan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai rentang piksel setelah level shift dan jumlah Minimum Coded Unit (MCU) pada citra berdimensi tak habis dibagi 8 (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Pergeseran [0, 255] ke [-128, 127], padding batas tepi bila bukan kelipatan 8 atau 16, serta struktur MCU 4:2:0.</p>
<h4>Definisi & notasi</h4>
<p>Level shifting mengurangkan 128 dari setiap nilai piksel 8-bit agar rentang input berpusat di nol, mengurangi rentang dinamis koefisien DC dan menyederhanakan aritmetika signed pada FDCT (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>x_shift = x - 128. Pada mode 4:2:0, satu MCU berukuran 16x16 piksel memuat 4 blok Y (8x8), 1 blok Cb (8x8), dan 1 blok Cr (8x8).</p>
<h4>Contoh & latihan</h4>
<p>Untuk citra 800 x 600 dengan format 4:2:0 (MCU 16x16), jumlah MCU horizontal tepat 800 / 16 = 50, sedangkan vertikal ceil(600 / 16) = 38 (dipadding ke 608 baris), menghasilkan total 1.900 MCU. Latihan: Tentukan jumlah blok Y 8x8 dan jumlah MCU 16x16 untuk citra 1.280 x 720 pada mode 4:2:0.</p>
<h4>Batas Cakupan</h4>
<p>Pada mode 4:4:4, satu MCU cukup berukuran 8x8 piksel berisi masing-masing satu blok Y, Cb, dan Cr.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan input signed tepat sebelum perkalian FDCT Bab 7.C dan analisis kisi blok forensik Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan kembali +128 (dan clipping ke [0, 255]) saat dekoding IDCT sehingga gambar tampil terlalu gelap.</p>
</details>
<details open>
<summary><h3>D. Artefak khas JPEG: blocking, ringing, dan banding</h3></summary>
<p>Mengenali jejak visual kompresi lossy pada laju bit rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaitkan setiap artefak visual JPEG dengan tahap algoritma penyebabnya (Wallace, 1991; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Blocking akibat kuantisasi independen antar-blok 8x8, ringing/mosquito noise di sekitar tepi teks, dan chroma bleeding.</p>
<h4>Definisi & notasi</h4>
<p>Artefak kompresi JPEG muncul ketika kuantisasi agresif memutus kesinambungan intensitas di batas antar-blok 8x8 (blocking) atau menghilangkan harmonik tinggi di sekitar tepi kontras tajam (ringing/Gibbs) (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Tidak ada satu ambang tunggal; secara praktis artefak blocking mulai jelas ketika laju bit turun di bawah sekitar 0,3 hingga 0,5 bpp untuk foto alami.</p>
<h4>Contoh & latihan</h4>
<p>Pada kualitas Q = 15, area langit bergradasi halus terpecah menjadi kotak-kotak 8x8 datar karena seluruh koefisien AC terkuantisasi menjadi nol dan hanya nilai DC tiap blok yang tersisa. Latihan: Sebutkan penyebab munculnya riak bintik halus (mosquito noise) di sekeliling huruf hitam tajam di atas kertas putih pada JPEG kualitas rendah.</p>
<h4>Batas Cakupan</h4>
<p>Filter deblocking pasca-proses dapat menghaluskan batas blok tetapi tidak dapat memulihkan detail asli yang terbuang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan lahirnya JPEG 2000 berbasis wavelet global pada Bab 17 sekaligus petunjuk forensik Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ulang berkas JPEG berkualitas rendah berulang kali untuk pengeditan gambar sehingga artefak blocking terakumulasi.</p>
</details>
<details open>
<summary><h3>E. Mode Baseline vs Progressive JPEG dan penanda berkas (markers)</h3></summary>
<p>Memahami cara JPEG menyusun data pemindaian bertahap untuk tampilan web.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan pemindaian sequential dan progressive serta mengenali penanda utama struktur berkas JFIF/JPEG (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Penanda SOI (FF D8), EOI (FF D9), DQT, DHT, SOF0/SOF2, serta pengiriman spectral selection dan successive approximation.</p>
<h4>Definisi & notasi</h4>
<p>Sequential JPEG mengodekan blok baris demi baris secara utuh, sedangkan Progressive JPEG mengirim koefisien frekuensi rendah seluruh citra terlebih dahulu lalu mempertajam gambar dalam beberapa lintasan (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Struktur penanda biner JPEG selalu diawali byte 0xFF diikuti kode jenis segmen, misalnya 0xFFD8 (Start of Image) dan 0xFFD9 (End of Image).</p>
<h4>Contoh & latihan</h4>
<p>Pada halaman web, Progressive JPEG dengan 4 lintasan menampilkan versi kabur penuh begitu 25% pertama data terunduh, sementara Baseline baru menampilkan seperempat bagian atas layar. Latihan: Sebutkan kode penanda heksadesimal untuk Start of Image (SOI) dan End of Image (EOI) pada berkas JPEG.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mendalam metadata EXIF di luar cakupan transformasi dan hanya disinggung sebatas penanda forensik dasar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi arsitektur JPEG sebelum rincian kuantisasi dan entropi pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Progressive JPEG selalu menghasilkan ukuran berkas jauh lebih besar; sering kali ukurannya justru sedikit lebih kecil atau sebanding.</p>
</details>
</details>

<details open>
<summary><h2>Bab 9: Kuantisasi, Zig-Zag Scan, RLE, dan Pengodean Entropi pada JPEG</h2></summary>
<p><strong>Catatan:</strong> Membedah tahap utama penghasil rasio kompresi tinggi di dalam standar JPEG.</p>
<details open>
<summary><h3>A. Matriks kuantisasi luminansi dan krominansi standar JPEG</h3></summary>
<p>Mengatur kehalusan pembulatan koefisien DCT sesuai sensitivitas mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan kuantisasi dan dekuantisasi skalar pada koefisien DCT 8x8 menggunakan matriks Q(u, v) (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Pembulatan terdekat round(F / Q), nilai Q kecil di frekuensi rendah vs besar di tinggi, serta sifat tidak dapat dibalik penuh.</p>
<h4>Definisi & notasi</h4>
<p>Kuantisasi JPEG membagi setiap koefisien DCT dengan entri matriks kuantisasi Q(u, v) lalu membulatkannya ke bilangan bulat terdekat sehingga koefisien frekuensi tinggi kecil berubah menjadi nol (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>F_q(u, v) = round(F(u, v) / Q(u, v)), dan dekuantisasi F_hat(u, v) = F_q(u, v) x Q(u, v).</p>
<h4>Contoh & latihan</h4>
<p>Jika koefisien DC bernilai F(0, 0) = 155 dengan Q(0, 0) = 16, maka F_q = round(155 / 16) = 10 dan nilai dekuantisasi F_hat = 160 (galat 5). Untuk koefisien AC tinggi F(7, 7) = 18 dengan Q(7, 7) = 99, F_q = round(0,1818) = 0 (terbuang penuh). Latihan: Hitung F_q dan galat rekonstruksi |F - F_hat| apabila F(1, 2) = 47 dan Q(1, 2) = 14.</p>
<h4>Batas Cakupan</h4>
<p>Galat kuantisasi bersifat permanen (lossy) dan tidak dapat dipulihkan oleh tahap dekuantisasi berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sifat pemadatan energi Bab 7 dan menjadi dasar deteksi double-compression JPEG pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan matriks kuantisasi luminansi dan krominansi yang identik tanpa memanfaatkan toleransi mata yang lebih longgar pada warna.</p>
</details>
<details open>
<summary><h3>B. Skala kualitas JPEG (Q = 1 hingga 100) ala IJG</h3></summary>
<p>Mengubah parameter kualitas tunggal menjadi faktor skala matriks kuantisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung faktor skala S dan matriks Q_terscaled dari parameter kualitas Q standar IJG (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Rumus S = 5.000/Q untuk Q < 50 dan S = 200 - 2Q untuk Q >= 50, serta clamping rentang [1, 255].</p>
<h4>Definisi & notasi</h4>
<p>Konvensi Independent JPEG Group (IJG) menurunkan matriks kuantisasi aktif dari tabel standar Q_50 dengan menskalakannya memakai faktor kualitas pengguna Q antara 1 hingga 100 (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>S = 5.000 / Q (jika Q < 50) atau S = 200 - 2Q (jika Q >= 50). Q_scaled = clip(floor((S x Q_50 + 50) / 100), 1, 255).</p>
<h4>Contoh & latihan</h4>
<p>Pada kualitas Q = 75, faktor skala S = 200 - 150 = 50. Jika entri standar Q_50(0, 0) = 16, maka Q_75(0, 0) = floor((50 x 16 + 50) / 100) = 8 (kuantisasi dua kali lebih halus dari Q = 50). Latihan: Hitung faktor skala S dan nilai Q_scaled untuk entri Q_50 = 16 apabila kualitas disetel ke Q = 25.</p>
<h4>Batas Cakupan</h4>
<p>Bahkan pada Q = 100 (S = 0, semua Q_scaled = 1), JPEG Baseline tetap mengalami sedikit galat pembulatan dan subsampling warna bila 4:2:0 aktif.</p>
<h4>Keterkaitan</h4>
<p>Menentukan besarnya distorsi PSNR/SSIM terhadap laju bit bpp (kurva Rate-Distortion).</p>
<h4>Kesalahan umum</h4>
<p>Mengira Q = 100 pada JPEG Baseline menjamin kompresi 100% lossless bit-demi-bit.</p>
</details>
<details open>
<summary><h3>C. Urutan pemindaian Zig-Zag untuk mengelompokkan deretan nol</h3></summary>
<p>Mengubah blok 2D 8x8 menjadi vektor 1D dari frekuensi terendah ke tertinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan koefisien awal blok 8x8 ke indeks 1D urutan Zig-Zag (Wallace, 1991; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Diagonal frekuensi konstan (u + v konstan), indeks 0 adalah DC, indeks 1–63 adalah AC, dan penumpukan nol di akhir.</p>
<h4>Definisi & notasi</h4>
<p>Pemindaian Zig-Zag menelusuri matriks kuantisasi 8x8 secara diagonal bolak-balik sehingga koefisien frekuensi tinggi bernilai nol berkumpul di ekor vektor 1D dan mudah dipotong oleh penanda End-of-Block (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Urutan awal indeks (baris, kolom): (0,0) -> (0,1) -> (1,0) -> (2,0) -> (1,1) -> (0,2) -> (0,3) -> (1,2) -> ...</p>
<h4>Contoh & latihan</h4>
<p>Bila hanya 6 koefisien frekuensi terendah yang bernilai tak nol dan berada di segitiga kiri atas, pemindaian Zig-Zag menempatkan semuanya pada indeks 0–5 diikuti 58 nol berurutan yang langsung diringkas satu simbol EOB. Latihan: Tentukan tiga koordinat (u, v) berikutnya setelah (0, 2) pada pemindaian Zig-Zag 8x8.</p>
<h4>Batas Cakupan</h4>
<p>Pemindaian Zig-Zag tetap (statis) optimal untuk foto umum namun kurang adaptif dibanding scan khusus untuk tekstur searah ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung dari kuantisasi Subbab A menuju Run-Length Encoding pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memindai matriks 8x8 secara baris demi baris (raster scan) sehingga angka tak nol dan nol saling berselang-seling.</p>
</details>
<details open>
<summary><h3>D. Pengodean diferensial DC (DPCM) dan Run-Length Encoding (RLE) AC</h3></summary>
<p>Mengubah vektor koefisien jarang menjadi pasangan run/size yang super ringkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun deret DPCM untuk koefisien DC dan pasangan (Run, Value) serta penanda EOB untuk AC (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Selisih DC_i - DC_(i-1), pasangan (jumlah_nol_sebelum, nilai_tak_nol), kode ZRL (15, 0) untuk 16 nol berurutan, dan EOB (0, 0).</p>
<h4>Definisi & notasi</h4>
<p>Karena nilai rata-rata dua blok berdekatan sangat mirip, JPEG mengodekan selisih DC antar-blok; sementara 63 koefisien AC dikodekan sebagai pasangan jumlah nol pendahulu dan nilai koefisien tak nol (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Diff_i = DC_i - DC_(i-1). Pasangan AC = (r, v) dengan r dalam [0, 15]; simbol khusus EOB = (0, 0) mengakhiri sisa nol.</p>
<h4>Contoh & latihan</h4>
<p>Untuk deretan AC [0, 0, 5, 0, -2, 0, 0, ..., 0] (total 63 elemen), hasil RLE adalah tiga token saja: (2, 5), (1, -2), dan (0, 0) untuk EOB — meringkas 63 angka menjadi 3 pasangan. Latihan: Tulis deretan token RLE (dan EOB) untuk awalan AC [3, 0, 0, 0, -4, 0, ..., 0].</p>
<h4>Batas Cakupan</h4>
<p>Jika terdapat lebih dari 15 nol berturut-turut sebelum nilai tak nol, wajib disisipkan simbol khusus ZRL (15, 0).</p>
<h4>Keterkaitan</h4>
<p>Menyediakan simbol input langsung untuk pengodean Huffman pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus trailing zeros tanpa menambahkan penanda EOB (0, 0) saat belum mencapai elemen ke-63.</p>
</details>
<details open>
<summary><h3>E. Pengodean entropi Huffman dan kurva Rate-Distortion JPEG</h3></summary>
<p>Memampatkan token secara lossless hingga mendekati batas entropi Shannon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung panjang kode rata-rata Huffman dan memetakan trade-off PSNR terhadap bpp pada JPEG (Wallace, 1991; Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Kode prefiks tanpa ambiguitas, bit pendek untuk simbol sering (misal EOB), batas bawah entropi H, dan kurva R-D.</p>
<h4>Definisi & notasi</h4>
<p>Pengodean Huffman memberikan kata kode biner lebih pendek pada simbol yang paling sering muncul dan lebih panjang pada simbol jarang, bersifat prefix-free sehingga dapat didekode secara tepat tanpa tanda pemisah (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Panjang rata-rata L_avg = jumlah_i p_i l_i, memenuhi H <= L_avg < H + 1 bit/simbol.</p>
<h4>Contoh & latihan</h4>
<p>Jika 4 simbol memiliki peluang [0,5, 0,25, 0,125, 0,125] dan kode Huffman panjang [1, 2, 3, 3] bit, maka L_avg = 0,5(1) + 0,25(2) + 0,125(3) + 0,125(3) = 1,75 bit/simbol (tepat sama dengan entropi Shannon H = 1,75 bit). Latihan: Hitung L_avg untuk 3 simbol berpeluang [0,6, 0,3, 0,1] dengan panjang kode [1, 2, 2] bit.</p>
<h4>Batas Cakupan</h4>
<p>JPEG Baseline umumnya memakai Huffman standar; Arithmetic Coding opsional lebih efisien tetapi secara historis jarang digunakan di Baseline.</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh blok kompresi JPEG (Bab 7–9) dan menjadi pembanding terhadap EBCOT/JPEG 2000 di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua encoder JPEG pada nilai Q yang berbeda tanpa menyamakan ukuran bpp atau kualitas PSNR/SSIM.</p>
</details>
</details>

<details open>
<summary><h2>Bab 10: Keterbatasan Fourier Global dan Windowed Fourier Transform (STFT/Gabor)</h2></summary>
<p><strong>Catatan:</strong> Memahami alasan lahirnya analisis waktu-frekuensi lokal dan jembatan langsung menuju wavelet.</p>
<details open>
<summary><h3>A. Kebutaan lokasi spasial pada transformasi Fourier global</h3></summary>
<p>Menunjukkan mengapa dua citra berpola sama di posisi berbeda memiliki spektrum serupa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan keterbatasan dukungan tak terbatas basis sinusoidal Fourier pada sinyal non-stasioner (Mallat, 2009; Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Dukungan global basis exp(j omega t), sinyal stasioner vs non-stasioner, dan ketidakmampuan melokalisasi tepi tunggal.</p>
<h4>Definisi & notasi</h4>
<p>Karena gelombang sinusoidal Fourier membentang di seluruh domain ruang/waktu, setiap koefisien spektrum merupakan integrasi seluruh citra sehingga tidak dapat menunjukkan di posisi mana suatu frekuensi muncul (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Sinyal chirp atau tepi lokal f(x) menyumbang energi ke seluruh koefisien F(u) secara global tanpa penanda koordinat x eksplisit.</p>
<h4>Contoh & latihan</h4>
<p>Pada sebuah foto dengan tekstur rumput di sisi kiri dan langit polos di sisi kanan, spektrum DFT 2D mencampur seluruh energi tekstur rumput ke semua frekuensi tanpa membedakan bahwa tekstur itu hanya berada di separuh kiri gambar. Latihan: Sebutkan jenis sinyal citra yang paling menderita akibat keterbatasan lokalisasi spasial Fourier global.</p>
<h4>Batas Cakupan</h4>
<p>DFT global tetap ideal untuk sinyal stasioner atau interferensi periodik seragam di seluruh bidang citra.</p>
<h4>Keterkaitan</h4>
<p>Secara langsung memotivasi penggunaan jendela lokal STFT (Subbab B) dan wavelet (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Mengira satu puncak frekuensi tinggi pada spektrum DFT 2D otomatis menunjuk satu posisi tepi tertentu di citra.</p>
</details>
<details open>
<summary><h3>B. Short-Time Fourier Transform (STFT) dan resolusi tetap</h3></summary>
<p>Memotong sinyal memakai jendela geser sebelum menghitung transformasi Fourier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung dimensi kisi waktu-frekuensi STFT dan memahami sifat lebar jendela tetapnya (Mallat, 2009; Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Jendela geser g(t - u), parameter pergeseran (hop size), tumpang tindih (overlap), dan spektrogram |STFT|^2.</p>
<h4>Definisi & notasi</h4>
<p>STFT melokalisasi Fourier dengan mengalikan sinyal menggunakan fungsi jendela berlebar tetap g yang digeser ke berbagai posisi u sebelum dihitung transformasi Fouriernya (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Sf(u, xi) = integral f(t) g(t - u) exp(-j xi t) dt. Jumlah bingkai untuk panjang sinyal L, jendela W, dan hop H adalah floor((L - W) / H) + 1.</p>
<h4>Contoh & latihan</h4>
<p>Untuk sinyal 1D sepanjang L = 1.024 sampel dengan jendela W = 128 dan hop H = 64 (overlap 50%), diperoleh floor((1.024 - 128) / 64) + 1 = 15 bingkai lokal yang membentuk spektrogram. Latihan: Hitung jumlah bingkai STFT untuk L = 512, W = 64, dan hop H = 32.</p>
<h4>Batas Cakupan</h4>
<p>Lebar jendela tetap tidak mampu sekaligus memberi resolusi ruang tajam untuk tepi cepat dan resolusi frekuensi tajam untuk gradien lambat.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan konseptual langsung menuju transformasi wavelet kontinu (CWT) di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai jendela sangat sempit untuk mencari detail frekuensi sangat rendah sehingga semua komponen rendah menyatu di satu bin.</p>
</details>
<details open>
<summary><h3>C. Filter Gabor 2D untuk analisis tekstur terarah dan frekuensi lokal</h3></summary>
<p>Menyatukan amplop Gaussian 2D dengan gelombang bidang kosinus/sinus berorientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis parameter fungsi Gabor 2D (sigma, panjang gelombang lambda, orientasi theta) dan kegunaannya pada tekstur (Mallat, 2009; Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Koordinat terotasi (x', y'), panjang gelombang lambda, rasio aspek gamma, dan pergeseran fase psi.</p>
<h4>Definisi & notasi</h4>
<p>Filter Gabor 2D adalah gelombang sinusoidal terarah yang dimodulasi jendela Gaussian 2D sehingga sangat peka terhadap tekstur berpola periodik lokal pada orientasi dan skala tertentu (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>g(x, y) = exp(-(x'^2 + gamma^2 y'^2) / (2 sigma^2)) x cos(2 pi x' / lambda + psi), dengan x' = x cos(theta) + y sin(theta).</p>
<h4>Contoh & latihan</h4>
<p>Untuk mendeteksi garis sidik jari dengan jarak antar-punggung 8 piksel dan arah vertikal (theta = 0 derajat), ditetapkan lambda = 8 dan sigma = 4 agar amplop Gaussian mencakup sekitar satu hingga dua siklus punggung lokal. Latihan: Hitung koordinat terotasi (x', y') untuk titik (x, y) = (10, 0) apabila sudut orientasi filter Gabor adalah theta = 90 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Bank filter Gabor bersifat redundan (non-ortogonal) sehingga total koefisien jauh lebih besar daripada jumlah piksel asli.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan prinsip STFT ke bidang citra 2D sekaligus membandingkannya terhadap DWT terarah Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan hanya satu orientasi Gabor pada tekstur acak yang memiliki arah garis beragam.</p>
</details>
<details open>
<summary><h3>D. Prinsip ketidakpastian Heisenberg-Gabor (trade-off ruang-frekuensi)</h3></summary>
<p>Menetapkan batas fundamental fisika antara ketajaman posisi dan ketajaman frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung batas bawah perkalian sebaran waktu/ruang dan frekuensi serta memahami keunggulan fungsi Gaussian (Mallat, 2009; Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Varians spasial sigma_t^2, varians frekuensi sigma_omega^2, batas bawah 1/2, dan persegi tiling STFT.</p>
<h4>Definisi & notasi</h4>
<p>Prinsip ketidakpastian Heisenberg-Gabor menyatakan bahwa tidak ada fungsi jendela yang dapat memiliki lokalisasi sangat tajam di domain ruang dan domain frekuensi secara bersamaan; luas kotak resolusi memiliki batas bawah konstan (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>sigma_t x sigma_omega >= 1/2. Kesamaan tepat (= 1/2) hanya dicapai oleh jendela Gaussian (fungsi Gabor).</p>
<h4>Contoh & latihan</h4>
<p>Jika sebuah jendela Gaussian memiliki sebaran waktu sigma_t = 0,05 detik, maka sebaran frekuensi sudut minimumnya adalah sigma_omega = 0,5 / 0,05 = 10 rad/s. Mempersempit jendela ke 0,01 detik memaksa sigma_omega melebar menjadi 50 rad/s. Latihan: Hitung batas bawah sigma_omega apabila sebaran spasial/waktu sigma_t adalah 0,25.</p>
<h4>Batas Cakupan</h4>
<p>Batas Heisenberg-Gabor adalah hukum matematis sinyal, bukan keterbatasan algoritma yang dapat dihindari perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Mendasari bentuk kisi persegi adaptif (time-frequency tiling) wavelet pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Berupaya mencari fungsi jendela non-Gaussian yang dapat menembus batas perkalian sigma_t x sigma_omega < 1/2.</p>
</details>
<details open>
<summary><h3>E. Dari kisi persegi seragam STFT ke kisi adaptif Wavelet</h3></summary>
<p>Memvisualisasikan mengapa wavelet ideal untuk gambar alami berisi tepi tajam dan latar mulus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan kisi ubin resolusi STFT dengan kisi dyadic wavelet pada berbagai skala (Mallat, 2009; Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Kotak konstan STFT vs kotak tinggi-sempit (frekuensi tinggi, ruang tajam) dan pendek-lebar (frekuensi rendah, frekuensi tajam).</p>
<h4>Definisi & notasi</h4>
<p>Sementara STFT membagi bidang ruang-frekuensi ke kotak-kotak berukuran sama, wavelet mengubah ukuran jendela secara otomatis sesuai frekuensi: sempit untuk tepi cepat dan lebar untuk variasi lambat (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Luas tiap ubin tetap sebanding dengan konstanta Heisenberg (Delta t x Delta omega = tetap), tetapi rasionya berubah menurut skala s.</p>
<h4>Contoh & latihan</h4>
<p>Pada frekuensi dua kali lebih tinggi (skala s dibagi 2), lebar jendela waktu wavelet menyusut setengah kali (lokalisasi tepi dua kali lebih presisi) sedangkan lebar pita frekuensinya melebar dua kali lipat. Latihan: Jelaskan perubahan lebar jendela waktu dan lebar pita frekuensi wavelet apabila skala s diperbesar empat kali lipat.</p>
<h4>Batas Cakupan</h4>
<p>Konsep visual ini merangkum transisi; formulasi eksak skala-translasi dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok analisis Fourier dan membuka langsung bab Wavelet (Bab 11–17).</p>
<h4>Kesalahan umum</h4>
<p>Menggambar ubin resolusi wavelet dengan luas yang semakin mengecil tak terbatas pada frekuensi tinggi (melanggar batas Heisenberg).</p>
</details>
</details>

<details open>
<summary><h2>Bab 11: Continuous Wavelet Transform (CWT) dan Analisis Skala-Translasi</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip transformasi wavelet kontinu, syarat admisibilitas, interpretasi skalogram, dan perbandingan langsung terhadap STFT.</p>
<details open>
<summary><h3>A. Motivasi Transisi dari Jendela Tetap ke Fungsi Skala Adaptif</h3></summary>
<p>Menjelaskan kebutuhan resolusi multiskala untuk sinyal dan citra non-stasioner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keterbatasan jendela tetap STFT dan prinsip kerja jendela skala adaptif pada wavelet kontinu (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Resolusi waktu-frekuensi tetap pada STFT vs adaptif pada CWT; pelebaran jendela untuk frekuensi rendah dan penyempitan jendela untuk frekuensi tinggi; konsep mother wavelet psi(t); pemetaan parameter skala a dan translasi b.</p>
<h4>Definisi & notasi</h4>
<p>Mother wavelet psi(t) adalah fungsi berenergi hingga dengan rata-rata nol yang direntangkan oleh faktor skala a > 0 dan digeser oleh translasi b untuk membentuk keluarga fungsi atomik psi_(a,b)(t) = (1/sqrt(a)) * psi((t - b)/a) (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>psi_(a,b)(t) = (1/sqrt(a)) * psi((t - b)/a); frekuensi pusat efektif f_a = f_c / a; lebar dukungan efektif Delta_t(a) = a * Delta_t(1); lebar pita efektif Delta_f(a) = Delta_f(1) / a.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah mother wavelet memiliki lebar waktu dasar 2 ms dan frekuensi pusat 500 Hz pada a = 1. Pada skala a = 4, lebar waktu melebar menjadi 4 x 2 = 8 ms dan frekuensi pusat turun menjadi 500 / 4 = 125 Hz; pada a = 0,25, lebar waktu menyempit menjadi 0,5 ms dan frekuensi pusat naik menjadi 2.000 Hz. Latihan: Hitung lebar waktu dan frekuensi pusat wavelet tersebut pada skala a = 2 dan a = 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi diskret filter bank QMF yang dikaji pada Bab 12 dan Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis prinsip ketidakpastian Heisenberg pada Bab 10 dan menjadi dasar matematis MRA pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengira nilai skala a berbanding lurus dengan frekuensi, padahal skala besar justru mewakili komponen frekuensi rendah.</p>
</details>
<details open>
<summary><h3>B. Syarat Admisibilitas Calderon dan Rata-Rata Nol</h3></summary>
<p>Membahas kondisi matematis agar wavelet dapat diinversi sempurna tanpa kehilangan energi sinyal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi syarat admisibilitas dan implikasi integral rata-rata nol pada kandidat fungsi wavelet (Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Definisi konstanta admisibilitas C_psi; konvergensi integral spektral di sekitar omega = 0; konsekuensi Psi(0) = 0 atau integral psi(t) dt = 0; uji cepat mengapa fungsi Gaussian murni bukan wavelet sedangkan turunannya adalah wavelet.</p>
<h4>Definisi & notasi</h4>
<p>Fungsi psi(t) dalam L2(R) memenuhi syarat admisibilitas apabila konstanta C_psi = integral dari 0 sampai tak hingga dari |Psi(omega)|^2 / omega d_omega bernilai hingga dan positif (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>C_psi = integral_(-inf)^(inf) (|Psi(omega)|^2 / |omega|) d_omega < inf; implikasi wajib: Psi(0) = integral_(-inf)^(inf) psi(t) dt = 0.</p>
<h4>Contoh & latihan</h4>
<p>Uji kandidat fungsi g(t) = exp(-t^2) pada interval simetris: integralnya sama dengan sqrt(pi) = 1,7725 (tidak nol), sehingga gagal syarat admisibilitas. Sebaliknya, wavelet Mexican Hat psi(t) = (1 - t^2) * exp(-t^2 / 2) adalah turunan kedua Gaussian yang terbalik; evaluasi integralnya dari -inf ke inf tepat sama dengan 0 sehingga memenuhi syarat. Latihan: Buktikan secara analitis bahwa turunan pertama fungsi Gaussian g'(t) = -2t * exp(-t^2) memiliki rata-rata nol.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian teori frame kontinu secara penuh di luar kebutuhan analisis citra.</p>
<h4>Keterkaitan</h4>
<p>Menjamin keberadaan rumus rekonstruksi invers CWT pada Subbab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap fungsi yang meluruh cepat ke nol otomatis merupakan wavelet tanpa memeriksa syarat rata-rata nol.</p>
</details>
<details open>
<summary><h3>C. Definisi Integral CWT, Faktor Normalisasi, dan Rekonstruksi Invers</h3></summary>
<p>Menyajikan rumus maju dan mundur CWT beserta konservasi energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien CWT sederhana dan menjelaskan peran normalisasi 1/sqrt(a) terhadap kekekalan energi (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Produk dalam L2 antara sinyal f(t) dan atom wavelet; fungsi faktor normalisasi 1/sqrt(a) agar norma L2 tetap 1 pada setiap skala; rumus invers resolusi identitas; redundansi representasi kontinu.</p>
<h4>Definisi & notasi</h4>
<p>Continuous Wavelet Transform (CWT) memetakan sinyal 1D f(t) menjadi fungsi dua variabel Wf(a, b) yang mengukur korelasi lokal sinyal terhadap wavelet terskala a dan tergeser b (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Wf(a, b) = (1/sqrt(a)) * integral f(t) * konjugat(psi((t - b)/a)) dt; rekonstruksi invers: f(t) = (1/C_psi) * integral_(-inf)^(inf) integral_(0)^(inf) Wf(a, b) * psi_(a,b)(t) * (da db / a^2).</p>
<h4>Contoh & latihan</h4>
<p>Misalkan sinyal konstan f(t) = 5 dievaluasi dengan wavelet Haar kontinu pada skala a = 2 dan b = 0, yaitu psi_(2,0)(t) = +1/sqrt(2) pada [0, 1) dan -1/sqrt(2) pada [1, 2). Koefisiennya adalah Wf(2, 0) = 5 * (1/sqrt(2) * 1 - 1/sqrt(2) * 1) = 0, menegaskan bahwa wavelet mengabaikan komponen DC konstan. Latihan: Hitung Wf(2, 0) apabila f(t) = 5 pada [0, 1) dan f(t) = 1 pada [1, 2) menggunakan psi_(2,0)(t) yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas diskretisasi dyadic DWT yang menjadi pokok bahasan Bab 12 dan Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konstanta C_psi dari Subbab 11.B dan berlanjut ke analisis wavelet Morlet dan Mexican Hat.</p>
<h4>Kesalahan umum</h4>
<p>Memakai faktor normalisasi 1/a alih-alih 1/sqrt(a) lalu mengira energi L2 wavelet tetap konstan lintas skala.</p>
</details>
<details open>
<summary><h3>D. Keluarga Mother Wavelet Populer: Morlet, Mexican Hat, dan Gaussian</h3></summary>
<p>Membandingkan sifat simetri, osilasi, dan kegunaan analitis wavelet kontinu utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih mother wavelet kontinu yang sesuai untuk deteksi tepi, transien, atau komponen osilasi lokal (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Wavelet Morlet kompleks untuk estimasi fase dan frekuensi sesaat; wavelet Mexican Hat (Ricker) yang simetris dan real untuk deteksi puncak serta titik blob; turunan pertama Gaussian (DOG-1) untuk deteksi tepi gradien.</p>
<h4>Definisi & notasi</h4>
<p>Wavelet Mexican Hat adalah turunan kedua fungsi Gaussian yang dinormalisasi dan bersifat real-simetris, sedangkan wavelet Morlet adalah gelombang sinusoid kompleks yang dimodulasi selubung Gaussian (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Mexican Hat: psi(t) = (2 / (sqrt(3) * pi^(1/4))) * (1 - t^2) * exp(-t^2 / 2); Morlet (versi standar): psi(t) = pi^(-1/4) * exp(i * omega_0 * t) * exp(-t^2 / 2) dengan omega_0 >= 5 agar rata-rata mendekati nol.</p>
<h4>Contoh & latihan</h4>
<p>Pada titik puncak t = 0, nilai Mexican Hat adalah 2 / (sqrt(3) * pi^(1/4)) = 2 / (1,7321 * 1,3313) = 0,8673. Pada t = 1, faktor (1 - t^2) bernilai 0 sehingga psi(1) = 0; pada t = sqrt(3) = 1,7321, nilainya mencapai minimum negatif 0,8673 * (-2) * exp(-1,5) = -0,3871. Latihan: Hitung nilai psi(t) Mexican Hat pada t = 2 menggunakan rumus yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas wavelet ortogonal diskret bertumpuan kompak seperti Daubechies yang dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menyambung konsep modulasi jendela Gaussian dari Gabor pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan wavelet Morlet dengan nilai omega_0 terlalu kecil (misalnya 1) tanpa koreksi DC sehingga syarat admisibilitas terganggu.</p>
</details>
<details open>
<summary><h3>E. Skalogram, Cone of Influence, dan Perluasan CWT 2D pada Citra</h3></summary>
<p>Membahas visualisasi energi skala-translasi serta deteksi fitur tepi dan orientasi citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menginterpretasikan peta skalogram, mengidentifikasi efek tepi pada cone of influence, dan merumuskan CWT 2D terarah (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Definisi energi skalogram S(a, b) = |Wf(a, b)|^2; penyebab munculnya Cone of Influence (COI) di dekat batas domain sinyal; perluasan CWT 2D dengan parameter skala a, translasi (b_x, b_y), dan rotasi theta.</p>
<h4>Definisi & notasi</h4>
<p>Skalogram adalah representasi rapat energi dua dimensi |Wf(a, b)|^2 dalam bidang skala-posisi, sedangkan Cone of Influence (COI) menandai wilayah tepi tempat koefisien wavelet terpengaruh oleh batas akhir sinyal atau citra (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>S(a, b) = |Wf(a, b)|^2; lebar zona terpengaruh di tiap ujung COI untuk wavelet Gaussian: t_COI = sqrt(2) * a; CWT 2D: Wf(a, b_x, b_y, theta) = (1/a) * double_integral f(x, y) * konjugat(psi(R_(-theta)((x - b_x)/a, (y - b_y)/a))) dx dy.</p>
<h4>Contoh & latihan</h4>
<p>Pada sinyal 1D sepanjang N = 256 sampel, evaluasi CWT dengan wavelet Gaussian pada skala a = 10 menghasilkan zona COI sepanjang sqrt(2) * 10 = 14,14 sampel di sisi kiri dan kanan. Akibatnya, hanya indeks dari 15 hingga 241 (227 sampel) yang bebas dari bias efek batas. Latihan: Tentukan jumlah sampel bebas efek batas COI untuk sinyal N = 512 pada skala a = 20.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema kompresi berbasis wavelet karena redundansi tinggi CWT.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju transformasi diskret non-redundan MRA pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan lonjakan energi di dalam zona COI sebagai anomali fisik nyata padahal hanya artefak perpanjangan tepi.</p>
</details>
</details>

<details open>
<summary><h2>Bab 12: Multiresolution Analysis (MRA) dan Algoritma Mallat</h2></summary>
<p><strong>Catatan:</strong> Membahas kerangka ruang bertingkat V_j dan W_j, persamaan dilatasi, filter bank cermin kuadratur, dan algoritma piramida cepat.</p>
<details open>
<summary><h3>A. Aksioma Ruang Bertingkat Multiresolution Analysis (V_j)</h3></summary>
<p>Menjelaskan konstruksi tangga subruang aproksimasi citra dari resolusi kasar hingga halus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjabarkan lima aksioma utama MRA Mallat dan makna proyeksi citra pada ruang resolusi V_j (Mallat, 1989).</p>
<h4>Poin bahasan</h4>
<p>Inklusi bersarang V_(j+1) bagian dari V_j; sifat kepadatan dan irisan nol; invariansi skala f(t) di V_j jika dan hanya jika f(2t) di V_(j-1); keberadaan basis Riesz atau ortonormal phi(t - k).</p>
<h4>Definisi & notasi</h4>
<p>Multiresolution Analysis (MRA) adalah barisan subruang tertutup bersarang V_j di dalam L2(R) yang merepresentasikan sinyal pada berbagai tingkat kehalusan atau resolusi 2^(-j) (Mallat, 1989).</p>
<h4>Rumus & prosedur</h4>
<p>... bagian dari V_2 bagian dari V_1 bagian dari V_0 bagian dari V_(-1) ...; f(t) in V_j <=> f(2t) in V_(j-1); basis V_j: phi_(j,k)(t) = 2^(-j/2) * phi(2^(-j) * t - k).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 1D dengan 8 sampel diskret di ruang V_0, proyeksi ke ruang lebih kasar V_1 mengurangi resolusi menjadi 8 / 2 = 4 koefisien aproksimasi, proyeksi ke V_2 menghasilkan 2 koefisien, dan proyeksi ke V_3 menyisakan 1 koefisien rata-rata global. Latihan: Tentukan dimensi ruang aproksimasi V_1, V_2, dan V_4 untuk sinyal 1D dengan 64 sampel di V_0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konstruksi wavelet biortogonal dual yang dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menyambung transisi dari redundansi CWT Bab 11 menuju basis diskret ortonormal Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar konvensi indeks skala j antara teks Mallat (j naik = makin kasar) dan beberapa buku lain (j naik = makin halus).</p>
</details>
<details open>
<summary><h3>B. Subruang Detail Ortogonal W_j dan Dekomposisi Jumlah Langsung</h3></summary>
<p>Membahas pemisahan informasi antara aproksimasi kasar dan detail frekuensi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan hubungan V_(j-1) = V_j jumlah langsung W_j serta menguraikan ruang sinyal multi-level (Mallat, 1989).</p>
<h4>Poin bahasan</h4>
<p>Definisi W_j sebagai komplemen ortogonal V_j di dalam V_(j-1); ketegaklurusan antar subruang detail W_j dan W_m untuk j != m; dekomposisi rekursif L tingkat: V_0 = V_L (+) W_L (+) ... (+) W_1.</p>
<h4>Definisi & notasi</h4>
<p>Subruang detail W_j adalah komplemen ortogonal V_j terhadap V_(j-1), sehingga memuat seluruh informasi frekuensi tinggi yang hilang saat sinyal diproyeksikan dari resolusi halus V_(j-1) ke resolusi kasar V_j (Mallat, 1989).</p>
<h4>Rumus & prosedur</h4>
<p>V_(j-1) = V_j (+) W_j; V_j tegak lurus W_j; dekomposisi 3 tingkat: V_0 = V_3 (+) W_3 (+) W_2 (+) W_1.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah vektor sinyal di V_0 memiliki dimensi 16. Setelah 1 tahap dekomposisi MRA, ia terpecah menjadi V_1 (dimensi 8) dan W_1 (dimensi 8). Setelah 3 tahap, diperoleh V_3 (2 koefisien), W_3 (2 koefisien), W_2 (4 koefisien), dan W_1 (8 koefisien), sehingga total tetap 2 + 2 + 4 + 8 = 16 tanpa redundansi. Latihan: Tentukan ukuran tiap subruang pada dekomposisi 4 tingkat untuk vektor awal berdimensi 128.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas dekomposisi dyadic standar; wavelet packet tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan matematis pembentukan sub-band LL, LH, HL, HH pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jumlah total koefisien bertambah setelah dekomposisi multi-level seperti halnya piramida Laplacian.</p>
</details>
<details open>
<summary><h3>C. Persamaan Dilatasi Two-Scale dan Pembentukan Scaling/Wavelet Function</h3></summary>
<p>Menghubungkan fungsi kontinu phi dan psi dengan koefisien filter diskret h dan g.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan hubungan antara koefisien filter lolos-rendah h[n] dan filter lolos-tinggi g[n] dari persamaan dilatasi (Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Persamaan two-scale scaling function phi(t); persamaan two-scale wavelet psi(t); hubungan ortogonalitas filter g[n] = (-1)^(1-n) * h[1-n]; kondisi normalisasi jumlah koefisien sum(h[n]) = sqrt(2).</p>
<h4>Definisi & notasi</h4>
<p>Persamaan dilatasi (refinement equation) menyatakan bahwa fungsi penskalaan phi(t) pada suatu resolusi dapat ditulis sebagai kombinasi linear dari salinan dirinya yang dipersempit setengah dan digeser bulat (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>phi(t) = sqrt(2) * sum_n h[n] * phi(2t - n); psi(t) = sqrt(2) * sum_n g[n] * phi(2t - n); g[n] = (-1)^(1-n) * h[1-n] (atau konvensi pergeseran indeks ekuivalen).</p>
<h4>Contoh & latihan</h4>
<p>Untuk filter penskalaan Haar, h[0] = 1/sqrt(2) = 0,7071 dan h[1] = 1/sqrt(2) = 0,7071. Verifikasi syarat normalisasi: h[0] + h[1] = 2/sqrt(2) = sqrt(2) = 1,4142, dan syarat energi: h[0]^2 + h[1]^2 = 0,5 + 0,5 = 1. Filter detailnya g[0] = h[1] = 0,7071 dan g[1] = -h[0] = -0,7071, memenuhi sum(g[n]) = 0. Latihan: Periksa syarat sum(h[n]) = sqrt(2) dan sum(h[n]^2) = 1 untuk filter db2 h = [0,4830, 0,8365, 0,2241, -0,1294].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan spektral faktorisasi Riesz untuk mencari h[n] dbN yang dikaji pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani teori ruang kontinu Bab 12.A dengan filter bank digital Bab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor sqrt(2) pada persamaan dilatasi sehingga energi filter meleset dua kali lipat.</p>
</details>
<details open>
<summary><h3>D. Filter Bank Two-Channel dan Kondisi Perfect Reconstruction (PR)</h3></summary>
<p>Membahas pasangan filter analisis dan sintesis dengan downsampling dan upsampling faktor 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi kondisi rekonstruksi sempurna dan pembatalan aliasing pada filter bank dua kanal (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Filter analisis (h_tilde, g_tilde) diikuti decimation turun-sampel 2; filter sintesis (h, g) didahului interpolasi nol naik-sampel 2; komponen distorsi T(z) dan komponen aliasing A(z); syarat QMF ortogonal.</p>
<h4>Definisi & notasi</h4>
<p>Filter bank dua kanal adalah struktur pemrosesan sinyal yang membagi sinyal masukan menjadi sub-band lolos-rendah dan lolos-tinggi menggunakan filter digital dan pengurangan laju sampel faktor dua (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>A(z) = 0,5 * [H_tilde(-z)*H(z) + G_tilde(-z)*G(z)] = 0 (pembatalan aliasing); T(z) = 0,5 * [H_tilde(z)*H(z) + G_tilde(z)*G(z)] = c * z^(-d) (tanpa distorsi).</p>
<h4>Contoh & latihan</h4>
<p>Pada filter Haar dengan H(z) = (1 + z^(-1))/sqrt(2), G(z) = (1 - z^(-1))/sqrt(2), H_tilde(z) = (1 + z)/sqrt(2), dan G_tilde(z) = (1 - z)/sqrt(2): hitung suku distorsi T(z) = 0,5 * [0,5*(1+z)(1+z^(-1)) + 0,5*(1-z)(1-z^(-1))] = 0,5 * [0,5*(2+z+z^(-1)) + 0,5*(2-z-z^(-1))] = 1. Aliasing A(z) juga tepat 0. Latihan: Verifikasi nilai T(z) untuk z = 1 dan z = i pada sistem filter Haar yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas filter bank M-kanal umum untuk M > 2.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar rancangan filter bank biortogonal CDF 9/7 dan 5/3 pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap sub-band hasil downsampling bebas aliasing secara terpisah, padahal pembatalan aliasing baru terjadi saat sintesis.</p>
</details>
<details open>
<summary><h3>E. Algoritma Piramida Cepat Mallat (FWT) dan Kompleksitas O(N)</h3></summary>
<p>Membahas komputasi berjenjang DWT dengan kompleksitas waktu linear terhadap jumlah piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah operasi aritmetika FWT 1D serta membandingkan kompleksitas O(N) terhadap FFT O(N log N) (Mallat, 1989).</p>
<h4>Poin bahasan</h4>
<p>Skema rekursif konvolusi dan downsampling hanya pada koefisien aproksimasi; total operasi deret geometri 1 + 1/2 + 1/4 + ... < 2; keuntungan komputasi FWT dibanding FFT untuk filter pendek K.</p>
<h4>Definisi & notasi</h4>
<p>Algoritma Piramida Mallat (Fast Wavelet Transform/FWT) menghitung seluruh tingkat dekomposisi DWT secara rekursif dengan mengaplikasikan filter bank hanya pada keluaran aproksimasi tahap sebelumnya (Mallat, 1989).</p>
<h4>Rumus & prosedur</h4>
<p>a_(j+1)[k] = sum_n h[n - 2k] * a_j[n]; d_(j+1)[k] = sum_n g[n - 2k] * a_j[n]; total perkalian 1D <= 2 * K * N (dengan K panjang filter).</p>
<h4>Contoh & latihan</h4>
<p>Untuk sinyal N = 1.024 dan filter Haar (K = 2), dekomposisi penuh membutuhkan 2 * K * N = 4 * 1.024 = 4.096 perkalian (lebih tepatnya 4 * (512 + 256 + 128 + ...) = 4 * 1.023 = 4.092 operasi). Sebagai pembanding, FFT radix-2 memerlukan (N/2)*log2(N) = 512 * 10 = 5.120 perkalian kompleks. Latihan: Hitung total perkalian eksak untuk FWT 3 tingkat pada sinyal N = 512 dengan panjang filter K = 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimalisasi berbasis skema lifting yang dibahas pada Bab 15.D.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan kompleksitas algoritma cepat terhadap FFT Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan biaya filterisasi sebesar K*N untuk setiap tingkat seakan ukuran sinyal tidak menyusut setengah.</p>
</details>
</details>

<details open>
<summary><h2>Bab 13: Wavelet Haar 1D dan 2D: Konstruksi dan Transformasi Citra</h2></summary>
<p><strong>Catatan:</strong> Membahas wavelet ortonormal paling sederhana secara analitis dan matriks sebagai jembatan menuju wavelet tingkat tinggi.</p>
<details open>
<summary><h3>A. Fungsi Penskalaan dan Mother Wavelet Haar serta Sifatnya</h3></summary>
<p>Mendefinisikan bentuk kotak Haar, diskontinuitas, dan ortonormalitas translasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi ortonormalitas dan dukungan kompak basis wavelet Haar pada ruang L2(R) (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Scaling function phi(t) = 1 pada [0, 1); mother wavelet psi(t) = +1 pada [0, 0,5) dan -1 pada [0,5, 1); dukungan kompak [0, 1]; diskontinuitas langkah dan hanya memiliki 1 vanishing moment.</p>
<h4>Definisi & notasi</h4>
<p>Wavelet Haar adalah basis wavelet ortonormal tertua dan paling sederhana berupa fungsi tangga satuan pada interval [0, 1] yang sensitif terhadap perubahan rata-rata dan selisih lokal (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>phi(t) = 1 untuk 0 <= t < 1, 0 lainnya; psi(t) = 1 untuk 0 <= t < 0,5, -1 untuk 0,5 <= t < 1, 0 lainnya.</p>
<h4>Contoh & latihan</h4>
<p>Uji hasil kali dalam antara phi(t) dan psi(t): integral_0^(0,5) (1)(1) dt + integral_(0,5)^1 (1)(-1) dt = 0,5 - 0,5 = 0 (ortogonal). Uji norma kuadrat psi(t): integral_0^(0,5) 1^2 dt + integral_(0,5)^1 (-1)^2 dt = 0,5 + 0,5 = 1 (normal). Latihan: Buktikan bahwa psi(t) ortogonal terhadap salinan dirinya yang dipersempit psi_( -1, 0 )(t) = sqrt(2) * psi(2t).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kehalusan kontinu karena Haar bersifat diskontinu.</p>
<h4>Keterkaitan</h4>
<p>Menjadi contoh konkret pertama persamaan dilatasi Bab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap wavelet Haar baik untuk kompresi citra halus tanpa artefak kotak-kotak (blocking).</p>
</details>
<details open>
<summary><h3>B. Dekomposisi Haar 1D: Rata-Rata, Selisih, dan Normalisasi Energi</h3></summary>
<p>Menyajikan prosedur komputasi pasangan piksel bertetangga dan versi ortonormal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan dekomposisi Haar 1D multi-level dan mengonfirmasi kekekalan energi Parseval (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pasangan rata-rata a[k] = (x[2k] + x[2k+1])/sqrt(2) dan selisih d[k] = (x[2k] - x[2k+1])/sqrt(2); perbandingan dengan versi tak-ternormalisasi; transformasi iteratif pada separuh kiri.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi Haar 1D ortonormal mengubah pasangan nilai sinyal berurutan menjadi komponen rata-rata terukur energi dan komponen selisih lokal yang dapat dibalik persis (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>a[k] = (x[2k] + x[2k+1]) / sqrt(2); d[k] = (x[2k] - x[2k+1]) / sqrt(2); rekonstruksi: x[2k] = (a[k] + d[k]) / sqrt(2), x[2k+1] = (a[k] - d[k]) / sqrt(2).</p>
<h4>Contoh & latihan</h4>
<p>Diberikan vektor x = [8, 4, 6, 2] dengan energi total 64 + 16 + 36 + 4 = 120. Tahap 1 menghasilkan a1 = [12/sqrt(2), 8/sqrt(2)] = [8,4853, 5,6569] dan d1 = [4/sqrt(2), 4/sqrt(2)] = [2,8284, 2,8284]. Tahap 2 pada a1 menghasilkan a2 = [20/2] = [10] dan d2 = [4/2] = [2]. Cek energi akhir: 10^2 + 2^2 + 8 + 8 = 100 + 4 + 16 = 120 tepat. Latihan: Lakukan dekomposisi Haar 1D ortonormal penuh 2 tingkat pada vektor x = [10, 6, 2, 2].</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku langsung untuk panjang vektor kelipatan pangkat 2 tanpa padding.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat transformasi ortogonal Parseval dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pembagi 2 (rata-rata biasa) pada tahap maju lalu lupa mengkalikan dengan faktor kompensasi sehingga energi menyusut.</p>
</details>
<details open>
<summary><h3>C. Formulasi Matriks Haar Ortonormal dan Sifat Ortogonalitas H^T H = I</h3></summary>
<p>Menginterpretasikan transformasi Haar sebagai perkalian matriks blok terstruktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk matriks Haar ortonormal ukuran 4x4 dan memverifikasi inversnya melalui transpos (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Konstruksi matriks transformasi H untuk N = 2, 4, 8; verifikasi baris saling tegak lurus dan panjang satuan; keuntungan aljabar linear untuk analisis pemadatan energi.</p>
<h4>Definisi & notasi</h4>
<p>Matriks transformasi Haar H berukuran N x N adalah matriks ortogonal dengan baris-baris yang merepresentasikan fungsi penskalaan global dan wavelet Haar pada setiap skala dan translasi (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>H_4 = [[1/2, 1/2, 1/2, 1/2], [1/2, 1/2, -1/2, -1/2], [1/sqrt(2), -1/sqrt(2), 0, 0], [0, 0, 1/sqrt(2), -1/sqrt(2)]]; invers: H^(-1) = H^T.</p>
<h4>Contoh & latihan</h4>
<p>Kalikan H_4 dengan vektor kolom x = [9, 7, 3, 5]^T: baris 1 memberi (9+7+3+5)/2 = 12; baris 2 memberi (16-8)/2 = 4; baris 3 memberi (9-7)/sqrt(2) = 1,4142; baris 4 memberi (3-5)/sqrt(2) = -1,4142. Rekonstruksi via H_4^T * [12, 4, 1,4142, -1,4142]^T mengembalikan [9, 7, 3, 5]^T tepat. Latihan: Kalikan H_4 dengan vektor y = [4, 4, 8, 0]^T dan buktikan energi output sama dengan energi y.</p>
<h4>Batas Cakupan</h4>
<p>Pada citra besar, bentuk matriks penuh jarang dipakai langsung karena FWT O(N) jauh lebih hemat memori.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kerangka transformasi linear terpisah H * F * H^T dari Bab 1 dan Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan baris atau lupa mengnormalisasi tiap baris sehingga sifat H^T = H^(-1) tidak terpenuhi.</p>
</details>
<details open>
<summary><h3>D. Dekomposisi Haar 2D Terpisah (Baris-Kolom) pada Blok Citra</h3></summary>
<p>Membentuk empat kuadran LL, LH, HL, dan HH dari matriks piksel 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung transformasi Haar 2D satu tingkat pada matriks citra 4x4 menggunakan urutan baris lalu kolom (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Penerapan transformasi 1D pada setiap baris citra; penerapan kembali pada setiap kolom hasil sementara; interpretasi 4 kuadran: LL (aproksimasi), LH (tepi horizontal), HL (tepi vertikal), HH (tepi diagonal).</p>
<h4>Definisi & notasi</h4>
<p>Transformasi Haar 2D terpisah diperoleh dengan mengalikan matriks blok citra F berukuran N x N secara berurutan terhadap baris dan kolom menggunakan matriks Haar 1D (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>W = H_2 * F * H_2^T untuk satu blok 2x2; pembagian kuadran citra N x N menghasilkan LL, LH, HL, HH masing-masing berukuran (N/2) x (N/2).</p>
<h4>Contoh & latihan</h4>
<p>Tinjau blok citra 2x2 F = [[10, 10], [2, 2]] (terdapat tepi horizontal tajam). Tahap baris: tiap baris memiliki nilai sama sehingga hasil Haar baris adalah [[20/sqrt(2), 0], [4/sqrt(2), 0]] = [[14,1421, 0], [2,8284, 0]]. Tahap kolom: menghasilkan [[12, 0], [8, 0]]. Terlihat energi tepi berkumpul di kuadran kiri bawah (LH = 8), sedangkan HL = 0 dan HH = 0. Latihan: Hitung empat kuadran Haar 2D untuk blok tepi vertikal F = [[12, 4], [12, 4]].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembagian multitingkat piramida sub-band penuh yang dirinci pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat separabilitas transformasi 2D pada DFT (Bab 4) dan DCT (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Tertukar label kuadran tepi horizontal (LH) dengan vertikal (HL) akibat lupa mana sumbu yang disaring lolos-tinggi.</p>
</details>
<details open>
<summary><h3>E. Eksperimen Pemangkasan Koefisien (Thresholding) dan Rekonstruksi Haar</h3></summary>
<p>Mendemonstrasikan pemadatan energi wavelet Haar dan artefak kotak akibat diskontinuitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung galat MSE dan PSNR setelah mengosongkan koefisien detail terkecil pada citra blok Haar (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemotongan koefisien detail |d| < T menjadi nol; perhitungan rasio koefisien nol; hubungan langsung energi koefisien yang dibuang terhadap nilai MSE (teorema Parseval).</p>
<h4>Definisi & notasi</h4>
<p>Pemangkasan koefisien wavelet (hard thresholding) menetapkan seluruh koefisien yang magnitudo absolutnya di bawah ambang T menjadi nol untuk mencapai kompresi atau reduksi derau (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>w_baru = w jika |w| >= T, selain itu 0; MSE = (1 / N) * sum_(koefisien dibuang) w^2; PSNR = 10 * log10(255^2 / MSE).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah blok 4 piksel memiliki koefisien Haar [12, 4, 1,4142, -1,4142]. Jika dipilih ambang T = 2, dua koefisien detail dibuang menjadi 0 sehingga energi yang hilang adalah 1,4142^2 + (-1,4142)^2 = 2 + 2 = 4. Menurut Parseval, MSE langsung sebesar 4 / 4 = 1,0, dan PSNR = 10 * log10(65.025 / 1) = 48,13 dB. Latihan: Jika ambang dinaikkan menjadi T = 5 pada blok yang sama, hitung MSE dan PSNR baru.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik soft thresholding untuk denoising statistik yang dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menyambung metrik MSE/PSNR dan rasio kompresi pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira MSE harus dihitung ulang di domain spasial penuh padahal teorema Parseval ortonormal memberikannya langsung dari kuadrat koefisien yang hilang.</p>
</details>
</details>

<details open>
<summary><h2>Bab 14: Wavelet Ortogonal Bertumpuan Kompak: Keluarga Daubechies (dbN)</h2></summary>
<p><strong>Catatan:</strong> Membahas konstruksi wavelet halus dengan momen lenyap maksimum, pertukaran panjang filter terhadap kehalusan, serta sifat asimetri.</p>
<details open>
<summary><h3>A. Vanishing Moments dan Kemampuan Representasi Polinomial</h3></summary>
<p>Menjelaskan bagaimana jumlah momen lenyap N menghilangkan komponen sinyal polinomial derajat N-1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pengaruh jumlah vanishing moments terhadap kepadatan (sparsity) koefisien detail wavelet (Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Definisi p momen lenyap: integral t^k * psi(t) dt = 0 untuk k = 0, 1, ..., p - 1; keunggulan pada sinyal mulus sepotong-sepotong; mengapa Haar (p = 1) menyisakan detail besar pada kemiringan linear sedangkan db2 (p = 2) menghasilkan nol.</p>
<h4>Definisi & notasi</h4>
<p>Sebuah wavelet psi(t) dikatakan memiliki p vanishing moments (momen lenyap) apabila ortogonal terhadap seluruh fungsi polinomial hingga derajat p - 1 (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>integral_(-inf)^(inf) t^k * psi(t) dt = 0 untuk k = 0, 1, ..., p - 1; pada filter diskret: sum_n n^k * g[n] = 0 untuk k = 0, ..., p - 1.</p>
<h4>Contoh & latihan</h4>
<p>Uji momen ke-1 pada filter detail Haar g = [1/sqrt(2), -1/sqrt(2)]: sum(n * g[n]) = 0*(0,7071) + 1*(-0,7071) = -0,7071 != 0, sehingga Haar hanya punya 1 momen lenyap. Uji filter detail db2 g = [-0,1294, -0,2241, 0,8365, -0,4830]: sum(n * g[n]) = 0 + (-0,2241) + 2*(0,8365) + 3*(-0,4830) = -0,2241 + 1,6730 - 1,4490 = -0,0001 (mendekati 0 eksak). Latihan: Verifikasi bahwa sum(g[n]) = 0 untuk filter detail db2 tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian teori regularitas Holder secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat ketidakpekaan DC pada wavelet Haar Bab 13 dan mengarah ke kompresi jarang pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengira memperbanyak vanishing moments selalu menguntungkan di semua citra tanpa mempertimbangkan pelebaran dukungan filter.</p>
</details>
<details open>
<summary><h3>B. Dukungan Kompak Minimum Daubechies dbN dan Panjang Filter 2N</h3></summary>
<p>Membahas pertukaran optimal antara jumlah momen lenyap dan panjang dukungan spasial filter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang filter, ukuran dukungan, serta koefisien eksak wavelet db2 (Daubechies-4) (Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Teorema Daubechies: untuk p = N vanishing moments, panjang filter minimum ortogonal adalah 2N dan dukungan [0, 2N - 1]; koefisien analitis db2 menggunakan sqrt(3); komparasi db1, db2, db4, db8.</p>
<h4>Definisi & notasi</h4>
<p>Keluarga wavelet Daubechies dbN adalah keluarga wavelet ortogonal bertumpuan kompak yang memaksimalkan jumlah vanishing moments N untuk panjang filter terpendek 2N (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>Panjang filter L = 2N; lebar dukungan = 2N - 1; koefisien analitis db2: h_0 = (1+sqrt(3))/(4*sqrt(2)), h_1 = (3+sqrt(3))/(4*sqrt(2)), h_2 = (3-sqrt(3))/(4*sqrt(2)), h_3 = (1-sqrt(3))/(4*sqrt(2)).</p>
<h4>Contoh & latihan</h4>
<p>Evaluasi numerik db2: dengan sqrt(3) = 1,7321 dan 4*sqrt(2) = 5,6569, diperoleh h_0 = 2,7321/5,6569 = 0,4830; h_1 = 4,7321/5,6569 = 0,8365; h_2 = 1,2679/5,6569 = 0,2241; h_3 = -0,7321/5,6569 = -0,1294. Cek ortogonalitas geser-2: h_0*h_2 + h_1*h_3 = 0,1082 - 0,1082 = 0. Latihan: Tentukan panjang filter L dan lebar dukungan untuk wavelet db4 dan db8.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan algoritma faktorisasi spektral Fejer-Riesz secara aljabar kompleks penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung syarat filter ortogonal QMF Bab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar penamaan db4 (4 vanishing moments, 8 koefisien filter) dengan D4 (sering dipakai untuk menyebut 4 koefisien filter = db2).</p>
</details>
<details open>
<summary><h3>C. Trade-off Panjang Filter, Efek Tepi, dan Komputasi pada Citra</h3></summary>
<p>Membahas alasan praktis pemilihan orde dbN sedang pada pemrosesan citra alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi keuntungan dan kerugian peningkatan orde N terhadap jumlah koefisien tepi dan biaya komputasi FWT (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Pelebaran zona koefisien terdampak batas citra; peningkatan biaya perkalian per piksel (2 * 2N = 4N); penurunan lokalisasi spasial di sekitar tepi tajam akibat dering (ringing); kompromi praktis db4 hingga db6.</p>
<h4>Definisi & notasi</h4>
<p>Trade-off panjang filter wavelet adalah pertukaran antara ketepatan representasi daerah mulus (memerlukan N besar) dan ketajaman lokalisasi tepi serta efisiensi tepi citra (memerlukan N kecil) (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Perkiraan biaya FWT 1D per piksel: 4N perkalian (naik linear dengan N); jumlah sampel ujung per level yang terdampak batas kira-kira N - 1 hingga 2N - 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada sinyal 1D dengan N_s = 1.024 sampel, penggunaan db2 (L = 4) memerlukan sekitar 2 * 4 * 1.024 = 8.192 perkalian, sedangkan db8 (L = 16) memerlukan 2 * 16 * 1.024 = 32.768 perkalian (4 kali lebih mahal). Di sekitar batas tepi, db8 juga menyentuh 4 kali lebih banyak piksel sehingga rentan memicu artefak ringing. Latihan: Bandingkan biaya perkalian FWT 1D untuk citra baris 512 piksel antara db1, db3, dan db6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyesuaian koefisien tepi khusus dengan wavelet interval.</p>
<h4>Keterkaitan</h4>
<p>Menyambung bahasan kompleksitas O(N) FWT pada Bab 12.E.</p>
<h4>Kesalahan umum</h4>
<p>Selalu memilih db10 atau db20 pada citra beresolusi kecil dengan asumsi orde lebih tinggi pasti memberi PSNR lebih baik.</p>
</details>
<details open>
<summary><h3>D. Ketidaksimetrisan Fase Daubechies dan Varian Symlets (symN)</h3></summary>
<p>Membahas fakta teoretis bahwa tidak ada wavelet ortogonal kompak simetris selain Haar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penyebab distorsi fase non-linear pada dbN dan solusi kompromi mendekati simetris melalui Symlets (Daubechies, 1992).</p>
<h4>Poin bahasan</h4>
<p>Teorema larangan simetri: satu-satunya wavelet ortogonal kompak real simetris adalah Haar; akibat asimetri berupa pergeseran letak tepi antar level; rancangan Symlets (least-asymmetric) untuk fase mendekati linear.</p>
<h4>Definisi & notasi</h4>
<p>Symlets (symN) adalah modifikasi keluarga wavelet Daubechies oleh Ingrid Daubechies yang memilih akar faktorisasi spektral secara seimbang untuk menghasilkan fase hampir linear dengan ortogonalitas tetap terjaga (Daubechies, 1992).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran deviasi fase linear diuji dari kemiringan kurva fase phi(omega) terhadap omega; panjang filter symN tetap L = 2N dengan N vanishing moments.</p>
<h4>Contoh & latihan</h4>
<p>Bandingkan susunan bobot energi db4 yang menumpuk kuat di indeks awal (tidak seimbang di kiri) dengan sym4 yang distribusi magnitudo koefisiennya jauh lebih memusat di tengah filter. Bila tepi langkah tajam dikodekan lalu dipangkas agresif pada db4, posisi tepi dapat bergeser sekitar 0,5 hingga 1 piksel dibanding sym4. Latihan: Jelaskan mengapa wavelet Haar tidak melanggar teorema larangan simetri ortogonal kompak.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyelesaian simetri eksak melalui wavelet biortogonal yang dikaji pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi secara langsung peralihan menuju wavelet biortogonal CDF 9/7 dan 5/3 pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira wavelet ortogonal kompak Daubechies memiliki sifat fase linear persis seperti filter FIR simetris biasa.</p>
</details>
<details open>
<summary><h3>E. Keluarga Coiflets dan Visualisasi Algoritma Cascade</h3></summary>
<p>Membahas wavelet dengan vanishing moments baik pada fungsi wavelet maupun fungsi penskalaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan sifat vanishing moments pada phi(t) keluarga Coiflets dan cara memplot bentuk kontinu wavelet via algoritma cascade (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Coiflets (coifN) memiliki panjang filter 6N dengan momen lenyap pada psi dan phi; kegunaan aproksimasi nilai sampel langsung tanpa proyeksi integral rumit; prinsip iterasi algoritma cascade dari filter diskret menuju aproksimasi fungsi kontinu.</p>
<h4>Definisi & notasi</h4>
<p>Coiflets adalah keluarga wavelet ortogonal hampir simetris yang dirancang agar fungsi wavelet maupun fungsi penskalaannya sama-sama memiliki vanishing moments sehingga koefisien skala awal mendekati sampel fungsi asli (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Panjang filter coifN: L = 6N; jumlah momen lenyap psi = 2N; jumlah momen lenyap phi (mulai orde k = 1) = 2N - 1; iterasi cascade: phi^(m+1) = sqrt(2) * (h * upsample(phi^(m))).</p>
<h4>Contoh & latihan</h4>
<p>Untuk coif1 (N = 1), panjang filter adalah 6 * 1 = 6 koefisien (lebih panjang dibanding db2 yang 4 koefisien), namun psi memiliki 2 momen lenyap dan phi memiliki momen pertama nol. Pada algoritma cascade, dimulai dari impuls tunggal panjang 1, setelah 3 iterasi upsampling dan konvolusi dengan filter db2 (L = 4), panjang vektor tumbuh cepat menjadi 1 -> 4 -> 10 -> 22 sampel. Latihan: Tentukan panjang filter dan jumlah momen lenyap psi dan phi untuk coif2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian matematis konvergensi titik demi titik algoritma cascade.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keluarga wavelet ortogonal sebelum masuk ke kerangka biortogonal Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan panjang filter 2N saat menaksir beban komputasi Coiflets padahal panjang filter Coiflets adalah 6N.</p>
</details>
</details>

<details open>
<summary><h2>Bab 15: Wavelet Biortogonal, Ekstensi Simetris, dan Skema Lifting</h2></summary>
<p><strong>Catatan:</strong> Membahas penghapusan kendala ortogonalitas untuk memperoleh simetri penuh, pemrosesan batas tanpa lonjakan tepi, dan implementasi cepat in-place.</p>
<details open>
<summary><h3>A. Konsep Pasangan Dual Biortogonal dan Simetri Fase Linear</h3></summary>
<p>Menjelaskan bagaimana melonggarkan syarat ortogonalitas memungkinkan simetri eksak filter analisis dan sintesis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan sifat filter ortogonal dan biortogonal serta memverifikasi kondisi perfect reconstruction biortogonal (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Pasangan dual (h_tilde, g_tilde) untuk analisis dan (h, g) untuk sintesis; sifat simetri fase linear mencegah pergeseran tepi; relasi ortogonalitas silang antara analisis dan sintesis; trade-off hilangnya kekekalan energi Parseval eksak.</p>
<h4>Definisi & notasi</h4>
<p>Basis wavelet biortogonal menggunakan dua pasang filter berbeda untuk analisis dan sintesis yang saling dual secara ortogonal, sehingga memungkinkan filter simetris berfase linear sekaligus bertumpuan kompak (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Kondisi PR biortogonal: H_tilde(z)*H(z) + H_tilde(-z)*H(-z) = 2; g[n] = (-1)^n * h_tilde[1-n]; g_tilde[n] = (-1)^n * h[1-n].</p>
<h4>Contoh & latihan</h4>
<p>Pada filter biortogonal sederhana 5/3 (LeGall), filter lolos-rendah analisis bernilai h_tilde = [-1/8, 2/8, 6/8, 2/8, -1/8] (simetris panjang 5) dan sintesis h = [1/2, 1, 1/2] (simetris panjang 3). Cek jumlah bobot h_tilde: (-1+2+6+2-1)/8 = 8/8 = 1 (faktor sqrt(2) diserap bersama sintesis). Energi Parseval tidak tepat 1, namun selisih batas Riesznya kecil dan sangat stabil. Latihan: Verifikasi bahwa jumlah bobot filter analisis lolos-tinggi 5/3, g_tilde = [-1/2, 1, -1/2], tepat bernilai 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan aljabar polinomial Bernstein untuk desain keluarga spline biortogonal.</p>
<h4>Keterkaitan</h4>
<p>Menjawab kendala asimetri wavelet Daubechies pada Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus MSE langsung dari jumlah kuadrat koefisien terbuang secara naif pada wavelet biortogonal seolah-olah Parseval berlaku eksak.</p>
</details>
<details open>
<summary><h3>B. Keluarga CDF 5/3 (Lossless) dan CDF 9/7 (Lossy) pada JPEG 2000</h3></summary>
<p>Membahas dua filter wavelet utama standar internasional JPEG 2000.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan sifat numerik, aritmetika integer, dan kegunaan CDF 5/3 vs CDF 9/7 (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Filter CDF 5/3 (LeGall) dengan koefisien rasional dyadic cocok untuk kompresi lossless berbasis integer; filter CDF 9/7 (Cohen-Daubechies-Feauveau) dengan koefisien irasional unggul untuk kompresi lossy berkinerja tinggi; keseimbangan energi dan kehalusan.</p>
<h4>Definisi & notasi</h4>
<p>CDF 5/3 dan CDF 9/7 adalah pasangan wavelet biortogonal simetris standar dalam spesifikasi JPEG 2000 (ISO/IEC 15444-1), masing-masing dioptimalkan untuk kompresi tak-rugi dan berugi (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>CDF 5/3 analisis lolos-rendah (ganjil-genap): h_tilde = [-1/8, 1/4, 3/4, 1/4, -1/8]; lolos-tinggi: g_tilde = [-1/2, 1, -1/2]. CDF 9/7 memiliki 9 tap analisis lolos-rendah dan 7 tap analisis lolos-tinggi.</p>
<h4>Contoh & latihan</h4>
<p>Terapkan filter lolos-tinggi CDF 5/3 g_tilde = [-1/2, 1, -1/2] pada tiga piksel linear x = [10, 20, 30]: keluarannya (-1/2)(10) + 1(20) + (-1/2)(30) = -5 + 20 - 15 = 0. Ini membuktikan bahwa CDF 5/3 mampu memadatkan gradien linear menjadi tepat nol tanpa pembulatan float yang merusak. Latihan: Terapkan g_tilde CDF 5/3 yang sama pada tiga piksel x = [12, 24, 28] yang mengandung patahan tepi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tahap pengodean EBCOT setelah DWT yang dirinci pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen transformasi inti pada sistem kompresi JPEG 2000 Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan koefisien desimal CDF 9/7 yang dibulatkan untuk mengklaim kompresi citra medis benar-benar lossless.</p>
</details>
<details open>
<summary><h3>C. Ekstensi Batas Simetris (Symmetric Boundary Extension)</h3></summary>
<p>Membahas penanganan tepi citra untuk mencegah lonjakan tepi palsu akibat periodisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan metode zero-padding, periodic extension, dan symmetric reflection pada tepi citra saat DWT (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Lonjakan energi semu pada zero-padding dan wrap-around; ekstensi simetris titik tengah (whole-sample symmetric / half-sample symmetric) khusus filter ganjil-panjang seperti CDF 5/3 dan 9/7; pelestarian ukuran sinyal tanpa kelebihan koefisien.</p>
<h4>Definisi & notasi</h4>
<p>Symmetric boundary extension memantulkan nilai piksel di luar batas citra secara cermin agar sinyal tetap kontinu di tepi dan tidak menimbulkan lonjakan koefisien detail palsu (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk sinyal [x0, x1, x2, x3], whole-sample symmetric (WS): [x2, x1 | x0, x1, x2, x3 | x2, x1]; half-sample symmetric (HS): [x1, x0 | x0, x1, x2, x3 | x3, x2].</p>
<h4>Contoh & latihan</h4>
<p>Diberikan baris citra [100, 102, 104, 106]. Bila digunakan zero-padding di kiri, piksel sebelah kiri x0 = 0 sehingga selisih lompatan sebesar 100. Bila digunakan half-sample symmetric, piksel kiri adalah 100 sehingga lompatan bernilai 0. Pada whole-sample symmetric, piksel kiri adalah x1 = 102 sehingga gradien linear terjaga mulus (selisih tetap 2). Latihan: Tuliskan perluasan 2 sampel kiri dan 2 sampel kanan untuk sinyal [5, 10, 15, 20, 25] menggunakan mode whole-sample symmetric.</p>
<h4>Batas Cakupan</h4>
<p>Metode ekstensi simetris yang sempurna tanpa perluasan ukuran berlaku optimal untuk filter simetris.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pembahasan artefak batas FFT/DFT Bab 4 dan Cone of Influence Bab 11.E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ekstensi periodic wrapping secara default pada citra medis berlatar hitam/terang tidak seragam sehingga tepi citra penuh noise detail.</p>
</details>
<details open>
<summary><h3>D. Skema Lifting (Predict dan Update): Implementasi Cepat In-Place</h3></summary>
<p>Membahas dekomposisi transformasi wavelet menjadi langkah prediksi dan pembaruan yang sangat hemat memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan transformasi maju dan mundur lifting CDF 5/3 secara in-place serta memverifikasi rekonstruksi eksaknya (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Tiga tahap lifting: Split (pisahkan indeks genap dan ganjil), Predict (prediksi ganjil dari tetangga genap), Update (perbarui genap dengan rata-rata detail agar nilai rata-rata terjaga); penghematan memori in-place dan pemotongan biaya operasi hingga ~50%.</p>
<h4>Definisi & notasi</h4>
<p>Skema lifting memfaktorkan filter bank wavelet menjadi rangkaian langkah prediksi dan pembaruan lokal yang dapat dihitung di tempat (in-place) dan langsung dibalik dengan membalik tanda operasinya (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>CDF 5/3 Lifting: d[n] = x[2n+1] - floor((x[2n] + x[2n+2])/2); s[n] = x[2n] + floor((d[n-1] + d[n] + 2)/4); invers tepat: x[2n] = s[n] - floor((d[n-1] + d[n] + 2)/4), x[2n+1] = d[n] + floor((x[2n] + x[2n+2])/2).</p>
<h4>Contoh & latihan</h4>
<p>Uji sinyal 4 sampel x = [10, 16, 20, 24] dengan batas pantul x[4] = x[2] = 20 dan d[-1] = d[0]. Predict: d[0] = 16 - floor((10+20)/2) = 16 - 15 = 1; d[1] = 24 - floor((20+20)/2) = 24 - 20 = 4. Update: s[0] = 10 + floor((1+1+2)/4) = 11; s[1] = 20 + floor((1+4+2)/4) = 21. Invers: x[0] = 11 - 1 = 10; x[2] = 21 - 1 = 20; x[1] = 1 + 15 = 16; x[3] = 4 + 20 = 24 (rekonstruksi bit-eksak). Latihan: Terapkan 1 langkah lifting maju CDF 5/3 pada sinyal x = [12, 18, 22, 26] dengan batas pantul yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas faktorisasi Euclidean matriks polyphase untuk sembarang filter FIR panjang.</p>
<h4>Keterkaitan</h4>
<p>Menyambung optimalisasi komputasi algoritma Mallat Bab 12.E dan mendasari JPEG 2000 lossless Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah urutan langkah invers tanpa membalik urutan (menjalankan Predict terlebih dahulu sebelum membatalkan Update).</p>
</details>
<details open>
<summary><h3>E. Integer-to-Integer Wavelet Transform untuk Kompresi Medis Lossless</h3></summary>
<p>Membahas ketahanan transformasi lifting dengan pembulatan terkontrol untuk menjamin pemulihan piksel bit-demi-bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat bit-exact reversibility pada integer lifting meski melibatkan fungsi pembulatan floor() (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Penyebab kegagalan reversibilitas pada konvolusi float biasa akibat galat pembulatan; peran operasi pengurangan lalu penjumlahan suku non-linear yang sama persis; pelebaran bit-depth (dynamic range expansion) koefisien sementara.</p>
<h4>Definisi & notasi</h4>
<p>Transformasi wavelet integer-to-integer adalah varian skema lifting yang memetakan piksel bilangan bulat menjadi koefisien bilangan bulat secara dapat dibalik bit-eksak tanpa bergantung pada ketelitian floating-point (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Langkah maju: y = x - floor(f(z)); langkah invers: x = y + floor(f(z)). Nilai floor(f(z)) selalu identik selama z belum berubah dan dievaluasi sebelum invers langkah berikutnya.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah citra medis 12-bit memiliki rentang piksel [0, 4.095]. Pada transformasi integer CDF 5/3, koefisien detail d[n] = x_odd - floor((x_even1 + x_even2)/2) dapat bernilai ekstrem dari 0 - 4.095 = -4.095 hingga 4.095 - 0 = +4.095 (memerlukan setidaknya 13-bit bertanda). Oleh sebab itu, buffer internal encoder wajib mengalokasikan ruang bit tambahan agar tidak terjadi overflow. Latihan: Tentukan rentang nilai ekstrem dan kebutuhan bit minimum bertanda untuk koefisien detail CDF 5/3 pada citra 8-bit [0, 255].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengodean entropi bit-plane sesudah transformasi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung kebutuhan kompresi medis lossless dan berlanjut ke standar JPEG 2000 pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan koefisien detail wavelet CDF 5/3 ke tipe data uint8 tanpa penanda atau rentang bit tambahan sehingga nilai negatif terpotong.</p>
</details>
</details>

<details open>
<summary><h2>Bab 16: DWT 2D Multitingkat dan Dekomposisi Sub-band pada Citra</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur piramida kuadran 2D LL/LH/HL/HH, interpretasi energi lintas skala, fusi citra multiresolusi, dan wavelet packet.</p>
<details open>
<summary><h3>A. Dekomposisi Terpisah 2D: Sub-band LL, LH, HL, dan HH</h3></summary>
<p>Menyusun transformasi 1D baris-kolom menjadi empat sub-band berarah dengan ukuran seperempat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arti fisis keempat sub-band DWT 2D satu tingkat dan menghitung ukuran masing-masing sub-band (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Urutan filterisasi baris lalu kolom dengan decimation faktor 2; karakter arah tepi LL (aproksimasi rendah), LH (tepi horizontal), HL (tepi vertikal), HH (tepi diagonal); pembagian persegi panjang berulang hanya pada LL.</p>
<h4>Definisi & notasi</h4>
<p>Dekomposisi sub-band DWT 2D membagi citra berukuran M x N menjadi empat blok berukuran (M/2) x (N/2) yang masing-masing menampung komponen aproksimasi rendah dan detail tepi horizontal, vertikal, serta diagonal (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran tiap sub-band pada tingkat j (dengan M, N kelipatan 2^j): (M / 2^j) x (N / 2^j); jumlah total sub-band untuk dekomposisi piramida L tingkat: 3L + 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 512 x 512 yang didekomposisi 3 tingkat: tingkat 1 menghasilkan LH1, HL1, HH1 masing-masing 256 x 256; tingkat 2 memecah LL1 menjadi LH2, HL2, HH2 masing-masing 128 x 128; tingkat 3 memecah LL2 menjadi LL3, LH3, HL3, HH3 masing-masing 64 x 64. Total sub-band adalah 3(3) + 1 = 10, dan total koefisien tetap 64^2 + 3(64^2) + 3(128^2) + 3(256^2) = 262.144 = 512^2. Latihan: Tentukan jumlah sub-band dan dimensi LL4 serta LH2 untuk citra 1.024 x 768 dengan DWT 4 tingkat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perluasan dekomposisi ke sub-band non-LL yang dikaji pada Subbab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Menyambung dekomposisi Haar 2D Bab 13.D menuju arsitektur piramida penuh JPEG 2000 Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira sub-band LL memiliki resolusi spasial yang sama dengan citra asli saat divisualisasikan pada skala piksel berbeda.</p>
</details>
<details open>
<summary><h3>B. Kedalaman Tingkat Dekomposisi Optimal dan Anggaran Energi</h3></summary>
<p>Membahas batas praktis level dekomposisi berdasarkan ukuran citra dan distribusi energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan level dekomposisi L yang sesuai untuk ukuran citra tertentu dan menghitung persentase energi per sub-band (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Batas maksimum teoritis L <= log2(min(M, N)); pemilihan praktis L = 3 hingga 5 pada citra alami 512–2.048 piksel; fenomena pemadatan energi > 95% di sub-band LL tingkat dalam.</p>
<h4>Definisi & notasi</h4>
<p>Kedalaman dekomposisi optimal adalah jumlah tingkat DWT saat sub-band LL masih cukup besar untuk mempertahankan struktur makro objek tanpa merusak efisiensi pengodean oleh overhead metadata (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Fraksi energi sub-band B: E_B (%) = 100 * (sum_(k in B) w_k^2) / (sum_(seluruh) w_i^2); batas kedalaman: L_maks = floor(log2(min(M, N))).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah citra 512 x 512 didekomposisi DWT ortogonal 2 tingkat dengan total energi 10.000.000. Hasil pengukuran menunjukkan energi LL2 = 9.620.000, LH2 = 120.000, HL2 = 140.000, HH2 = 30.000, LH1 = 40.000, HL1 = 40.000, dan HH1 = 10.000. Maka 96,2% energi terkonsentrasi di LL2 yang hanya berukuran 128 x 128 (6,25% dari jumlah piksel awal). Latihan: Hitung persentase energi gabungan ketiga sub-band detail tingkat 1 (LH1, HL1, HH1) pada contoh tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan level adaptif berbasis entropi Shannon yang dirinci pada Bab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat pemadatan energi DCT Bab 7 dan menjadi dasar kuantisasi sub-band JPEG 2000 Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan dekomposisi hingga LL berukuran 1 x 1 pada kompresi praktis sehingga overhead penskalaan melampaui keuntungan.</p>
</details>
<details open>
<summary><h3>C. Fusi Citra Multiresolusi (Multi-Focus dan Multimodal)</h3></summary>
<p>Membahas penggabungan dua citra sumber pada domain DWT 2D berdasarkan energi lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang aturan fusi rata-rata untuk LL dan maksimum magnitudo untuk sub-band detail LH, HL, HH (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Motivasi penggabungan citra fokus dekat/jauh atau citra medis CT/MRI; alasan menggunakan rata-rata terbobot pada LL untuk menjaga luminansi; aturan choose-max pada detail untuk mempertahankan tepi paling tajam.</p>
<h4>Definisi & notasi</h4>
<p>Fusi citra berbasis wavelet adalah proses menggabungkan koefisien sub-band dari dua atau lebih citra sumber terregistrasi menjadi satu citra komposit yang lebih informatif sebelum direkonstruksi invers DWT (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>LL_f(m,n) = 0,5 * [LL_A(m,n) + LL_B(m,n)]; D_f(m,n) = D_A(m,n) jika |D_A(m,n)| >= |D_B(m,n)|, selain itu D_B(m,n) untuk D in (LH, HL, HH).</p>
<h4>Contoh & latihan</h4>
<p>Pada satu posisi koordinat sub-band, citra fokus depan A memiliki LL_A = 120 dan HL_A = 28, sedangkan citra fokus belakang B memiliki LL_B = 116 dan HL_B = -9. Aturan fusi menghasilkan LL_f = (120 + 116)/2 = 118 dan memilih HL_f = 28 (karena |28| > |-9|), sehingga tepi tajam dari objek fokus depan tetap utuh. Latihan: Tentukan nilai fusi LL_f dan LH_f apabila LL_A = 84, LL_B = 92, LH_A = 12, dan LH_B = -19.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kedua citra sumber sudah terregistrasi spasial secara presisi sebelum DWT.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan pemisahan struktur kasar dan detail dari Subbab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil rata-rata sederhana pada sub-band detail sehingga tepi tajam justru kabur dan kontras menurun.</p>
</details>
<details open>
<summary><h3>D. Dekomposisi Non-Decimated (SWT / Algorithme a Trous)</h3></summary>
<p>Membahas solusi invariansi translasi wavelet saat aplikasi deteksi tepi atau denoising peka terhadap pergeseran piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan redundansi memori dan sifat shift-invariance DWT standar vs Stationary Wavelet Transform (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Masalah ketiadaan shift-invariance pada DWT akibat downsampling faktor 2; prinsip penghapusan downsampling dan penyisipan nol pada filter (a trous); ukuran memori (3L + 1) kali lipat citra awal; reduksi artefak Gibbs pada denoising.</p>
<h4>Definisi & notasi</h4>
<p>Stationary Wavelet Transform (SWT) atau transformasi wavelet tak-terdesimasi mempertahankan ukuran asli citra pada setiap sub-band di tiap level dengan menginterpolasi nol ke dalam koefisien filter alih-alih melakukan downsampling (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran tiap sub-band pada setiap level tetap M x N; total koefisien untuk SWT 2D L tingkat: (3L + 1) * M * N; jarak antar tap filter level j: 2^(j-1).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 x 256 yang diolah dengan SWT 2D sebanyak 3 tingkat, total sub-band adalah 3(3) + 1 = 10 sub-band yang masing-masing berukuran 256 x 256. Ini berarti diperlukan memori sebesar 10 x 65.536 = 655.360 koefisien (10 kali lebih besar dibanding DWT standar yang hanya 65.536 koefisien). Latihan: Hitung total koefisien dan rasio redundansi memori SWT 2D 4 tingkat pada citra 512 x 512.</p>
<h4>Batas Cakupan</h4>
<p>Tidak cocok untuk kompresi citra karena faktor redundansinya tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat ketidakcocokan downsampling terhadap pergeseran spasial dan mendukung denoising pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan SWT pada encoder kompresi file dengan harapan mengecilkan ukuran berkas.</p>
</details>
<details open>
<summary><h3>E. Wavelet Packet Decomposition (WPD) dan Pohon Basis Terbaik</h3></summary>
<p>Membahas pemecahan sub-band detail frekuensi tinggi secara fleksibel untuk citra bertekstur rapat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan perbedaan DWT standar dengan WPD serta menghitung jumlah kemungkinan pohon basis pada dekomposisi 2 tingkat (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Dekomposisi rekursif pada LL, LH, HL, dan HH sekaligus; keunggulan untuk citra bertekstur periodik seperti sidik jari (standar kompresi sidik jari WSQ FBI); kriteria biaya entropi Shannon untuk pemilihan basis terbaik.</p>
<h4>Definisi & notasi</h4>
<p>Wavelet Packet Decomposition (WPD) adalah generalisasi DWT yang membolehkan pembagian lanjutan pada keempat sub-band (bukan hanya LL) guna mengoptimalkan resolusi frekuensi pada wilayah frekuensi menengah hingga tinggi (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Jumlah sub-band seragam penuh pada WPD 2D kedalaman L: 4^L; jumlah pilihan pohon basis quadtree kedalaman L: N_pohon(L) = 1 + (N_pohon(L-1))^4 dengan N_pohon(0) = 1.</p>
<h4>Contoh & latihan</h4>
<p>Pada WPD 2D tingkat 1, seluruh citra terbagi menjadi 4 sub-band (2 pilihan pohon: tidak dibagi atau dibagi). Pada tingkat 2, pemecahan penuh menghasilkan 4^2 = 16 sub-band. Banyaknya kemungkinan struktur pohon basis quadtree pada kedalaman L = 2 adalah 1 + 2^4 = 1 + 16 = 17 pohon berbeda. Latihan: Hitung jumlah sub-band seragam penuh dan banyaknya pohon basis quadtree pada WPD 2D kedalaman L = 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi spesifik algoritma pencarian bottom-up Coifman-Wickerhauser secara baris kode.</p>
<h4>Keterkaitan</h4>
<p>Menyambung keterbatasan resolusi frekuensi tinggi pada DWT Bab 16.A dan perbandingan terhadap tiling STFT Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan WPD penuh 4^L untuk semua citra alami polos yang justru tidak memiliki energi signifikan pada sub-band tinggi.</p>
</details>
</details>

<details open>
<summary><h2>Bab 17: Aplikasi Kompresi dan Denoising: Wavelet Thresholding dan JPEG 2000</h2></summary>
<p><strong>Catatan:</strong> Membahas pembersihan derau Gaussian dengan penyusutan wavelet Donoho-Johnstone serta arsitektur kompresi standar JPEG 2000.</p>
<details open>
<summary><h3>A. Model Derau Gaussian Aditif dan Estimasi Sigma via MAD</h3></summary>
<p>Menjelaskan cara memperkirakan simpangan baku derau secara kokoh dari sub-band detail tertinggi HH1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung estimasi simpangan baku derau sigma dari nilai median absolut sub-band HH1 (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Model citra terderau y = f + epsilon dengan epsilon ~ N(0, sigma^2); pemisahan energi sinyal (jarang dan besar) dengan energi derau (tersebar merata di HH1); rumus kokoh Median Absolute Deviation (MAD) berskala 0,6745.</p>
<h4>Definisi & notasi</h4>
<p>Estimator MAD (Median Absolute Deviation) pada sub-band HH1 mengukur simpangan baku derau Gaussian citra secara tahan terhadap tepi objek tajam karena median tidak terpengaruh nilai pencilan ekstrem (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>sigma_topi = median(|w_k| untuk w_k in HH1) / 0,6745.</p>
<h4>Contoh & latihan</h4>
<p>Misalkan 7 nilai absolut koefisien representatif pada sub-band HH1 setelah diurutkan adalah [1,2, 2,5, 4,1, 6,75, 8,2, 11,0, 48,5] (angka 48,5 berasal dari tepi tajam citra). Nilai median berada di urutan ke-4 yaitu 6,75. Maka estimasi simpangan baku derau adalah sigma_topi = 6,75 / 0,6745 = 10,01. Bandingkan dengan rata-rata biasa yang akan sangat terdistorsi oleh angka 48,5. Latihan: Hitung estimasi sigma_topi apabila median(|HH1|) pada sebuah citra uji terukur sebesar 13,49.</p>
<h4>Batas Cakupan</h4>
<p>Hanya akurat untuk derau Gaussian putih aditif, bukan derau impulse salt-and-pepper murni.</p>
<h4>Keterkaitan</h4>
<p>Menyambung struktur sub-band HH1 Bab 16.A dan menjadi masukan langsung ambang VisuShrink Subbab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan deviasi standar sampel langsung pada HH1 sehingga kehadiran tepi kontras tinggi membesar-besarkan estimasi derau.</p>
</details>
<details open>
<summary><h3>B. Hard vs Soft Thresholding dan Ambang Universal VisuShrink</h3></summary>
<p>Membandingkan perilaku pemotongan tegas dan penyusutan kontinu dalam denoising wavelet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung ambang universal Donoho-Johnstone serta keluaran hard dan soft thresholding pada koefisien detail (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Rumus ambang universal T = sigma * sqrt(2 * ln(N)); pemotongan diskontinu pada hard thresholding (rentan lonjakan artefak); penyusutan kontinu pada soft thresholding (halus namun sedikit menurunkan kontras tepi); pengantar konsep adaptif BayesShrink.</p>
<h4>Definisi & notasi</h4>
<p>Hard thresholding membuang koefisien di bawah ambang T dan membiarkan sisanya utuh, sedangkan soft thresholding turut menyusutkan magnitudo koefisien yang bertahan sebesar T menuju nol agar fungsi transformasi bersifat kontinu (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>T_univ = sigma * sqrt(2 * ln(N)); Hard: eta_H(w) = w jika |w| >= T, else 0; Soft: eta_S(w) = sign(w) * max(|w| - T, 0).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 256 x 256 (N = 65.536 piksel) dengan sigma_topi = 10, diperoleh ln(65.536) = 11,0904, sehingga 2 * ln(N) = 22,1807 dan sqrt(22,1807) = 4,7096. Jadi ambang universal T_univ = 10 * 4,7096 = 47,10. Jika suatu koefisien detail bernilai w = -60, keluaran hard thresholding adalah -60, sedangkan soft thresholding menghasilkan -1 * (60 - 47,10) = -12,90. Latihan: Hitung T_univ untuk citra 512 x 512 (N = 262.144) dengan sigma = 8, lalu evaluasi hard dan soft thresholding untuk w = 45.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan ambang SURE (Stein's Unbiased Risk Estimate) secara analitis penuh.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep hard thresholding kompresi Haar pada Bab 13.E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai logaritma basis 10 (log10) alih-alih logaritma natural (ln) pada rumus ambang universal VisuShrink.</p>
</details>
<details open>
<summary><h3>C. Arsitektur Pipeline Kompresi JPEG 2000 (ISO/IEC 15444-1)</h3></summary>
<p>Membahas tahapan besar kompresi citra modern berbasis DWT penuh tanpa blok 8x8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan alur komponen JPEG 2000 (tiling, DC shift, ICT/RCT, DWT, kuantisasi dead-zone, EBCOT) terhadap JPEG klasik (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Pemrosesan citra utuh atau tile besar (menghilangkan artefak kotak 8x8); transformasi warna RCT (reversible untuk lossless) dan ICT (irreversible untuk lossy); transformasi DWT CDF 5/3 atau 9/7; kuantisasi skalar dead-zone seragam; pengodean entropi EBCOT.</p>
<h4>Definisi & notasi</h4>
<p>JPEG 2000 adalah standar kompresi citra generasi penerus berbasis DWT dan pengodean bit-plane EBCOT yang mendukung kompresi lossless dan lossy dalam satu arsitektur terpadu serta transmisi progresif (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Kuantisasi dead-zone JPEG 2000: q_b = sign(y_b) * floor(|y_b| / Delta_b); lebar zona nol di sekitar 0 adalah 2 * Delta_b (dua kali lipat langkah kuantisasi biasa).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah koefisien sub-band bernilai y = -37,5 dikuantisasi menggunakan dead-zone dengan langkah Delta = 10. Hasilnya q = -1 * floor(37,5 / 10) = -3. Nilai rekonstruksi tengah biasanya y_rek = sign(q) * (|q| + 0,5) * Delta = -35,0 (galat 2,5). Bila y = 9,8, maka floor(9,8 / 10) = 0 sehingga masuk zona nol. Latihan: Kuantisasi dan rekonstruksi kembali koefisien y = 44,2 dan y = -9,1 dengan langkah Delta = 12.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail konteks tabel aritmetika MQ-coder EBCOT pada level bit.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan terhadap pipeline JPEG berbasis DCT 8x8 pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira JPEG 2000 tetap memotong citra menjadi blok kecil 8x8 piksel seperti JPEG klasik.</p>
</details>
<details open>
<summary><h3>D. Konsep Bit-Plane Coding, EBCOT, dan Transmisi Progresif</h3></summary>
<p>Membahas prinsip pengodean berjenjang menurut signifikansi bit dan alokasi laju optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja pemindaian bit-plane dari MSB ke LSB pada blok kode EBCOT serta keunggulan skalabilitas SNR dan resolusi (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Pemecahan sub-band menjadi code-block (umumnya 64x64 atau 32x32); ekstraksi bit-plane dari bit paling signifikan (MSB) ke LSB; tiga pass pengodean per bit-plane (significance, refinement, cleanup); keunggulan bitstream yang dapat dipotong sewaktu-waktu (embedded).</p>
<h4>Definisi & notasi</h4>
<p>EBCOT (Embedded Block Coding with Optimal Truncation) adalah pengode aritmetika berbasis bit-plane yang mengodekan tiap blok DWT secara independen dan memadatkan bit paling informatif di awal aliran berkas (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk koefisien kuantisasi positif maksimum M, jumlah bit-plane K = floor(log2(M)) + 1; bobot nilai bit pada bidang ke-p (0 = LSB) adalah 2^p.</p>
<h4>Contoh & latihan</h4>
<p>Jika nilai koefisien kuantisasi terbesar dalam sebuah code-block adalah M = 53, maka jumlah bit-plane yang diperlukan adalah floor(log2(53)) + 1 = 5 + 1 = 6 bit-plane (bobot 32, 16, 8, 4, 2, 1). Dalam format biner, 53 = 110101_2; bit paling signifikan bernilai 1 berada pada bidang ke-5 (bobot 32). Latihan: Tentukan jumlah bit-plane dan representasi biner untuk koefisien maksimum M = 140.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema optimalisasi Lagrange multiplier penuh pada tahap Tier-2 rate control.</p>
<h4>Keterkaitan</h4>
<p>Menyambung perbandingan efisiensi entropi Huffman/RLE pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh bit pada satu koefisien dikirim sekaligus sebelum berpindah ke koefisien tetangga seperti pada pemindaian raster biasa.</p>
</details>
<details open>
<summary><h3>E. Perbandingan Kuantitatif JPEG (DCT) vs JPEG 2000 (DWT) pada Bitrate Rendah</h3></summary>
<p>Mengevaluasi artefak khas, dukungan ROI, dan pertukaran kompleksitas komputasi kedua standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan rasio kompresi, laju bit (bpp), artefak visual, dan dukungan Region of Interest antara JPEG dan JPEG 2000 (Taubman & Marcellin, 2002).</p>
<h4>Poin bahasan</h4>
<p>Artefak blocking 8x8 tajam pada JPEG di bawah 0,3 bpp vs pengaburan halus (blurring) dan ringing ringan pada JPEG 2000; keunggulan ROI coding (max-shift) pada citra medis dan satelit; kompleksitas komputasi encoder JPEG 2000 yang lebih tinggi.</p>
<h4>Definisi & notasi</h4>
<p>Evaluasi laju-distorsi (rate-distortion) membandingkan kualitas rekonstruksi PSNR/SSIM antara dua algoritma kompresi pada anggaran bitrate bit-per-pixel (bpp) yang setara (Taubman & Marcellin, 2002).</p>
<h4>Rumus & prosedur</h4>
<p>bpp = (ukuran_berkas_terkompresi_bit) / (M * N); rasio kompresi CR = bit_depth_awal / bpp.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah citra grayscale 8-bit ukuran 1.024 x 1.024 (1.048.576 piksel, ukuran mentah 1.048.576 byte) dikompresi menjadi 32.768 byte (262.144 bit). Maka bitrate adalah 262.144 / 1.048.576 = 0,25 bpp dan rasio kompresinya CR = 8 / 0,25 = 32 : 1. Pada bitrate ekstrem 0,25 bpp, JPEG klasik menampakkan kotak 8x8 jelas sedangkan JPEG 2000 umumnya unggul 1,5 hingga 3 dB PSNR. Latihan: Hitung bpp dan rasio kompresi bila citra RGB 24-bit 512 x 512 dikompresi menjadi berkas berukuran 49.152 byte.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi tidak memasukkan codec modern berbasis video intra seperti AVIF atau HEIF.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan analisis kompresi DCT Bab 8–9 dan kompresi DWT Bab 15–17.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan JPEG 2000 selalu lebih cepat dikodekan di perangkat rendah daya dibanding JPEG klasik.</p>
</details>
</details>

<details open>
<summary><h2>Bab 18: Watermarking Citra Digital di Domain Transformasi (DCT dan DWT)</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip penyisipan tanda air digital tak terlihat yang tahan kompresi, serangan spasial, dan upaya pemalsuan.</p>
<details open>
<summary><h3>A. Tiga Pilar Watermarking: Imperceptibility, Robustness, dan Capacity</h3></summary>
<p>Memahami segitiga pertukaran desain tanda air digital serta perbedaan domain spasial vs transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pertukaran antara ketidakterlihatan, ketahanan, dan kapasitas bit pada watermarking domain transformasi (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Segitiga trade-off: imperceptibility (PSNR/SSIM tinggi), robustness (tahan kompresi, derau, crop), dan capacity (jumlah bit payload); alasan penyisipan di frekuensi menengah (mid-band) lebih unggul dibanding LSB spasial.</p>
<h4>Definisi & notasi</h4>
<p>Digital image watermarking adalah teknik menyisipkan informasi identitas atau integritas secara tidak kasat mata ke dalam sinyal citra sehingga tetap bertahan terhadap operasi pemrosesan normal (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Ukuran ketahanan biner: BER = (jumlah_bit_salah) / (total_bit_watermark); Korelasi Ternormalisasi NC = sum(W * W_ext) / sqrt(sum(W^2) * sum(W_ext^2)).</p>
<h4>Contoh & latihan</h4>
<p>Sebuah watermark logo biner berukuran 32 x 32 (1.024 bit) diekstraksi setelah citra dikompresi ulang JPEG Q=70. Ditemukan 28 bit tidak cocok dengan watermark asli. Maka Bit Error Rate (BER) sebesar 28 / 1.024 = 0,0273 (2,73%), artinya 97,27% bit watermark berhasil pulih. Latihan: Jika watermark 64 x 64 diekstraksi dan mengalami 102 bit galat, hitung BER dan persentase akurasi pemulihan bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas watermarking video temporal atau tanda air kriptografis berbasis blockchain.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat kepekaan frekuensi manusia (CSF) dari Bab 8 dan pemadatan energi Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan watermark kuat di frekuensi rendah DC (merusak kecerahan visual) atau frekuensi sangat tinggi HH1 (langsung terhapus kompresi JPEG).</p>
</details>
<details open>
<summary><h3>B. Penyisipan Spread-Spectrum Multiplikatif di Domain DCT Mid-Band</h3></summary>
<p>Membahas skema penyisipan tahan gangguan Cox berbasis faktor skala alpha dan deteksi korelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan penyisipan dan ekstraksi korelasi spread-spectrum multiplikatif pada koefisien DCT mid-band (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan K koefisien DCT terbesar (kecuali DC) atau mid-band; rumus multiplikatif c'_i = c_i * (1 + alpha * w_i) vs aditif; keuntungan multiplikatif yang otomatis mengikuti magnitudo koefisien lokal (visual masking); deteksi non-blind menggunakan korelasi.</p>
<h4>Definisi & notasi</h4>
<p>Spread-spectrum watermarking menyebarkan energi tanda air lemah ke banyak koefisien transformasi frekuensi agar sulit dilihat mata maupun dihapus tanpa merusak kualitas citra secara parah (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Penyisipan multiplikatif: c'_i = c_i * (1 + alpha * w_i); ekstraksi non-blind: w_ext,i = (c'_i - c_i) / (alpha * c_i) untuk c_i != 0.</p>
<h4>Contoh & latihan</h4>
<p>Misalkan dua koefisien DCT mid-band adalah c = [120, -80], bit watermark ternormalisasi w = [+1, -1], dan faktor kekuatan alpha = 0,05. Penyisipan menghasilkan c'_1 = 120 * (1 + 0,05) = 126,0 dan c'_2 = -80 * (1 - 0,05) = -76,0. Saat ekstraksi non-blind dengan citra asli diketahui, w_ext,1 = (126 - 120)/(0,05*120) = +1,0 dan w_ext,2 = (-76 - (-80))/(0,05*(-80)) = -1,0. Latihan: Hitung nilai koefisien terwatermark c'_i jika c = [200, 150], w = [-1, +1], dan alpha = 0,04.</p>
<h4>Batas Cakupan</h4>
<p>Skema multiplikatif murni Cox membutuhkan citra asli saat ekstraksi (non-blind).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan blok DCT 8x8 yang sudah dipelajari pada Bab 7 dan Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memilih nilai alpha terlalu besar (misalnya 0,5) sehingga menimbulkan artefak pola bergelombang di area langit polos.</p>
</details>
<details open>
<summary><h3>C. Watermarking DCT Blind Berbasis Perbandingan Pasangan Koefisien</h3></summary>
<p>Membahas penyisipan bit biner yang dapat diekstraksi tanpa memerlukan citra asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penyisipan dan aturan keputusan blind watermark menggunakan selisih pasangan koefisien DCT mid-band (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan sepasang koefisien mid-band (u1, v1) dan (u2, v2) pada tiap blok 8x8; konvensi bit 1 memaksa c1 - c2 > d dan bit 0 memaksa c2 - c1 > d; peran margin ketahanan d terhadap kuantisasi JPEG.</p>
<h4>Definisi & notasi</h4>
<p>Blind watermarking memungkinkan detektor mengekstrak bit tanda air secara langsung dari citra uji tanpa membutuhkan akses ke citra asli yang belum ditandai (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk bit = 1, pastikan c1 - c2 >= d (jika kurang, naikkan c1 dan turunkan c2 masing-masing sebesar delta); untuk bit = 0, pastikan c2 - c1 >= d. Ekstraksi: bit = 1 jika c1 > c2, else 0.</p>
<h4>Contoh & latihan</h4>
<p>Pada sebuah blok DCT 8x8, pasangan koefisien mid-band bernilai c1 = 18 dan c2 = 22 dengan margin minimum d = 10. Untuk menyisipkan bit 1, dibutuhkan selisih c1 - c2 >= 10, padahal selisih saat ini -4 (kekurangan 14). Koreksi simetris membagi kekurangan dua: c1' = 18 + 7 = 25 dan c2' = 22 - 7 = 15, sehingga selisih menjadi 10 tepat. Latihan: Tentukan pasangan koefisien baru (c1', c2') bila c1 = 30, c2 = 26, d = 12, dan bit yang ingin disisipkan adalah 0.</p>
<h4>Batas Cakupan</h4>
<p>Rentan terhadap serangan pemotongan (cropping) atau rotasi kecuali dilengkapi sinkronisasi geometris.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme kuantisasi pasangan blok DCT pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai margin d lebih kecil dari langkah kuantisasi JPEG mid-band sehingga bit mudah terbalik saat disimpan ulang.</p>
</details>
<details open>
<summary><h3>D. Watermarking Multiresolusi di Domain DWT (Sub-band LH dan HL)</h3></summary>
<p>Membahas penyisipan watermark di domain wavelet serta strategi penyisipan hibrida DWT-DCT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan penyisipan aditif/kuantisasi pada sub-band LH/HL tingkat 2 dan menjelaskan ketahanannya terhadap skala (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan sub-band LL2/LH2/HL2 terhadap kompresi dan pengubahan ukuran; cara penyebaran watermark pseudo-random pada koefisien detail; konsep hibrida DWT-DCT untuk meningkatkan ketahanan terhadap kompresi JPEG.</p>
<h4>Definisi & notasi</h4>
<p>Watermarking domain DWT menyisipkan tanda air ke dalam sub-band resolusi menengah sehingga energi tanda air terlokalisasi baik pada ruang maupun skala frekuensi (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Penyisipan aditif pada koefisien sub-band terpilih: w'_B(m, n) = w_B(m, n) + k * m_wm(m, n), dengan k kekuatan penyisipan dan m_wm in (-1, +1).</p>
<h4>Contoh & latihan</h4>
<p>Pada sub-band HL2 citra 512 x 512 (ukuran 128 x 128), terdapat 16.384 koefisien. Jika disisipkan 1 bit watermark per 4 koefisien secara redundan, kapasitas bersih mencapai 4.096 bit (watermark 64 x 64). Dengan k = 4, pergeseran rata-rata energi per koefisien yang diubah adalah 4^2 = 16, namun karena tersebar hanya pada 1/16 luas citra total, kontribusi MSE global hanya sekitar 16 / 16 = 1,0 (PSNR tetap > 48 dB). Latihan: Hitung kontribusi MSE global apabila k dinaikkan menjadi 8 pada konfigurasi sub-band yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas watermarking hibrida DWT-SVD kompleks secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan pemisahan energi sub-band Bab 16.B dan mendukung ketahanan kompresi JPEG 2000 Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan payload watermark ke dalam sub-band HH1 tingkat 1 yang langsung dipangkas pada kompresi atau denoising.</p>
</details>
<details open>
<summary><h3>E. Evaluasi Serangan: Kompresi Ulang, Derau, Filter, dan Sinkronisasi Geometris</h3></summary>
<p>Membahas protokol pengujian ketahanan watermark terhadap transformasi pemrosesan sinyal umum dan geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang matriks uji ketahanan watermark dan mengidentifikasi penyebab kegagalan ekstraksi akibat serangan geometris (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Serangan pemrosesan sinyal: kompresi JPEG Q=50, Gaussian noise, median filter 3x3; serangan geometris: cropping, scaling, rotasi kecil 1–5 derajat; penyebab desinkronisasi pembacaan indeks blok; strategi penanda sinkronisasi atau log-polar FFT.</p>
<h4>Definisi & notasi</h4>
<p>Serangan geometris terhadap watermarking adalah manipulasi spasial (seperti rotasi atau cropping) yang tidak selalu menghapus energi watermark tetapi menggeser posisi koordinat koefisien sehingga detektor kehilangan sinkronisasi (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk citra N x N yang dirotasi sebesar sudut theta kecil, pergeseran piksel di sudut citra mendekati delta_r = (N / sqrt(2)) * sin(theta).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra 512 x 512, rotasi sebesar 2 derajat saja menggeser sudut citra sejauh (512 / 1,4142) * sin(2 deg) = 362,04 * 0,0349 = 12,64 piksel. Pergeseran ini lebih besar daripada ukuran satu blok DCT 8x8, sehingga detektor blind DCT tanpa sinkronisasi otomatis mengalami lonjakan BER mendekati 50% (tebakan acak). Latihan: Hitung pergeseran piksel sudut pada citra 1.024 x 1.024 jika mengalami rotasi 1,5 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian teori keamanan kriptografis serangan kolusi penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat rotasi DFT 2D Bab 4.E dan evaluasi metrik BER Subbab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Menguji ketahanan watermark hanya terhadap derau ringan lalu mengklaim skema tahan segala serangan tanpa menguji rotasi dan cropping.</p>
</details>
</details>

<details open>
<summary><h2>Bab 19: Forensik Citra Berbasis Transformasi dan Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Membahas deteksi manipulasi citra digital melalui jejak kuantisasi DCT, analisis spektrum resampling, konsistensi derau wavelet, serta katalog rujukan buku teks primer.</p>
<details open>
<summary><h3>A. Deteksi Kompresi Ganda JPEG (Double JPEG Compression) via Histogram DCT</h3></summary>
<p>Membahas artefak periodik unik akibat pengkuantisasian dua kali dengan matriks Q berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali pola puncak dan lembah periodik pada histogram koefisien DCT akibat kompresi ganda JPEG (Wallace, 1991).</p>
<h4>Poin bahasan</h4>
<p>Proses penyimpanan ulang citra JPEG dengan faktor kualitas Q2 berbeda dari Q1; munculnya efek sisir (comb effect) atau selang nol periodik dalam histogram koefisien DCT; perbedaan wilayah asli (kompresi ganda) vs tempelan copy-paste (kompresi tunggal atau tidak selaras).</p>
<h4>Definisi & notasi</h4>
<p>Double JPEG compression detection menganalisis periodisitas tidak alami pada histogram koefisien DCT blok 8x8 yang terbentuk ketika nilai integer hasil dekuantisasi Q1 dikuantisasi ulang oleh langkah Q2 (Wallace, 1991).</p>
<h4>Rumus & prosedur</h4>
<p>Pemetaan kuantisasi ganda: q2(k) = round( (round(c / q1) * q1) / q2 ). Jika q1 dan q2 tidak saling membagi bulat, beberapa bin nilai q2 menjadi kosong atau menumpuk ganda.</p>
<h4>Contoh & latihan</h4>
<p>Uji nilai koefisien c dari 0 hingga 12 dengan q1 = 3 diikuti q2 = 2: kelipatan q1 adalah 0, 3, 6, 9, 12. Setelah dibagi q2 = 2 lalu dibulatkan (round-half-up), hasilnya berturut-turut: 0, 2, 3, 5, 6. Terlihat bin nilai 1 dan 4 tidak terisi sama sekali (kosong periodik), membentuk celah tajam pada histogram DCT. Latihan: Lakukan pemetaan ganda untuk kelipatan q1 = 4 (nilai 0, 4, 8, 12, 16) menuju langkah q2 = 3.</p>
<h4>Batas Cakupan</h4>
<p>Jejak histogram ganda ini melemah jika Q1 = Q2 atau jika citra sempat diperkecil (resized) sebelum disimpan ulang.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme tabel kuantisasi JPEG pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu-satunya bukti manipulasi adalah perbedaan warna visual padahal histogram DCT mampu mengungkap penyimpanan ulang.</p>
</details>
<details open>
<summary><h3>B. Deteksi Ketidakselarasan Grid Blok 8x8 (Block Artifact Grid / BAG)</h3></summary>
<p>Membahas identifikasi area tempelan (splicing) yang tidak sejajar dengan kisi blok DCT latar belakang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara mendeteksi batas blok 8x8 dan pergeseran fase grid pada kasus penyuntingan splicing citra JPEG (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Asal mula artefak batas blok di indeks kelipatan 8 akibat kuantisasi independen tiap blok 8x8; perubahan posisi fase (x mod 8, y mod 8) saat potongan objek ditempelkan sembarangan; ekstraksi gradien periodisitas tepi blok.</p>
<h4>Definisi & notasi</h4>
<p>Analisis Block Artifact Grid (BAG) memetakan ketidakkontinuitas tepi blok 8x8 pada seluruh citra untuk mengungkap objek tempelan yang memiliki kisi kompresi bergeser terhadap latar belakang (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Sinyal profil tepi horizontal sederhana: G_h(x) = sum_y |f(x, y) - f(x-1, y)|; energi puncak kuat muncul pada posisi x = 8k + phi_x dengan fase kisi phi_x in (0..7).</p>
<h4>Contoh & latihan</h4>
<p>Pada citra JPEG asli, puncak profil selisih antar kolom terukur teratur pada kolom 8, 16, 24, 32 (fase phi_x = 0). Namun, pada sebuah area persegi panjang yang dicurigai, puncak justru muncul di kolom 11, 19, 27, 35 (fase phi_x = 3). Ketidakselarasan sebesar 3 piksel ini menjadi indikator kuat area tempelan dari berkas lain. Latihan: Tentukan fase kisi phi_x dan besar pergeseran apabila puncak objek ditemukan pada kolom 14, 22, dan 30 terhadap latar berfase 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak efektif bila seluruh citra hanya disimpan dalam format PNG/RAW tanpa pernah mengalami kompresi JPEG sebelumnya.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep pemrosesan independen blok 8x8 JPEG Bab 8.A.</p>
<h4>Kesalahan umum</h4>
<p>Langsung memotong piksel acak lalu mengira tidak ada jejak blok karena batas tempelan sudah diperhalus dengan feathering.</p>
</details>
<details open>
<summary><h3>C. Deteksi Resampling dan Interpolasi pada Spektrum Fourier 2D</h3></summary>
<p>Membahas jejak korelasi periodik antar piksel hasil penskalaan atau rotasi menggunakan puncak tajam pada FFT 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi puncak periodik pada spektrum Fourier peta probabilitas resampling saat citra diperbesar dengan faktor tertentu (Gonzalez & Woods, 2018).</p>
<h4>Poin bahasan</h4>
<p>Interpolasi bilinear atau bikubik menciptakan korelasi periodik antar tetangga piksel; ekstraksi peta residu turunan kedua atau probabilitas EM; munculnya pasangan puncak tajam simetris di spektrum magnitudo FFT 2D di luar pusat DC.</p>
<h4>Definisi & notasi</h4>
<p>Deteksi resampling memanfaatkan periodisitas statistik antar piksel hasil interpolasi yang muncul sebagai titik-titik puncak terang (peaks) di domain frekuensi Fourier 2D (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk faktor pembesaran s > 1, frekuensi puncak ternormalisasi utama muncul di |f_p| = 1/s (atau |omega_p| = 2*pi/s radian/piksel) serta harmoniknya.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah objek hasil tempelan diperbesar sebesar s = 1,25 kali (125%) menggunakan interpolasi bikubik. Pada spektrum Fourier 2D ternormalisasi (rentang frekuensi -0,5 hingga +0,5 siklus/piksel), puncak utama akibat korelasi periodik seharusnya muncul di sekitar f_p = 1 - 1/1,25 = 0,20 siklus/piksel dan -0,20 siklus/piksel. Pada citra berukuran N = 512, jarak puncak dari pusat DC adalah 0,20 x 512 = 102,4 piksel. Latihan: Hitung lokasi puncak frekuensi ternormalisasi dan jaraknya dalam piksel dari pusat DC untuk citra N = 512 yang diperbesar s = 1,5 kali.</p>
<h4>Batas Cakupan</h4>
<p>Kompresi JPEG sangat agresif (kualitas rendah) dapat menenggelamkan puncak spektrum resampling.</p>
<h4>Keterkaitan</h4>
<p>Menyambung sifat pergeseran dan interpretasi frekuensi spektrum DFT/FFT 2D Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mencari puncak resampling langsung pada spektrum FFT citra asli tanpa terlebih dahulu menghitung peta residu interpolasi.</p>
</details>
<details open>
<summary><h3>D. Analisis Inkonsistensi Derau Sensor di Sub-band Wavelet HH1</h3></summary>
<p>Membahas pemetaan peta variansi derau lokal berbasis MAD untuk menyingkap wilayah suntingan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan estimasi sigma lokal sub-band HH1 antar blok citra guna mendeteksi anomali penambahan atau penghapusan derau akibat manipulasi (Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Pembagian sub-band HH1 menjadi jendela kecil (misalnya 32x32 atau 64x64); estimasi sigma_lokal menggunakan rumus MAD di tiap jendela; identifikasi area halus sintetis (sigma terlalu rendah) atau area tempelan dari kamera lain (sigma jauh berbeda).</p>
<h4>Definisi & notasi</h4>
<p>Deteksi inkonsistensi derau wavelet memetakan distribusi simpangan baku derau frekuensi tinggi pada sub-band HH1 secara lokal untuk mengidentifikasi daerah yang tidak sesuai dengan profil sensor asli citra (Mallat, 2009).</p>
<h4>Rumus & prosedur</h4>
<p>Untuk setiap blok B pada sub-band HH1: sigma_B = median(|w_k| untuk w_k in B) / 0,6745; indikator anomali relatif R_B = |sigma_B - sigma_global| / sigma_global.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah citra potret dibagi menjadi blok-blok analisis HH1. Estimasi derau sensor global latar belakang adalah sigma_global = 4,2. Namun, pada 3 blok di area pipi/latar yang dicurigai disunting halus atau ditempel dari kamera lain, terukur sigma_B = 1,4. Nilai deviasi relatifnya R_B = |1,4 - 4,2| / 4,2 = 0,667 (selisih 66,7%), menandakan anomali kuat ketidakkonsistenan derau. Latihan: Jika suatu blok tempelan terukur memiliki sigma_B = 6,3 terhadap sigma_global = 4,2, hitung deviasi relatif R_B.</p>
<h4>Batas Cakupan</h4>
<p>Daerah dengan saturasi putih penuh (overexposed) atau hitam pekat dapat memiliki variansi derau terpotong secara alami.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan estimator MAD HH1 dari Bab 17.A sebagai alat uji keaslian citra.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan seluruh daerah polos langit berderau rendah dengan manipulasi tanpa menguji perbedaan rasio terhadap latar sejenis.</p>
</details>
<details open>
<summary><h3>E. Etika Pelaporan Forensik dan Daftar Pustaka Utama Buku 24</h3></summary>
<p>Merangkum keterbatasan bukti forensik citra serta menyajikan katalog lengkap 8 rujukan primer terverifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan prinsip kehati-hatian pelaporan analisis forensik citra dan memetakan kedelapan rujukan primer transformasi citra (Gonzalez & Woods, 2018; Mallat, 2009).</p>
<h4>Poin bahasan</h4>
<p>Prinsip bukti probabilistik (tidak ada satu metode tunggal yang mutlak); kebutuhan triangulasi lintas fitur (BAG + double JPEG + noise HH1); penyajian daftar pustaka terverifikasi buku teks dan makalah seminal klasik.</p>
<h4>Definisi & notasi</h4>
<p>Pelaporan forensik citra berbasis transformasi wajib menyatakan batas keyakinan teknis, kemungkinan false positive akibat pemrosesan ulang media sosial, serta bersandar pada referensi ilmiah primer terverifikasi (Gonzalez & Woods, 2018).</p>
<h4>Rumus & prosedur</h4>
<p>Daftar Pustaka Utama: (1) Gonzalez, R. C., & Woods, R. E. (2018), Digital Image Processing, 4th Ed., Pearson, ISBN 978-0-13-335672-4. (2) Mallat, S. (2009), A Wavelet Tour of Signal Processing: The Sparse Way, 3rd Ed., Academic Press, ISBN 978-0-12-374370-1. (3) Daubechies, I. (1992), Ten Lectures on Wavelets, SIAM, ISBN 978-0-89871-274-2. (4) Taubman, D. S., & Marcellin, M. W. (2002), JPEG2000: Image Compression Fundamentals, Standards and Practice, Springer, ISBN 978-0-7923-7519-7. (5) Cooley, J. W., & Tukey, J. W. (1965), Math. Comp. 19(90), 297-301. (6) Ahmed, N., Natarajan, T., & Rao, K. R. (1974), IEEE Trans. Computers 23(1), 90-93. (7) Mallat, S. G. (1989), IEEE Trans. PAMI 11(7), 674-693. (8) Wallace, G. K. (1991), Commun. ACM 34(4), 30-44.</p>
<h4>Contoh & latihan</h4>
<p>Sebuah pemeriksaan citra berita menemukan anomali double JPEG positif, namun uji resampling negatif dan inkonsistensi derau HH1 hanya 8% (di bawah ambang). Pelaporan yang benar menyatakan: ditemukan indikasi kompresi ulang, tetapi belum cukup bukti teknis untuk menyimpulkan penyuntingan isi spasial (false positive media sosial mungkin terjadi). Jika akurasi detektor 90% dan prevalensi manipulasi 10%, menurut Teorema Bayes peluang citra benar-benar dipalsukan saat alarm berbunyi adalah (0,9*0,1)/(0,9*0,1 + 0,1*0,9) = 0,50 (50%). Latihan: Hitung probabilitas posterior manipulasi menggunakan Teorema Bayes jika sensitivitas detektor 95%, false positive rate 5%, dan prevalensi awal manipulasi 2%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup metode forensik citra generatif berbasis deep learning yang berada pada cakupan buku pembelajaran mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian 19 bab transformasi citra dari teori Fourier hingga aplikasi forensik terapan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan keaslian atau pemalsuan mutlak hanya dari satu skor metrik forensik tunggal tanpa memperhatikan efek base-rate.</p>
</details>
</details>
