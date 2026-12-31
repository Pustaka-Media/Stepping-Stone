<h1>Blueprint Buku 40: Optika Fourier dan Pengolahan Sinyal Optik</h1>

- **Bidang:** 03. FISIKA
- **Cabang:** 03. Fisika Atom, Molekul, dan Optik
- **Rumpun:** Optika Klasik
- **Nomor Slot:** 142 (Tab 03 Baris 149)
- **Judul Kerja:** Optika Fourier dan Pengolahan Sinyal Optik: Dari Transformasi Spasial ke Sistem 4f
- **Bahasa:** Bahasa Indonesia baku (EYD V)
- **Sasaran Pembaca:** Mahasiswa tingkat lanjut fisika/teknik elektro, peneliti fotonika, serta insinyur optika terapan yang membutuhkan jembatan matematis sekaligus desain eksperimen meja optik sistem 4f.
- **Prasyarat:** Kalkulus vektor dan transformasi Fourier kontinu, elektromagnetisme dasar, serta optika geometri dan gelombang dasar.
- **Sumber Primer Otoritatif:**
  - **[S1]** Goodman, J. W. (2017). *Introduction to Fourier Optics* (4th ed.). Macmillan Learning. ISBN `978-1-319-11916-4`. https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166
  - **[S2]** Saleh, B. E. A., &amp; Teich, M. C. (2019). *Fundamentals of Photonics* (3rd ed., 2-Volume Set). Wiley. ISBN `978-1-119-50687-4`. https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819
  - **[S3]** Hecht, E. (2017). *Optics* (5th ed.). Pearson. ISBN `978-0-13-397722-6`. https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420
  - **[S4]** Born, M., &amp; Wolf, E. (2019). *Principles of Optics* (7th ed., 60th Anniversary Edition). Cambridge University Press. ISBN `978-1-108-47743-7`. https://www.cambridge.org/gb/universitypress/subjects/physics/optics-optoelectronics-and-photonics/principles-optics-60th-anniversary-edition-7th-edition

<h2>Ringkasan Eksekutif</h2>

Buku ini menyusun perjalanan konseptual dan praktis dari representasi frekuensi spasial medan skalar hingga perancangan, penyaringan spasial, korelasi optik, serta kalibrasi meja optik sistem 4f. Seluruh penurunan matematis berakar pada sumber primer terverifikasi [S1]–[S4] dengan contoh numerik terhitung pada setiap subbab.

<h2>Daftar Bab Buku 40</h2>

Terdiri atas 18 bab dan 95 subbab dengan variasi kepadatan 5–6 subbab per bab. Bagian I (Bab 1–6) membangun fondasi transformasi Fourier 2D, difraksi skalar, spektrum sudut, Fresnel, dan Fraunhofer. Bagian II (Bab 7–12) membahas transformasi Fourier oleh lensa, arsitektur 4f, penyaringan spasial, fasa kontras Zernike, dan optika schlieren. Bagian III (Bab 13–18) mencakup pencitraan kisi Abbe/Talbot, korelasi optik VanderLugt dan JTC, pengolahan citra inkoheren/hibrida, modulator cahaya spasial (SLM), efek aberasi dan apodisasi, hingga prosedur kalibrasi eksperimen meja optik.

<details>
<summary><h2>Bab 1: Fondasi Medan Optik dan Representasi Frekuensi Spasial</h2></summary>

<strong>Catatan:</strong> Membangun bahasa matematis transformasi Fourier dua dimensi bagi medan skalar monokromatik pada bidang transversal (x, y) merujuk Goodman [S1] dan Saleh &amp; Teich [S2], tanpa masuk ke algoritma DSP digital.

<details>
<summary><h3>A. Gelombang Bidang dan Bilangan Gelombang Transversal</h3></summary>

<p>Menghubungkan sudut rambat gelombang bidang miring dengan frekuensi spasial transversal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan pasangan (fx, fy) dari arah gelombang bidang monokromatik dan memetakan periode spasial Λx sesuai [S1] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Persamaan gelombang bidang U(x,y,z) = A exp[i(kx x + ky y + kz z)]; identitas kx = 2π fx = k cos α; relasi Λx = 1/fx; batas fx² + fy² ≤ 1/λ².</p>

