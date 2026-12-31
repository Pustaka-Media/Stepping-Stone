<h1>Grid Finit dan Masalah Nilai Eigen untuk Potensial Terbatas</h1>

<h2>Daftar Bab Buku 22</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Metode Hampiran dan Aplikasi Mekanika Kuantum</p>
<p><strong>Batas Cakupan:</strong> Finite difference grid; aproksimasi beda hingga orde 2 dan 4; desain grid dan syarat batas (Dirichlet, periodik, Neumann); konstruksi matriks Hamiltonian sparse tridiagonal; algoritma eigensolver (QR, Lanczos); tolok ukur sumur terbatas, osilator harmonik, dan atom hidrogen radial; potensial double-well dan tunneling splitting; pita energi; visualisasi fungsi gelombang; serta ekstensi grid 2D. TIDAK membahas DFT atau Hartree-Fock secara penuh (rumpun Fisika Komputasi dan Simulasi).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (ed. ke-2). Plenum Press / Springer.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Diskritisasi Ruang, dan Nilai Eigen Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menempatkan metode beda hingga (finite difference) sebagai jembatan antara persamaan Schrödinger analitik dan komputasi matriks.</p>
  <details>
  <summary><h3>A. Mengapa Metode Grid Finit Dibutuhkan dalam Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Melampaui solusi eksak buku teks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan potensial tidak memiliki solusi analitik tertutup dan harus diselesaikan secara numerik pada grid diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh potensial double-well, sumur Gaussian, dan potensial tak simetris; demarkasi terhadap metode DFT/Hartree-Fock banyak elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spasi grid dx (m atau a_0); jumlah titik grid N; matriks Hamiltonian H ukuran N x N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan domain [-L, L] tempat fungsi gelombang meluruh nol; (2) bagi domain menjadi N titik terpisah dx; (3) ubah operator turunan menjadi matriks beda hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang [-5 nm, +5 nm] dibagi dengan N = 1000 titik interior memberi spasi grid dx = 10/1001 = 0,00999 nm (~0,01 nm). Latihan: Berapa ukuran matriks Hamiltonian jika N = 500? Jawaban: 500 x 500 (250.000 elemen, namun hanya 1.498 tak nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Density Functional Theory (DFT) maupun Hartree-Fock banyak elektron (ranah Fisika Komputasi dan Simulasi).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.1 dan Lampiran Numerik. Melanjutkan Buku 21 menuju konvensi satuan Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain [-L, L] terlalu sempit sehingga dinding batas buatan memotong ekor eksponensial fungsi gelombang.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Satuan Atomik dan Skala Tak Berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan konstanta hbar, m, dan e menjadi 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi persamaan Schrödinger ke bentuk tak berdimensi agar terhindar dari galat floating-point underflow.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan atomik (a_0 = 0,0529 nm, E_h = 27,21 eV) vs satuan skala karakteristik hbar^2 / (2 m L_0^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>hbar^2 / (2 m_e) = 0,03810 eV nm^2; faktor energi E_0 = hbar^2 / (2 m L_0^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih panjang skala L_0 sesuai lebar sumur; (2) definisikan x_tilde = x / L_0; (3) nyatakan seluruh energi dalam satuan E_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron pada sumur skala L_0 = 1,0 nm, faktor satuan energi adalah E_0 = 0,0381 eV (38,1 meV). Latihan: Berapa nilai E_0 bila skala L_0 dipersempit ke 0,5 nm? Jawaban: 4 x 0,0381 = 0,1524 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas satuan natural fisika partikel hbar = c = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju deret Taylor beda hingga Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan konstanta hbar = 1,055e-34 langsung dalam matriks float32 sehingga menyebabkan underflow numerik.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Normalisasi Diskrit Fungsi Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Jumlah sum |psi_i|^2 dx = 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan normalisasi vektor eigen keluaran pustaka aljabar linear (sum |v_i|^2 = 1) ke normalisasi fisika.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan normalisasi Euclidean ||v||_2 = 1 vs normalisasi integral int |psi|^2 dx = 1; faktor 1/sqrt(dx).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor eigen v_i; fungsi gelombang diskrit psi_i = v_i / sqrt(dx).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil vektor eigen ternormalisasi Euclidean dari eigensolver; (2) bagi setiap komponen dengan sqrt(dx); (3) uji sum |psi_i|^2 dx = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dx = 0,01 nm dan puncak vektor eigen v_k = 0,10, nilai fungsi gelombang fisis adalah psi_k = 0,10 / 0,10 = 1,00 nm^(-1/2). Latihan: Jika dx = 0,04 nm, berapa faktor pembagi v_i? Jawaban: sqrt(0,04) = 0,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kuadratur Gauss-Legendre non-seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.4. Menuju perbandingan solusi analitik Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot langsung vektor eigen v_i tanpa dibagi sqrt(dx) sehingga tinggi kurva berubah setiap kali grid diperhalus.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Validasi Kode dengan Solusi Eksak</h3></summary>
  <p><strong>Catatan:</strong> Benchmark sumur tak hingga dan osilator harmonik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketepatan kode grid finit terhadap spektrum eksak sebelum menggunakannya pada potensial baru.</p>
  <h4>Poin bahasan</h4>
  <p>Uji konvergensi orde dua O(dx^2) terhadap nilai eigen sumur 1D dan osilator harmonik Buku 21.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif |E_num - E_eksak| / E_eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jalankan solver pada sumur lebar L = 1; (2) bandingkan E_1 terhadap pi^2/L^2; (3) perkecil dx menjadi dx/2 dan pastikan galat turun faktor 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pada dx = 0,05 galat relatif E_1 adalah 0,20%, maka pada dx = 0,025 galat diharapkan turun menjadi sekitar 0,05%. Latihan: Jika galat turun faktor 16 saat dx dibagi 2, berapa orde akurasi skema tersebut? Jawaban: Orde keempat O(dx^4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan solusi 1D sebagai tolok ukur dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2-2.3. Menuju alur komputasi Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai keluaran nilai eigen potensial double-well tanpa melakukan uji konvergensi grid.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Empat Tahap Masalah Nilai Eigen Grid</h3></summary>
  <p><strong>Catatan:</strong> Domain -&gt; Diskritisasi -&gt; Diagonalisasi -&gt; Analisis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur standar dari perumusan fisik hingga visualisasi probabilitas |psi(x)|^2.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan batas domain, penulisan matriks sparse tridiagonal, pemanggilan eigensolver Hermitian (eigh), dan pengecekan simpul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks simetris riil H = T + V; pasangan (E_n, psi_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan batas dan dx; (2) susun matriks kinetik T dan diagonal potensial V; (3) hitung nilai eigen terurut menaik; (4) validasi normalisasi dan jumlah simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks T + V berukuran 200 x 200 simetris riil diselesaikan dalam &lt; 5 ms menggunakan eigensolver tridiagonal khusus dibandingkan solver umum non-simetris. Latihan: Eigensolver jenis mana yang wajib dipakai untuk menjamin nilai eigen riil dan vektor eigen ortogonal? Jawaban: Solver simetris/Hermitian (seperti eigh/dstev).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode berbasis GPU atau paralelisasi MPI skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju peta 18 bab Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai solver matriks umum (eig) yang rentan memberi bagian imajiner kecil akibat pembulatan numerik.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Navigasi empat blok dari beda hingga ke visualisasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan arsitektur pembelajaran 18 bab dan 91 subbab.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi Grid, Matriks Hamiltonian, &amp; Eigensolver (Bab 1-5, 26 subbab); Blok II Tolok Ukur Analitik, Double-Well, &amp; Pita Energi (Bab 6-9, 20 subbab); Blok III Potensial Khusus, Visualisasi, Evolusi Waktu, Radial 3D, &amp; Heterostruktur (Bab 10-14, 25 subbab); Blok IV Ekstensi Grid 2D, Metode Orde Tinggi, Debugging, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pahami skema turunan kedua dan matriks tridiagonal di Blok I; (2) validasi tolok ukur serta terapkan pada double-well di Blok II; (3) perluas ke visualisasi, evolusi waktu, dan heterostruktur di Blok III; (4) kembangkan ke grid 2D, orde tinggi, dan debugging di Blok IV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang ingin menghitung pemisahan energi tunneling pada molekul amonia dapat langsung merujuk Blok II (Bab 8). Latihan: Di blok mana potensial double-well dikaji? Jawaban: Blok II (Bab 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup DFT atau Hartree-Fock penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2; Sakurai dan Napolitano (2020), Bab 1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uji konvergensi spasi grid dx pada Blok I sebelum membandingkan pemisahan tunneling kecil di Blok II.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aproksimasi Beda Hingga Turunan Pertama dan Kedua</h2></summary>
<p><strong>Catatan:</strong> Menurunkan rumus diskrit untuk operator momentum dan energi kinetik.</p>
  <details>
  <summary><h3>A. Ekspansi Taylor Maju, Mundur, dan Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Turunan pertama orde satu vs orde dua</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keunggulan skema beda terpusat (central difference) dalam membatalkan suku galat orde pertama.</p>
  <h4>Poin bahasan</h4>
  <p>f'(x) ~ (f(x+dx) - f(x-dx))/(2 dx) + O(dx^2); perbandingan terhadap beda maju O(dx).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan (truncation error) O(dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekspansikan f(x+dx) dan f(x-dx) sampai orde tiga; (2) kurangkan keduanya; (3) bagi dengan 2 dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) di x = 1,0 rad dan dx = 0,1, turunan eksak cos(1) = 0,54030; beda maju memberi 0,49736 (galat 7,9%), sedangkan beda terpusat memberi 0,53940 (galat hanya 0,17%). Latihan: Jika dx diperkecil ke 0,05, berapa perkiraan galat beda terpusat? Jawaban: Turun faktor 4 menjadi ~0,04%.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan integrasi waktu Runge-Kutta.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Berlanjut ke turunan kedua Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai beda maju satu sisi untuk operator momentum sehingga merusak sifat Hermitian matriks.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Tiga Titik untuk Turunan Kedua</h3></summary>
  <p><strong>Catatan:</strong> psi''(x_i) ~ (psi_(i+1) - 2 psi_i + psi_(i-1)) / dx^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan skema standar tiga titik yang melahirkan matriks kinetik tridiagonal simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatalan seluruh suku turunan ganjil Taylor; galat utama -(dx^2/12) psi^(4)(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stensil [1, -2, 1] / dx^2; galat O(dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jumlahkan ekspansi Taylor f(x+dx) dan f(x-dx); (2) kurangkan 2 f(x); (3) bagi dengan dx^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk psi(x) = x^2 (turunan kedua eksak 2), stensil tiga titik memberi hasil eksak 2,0000 di semua dx karena turunan keempat nol. Latihan: Apa hasil stensil tiga titik untuk psi(x) = x^3 di x = 0? Jawaban: 0 (tepat eksak).</p>
  <h4>Batas Cakupan</h4>
  <p>Skema orde tinggi lima titik diulas di Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.1. Menuju sifat Hermitian Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa angka -2 pada elemen tengah stensil sehingga matriks tidak lagi negatif definit.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Sifat Simetris dan Positif Definit Matriks Kinetik</h3></summary>
  <p><strong>Catatan:</strong> T = (-hbar^2 / (2 m dx^2)) tridiag(1, -2, 1)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa operator energi kinetik diskrit bersifat Hermitian dan selalu memberi energi kinetik positif.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai eigen eksak matriks tridiagonal Toeplitz T; batas spektrum antara 0 dan 2 hbar^2 / (m dx^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien t_0 = hbar^2 / (2 m dx^2); elemen diagonal 2 t_0 dan off-diagonal -t_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk matriks T dengan syarat batas Dirichlet nol di ujung; (2) periksa T^T = T; (3) uji nilai eigen 2 t_0 [1 - cos(k pi / (N+1))] &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dx = 0,1 nm elektron, t_0 = 0,0381 / 0,01 = 3,81 eV sehingga nilai eigen energi kinetik tertinggi yang dapat diwakili grid adalah 4 t_0 = 15,24 eV. Latihan: Berapa energi kinetik minimum pada grid N = 100? Jawaban: Hampir nol (~t_0 pi^2 / 101^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi energi maksimum (cutoff Nyquist) pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju skema lima titik Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan tanda positif pada off-diagonal +t_0 yang menghasilkan osilasi zig-zag palsu pada keadaan dasar.</p>
  </details>
  <details>
  <summary><h3>D. Skema Beda Hingga Lima Titik Orde Keempat O(dx^4)</h3></summary>
  <p><strong>Catatan:</strong> Stensil [-1, 16, -30, 16, -1] / (12 dx^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meningkatkan akurasi energi kinetik secara drastis tanpa harus memperkecil dx secara ekstrem.</p>
  <h4>Poin bahasan</h4>
  <p>Pelebaran bandwidth matriks dari tridiagonal menjadi pentadiagonal; kendala titik dekat batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stensil [-1, 16, -30, 16, -1] / (12 dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kombinasikan titik i +/- 1 dan i +/- 2 untuk menghapus suku dx^2; (2) bentuk matriks pentadiagonal simetris; (3) bandingkan galat terhadap skema 3 titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sin(k x) dengan k dx = 0,5, skema 3 titik memiliki galat 2,07%, sedangkan skema 5 titik menurunkan galat drastis ke 0,068% (30 kali lebih akurat!). Latihan: Berapa banyak diagonal tak nol pada matriks skema 5 titik? Jawaban: 5 diagonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan penanganan khusus pada dua titik terdekat batas.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2. Menuju galat pembulatan Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap memperkecil dx menuju 1e-12 selalu meningkatkan akurasi tanpa memperhatikan round-off error.</p>
  </details>
  <details>
  <summary><h3>E. Trade-Off Galat Pemotongan dan Galat Pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dx tidak boleh terlalu kecil</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan spasi grid optimal dx_opt di antara galat pemotongan O(dx^2) dan galat floating-point O(eps_mach/dx^2).</p>
  <h4>Poin bahasan</h4>
  <p>Presisi ganda IEEE 754 (eps_mach ~ 2,2e-16); kurva galat berbentuk huruf V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eps_mach ~ 2,22e-16; dx_opt ~ eps_mach^(1/4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis galat total E(dx) ~ C_1 dx^2 + C_2 eps_mach / dx^2; (2) minimisasi terhadap dx; (3) dapatkan dx_opt ~ 10^-4 skala karakteristik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk skala panjang 1,0, pada dx = 1e-4 kedua galat sama-sama di kisaran 1e-8; mengecilkan dx ke 1e-9 justru menghancurkan seluruh digit penting. Latihan: Jika digunakan presisi tunggal (eps ~ 1e-7), berapa orde dx_opt? Jawaban: Sekitar 10^-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 sebelum kajian batas domain Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Mengantar desain grid dan syarat batas Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan dx secara membabi buta sambil mengira komputer bekerja dengan bilangan riil presisi tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Desain Grid, Resolusi Panjang Gelombang, dan Syarat Batas</h2></summary>
<p><strong>Catatan:</strong> Memastikan grid cukup halus untuk menangkap osilasi de Broglie dan cukup lebar untuk ekor gelombang.</p>
  <details>
  <summary><h3>A. Kriteria Nyquist untuk Osilasi Fungsi Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Minimal 10-20 titik grid per panjang gelombang de Broglie</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas atas dx agar keadaan eksitasi tinggi tidak mengalami aliasing spasial.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan lambda_dB = 2pi / k_max; evaluasi galat dispersi k_num vs k_eksak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_max = sqrt(2 m (E_max - V_min)) / hbar; syarat k_max dx &lt;= 0,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Taksir energi maksimum E_max yang ingin dicari; (2) hitung panjang gelombang terpendek lambda_min; (3) tetapkan dx &lt;= lambda_min / 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron pada energi 10 eV di sumur memiliki lambda_dB = 0,388 nm sehingga dx harus &lt;= 0,025 nm (minimal 40 titik per nanometer). Latihan: Jika target E_max dinaikkan 4 kali ke 40 eV, berapa pengurangan dx yang diperlukan? Jawaban: Dibagi 2 menjadi &lt;= 0,0125 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas potensial licin dan sumur persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju syarat batas Dirichlet Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari keadaan eksitasi ke-50 pada grid hanya 60 titik sehingga gelombang teraliasing parah.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Batas Dirichlet (psi = 0 di Ujung Domain)</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan dinding tak hingga buatan di -L dan +L</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pemotongan domain untuk keadaan terikat yang meluruh eksponensial.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran ekor psi(L) ~ e^(-kappa L); mengapa titik batas psi_0 = psi_(N+1) = 0 tidak perlu dimasukkan ke matriks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kappa = sqrt(2 m |E|) / hbar; lebar domain 2 L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kappa untuk keadaan terikat paling dangkal; (2) pilih L sedemikian sehingga e^(-kappa L) &lt; 1e-6 (kappa L &gt;= 14); (3) susun matriks hanya pada N titik interior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keadaan terikat paling dangkal memiliki kappa = 2,0 nm^-1 di luar sumur, maka margin ekor minimal 14/2,0 = 7,0 nm di masing-masing sisi sumur. Latihan: Apa tanda bahwa domain L terlalu sempit? Jawaban: Nilai eigen energi bergeser naik saat L diperkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan kontinu hamburan tidak cocok dengan syarat batas Dirichlet sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju syarat batas periodik Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya keadaan dasar n = 0 untuk menentukan lebar L sehingga keadaan eksitasi dangkal tertekan dinding.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Batas Periodik untuk Cincin dan Kisi 1D</h3></summary>
  <p><strong>Catatan:</strong> Penambahan elemen sudut H_(1,N) dan H_(N,1)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan partikel pada cincin tertutup atau satu sel satuan kristal Bloch.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi psi_(N+1) = psi_1 dan psi_0 = psi_N; munculnya sudut kanan atas dan kiri bawah bernilai -t_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks siklik (circulant); panjang keliling L = N dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan seluruh N titik ke matriks; (2) tempatkan -t_0 di elemen pojok (0, N-1) dan (N-1, 0); (3) amati degenerasi gelombang +k dan -k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partikel bebas di cincin keliling L = 1,0 nm memiliki tingkat energi dasar E_0 = 0 (konstan) dan dua tingkat pertama degenerat E_1 = 4 pi^2 (0,0381) = 1,50 eV. Latihan: Mengapa energi dasar cincin periodik tepat nol sedangkan sumur Dirichlet &gt; 0? Jawaban: Karena fungsi gelombang konstan memenuhi syarat periodik.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Bloch penuh dibahas pada cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 4.2. Menuju syarat batas Neumann Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan elemen pojok (0, N-1) dan (N-1, 0) sehingga cincin berubah menjadi sumur tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Batas Neumann dan Pemanfaatan Simetri Paritas</h3></summary>
  <p><strong>Catatan:</strong> Memotong setengah domain untuk menghemat ukuran matriks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat genap (psi'(0) = 0) dan ganjil (psi(0) = 0) untuk potensial simetris V(-x) = V(x).</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan ukuran matriks dari N menjadi N/2 yang mempercepat diagonalisasi hingga 4-8 kali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Genap: psi_(-1) = psi_1 -&gt; baris pertama [1, -1]; Ganjil: psi_0 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa simetri V(-x) = V(x); (2) pecah masalah menjadi sektor genap (Neumann di 0) dan ganjil (Dirichlet di 0); (3) gabungkan seluruh spektrum energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada osilator harmonik 1D dengan 1000 titik penuh, pemisahan simetri cukup menyelesaikan dua matriks 500 x 500 yang jauh lebih cepat dan bebas percampuran paritas palsu. Latihan: Sektor mana yang memuat keadaan dasar setiap potensial simetris 1D? Jawaban: Sektor genap (tanpa simpul).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika potensial tepat simetris terhadap x = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju ketajaman diskontinuitas Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemisahan paritas sah dipakai pada potensial double-well miring (asimetris).</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Diskontinuitas Potensial V(x) di Grid</h3></summary>
  <p><strong>Catatan:</strong> Penempatan tepi sumur persegi di tengah sel vs di titik grid</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurangi galat orde pertama ketika potensial melompat tiba-tiba seperti pada sumur persegi terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Rata-rata nilai potensial di sel transisi vs penempatan tepat di titik x_i +/- dx/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan potensial V_0; titik tengah sel x_(i+1/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Letakkan dinding sumur tepat di antara dua titik grid; (2) periksa simetri jumlah titik di dalam sumur; (3) bandingkan galat terhadap solusi eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memposisikan dinding sumur pada titik grid sering membuat lebar efektif sumur meleset sebesar dx (~1% pada 100 titik), sementara rata-rata V_0/2 di tepi memperhalus galat. Latihan: Berapa perubahan lebar efektif bila jumlah titik di dalam sumur ganjil vs genap? Jawaban: Tetap bergantung pada lokasi batas tepi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3 sebelum kajian konstruksi matriks Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Membuka kajian struktur matriks Hamiltonian Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek setengah langkah dx/2 saat membandingkan energi sumur persegi numerik dengan analitik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konstruksi Matriks Hamiltonian dan Representasi Sparse</h2></summary>
<p><strong>Catatan:</strong> Menyusun T dan V menjadi matriks tridiagonal yang hemat memori dan cepat diselesaikan.</p>
  <details>
  <summary><h3>A. Matriks Energi Potensial V Diagonal</h3></summary>
  <p><strong>Catatan:</strong> V_ij = V(x_i) delta_ij</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan fungsi potensial kontinu ke dalam elemen diagonal utama matriks Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian vektor 1D sepanjang N elemen; sifat lokalitas potensial dalam basis posisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks diagonal V = diag(V(x_1), ..., V(x_N)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi V(x_i) pada seluruh titik interior; (2) tempatkan di diagonal utama; (3) jumlahkan dengan diagonal utama matriks kinetik T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur persegi dalam -50 eV dan luar 0 eV, diagonal H bernilai 2 t_0 - 50 di dalam dan 2 t_0 di luar, sementara off-diagonal tetap -t_0. Latihan: Di mana letak energi potensial bila kita bekerja dalam basis posisi diskrit? Jawaban: Seluruhnya di diagonal utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Potensial non-lokal (seperti suku pertukaran Hartree-Fock) memiliki elemen off-diagonal.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Berlanjut ke efisiensi memori Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi potensial V(x_i) juga ke elemen off-diagonal yang hanya milik operator kinetik.</p>
  </details>
  <details>
  <summary><h3>B. Kompleksitas Memori: Matriks Penuh (Dense) vs Sparse</h3></summary>
  <p><strong>Catatan:</strong> O(N^2) dibanding O(N)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penghematan RAM ekstrem dengan menyimpan hanya diagonal utama dan subdiagonal.</p>
  <h4>Poin bahasan</h4>
  <p>Format penyimpanan CSR/CSC atau array tridiagonal; batas praktis laptop untuk N = 10.000.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dense: 8 N^2 byte (double precision); Tridiagonal: ~24 N byte.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung ukuran memori dense 8 N^2; (2) bandingkan dengan 3 array 1D sepanjang N; (3) pilih format sparse untuk N &gt; 2000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grid N = 10.000 (double 8 byte), matriks penuh memakan 800 MB RAM, sedangkan tiga array tridiagonal hanya 240 KB (3.300 kali lebih hemat!). Latihan: Berapa RAM matriks penuh untuk N = 100.000? Jawaban: 80 GB (tidak muat di RAM laptop standar).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat krusial untuk grid 2D dan 3D (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Menuju algoritma nilai eigen Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat matriks np.zeros((N, N)) untuk N = 50.000 sehingga langsung memicu crash out-of-memory.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Unit Fisika ke Elemen Matriks Diagonal</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi skala t_0 = hbar^2 / (2 m dx^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan faktor 2 yang sangat umum antara hbar^2/m dan hbar^2/(2m).</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan dimensi [t_0] = J atau eV; konsistensi satuan V(x_i) dan t_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t_0 = hbar^2 / (2 m dx^2) (eV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan dx dan hbar^2/(2m) memakai satuan panjang sama (nm atau A); (2) hitung t_0; (3) cek bahwa V(x_i) juga dalam satuan eV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron (hbar^2/(2m) = 0,0381 eV nm^2) pada dx = 0,05 nm, t_0 = 0,0381 / 0,0025 = 15,24 eV sehingga diagonal kinetik bernilai 30,48 eV. Latihan: Jika digunakan partikel proton (1836 x m_e) pada dx sama, berapa nilai t_0? Jawaban: 15,24 / 1836 = 0,0083 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan massa efektif semikonduktor dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju nilai eigen ekstrem Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur V(x) dalam satuan joule dengan t_0 dalam satuan elektronvolt.</p>
  </details>
  <details>
  <summary><h3>D. Uji Sifat Tridiagonal dan Penentuan Nilai Eigen Secara Cepat</h3></summary>
  <p><strong>Catatan:</strong> Teorema Sturm sequence untuk tridiagonal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan struktur tridiagonal untuk menghitung dan mengurutkan jumlah simpul serta nilai eigen.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung berapa nilai eigen berada di bawah suatu energi uji lambda melalui pergantian tanda determinan minor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai polinomial karakteristik p_k(lambda); jumlah pergantian tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan energi uji lambda; (2) jalankan rekurensi skalar p_k = (d_k - lambda) p_(k-1) - e_(k-1)^2 p_(k-2); (3) hitung berapa perubahan tanda untuk mengetahui indeks keadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pada lambda = -2,0 eV terdapat 3 perubahan tanda dan pada lambda = -1,0 eV terdapat 4 perubahan tanda, dipastikan ada tepat 1 nilai eigen di dalam interval (-2, -1) eV. Latihan: Berapa nilai eigen di bawah energi uji bila tidak ada perubahan tanda sama sekali? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi dasar kerja metode bisection untuk matriks tridiagonal.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju stabilitas massa bervariasi Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode determinan penuh det(H - lambda I) stabil secara numerik pada N = 500 (rentan overflow).</p>
  </details>
  <details>
  <summary><h3>E. Hamiltonian untuk Massa Efektif Bergantung Posisi m(x)</h3></summary>
  <p><strong>Catatan:</strong> Bentuk Hermitian BenDaniel-Duke</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga sifat Hermitian matriks ketika partikel melintasi antarmuka dua bahan berbeda massa efektif.</p>
  <h4>Poin bahasan</h4>
  <p>Diskritisasi -(hbar^2/2) d/dx (1/m(x) d psi/dx) menggunakan titik tengah m_(i+1/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_(i+1/2) = (m_i + m_(i+1)) / 2; koefisien t_(i+1/2) = hbar^2 / (2 m_(i+1/2) dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi massa efektif di tengah antar titik grid; (2) setel off-diagonal H_(i, i+1) = -t_(i+1/2); (3) setel diagonal H_(i, i) = t_(i-1/2) + t_(i+1/2) + V_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas GaAs (0,067 m_e) ke AlGaAs (0,092 m_e), nilai rata-rata di batas m_(i+1/2) = 0,0795 m_e menjaga matriks tetap simetris tepat. Latihan: Mengapa menuliskan (1/m_i) T_i langsung keliru? Jawaban: Karena menghasilkan matriks non-simetris yang melanggar kekekalan arus probabilitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada heterostruktur sumur kuantum Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Membuka kajian algoritma eigensolver Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan operator kinetik biasa dengan 1/m(x_i) di kiri sehingga nilai eigennya dapat berubah menjadi bilangan kompleks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Algoritma Eigensolver untuk Matriks Simetris dan Sparse</h2></summary>
<p><strong>Catatan:</strong> Membandingkan solver langsung (QR) dan solver iteratif (Lanczos/Arnoldi) untuk mengekstrak energi terendah.</p>
  <details>
  <summary><h3>A. Eigensolver Tridiagonal Langsung (QR / Divide-and-Conquer)</h3></summary>
  <p><strong>Catatan:</strong> Mencari seluruh N nilai eigen sekaligus</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kecepatan dan akurasi algoritma langsung untuk ukuran matriks sedang (N &lt;= 2000).</p>
  <h4>Poin bahasan</h4>
  <p>Kompleksitas O(N^2) untuk tridiagonal (nilai eigen) dan O(N^3) untuk vektor eigen penuh; akurasi presisi mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas komputasi; jumlah flop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan fungsi eigh_tridiagonal untuk menyimpan hanya dua vektor; (2) minta indeks k terkecil bila hanya butuh keadaan terikat; (3) periksa ortogonalitas V^T V = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk N = 1000, menghitung seluruh 1000 nilai eigen tridiagonal memerlukan &lt; 10 ms, namun membesar 8 kali lebih lambat setiap kali N digandakan bila meminta semua vektor eigen. Latihan: Berapa kira-kira kenaikan waktu saat N naik dari 1000 ke 4000 pada kompleksitas O(N^3)? Jawaban: 64 kali lebih lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kode assembly LAPACK.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Berlanjut ke metode iteratif Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai solver dense umum pada matriks tridiagonal besar sehingga waktu hitung membengkak.</p>
  </details>
  <details>
  <summary><h3>B. Metode Iterasi Daya dan Iterasi Invers (Shift-Invert)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan satu keadaan terikat di sekitar energi tebakan sigma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisolasi satu nilai eigen dan vektor eigen tertentu dengan membalik matriks (H - sigma I).</p>
  <h4>Poin bahasan</h4>
  <p>Konvergensi cepat bila tebakan sigma sangat dekat dengan nilai eigen target E_k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter geser sigma (eV); faktor konvergensi |(E_k - sigma)/(E_j - sigma)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih tebakan energi sigma dekat E_k; (2) selesaikan sistem linear (H - sigma I) w = v; (3) normalisasi v &lt;- w/||w|| lalu ulangi hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sigma berjarak 0,01 eV dari E_1 dan 0,50 eV dari E_2, rasio penyusutan galat tiap iterasi adalah 0,01/0,50 = 0,02 (dua digit baru per langkah!). Latihan: Berapa iterasi kira-kira untuk akurasi 1e-10? Jawaban: 5 hingga 6 iterasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi inti mode shift-invert pada Lanczos.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Menuju algoritma Lanczos Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sigma tepat sama persis dengan nilai eigen hingga membuat matriks singular tak terbalikkan.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Lanczos (Sparse Eigensolver) untuk N Besar</h3></summary>
  <p><strong>Catatan:</strong> Mencari k keadaan terendah pada grid raksasa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan perkalian matriks-vektor sparse H v tanpa pernah membentuk matriks penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Kompleksitas O(k N); sangat efektif untuk grid 1D sangat halus maupun grid 2D/3D (Bab 16).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah keadaan dicari k &lt;&lt; N; ruang Krylov dimensi m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk vektor awal acak v_0; (2) bangun basis Krylov lewat perkalian tridiagonal H v; (3) ekstrak k nilai eigen terkecil dengan mode 'SA' (smallest algebraic).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk grid 2D 100 x 100 (N = 10.000), Lanczos mengekstrak 10 nilai eigen terendah dalam &lt; 0,2 detik, ratusan kali lebih cepat daripada solver dense. Latihan: Mode pencarian apa yang dipilih untuk mencari keadaan dasar paling negatif (misal -13,6 eV)? Jawaban: 'SA' (smallest algebraic), bukan 'SM' jika tanpa shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail ortogonalisasi ulang penuh Lanczos.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju konvergensi dan residu Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai mode 'SM' (smallest magnitude) yang keliru mengembalikan keadaan terikat dangkal mendekati 0 alih-alih keadaan dasar terdalam.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Residu dan Ortogonalitas Vektor Eigen</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ||H psi_n - E_n psi_n||</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi bahwa setiap pasangan nilai-vektor eigen keluaran solver benar-benar memenuhi persamaan Schrödinger diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria residu norm &lt; 1e-10; pengecekan matriks tumpang tindih &lt;psi_m|psi_n&gt; = delta_mn.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Norm residu r_n = ||H v_n - E_n v_n||_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung vektor selisih H v_n - E_n v_n; (2) hitung panjang Euclidean-nya; (3) cek max(|V^T V - I|) untuk memastikan tidak ada degenerasi palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pasangan konvergen baik pada presisi ganda, residu berada di sekitar 1e-12 sampai 1e-14 kali skala spektrum matriks. Latihan: Apa artinya jika residu mencapai 1e-2? Jawaban: Solver gagal konvergen atau toleransi iterasi terlalu longgar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjamin keandalan seluruh hasil Bab 10-16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.3. Menuju alternatif metode shooting Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solver selalu mengembalikan hasil akurat tanpa memeriksa residu pada matriks ill-conditioned.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Grid Finit vs Metode Shooting (Numerov)</h3></summary>
  <p><strong>Catatan:</strong> Kapan memakai matriks vs integrasi ODE</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan metode nilai eigen matriks terhadap integrasi langkah demi langkah Numerov.</p>
  <h4>Poin bahasan</h4>
  <p>Grid finit unggul untuk banyak keadaan sekaligus dan 2D/3D; shooting unggul untuk 1D presisi ultra-tinggi satu energi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat Numerov O(dx^4) vs tridiagonal 3 titik O(dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan grid finit saat butuh seluruh spektrum dan vektor eigen ortogonal otomatis; (2) gunakan shooting saat butuh 12 digit energi untuk 1 keadaan terikat 1D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada potensial double-well kompleks dengan 10 tingkat berdekatan, metode matriks menemukan semua 10 tingkat serentak tanpa risiko melewatkan satu pun akar seperti pada bisection shooting. Latihan: Metode mana paling mudah diperluas ke sumur kuantum 2D? Jawaban: Metode grid finit (matriks sparse).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Blok I sebelum uji tolok ukur analitik Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Membuka tolok ukur analitik Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengintegralkan ODE shooting menembus daerah penghalang tebal sehingga ekor eksponensial meledak merusak solusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tolok Ukur 1: Sumur Potensial Tak Hingga dan Terbatas</h2></summary>
<p><strong>Catatan:</strong> Menguji akurasi kode grid finit terhadap dua sistem standar dengan solusi eksak.</p>
  <details>
  <summary><h3>A. Benchmark Sumur Tak Hingga Lebar L</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan E_n^num vs n^2 pi^2 hbar^2 / (2 m L^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur galat relatif tingkat energi n = 1, 2, 3, ... pada matriks tridiagonal N titik.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus analitik eksak nilai eigen tridiagonal Toeplitz: E_n^num = 2 t_0 [1 - cos(n pi / (N+1))].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N: jumlah titik interior; L = (N + 1) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E_n eksak; (2) hitung E_n numerik dari 2 t_0 [1 - cos(n pi / (N+1))]; (3) evaluasi galat relatif (n pi / (N+1))^2 / 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N = 99 (L/dx = 100), galat relatif E_1 adalah -(pi/100)^2 / 12 = -0,000082 (-0,0082%), sedangkan pada n = 10 naik 100 kali menjadi -0,82%. Latihan: Berapa galat relatif E_1 bila N diperbesar ke 199? Jawaban: -0,0021% (turun faktor 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan penurunan akurasi sistematis pada n tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Berlanjut ke sumur terbatas Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai definisi L = N dx alih-alih L = (N + 1) dx sehingga galat orde pertama O(dx) merusak benchmark.</p>
  </details>
  <details>
  <summary><h3>B. Uji Konvergensi Log-Log untuk Kemiringan Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi empiris kemiringan p = 2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan log(galat) terhadap log(dx) untuk membuktikan skema beda hingga bekerja sesuai teori.</p>
  <h4>Poin bahasan</h4>
  <p>Regresi linier log(e) = log(C) + p log(dx); perbandingan p = 2 (tiga titik) vs p = 4 (lima titik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde konvergensi p = log(e_1 / e_2) / log(dx_1 / dx_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jalankan solver pada dx, dx/2, dx/4; (2) catat galat terhadap nilai eksak; (3) hitung kemiringan log-log.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika e(dx=0,04) = 0,0032 dan e(dx=0,02) = 0,0008, maka p = log(4)/log(2) = 2,00 eksak. Latihan: Berapa rasio e_1/e_2 untuk skema lima titik saat dx dibagi 2? Jawaban: 2^4 = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik baku verifikasi kode komputasi fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju sumur terbatas Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur konvergensi terhadap hasil dx terkecil tanpa memperhatikan ketepatan posisi tepi sumur.</p>
  </details>
  <details>
  <summary><h3>C. Sumur Persegi Terbatas 1D: Jumlah Keadaan Terikat</h3></summary>
  <p><strong>Catatan:</strong> Parameter kekuatan sumur z_0 = (a / hbar) sqrt(2 m V_0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah keadaan terikat hasil grid finit terhadap persamaan transendental eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan jumlah keadaan terikat N_bound = ceil(2 z_0 / pi); keberadaan minimal satu keadaan terikat di 1D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar sumur 2a; kedalaman V_0 &gt; 0; energi terikat -V_0 &lt; E_n &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung z_0; (2) hitung semua nilai eigen matriks dengan E_n &lt; 0; (3) pastikan jumlahnya tepat cocok dengan teori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur z_0 = 4,0 (2 z_0 / pi = 2,55), dipastikan ada tepat 3 keadaan terikat (2 genap, 1 ganjil). Latihan: Berapa keadaan terikat bila z_0 = 1,0? Jawaban: 1 buah (genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan E_n &gt; 0 pada grid finit adalah keadaan kotak diskritisasi kontinu (Bab 6.E).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju penetrasi ekor Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung semua nilai eigen positif yang muncul di bawah batas atas grid sebagai keadaan terikat.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Probabilitas Ekor di Luar Sumur Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Integrasi numerik P_out = sum_(|x_i|&gt;a) |psi_i|^2 dx</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase probabilitas menemukan partikel di daerah terlarang klasik |x| &gt; a.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan drastis P_out mendekati 100% saat energi ikat keadaan mendekati ambang 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekor eksponensial e^(-kappa |x|); P_out.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi psi_i dengan 1/sqrt(dx); (2) jumlahkan |psi_i|^2 dx untuk indeks |x_i| &gt; a; (3) bandingkan dengan hasil eksak analitik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumur dangkal z_0 = 1,0, keadaan dasar tunggal hanya terikat lemah sehingga lebih dari 50% probabilitas berada di luar sumur. Latihan: Apa yang terjadi pada P_out saat V_0 diperbesar menuju tak hingga? Jawaban: Menuju 0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan secara visual ke efek terowongan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju keadaan kuasi-kontinu Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang pasti berhenti tepat di dinding sumur terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan Keadaan Terikat (E &lt; 0) dari Kontinu Kotak (E &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Sensitivitas nilai eigen terhadap lebar domain L</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah suatu nilai eigen merupakan keadaan terikat sejati dengan menggandakan lebar kotak L.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan terikat tidak bergeser saat L diperbesar; keadaan kontinu kotak turun sebagai 1/L^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi batas V(inf) = 0; uji pergeseran delta E saat L -&gt; 2L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung spektrum pada domain L; (2) ulangi pada domain 2L dengan dx tetap; (3) periksa mana nilai eigen yang tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan terikat E_0 = -12,45 eV tetap di -12,45 eV saat L digandakan dari 4 nm ke 8 nm, sedangkan keadaan kontinu +0,80 eV anjlok menjadi +0,20 eV. Latihan: Apa artinya jika suatu keadaan negatif sedikit berubah saat L diperbesar? Jawaban: Domain L masih kurang lebar untuk ekornya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membuka tolok ukur osilator harmonik Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.5-2.6. Menuju Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh nilai eigen matriks diskrit mewakili keadaan fisis terikat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tolok Ukur 2: Osilator Harmonik dan Potensial V(x) = |x|</h2></summary>
<p><strong>Catatan:</strong> Menguji grid finit pada potensial lembut tanpa dinding keras dan potensial berbentuk V.</p>
  <details>
  <summary><h3>A. Validasi Nilai Eigen Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> E_n ~ (n + 0,5) hbar omega dengan galat sangat kecil</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfirmasi bahwa 10 nilai eigen terendah pada grid finit tepat cocok dengan spektrum seragam Buku 21.</p>
  <h4>Poin bahasan</h4>
  <p>Uji keseragaman jarak Delta E = 1,000; pembandingan fungsi gelombang terhadap polinomial Hermite.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V(x) = (1/2) x^2 (satuan tak berdimensi hbar = m = omega = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan domain [-8, 8] dengan N = 400; (2) hitung 10 nilai eigen terendah; (3) hitung |E_n - (n + 0,5)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dx = 0,04, lima nilai eigen pertama terbaca 0,4999; 1,4996; 2,4990; 3,4980; dan 4,4966 (galat di bawah 0,1%). Latihan: Berapa batas domain minimum yang aman untuk keadaan n = 10 (A = 4,58)? Jawaban: Sekitar [-9, 9] atau [-10, 10].</p>
  <h4>Batas Cakupan</h4>
  <p>Mengonfirmasi ketepatan kode sebelum memodifikasi ke double-well.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Berlanjut ke potensial linier Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain [-4, 4] sehingga tingkat n = 10 tertekan dinding batas dan jarak energinya membesar palsu.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Berbentuk-V (Linear) V(x) = F |x|</h3></summary>
  <p><strong>Catatan:</strong> Pencocokan dengan nol fungsi Airy</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan potensial jatuh bebas memantul (quantum bouncer) dan simetris linier di grid finit.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai eigen genap terkait nol turunan Airy Ai'(a'_k) = 0; nilai eigen ganjil terkait nol Airy Ai(a_k) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala panjang l_0 = (hbar^2 / (2 m F))^(1/3); skala energi E_0 = F l_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan V(x) = |x|; (2) ekstrak 4 nilai eigen terendah; (3) cocokkan dengan nilai eksak 1,0188; 2,3381; 3,2482; 4,0879.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan dasar E_0 = 1,0188 E_0 berada di atas minimum V = 0; perhatikan pertumbuhan jarak tingkat energi menyempit lambat sebagai n^(2/3). Latihan: Bagaimana perilaku jarak tingkat energi untuk sumur tak hingga vs osilator vs linear |x|? Jawaban: Sumur tak hingga membesar (n), osilator tetap, linear |x| menyempit (n^-1/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Relevan untuk eksperimen neutron memantul di atas cermin gravitasi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.2. Menuju potensial pangkat umum Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa turunan V(x) diskontinu di x = 0 sehingga menurunkan akurasi sedikit jika grid terlalu kasar.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Pangkat Umum V(x) = c |x|^alpha</h3></summary>
  <p><strong>Catatan:</strong> Transisi dari linier ke kotak tak hingga</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelajahi bagaimana perubahan eksponen alpha membentuk spektrum energi dari alpha = 1 hingga alpha = 20.</p>
  <h4>Poin bahasan</h4>
  <p>Skala WKB energi E_n proporsional (n + 1/2)^(2 alpha / (alpha + 2)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksponen alpha &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah nilai alpha dalam array diagonal V; (2) jalankan eigensolver; (3) amati tingkat energi mendekati spektrum sumur tak hingga saat alpha &gt;&gt; 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 4 (kuartik murni), E_n naik sebagai n^(4/3); pada alpha = 20, kurva potensial sudah menyerupai dinding kotak tegak. Latihan: Berapa nilai pangkat 2 alpha / (alpha + 2) saat alpha -&gt; tak hingga? Jawaban: 2 (cocok dengan sumur tak hingga E_n ~ n^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Memanfaatkan satu baris kode grid untuk seluruh keluarga potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.2. Menuju verifikasi virial Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari solusi analitik eksak untuk alpha = 4 yang memang tidak tersedia dalam fungsi elementer.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Numerik Teorema Virial 2&lt;T&gt; = &lt;x dV/dx&gt;</h3></summary>
  <p><strong>Catatan:</strong> Uji kualitas vektor eigen keluaran</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan teorema virial sebagai pemeriksaan konsistensi internal bagi setiap eigenstate numerik.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi ekspektasi diskrit &lt;T&gt; = psi^T T psi dan &lt;x V'(x)&gt;.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio virial R_v = 2 &lt;T&gt; / &lt;x dV/dx&gt; (idealnya 1,0000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;T&gt; dari perkalian matriks; (2) hitung &lt;x dV/dx&gt; pada titik grid; (3) periksa rasio mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk potensial kuartik x^4, rasio &lt;T&gt;/&lt;V&gt; wajib tepat 2,000 (karena 2&lt;T&gt; = 4&lt;V&gt;); bila terukur 2,001, vektor eigen sudah terkonvergensi sangat baik. Latihan: Berapa rasio &lt;T&gt;/&lt;V&gt; untuk potensial linier |x|? Jawaban: 1/2 (0,500).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kualitas wajib untuk potensial sembarang.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menuju potensial Morse Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio virial tetap 1,0 pada keadaan terikat bila domain terlalu sempit memotong fungsi gelombang.</p>
  </details>
  <details>
  <summary><h3>E. Sumur Asimetris Morse di Grid Finit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seluruh keadaan terikat molekul hingga batas disosiasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan getaran molekul diatomik nyata dengan batas disosiasi berhingga di x -&gt; +inf.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk V(x) = D_e (1 - e^(-a x))^2; energi terikat E_n &lt; D_e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman disosiasi D_e (eV); lebar a (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan batas kiri dinding repulsif dan batas kanan lebar; (2) susun diagonal Morse; (3) pisahkan semua nilai eigen di bawah D_e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan D_e = 10 hbar omega_0 (x_e = 0,025), sumur Morse memiliki tepat 20 tingkat vibrasi terikat sebelum menyentuh kontinum disosiasi. Latihan: Bandingkan jarak tingkat atas terhadap tingkat dasar pada sumur Morse. Jawaban: Jarak menyempit linear menuju nol di dekat D_e.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum studi kasus utama potensial double-well Bab 8-9.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Membuka kajian potensial double-well Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain kanan simetris dengan kiri sehingga mengabaikan ekor panjang molekul di sisi r besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Potensial Double-Well Simetris dan Pemisahan Tunneling</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pemisahan energi ganda (tunneling splitting) antara keadaan dasar genap dan ganjil.</p>
  <details>
  <summary><h3>A. Bentuk Potensial Double-Well V(x) = a (x^2 - b^2)^2</h3></summary>
  <p><strong>Catatan:</strong> Dua sumur lokal dipisahkan penghalang tinggi V_b = a b^4</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan kedalaman sumur, posisi minimum +/- b, dan tinggi penghalang tengah pada potensial double-well.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi lokal harmonik di tiap sumur omega_0 = 2 b sqrt(2 a / m); transisi dari sumur terpisah ke terkopel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi minimum +/- b; tinggi penghalang V_b = a b^4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi V(0) = a b^4 sebagai tinggi penghalang; (2) hitung turunan kedua V''(+/- b) = 8 a b^2; (3) bandingkan hbar omega_0 terhadap V_b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a = 0,5 dan b = 2,0, kedua minimum berada di x = +/- 2,0 dan penghalang tengah setinggi V_b = 8,0 (sangat tinggi untuk keadaan dasar). Latihan: Di mana letak kedua minimum bila V(x) = (x^2 - 9)^2? Jawaban: x = -3 dan x = +3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar model fisika inversi molekul amonia (NH_3) dan qubit flux.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.3. Berlanjut ke pasangan simetris/antisimetris Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua keadaan terendah pada double-well tinggi sepenuhnya terlokalisasi masing-masing di satu sumur saja.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Dasar Genap |+&gt; dan Eksitasi Pertama Ganjil |-&gt;</h3></summary>
  <p><strong>Catatan:</strong> Superposisi simetris dan antisimetris dua sumur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa eigenstate energi sejati selalu menyebar simetris atau antisimetris di kedua sumur.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan paritas memaksa |psi_+&gt; genap (0 simpul) dan |psi_-&gt; ganjil (1 simpul di x = 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan terlokalisasi |L&gt; = (|+&gt; + |-&gt;)/sqrt(2) dan |R&gt; = (|+&gt; - |-&gt;)/sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung dua nilai eigen terendah E_+ dan E_-; (2) amati E_+ &lt; E_- selalu; (3) bentuk kombinasi |L&gt; dan |R&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penghalang tinggi, |E_+ - E_-| sangat kecil (misalnya 0,002 eV), namun psi_+(0) &gt; 0 sedangkan psi_-(0) = 0 tepat di tengah. Latihan: Keadaan mana yang selalu memiliki energi lebih rendah? Jawaban: Keadaan simetris genap |+&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterkaitan langsung dengan osilasi tunneling Bab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.3. Menuju pemisahan energi Delta E Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan prinsip superposisi lalu menganggap partikel stasioner berada diam hanya di sumur kiri.</p>
  </details>
  <details>
  <summary><h3>C. Tunneling Splitting Delta E = E_- - E_+</h3></summary>
  <p><strong>Catatan:</strong> Peluruhan eksponensial terhadap tinggi dan lebar penghalang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pemisahan energi tunneling dari nilai eigen numerik dan membandingkannya dengan rumus WKB.</p>
  <h4>Poin bahasan</h4>
  <p>Skala eksponensial Delta E ~ (hbar omega_0 / pi) exp(-S_0 / hbar); sensitivitas luar biasa terhadap lebar penghalang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi tunneling S_0 = int_{-x_1}^{x_1} sqrt(2m(V(x) - E)) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E_+ dan E_- dengan presisi ganda pada grid halus; (2) kurangkan Delta E = E_- - E_+; (3) periksa log(Delta E) turun linier saat V_b naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada molekul amonia NH_3, frekuensi inversi tunneling adalah f = 23,8 GHz, setara pemisahan energi Delta E = h f = 98,4 ueV. Latihan: Berapa pemisahan energi jika frekuensi tunneling 10 GHz? Jawaban: 41,4 ueV.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting untuk memakai spasi grid halus agar galat numerik tidak menutupi Delta E yang sangat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.3. Menuju osilasi waktu Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan grid kasar sehingga galat numerik 0,01 lebih besar daripada Delta E tunneling 0,0001.</p>
  </details>
  <details>
  <summary><h3>D. Osilasi Tunneling Antar Sumur terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Periode bolak-balik T = 2 pi hbar / Delta E</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan perpindahan bolak-balik partikel dari sumur kiri |L&gt; ke sumur kanan |R&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Evolusi |psi(t)&gt; = cos(omega_t t)|L&gt; - i sin(omega_t t)|R&gt; dengan omega_t = Delta E / (2 hbar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peluang berada di kanan P_R(t) = sin^2(Delta E t / (2 hbar)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai dari |L&gt; pada t = 0; (2) kalikan |+&gt; dan |-&gt; dengan fase waktu masing-masing; (3) hitung waktu pindah penuh t_flip = pi hbar / Delta E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada molekul NH_3 (Delta E = 98,4 ueV), atom nitrogen berpindah menembus bidang hidrogen dari sisi kiri ke kanan setiap t_flip = 21,0 ps (setengah periode dari 42,0 ps). Latihan: Pada t berapa partikel terbagi tepat 50:50 di kedua sumur? Jawaban: t = t_flip / 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar kerja jam atom maser amonia.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.3. Menuju double-well asimetris Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dalam sin^2(Delta E t / (2 hbar)) sehingga salah faktor 2 pada periode perpindahan.</p>
  </details>
  <details>
  <summary><h3>E. Double-Well Asimetris dan Lokalisasi Keadaan</h3></summary>
  <p><strong>Catatan:</strong> Penambahan suku miring +c x merusak simetri paritas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana sedikit kemiringan potensial menghancurkan superposisi simetris dan melokalisasi partikel.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan kemiringan delta V terhadap Delta E tunneling; avoided crossing energi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asimetri energi epsilon = V(-b) - V(+b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tambahkan c x ke potensial double-well; (2) diagonalisasi matriks 2x2 efektif [[epsilon/2, -Delta/2], [-Delta/2, -epsilon/2]]; (3) amati lokalisasi saat |epsilon| &gt;&gt; Delta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Delta = 0,001 eV dan kemiringan kecil epsilon = 0,010 eV (10 kali Delta), keadaan dasar langsung terlokalisasi &gt; 99% di sumur yang lebih rendah. Latihan: Berapa jarak energi minimum antar dua tingkat saat disapu melintasi epsilon = 0? Jawaban: Tepat Delta (avoided crossing).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep dasar qubit superkonduktor dan transisi fase kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.1. Menutup Bab 8 menuju visualisasi dan ekstensi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua kurva energi pada double-well asimetris akan saling bersilangan di epsilon = 0 (padahal saling tolak!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Potensial Sumur Ganda Beruntun dan Pengantar Pita Energi</h2></summary>
<p><strong>Catatan:</strong> Memperluas double-well menjadi N sumur terkopel untuk melihat lahirnya pita energi.</p>
  <details>
  <summary><h3>A. Tiga Sumur Terkopel (Triple-Well) dan Pemisahan Tiga Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Superposisi linier tiga keadaan lokal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pemecahan tingkat energi dasar menjadi triplet ketika tiga sumur identik didekatkan.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur nilai eigen E_0 - sqrt(2) t, E_0, dan E_0 + sqrt(2) t dari model ikatan kuat 3x3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi hopping t (eV) antar sumur tetangga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun matriks 3x3 tridiagonal dengan diagonal E_0 dan off-diagonal -t; (2) diagonalisasi; (3) cocokkan dengan hasil grid finit penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan t = 0,10 eV, ketiga tingkat terpisah di E_0 - 0,141 eV, E_0, dan E_0 + 0,141 eV (lebar total 0,283 eV). Latihan: Berapa lebar pita maksimum saat jumlah sumur N -&gt; tak hingga? Jawaban: 4 t (dari E_0 - 2t hingga E_0 + 2t).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjembatani fisika molekul menuju padatan.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.3. Menuju Kronig-Penney diskrit Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lebar pita terus membesar tanpa batas ketika jumlah sumur ditambah.</p>
  </details>
  <details>
  <summary><h3>B. Rantai N Sumur Terbatas dan Terbentuknya Pita (Band)</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan N tingkat menjadi pita pertama dan kedua</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan secara numerik bagaimana N sumur menghasilkan kelompok pita terpisah celah energi (band gap).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan N = 2, 4, 8, dan 20 sumur; kerapatan keadaan memuncak di tepi pita.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah pita E_g (eV); lebar pita W (eV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Buat array potensial periodik N sumur di grid finit; (2) diagonalisasi; (3) plot spektrum energi terhadap indeks keadaan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8 sumur identik, tingkat energi n = 0..7 berkumpul rapat dalam pita pertama selebar ~0,5 eV, diikuti celah terlarang ~2,0 eV sebelum pita kedua n = 8..15 muncul. Latihan: Mengapa pita energi lebih tinggi selalu lebih lebar daripada pita bawah? Jawaban: Karena penghalang efektif menipis sehingga tunneling hopping lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar pita valensi dan konduksi semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.3.2. Menuju potensial Kronig-Penney Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi margin luar cukup lebar sehingga dua keadaan permukaan tepi mengacaukan pita.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Permukaan (Tamm/Shockley) pada Potensial Cacat</h3></summary>
  <p><strong>Catatan:</strong> Munculnya tingkat terlokalisasi di dalam celah pita</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah kedalaman satu sumur di tengah rantai untuk melihat lahirnya tingkat energi cacat (impurity state).</p>
  <h4>Poin bahasan</h4>
  <p>Lokalisasi eksponensial fungsi gelombang di sekitar cacat; relevansi doping semikonduktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi cacat E_imp di dalam celah pita terlarang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Perdalam satu sumur tengah sebesar delta V; (2) jalankan solver grid finit; (3) identifikasi satu nilai eigen yang terpisah keluar dari pita menuju celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah kedalaman satu sumur tengah sebesar 20% menciptakan tingkat donor terlokalisasi yang 85% probabilitasnya terkurung di sumur cacat tersebut. Latihan: Di mana letak energi keadaan pengotor donor terhadap pita konduksi? Jawaban: Sedikit di bawah tepi bawah pita konduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fisika semikonduktor rinci berada di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.3. Menuju pengenalan visualisasi Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua nilai eigen di dalam celah pita selalu merupakan galat numerik.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Sumur Kuantum Semikonduktor (GaAs/AlGaAs)</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi desain energi foton LED dan laser dioda</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi emisi foton akibat lebar sumur kuantum nanometer.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi E_gap + E_1(elektron) + E_1(lubang); tuning warna cahaya lewat ketebalan lapisan L.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar sumur L (nm); massa efektif elektron m_e* dan lubang m_h*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun potensial pita konduksi dan valensi terpisah; (2) hitung E_1e dan E_1h dengan grid finit massa bervariasi Bab 4.E; (3) evaluasi E_foton = E_g + E_1e + E_1h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumur GaAs lebar 10 nm (E_g = 1,42 eV) menghasilkan E_1e ~ 35 meV dan E_1h ~ 9 meV sehingga energi emisi foton bergeser naik ke 1,464 eV (lambda = 847 nm). Latihan: Jika sumur dipersempit ke 5 nm, apakah panjang gelombang emisi bergeser ke biru atau merah? Jawaban: Ke biru (energi naik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi optika eksiton banyak benda.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju penutup Blok II Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai massa elektron bebas m_e alih-alih massa efektif m* sehingga energi kurungan meleset lebih dari 10 kali.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Strategi Potensial 1D Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Kapan cukup 1D dan kapan perlu naik ke 2D</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pencapaian Blok I-II sebelum memperdalam visualisasi, paket gelombang, dan ekstensi 2D pada Blok III-IV.</p>
  <h4>Poin bahasan</h4>
  <p>Kekuatan matriks sparse 1D untuk double-well, pita energi, dan cacat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi matriks 1D N vs 2D N^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi simetri masalah; (2) selesaikan 1D bila variabel terpisah; (3) naikkan ke grid 2D (Bab 16) bila potensial tak terpisahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Potensial double-well miring 1D selesai dalam 2 ms pada N = 500, sedangkan potensial titik kuantum tak terpisahkan 2D memerlukan N = 2500 (50 x 50). Latihan: Berapa ukuran matriks jika grid 100 x 100 dipakai di 2D? Jawaban: 10.000 x 10.000 (10^8 elemen penuh, wajib sparse).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Blok II menuju Blok III.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2. Membuka potensial khusus dan visualisasi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun matriks dense untuk sistem 2D yang menghabiskan memori ratusan megabyte.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Potensial Khusus: Delta Dirac, Penghalang, dan Tangga</h2></summary>
<p><strong>Catatan:</strong> Memodelkan potensial singular dan tak seragam dalam format matriks diskrit.</p>
  <details>
  <summary><h3>A. Aproksimasi Fungsi Delta Dirac di Grid Finit</h3></summary>
  <p><strong>Catatan:</strong> V(x_0) = -g / dx pada satu titik grid</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi potensial sumur delta V(x) = -g delta(x) ke elemen matriks diagonal diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat integral V(x) dx = -g; perbandingan energi ikat tunggal numerik terhadap E_0 = -m g^2 / (2 hbar^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan delta g (eV nm); lebar efektif dx (nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih titik grid tepat di pusat x_0; (2) isi elemen diagonal V(x_0) = -g / dx; (3) periksa konvergensi E_0 saat dx diperkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur delta g = 0,20 eV nm (hbar^2/(2m) = 0,0381 eV nm^2), energi ikat eksak adalah E_0 = -(0,20)^2 / (4 x 0,0381) = -0,262 eV. Latihan: Berapa nilai elemen diagonal V(x_0) jika dx = 0,02 nm? Jawaban: -0,20 / 0,02 = -10,0 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regularisasi delta 2D atau 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.5. Berlanjut ke potensial ganda delta Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan -g langsung ke diagonal tanpa membaginya dengan dx sehingga melanggar dimensi energi.</p>
  </details>
  <details>
  <summary><h3>B. Dua Sumur Delta Dirac (Model Molekul H_2^+ 1D)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan ikatan (bonding) dan anti-ikatan (antibonding)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kurva energi total terhadap jarak pemisahan inti R sebagai model ikatan kovalen.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan simetris (ikatan) selalu lebih rendah dari antisimetris (tolak-menolak); penambahan tolakan inti-inti 1/R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar inti R (nm); energi elektronik E_+(R) dan E_-(R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Letakkan dua paku delta di x = +/- R/2; (2) diagonalisasi pada berbagai R; (3) amati pemisahan E_- - E_+ meluruh eksponensial saat R membesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat R = 2,0 nm jauh lebih besar daripada 1/kappa = 0,38 nm, pemisahan energi mengecil mendekati nol dan kedua keadaan mengumpul di energi atom tunggal. Latihan: Keadaan mana yang menghasilkan gaya tarik kovalen antar dua inti? Jawaban: Keadaan simetris genap (bonding).</p>
  <h4>Batas Cakupan</h4>
  <p>Model H_2^+ 3D penuh berada di fisika molekul.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.5. Menuju penghalang tunneling Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan jarak minimum 1/R antar inti sehingga energi tampak terus turun hingga R = 0.</p>
  </details>
  <details>
  <summary><h3>C. Penghalang Persegi di Dalam Sumur Besar (Resonansi Kuasi-Terikat)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi keadaan terlokalisasi di balik dinding</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan grid finit untuk melihat terperangkapnya gelombang di dalam penghalang tipis ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan amplitudo di dalam dan di luar penghalang pada berbagai energi kotak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi penghalang V_b; lebar penghalang w.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun dua dinding penghalang tipis di dalam kotak lebar; (2) hitung seluruh spektrum nilai eigen; (3) cari keadaan yang probabilitasnya &gt; 80% di antara kedua penghalang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi tepat cocok dengan tingkat kuasi-terikat E_R, amplitudo gelombang di ruang tengah melonjak puluhan kali dibandingkan di ruang luar. Latihan: Apa tanda visual resonansi pada plot |psi_n(x)|^2? Jawaban: Puncak tinggi terkonsentrasi di antara dua penghalang.</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan formal dengan resonansi hamburan Breit-Wigner dibahas pada Buku 20 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju sumur miring Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya nilai eigen tanpa mengecek fraksi probabilitas di dalam daerah target.</p>
  </details>
  <details>
  <summary><h3>D. Sumur Kuantum dalam Medan Listrik (Efek Stark Terbatas)</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran energi dan polarisasi muatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan potensial linier +e E x pada sumur terbatas untuk melihat pergeseran energi Stark kuadratik.</p>
  <h4>Poin bahasan</h4>
  <p>Menggeser pusat muatan &lt;x&gt; terhadap arah medan; pergeseran energi Delta E = -(1/2) alpha E^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat medan listrik E (V/m); polarisabilitas listrik alpha.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tambahkan e E x_i ke diagonal V; (2) hitung E_0(E) untuk beberapa nilai E; (3) cocokkan kurva parabola untuk mengekstrak polarisabilitas alpha.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan E = 10^7 V/m menurunkan energi dasar sumur sebesar 2,5 meV, maka polarisabilitasnya sekitar 2 x 2,5e-3 / 10^14 = 5,0e-17 eV m^2/V^2. Latihan: Ke arah mana &lt;x&gt; elektron (muatan -e) bergeser saat medan listrik mengarah ke +x? Jawaban: Ke arah -x.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ionisasi terowongan di medan listrik sangat kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.1. Menuju sumur Gaussian Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran Stark pada keadaan dasar sumur simetris bersifat linier terhadap E.</p>
  </details>
  <details>
  <summary><h3>E. Sumur Gaussian dan Potensial Pöschl-Teller</h3></summary>
  <p><strong>Catatan:</strong> V(x) = -V_0 e^(-x^2 / a^2) dan -V_0 sech^2(x/a)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi metode grid pada potensial halus bebas diskontinuitas yang umum pada perangkap optik.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan sumur Gaussian (numerik murni) terhadap Pöschl-Teller (eksak analitik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman V_0; lebar potensial a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun diagonal V(x) = -V_0 sech^2(x/a); (2) jalankan solver grid finit; (3) cocokkan dengan energi eksak E_n = -(hbar^2/(2ma^2))(s - n)^2 dengan s(s+1) = 2 m V_0 a^2/hbar^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk s = 2 (2 m V_0 a^2/hbar^2 = 6), terdapat tepat 2 keadaan terikat dengan energi -4 dan -1 dalam satuan hbar^2/(2ma^2). Latihan: Nilai s berapa yang membuat potensial Pöschl-Teller tidak memantulkan gelombang (reflectionless)? Jawaban: Setiap bilangan bulat s = 1, 2, 3, ...</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum kajian visualisasi fungsi gelombang Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Membuka kajian visualisasi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar domain sama sempit untuk sumur dangkal yang berekor panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Visualisasi Fungsi Gelombang dan Kerapatan Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Menyajikan teknik plot ilmiah yang jelas untuk mengomunikasikan struktur keadaan kuantum.</p>
  <details>
  <summary><h3>A. Overlay Fungsi Gelombang psi_n(x) di Atas Kurva Potensial V(x)</h3></summary>
  <p><strong>Catatan:</strong> Skala offset E_n + C psi_n(x)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar spektrum energi dan bentuk fungsi gelombang sekaligus dalam satu grafik terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan konstanta skala C agar fungsi gelombang tidak tumpang tindih; garis dasar horizontal tepat di E_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Offset energi E_n (eV); faktor skala visual C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot kurva V(x) dalam satuan energi; (2) gambar garis putus-putus horizontal pada tiap E_n; (3) plot E_n + C psi_n(x) atau E_n + C |psi_n(x)|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila jarak antar tingkat energi 0,5 eV dan puncak |psi_n| = 1,0, memilih C = 0,20 menjaga setiap kurva tampak rapi tanpa saling bertabrakan. Latihan: Mengapa kurva |psi_n|^2 selalu berada di atas garis dasar E_n? Jawaban: Karena kerapatan probabilitas bernilai non-negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan pustaka grafik Python/Matplotlib rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Berlanjut ke warna fase Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur sumbu vertikal eV dengan nilai mentah psi_n tanpa memberi keterangan skala visual C.</p>
  </details>
  <details>
  <summary><h3>B. Visualisasi Fase Kompleks dengan Warna (Domain Coloring)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar amplitudo sebagai tinggi dan fase sebagai hue warna</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan fungsi gelombang kompleks (seperti gelombang berjalan atau keadaan arus) secara intuitif.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan arg(psi) dari -pi..pi ke roda warna HSV; identifikasi arah arus dari gradien warna.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi(x) = |psi(x)| e^(i phi(x)); sudut fase phi = atan2(Im psi, Re psi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung amplitudo |psi(x)| dan sudut fase phi(x); (2) petakan phi ke warna HSV; (3) warnai area di bawah kurva |psi(x)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang bidang e^(i k x) menampilkan pergeseran warna pelangi berulang setiap satu panjang gelombang penuh lambda = 2pi / k. Latihan: Bagaimana tampilan warna pada eigenstate terikat riil 1D? Jawaban: Hanya dua warna berlawanan (fase 0 untuk positif, pi untuk negatif).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk animasi paket gelombang Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6. Menuju kerapatan arus Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fase kompleks dan hanya memplot bagian riil Re(psi) yang tampak kehilangan puncak di simpul.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung dan Memplot Kerapatan Arus Probabilitas J(x)</h3></summary>
  <p><strong>Catatan:</strong> J = (hbar / m) Im(psi* dpsi/dx)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi secara numerik bahwa keadaan terikat 1D memiliki arus nol sedangkan gelombang berjalan memiliki arus konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi beda terpusat dpsi/dx pada grid; pemeriksaan kekekalan dJ/dx = 0 untuk keadaan stasioner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J(x) (s^-1 dalam 1D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung turunan dpsi/dx memakai beda terpusat; (2) kalikan dengan psi* dan ambil bagian imajinernya; (3) kalikan dengan hbar / m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang bidang ternormalisasi A e^(i k x) dengan A = 1,0 m^(-1/2) dan k = 1,0e9 m^-1 (elektron), J = 1,158e5 s^-1 konstan di seluruh ruang. Latihan: Berapa nilai J(x) untuk setiap keadaan terikat non-degenerat 1D? Jawaban: Tepat 0 di seluruh x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada 2D, arus dapat membentuk pusaran (vortex) di sekitar simpul.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.4. Menuju perbandingan ruang momentum Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai beda maju satu sisi yang menimbulkan osilasi palsu pada J(x) di sekitar puncak tajam.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Ruang Momentum |Phi(k)|^2 via FFT</h3></summary>
  <p><strong>Catatan:</strong> Transformasi Fourier diskrit fungsi gelombang posisi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan distribusi momentum langsung dari vektor eigen posisi menggunakan Fast Fourier Transform.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan dk = 2pi / (N dx); pemusatan frekuensi nol menggunakan fftshift; verifikasi Parseval sum |Phi|^2 dk = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor k = fftshift(2pi * fftfreq(N, dx)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan FFT pada array psi_i; (2) geser nol ke tengah dengan fftshift; (3) normalisasi agar integral |Phi(k)|^2 dk = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grid N = 1000 dan dx = 0,02 nm (L = 20 nm), resolusi ruang momentum adalah dk = 2pi / 20 = 0,314 nm^-1 dan k_max = 157 nm^-1. Latihan: Bagaimana memperhalus resolusi dk tanpa mengubah dx? Jawaban: Memperlebar domain total L (menambah N).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan langsung prinsip ketidakpastian Heisenberg secara visual.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.5. Menuju animasi waktu Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memanggil fftshift sehingga puncak momentum k = 0 terpecah di tepi kiri dan kanan grafik.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Metrik Kuantitatif dari Visualisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung &lt;x&gt;, Delta x, &lt;p&gt;, dan Delta p langsung dari grid</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi setiap gambar visual dengan angka kuantitatif ekspektasi dan ketidakpastian.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan trapesium/Riemann untuk sum x_i |psi_i|^2 dx; pengecekan hasil kali Delta x Delta p &gt;= hbar/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata &lt;x&gt;, &lt;x^2&gt;; Delta x = sqrt(&lt;x^2&gt; - &lt;x&gt;^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;x&gt; dan &lt;x^2&gt; via dot product; (2) lakukan hal serupa pada distribusi |Phi(k)|^2; (3) hitung produk Delta x Delta p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan dasar sumur tak hingga lebar L = 1,0 nm, hasil numerik memberi &lt;x&gt; = 0,500 nm, Delta x = 0,181 nm, Delta p = 3,14 hbar/L, dan Delta x Delta p = 0,568 hbar (&gt; 0,500 hbar). Latihan: Berapa nilai &lt;x&gt; untuk setiap potensial simetris V(-x) = V(x)? Jawaban: Tepat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 menuju dinamika evolusi waktu Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.6. Membuka evolusi waktu paket gelombang Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung varians memakai |psi_i| (tanpa kuadrat) sehingga gagal menangkap kerapatan probabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Evolusi Waktu Paket Gelombang pada Grid Finit</h2></summary>
<p><strong>Catatan:</strong> Menggunakan spektrum nilai eigen H untuk mengamati pergerakan dan pantulan paket gelombang.</p>
  <details>
  <summary><h3>A. Dekomposisi Awal c_n = &lt;psi_n|psi(0)&gt; dan Propagasi Eksak</h3></summary>
  <p><strong>Catatan:</strong> Evolusi bebas tanpa akumulasi galat waktu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevolusikan paket gelombang awal dengan memproyeksikannya ke dalam basis eigen matriks H.</p>
  <h4>Poin bahasan</h4>
  <p>psi(x, t) = sum c_n psi_n(x) e^(-i E_n t / hbar); sifat uniter eksak menjaga normalisasi 1 di t berapapun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ekspansi c_n = dx sum psi_n*(x_i) psi(x_i, 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung eigenbasis (E_n, psi_n) satu kali; (2) proyeksikan keadaan awal menjadi c_n; (3) kalikan e^(-i E_n t/hbar) lalu jumlahkan pada setiap t yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya 20 keadaan terendah memiliki |c_n|^2 &gt; 1e-6 (sum |c_n|^2 = 0,99999), evolusi di t = 1000 s pun dihitung langsung dalam satu langkah tanpa iterasi waktu. Latihan: Keunggulan utama metode ekspansi eigen dibanding Euler eksplisit? Jawaban: Tidak pernah meledak (uniter mutlak) dan tidak ada akumulasi galat langkah waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efisien untuk Hamiltonian tidak bergantung waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.1. Berlanjut ke metode Crank-Nicolson Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode Euler eksplisit (1 - i H dt/hbar) yang selalu memperbesar norma |psi|^2 hingga meledak.</p>
  </details>
  <details>
  <summary><h3>B. Skema Crank-Nicolson untuk Hamiltonian Bergantung Waktu</h3></summary>
  <p><strong>Catatan:</strong> Skema implisit uniter orde dua</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan evolusi waktu ketika potensial V(x, t) berubah terhadap waktu (misalnya pulsa laser).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan (I + i H dt / (2 hbar)) psi^(n+1) = (I - i H dt / (2 hbar)) psi^n; sistem tridiagonal cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah waktu dt (s); matriks A dan B tridiagonal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun sisi kanan B psi^n; (2) selesaikan sistem linear tridiagonal A psi^(n+1) = rhs; (3) cek kekekalan norma sum |psi|^2 dx = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skema Crank-Nicolson tepat mempertahankan norma ||psi^(n+1)|| = ||psi^n|| = 1,000000000 pada setiap langkah waktu dt berapapun ukurannya. Latihan: Mengapa solusi tridiagonal A tetap cepat? Jawaban: Kompleksitas Thomas algorithm hanya O(N).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci metode split-operator FFT berada di fisika komputasi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.1. Menuju simulasi tunneling Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung invers penuh matriks A^(-1) alih-alih menyelesaikan sistem linear tridiagonal.</p>
  </details>
  <details>
  <summary><h3>C. Visualisasi Tunneling Paket Gelombang Menembus Penghalang</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan komponen pantul R dan transmisi T</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamati tumbukan paket Gaussian terhadap penghalang persegi terbatas secara waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi probabilitas di sisi kiri (R) dan sisi kanan (T) setelah tumbukan; cek R + T = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien transmisi T = sum_(x &gt; x_b) |psi|^2 dx; refleksi R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Luncurkan paket Gaussian dari kiri menuju penghalang; (2) jalankan propagasi sampai paket terpisah jelas; (3) integralkan area kanan untuk T dan kiri untuk R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R = 0,82 dan T = 0,18, maka 18% probabilitas berhasil menembus penghalang (terowongan kuantum) dan jumlah R + T = 1,00. Latihan: Apa tanda bahwa waktu simulasi belum cukup lama? Jawaban: Masih terdapat probabilitas signifikan di dalam daerah penghalang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan perbandingan visual dengan rumus tunneling WKB.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju quantum revival Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan paket pantul menabrak dinding domain buatan -L lalu memantul balik mengacaukan perhitungan R.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Quantum Revival dalam Sumur Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> T_rev = 4 m L^2 / (pi hbar)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamati penyebaran paket gelombang hingga acak lalu menyatu kembali sempurna pada waktu revival.</p>
  <h4>Poin bahasan</h4>
  <p>Keterkaitan dengan rasio rasional seluruh energi E_n = n^2 E_1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu revival T_rev = 2 pi hbar / E_1 (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung energi dasar E_1 = pi^2 hbar^2 / (2 m L^2); (2) evaluasi T_rev = 2 pi hbar / E_1; (3) amati pecahan revival di T_rev / 4 dan T_rev / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron dalam sumur lebar L = 1,0 nm (E_1 = 0,376 eV) mengalami revival penuh dalam T_rev = 11,0 fs. Latihan: Di waktu berapa paket muncul kembali persis sebagai bayangan cermin di sisi berlawanan sumur? Jawaban: Setengah waktu revival T_rev / 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena indah dari evolusi fase diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju ringkasan Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira paket gelombang di sumur tak hingga hanya menyebar permanen menuju distribusi seragam tanpa menyatu kembali.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Potensial Menyerap (CAP) di Tepi Domain</h3></summary>
  <p><strong>Catatan:</strong> Complex Absorbing Potential untuk mencegah pantulan buatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan potensial imajiner negatif kecil di pinggir domain agar gelombang keluar lenyap tanpa memantul.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk V_CAP = -i W(x) di dekat batas +/- L; menjaga area pengamatan inti bersih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan penyerap tebal d_cap; kekuatan W_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan W(x) = 0 di daerah fisis tengah; (2) naikkan perlahan W(x) sebagai kuadrat di margin luar; (3) cek norma menurun halus hanya saat gelombang menyentuh tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada simulasi tunneling panjang, CAP kuadratik menekan pantulan balik buatan dari tepi kotak hingga di bawah 0,1%. Latihan: Apa tanda kekuatan CAP W_0 terlalu besar dan tajam? Jawaban: Gelombang justru memantul dari batas awal lapisan CAP.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 sebelum masuk ke koordinat radial 3D Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.1. Membuka ekstensi radial 3D Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda imajiner positif +i W(x) yang justru menyuntikkan probabilitas dan meledakkan simulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Persamaan Radial 3D di Grid Finit (Atom Hidrogen)</h2></summary>
<p><strong>Catatan:</strong> Mengubah persamaan radial 3D menjadi bentuk 1D standar u(r) = r R(r) untuk diselesaikan dengan kode sama.</p>
  <details>
  <summary><h3>A. Reduksi ke Persamaan 1D u(r) dengan Potensial Efektif</h3></summary>
  <p><strong>Catatan:</strong> V_eff(r) = V(r) + hbar^2 l(l+1) / (2 m r^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan turunan pertama radial sehingga matriks kinetik tridiagonal 1D dapat langsung dipakai ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat batas u(0) = 0 dan u(r_max) = 0; cara memulai grid dari r_1 = dr (menghindari pembagian nol di r = 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tereduksi u(r) = r R(r); grid r_i = i dr untuk i = 1, ..., N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai titik grid dari r_1 = dr; (2) tambahkan suku sentrifugal l(l+1)/(2 m r_i^2) ke diagonal V_eff; (3) selesaikan dengan solver tridiagonal 1D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk atom hidrogen (satuan atomik hbar = m = e = 1), V_eff(r) = -1/r + l(l+1)/(2 r^2); di r = 0,1 a_0 nilai V = -10,0 hartree untuk l = 0. Latihan: Mengapa titik r = 0 tidak dimasukkan ke array grid? Jawaban: Karena V(0) = -1/0 singular dan u(0) sudah diketahui 0 (syarat Dirichlet).</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan ulang seluruh algoritma Bab 2-5 tanpa modifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1.3. Menuju uji nilai eigen hidrogen Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi -1/r di r = 0 sehingga memunculkan nilai tak hingga NaN/Inf di matriks.</p>
  </details>
  <details>
  <summary><h3>B. Benchmark Spektrum Atom Hidrogen E_n = -13,6 / n^2 eV</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi l = 0, 1, 2 pada grid radial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi kode grid radial terhadap deret energi eksak hidrogen dan aturan degenerasi l.</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas nilai eigen l = 0 terhadap spasi dr dekat titik asal akibat kusp fungsi gelombang di inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan atomik: E_n = -1/(2 n^2) hartree; radius orbital ~ n^2 a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jalankan l = 0 pada r_max = 30 a_0 dan dr = 0,05 a_0; (2) periksa E_1 ~ -0,500 hartree (-13,6 eV); (3) ulangi untuk l = 1 dan pastikan E_2(p) tepat sama dengan E_2(s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 2 (l = 0 dan l = 1), kedua sektor menghasilkan E = -0,1250 hartree (-3,40 eV); pada n = 3, r_max = 30 a_0 mulai terlalu sempit sehingga perlu diperlebar ke 50 a_0. Latihan: Berapa taksiran r_max aman untuk keadaan n = 4 (puncak di ~16 a_0)? Jawaban: Minimal 60-80 a_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi struktur halus relativistik maupun Lamb shift.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.2. Menuju grid logaritmik Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai r_max = 10 a_0 saat menghitung keadaan n = 3 sehingga energinya meleset jauh di atas -1,51 eV.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Grid Logaritmik untuk Atom Berat</h3></summary>
  <p><strong>Catatan:</strong> Menangani skala pendek dekat inti dan ekor panjang serentak</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperhalus resolusi di dekat r = 0 tanpa memboroskan titik grid pada r besar.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi variabel y = ln(r) atau r = r_0 e^y; kerapatan titik sangat tinggi di dekat inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grid seragam dalam y dengan dy tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah u(r) = sqrt(r) w(y); (2) bentuk persamaan baru untuk w(y) dengan potensial efektif yang halus; (3) selesaikan sebagai matriks tridiagonal standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang r dari 1e-4 a_0 hingga 100 a_0 (enam orde besar!) cukup diwakili dengan hanya 500 titik pada grid logaritmik dibandingkan 1.000.000 titik pada grid seragam. Latihan: Berapa rasio jarak antar titik r_(i+1)/r_i pada grid logaritmik seragam? Jawaban: Konstan (e^dy).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar baku dalam kode struktur atom.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.7. Menuju plot kerapatan radial Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai grid seragam biasa untuk atom ber-Z besar sehingga gagal menangkap osilasi orbital inti 1s.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Kerapatan Probabilitas Radial P(r) = |u(r)|^2</h3></summary>
  <p><strong>Catatan:</strong> Puncak radius Bohr dan simpul radial n - l - 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memplot P(r) = r^2 |R(r)|^2 dan menghitung rata-rata radius &lt;r&gt; langsung dari output grid.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan jumlah simpul radial n_r = n - l - 1; perhitungan &lt;r&gt; = sum r_i |u_i|^2 dr.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(r) (a_0^-1); radius rata-rata &lt;r&gt; = (1/2)[3 n^2 - l(l+1)] a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi u_i sehingga sum |u_i|^2 dr = 1; (2) plot |u_i|^2 terhadap r_i; (3) bandingkan &lt;r&gt; numerik dengan rumus eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Orbital 1s (n=1, l=0) memuncak di r = 1,0 a_0 dengan &lt;r&gt; = 1,5 a_0 dan 0 simpul; orbital 2s memiliki 1 simpul radial di r = 2,0 a_0 dan &lt;r&gt; = 6,0 a_0. Latihan: Berapa jumlah simpul radial pada orbital 3p (n=3, l=1)? Jawaban: 3 - 1 - 1 = 1 simpul.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari kesalahan memplot R(r) tanpa faktor r^2.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.2.1. Menuju potensial screened Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka lokasi paling mungkin elektron 1s berada di r = 0 (itu puncak |R|^2, bukan puncak P(r) = r^2|R|^2!).</p>
  </details>
  <details>
  <summary><h3>E. Potensial Yukawa dan Pengurangan Jumlah Keadaan Terikat</h3></summary>
  <p><strong>Catatan:</strong> V(r) = -e^(-r/a) / r</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamati hilangnya keadaan terikat satu per satu saat panjang screening a diperkecil.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan dengan Coulomb murni; batas kritis a_c ~ 0,84 a_0 untuk keadaan 1s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang screening a (a_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ganti -1/r menjadi -exp(-r/a)/r; (2) hitung E_1 pada berbagai nilai a; (3) cari titik saat E_1 menyentuh nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a = 5,0 a_0, orbital 1s masih terikat kuat; saat a diturunkan ke 1,0 a_0, energi ikatnya menipis tajam; di bawah 0,84 a_0 tidak ada lagi keadaan terikat sama sekali. Latihan: Mengapa potensial 3D tidak selalu memiliki keadaan terikat seperti 1D? Jawaban: Karena suku energi kinetik 3D dan penghalang sentrifugal dapat mengalahkan sumur dangkal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 menuju heterostruktur Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.2. Membuka aplikasi sumur semikonduktor Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap potensial menarik 3D pasti memiliki minimal satu keadaan terikat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Heterostruktur Sumur Kuantum Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan matriks massa efektif BenDaniel-Duke dengan visualisasi tingkat pita.</p>
  <details>
  <summary><h3>A. Model Profil Pita Konduksi Sumur Kuantum Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Sumur GaAs diapit penghalang AlGaAs</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kedalaman sumur V_0 dan massa efektif m* dari komposisi aluminium x.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai khas x = 0,3: V_0 ~ 0,25 eV, m*_GaAs = 0,067 m_e, m*_AlGaAs = 0,092 m_e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar sumur L_w (nm); fraksi aluminium x; offset pita Delta E_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun profil V(x) dan m*(x) pada grid halus dx = 0,1 nm; (2) susun matriks BenDaniel-Duke Bab 4.E; (3) hitung energi subpita E_1, E_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumur GaAs lebar 10 nm kedalaman 0,25 eV menampung tepat 2 keadaan elektron terikat (E_1 ~ 32 meV dan E_2 ~ 125 meV di atas dasar pita konduksi GaAs). Latihan: Berapa panjang gelombang transisi antar-subpita E_2 - E_1 = 93 meV? Jawaban: 1240 / 0,093 = 13,3 um (inframerah jauh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi strain kristal maupun efek eksiton banyak benda.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Berlanjut ke sumur ganda Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai massa elektron bebas 1,0 m_e sehingga energi kurungan salah lebih dari 10 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Sumur Kuantum Ganda Terkopel (Laser Kaskade Kuantum)</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan ketebalan penghalang tengah</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan bagaimana ketebalan penghalang AlGaAs mengatur pemisahan tunneling antar dua sumur GaAs.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi dari penghalang tebal (2 nm) ke tipis (0,5 nm); aplikasi pada Quantum Cascade Laser (QCL).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar penghalang b (nm); pemisahan energi Delta E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun dua sumur 8 nm terpisah penghalang b; (2) selesaikan matriks tridiagonal; (3) plot Delta E terhadap b pada skala semilog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat lebar penghalang b diperkecil dari 3 nm ke 1 nm, pemisahan energi Delta E melonjak secara eksponensial lebih dari 10 kali lipat. Latihan: Mengapa ketelitian ketebalan lapisan dalam epitaksi (MBE) penting hingga tingkat satu lapis atom? Jawaban: Karena pergeseran 0,3 nm saja mengubah energi tunneling secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika transport arus multi-periode QCL.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Menuju sumur segitiga Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan variasi massa efektif di dalam lapisan penghalang tipis.</p>
  </details>
  <details>
  <summary><h3>C. Sumur Segitiga MOSFET dan Pendekatan Airy</h3></summary>
  <p><strong>Catatan:</strong> Elektron 2D pada antarmuka silikon-oksida</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi subpita dasar elektron yang terjebak oleh medan listrik gerbang pada permukaan silikon.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial V(x) = inf untuk x &lt;= 0 dan e E x untuk x &gt; 0; perbandingan numerik vs solusi Airy.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat medan listrik gerbang E (MV/cm); massa efektif longitudinal m_l*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan Dirichlet di x = 0; (2) isi V(x) = e E x pada x &gt; 0; (3) cocokkan nilai eigen dengan E_n = (hbar^2/(2m*))^(1/3) (eE)^(2/3) |a_n|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada medan listrik 0,5 MV/cm dan m* = 0,92 m_e, skala energi adalah ~46 meV sehingga energi subpita dasar berada di ~108 meV (2,338 x 46). Latihan: Bagaimana E_1 berubah jika kuat medan E dinaikkan 8 kali lipat? Jawaban: Naik 8^(2/3) = 4 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Model Poisson-Schrödinger swakonsisten penuh dibahas di fisika divais semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.2. Menuju ringkasan Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potensial kotak simetris padahal antarmuka MOSFET bersifat segitiga asimetris.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi Kekuatan Osilator Transisi f_12</h3></summary>
  <p><strong>Catatan:</strong> Menghitung elemen matriks dipol |&lt;psi_2|x|psi_1&gt;|^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kekuatan penyerapan inframerah antar-subpita langsung dari vektor eigen diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi integral dipol d_12 = sum psi_2*(x_i) x_i psi_1(x_i) dx; aturan jumlah Thomas-Reiche-Kuhn.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_12 = (2 m* (E_2 - E_1) / hbar^2) |d_12|^2 (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E_2 - E_1 dan elemen matriks d_12 dari output grid; (2) substitusikan ke f_12; (3) cek bahwa sum_k f_1k = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur tak hingga lebar L, transisi 1 -&gt; 2 memiliki kekuatan osilator eksak f_12 = 0,961 (96,1% dari total seluruh kekuatan transisi!). Latihan: Mengapa transisi 1 -&gt; 3 pada sumur simetris bernilai f_13 = 0? Jawaban: Karena kedua keadaan berparitas sama (genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi pada detektor inframerah QWIP.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.7. Menutup Bab 14 menuju ekstensi grid 2D Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan elemen sum dengan dx sehingga nilai d_12 salah faktor skala grid.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Konservasi Norma dan Ketergantungan Grid</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus galat akibat batas antarmuka kasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan pentingnya memperhalus grid di dekat antarmuka bahan agar energi subpita stabil hingga 0,1 meV.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan dx = 0,5 nm vs 0,1 nm vs 0,05 nm pada sumur GaAs 10 nm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi energi 0,1 meV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E_1 pada tiga resolusi grid; (2) amati selisih |E_1(0,1) - E_1(0,05)|; (3) hentikan penghalusan saat selisih &lt; toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumur 10 nm, dx = 0,5 nm (20 titik) masih memberi galat ~1 meV, sedangkan dx = 0,05 nm (200 titik) mencapai konvergensi di bawah 0,02 meV. Latihan: Mengapa E_2 membutuhkan grid lebih halus daripada E_1? Jawaban: Karena memiliki satu simpul sehingga panjang gelombang lokalnya lebih pendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Blok III menuju ekstensi 2D dan sintesis Blok IV.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Membuka grid 2D Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 10 titik grid di dalam sumur semikonduktor sudah cukup untuk memprediksi warna emisi LED secara akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perluasan ke Grid Finit 2D dan Hasil Kali Kronecker</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks Hamiltonian 2D sparse untuk potensial tak terpisahkan.</p>
  <details>
  <summary><h3>A. Flattening Grid 2D (N_x x N_y) menjadi Vektor 1D</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan indeks k = i N_y + j</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi domain dua dimensi menjadi vektor tunggal agar tetap dapat diselesaikan eigensolver standar.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi operator Laplacian 2D lima titik; perubahan bandwidth matriks menjadi N_y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total ukuran matriks N_tot = N_x N_y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Indeks setiap titik (i, j) ke k = i N_y + j; (2) tempatkan -t_0 pada tetangga kiri/kanan (+/- 1) dan atas/bawah (+/- N_y); (3) bentuk diagonal 4 t_0 + V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grid 50 x 50 menghasilkan vektor panjang 2500 sehingga matriks Hamiltonian berukuran 2500 x 2500 dengan maksimal hanya 5 elemen tak nol per baris (99,8% kosong/sparse!). Latihan: Berapa elemen tak nol maksimum per baris untuk stensil Laplacian 3D? Jawaban: 7 elemen (tengah + 6 tetangga).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib memakai format sparse (CSR/CSC) sejak grid 40 x 40 ke atas.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Berlanjut ke produk Kronecker Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai indeks i + j yang salah alih-alih i N_y + j.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Ringkas Menggunakan Produk Kronecker</h3></summary>
  <p><strong>Catatan:</strong> T_2D = I_y ⊗ T_x + T_y ⊗ I_x</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun Hamiltonian 2D bebas bug dalam satu baris aljabar menggunakan operator Kronecker.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat sparse dari kron(I, T); perluasan mudah ke 3D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks identitas I_x, I_y; matriks kinetik 1D T_x, T_y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk T_x dan T_y sparse 1D; (2) hitung kron(I_y, T_x) + kron(T_y, I_x); (3) tambahkan diagonal vektor potensial V_flat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grid persegi 80 x 80, hasil kron membutuhkan kurang dari 2 MB memori sparse dibanding 327 MB bila disimpan dense. Latihan: Berapa jumlah baris matriks jika grid 3D berukuran 30 x 30 x 30? Jawaban: 27.000 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar industri dalam kode simulasi kuantum Python/MATLAB.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju benchmark kotak 2D Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi fungsi gelombang 2D dengan 1/sqrt(dx dy) sebelum memplot kontur.</p>
  </details>
  <details>
  <summary><h3>C. Benchmark Kotak 2D dan Titik Kuantum Elliptik</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi degenerasi (1,2) dan (2,1)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kode 2D pada sumur persegi panjang tak hingga dengan nilai eigen eksak E_(n_x, n_y).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus eksak E = E_0 (n_x^2 + n_y^2); munculnya garis simpul nodal 2D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dx = dy; bilangan kuantum (n_x, n_y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekstrak 6 nilai eigen terendah dengan Lanczos 'SA'; (2) cocokkan rasio energi 2 : 5 : 5 : 8 : 10 : 10; (3) bentuk ulang vektor eigen menjadi array 2D (N_x, N_y) untuk diplot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila E_(1,1) = 0,20 eV, dua keadaan berikutnya tepat degenerat di 0,50 eV dan keadaan (2,2) muncul di 0,80 eV. Latihan: Berapa rasio energi (3,1) terhadap (1,1) pada kotak bujur sangkar? Jawaban: 10 / 2 = 5,0 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Memvalidasi pemetaan indeks 2D ke 1D dan sebaliknya.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1. Menuju stadium Bunimovich Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah urutan reshape (row-major vs column-major) sehingga plot kontur fungsi gelombang terlipat miring.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Nodal Line pada Potensial Tak Terpisahkan</h3></summary>
  <p><strong>Catatan:</strong> Sumur lingkaran dan biliar kuantum stadium</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan pola interferensi simpul kompleks ketika variabel x dan y tidak lagi dapat dipisahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengenalan biliar kuantum (sinergi klasik-kuantum); kemunculan bekas lintasan klasik (quantum scars).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot kontur 2D dan peta warna divergen (merah = +, biru = -).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan potensial V = 0 di dalam stadium dan V = V_tinggi di luar; (2) jalankan Lanczos untuk 20 keadaan; (3) plot kontur garis nol psi = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam biliar berbentuk lingkaran radius R, simpul teratur berupa lingkaran konsentris dan jari-jari lurus (fungsi Bessel J_m), sedangkan pada biliar stadium simpul membentuk pola acak kompleks. Latihan: Apa ciri utama warna pada simpul nol ketika memakai colormap divergen? Jawaban: Garis putih tipis memisahkan area merah (+) dan biru (-).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas domain luar tidak termasuk kajian DFT banyak elektron.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1. Menuju ringkasan Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan colormap satu arah (hitam-putih) untuk psi sehingga tanda positif dan negatif saling tertukar.</p>
  </details>
  <details>
  <summary><h3>E. Batas Komputasi dan Alasan Memerlukan DFT untuk Banyak Elektron</h3></summary>
  <p><strong>Catatan:</strong> Mengapa grid finit langsung gagal di &gt;= 3 elektron</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan kutukan dimensi (curse of dimensionality) yang memisahkan Buku 22 dari metode struktur elektronik lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran matriks tumbuh eksponensial N^(3 N_e) untuk N_e elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah elektron N_e; titik grid per sumbu N = 50.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung dimensi ruang Hilbert untuk 1 elektron 3D (50^3 = 1,25e5); (2) hitung untuk 2 elektron (50^6 = 1,56e10); (3) simpulkan perlunya hampiran DFT/Hartree-Fock.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyimpan satu saja fungsi gelombang 3 elektron (9 dimensi) pada grid kasar 20 titik membutuhkan 20^9 x 8 byte = 4,1 terabyte RAM! Latihan: Mengapa buku ini membatasi diri pada satu partikel efektif? Jawaban: Karena metode banyak elektron seperti DFT dan Hartree-Fock berada di rumpun Fisika Komputasi dan Simulasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Demarkasi resmi cakupan Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.2. Menuju debugging dan kesalahan umum Bab 16-17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendiagonalisasi langsung grid 3D untuk atom karbon (6 elektron) pada komputer biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metode Beda Hingga Orde Tinggi dan Grid Non-Seragam</h2></summary>
<p><strong>Catatan:</strong> Meningkatkan efisiensi komputasi saat potensial memiliki daerah tajam dan landai bersamaan.</p>
  <details>
  <summary><h3>A. Stensil Kompak dan Metode Numerov dalam Format Matriks</h3></summary>
  <p><strong>Catatan:</strong> Aproksimasi orde keempat tetap tridiagonal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan struktur matriks tridiagonal M^-1 K agar mencapai akurasi O(dx^4) tanpa menambah bandwidth.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan umum H psi = E psi menjadi masalah nilai eigen umum K psi = E M psi dengan M tridiagonal [1, 10, 1]/12.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks M dan K tridiagonal simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun K = -t_0 tridiag(1, -2, 1) + M V; (2) bangun matriks massa M = tridiag(1/12, 10/12, 1/12); (3) selesaikan generalized eigenvalue problem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada osilator harmonik dx = 0,20, skema 3 titik standar memberi galat E_0 sekitar 0,5%, sedangkan matriks Numerov menurunkan galat ke &lt; 0,004% (lebih dari 100 kali lebih akurat!). Latihan: Berapa orde galat metode matriks Numerov? Jawaban: O(dx^4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pilihan sangat populer untuk komputasi 1D presisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Berlanjut ke grid non-seragam Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan matriks Numerov pada potensial diskontinu tajam tanpa meletakkan titik grid tepat di diskontinuitas.</p>
  </details>
  <details>
  <summary><h3>B. Diskritisasi pada Grid Non-Seragam (Adaptive Mesh)</h3></summary>
  <p><strong>Catatan:</strong> Spasi halus di dalam sumur, kasar di ekor</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan stensil tiga titik ketika jarak kiri h_- = x_i - x_(i-1) berbeda dari jarak kanan h_+ = x_(i+1) - x_i.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan rumus turunan kedua umum dari interpolasi Lagrange tiga titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_- dan h_+ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan spasi kecil di daerah variasi V(x) tajam; (2) perbesar spasi secara halus di ekor luar; (3) gunakan bobot simetrisasi agar matriks tetap Hermitian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada double-well dengan ekor jauh, grid adaptif mengurangi jumlah titik total dari 2000 menjadi 350 tanpa mengorbankan akurasi Delta E tunneling. Latihan: Apa bahaya jika rasio h_+ / h_- melompat terlalu ekstrem (misal 10:1)? Jawaban: Memicu penurunan akurasi menjadi orde satu O(h).</p>
  <h4>Batas Cakupan</h4>
  <p>Biasanya rasio pertumbuhan dijaga &lt;= 1,1.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Menuju metode Fourier/DVR Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan stensil simetris [1, -2, 1]/dx^2 langsung pada grid non-seragam.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Singkat Metode Spektral / DVR</h3></summary>
  <p><strong>Catatan:</strong> Konvergensi eksponensial untuk potensial halus</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan akurasi matriks Colbert-Miller (sinc-DVR) terhadap beda hingga tiga titik.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen kinetik penuh T_ij = t_0 (-1)^(i-j) 2 / (i-j)^2 untuk i != j; galat turun eksponensial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks dense T_DVR (N x N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun elemen diagonal (pi^2/3) t_0 dan off-diagonal (-1)^(i-j) 2 t_0 / (i-j)^2; (2) tambahkan V diagonal; (3) diagonalisasi untuk potensial halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk osilator harmonik pada N = 40 titik saja, DVR menghasilkan 10 nilai eigen pertama akurat hingga 12 digit desimal (presisi mesin!). Latihan: Apa kekurangan utama DVR dibanding beda hingga 3 titik? Jawaban: Matriks kinetiknya penuh (dense) bukan sparse.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail penurunan transformasi Fourier diskrit DVR.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju troubleshooting Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai DVR pada potensial kotak bertepi tajam yang menghilangkan konvergensi eksponensialnya.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Memilih Antara 3-Titik, Numerov, dan DVR</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan praktis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan skema diskritisasi paling tepat sesuai jenis potensial dan dimensi masalah.</p>
  <h4>Poin bahasan</h4>
  <p>3-titik untuk 2D/3D dan potensial diskontinu; Numerov untuk 1D presisi tinggi; DVR untuk 1D potensial sangat halus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria kecepatan, memori, dan akurasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek dimensi (1D vs 2D); (2) cek kehalusan potensial V(x); (3) pilih skema sesuai target digit akurasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur persegi terbatas 1D presisi 4 digit gunakan 3-titik halus; untuk getaran molekul Morse 10 digit gunakan DVR N = 60. Latihan: Skema mana paling mudah diterapkan untuk grid 3D besar? Jawaban: Beda hingga 3-titik (7-titik di 3D) karena sangat sparse.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu pembaca memilih algoritma terbaik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2. Menuju ringkasan Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode yang terlalu rumit sebelum menguji hasil cepat dengan 3-titik.</p>
  </details>
  <details>
  <summary><h3>E. Ekstrapolasi Richardson untuk Menghilangkan Galat O(dx^2)</h3></summary>
  <p><strong>Catatan:</strong> E_extrap = (4 E(dx/2) - E(dx)) / 3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meningkatkan akurasi hasil beda hingga tiga titik dari O(dx^2) menjadi O(dx^4) hanya dari dua kali hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi linier dua nilai eigen berbeda grid yang tepat membatalkan suku galat kuadratik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen E(dx) dan E(dx/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E(dx); (2) hitung E(dx/2) pada domain L identik; (3) gabungkan dengan rumus (4 E(dx/2) - E(dx))/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika E(dx) = 0,4960 dan E(dx/2) = 0,4990 (eksak 0,5000), ekstrapolasi Richardson memberi (4 x 0,4990 - 0,4960)/3 = 0,5000 eksak! Latihan: Rumus apa yang dipakai untuk mengekstrapolasi skema orde empat O(dx^4)? Jawaban: (16 E(dx/2) - E(dx)) / 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Trik super cepat yang memperpanjang usia kode sederhana 3-titik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Membuka daftar periksa debugging Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan ekstrapolasi Richardson pada dua run yang memakai lebar domain L berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Debugging dan Kesalahan Umum pada Solver Grid Finit</h2></summary>
<p><strong>Catatan:</strong> Mendeteksi dan memperbaiki cacat kode nilai eigen secara sistematis.</p>
  <details>
  <summary><h3>A. Gejala Fungsi Gelombang Terpotong di Tepi Domain</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran energi naik buatan akibat L sempit</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki kesalahan domain terlalu kecil yang menekan ekor keadaan terikat.</p>
  <h4>Poin bahasan</h4>
  <p>Uji pergeseran E_n saat L digandakan; pemeriksaan nilai |psi_i| di titik paling pinggir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang batas tepi |psi_1| dan |psi_N| &lt; 1e-5 max|psi|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa nilai |psi| di 5 titik terujung; (2) bila masih besar, perlebar L sebesar 50%; (3) ulangi hingga E_n stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai eigen osilator harmonik n = 6 pada domain [-3, 3] terbaca 7,25 alih-alih 6,50 akibat tekanan dinding kotak buatan. Latihan: Berapa perubahan E_n saat L diperbesar jika domain sudah cukup lebar? Jawaban: Nol dalam batas presisi target.</p>
  <h4>Batas Cakupan</h4>
  <p>Tersering terjadi pada keadaan terikat paling dangkal.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.6. Berlanjut ke salah tanda off-diagonal Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat nilai energi tanpa memeriksa grafik apakah fungsi gelombang sudah meluruh halus ke nol di tepi.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Tanda Off-Diagonal dan Faktor 2 pada t_0</h3></summary>
  <p><strong>Catatan:</strong> Mengenali spektrum terbalik atau terkompresi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis cepat keluaran energi yang bernilai dua kali terlalu besar atau berbentuk zig-zag.</p>
  <h4>Poin bahasan</h4>
  <p>Cek tanda negatif -t_0 pada off-diagonal; cek faktor 1/(2m) vs 1/m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t_0 = hbar^2 / (2 m dx^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa tanda elemen (0, 1) harus negatif; (2) cek diagonal 2 t_0 + V; (3) uji langsung terhadap sumur tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seluruh energi keluar 2 kali terlalu besar (misalnya E_0 = 1,00 pada osilator harmonik alih-alih 0,50), hampir pasti terjadi kesalahan melupakan faktor 2 di penyebut hbar^2/(2 m dx^2). Latihan: Apa ciri grafik keadaan dasar jika tanda off-diagonal keliru positif (+t_0)? Jawaban: Berosilasi naik-turun berganti tanda di setiap titik grid bersebelahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cepat terdeteksi dengan benchmark Bab 6.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2. Menuju kesalahan normalisasi Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melangkah ke potensial kompleks sebelum memastikan kode lolos uji sumur tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Salah Normalisasi dan Salah Indeks Array di Python/MATLAB</h3></summary>
  <p><strong>Catatan:</strong> Offset satu indeks dan faktor sqrt(dx)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari bug klasik pergeseran batas 0-based vs 1-based dan luas integral tak bernilai 1.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan linspace(a, b, N+2)[1:-1] terhadap arange; pembagian v_i dengan sqrt(dx).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dx = (b - a) / (N + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan linspace(-L, L, N+2)[1:-1] untuk menjamin simetri tepat; (2) verifikasi sum(|psi|^2) * dx = 1,0000; (3) cek simetri |psi(-x)| = |psi(x)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika N = 100 dan L = 1, memakai dx = 2/100 alih-alih 2/101 menggeser posisi seluruh titik sebesar 1% yang merusak paritas simetri genap/ganjil. Latihan: Jika jumlah titik interior ganjil pada domain simetris [-L, L], di mana letak titik tengahnya? Jawaban: Tepat di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ketepatan pemisahan tunneling double-well.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.4. Menuju salah pilihan mode Lanczos Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai array endpoint=True untuk kedua dinding sehingga menempatkan dinding ganda di batas.</p>
  </details>
  <details>
  <summary><h3>D. Salah Pilih Mode Pencarian Sparse Eigensolver ('SM' vs 'SA')</h3></summary>
  <p><strong>Catatan:</strong> Mengapa eigsh mode default mengembalikan nilai salah</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya memilih mode 'SM' (smallest magnitude) pada potensial sumur negatif dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan smallest algebraic ('SA') vs smallest magnitude ('SM') vs largest algebraic ('LA').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter which='SA' pada scipy.sparse.linalg.eigsh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan apakah keadaan dasar bernilai negatif (misal -50 eV); (2) gunakan which='SA' untuk mengambil yang paling negatif; (3) atau gunakan shift-invert sigma = V_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumur kedalaman -50 eV dengan keadaan terikat -45 eV, -32 eV, dan keadaan kontinu -0,01 eV, mode 'SM' justru hanya mengembalikan -0,01 eV dan melewatkan keadaan dasar terdalam! Latihan: Nilai mana yang dikembalikan mode 'SA'? Jawaban: -45 eV (terkecil secara aljabar).</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan praktis nomor satu pada pengguna SciPy/MATLAB.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3. Menuju jebakan degenerasi Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan parameter default which='LM' yang justru mengembalikan energi kinetik tertinggi sampah grid 4 t_0.</p>
  </details>
  <details>
  <summary><h3>E. Campuran Keadaan Degenerat pada Vektor Eigen Numerik</h3></summary>
  <p><strong>Catatan:</strong> Superposisi acak pada ruang eigen berdimensi &gt; 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa vektor eigen degenerat (seperti pada kotak 2D atau cincin periodik) tampak miring tak simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kombinasi linier ortonormal dari dua vektor eigen degenerat tetap merupakan vektor eigen sah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi c_1 v_1 + c_2 v_2 dengan E_1 = E_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kenali tingkat energi berimpit |E_2 - E_1| &lt; 1e-10; (2) periksa kerapatan jumlah |psi_1|^2 + |psi_2|^2 yang tetap simetris penuh; (3) pisahkan memakai simetri tambahan L_z bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kotak 2D, solver dapat mengembalikan (psi_(1,2) + psi_(2,1))/sqrt(2) alih-alih psi_(1,2) murni karena keduanya sama-sama berenergi 5 E_0. Latihan: Apakah jumlah kerapatan probabilitas kedua keadaan degenerat tetap memiliki simetri bujur sangkar? Jawaban: Ya, selalu.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup audit debugging sebelum sintesis akhir Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.5. Menuju sintesis akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kode rusak hanya karena dua vektor eigen degenerat tampak diputar sudutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Alur Kerja Terpadu, dan Jembatan ke Fisika Komputasi</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh perkakas grid finit dan memetakan langkah lanjut menuju metode banyak benda.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Rumus Pokok Grid Finit</h3></summary>
  <p><strong>Catatan:</strong> Enam formula acuan cepat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengompilasi t_0, stensil 3-titik, 5-titik, normalisasi diskrit, residu, dan ekstrapolasi Richardson.</p>
  <h4>Poin bahasan</h4>
  <p>t_0 = hbar^2/(2 m dx^2); [1, -2, 1]/dx^2; psi = v/sqrt(dx); r = ||Hv - Ev||; E_R = (4 E_2 - E_1)/3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar konstanta: hbar^2/(2 m_e) = 0,03810 eV nm^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung t_0; (2) bentuk matriks sparse T + V; (3) selesaikan dengan eigh/eigsh('SA'); (4) verifikasi residu dan normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan alur uji cepat sumur L = 1 nm, N = 99: t_0 = 381 eV, E_1 eksak = 0,376 eV, residu &lt; 1e-12 eV. Latihan: Berapa nilai E_1 pada grid 1D jika hbar = m = 1, L = pi, dan n = 1? Jawaban: 0,500.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan panduan cepat satu halaman bagi pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2; Sakurai dan Napolitano (2020), Bab 1.3. Menuju studi kasus Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan pembagian dx pada perhitungan ekspektasi operator kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Validasi Lima Poin Sebelum Publikasi Hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji residu, norma, domain, dx, dan simetri</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan setiap hasil nilai eigen dan plot fungsi gelombang dapat dipertanggungjawabkan secara ilmiah.</p>
  <h4>Poin bahasan</h4>
  <p>Lima gerbang: (1) residu &lt; 1e-10; (2) norma = 1,0000; (3) stabil saat L -&gt; 2L; (4) stabil saat dx -&gt; dx/2; (5) jumlah simpul sesuai indeks n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi energi dan norma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jalankan kelima uji secara otomatis pada skrip; (2) dokumentasikan nilai N, L, dx, dan metode solver; (3) sertakan perbandingan tolok ukur eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika E_0 bergeser &lt; 1e-5 saat L diperbesar dan &lt; 1e-4 saat dx dibagi dua, serta residu 1e-13, hasil siap dilaporkan. Latihan: Uji mana yang paling cepat mendeteksi apakah ada tingkat energi terlewat? Jawaban: Uji teorema simpul (urutan simpul 0, 1, 2, 3, ...).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar reproduktibilitas riset komputasi fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Lampiran Numerik. Menuju proyek terpadu Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka energi hingga 8 digit desimal padahal uji konvergensi dx baru akurat 3 digit.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu: Double-Well hingga Animasi Tunneling</h3></summary>
  <p><strong>Catatan:</strong> Alur penuh 18 bab dalam satu kasus</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan diskritisasi, diagonalisasi sparse, tunneling splitting, dan propagasi waktu dalam satu proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial V(x) = 0,5(x^2 - 4)^2 pada [-6, 6] dengan N = 400; ekstraksi E_+, E_-, Delta E, dan T_flip.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter a = 0,5, b = 2,0, V_b = 8,0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun matriks tridiagonal; (2) hitung E_+ dan E_-; (3) hitung Delta E dan bentuk |L&gt; = (|+&gt;+|-&gt;)/sqrt(2); (4) evolusikan hingga t = T_flip/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = pi hbar / Delta E, probabilitas di sumur kanan mencapai &gt; 99% sementara residu matriks tetap &lt; 1e-12. Latihan: Berapa nilai eigen terendah jika penghalang dinaikkan menuju tak hingga? Jawaban: E_+ dan E_- bergabung degenerat di energi lokal sumur tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Membuktikan penguasaan penuh seluruh materi Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.3. Menuju jembatan DFT Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai terlalu sedikit titik grid sehingga pemisahan tunneling sangat kecil tertutup galat diskritisasi.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Konseptual Menuju DFT dan Hartree-Fock</h3></summary>
  <p><strong>Catatan:</strong> Batas akhir Buku 22 menuju Fisika Komputasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana nilai eigen satu partikel menjadi subrutin iteratif di dalam metode swakonsisten banyak elektron.</p>
  <h4>Poin bahasan</h4>
  <p>Siklus self-consistent field (SCF): tebak kerapatan rho -&gt; bentuk potensial efektif V_eff[rho] -&gt; selesaikan nilai eigen grid -&gt; perbarui rho.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial Hartree dan tukar-korelasi V_xc (di luar lingkup Buku 22).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pahami solver nilai eigen satu partikel di Buku 22; (2) pelajari siklus SCF di rumpun Fisika Komputasi dan Simulasi; (3) terapkan untuk atom helium dan molekul nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam simulasi DFT satu atom helium, solver nilai eigen radial grid 1D Buku 22 dipanggil berulang sekitar 15-20 kali hingga energi total konvergen ke -2,83 hartree. Latihan: Apa perbedaan mendasar solver Buku 22 dengan DFT? Jawaban: Buku 22 menyelesaikan V(x) tetap sekali jalan, sedangkan DFT memperbarui V_eff secara iteratif berdasarkan kerapatan elektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk tegas ke rumpun Fisika Komputasi dan Simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.2. Menuju daftar periksa akhir Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap potensial atom helium dapat diselesaikan akurat sebagai satu matriks tetap tanpa iterasi interaksi elektron-elektron.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir 18 bab dan 91 subbab</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan contoh numerik, konsistensi satuan, dan pemisahan batas cakupan.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh bab terisi contoh berangka nyata; tidak membahas DFT/Hartree-Fock penuh; rujukan primer terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 bab, 91 subbab; 3 rujukan akademik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Audit seluruh rumus beda hingga dan tanda -t_0; (2) periksa seluruh angka benchmark (sumur, osilator, hidrogen); (3) pastikan rujukan sumber lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 91 subbab memuat hitungan numerik terverifikasi (mulai dx = 0,01 nm di Bab 1.A hingga konvergensi Richardson di Bab 16.E). Latihan: Sebutkan rujukan utama untuk tolok ukur sumur dan osilator buku ini. Jawaban: Griffiths dan Schroeter (2018), Bab 2.2-2.6.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018); Sakurai dan Napolitano (2020); Shankar (1994). Menutup rangkaian Buku 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pemisahan batas terhadap metode banyak elektron sehingga materi melebar di luar lingkup buku.</p>
  </details>
</details>