<h4>Definisi &amp; notasi</h4>
<p>α, β arah kosinus terhadap sumbu x, y; fx = α/λ (siklus/m); fy = β/λ (siklus/m); k = 2π/λ (rad/m); λ panjang gelombang vakum [S1], [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung k = 2π/λ; tentukan α = sin θx untuk kemiringan murni di bidang xz; hitung fx = α/λ; verifikasi kz = √(k² − kx² − ky²) bernilai riil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser He-Ne (λ = 632,8 nm) merambat miring θx = 12,0° di bidang xz. Frekuensi spasial fx = sin(12,0°)/632,8×10⁻⁶ mm = 328,6 siklus/mm dan periode transversal Λx = 3,04 µm. Latihan: hitung fx bila θx = 6,0°. Kunci jawaban: 165,2 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Hanya untuk medium homogen isotropik linier bebas rugi. Efek polarisasi vektor dibahas di buku elektromagnetisme terpisah.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar definisi spektrum sudut Bab 3 dan peta bidang fokus Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menulis fx = k sin θx alih-alih (sin θx)/λ, sehingga melenceng sebesar faktor 2π [S1].</p>

</details>

<details>
<summary><h3>B. Transformasi Fourier Dua Dimensi untuk Medan Kompleks</h3></summary>

<p>Mengurai distribusi medan kompleks U(x,y) ke dalam superposisi harmonik spasial A(fx,fy).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merumuskan integral Fourier maju dan invers 2D serta memahami syarat keterintegralan energi terbatas [S1] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Definisi integral Fourier 2D; syarat Dirichlet dan kelas fungsi energi terhingga; simetri Hermitian untuk medan bernilai riil; pemisahan variabel (separable).</p>

<h4>Definisi &amp; notasi</h4>
<p>U(x,y) amplitudo kompleks (V/m); F{U} = A(fx,fy) spektrum spasial (V·m); variabel konjugat (x, fx) dan (y, fy) tanpa faktor 2π pada inti eksponen [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi apakah U(x,y) = Ux(x)Uy(y) dapat dipisahkan; hitung ∫Ux(x)e^(−i2πfxx)dx; kalikan hasil untuk komponen y; cek Parseval ∬|U|² = ∬|A|².</p>

<h4>Contoh &amp; latihan</h4>
<p>Apertur Gauss 1D U(x) = exp(−π(x/w)²) dengan w = 0,40 mm menghasilkan spektrum A(fx) = w exp(−π(w·fx)²). Pada fx = 1/w = 2,50 siklus/mm, amplitudo turun menjadi exp(−π) = 0,0432. Latihan: tentukan nilai fx saat |A(fx)|/A(0) = e^(−1). Kunci jawaban: fx = 1/(w√π) = 1,41 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Mengasumsikan medan terdefinisi kontinu di bidang R². Diskretisasi FFT berada pada ranah bidang 08 (Ilmu Komputer).</p>

<h4>Keterkaitan</h4>
<p>Memakai konsep frekuensi spasial 1.A; dipakai langsung untuk sifat penskalaan 1.C.</p>

<h4>Kesalahan umum</h4>
<p>Memakai konvensi frekuensi sudut ωx tanpa menyesuaikan faktor normalisasi 1/(2π)² pada transformasi invers [S1].</p>

</details>

<details>
<summary><h3>C. Teorema Pergeseran, Penskalaan, dan Konvolusi Spasial</h3></summary>

<p>Menerapkan aljabar Fourier guna mempercepat analisis apertur tergeser dan diperbesar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan dan memakai teorema geser, skala, dan konvolusi 2D pada transformasi medan optik [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Teorema pergeseran U(x−x0,y−y0) ↔ e^(−i2π(fxx0+fyy0)) A; penskalaan U(ax,by); teorema konvolusi F{g*h} = G·H; teorema Parseval untuk konservasi daya.</p>

<h4>Definisi &amp; notasi</h4>
<p>x0, y0 pergeseran lateral (m); a, b faktor skala nir-dimensi; tanda * untuk konvolusi 2D; P = ∬|U|² dx dy daya optik total [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ganti variabel u = ax−x0 dalam integral Fourier; pisahkan faktor fasa linier di luar integral; terapkan |a·b|⁻¹ pada amplitudo; verifikasi satuan hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Celah selebar w1 = 0,20 mm diperkecil menjadi w2 = 0,08 mm (faktor skala a = w1/w2 = 2,50). Lobus utama spektrum melebar 2,50×: nol pertama bergeser dari 1/w1 = 5,00 siklus/mm menjadi 1/w2 = 12,50 siklus/mm. Latihan: bila celah digeser x0 = 0,50 mm, hitung beda fasa di fx = 4,00 siklus/mm. Kunci jawaban: −2π(0,50)(4,00) = −4π rad (setara 0 rad).</p>

<h4>Batas Cakupan</h4>
<p>Sifat konvolusi hanya berlaku untuk sistem linier invarian-pergeseran; tidak berlaku pada aberasi luar-sumbu berat.</p>

<h4>Keterkaitan</h4>
<p>Memperluas 1.B menuju pemodelan sistem optik LSI di subbab 1.D.</p>

<h4>Kesalahan umum</h4>
<p>Melupakan faktor 1/|ab| di depan spektrum saat memperkecil bukaan sehingga total energi Parseval tidak lestari.</p>

</details>

<details>
<summary><h3>D. Konsep Sistem Linier Invarian-Pergeseran (LSI) Optik</h3></summary>

<p>Memandang instrumen optik sebagai operator linier ber-PSF seragam pada bidang citra.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memodelkan keluaran optik koheren sebagai konvolusi medan masukan dengan respon impuls h(x,y) menurut [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Superposisi linier; invarian-pergeseran ruang (isoplanatisme); hubungan respon impuls h(x,y) (PSF) dan fungsi alih H(fx,fy) = F{h}; kondisi bidang isoplanatik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ui medan masukan; Uo medan keluaran; h(x,y) respon impuls titik (PSF amplitudo); H(fx,fy) fungsi alih amplitudo (ATF) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji linearitas L{c1U1+c2U2}; uji invarian geser L{δ(x−ξ,y−η)} = h(x−ξ,y−η); hitung H = F{h}; prediksi keluaran Uo = F⁻¹{H·F{Ui}}.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem LSI koheren memiliki fungsi alih persegi ideal H(fx) = rect(fx/2fc) dengan fc = 80,0 siklus/mm. Sinyal uji periodik dengan f1 = 50,0 siklus/mm diteruskan utuh (|H| = 1,00), sedangkan harmonik kedua f2 = 100,0 siklus/mm terpotong (|H| = 0,00). Latihan: berapa periode kisi terkecil yang masih lolos? Kunci jawaban: Λmin = 1/fc = 12,50 µm.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada patch isoplanatik di mana aberasi tidak berubah terhadap posisi objek.</p>

<h4>Keterkaitan</h4>
<p>Mendasari analisis ATF/OTF di Bab 15 dan sintesis filter 4f di Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mencampuradukkan fungsi alih amplitudo (koheren) dengan autokorelasi pupil (inkoheren) [S1].</p>

</details>

<details>
<summary><h3>E. Fungsi Khusus: Rect, Circ, Comb, dan Fungsi Dirac</h3></summary>

<p>Menyediakan pustaka fungsi ringkas untuk menggambarkan celah, lubang bundar, dan kisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memanipulasi pasangan Fourier rect↔sinc, circ↔jinc (Bessel J1), dan comb↔comb dalam analisis bukaan [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Definisi rect(x), circ(r), δ(x,y), comb(x); transformasi sinc(u) = sin(πu)/(πu); pasangan Hankel circ(r/R) ↔ R J1(2πRρ)/ρ; sifat sifting δ.</p>

<h4>Definisi &amp; notasi</h4>
<p>r = √(x²+y²) jari-jari ruang; ρ = √(fx²+fy²) frekuensi radial; J1 fungsi Bessel jenis pertama orde satu; sinc ternormalisasi sin(πu)/(πu) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan geometri bukaan dalam rect atau circ ter-skala; terapkan tabel pasangan Fourier; gunakan sifat penskalaan 1.C; periksa batas nilai di ρ→0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bukaan lingkaran berjari-jari R = 1,50 mm dideskripsikan oleh circ(r/R). Nihil pertama spektrum jinc muncul pada 2πRρ1 = 3,8317 rad, sehingga ρ1 = 3,8317/(2π×1,50 mm) = 0,407 siklus/mm. Latihan: tentukan ρ1 bila diameter digandakan (R = 3,00 mm). Kunci jawaban: 0,203 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Pasangan ideal mengabaikan ketebalan tepi fisik bukaan logam dan pantulan dinding tepi.</p>

<h4>Keterkaitan</h4>
<p>Menjadi kamus simbolik bagi difraksi Fraunhofer Bab 5 dan masker filter Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor π pada definisi sinc sehingga posisi minimum difraksi meleset sebesar faktor π.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Teori Difraksi Skalar: Huygens-Fresnel dan Rayleigh-Sommerfeld</h2></summary>

<strong>Catatan:</strong> Menurunkan integral difraksi ruang bebas dari persamaan Helmholtz dan teorema Green mengacu Goodman [S1] serta Born &amp; Wolf [S4].

<details>
<summary><h3>A. Dari Persamaan Maxwell ke Persamaan Helmholtz Skalar</h3></summary>

<p>Mereduksi sistem persamaan vektor menjadi satu persamaan skalar bagi komponen medan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan asumsi medium homogen isotropik yang memungkinkan penurunan persamaan Helmholtz skalar [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Persamaan gelombang vektor untuk E dan B; syarat ∇ε = 0; penggantian waktu monokromatik e^(−iωt); terpisahnya komponen Ex, Ey, Ez.</p>

<h4>Definisi &amp; notasi</h4>
<p>∇² operator Laplacian 3D; k = 2πn/λ bilangan gelombang medium; n indeks bias; ω = 2πν frekuensi sudut optik [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari ∇×(∇×E) = −μ0ε ∂²E/∂t²; gunakan identitas ∇(∇·E)−∇²E; asumsikan ∇·E = 0 di ruang bebas; substitusikan E = U(r)e^(−iωt).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam kaca BK7 (n = 1,515) untuk laser λ0 = 632,8 nm, panjang gelombang medium λ = 632,8/1,515 = 417,7 nm dan bilangan gelombang k = 2π/λ = 15,04 rad/µm. Latihan: hitung k di vakum (n = 1,000). Kunci jawaban: 9,93 rad/µm.</p>

<h4>Batas Cakupan</h4>
<p>Tidak sah di dekat batas dielektrik tajam atau struktur logam sub-panjang gelombang.</p>

<h4>Keterkaitan</h4>
<p>Menjadi titik awal penurunan integral Kirchhoff pada subbab 2.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan faktor indeks bias n pada k ketika gelombang merambat dalam media padat atau cair [S4].</p>

</details>

<details>
<summary><h3>B. Teorema Green dan Integral Difraksi Kirchhoff</h3></summary>

<p>Menyusun solusi nilai-batas medan optik di dalam volume tertutup.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menerapkan teorema Green kedua dengan fungsi Green sferis bebas untuk menurunkan rumus Kirchhoff [S4] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Teorema Green ∭(U∇²G − G∇²U)dV = ∬(U∂G/∂n − G∂U/∂n)dS; fungsi Green G = e^(ikr)/r; syarat radiasi Sommerfeld di tak hingga; kondisi batas Kirchhoff.</p>

<h4>Definisi &amp; notasi</h4>
<p>G(r01) = exp(ikr01)/r01 fungsi Green ruang bebas; r01 jarak titik bukaan P1 ke pengamat P0; n normal luar permukaan [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih permukaan S tertutup berisi bukaan Σ dan setengah bola besar R→∞; keluarkan singularitas di P0 memakai bola kecil ε→0; terapkan syarat Sommerfeld.</p>

<h4>Contoh &amp; latihan</h4>
<p>Gelombang sferis pada λ = 532 nm diamati di r01 = 25,0 mm dari sumber titik. Faktor fasa k·r01 = (2π/0,000532)×25,0 = 295.262 rad; besar penurunan amplitudo geometris 1/r01 = 40,0 m⁻¹. Latihan: hitung penurunan intensitas relatif saat r01 naik dari 25 mm ke 50 mm. Kunci jawaban: 1/4 (25,0%).</p>

<h4>Batas Cakupan</h4>
<p>Kondisi batas Kirchhoff (U dan ∂U/∂n sekaligus nol di layar gelap) secara matematis tidak konsisten, walau akurat pada jarak jauh.</p>

<h4>Keterkaitan</h4>
<p>Diperbaiki secara ketat oleh formulasi Rayleigh-Sommerfeld pada subbab 2.C.</p>

<h4>Kesalahan umum</h4>
<p>Mencampuradukkan arah normal dalam dan luar permukaan sehingga tanda integral Kirchhoff terbalik.</p>

</details>

<details>
<summary><h3>C. Solusi Rayleigh-Sommerfeld Tipe I dan II</h3></summary>

<p>Menghilangkan inkonsistensi syarat batas Kirchhoff dengan metode bayangan cermin.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan integral Rayleigh-Sommerfeld I memakai fungsi Green antisimetris G− [S1] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Metode cermin P0 terhadap layar datar; G− = e^(ikr01)/r01 − e^(ikr01')/r01' sehingga G− = 0 di layar; kemunculan faktor kemiringan cos(n,r01).</p>

<h4>Definisi &amp; notasi</h4>
<p>U(x,y) medan keluaran; U(ξ,η) medan di layar Σ; θ sudut antara r01 dan normal z; G− fungsi Green Dirichlet [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Letakkan titik bayangan P0' simetris terhadap z = 0; evaluasi ∂G−/∂n di layar; gunakan pendekatan kr01 ≫ 1 untuk menyederhanakan suku 1/(ikr01).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada titik pengamatan dengan sudut kemiringan θ = 30,0° terhadap normal layar, faktor obliquity Rayleigh-Sommerfeld I bernilai cos(30,0°) = 0,8660, sedangkan faktor Kirchhoff (1+cos 30°)/2 = 0,9330 (selisih 7,7%). Latihan: evaluasi kedua faktor pada θ = 0°. Kunci jawaban: keduanya tepat 1,0000.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku ketat untuk layar datar tak hingga; tidak memperhitungkan arus permukaan tepi pada celah sangat sempit.</p>

<h4>Keterkaitan</h4>
<p>Menurunkan prinsip Huygens-Fresnel pada subbab 2.D.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap faktor obliquity dapat diabaikan pada sudut lebar di atas 45°.</p>

</details>

<details>
<summary><h3>D. Prinsip Huygens-Fresnel sebagai Batas Jarak Jauh</h3></summary>

<p>Mereduksi Rayleigh-Sommerfeld menjadi penjumlahan wavelet sekunder.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan bentuk standar integral Huygens-Fresnel beserta pergeseran fasa π/2 melalui faktor 1/(iλ) [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Makna fisis faktor 1/(iλ); pergeseran fasa −π/2 relatif terhadap gelombang primer; superposisi wavelet sferis; hubungan dengan jarak jauh r01 ≫ λ.</p>

<h4>Definisi &amp; notasi</h4>
<p>1/(iλ) = exp(−iπ/2)/λ faktor normalisasi amplitudo dan fasa wavelet sekunder; r01 = √[(x−ξ)²+(y−η)²+z²] [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tarik faktor 1/(iλ) keluar integral Rayleigh-Sommerfeld I; nyatakan cos θ = z/r01; gunakan batas r01 ≫ λ untuk membuang suku 1/r01².</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk layar difraksi pada λ = 589 nm (garis D natrium) dan jarak z = 10,0 cm, faktor amplitudo 1/(λz) = 1/(589×10⁻⁹×0,10) = 16.977.929 m⁻². Geseran fasa awal dari 1/i adalah −π/2 rad (−90°). Latihan: hitung rasio z/λ pada kasus ini. Kunci jawaban: 169.779 panjang gelombang.</p>

<h4>Batas Cakupan</h4>
<p>Tidak akurat dalam zona sub-panjang gelombang (z ≲ beberapa λ) di mana suku medan dekat dominan.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar penghampiran Fresnel Bab 4 dan Fraunhofer Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Menulis faktor normalisasi sebagai 1/λ tanpa −i sehingga posisi fasa sumbu utama meleset seperempat periode.</p>

</details>

<details>
<summary><h3>E. Perbandingan Validitas Teori Kirchhoff dan Rayleigh-Sommerfeld</h3></summary>

<p>Menilai kesepakatan dan penyimpangan kedua teori pada berbagai jarak pengamatan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan hasil numerik faktor kemiringan Kirchhoff dan Rayleigh-Sommerfeld I/II terhadap rasio z/λ [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Faktor obliquity (1+cos θ)/2 vs cos θ vs 1; kesamaan pada sudut paraksial kecil; selisih penting di pinggir apertur dan sudut besar.</p>

<h4>Definisi &amp; notasi</h4>
<p>θ = arctan(r⊥/z) sudut kemiringan sinar; K_K = (1+cos θ)/2; K_RS1 = cos θ; K_RS2 = 1 [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan jari-jari bukaan a dan jarak z; hitung θmax = arctan(a/z); evaluasi K_K, K_RS1, K_RS2; hitung selisih relatif (K_K − K_RS1)/K_RS1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada pengamatan sudut lebar θ = 60,0°, K_RS1 = cos(60°) = 0,500, K_K = (1+0,500)/2 = 0,750, dan K_RS2 = 1,000. Di sudut paraksial θ = 10,0°, K_RS1 = 0,9848 dan K_K = 0,9924 (selisih hanya 0,77%). Latihan: berapa θ saat K_RS1 = 0,900? Kunci jawaban: 25,8°.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan berfokus pada teori skalar; tidak melibatkan simulasi FDTD vektor.</p>

<h4>Keterkaitan</h4>
<p>Menegaskan alasan mengapa sistem optika Fourier paraksial dapat memakai faktor kemiringan ≈ 1.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap solusi Kirchhoff keliru pada seluruh rezim optika padahal keduanya sepakat ketat pada sudut kecil.</p>

</details>

<details>
<summary><h3>F. Keterbatasan Teori Skalar dan Pengaruh Polarisasi</h3></summary>

<p>Menetapkan batas bawah ukuran bukaan ketika efek vektor tidak boleh diabaikan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan kapan rasio ukuran bukaan terhadap panjang gelombang d/λ memaksa peralihan ke teori difraksi vektor [S4].</p>

<h4>Poin bahasan</h4>
<p>Kopling medan tepi pada bukaan logam; ketergantungan transmisi pada polarisasi TE vs TM; kriteria praktis d ≫ λ untuk validitas skalar.</p>

<h4>Definisi &amp; notasi</h4>
<p>d diameter atau lebar celah (m); rasio d/λ tak berdimensi; polarisasi TE (E sejajar celah) dan TM (E tegak lurus celah) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung d/λ; jika d/λ ≥ 10 dan pengamatan berjarak z ≫ λ, teori skalar memadai; jika d/λ < 2, laporkan kebutuhan solusi Maxwell vektor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Celah mikroskopik berlebar d = 0,30 µm disinari cahaya biru λ = 400 nm = 0,40 µm. Rasio tepat d/λ = 0,30/0,40 = 0,75 (kurang dari 1,00), sehingga teori skalar gagal dan polarisasi TE/TM harus diperhitungkan. Latihan: berapa lebar celah minimum agar d/λ = 10 pada λ = 400 nm? Kunci jawaban: 4,00 µm.</p>

<h4>Batas Cakupan</h4>
<p>Hanya menetapkan batas validitas teori skalar; perhitungan FDTD/RCWA vektor berada di luar buku ini.</p>

<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dan memberi peringatan sebelum masuk ke spektrum sudut Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan rumus celah tunggal Fraunhofer pada kisi sub-panjang gelombang (nano-grating) lalu berharap hasil akurat.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Spektrum Sudut Gelombang Bidang (Angular Spectrum)</h2></summary>

<strong>Catatan:</strong> Menguraikan propagasi gelombang ruang bebas sebagai penyaringan fasa di domain frekuensi spasial mengacu Goodman [S1] Bab 3 dan Born &amp; Wolf [S4].

<details>
<summary><h3>A. Dekomposisi Spektrum Sudut di Bidang z = 0</h3></summary>

<p>Mengubah medan awal menjadi gelombang bidang miring.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan A(fx,fy;0) ke arah kosinus (α, β, γ) gelombang bidang [S1] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Kesetaraan α = λfx, β = λfy; syarat ortogonalitas gelombang bidang; integral invers propagasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>A(fx,fy;0) = F{U(x,y;0)}; α, β arah kosinus transversal; γ = √(1−α²−β²) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung Fourier 2D dari U(x,y;0); bagi sumbu dengan 1/λ untuk α, β; pisahkan α²+β² ≤ 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada λ = 632,8 nm, fx = 300 siklus/mm dan fy = 400 siklus/mm memberi α = 0,1898, β = 0,2531, γ = 0,9486. Latihan: hitung sudut θ = arccos(γ). Kunci jawaban: 18,45°.</p>

<h4>Batas Cakupan</h4>
<p>Bidang awal bebas sumber (z = 0⁺) di ruang homogen.</p>

<h4>Keterkaitan</h4>
<p>Menyiapkan H(fx,fy;z) di 3.B.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan spektrum sudut dengan intensitas |U|².</p>

</details>

<details>
<summary><h3>B. Fungsi Alih Ruang Bebas H(fx,fy;z)</h3></summary>

<p>Propagasi z sebagai perkalian fasa di domain frekuensi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan H(fx,fy;z) dari persamaan Helmholtz [S1] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>ODE d²A/dz² + (2π/λ)²(1−λ²fx²−λ²fy²)A = 0; syarat radiasi +z; faktor eksponensial fasa.</p>

<h4>Definisi &amp; notasi</h4>
<p>H(fx,fy;z) = exp[i(2πz/λ)√(1−(λfx)²−(λfy)²)]; z jarak aksial (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi U = F⁻¹{A} ke Helmholtz; selesaikan ODE; pilih akar positif +z.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada λ = 532 nm, z = 10,0 µm, selisih fasa antara sumbu (fx = 0) dan fx = 600 siklus/mm ialah Δφ = 6,18 rad. Latihan: berapa Δφ jika z = 20,0 µm? Kunci jawaban: 12,36 rad.</p>

<h4>Batas Cakupan</h4>
<p>Sah pada semua sudut selama teori skalar berlaku.</p>

<h4>Keterkaitan</h4>
<p>Menurunkan Fresnel Bab 4 lewat ekspansi √(1−u).</p>

<h4>Kesalahan umum</h4>
<p>Memilih tanda negatif pada eksponen propagasi maju.</p>

</details>

<details>
<summary><h3>C. Gelombang Propagasi vs Gelombang Evanescent</h3></summary>

<p>Memisahkan mode pembawa daya dari mode peluruh cepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan fc = 1/λ dan mengelompokkan mode berdasarkan fx²+fy² [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Lingkaran unit α²+β² = 1; perubahan γ menjadi imajiner murni; sifat reaktif evanescent.</p>

<h4>Definisi &amp; notasi</h4>
<p>fc = 1/λ (siklus/m); κ = 2π√(fx²+fy²−1/λ²) (m⁻¹) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan ρ = √(fx²+fy²) terhadap fc; ρ ≤ fc → |H| = 1; ρ > fc → |H| = exp(−κz).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada λ = 632,8 nm (fc = 1.580,3 siklus/mm), fx = 2.000 siklus/mm memiliki κ = 7,70 rad/µm. Latihan: hitung |H| di z = 0,50 µm. Kunci jawaban: 0,0213.</p>

<h4>Batas Cakupan</h4>
<p>Evanescent tidak mencapai detektor jauh tanpa alat medan dekat.</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan batas resolusi klasik 3.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan detail < λ/2 tertangkap lensa medan jauh.</p>

</details>

<details>
<summary><h3>D. Panjang Peluruhan Evanescent dan Batas Resolusi Klasik</h3></summary>

<p>Mengukur kedalaman penetrasi mode medan dekat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung δ = 1/κ dan δI = 1/(2κ) serta maknanya bagi batas Abbe [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Peluruhan amplitudo vs intensitas; relasi Λ < λ; asal mula batas difraksi λ/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>δ = 1/κ (m); δI = δ/2 (m); Λ = 1/fx (m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Masukkan fx = 1/Λ ke κ; hitung δ = 1/κ dan bandingkan terhadap jarak kerja z.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi sangat halus Λ = 250 nm pada λ = 532 nm memiliki fx = 4,00 siklus/µm, κ = 22,18 rad/µm, δ = 45,1 nm (intensitas jatuh 1/e setiap 22,5 nm). Latihan: rasio z/δ pada z = 1,0 mm? Kunci jawaban: ≈ 22.185.</p>

<h4>Batas Cakupan</h4>
<p>Tidak membahas plasmon permukaan atau super-resolusi fluoresensi.</p>

<h4>Keterkaitan</h4>
<p>Mendasari frekuensi potong pencitraan Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan δ amplitudo dengan δI intensitas.</p>

</details>

<details>
<summary><h3>E. Pengaruh Apertur Terbatas pada Spektrum Sudut</h3></summary>

<p>Pelebaran spektrum oleh jendela pengamatan hingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pelebaran lobus utama Δfx = 1/D akibat konvolusi jendela W(x,y) [S1].</p>

<h4>Poin bahasan</h4>
<p>Perkalian ruang ↔ konvolusi frekuensi; kebocoran spektral; hubungan ukuran bukaan D dan divergensi.</p>

<h4>Definisi &amp; notasi</h4>
<p>W(x,y) jendela; D lebar celah (m); Δθ = λ/D (rad) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Modelkan apertur rect(x/D); konvolusikan spektrum dengan D sinc(D fx); hitung Δθ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Gelombang bidang λ = 632,8 nm melewati celah D = 2,00 mm. Spektrum δ(fx) melebar menjadi sinc dengan setengah lebar Δfx = 0,50 siklus/mm (Δθ = 0,316 mrad). Latihan: hitung Δθ bila D = 0,50 mm. Kunci jawaban: 1,266 mrad.</p>

<h4>Batas Cakupan</h4>
<p>Hanya jendela biner; apodisasi dibahas di Bab 9.D.</p>

<h4>Keterkaitan</h4>
<p>Terkait dengan SBP Bab 8.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira celah kecil tetap menyisakan garis spektrum nol lebar.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Difraksi Fresnel dan Medan Dekat</h2></summary>

<strong>Catatan:</strong> Aproksimasi paraksial Fresnel dan pengelompokan rezim propagasi via bilangan Fresnel [S1], [S3].

<details>
<summary><h3>A. Ekspansi Kuadratik Jarak dan Syarat Fresnel</h3></summary>

<p>Syarat jarak minimum dari suku orde keempat ekspansi r01.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan batas galat fasa Δφ4 ≪ 1 rad dari deret binomial [S1] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Ekspansi r01 = z√[1+((x−ξ)²+(y−η)²)/z²]; pemotongan suku ke-4.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δφ4 = π[(x−ξ)²+(y−η)²]²/(4λz³) (rad) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi rmax = lebar maksimum bukaan + layar; hitung z_min untuk Δφ4 ≤ π/10.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bukaan 2a = 4,00 mm (rmax = 4,00 mm) pada λ = 532 nm memenuhi Δφ4 ≤ 0,314 rad mulai z_min = 10,6 cm. Latihan: cek Δφ4 di z = 50 cm. Kunci jawaban: 0,003 rad.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada sudut paraksial kecil.</p>

<h4>Keterkaitan</h4>
<p>Mendasari bentuk konvolusi 4.B.</p>

<h4>Kesalahan umum</h4>
<p>Membuang suku kuadratik yang menjadi inti Fresnel.</p>

</details>

<details>
<summary><h3>B. Integral Difraksi Fresnel dalam Bentuk Konvolusi</h3></summary>

<p>Propagasi Fresnel sebagai filter LSI kuadratik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menuliskan h_F(x,y) dan H_F(fx,fy) dalam satuan SI [S1] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>h_F = [e^(ikz)/(iλz)]e^(iπ(x²+y²)/(λz)); H_F = e^(ikz)e^(−iπλz(fx²+fy²)).</p>

<h4>Definisi &amp; notasi</h4>
<p>h_F (m⁻²); H_F nir-dimensi; z jarak (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi bentuk konvolusi U0 * h_F; transformasi Fourier ke H_F.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada λ = 632,8 nm, z = 20,0 cm, fasa H_F di fx = 10 siklus/mm adalah −πλz fx² = -39,76 rad. Latihan: hitung pada fx = 5 siklus/mm. Kunci jawaban: -9,94 rad.</p>

<h4>Batas Cakupan</h4>
<p>Membutuhkan sampling Nyquist di bidang spasial.</p>

<h4>Keterkaitan</h4>
<p>Dipakai di analisis sistem 4f Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Salah tanda (+) alih-alih (−) pada H_F.</p>

</details>

<details>
<summary><h3>C. Integral Fresnel sebagai Transformasi Fourier Berbobot Fasa</h3></summary>

<p>Pemfaktoran eksponen kuadratik luar dan dalam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengonversi integral Fresnel menjadi Fourier terboboti fasa di fx = x/(λz) [S1] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Uraian (x−ξ)² = x² − 2xξ + ξ²; pemisahan fasa luar; skala koordinat x/(λz).</p>

<h4>Definisi &amp; notasi</h4>
<p>fx = x/(λz), fy = y/(λz); bobot exp[iπ(ξ²+η²)/(λz)] [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Keluarkan fasa (x,y); kalikan U0 dengan fasa (ξ,η); evaluasi F{} di x/(λz).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada λ = 532 nm dan z = 40,0 cm, titik x = 2,00 mm bersesuaian dengan fx = x/(λz) = 9,40 siklus/mm. Latihan: posisi x untuk fx = 15 siklus/mm? Kunci jawaban: 3,19 mm.</p>

<h4>Batas Cakupan</h4>
<p>Bila jarak cukup jauh, bobot dalam diabaikan menjadi Fraunhofer (Bab 5).</p>

<h4>Keterkaitan</h4>
<p>Jembatan ke pembuktian lensa Fourier Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Membuang fasa kuadratik luar pada kaskade dua tahap.</p>

</details>

<details>
<summary><h3>D. Bilangan Fresnel dan Pengelompokan Rezim Difraksi</h3></summary>

<p>Bilangan NF sebagai indikator cepat rezim propagasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung NF = a²/(λz) dan menafsirkan jumlah zona Fresnel [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>NF ≫ 1 geometris; NF ~ 1 Fresnel; NF ≪ 1 Fraunhofer.</p>

<h4>Definisi &amp; notasi</h4>
<p>NF = a²/(λz); a jari-jari bukaan (m) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Konversi semua ke meter; hitung NF = a²/(λz); klasifikasikan terhadap 0,1 dan 10.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bukaan a = 1,00 mm pada λ = 632,8 nm, z = 0,50 m memiliki NF = 3,16 (rezim Fresnel). Latihan: jarak z saat NF = 1,00? Kunci jawaban: 1,58 m.</p>

<h4>Batas Cakupan</h4>
<p>Batas transisi bersifat kontinu, bukan diskret.</p>

<h4>Keterkaitan</h4>
<p>Saringan awal sebelum memakai Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan diameter D tanpa faktor 1/4.</p>

</details>

<details>
<summary><h3>E. Difraksi Fresnel pada Celah Lurus dan Tepi Tajam</h3></summary>

<p>Riak tepi bayangan dengan integral Fresnel C dan S.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan koordinat tepi lurus ke variabel Cornu u [S3], [S4].</p>

<h4>Poin bahasan</h4>
<p>Spiral Cornu; intensitas tepat di tepi = 25%; puncak terang pertama ≈ 1,37 I0.</p>

<h4>Definisi &amp; notasi</h4>
<p>u = ξ√[2/(λz)]; C(u), S(u) integral Fresnel [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung skala √(λz/2); baca jarak u ke (+0,5, +0,5) di spiral Cornu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tepi tajam di z = 1,00 m (λ = 632,8 nm) memiliki skala √(λz/2) = 0,562 mm; puncak pertama (u ≈ 1,22) jatuh di x1 = 0,686 mm. Latihan: intensitas di u = 0? Kunci jawaban: 25,0%.</p>

<h4>Batas Cakupan</h4>
<p>Penahan tipis ideal dengan tepi lurus panjang.</p>

<h4>Keterkaitan</h4>
<p>Contoh konkret transisi geometris → difraksi.</p>

<h4>Kesalahan umum</h4>
<p>Mengira batas geometris memiliki intensitas 50%.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Difraksi Fraunhofer dan Medan Jauh</h2></summary>

<strong>Catatan:</strong> Batas medan jauh Fraunhofer dan pola bukaan klasik termasuk kisi fasa dan teorema Babinet [S1], [S3], [S4].

<details>
<summary><h3>A. Syarat Fraunhofer dan Jarak Medan Jauh</h3></summary>

<p>Penghapusan fasa kuadratik masukan di jarak jauh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan zF = 2D²/λ dari syarat fasa maksimum π/8 rad [S1] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Kriteria π(ξ²+η²)max/(λz) ≪ 1; arti fisik transformasi Fourier langsung di layar.</p>

<h4>Definisi &amp; notasi</h4>
<p>D lebar maksimum objek (m); zF = 2D²/λ (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur D objek; hitung zF = 2D²/λ; bila z < zF pakai lensa fokus (Bab 7).</p>

<h4>Contoh &amp; latihan</h4>
<p>Celah D = 2,00 mm pada λ = 632,8 nm membutuhkan zF = 12,6 m. Latihan: hitung zF jika D = 0,20 mm. Kunci jawaban: 12,6 cm.</p>

<h4>Batas Cakupan</h4>
<p>Jarak puluhan meter diatasi dengan lensa Bab 7.</p>

<h4>Keterkaitan</h4>
<p>Lanjutan pemangkasan fasa 4.C.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap jarak 30 cm sudah Fraunhofer untuk bukaan mm.</p>

</details>

<details>
<summary><h3>B. Pola Difraksi Celah Tunggal Persegi Panjang</h3></summary>

<p>Distribusi sinc² dari bukaan seragam w.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan minimum gelap dan lebar lobus utama celah tunggal [S3] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Minimum x_m = mλz/w; lebar lobus utama 2λz/w; puncak samping ke-1 ≈ 4,7%.</p>

<h4>Definisi &amp; notasi</h4>
<p>w lebar celah (m); sinc(u) = sin(πu)/(πu) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung x1 = λz/w; kalikan dua untuk lebar pusat; evaluasi sinc² di titik tengah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Celah w = 0,10 mm, λ = 532 nm, z = 1,50 m menghasilkan x1 = 7,98 mm (lebar lobus utama 15,96 mm). Latihan: posisi minimum orde m = 3? Kunci jawaban: 23,94 mm.</p>

<h4>Batas Cakupan</h4>
<p>Iluminasi normal seragam dengan panjang celah L ≫ w.</p>

<h4>Keterkaitan</h4>
<p>Selubung bagi kisi ganda 5.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira lebar pusat sama dengan x1 alih-alih 2x1.</p>

</details>

<details>
<summary><h3>C. Pola Difraksi Apertur Lingkaran dan Cakram Airy</h3></summary>

<p>Distribusi Bessel radial J1 dan batas Rayleigh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jari-jari cakram Airy r1 dan sudut θR [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Nihil pertama J1 di 3,8317 rad; 83,8% energi di cakram pusat; kriteria Rayleigh.</p>

<h4>Definisi &amp; notasi</h4>
<p>D diameter apertur (m); r1 = 1,22 λz/D; θR = 1,22 λ/D [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Masukkan λ, z, D ke 1,22 λz/D; bandingkan jarak dua citra terhadap r1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Teleskop D = 50 mm, f = 500 mm, λ = 550 nm memberi r1 = 6,71 µm (θR = 13,4 µrad). Latihan: r1 bila D = 25 mm? Kunci jawaban: 13,42 µm.</p>

<h4>Batas Cakupan</h4>
<p>Lensa bebas aberasi dan iluminasi seragam.</p>

<h4>Keterkaitan</h4>
<p>Dasar ukuran pinhole Bab 8.E.</p>

<h4>Kesalahan umum</h4>
<p>Memakai 1,00 λ/D untuk bukaan bundar.</p>

</details>

<details>
<summary><h3>D. Pola Difraksi Celah Ganda dan Kisi Amplitudo</h3></summary>

<p>Interferensi banyak celah dengan selubung sinc².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan sudut orde d sin θ = mλ dan orde hilang akibat d/w bulat [S3] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Konvolusi comb*rect; syarat orde hilang; daya pisah mN.</p>

<h4>Definisi &amp; notasi</h4>
<p>d periode kisi (m); w lebar celah (m); m orde bulat [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung θm = arcsin(mλ/d); kalikan intensitas dengan sinc²(w sin θm/λ).</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi 500 garis/mm (d = 2,00 µm, w = 1,00 µm) pada λ = 632,8 nm memberi θ1 = 18,45°, orde ke-2 hilang (d/w = 2). Latihan: orde maks merambat ⌊d/λ⌋? Kunci jawaban: 3.</p>

<h4>Batas Cakupan</h4>
<p>Kisi amplitudo biner tipis (bukan volume Bragg).</p>

<h4>Keterkaitan</h4>
<p>Menyiapkan Bab 13 (Abbe & Talbot).</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan selubung difraksi celah tunggal.</p>

</details>

<details>
<summary><h3>E. Kisi Fasa Sinusoidal dan Efisiensi Difraksi</h3></summary>

<p>Distribusi daya orde q pada modulasi fasa murni.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menerapkan ekspansi Jacobi-Anger ηq = Jq²(m/2) [S1] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Transmitansi exp[i(m/2)sin(2πx/d)]; efisiensi puncak orde 1 = 33,86% (vs 6,25% amplitudo).</p>

<h4>Definisi &amp; notasi</h4>
<p>m indeks modulasi fasa (rad); Jq fungsi Bessel [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi J0, J1, J2 pada m/2; kuadratkan untuk ηq; cek Σηq = 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Modulasi m/2 = 1,841 rad memberi J1 = 0,5819 sehingga η1 = 33,86%. Latihan: total daya orde +1 dan −1? Kunci jawaban: 67,72%.</p>

<h4>Batas Cakupan</h4>
<p>Rezim tipis Raman-Nath; volume Bragg dibahas di Buku 41.</p>

<h4>Keterkaitan</h4>
<p>Dasar filter fasa Bab 9.C dan kinoform.</p>

<h4>Kesalahan umum</h4>
<p>Mengira kisi fasa sinusoidal bisa mencapai 100%.</p>

</details>

<details>
<summary><h3>F. Teorema Babinet dalam Difraksi Medan Jauh</h3></summary>

<p>Kesamaan pola bukaan dan penghalang komplementer.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan |A1|² = |A2|² di luar sumbu DC [S4] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>U1 + U2 = U0 → A1 + A2 = δ(fx,fy); inversi tanda tanpa ubah intensitas luar sumbu.</p>

<h4>Definisi &amp; notasi</h4>
<p>t2 = 1 − t1; syarat (fx,fy) ≠ (0,0) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ganti penghalang tipis dengan bukaan identik; hitung posisi minimum celah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Rambut d = 80,0 µm pada λ = 632,8 nm, z = 2,00 m memiliki jarak minimum x1 = 15,82 mm. Latihan: diameter kawat jika x1 = 12,66 mm? Kunci jawaban: 100,0 µm.</p>

<h4>Batas Cakupan</h4>
<p>Tidak berlaku tepat di titik DC (θ = 0).</p>

<h4>Keterkaitan</h4>
<p>Bantu analisis penghalang high-pass 10.B.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan Babinet tepat di puncak fokus pusat.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Lensa Tipis sebagai Transformator Fasa Kuadratik</h2></summary>

<strong>Catatan:</strong> Pemodelan lensa sferis paraksial sebagai modulator fasa spasial [S1] Bab 5 dan [S2].

<details>
<summary><h3>A. Fungsi Transmitansi Fasa Lensa Tipis</h3></summary>

<p>Profil ketebalan lensa menjadi fasa kuadratik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan tL(x,y) = exp[−iπ(x²+y²)/(λf)] dari pembuat lensa [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Selisih sagitta s(r) ≈ r²/(2R); kontribusi kaca nΔ + udara (Δ0−Δ).</p>

<h4>Definisi &amp; notasi</h4>
<p>R1, R2 kelengkungan (m); n indeks bias; f fokus (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung 1/f = (n−1)(1/R1−1/R2); evaluasi |φ(r)| = πr²/(λf).</p>

<h4>Contoh &amp; latihan</h4>
<p>Lensa BK7 (n = 1,515) bikonveks R1 = −R2 = 200 mm memiliki f = 194,2 mm; di λ = 532 nm dan r = 5 mm, |φ| = 760,3 rad. Latihan: f di air (n = 1,333)? Kunci jawaban: 732,4 mm.</p>

<h4>Batas Cakupan</h4>
<p>Mengabaikan ketebalan aksial lensa.</p>

<h4>Keterkaitan</h4>
<p>Dasar sifat Fourier Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Lupa indeks medium saat terendam cairan.</p>

</details>

<details>
<summary><h3>B. Tanda Fasa pada Lensa Cembung dan Cekung</h3></summary>

<p>Konvensi tanda konvergen vs divergen.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan exp(−ikr²/2|f|) dan exp(+ikr²/2|f|) pada e^(−iωt) [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Lensa cembung memperlambat tengah; cekung mempercepat tengah.</p>

<h4>Definisi &amp; notasi</h4>
<p>f > 0 konvergen; f < 0 divergen [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa tebal tengah vs tepi; evaluasi turunan radial sudut sinar r/|f|.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lensa cekung f = −150 mm (λ = 632,8 nm) pada r = 3,00 mm memberi φ = +297,88 rad. Latihan: sudut divergensi θ = arctan(r/|f|)? Kunci jawaban: 1,15°.</p>

<h4>Batas Cakupan</h4>
<p>Tanda berbalik pada konvensi e^(+iωt).</p>

<h4>Keterkaitan</h4>
<p>Menjaga konsistensi tanda di Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mencampur e^(−iωt) dan e^(+iωt).</p>

</details>

<details>
<summary><h3>C. Fungsi Pupil Lensa Terbatas dan Efek Vignetting</h3></summary>

<p>Pengaruh diameter fisik bingkai pada medan tepi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung frekuensi bebas vignetting fx_max = (R−r_obj)/(λd) [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>t_eff = P(x,y)tL(x,y); pemotongan berkas luar sumbu.</p>

<h4>Definisi &amp; notasi</h4>
<p>R jari-jari pupil (m); r_obj tinggi objek (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kurangi R dengan r_obj; bagi oleh λd untuk fx_max.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lensa R = 25 mm, d = 200 mm, r_obj = 10 mm (λ = 532 nm) memberi fx_max = 141,0 siklus/mm. Latihan: fx_max di pusat objek? Kunci jawaban: 235,0 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Geometris tanpa difraksi tepi bingkai.</p>

<h4>Keterkaitan</h4>
<p>Acuan ukuran lensa Bab 7.E & 8.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira seluruh D bebas vignetting bagi objek lebar.</p>

</details>

<details>
<summary><h3>D. Propagasi Sinar Gauss melalui Lensa Tipis</h3></summary>

<p>Transformasi pinggang sinar mode TEM00.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pinggang fokus w0' dan panjang Rayleigh zR' [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Hukum 1/q' = 1/q − 1/f; pendekatan terkolimasi w0' ≈ λf/(πw).</p>

<h4>Definisi &amp; notasi</h4>
<p>q = z + izR; zR = πw0²/λ [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung w0' = λf/(πw); evaluasi zR' = πw0'²/λ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser He-Ne w = 1,00 mm difokuskan f = 100 mm memberi w0' = 20,1 µm, zR' = 2,01 mm. Latihan: w0' jika f = 200 mm? Kunci jawaban: 40,3 µm.</p>

<h4>Batas Cakupan</h4>
<p>Sah saat zR ≫ f.</p>

<h4>Keterkaitan</h4>
<p>Ukuran pinhole Bab 8.E.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan geseran fokus Gauss.</p>

</details>

<details>
<summary><h3>E. Deviasi Paraksial dan Aberasi Sferis Tingkat Keempat</h3></summary>

<p>Batas kerusakan model lensa tipis r⁴.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan galat fasa W040(r/R)⁴ terhadap batas Rayleigh λ/4 [S4].</p>

<h4>Poin bahasan</h4>
<p>Suku r⁴ ekspansi bola; batas λ/4 (Rayleigh) dan λ/14 RMS (Maréchal).</p>

<h4>Definisi &amp; notasi</h4>
<p>W040 koefisien aberasi sferis; OPD beda lintasan [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung OPD tepi; bandingkan terhadap λ/4; cek pengecilan r ∝ (λ/4 / W040)^(1/4).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika W040 = 0,80 λ pada λ = 532 nm, OPD = 425,6 nm (melebihi λ/4 = 133 nm; fasa 5,03 rad). Latihan: faktor pengecilan bukaan r agar tepat λ/4? Kunci jawaban: 0,75×.</p>

<h4>Batas Cakupan</h4>
<p>Hanya aberasi sumbu sferis.</p>

<h4>Keterkaitan</h4>
<p>Alasan memakai dublet di Bab 18.B.</p>

<h4>Kesalahan umum</h4>
<p>Memakai lensa tunggal f/1,5 untuk Fourier presisi.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Bidang Fokus Belakang sebagai Bidang Fourier</h2></summary>

<strong>Catatan:</strong> Bukti analitis bahwa bidang fokus belakang lensa memuat transformasi Fourier spasial [S1] Bab 5.

<details>
<summary><h3>A. Geometri Objek Tepat di Depan Lensa (d = 0)</h3></summary>

<p>Objek menempel pada permukaan lensa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan pembatalan eksponen ξ²+η² sehingga menyisakan fasa luar [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Perkalian U0·tL diikuti propagasi z = f; skala fx = xf/(λf).</p>

<h4>Definisi &amp; notasi</h4>
<p>d = 0; (xf, yf) koordinat fokus [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan U0 dengan exp(−iπξ²/λf); terapkan Fresnel z = f; pertahankan fasa luar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Celah w = 0,20 mm di depan f = 150 mm (λ = 632,8 nm) memiliki nihil pertama di xf = 0,475 mm. Latihan: apakah fasa luar memengaruhi foto |U|²? Kunci jawaban: tidak.</p>

<h4>Batas Cakupan</h4>
<p>Iluminasi gelombang bidang normal.</p>

<h4>Keterkaitan</h4>
<p>Dasar kasus umum d ≠ 0 di 7.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengira fasa di d = 0 sudah datar murni.</p>

</details>

<details>
<summary><h3>B. Geometri Objek pada Jarak d dari Lensa</h3></summary>

<p>Munculnya faktor kelengkungan residu (1−d/f).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan faktor exp[iπ(1−d/f)(xf²+yf²)/(λf)] [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Propagasi d + lensa + propagasi f; invariansi intensitas terhadap d.</p>

<h4>Definisi &amp; notasi</h4>
<p>C_d = 1 − d/f; d jarak objek (m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan kelengkungan keluar integral; cek d = 0 (C = 1) dan d = f (C = 0).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada d = 50 mm, f = 200 mm, λ = 532 nm, C_d = 0,750; di xf = 4,0 mm fasa residu φ_res = 354,3 rad. Latihan: φ_res pada d = 200 mm? Kunci jawaban: 0,0 rad.</p>

<h4>Batas Cakupan</h4>
<p>Tanpa vignetting di bingkai lensa.</p>

<h4>Keterkaitan</h4>
<p>Menuju geometri 2f tepat di 7.C.</p>

<h4>Kesalahan umum</h4>
<p>Mengira d mengubah skala posisi xf.</p>

</details>

<details>
<summary><h3>C. Geometri d = f: Transformasi Fourier Tepat Tanpa Fasa Kuadratik</h3></summary>

<p>Sistem 2f simetris bebas kelengkungan fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan Uf = [1/(iλf)] F{U0} pada d = f [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Jarak total 2f; keutuhan amplitudo dan fasa; syarat filter fasa & korelator.</p>

<h4>Definisi &amp; notasi</h4>
<p>d = f; faktor amplitudo 1/(λf) (m⁻¹) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Atur jarak objek–lensa = f dan lensa–filter = f; verifikasi fasa residu nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem 2f (f = 250 mm, λ = 632,8 nm) sepanjang 500 mm memberi skala amplitudo 1/(λf) = 6.321.113 m⁻¹ dan fasa kuadratik 0,000 rad. Latihan: panjang 2f bila f = 150 mm? Kunci jawaban: 300 mm.</p>

<h4>Batas Cakupan</h4>
<p>Posisi mekanis harus akurat dalam kedalaman fokus.</p>

<h4>Keterkaitan</h4>
<p>Separuh pertama arsitektur 4f Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Memendekkan d < f pada korelator fasa.</p>

</details>

<details>
<summary><h3>D. Penskalaan Fisik Frekuensi Spasial pada Bidang Fourier</h3></summary>

<p>Konversi mm detektor menjadi lp/mm objek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung resolusi skala Δfx = Δxf/(λf) [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Linieritas xf = λf·fx; pengaruh warna λ dan fokus f.</p>

<h4>Definisi &amp; notasi</h4>
<p>λf konstanta skala (m²) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur jarak bintik dari DC; bagi dengan λf untuk frekuensi spasial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kamera piksel 5,0 µm di f = 300 mm (λ = 532 nm) memberi Δfx = 0,0313 siklus/mm per piksel. Latihan: posisi bintik kisi 100 siklus/mm? Kunci jawaban: 15,96 mm.</p>

<h4>Batas Cakupan</h4>
<p>Fokus f harus akurat pada λ kerja.</p>

<h4>Keterkaitan</h4>
<p>Desain ukuran fisik masker Bab 9–11.</p>

<h4>Kesalahan umum</h4>
<p>Memakai f lampu putih untuk laser merah.</p>

</details>

<details>
<summary><h3>E. Efek Jarak Objek terhadap Batas Lebar Apertur (Vignetting)</h3></summary>

<p>Pemangkasan frekuensi tinggi saat objek jauh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung fx_max = (R−r_obj)/(λd) untuk desain tanpa vignetting [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Berkas tepi r_obj + d·λfx ≤ R; kompromi d kecil vs fasa residu.</p>

<h4>Definisi &amp; notasi</h4>
<p>R jari-jari lensa; r_obj jari-jari objek [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur selisih R−r_obj; bagi dengan λd untuk batas frekuensi bebas potong.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek r_obj = 8 mm, lensa R = 20 mm (λ = 532 nm) memberi fx_max = 112,8 siklus/mm di d = 200 mm dan 225,6 di d = 100 mm. Latihan: fx_max di d = 50 mm? Kunci jawaban: 451,1 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Analisis geometris berkas tepi.</p>

<h4>Keterkaitan</h4>
<p>Penentuan ukuran lensa Bab 8.D.</p>

<h4>Kesalahan umum</h4>
<p>Meletakkan objek lebar terlalu jauh dari lensa kecil.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Arsitektur Sistem 4f untuk Pemrosesan Optik</h2></summary>

<strong>Catatan:</strong> Kaskade dua lensa transformasi Fourier simetris dan asimetris untuk penyaringan spasial koheren [S1] Bab 6.

<details>
<summary><h3>A. Tata Letak 4f Simetris dengan Dua Lensa Identik</h3></summary>

<p>Inversi sumbu akibat dua Fourier berurutan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan Uo(x,y) = −Ui(−x,−y) tanpa filter [S1] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Urutan f–L1–f–Filter–f–L2–f; panjang total 4f; pembalikan 180°.</p>

<h4>Definisi &amp; notasi</h4>
<p>f1 = f2 = f; M = −1 [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan F{F{U}}(x) = U(−x); sisipkan filter H di bidang tengah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua lensa f = 150 mm membentuk meja L_total = 4f = 600 mm; titik (+3,5; −2,0) mm terpetakan ke (−3,5; +2,0) mm. Latihan: panjang total bila f = 250 mm? Kunci jawaban: 1.000 mm.</p>

<h4>Batas Cakupan</h4>
<p>Sumbu optik sejajar tunggal.</p>

<h4>Keterkaitan</h4>
<p>Arsitektur dasar Bab 9–14.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pembalikan 180° di keluaran.</p>

</details>

<details>
<summary><h3>B. Sistem 4f Asimetris dan Pembesaran Optik M = −f2/f1</h3></summary>

<p>Skala ulang citra melalui rasio fokus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan M = −f2/f1 dan perubahan intensitas 1/M² [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>L1 skala λf1, L2 skala λf2; panjang meja 2(f1+f2).</p>

<h4>Definisi &amp; notasi</h4>
<p>M = −f2/f1; L_tot = 2(f1+f2) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih |M| dari rasio sensor/objek; tetapkan f2 = |M|·f1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem f1 = 200 mm, f2 = 100 mm memberi M = −0,50×, L_tot = 600 mm, dan kerapatan daya 4,00×. Latihan: M dan L_tot jika f2 = 300 mm? Kunci jawaban: M = −1,50×; L_tot = 1.000 mm.</p>

<h4>Batas Cakupan</h4>
<p>Pasangan lensa harus cocok f/# agar aberasi rendah.</p>

<h4>Keterkaitan</h4>
<p>Penyesuaian sensor kamera Bab 18.A.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti f2 tanpa menggeser kamera ke fokus baru.</p>

</details>

<details>
<summary><h3>C. Penjajaran Aksial dan Sensitivitas Pergeseran Bidang Filter</h3></summary>

<p>Toleransi salah posisi Δz di tengah sistem 4f.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung Δz_max = 1/(2λfx_max²) dari batas fasa π/2 [S1] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Galat fasa Δφ_err = πλΔz(fx²+fy²); efek paling berat pada frekuensi tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δz geseran aksial (m); fx_max batas frekuensi [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi λ dan fx_max ke Δz_max = 1/(2λfx_max²); pilih mikrometer sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk λ = 532 nm dan fx_max = 50 siklus/mm, Δz_max = 0,38 mm. Latihan: Δz_max bila fx_max = 100 siklus/mm? Kunci jawaban: 0,094 mm.</p>

<h4>Batas Cakupan</h4>
<p>Hanya mengkaji geseran aksial (bukan tilt).</p>

<h4>Keterkaitan</h4>
<p>Spesifikasi tahap translasi Bab 18.C.</p>

<h4>Kesalahan umum</h4>
<p>Menjajarkan filter hanya memakai penggaris kasar.</p>

</details>

<details>
<summary><h3>D. Keterbatasan Ukuran Bidang Fourier dan Apertur Lensa</h3></summary>

<p>Kapasitas informasi Space-Bandwidth Product.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung SBP = L_obj·2fx_max dari diameter filter D [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>fx_max = D/(2λf); SBP² untuk jumlah titik 2D independen.</p>

<h4>Definisi &amp; notasi</h4>
<p>L_obj lebar objek; D diameter filter [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung fx_max = D/(2λf); kalikan 2·L_obj untuk SBP 1D.</p>

<h4>Contoh &amp; latihan</h4>
<p>D = 40 mm, f = 200 mm, λ = 632,8 nm, L_obj = 12 mm memberi fx_max = 158,0 siklus/mm dan SBP 1D ≈ 3.793. Latihan: SBP² (2D)? Kunci jawaban: ≈ 14,38 juta.</p>

<h4>Batas Cakupan</h4>
<p>Batas teoretis lensa bebas aberasi.</p>

<h4>Keterkaitan</h4>
<p>Batas kapasitas sebelum Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Mengukur kapasitas hanya dari D tanpa fokus f.</p>

</details>

<details>
<summary><h3>E. Konfigurasi Iluminasi Kolimasi dan Koherensi Spasial</h3></summary>

<p>Pembersih berkas laser memakai pinhole filter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung diameter pinhole d_p ≈ 2,44 λ f_obj / D_beam [S2], [S3].</p>

<h4>Poin bahasan</h4>
<p>Objektif + pinhole di fokus + kolimator; pembuangan derau cincin debu.</p>

<h4>Definisi &amp; notasi</h4>
<p>f_obj fokus objektif; D_beam diameter berkas masuk [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung cakram Airy d_Airy; pilih pinhole 1,2–1,5× lebih besar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser λ = 632,8 nm, D_beam = 1,2 mm, objektif 10× (f_obj = 16 mm) memberi d_Airy = 20,6 µm (pilih pinhole 25 µm). Latihan: d_Airy pada objektif 20× (8 mm)? Kunci jawaban: 10,3 µm.</p>

<h4>Batas Cakupan</h4>
<p>Pinhole terlalu kecil memotong daya dan memicu dering.</p>

<h4>Keterkaitan</h4>
<p>Menjamin gelombang bidang bersih di Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Melewati tahap pinhole sehingga derau debu ikut tercitra.</p>

</details>

<details>
<summary><h3>F. Stabilitas Mekanis dan Reduksi Refleksi Internal</h3></summary>

<p>Menekan pantulan hantu dengan lapisan anti-refleksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan rugi pantulan Fresnel kaca polos vs AR V-coat [S3].</p>

<h4>Poin bahasan</h4>
<p>R = [(n−1)/(n+1)]² (~4,2% BK7); lapisan AR R < 0,5%; meja berperedam.</p>

<h4>Definisi &amp; notasi</h4>
<p>R reflektansi per muka kaca [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung rugi 4 muka = 1−(1−R)⁴ untuk kaca polos vs AR.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada BK7 (n = 1,515), R polos = 4,19% (rugi 4 muka 15,7%), sedangkan AR 0,25% hanya merugi 1,00%. Latihan: transmisi total 4 muka AR 0,25%? Kunci jawaban: 99,00%.</p>

<h4>Batas Cakupan</h4>
<p>Hanya pantulan permukaan; debu di Bab 18.D.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi desain meja Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Memasang kaca datar polos tegak lurus sumbu di fokus.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Prinsip Dasar Spatial Filtering dan Fungsi Alih</h2></summary>

<strong>Catatan:</strong> Penyisipan masker amplitudo atau fasa di bidang Fourier untuk mensintesis fungsi alih H(fx,fy) [S1] Bab 8.

<details>
<summary><h3>A. Hubungan Fungsi Alih H(fx,fy) dan Masker Filter tF(xf,yf)</h3></summary>

<p>Pemetaan posisi fisik masker ke respon frekuensi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengonversi spesifikasi H(fx,fy) menjadi ukuran fisik tF(xf,yf) pada fokus f [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>tF(xf,yf) = H(xf/(λf), yf/(λf)); sistem 4f sebagai konvolver analog.</p>

<h4>Definisi &amp; notasi</h4>
<p>tF transmitansi masker; skala λf (m²) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi fx = xf/(λf) dan fy = yf/(λf) ke profil desain H.</p>

<h4>Contoh &amp; latihan</h4>
<p>Filter Gaussian σf = 15 siklus/mm di f = 200 mm (λ = 632,8 nm) memiliki lebar fisik σx = λf·σf = 1,90 mm. Latihan: hitung σx bila f = 100 mm. Kunci jawaban: 0,95 mm.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada iluminasi koheren.</p>

<h4>Keterkaitan</h4>
<p>Dasar masker Bab 10–11.</p>

<h4>Kesalahan umum</h4>
<p>Salah membagi x/f tanpa faktor λ.</p>

</details>

<details>
<summary><h3>B. Filter Amplitudo Biner: Stop dan Celah</h3></summary>

<p>Topeng logam opak-transparan sederhana.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menilai kebutuhan kerapatan optik OD ≥ 3 agar kebocoran blokir ≤ 0,1% [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>tF ∈ {0, 1}; krom pada kaca; kemunculan lobus samping tepi tajam.</p>

<h4>Definisi &amp; notasi</h4>
<p>OD = −log10(T); OD = 3 → T = 0,1% [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan area opak; hitung T = 10^(−OD) untuk memeriksa kebocoran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penghalang DC krom memiliki OD = 3,5 sehingga kebocoran intensitas T = 10^(−3,5) = 0,0316%. Latihan: OD minimum agar kebocoran ≤ 0,01%? Kunci jawaban: OD ≥ 4,0.</p>

<h4>Batas Cakupan</h4>
<p>Tidak dapat mengontrol fasa maupun menekan dering.</p>

<h4>Keterkaitan</h4>
<p>Dipakai di filter dasar Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memakai tinta printer biasa (OD ≈ 1,2) sehingga cahaya DC bocor ~6%.</p>

</details>

<details>
<summary><h3>C. Filter Fasa Murni dan Kombinasi Kompleks</h3></summary>

<p>Modulasi fasa tanpa membuang daya optik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung ketebalan dielektrik d = φλ/[2π(n−1)] untuk pergeseran fasa φ [S1].</p>

<h4>Poin bahasan</h4>
<p>tF = exp[iφ(fx,fy)]; efisiensi transmisi mendekati 100%.</p>

<h4>Definisi &amp; notasi</h4>
<p>d ketebalan lapisan (m); n indeks bias bahan [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih target fasa φ; hitung d = φλ/[2π(n−1)].</p>

<h4>Contoh &amp; latihan</h4>
<p>Kuarsa (n = 1,460) untuk pergeseran π rad pada λ = 532 nm membutuhkan d = 578,3 nm. Latihan: ketebalan untuk π/2 rad (Zernike)? Kunci jawaban: 289,1 nm.</p>

<h4>Batas Cakupan</h4>
<p>Peka terhadap perubahan panjang gelombang laser.</p>

<h4>Keterkaitan</h4>
<p>Dasar pelat Zernike Bab 12 & vortex 11.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan filter fasa menghapus daya DC total.</p>

</details>

<details>
<summary><h3>D. Filter Redaman Gradual (Apodisasi) untuk Menekan Osilasi Gibbs</h3></summary>

<p>Menghaluskan tepi masker untuk meredam dering.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan lobus samping sinc² biner (−13,3 dB) terhadap filter Gaussian [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Fenomena Gibbs; profil exp(−f²/2σ²); trade-off lebar lobus vs dering.</p>

<h4>Definisi &amp; notasi</h4>
<p>σ standar deviasi Gaussian; PSLR (dB) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ganti tepi biner dengan profil Gaussian; ukur penurunan puncak dering.</p>

<h4>Contoh &amp; latihan</h4>
<p>Filter Gaussian σ = 20 siklus/mm bebas lobus samping dengan lebar PSF σx = 1/(2πσ) = 7,96 µm. Latihan: transmitansi daya |H|² di f = 2σ? Kunci jawaban: 1,83%.</p>

<h4>Batas Cakupan</h4>
<p>Melebarkan lobus utama PSF sedikit.</p>

<h4>Keterkaitan</h4>
<p>Menyempurnakan filter tepi Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memotong Gaussian terlalu sempit di r = 1σ.</p>

</details>

<details>
<summary><h3>E. Pengukuran Transmitansi dan Kalibrasi Filter Spasial</h3></summary>

<p>Verifikasi eksperimen fungsi alih masker.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kontras Michelson C = (Imax−Imin)/(Imax+Imin) saat uji kisi USAF [S2], [S3].</p>

<h4>Poin bahasan</h4>
<p>Pemindaian profil T(xf); uji keterulangan memakai sensor daya.</p>

<h4>Definisi &amp; notasi</h4>
<p>C kontras Michelson; T(xf) = I_out/I_in [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur puncak terang Imax dan lembah gelap Imin; hitung C.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pengukuran kisi USAF menghasilkan Imax = 180 µW/cm² dan Imin = 12 µW/cm², memberi C = 0,875. Latihan: hitung C bila Imin naik menjadi 45 µW/cm². Kunci jawaban: 0,600.</p>

<h4>Batas Cakupan</h4>
<p>Hanya mengukur amplitudo (fasa butuh interferometer).</p>

<h4>Keterkaitan</h4>
<p>Penutup desain Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Mengkalibrasi filter hanya di satu titik tengah.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Filter Low-Pass, High-Pass, dan Band-Pass Optik</h2></summary>

<strong>Catatan:</strong> Topeng selektif dasar di bidang Fourier untuk penghalusan, tepi, pita skala, dan notch [S1] Bab 8.

<details>
<summary><h3>A. Filter Low-Pass (Lubang Lingkaran) untuk Penghalusan Citra</h3></summary>

<p>Pemotongan detail halus dan derau bintik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung frekuensi potong fc = R/(λf) dan periode terkecil lolos [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>H = circ(r/R); hubungan bukaan iris dengan kabur tepi.</p>

<h4>Definisi &amp; notasi</h4>
<p>R jari-jari iris (m); Λmin = 1/fc [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Atur diameter iris D = 2λf·fc tepat di bawah frekuensi derau.</p>

<h4>Contoh &amp; latihan</h4>
<p>Iris R = 0,80 mm di f = 200 mm (λ = 632,8 nm) menghasilkan fc = 6,32 siklus/mm (Λmin = 158,2 µm). Latihan: diameter 2R agar fc = 10 siklus/mm? Kunci jawaban: 2,53 mm.</p>

<h4>Batas Cakupan</h4>
<p>Menurunkan ketajaman citra secara merata.</p>

<h4>Keterkaitan</h4>
<p>Kebalikan high-pass 10.B.</p>

<h4>Kesalahan umum</h4>
<p>Menutup iris terlalu rapat hingga objek buram.</p>

</details>

<details>
<summary><h3>B. Filter High-Pass (Penghalang Sumbu) untuk Penguatan Kontras Tepi</h3></summary>

<p>Memblokir DC latar rata untuk menonjolkan tepi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung ukuran titik penghalang r_stop = λf·fc_low [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>H = 1 − circ(r/r_stop); prinsip medan gelap; kehilangan daya besar.</p>

<h4>Definisi &amp; notasi</h4>
<p>r_stop jari-jari penghalang (m); fc_low batas bawah lolos [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan frekuensi latar lambat; pasang titik krom berdiameter 2·r_stop.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk meredam latar < 2,0 siklus/mm pada f = 250 mm, λ = 532 nm, titik penghalang berjari-jari r_stop = 0,266 mm. Latihan: fc_low jika diameter titik 1,00 mm? Kunci jawaban: 3,76 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Membuang > 90% daya laser sehingga butuh eksposur panjang.</p>

<h4>Keterkaitan</h4>
<p>Fondasi dark-field Bab 11.A.</p>

<h4>Kesalahan umum</h4>
<p>Titik blokir terlalu besar merusak interior objek.</p>

</details>

<details>
<summary><h3>C. Filter Band-Pass (Cincin Anular) untuk Seleksi Skala Pola</h3></summary>

<p>Isolasi pita frekuensi objek tertentu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jari-jari dalam R1 dan luar R2 masker cincin anular [S1].</p>

<h4>Poin bahasan</h4>
<p>H = circ(r/R2) − circ(r/R1); lebar pita Δf = fc2 − fc1.</p>

<h4>Definisi &amp; notasi</h4>
<p>R1 = λf·fc1; R2 = λf·fc2 [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan f_mid ≈ 1/d_target; hitung R1 dan R2 mengapit f_mid.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pita 10–25 siklus/mm (f = 200 mm, λ = 632,8 nm) memakai R1 = 1,27 mm dan R2 = 3,16 mm. Latihan: lebar pita Δf? Kunci jawaban: 15,0 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Sangat peka terhadap eksentrisitas pemasangan.</p>

<h4>Keterkaitan</h4>
<p>Terkait seleksi ukuran kisi Bab 13.</p>

<h4>Kesalahan umum</h4>
<p>Cincin melayang tanpa penyangga atau kaca substrat.</p>

</details>

<details>
<summary><h3>D. Filter Band-Stop (Notch) untuk Penghapusan Pola Periodik</h3></summary>

<p>Memblokir bintik orde kisi latar belakang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan koordinat fisik bintik orde (±λf·m/d, 0) untuk penutup notch [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Isolasi pola periodik tanpa mengaburkan detail acak citra.</p>

<h4>Definisi &amp; notasi</h4>
<p>fx0 = ±m/d; xf0 = ±λf·fx0 [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur posisi orde kisi di bidang Fourier; tutup tepat bintik dengan titik opak kecil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Garis raster d = 40 µm (fx0 = 25 siklus/mm) di f = 150 mm, λ = 632,8 nm muncul di xf0 = ±2,37 mm. Latihan: posisi orde kedua (m = 2)? Kunci jawaban: ±4,75 mm.</p>

<h4>Batas Cakupan</h4>
<p>Tidak efektif untuk derau acak (speckle).</p>

<h4>Keterkaitan</h4>
<p>Dipakai pada inspeksi wafer Bab 13.E.</p>

<h4>Kesalahan umum</h4>
<p>Titik notch terlalu besar memakan sinyal objek.</p>

</details>

<details>
<summary><h3>E. Analisis Rasio Sinyal-Derau dan Energi Keluaran Filter</h3></summary>

<p>Efisiensi daya optik berbasis teorema Parseval.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung ηE = ∬|H·A|² / ∬|A|² dan daya laser minimum [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Porsi energi puncak DC vs pita tinggi; kebutuhan sensitivitas sensor.</p>

<h4>Definisi &amp; notasi</h4>
<p>ηE efisiensi energi (%); P_out = ηE·P_in [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Integrasikan daya di zona lolos H = 1; bagi terhadap total daya masukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika 85% energi dari 10,0 mW berada di puncak DC dan diblokir high-pass ideal, daya tersisa P_out = 1,50 mW (ηE = 15,0%). Latihan: daya laser min bila sensor butuh 0,30 mW dan ηE = 3,0%? Kunci jawaban: 10,0 mW.</p>

<h4>Batas Cakupan</h4>
<p>Mengabaikan absorpsi kaca dan pantulan Fresnel.</p>

<h4>Keterkaitan</h4>
<p>Penutup Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Mengira daya citra pasca-filter tetap sebesar laser awal.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Deteksi Tepi Optik (Optical Edge Detection)</h2></summary>

<strong>Catatan:</strong> Ekstraksi kontur objek secara paralel melalui dark-field, diferensiator, Laplacian, vortex, dan celah arah [S1], [S2].

<details>
<summary><h3>A. Deteksi Tepi melalui Pemblokiran Komponen DC (Dark-Field)</h3></summary>

<p>Menyorot kontur dengan memadamkan latar seragam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung intensitas tepi I_out ∝ |Ui − Ūi|² pada medan gelap [S1].</p>

<h4>Poin bahasan</h4>
<p>Penghapusan rata-rata Ūi; munculnya kontur ganda simetris.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ūi amplitudo rata-rata; r_DC jari-jari blokir [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih medan terhadap latar Ūi; kuadratkan untuk intensitas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Latar Ūi = 0,80 dan fitur Ui = 1,00 memberi intensitas tepi medan gelap |1,00−0,80|² = 0,040 di atas latar 0,000. Latihan: kontras Michelson ideal? Kunci jawaban: 1,000 (100%).</p>

<h4>Batas Cakupan</h4>
<p>Gradien lambat ikut hilang bila r_DC terlalu besar.</p>

<h4>Keterkaitan</h4>
<p>Dibandingkan diferensiator 11.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan garis tepi satu piksel tanpa difraksi.</p>

</details>

<details>
<summary><h3>B. Filter Diferensiator Spasial ∂/∂x dan ∂/∂y</h3></summary>

<p>Turunan orde satu sebagai perkalian i2πfx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merancang masker H(fx) = i·fx/f_max dengan lompatan fasa π [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>F{∂U/∂x} = i2πfx A; kepekaan tepi tegak lurus sumbu filter.</p>

<h4>Definisi &amp; notasi</h4>
<p>H(fx) = i fx/f_max; |H| ≤ 1 [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Buat gradien |fx|/f_max dan tambah pelat fasa π di separuh fx < 0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Diferensiator pita ±40 siklus/mm pada fx = 20 siklus/mm memberi |H| = 0,500 (daya 25,0%). Latihan: transmitansi daya pada fx = 10 siklus/mm? Kunci jawaban: 6,25%.</p>

<h4>Batas Cakupan</h4>
<p>Hanya peka pada tepi ortogonal sumbu x.</p>

<h4>Keterkaitan</h4>
<p>Diperluas isotropik di 11.C.</p>

<h4>Kesalahan umum</h4>
<p>Lupa pelat fasa π pada separuh bidang negatif.</p>

</details>

<details>
<summary><h3>C. Filter Laplacian Isotropik ∇² untuk Deteksi Tepi Segala Arah</h3></summary>

<p>Deteksi kontur tanpa bergantung sudut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan fungsi kuadratik radial H(f_r) = −(f_r/f_max)² [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>F{∇²U} = −4π²(fx²+fy²)A; isotropik tanpa lompatan fasa π; peka derau tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>f_r = √(fx²+fy²); H(f_r) = −(f_r/f_max)² [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rancang masker parabolik radial; batasi di luar R_max.</p>

<h4>Contoh &amp; latihan</h4>
<p>Filter Laplacian f_max = 50 siklus/mm pada f_r = 25 siklus/mm memberi |H| = 0,250 (daya 6,25%). Latihan: rasio daya f_r = 40 vs 20 siklus/mm? Kunci jawaban: 16,0×.</p>

<h4>Batas Cakupan</h4>
<p>Peka terhadap speckle; padukan Gaussian (LoG).</p>

<h4>Keterkaitan</h4>
<p>Alternatif fasa murni di 11.D.</p>

<h4>Kesalahan umum</h4>
<p>Memakai Laplacian tanpa batas luar penekan derau.</p>

</details>

<details>
<summary><h3>D. Filter Fasa Spiral (Vortex) untuk Deteksi Tepi Isotropik</h3></summary>

<p>Pelat azimut exp(iθ) berefisiensi tinggi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung tinggi undakan kaca pelat fasa spiral l = 1 [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Transformasi Hilbert radial 2D; muatan topologis l; peniadaan interior datar.</p>

<h4>Definisi &amp; notasi</h4>
<p>H(θ) = exp(ilθ); h_step = lλ/(n−1) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sejajarkan singularitas pusat vortex tepat di titik DC bidang Fourier.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat kaca (n = 1,520, l = 1) pada λ = 532 nm memiliki undakan h_step = 1.023,1 nm. Latihan: tinggi undakan bila l = 2? Kunci jawaban: 2.046,2 nm.</p>

<h4>Batas Cakupan</h4>
<p>Sensitif terhadap pergeseran pusat beberapa µm.</p>

<h4>Keterkaitan</h4>
<p>Alternatif daya tinggi terhadap 11.C.</p>

<h4>Kesalahan umum</h4>
<p>Memakai pelat desain 633 nm untuk laser 532 nm.</p>

</details>

<details>
<summary><h3>E. Filter Celah (Directional Slit) untuk Ekstraksi Orientasi Garis</h3></summary>

<p>Pemisahan garis atau serat berdasarkan sudut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan sudut objek θ_obj ke sudut celah θ_slit = θ_obj + 90° [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Ortogonalitas posisi–frekuensi; kompromi lebar celah vs selektivitas sudut.</p>

<h4>Definisi &amp; notasi</h4>
<p>θ_slit = θ_obj + 90°; Δθ ≈ 2 arctan(w/(2r_f)) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Putar celah tegak lurus garis target; amati isolasi arah di keluaran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Garis miring 35° diloloskan celah di 125°; lebar w = 0,20 mm di r_f = 2,00 mm memberi Δθ ≈ 5,7°. Latihan: θ_slit untuk garis horizontal? Kunci jawaban: 90,0°.</p>

<h4>Batas Cakupan</h4>
<p>Garis melengkung akan terpotong di bagian luar sudut seleksi.</p>

<h4>Keterkaitan</h4>
<p>Dipakai di inspeksi kain 13.D.</p>

<h4>Kesalahan umum</h4>
<p>Memasang celah sejajar arah garis objek.</p>

</details>

<details>
<summary><h3>F. Evaluasi Lebar Tepi dan Artefak Dering Optik</h3></summary>

<p>Kuantifikasi ketajaman tepi 10%–90%.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung lebar transisi w_edge ≈ 0,44/fc untuk batas difraksi [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Rise width 10%–90%; kompromi ketajaman vs overshoot Gibbs.</p>

<h4>Definisi &amp; notasi</h4>
<p>w_edge (m); fc frekuensi potong (siklus/m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil profil potongan melintang tepi; ukur jarak 10%–90% dan cek 0,44/fc.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada fc = 40 siklus/mm, lebar transisi tepi teoritis w_edge ≈ 11,0 µm. Latihan: fc minimum agar w_edge ≤ 5,0 µm? Kunci jawaban: 88,0 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Untuk tepi ganda dark-field gunakan FWHM.</p>

<h4>Keterkaitan</h4>
<p>Menutup Bab 11 menuju Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Menilai ketajaman tepi hanya secara visual.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Pemfilteran Fasa: Schlieren dan Mikroskopi Kontras Fasa Zernike</h2></summary>

<strong>Catatan:</strong> Visualisasi objek fasa transparan lemah di bidang Fourier [S1] Bab 6 dan [S4] Bab 8.

<details>
<summary><h3>A. Objek Fasa Lemah dan Pendekatan Linier exp(iφ) ≈ 1 + iφ</h3></summary>

<p>Sifat kuadratur antara DC dan sinyal terdifraksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan kontras citra biasa hanya ~φ² untuk φ ≪ 1 rad [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Ekspansi Taylor 1+iφ; |1+iφ|² ≈ 1+φ²; tak terlihatnya objek fasa murni.</p>

<h4>Definisi &amp; notasi</h4>
<p>φ ≤ 0,2 rad syarat fasa lemah [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan suku DC (1) dan fluktuasi (iφ); hitung kontras tanpa filter.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sel tipis φ = 0,10 rad tanpa filter menghasilkan I ≈ 1 + 0,010 = 1,010 (kontras 1,0%). Latihan: kontras awal bila φ = 0,05 rad? Kunci jawaban: 0,25%.</p>

<h4>Batas Cakupan</h4>
<p>Tidak sah untuk objek tebal (φ > 0,3 rad).</p>

<h4>Keterkaitan</h4>
<p>Motivasi pelat Zernike 12.B.</p>

<h4>Kesalahan umum</h4>
<p>Memakai linierisasi pada φ ≥ 1 rad.</p>

</details>

<details>
<summary><h3>B. Pergeseran Fasa Pelat Zernike ±π/2</h3></summary>

<p>Mengubah kuadratur fasa menjadi intensitas 1 ± 2φ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan I ≈ 1 ± 2φ dengan pergeseran DC sebesar ±π/2 [S4] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Kontras positif (+π/2) vs negatif (−π/2); lonjakan visibilitas 2φ vs φ².</p>

<h4>Definisi &amp; notasi</h4>
<p>H(0,0) = exp(±iπ/2) = ±i [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan suku DC (1) dengan ±i; jumlahkan iφ; kuadratkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk sel φ = 0,10 rad, pelat +π/2 menghasilkan I ≈ 1,200 (kontras 20,0%, naik 20×). Latihan: I untuk pelat −π/2? Kunci jawaban: 0,800.</p>

<h4>Batas Cakupan</h4>
<p>Cahaya terdifraksi harus lepas dari cakram DC.</p>

<h4>Keterkaitan</h4>
<p>Dioptimasi redaman di 12.C.</p>

<h4>Kesalahan umum</h4>
<p>Menukar arti kontras terang/gelap.</p>

</details>

<details>
<summary><h3>C. Optimasi Redaman Amplitudo pada Cincin Fasa</h3></summary>

<p>Penyeimbangan amplitudo latar terhadap sinyal lemah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kenaikan kontras 2φ/a saat daya latar diredam a² [S4].</p>

<h4>Poin bahasan</h4>
<p>H(0,0) = a exp(±iπ/2); I ≈ a² ± 2aφ; T_disk lazim 10%–25%.</p>

<h4>Definisi &amp; notasi</h4>
<p>a transmitansi amplitudo (0 < a ≤ 1); T_disk = a² [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung a = √T_disk; evaluasi kontras relatif 2φ/a.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek φ = 0,04 rad dengan T_disk = 16% (a = 0,40) memberi I ≈ 0,16 ± 0,032 (kontras relatif 20,0%, naik 2,5×). Latihan: kenaikan bila T_disk = 9%? Kunci jawaban: 3,33×.</p>

<h4>Batas Cakupan</h4>
<p>Redaman berlebih membuat derau kamera dominan.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi mikroskopi Zernike.</p>

<h4>Kesalahan umum</h4>
<p>Mengira redaman menaikkan resolusi optik.</p>

</details>

<details>
<summary><h3>D. Optika Schlieren dengan Ujung Pisau (Knife-Edge)</h3></summary>

<p>Visualisasi gradien indeks bias aliran udara.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kontras ΔI/I = f·εx/a_s dari sudut belok sinar εx [S2], [S3].</p>

<h4>Poin bahasan</h4>
<p>H(fx) = u(fx); sensitivitas sebanding fokus f; gradien tegak lurus pisau.</p>

<h4>Definisi &amp; notasi</h4>
<p>εx = ∫(1/n)(∂n/∂x)dz; Δx = f·εx [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ubah defleksi εx menjadi pergeseran Δx = f·εx di bidang pisau; bagi dengan tinggi berkas terbuka a_s.</p>

<h4>Contoh &amp; latihan</h4>
<p>Defleksi εx = 0,20 mrad di f = 500 mm memberi Δx = 0,100 mm; bila a_s = 0,500 mm maka ΔI/I = 20,0%. Latihan: kontras bila f = 1.000 mm? Kunci jawaban: 40,0%.</p>

<h4>Batas Cakupan</h4>
<p>Tidak peka gradien sejajar tepi pisau.</p>

<h4>Keterkaitan</h4>
<p>Terkait diferensiator 11.B.</p>

<h4>Kesalahan umum</h4>
<p>Memotong berkas terlalu dalam hingga tepi kabur.</p>

</details>

<details>
<summary><h3>E. Artefak Halo dan Shade-Off pada Kontras Fasa</h3></summary>

<p>Distorsi tepi terang dan peredupan tengah objek lebar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menilai ambang lebar objek terhadap fc_halo = r_disk/(λf) pada φ = 0,08 rad [S4].</p>

<h4>Poin bahasan</h4>
<p>Kebocoran frekuensi rendah ke cakram DC; sifat semi-kuantitatif Zernike.</p>

<h4>Definisi &amp; notasi</h4>
<p>fc_halo = r_disk/(λf); φ = 0,08 rad ≪ 1 [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan ukuran objek D terhadap 1/fc_halo untuk memprediksi halo.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan r_disk = 0,11 mm, f = 200 mm, λ = 550 nm (fc_halo = 1,00 siklus/mm), objek fasa lemah φ = 0,08 rad selebar 5,0 mm menampilkan tepi I+ ≈ 1,16 namun tengah meredup mendekati 1,00. Latihan: lebar maks bebas shade-off parah? Kunci jawaban: ≲ 1,00 mm.</p>

<h4>Batas Cakupan</h4>
<p>Untuk fasa absolut gunakan interferometri holografi (Buku 41).</p>

<h4>Keterkaitan</h4>
<p>Jembatan ke Abbe Bab 13.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap halo sebagai membran sel asli.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Analisis dan Seleksi Pola Periodik (Eksperimen Abbe)</h2></summary>

<strong>Catatan:</strong> Teori pembentukan citra mikroskop Abbe dan pencitraan mandiri Talbot [S3] Bab 10, [S4] Bab 8.

<details>
<summary><h3>A. Eksperimen Abbe dan Orde Difraksi Primer di Bidang Belakang</h3></summary>

<p>Syarat minimal dua orde untuk melihat kisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jarak orde Δxf = λf/d dan batas resolusi d_min = λ/NA [S4] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>sin θm = mλ/d; penentuan keterpecahan kisi dari NA objektif.</p>

<h4>Definisi &amp; notasi</h4>
<p>d periode kisi; NA = n sin θmax [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung θ1 = arcsin(λ/d); bandingkan sin θ1 terhadap NA.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objektif f = 18 mm, λ = 550 nm, kisi d = 10 µm memberi Δxf = 0,990 mm. Latihan: d_min pada iluminasi normal untuk NA = 0,40? Kunci jawaban: 1,375 µm.</p>

<h4>Batas Cakupan</h4>
<p>Iluminasi miring menggandakan batas ke λ/(2NA).</p>

<h4>Keterkaitan</h4>
<p>Dasar pemblokiran orde 13.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengira orde nol tunggal cukup membentuk kisi.</p>

</details>

<details>
<summary><h3>B. Rekonstruksi Kisi dengan Memblokir Orde Ganjil atau Genap</h3></summary>

<p>Penggandaan frekuensi tampak kisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan periode tampak menjadi d/2 ketika orde nol diblokir [S3] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Interferensi dua berkas ±1 membentuk pola cos²(2πx/d).</p>

<h4>Definisi &amp; notasi</h4>
<p>d_img = d/2 (hanya orde ±1) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Blokir m = 0 di tengah bidang fokus; amati kerapatan garis di keluaran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi d = 50 µm tanpa orde nol menampilkan periode tampak 25 µm (40 siklus/mm). Latihan: periode jika hanya orde ±2 lolos? Kunci jawaban: 12,5 µm.</p>

<h4>Batas Cakupan</h4>
<p>Bukan super-resolusi karena ±1 tetap harus masuk lensa.</p>

<h4>Keterkaitan</h4>
<p>Bukti eksperimen teori Abbe.</p>

<h4>Kesalahan umum</h4>
<p>Mengira hasil blokir DC hanya versi redup kisi asli.</p>

</details>

<details>
<summary><h3>C. Teori Efek Talbot (Pencitraan Ulang Sendiri Periodik)</h3></summary>

<p>Bayangan tajam kisi berulang tanpa lensa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jarak Talbot zT = 2d²/λ dan setengah Talbot d²/λ [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Sinkronisasi fasa paraksial m²λz/d²; pergeseran setengah periode di zT/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>zT = 2d²/λ (m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi d dan λ ke 2d²/λ; cek jumlah orde paraksial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi d = 100 µm pada λ = 532 nm berulang di zT = 37,59 mm (geser setengah di 18,80 mm). Latihan: zT jika d = 200 µm? Kunci jawaban: 150,38 mm.</p>

<h4>Batas Cakupan</h4>
<p>Pada kisi terbatas, tajam hanya di zona pusat berkas.</p>

<h4>Keterkaitan</h4>
<p>Dasar sensor Shack-Hartmann.</p>

<h4>Kesalahan umum</h4>
<p>Mengira zT linier terhadap d alih-alih d².</p>

</details>

<details>
<summary><h3>D. Penyaringan Arah pada Jaringan Kain dan Pola Kisi 2D</h3></summary>

<p>Isolasi benang vertikal vs horizontal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memilih orientasi celah Fourier ortogonal untuk memisahkan kisi 2D [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Spektrum silang fx (garis vertikal) dan fy (garis horizontal).</p>

<h4>Definisi &amp; notasi</h4>
<p>dx, dy periode anyaman; celah vertikal → fy [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tutup satu lengan silang spektrum; amati arah benang tersisa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ayakan 20 baris/mm (vertikal) dan 10 baris/mm (horizontal) di f = 200 mm, λ = 632,8 nm memiliki orde ±1 di x = ±2,53 mm dan y = ±1,27 mm. Latihan: posisi x untuk 25 baris/mm? Kunci jawaban: ±3,16 mm.</p>

<h4>Batas Cakupan</h4>
<p>Cacat acak di luar silang dapat ikut teredam.</p>

<h4>Keterkaitan</h4>
<p>Lanjutan celah 11.E.</p>

<h4>Kesalahan umum</h4>
<p>Membuka celah sejajar garis target.</p>

</details>

<details>
<summary><h3>E. Deteksi Cacat Periodik dengan Pemblokiran Bintik Orde Kisi</h3></summary>

<p>Isolasi anomali non-periodik wafer.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung penguatan rasio daya cacat terhadap latar setelah blokir notch [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Pemisahan energi periodik (bintik diskret) dari cacat acak (tersebar).</p>

<h4>Definisi &amp; notasi</h4>
<p>G_SNR faktor penguatan kontras cacat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Blokir seluruh orde (m,n) kisi sehat; hitung rasio sisa latar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika 96% daya di kisi dan 4% di cacat, blokir notch 99% menaikkan rasio cacat/latar dari 0,042 menjadi 4,17 (100×). Latihan: sisa daya latar bila blokir 95%? Kunci jawaban: 4,8%.</p>

<h4>Batas Cakupan</h4>
<p>Cacat berperiode persis sama ikut terblokir.</p>

<h4>Keterkaitan</h4>
<p>Penutup Bab 13 menuju Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Dipakai pada objek non-periodik tunggal.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Korelasi Optik dan Filter Terpadan (VanderLugt)</h2></summary>

<strong>Catatan:</strong> Sintesis filter kompleks konjugat untuk pengenalan pola optik, korelasi silang, dan deteksi target dalam derau mengacu Goodman [S1] Bab 8 serta Saleh &amp; Teich [S2] Bab 4.

<details>
<summary><h3>A. Konvolusi versus Korelasi Silang Spasial</h3></summary>

<p>Membedakan pembalikan koordinat pada keluaran sistem 4f.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memisahkan lokasi puncak korelasi dari puncak konvolusi pada bidang keluaran sistem 4f [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Definisi (g ⊗ h)(x) = ∫ g(ξ) h*(ξ−x) dξ; spektrum korelasi G(fx)H*(fx); pembalikan koordinat ganda pada arsitektur 4f.</p>

<h4>Definisi &amp; notasi</h4>
<p>⊗ operator korelasi silang; * konjugat kompleks; (x0, y0) koordinat target pada masukan [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ubah tanda koordinat pada transformasi balik 4f; bandingkan posisi puncak G·H terhadap G·H*.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek target berada di x0 = +3,20 mm dan y0 = −1,40 mm pada masukan sistem 4f f1 = f2 = 250 mm. Dengan filter konjugat H*, puncak autokorelasi muncul di koordinat terbalik x = -3,20 mm, y = +1,40 mm. Latihan: bila target digeser ke (+4,50; +2,10) mm, di mana lokasi puncak? Kunci jawaban: (−4,50; −2,10) mm.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada iluminasi koheren dengan sensitivitas tinggi terhadap rotasi dan skala target.</p>

<h4>Keterkaitan</h4>
<p>Memperluas fungsi alih 9.A menjadi filter kompleks penuh.</p>

<h4>Kesalahan umum</h4>
<p>Mengira sistem 4f tanpa pembalikan koordinat langsung menghasilkan korelasi alih-alih konvolusi [S1].</p>

</details>

<details>
<summary><h3>B. Konstruksi Filter Terpadan Klasik VanderLugt</h3></summary>

<p>Merekam fasa konjugat spektrum target menggunakan berkas referensi miring.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung sudut berkas referensi minimum agar suku korelasi terpisah dari suku DC dan konvolusi [S1] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Interferensi |S(fx,fy) + R exp(−i2πfx·b)|²; empat suku transmisi; pemisahan spasial di bidang keluaran; kondisi b > 3W/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>S(fx,fy) spektrum target; R amplitudo referensi; b = f sin θr; W lebar objek [S1], [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur lebar maksimum objek W; hitung jarak geser minimum b = 1,5W; tentukan sudut θr = arcsin(b/f).</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek karakter berukuran W = 4,0 mm dipasang pada sistem f = 300 mm. Agar tiga suku di bidang keluaran bebas tumpang tindih, diperlukan pergeseran minimal b = 1,5 × 4,0 = 6,00 mm sehingga sudut referensi θr ≥ arcsin(6,0/300) = 1,15°. Latihan: hitung θr jika f = 400 mm dan W = 4,0 mm. Kunci jawaban: 0,86°.</p>

<h4>Batas Cakupan</h4>
<p>Terbatas oleh resolusi medium perekam holografik atau piksel SLM.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan prinsip interferensi fasa yang sama dengan hologram off-axis.</p>

<h4>Kesalahan umum</h4>
<p>Memakai sudut referensi terlalu kecil sehingga puncak korelasi menumpuk di ekor suku DC [S1].</p>

</details>

<details>
<summary><h3>C. Filter Terpadan Fasa-Saja (POF) untuk Puncak Tajam</h3></summary>

<p>Menekan bobot amplitudo rendah guna mempertajam rasio puncak terhadap lantai sisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan efisiensi energi dan ketajaman puncak antara filter terpadan klasik dan POF [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>H_POF(fx,fy) = S*(fx,fy)/|S(fx,fy)| = exp(−iφS); efisiensi difraksi η mendekati 100%; peningkatan SNR puncak korelasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>φS fasa spektrum target; η rasio daya difraksi terhadap daya insiden [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi amplitudo filter ke satuan di setiap frekuensi spasial; evaluasi lebar puncak autokorelasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah filter amplitudo klasik melewatkan rata-rata 12% daya insiden, sedangkan filter fasa-saja biner transparan melewatkan 40,5% pada orde pertama (4/π² = 40,5%). Penguatan efisiensi orde pertama mencapai 3,38×. Latihan: berapa efisiensi ideal POF kontinu tanpa rugi serapan? Kunci jawaban: 100%.</p>

<h4>Batas Cakupan</h4>
<p>Sangat rentan terhadap derau frekuensi tinggi apabila amplitudo sinyal target lemah.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar filter korelasi berbasis SLM fasa Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap POF kebal terhadap rotasi objek padahal sensitivitas sudutnya lebih tajam dari CMF.</p>

</details>

<details>
<summary><h3>D. Korelator Transformasi Gabungan (JTC)</h3></summary>

<p>Melakukan korelasi dua objek secara paralel di bidang masukan tanpa filter tersintesis awal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung frekuensi pita interferensi JTC dan jarak pemisahan dua citra masukan [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Spektrum daya gabungan |G + R|² = |G|² + |R|² + 2|G||R|cos(2πfx·2d + Δφ); periode frinji Λf = λf/(2d).</p>

<h4>Definisi &amp; notasi</h4>
<p>2d jarak pusat-ke-pusat antara objek uji dan referensi di bidang masukan; Λf periode frinji [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun citra uji dan referensi terpisah sejauh 2d; rekam spektrum daya di kamera; lakukan transformasi Fourier kedua.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua objek berjarak 2d = 8,0 mm disinari λ = 632,8 nm pada lensa f = 250 mm. Periode frinji interferensi di bidang fokus adalah Λf = λf/(2d) = 19,78 µm. Latihan: jika sensor memiliki piksel 4,9 µm, berapa piksel per periode frinji? Kunci jawaban: 4,04 piksel.</p>

<h4>Batas Cakupan</h4>
<p>Membutuhkan kamera beresolusi tinggi agar frinji tidak mengalami aliasing spasial.</p>

<h4>Keterkaitan</h4>
<p>Alternatif bebas-penjajaran terhadap arsitektur VanderLugt 14.B.</p>

<h4>Kesalahan umum</h4>
<p>Meletakkan kedua objek terlalu dekat sehingga puncak korelasi menyatu dengan puncak DC di tahap kedua.</p>

</details>

<details>
<summary><h3>E. Sensitivitas Rotasi, Skala, dan Toleransi Korelasi Optik</h3></summary>

<p>Mengukur penurunan puncak korelasi akibat ketidakselarasan sudut dan perbesaran objek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung batas rotasi maksimum yang masih mempertahankan puncak korelasi di atas 50% [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Lebar sudut penerimaan Δθ ≈ 1/(W·fmax); pengaruh ketidaksesuaian skala ΔM terhadap pergeseran frekuensi spasial.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δθ toleransi rotasi (rad); fmax frekuensi spasial dominan objek (siklus/m) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan perkalian ruang-bandwidth W·fmax; hitung Δθ ≈ 1/(W·fmax) dalam derajat; rancang bank filter multi-sudut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Target berdiameter W = 5,0 mm didominasi frekuensi fmax = 8,0 siklus/mm. Toleransi rotasi pendekatan adalah Δθ ≈ 1/(5,0 × 8,0) = 0,025 rad (1,43°). Untuk cakupan 360° penuh diperlukan sekitar 252 filter rotasi. Latihan: hitung Δθ jika fmax = 4,0 siklus/mm. Kunci jawaban: 2,86°.</p>

<h4>Batas Cakupan</h4>
<p>Batas ini bersifat estimasi orde pertama; objek simetris radial jauh lebih toleran terhadap rotasi.</p>

<h4>Keterkaitan</h4>
<p>Menutup analisis pengenalan pola koheren sebelum beralih ke inkoheren Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap korelator optik klasik bersifat invarian terhadap rotasi dan skala secara alami.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Pengolahan Citra Inkoheren, OTF, dan Arsitektur Hibrida</h2></summary>

<strong>Catatan:</strong> Menganalisis batasan penyaringan pada iluminasi inkoheren serta menggabungkan keunggulan paralelisme optik dengan fleksibilitas komputasi digital [S1] Bab 6, [S4] Bab 9.

<details>
<summary><h3>A. Fungsi Alih Optik (OTF) sebagai Autokorelasi Pupil</h3></summary>

<p>Menghubungkan pupil kompleks koheren dengan respon frekuensi sistem inkoheren.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan batas potong OTF (2fc) dari autokorelasi pupil lingkaran [S1] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>H_OTF(fx,fy) = (P ⊗ P)(λdi·fx, λdi·fy) / ∬|P|²; frekuensi potong inkoheren f_inc = 2 f_coh = D/(λdi).</p>

<h4>Definisi &amp; notasi</h4>
<p>D diameter pupil; di jarak bayangan; MTF = |H_OTF|; PTF = arg(H_OTF) [S1], [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Geser dua salinan pupil sejauh Δx = λdi·fx; hitung luas irisan; bagi dengan luas pupil total.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lensa f/4 (NA = 0,125) pada λ = 550 nm memiliki frekuensi potong koheren fc = NA/λ = 227,3 siklus/mm dan batas potong inkoheren f_inc = 2fc = 454,5 siklus/mm. Latihan: pada fx = fc, berapa nilai MTF lensa lingkaran bebas aberasi? Kunci jawaban: ≈0,391 (39,1%).</p>

<h4>Batas Cakupan</h4>
<p>OTF tidak dapat negatif secara bebas pada sistem bebas-aberasi sehingga filter penajam langsung terbatas.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi teori PSF dan CSF sistem koheren sebelumnya.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan frekuensi potong koheren dan inkoheren sehingga salah faktor 2 [S1].</p>

</details>

<details>
<summary><h3>B. Keterbatasan Penyaringan Negatif pada Intensitas Inkoheren</h3></summary>

<p>Menjelaskan mengapa sistem inkoheren murni tidak dapat mengurangi intensitas secara langsung.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan kendala non-negativitas PSF dan solusi bias dua-kanal [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>I_out = I_in * PSF dengan PSF = |h|² ≥ 0; tidak dapat melakukan diferensiasi orde dua (Laplacian) langsung dalam satu kanal optik.</p>

<h4>Definisi &amp; notasi</h4>
<p>PSF fungsi sebar titik intensitas; ΔI bias intensitas untuk pengurangan elektronik [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan bobot positif h+ dan negatif h−; citrakan keduanya melalui pupil berbeda; kurangkan secara elektronik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk mengimplementasikan kernel pengurang kontras dengan bobot +1 dan −0,6, jalur pertama menyumbang +1,00 dan jalur kedua −0,60. Tanpa bias elektronik, kontras minimum yang mungkin pada jalur tunggal positif adalah terbatas oleh nilai MTF ≥ 0; dengan rasio bobot 1:0,6 pada dual-kanal, daya sinyal efektif pada keluaran selisih menjadi 0,40 untuk komponen DC dan 1,60 untuk komponen yang berbalik fasa. Latihan: hitung rasio penguatan AC/DC untuk bobot +1 dan −0,8. Kunci jawaban: 1,80 / 0,20 = 9,00.</p>

<h4>Batas Cakupan</h4>
<p>Teknik dua-kanal rentan terhadap ketidakselarasan registrasi piksel antarkamera.</p>

<h4>Keterkaitan</h4>
<p>Memotivasi pendekatan optoelektronik hibrida di subbab 15.C.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba merancang filter high-pass optik murni pada lampu pijar tak-koheren satu jalur.</p>

</details>

<details>
<summary><h3>C. Pemrosesan Hibrida Optik-Elektronik untuk Ekstraksi Tepi</h3></summary>

<p>Menggabungkan konvolusi optik berkecepatan cahaya dengan deteksi dan ambang batas digital.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membagi beban komputasi antara domain optik analog dan domain digital [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Konvolusi optik paralel O(1) waktu rambat; kuantisasi ADC; koreksi offset dan nonlinieritas di prosesor digital.</p>

<h4>Definisi &amp; notasi</h4>
<p>t_prop = 4f/c waktu latensi optik; B kedalaman bit ADC; SNR_q = 6,02B + 1,76 dB [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur latensi propagasi 4f; bandingkan dengan operasi FFT 2D digital; pilih titik pembagian tugas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem 4f sepanjang 4f = 0,80 m memiliki waktu rambat cahaya t_prop = 0,80 / (3,00×10⁸) = 2,67 ns. Dengan kamera 12-bit, batas SNR kuantisasi teoretis adalah 6,02(12) + 1,76 = 74,00 dB. Latihan: berapa t_prop jika f = 150 mm (panjang 4f = 0,60 m)? Kunci jawaban: 2,00 ns.</p>

<h4>Batas Cakupan</h4>
<p>Kecepatan sistem hibrida pada praktiknya dibatasi oleh laju bingkai SLM dan sensor kamera.</p>

<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju arsitektur SLM real-time Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan waktu penyegaran kamera saat mengklaim laju proses gigahertz hanya dari waktu rambat cahaya.</p>

</details>

<details>
<summary><h3>D. Perhitungan Rasio Kontras dan Efek Selimut Cahaya Latar (Stray Light)</h3></summary>

<p>Menilai dampak pantulan parasit terhadap kualitas citra terfilter inkoheren.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung penurunan modulasi keluaran akibat cahaya liar seragam [S3] Bab 10, [S4].</p>

<h4>Poin bahasan</h4>
<p>M_eff = M_ideal / (1 + I_stray / I_mean); peningkatan rasio kontras melalui pelapis anti-pantul (AR) dan diafragma.</p>

<h4>Definisi &amp; notasi</h4>
<p>M_ideal modulasi tanpa cahaya liar; I_stray intensitas latar parasit; I_mean rerata sinyal [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur I_max, I_min dengan objek gelap referensi; hitung I_stray; substitusi ke rumus modulasi efektif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah citra memiliki modulasi ideal M_ideal = 0,82 dan rata-rata sinyal I_mean = 100 unit. Bila cahaya liar seragam dari pantulan lensa menyumbang I_stray = 18 unit, modulasi turun menjadi M_eff = 0,82 / (1 + 0,18) = 0,695. Latihan: batas maksimum I_stray agar M_eff ≥ 0,75? Kunci jawaban: 9,33 unit.</p>

<h4>Batas Cakupan</h4>
<p>Diasumsikan cahaya liar tersebar merata; pantulan hantu lokal membutuhkan ray tracing.</p>

<h4>Keterkaitan</h4>
<p>Terkait langsung dengan kalibrasi anti-pantul pada meja optik Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengira penurunan kontras hanya berasal dari aberasi lensa tanpa memeriksa pantulan ruang.</p>

</details>

<details>
<summary><h3>E. Pencitraan Kedalaman Fokus Diperpanjang (Wavefront Coding)</h3></summary>

<p>Memakai masker fasa kubik di pupil inkoheren agar PSF kebal terhadap defokus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung faktor deviasi fasa kubik α pada masker wavefront coding [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Φ(u,v) = α(u³ + v³) pada pupil ternormalisasi; stabilitas MTF terhadap parameter defokus W20.</p>

<h4>Definisi &amp; notasi</h4>
<p>α koefisien fasa kubik (rad); W20 koefisien defokus gelombang [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan rentang defokus target; pilih α sehingga MTF tetap di atas ambang nol; siapkan filter restorasi digital.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk lensa yang beroperasi pada batas defokus W20 = 3λ, dipilih masker fasa kubik dengan α = 20 rad (≈3,18λ di tepi pupil). Rasio α/(2π·W20/λ) = 1,06 menjaga fungsi MTF tidak memiliki nol tajam di dalam rentang kerja. Latihan: bila α diperkecil menjadi 10 rad pada W20 = 3λ, berapa rasio stabilitasnya? Kunci jawaban: 0,53.</p>

<h4>Batas Cakupan</h4>
<p>Memerlukan tahap dekonvolusi digital pasca-penangkapan sehingga tidak menghasilkan citra tajam langsung di sensor.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan sinergi elegan antara optika Fourier inkoheren dan dekoder digital.</p>

<h4>Kesalahan umum</h4>
<p>Memakai masker fasa kubik terlalu kecil (α ≈ 1 rad) sehingga titik nol MTF tetap muncul saat defokus.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Modulator Cahaya Spasial (SLM) dan Pemrosesan Real-Time</h2></summary>

<strong>Catatan:</strong> Mengonversi filter statis menjadi masker dapat-diprogram menggunakan teknologi kristal cair LCoS dan cermin mikro DMD [S2] Bab 18, [S3] Bab 8.

<details>
<summary><h3>A. Geometri Piksel, Fill Factor, dan Orde Difraksi Parasitik SLM</h3></summary>

<p>Menganalisis pemborosan energi akibat celah mati antar-piksel pada panel SLM.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi orde nol dan posisi sudut orde replika kisi piksel [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Transmisi kisi 2D berekor fill factor FF = (a/p)²; efisiensi orde nol ~ FF²; sudut replika θ_pix ≈ λ/p.</p>

<h4>Definisi &amp; notasi</h4>
<p>p jarak antar-piksel (pitch); a lebar aktif piksel; FF rasio luas aktif [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil spesifikasi pitch p dan FF dari lembar data SLM; hitung θ_pix = arcsin(λ/p); verifikasi posisi orde parasit di bidang fokus.</p>

<h4>Contoh &amp; latihan</h4>
<p>SLM LCoS memiliki pitch p = 8,0 µm dan fill factor linier a/p = 0,92 (FF = 84,6%). Pada λ = 632,8 nm, orde replika pertama terletak pada sudut θ_pix = arcsin(0,6328/8,0) = 4,54°. Latihan: hitung θ_pix pada λ = 532 nm untuk pitch p = 6,4 µm. Kunci jawaban: 4,77°.</p>

<h4>Batas Cakupan</h4>
<p>Bila jarak f pendek, orde replika berdekatan dengan batas bidang kamera.</p>

<h4>Keterkaitan</h4>
<p>Menentukan ukuran filter efektif pada sistem 4f terprogram.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan celah mati antar-piksel dan mengasumsikan seluruh daya terkumpul pada orde utama.</p>

</details>

<details>
<summary><h3>B. Modulasi Fasa-Murni LCoS dan Kurva Kalibrasi Grayscale</h3></summary>

<p>Memetakan level tegangan digital 8-bit ke pergeseran fasa linier 0 sampai 2π rad.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung sensitivitas fasa per tingkat abu-abu dan galat kuantisasi fasa [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Δφ(G) = 2π·G/255 setelah koreksi LUT; galat fasa kuantisasi rms σ_φ = Δφ_step/√12.</p>

<h4>Definisi &amp; notasi</h4>
<p>G level grayscale 0–255; LUT tabel pencari kalibrasi fasa; σ_φ simpangan baku fasa [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur kurva fasa via interferometri; invertasikan menjadi LUT linier; hitung galat kuantisasi langkah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Panel LCoS 8-bit (256 tingkat) yang dikalibrasi penuh dari 0 hingga 2π rad memiliki langkah fasa Δφ_step = 2π/255 = 0,0246 rad (1,41°). Galat rms kuantisasi adalah σ_φ = Δφ_step/√12 = 0,0071 rad. Latihan: berapa Δφ_step jika panel beroperasi pada rentang 4π rad? Kunci jawaban: 0,0493 rad.</p>

<h4>Batas Cakupan</h4>
<p>Bekerja optimal hanya pada satu panjang gelombang desain dan polarisasi linier tertentu.</p>

<h4>Keterkaitan</h4>
<p>Prasyarat pembuatan filter fasa-saja (POF) 14.C yang akurat.</p>

<h4>Kesalahan umum</h4>
<p>Memakai nilai grayscale mentah tanpa kalibrasi LUT sehingga kurva fasa non-linier dan bocor ke amplitudo.</p>

</details>

<details>
<summary><h3>C. Digital Micromirror Device (DMD) untuk Filter Biner Berkecepatan Tinggi</h3></summary>

<p>Memanfaatkan cermin mikro biner kHz untuk pemrograman topeng amplitudo cepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung laju pembaruan pola dan kondisi sudut difraksi miring (blaze) DMD [S2], [S3].</p>

<h4>Poin bahasan</h4>
<p>Cermin miring ±12°; frekuensi bingkai 10–30 kHz; kehilangan daya akibat modulasi biner murni.</p>

<h4>Definisi &amp; notasi</h4>
<p>θ_tilt sudut miring cermin (±12°); f_frame laju bingkai DMD (Hz) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sesuaikan sudut datang berkas agar memenuhi kondisi pantulan blaze; sinkronkan pemicu kamera dengan f_frame.</p>

<h4>Contoh &amp; latihan</h4>
<p>Panel DMD dengan pitch p = 7,56 µm dan sudut miring cermin ±12° disinari λ = 532 nm. Untuk penguatan efisiensi blaze, beda fasa antar-cermin harus kelipatan 2π: Δφ = (2π/λ)·2p·sin(12°). Diperoleh jumlah gelombang N = 2p·sin(12°)/λ = 5,91. Latihan: pada laju 20 kHz, berapa durasi satu pola? Kunci jawaban: 50 µs.</p>

<h4>Batas Cakupan</h4>
<p>DMD tidak menghasilkan modulasi fasa kontinu langsung tanpa pengodean Lee hologram.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi pilihan SLM LCoS 16.B untuk aplikasi butuh kecepatan tinggi.</p>

<h4>Kesalahan umum</h4>
<p>Menyinari DMD tegak lurus tanpa memeriksa syarat blaze sehingga efisiensi orde utama jatuh drastis.</p>

</details>

<details>
<summary><h3>D. Efek Cross-Talk Antar-Piksel dan Kebocoran Medan Tepian</h3></summary>

<p>Mengevaluasi penyebaran respon fasa di batas loncatan tinggi seperti pada hologram sawtooth.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung penurunan efisiensi difraksi akibat lebar transisi tepi antar-piksel [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>η_eff ≈ η_ideal · (1 − w_edge/Λ)² pada kisi blazed berperiode Λ dengan lebar transisi w_edge.</p>

<h4>Definisi &amp; notasi</h4>
<p>Λ periode kisi (piksel); w_edge lebar transisi tepi (piksel) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur lebar transisi medan listrik tepian; bandingkan dengan periode kisi; terapkan pembatasan frekuensi maksimum.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah kisi fasa sawtooth diprogram dengan periode Λ = 8 piksel pada LCoS yang memiliki lebar kebocoran tepi w_edge = 1,2 piksel. Efisiensi difraksi relatif turun menjadi (1 − 1,2/8)² = 72,2%. Latihan: berapa efisiensi relatif bila Λ diperbesar ke 16 piksel? Kunci jawaban: 85,6%.</p>

<h4>Batas Cakupan</h4>
<p>Efek fringing field menguat ketika beda tegangan antar-piksel tetangga sangat besar.</p>

<h4>Keterkaitan</h4>
<p>Membatasi desain filter gradien fasa tajam di Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Memprogram kisi dengan periode hanya 2–3 piksel pada LCoS tebal lalu mengharapkan efisiensi >90%.</p>

</details>

<details>
<summary><h3>E. Pengodean Amplitudo-Fasa Kompleks pada SLM Fasa-Saja (Arrizón)</h3></summary>

<p>Menyintesis modulasi kompleks penuh dengan memodulasi kedalaman fasa lokal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan amplitudo A ∈ [0, 1] melalui inversi fungsi Bessel J1 pada skema pengodean fasa [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>T(x,y) = exp[i·M(x,y)·sin(φ(x,y) + 2πfx0·x)]; amplitudo orde pertama proporsional J1(M).</p>

<h4>Definisi &amp; notasi</h4>
<p>M kedalaman modulasi fasa (rad); J1 fungsi Bessel orde satu; fx0 pembawa spasial [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung invers J1(A) untuk setiap piksel; tambahkan kemiringan pembawa 2πfx0·x; pisahkan orde +1 di bidang keluaran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Maksimum pertama fungsi Bessel J1(M) terjadi pada M ≈ 1,841 rad dengan nilai puncak J1(1,841) = 0,582. Jadi efisiensi daya maksimum orde pertama yang mungkin pada pengodean ini adalah (0,582)² = 33,9%. Latihan: bila M disetel 1,0 rad (J1 ≈ 0,440), berapa fraksi daya di orde +1? Kunci jawaban: 19,4%.</p>

<h4>Batas Cakupan</h4>
<p>Memakan ruang bandwidth spasial karena keberadaan frekuensi pembawa fx0.</p>

<h4>Keterkaitan</h4>
<p>Menjadi penutup teknologi SLM sebelum analisis aberasi sistem Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap J1(M) terus naik tanpa batas ketika M > 1,84 rad sehingga kontras berbalik.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Efek Aberasi, Apodisasi, dan Batas Resolusi Sistem 4f</h2></summary>

<strong>Catatan:</strong> Menganalisis degradasi fungsi alih akibat cacat gelombang lensa serta teknik optimasi pupil untuk menekan dering pinggir [S1] Bab 6, [S4] Bab 9.

<details>
<summary><h3>A. Aberasi Bola dan Koma sebagai Penyaring Fasa Parasit di Pupil</h3></summary>

<p>Menyatakan aberasi gelombang Seidel sebagai faktor pengali fasa kompleks exp(ikW).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung rasio Strehl dari simpangan baku kesalahan gelombang σ_W (kriteria Maréchal) [S4] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>P_eff(x,y) = P(x,y) exp[i k W(x,y)]; kriteria Maréchal S ≈ 1 − (2π σ_W/λ)² untuk σ_W ≤ λ/14.</p>

<h4>Definisi &amp; notasi</h4>
<p>W(x,y) fungsi aberasi gelombang; σ_W rms kesalahan muka gelombang; S rasio Strehl [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi W dari polinomial Zernike atau Seidel; hitung rms σ_W; verifikasi syarat S ≥ 0,80.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah lensa Fourier memiliki aberasi bola sisa dengan simpangan baku σ_W = λ/18. Menurut pendekatan Maréchal, rasio Strehl adalah S ≈ 1 − (2π/18)² = 0,878. Karena S > 0,80, sistem masih tergolong terbatas-difraksi. Latihan: hitung S apabila σ_W = λ/10. Kunci jawaban: 0,605.</p>

<h4>Batas Cakupan</h4>
<p>Rumus Maréchal akurat hanya pada aberasi lemah (S > 0,7); untuk aberasi berat perlu integral PSF numerik.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi model lensa tipis ideal Bab 7 dengan ketidaksempurnaan nyata.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan nilai puncak-ke-lembah (PV) langsung pada rumus Maréchal alih-alih nilai rms σ_W [S4].</p>

</details>

<details>
<summary><h3>B. Apodisasi Pupil dengan Jendela Gauss dan Hamming</h3></summary>

<p>Menekan cincin difraksi sisi (sidelobe) PSF dengan melemahkan tepi bukaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan lebar lobus utama terhadap peredaman lobus sisi antara apertur rata dan apodisasi [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>P_apod(r) = cos^n(πr/D) atau exp(−r²/w²); trade-off pelebaran lobus utama vs penurunan sidelobe −13 dB ke −30 dB.</p>

<h4>Definisi &amp; notasi</h4>
<p>D diameter pupil; w jari-jari pinggang Gauss; rasio sidelobe (dB) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih fungsi jendela sesuai target kontras sidelobe; hitung ulang resolusi FWHM; kompensasi penurunan daya transmisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bukaan celah segiempat murni menghasilkan lobus sisi pertama sebesar −13,3 dB (4,7% dari puncak). Dengan apodisasi jendela Hann, lobus sisi pertama turun ke −31,5 dB (0,071% dari puncak), tetapi lebar lobus utama melebar 1,62×. Latihan: jika FWHM awal adalah 10 µm, berapa FWHM setelah apodisasi Hann? Kunci jawaban: 16,2 µm.</p>

<h4>Batas Cakupan</h4>
<p>Apodisasi amplitudo selalu menyerap sebagian daya cahaya sehingga menurunkan kecerahan total.</p>

<h4>Keterkaitan</h4>
<p>Berfungsi langsung sebagai penekan efek dering Gibbs di keluaran sistem 4f.</p>

<h4>Kesalahan umum</h4>
<p>Mengira apodisasi dapat mempersempit lobus utama sekaligus menekan lobus sisi secara bersamaan.</p>

</details>

<details>
<summary><h3>C. Batas Resolusi Rayleigh versus Sparrow dalam Pencitraan Koheren</h3></summary>

<p>Menilai jarak pemisahan dua titik objek pada iluminasi koheren sefasa dan beda-fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jarak Rayleigh Δx = 0,61λ/NA dan membandingkan efek fasa relatif [S3] Bab 10, [S4] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Kriteria Rayleigh (penurunan intensitas tengah 26,5% untuk inkoheren); interferensi konstruktif pada dua titik koheren sefasa.</p>

<h4>Definisi &amp; notasi</h4>
<p>NA = n sin θ; Δx jarak resolusi lateral minimum (µm) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan λ dan NA sistem; hitung Δx_R = 0,61λ/NA; periksa beda fasa sumber koheren.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objektif NA = 0,25 pada λ = 532 nm memiliki jarak batas Rayleigh inkoheren Δx_R = 0,61 × 0,532 / 0,25 = 1,30 µm. Untuk dua titik koheren sefasa, puncak tengah saling menguatkan sehingga diperlukan pemisahan lebih besar (≈0,82λ/NA = 1,74 µm). Latihan: hitung Δx_R inkoheren jika NA = 0,40. Kunci jawaban: 0,81 µm.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria Rayleigh mengasumsikan sumber sama terang dan sistem bebas aberasi.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan fungsi sebar titik pada sistem mikroskopi 13.A.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan faktor 0,61λ/NA secara kaku pada dua sumber koheren sefasa yang saling berinterferensi.</p>

</details>

<details>
<summary><h3>D. Fenomena Dering Gibbs akibat Pemotongan Frekuensi Tajam</h3></summary>

<p>Memahami osilasi tepi tajam citra saat memakai filter celah keras (hard stop).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung amplitudo lonjakan tepi Gibbs (≈9%) dan cara peredamannya [S1] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Overshoot ~ 8,95% pada lompatan fungsi tangga akibat pemotongan spektrum sinc; peredaman via filter tepi lunak (raised cosine).</p>

<h4>Definisi &amp; notasi</h4>
<p>f_cut frekuensi potong filter; τ lebar transisi roll-off [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa ketajaman tepi masker filter; ganti tepi biner dengan transisi halus; amati amplitudo overshoot.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada citra tangga dengan intensitas rendah 0,10 dan tinggi 0,90 (tinggi lompatan ΔI = 0,80), filter biner ideal menimbulkan puncak dering Gibbs sekitar 0,90 + 0,0895 × 0,80 = 0,972 dan lembah di tepi bawah sekitar 0,10 − 0,0895 × 0,80 = 0,028. Latihan: hitung overshoot mutlak untuk ΔI = 0,50. Kunci jawaban: 0,045.</p>

<h4>Batas Cakupan</h4>
<p>Menambah nilai f_cut hanya memampatkan lebar dering tetapi tidak menghilangkan persentase lonjakannya.</p>

<h4>Keterkaitan</h4>
<p>Diperbaiki dengan teknik apodisasi subbab 17.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengira lonjakan dering Gibbs dapat ditekan hingga 0% hanya dengan menaikkan resolusi lensa bertepi tajam.</p>

</details>

<details>
<summary><h3>E. Efek Vignetting pada Objek Lebar di Luar Sumbu</h3></summary>

<p>Menghitung kehilangan cahaya sudut tepi objek ketika bukaan lensa terbatas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merancang diameter lensa Fourier minimum agar seluruh spektrum sudut terakomodasi tanpa vignetting [S1] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>D_lens ≥ W_obj + 2·f·tan(θ_max); kompromi ukuran fisik lensa terhadap bidang pandang bebas-vignetting.</p>

<h4>Definisi &amp; notasi</h4>
<p>W_obj lebar objek masukan; θ_max sudut difraksi tertinggi; D_lens diameter bukaan bersih [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan frekuensi maksimum target fmax; hitung θ_max ≈ λ·fmax; jumlahkan lebar berkas dan tepi objek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek berdiameter W_obj = 12,0 mm diproses pada sistem f = 200 mm, λ = 632,8 nm dengan frekuensi tertinggi fmax = 40 siklus/mm. Sudut difraksi maksimum θ_max = 0,0006328 × 40 = 0,0253 rad. Diameter lensa minimum tanpa vignetting adalah D_lens ≥ 12,0 + 2(200)(0,0253) = 22,12 mm. Latihan: hitung D_lens jika f = 300 mm. Kunci jawaban: 27,18 mm.</p>

<h4>Batas Cakupan</h4>
<p>Bila objek diletakkan rapat di depan lensa (d = 0), vignetting berkurang meski muncul kelengkungan fasa kuadratik.</p>

<h4>Keterkaitan</h4>
<p>Menjadi parameter awal pemilihan komponen eksperimen Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Memilih lensa berdiameter sama persis dengan ukuran objek tanpa memberi ruang bagi difraksi miring [S1].</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Desain Eksperimen, Kalibrasi, dan Toleransi Meja Optik</h2></summary>

<strong>Catatan:</strong> Prosedur perakitan praktis, pemilihan lensa kolimator dan Fourier, teknik penjajaran sumbu, serta stabilitas getaran meja optik [S3] Bab 10, [S1] Bab 5.

<details>
<summary><h3>A. Pemilihan Sumber Laser, Panjang Koherensi, dan Spasial Filtering Awal</h3></summary>

<p>Menghasilkan gelombang bidang bersih berdistribusi rata menggunakan lubang jarum (pinhole).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung diameter lubang jarum optimal d_pin = 2λf_obj/D_beam [S3] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Ekspander berkas dengan objektif mikroskop dan pinhole; ukuran pinggang difraksi w0 = λf_obj/(πw_in); jarak Rayleigh zR.</p>

<h4>Definisi &amp; notasi</h4>
<p>f_obj fokus objektif ekspander; D_beam diameter berkas masuk; d_pin diameter pinhole [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih objektif ekspander sesuai rasio perbesaran M = f_coll/f_obj; hitung diameter bintik fokus; pasang pinhole sebesar 1,2–1,5× diameter bintik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Berkas laser He-Ne (λ = 632,8 nm, diameter D_beam = 1,0 mm) difokuskan objektif f_obj = 10,0 mm (NA ≈ 0,05). Ukuran diameter lubang jarum ideal mendekati 2λf_obj/D_beam = 2 × 0,0006328 × 10 / 1,0 = 12,7 µm (dipilih pinhole standar 15 µm). Latihan: hitung diameter jika D_beam = 2,0 mm. Kunci jawaban: 6,3 µm.</p>

<h4>Batas Cakupan</h4>
<p>Pinhole terlalu kecil memangkas daya utama; terlalu besar meloloskan derau frekuensi spasial tinggi.</p>

<h4>Keterkaitan</h4>
<p>Langkah pertama sebelum kolimasi dan pemasangan objek masukan.</p>

<h4>Kesalahan umum</h4>
<p>Memasang pinhole sebelum mengonfirmasi fokus objektif berada di sumbu optik laser.</p>

</details>

<details>
<summary><h3>B. Pemilihan Lensa Fourier: Planokonveks, Akromat, atau Doublet Khusus</h3></summary>

<p>Memilih konfigurasi lensa yang meminimalkan aberasi bola pada fokus kolimasi dan bidang spektrum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan orientasi pemasangan lensa Planokonveks yang benar untuk sinar sejajar [S3] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Permukaan cembung lensa Planokonveks harus menghadap berkas kolimasi sejajar guna membagi sudut bias merata; keunggulan doublet akromat.</p>

<h4>Definisi &amp; notasi</h4>
<p>f/N rasio bukaan lensa (f-number); Δx_spot ukuran bintik fokus akibat aberasi bola [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan nilai f/N sistem; pilih Planokonveks (permukaan cembung ke arah berkas sejajar) untuk f/N ≥ 8 atau doublet akromat untuk f/N < 8.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk lensa berfokus f = 200 mm dan bukaan D = 50 mm (f/4), pemakaian lensa tunggal Planokonveks terpasang terbalik (sisi datar menghadap berkas sejajar) menimbulkan aberasi bola beberapa kali lipat lebih besar dibandingkan orientasi benar (sisi cembung menghadap berkas sejajar), dan masih melampaui batas difraksi. Dengan memilih doublet akromat f/4 atau menaikkan f/N ke f/10 (D = 20 mm), ukuran bintik fokus turun drastis ke diameter Airy 2,44λ(f/N) = 15,4 µm pada f/10. Latihan: hitung diameter Airy untuk f/8 pada λ = 532 nm. Kunci jawaban: 10,4 µm.</p>

<h4>Batas Cakupan</h4>
<p>Doublet akromat sangat baik untuk sumbu dekat tetapi tetap butuh desain lensa Fourier khusus untuk sudut besar.</p>

<h4>Keterkaitan</h4>
<p>Mencegah penurunan Strehl yang dianalisis pada subbab 17.A.</p>

<h4>Kesalahan umum</h4>
<p>Memasang lensa Planokonveks dengan sisi datar menghadap berkas kolimasi sejajar sehingga aberasi bola membengkak [S3].</p>

</details>

<details>
<summary><h3>C. Prosedur Penjajaran Sumbu Optik dan Kolimasi via Shear Plate</h3></summary>

<p>Memastikan jarak tepat f antara objek, lensa, dan masker filter dengan presisi sub-milimeter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mendeteksi error kolimasi dari kemiringan garis interferensi pelat geser (shear plate) [S3] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Frinji sejajar garis referensi = kolimasi sempurna; sudut kemiringan θ_fringe sebanding dengan defokus Δz; radius kelengkungan R = s·d_f/(λ·sin θ).</p>

<h4>Definisi &amp; notasi</h4>
<p>s jarak geser lateral pelat; d_f jarak antar-frinji; θ_fringe sudut terhadap referensi [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sisipkan shear plate di jalur berkas kolimasi; putar lensa hingga garis frinji sejajar sumbu acuan; kunci posisi dudukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat memeriksa berkas kolimasi λ = 632,8 nm dengan pelat geser berjarak s = 10 mm dan jarak frinji d_f = 5,0 mm, terlihat kemiringan kecil sehingga pergeseran relatif menunjukkan R = s·d_f/λ ≈ 79,0 m. Bila kolimasi disetel lebih halus hingga d_f = 2,0 mm dengan kemiringan mendekati 0°, radius kelengkungan R melampaui ratusan meter. Latihan: berapa defokus sisa Δz untuk f = 200 mm jika R = 40 m? Kunci jawaban: f²/R = 1,00 mm.</p>

<h4>Batas Cakupan</h4>
<p>Sangat sensitif terhadap getaran udara dan kemiringan pemegang lensa saat penguncian sekrup.</p>

<h4>Keterkaitan</h4>
<p>Menjamin posisi bidang fokus tempat masker filter diletakkan benar-benar tepat.</p>

<h4>Kesalahan umum</h4>
<p>Menyelaraskan kolimasi hanya mengandalkan pengamatan ukuran bintik di dinding jauh dengan mata telanjang.</p>

</details>

<details>
<summary><h3>D. Toleransi Pergeseran Lateral dan Aksial Masker di Bidang Fourier</h3></summary>

<p>Menghitung batas presisi stage translasi XYZ agar filter bekerja sesuai rancangan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan batas toleransi pergeseran lateral Δx_F dan aksial Δz_F pada filter spasial [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Batas geser aksial ≈ ±2λ(f/N)² (kedalaman fokus DOF); batas geser lateral ≤ 10% lebar lobus orde nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>DOF kedalaman fokus bidang Fourier; Δx_F toleransi lateral (µm) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung diameter bintik fokus 2w0 dan kedalaman fokus 2zR; pilih mikrometer stage dengan resolusi minimal 1/10 dari batas tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem 4f memakai lensa f = 250 mm dan bukaan berkas D = 25 mm (f/10) pada λ = 632,8 nm. Kedalaman fokus bidang Fourier adalah DOF = ±2λ(f/N)² = ±126,6 µm (±0,127 mm). Ukuran bintik Airy d_A = 2,44λ(f/N) = 15,4 µm, sehingga batas geser lateral 10% menuntut presisi ≈ 1,54 µm. Latihan: hitung DOF bila f/N = 8. Kunci jawaban: ±81,0 µm.</p>

<h4>Batas Cakupan</h4>
<p>Filter terpadan VanderLugt memiliki toleransi lateral jauh lebih ketat daripada filter high-pass sederhana.</p>

<h4>Keterkaitan</h4>
<p>Menentukan spesifikasi stage XYZ yang harus dipasang di bidang tengah 4f.</p>

<h4>Kesalahan umum</h4>
<p>Memakai pemegang filter tetap tanpa mikrometer sehingga orde nol gagal tersaring tepat di tengah.</p>

</details>

<details>
<summary><h3>E. Anggaran Stabilitas Mekanik, Termal, dan Getaran Meja Optik</h3></summary>

<p>Menilai pergeseran fasa interferometrik akibat perubahan suhu dan getaran lantai.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pergeseran optik jalur (ΔOPL) akibat pemuaian batang meja optik [S3], [S4].</p>

<h4>Poin bahasan</h4>
<p>ΔOPL = n·α_CTE·L·ΔT; batas getaran δx ≤ λ/20 untuk kestabilan interferometri filter VanderLugt.</p>

<h4>Definisi &amp; notasi</h4>
<p>α_CTE koefisien muai termal (K⁻¹); L panjang jalur; ΔT perubahan suhu ruang (°C) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi material meja (baja tahan karat atau aluminium); hitung ΔOPL untuk ΔT ruang; terapkan isolasi pneumatik bila diperlukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jalur optik sepanjang L = 0,80 m pada pelat aluminium (α_CTE = 23×10⁻⁶ K⁻¹) mengalami perubahan suhu ΔT = 0,50 °C. Pemuaian panjang adalah ΔL = 23×10⁻⁶ × 0,80 × 0,50 = 9,20 µm, setara pergeseran fasa 14,5 panjang gelombang pada λ = 632,8 nm. Latihan: hitung ΔL bila memakai meja baja tahan karat (α_CTE = 11×10⁻⁶ K⁻¹). Kunci jawaban: 4,40 µm.</p>

<h4>Batas Cakupan</h4>
<p>Sistem pengolahan amplitudo inkoheren jauh lebih kebal terhadap muai termal daripada perekaman filter holografik.</p>

<h4>Keterkaitan</h4>
<p>Parameter penutup perancangan laboratorium sebelum produksi skala prototipe.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan aliran udara AC ruang laboratorium yang memicu turbulensi fasa di jalur berkas terbuka.</p>

</details>

<details>
<summary><h3>F. Daftar Periksa Validasi dan Pengukuran Kinerja Akhir Sistem 4f</h3></summary>

<p>Prosedur pengujian kuantitatif guna memastikan sistem siap dipakai riset atau industri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjalankan uji USAF 1951, rasio daya, dan keselarasan spektrum sebagai standar penerimaan [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Uji resolusi target USAF 1951 (f_res = 2^(G + (E−1)/6) pasangan garis/mm); efisiensi throughput total; uji stabilitas 30 menit.</p>

<h4>Definisi &amp; notasi</h4>
<p>G grup USAF; E elemen USAF; f_res frekuensi spasial target (lp/mm) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Citra target USAF 1951 tanpa filter; catat elemen terakhir yang terurai jelas; aktifkan filter dan verifikasi perubahan spektrum.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada uji sistem 4f tanpa filter, target USAF 1951 terurai jelas sampai Grup G = 5, Elemen E = 4. Resolusi spasial terukur adalah f_res = 2^(5 + 3/6) = 2^(5,5) = 45,25 lp/mm (lebar satu garis ≈ 11,05 µm). Latihan: hitung f_res untuk Grup 6, Elemen 2. Kunci jawaban: 71,84 lp/mm.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran kontras subjektif dengan mata perlu dikonfirmasi melalui profil intensitas kamera linier.</p>

<h4>Keterkaitan</h4>
<p>Menjadi penutup keseluruhan siklus teori-ke-eksperimen buku ini.</p>

<h4>Kesalahan umum</h4>
<p>Menyatakan sistem lolos kalibrasi hanya dari tampilan kualitatif tanpa mencatat grup/elemen USAF dan profil daya.</p>

</details>

</details>

<h2>Glosarium Ringkas</h2>

- **Apodisasi:** Pembobotan amplitudo pupil untuk menekan lobus sisi (sidelobe) pola difraksi dengan mengorbankan sedikit lebar lobus utama.
- **Frekuensi Spasial (fx, fy):** Ukuran kerapatan variasi medan optik terhadap posisi transversal, bersatuan siklus/m atau siklus/mm.
- **Fungsi Alih Optik (OTF):** Autokorelasi fungsi pupil ternormalisasi yang memetakan transfer kontras dan fasa pada pencitraan inkoheren.
- **Modulator Cahaya Spasial (SLM):** Perangkat optoelektronik (LCoS atau DMD) untuk memodulasi amplitudo atau fasa cahaya secara terprogram piksel demi piksel.
- **Rasio Strehl:** Perbandingan intensitas puncak PSF sistem nyata beraberasi terhadap intensitas puncak ideal terbatas-difraksi.
- **Sistem 4f:** Rangkaian dua lensa Fourier konfokal berjarak total 4f yang memetakan bidang masukan ke bidang frekuensi lalu kembali ke bidang keluaran terbalik.

<h2>Daftar Pustaka</h2>

1. Goodman, J. W. (2017). *Introduction to Fourier Optics* (4th ed.). Macmillan Learning. ISBN `978-1-319-11916-4`. https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166
2. Saleh, B. E. A., &amp; Teich, M. C. (2019). *Fundamentals of Photonics* (3rd ed., 2-Volume Set). Wiley. ISBN `978-1-119-50687-4`. https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819
3. Hecht, E. (2017). *Optics* (5th ed.). Pearson. ISBN `978-0-13-397722-6`. https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420
4. Born, M., &amp; Wolf, E. (2019). *Principles of Optics* (7th ed., 60th Anniversary Edition). Cambridge University Press. ISBN `978-1-108-47743-7`. https://www.cambridge.org/gb/universitypress/subjects/physics/optics-optoelectronics-and-photonics/principles-optics-60th-anniversary-edition-7th-edition
