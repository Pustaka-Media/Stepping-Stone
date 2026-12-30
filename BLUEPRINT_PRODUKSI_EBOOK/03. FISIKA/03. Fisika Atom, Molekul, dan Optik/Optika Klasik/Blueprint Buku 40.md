<h1>Optika Fourier: Transformasi Fourier Optik dan Spatial Filtering</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Bidang fokus sebagai bidang Fourier; Fourier transform lensa; spatial filtering untuk edge detection dan pola. TIDAK membahas pengolahan sinyal digital (di luar 12 bidang: bidang 08 ILMU KOMPUTER). Topik perekaman interferometrik dan rekonstruksi hologram dibahas terpisah pada <em>Blueprint Buku 41.md</em> (Holografi: Rekaman dan Rekonstruksi Gelombang).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li><strong>[S1]</strong> Goodman, J. W. (2017). <em>Introduction to Fourier Optics</em> (4th ed.). Macmillan Learning. ISBN 978-1-319-11916-4. <a href="https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166">https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166</a></li>
<li><strong>[S2]</strong> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed., 2-Volume Set). Wiley. ISBN 978-1-119-50687-4. <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819">https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819</a></li>
<li><strong>[S3]</strong> Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson. ISBN 978-0-13-397722-6. <a href="https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420">https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420</a></li>
<li><strong>[S4]</strong> Born, M., &amp; Wolf, E. (2019). <em>Principles of Optics</em> (7th ed., 60th Anniversary Edition). Cambridge University Press. ISBN 978-1-108-47743-7. <a href="https://www.cambridge.org/gb/universitypress/subjects/physics/optics-optoelectronics-and-photonics/principles-optics-60th-anniversary-edition-7th-edition">https://www.cambridge.org/gb/universitypress/subjects/physics/optics-optoelectronics-and-photonics/principles-optics-60th-anniversary-edition-7th-edition</a></li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Medan Optik dan Representasi Frekuensi Spasial</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar matematis dan fisis transformasi Fourier dua dimensi untuk medan gelombang optik monokromatik pada bidang transversal (x, y) sesuai formulasi Goodman [S1] dan Saleh &amp; Teich [S2], tanpa masuk ke algoritma pengolahan sinyal digital.</p>
  <details>
  <summary><h3>A. Gelombang Bidang dan Bilangan Gelombang Transversal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A: gelombang bidang monokromatik (fondasi medan optik dan representasi frekuensi spasial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan gelombang bidang monokromatik pada gelombang bidang dan bilangan gelombang transversal dengan ketelitian numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek gelombang bidang dan bilangan gelombang transversal; ekspresi fx = sin θx / λ; tinjauan λ = 632,8 nm; dampak cos θz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur λ = 632,8 nm mengikuti standar [S2] ([S3]) untuk kajian gelombang bidang dan bilangan gelombang transversal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait gelombang bidang dan bilangan gelombang transversal, terapkan fx = sin θx / λ, lalu evaluasi cos θz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang bidang He-Ne (λ = 632,8 nm) datang pada sudut θx = 10,0° terhadap sumbu z. Frekuensi spasial dihitung sebagai fx = sin(10,0°) / (0,0006328 mm) = 274,4 siklus/mm. Kunci jawaban: 274,4 siklus/mm (periode transversal Λx = 3,64 µm).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi gelombang bidang monokromatik pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi awal menuju 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter λ = 632,8 nm ditafsirkan tanpa memperhatikan cos θz pada konteks gelombang bidang dan bilangan gelombang transversal ([S2]).</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Fourier Dua Dimensi untuk Medan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B: integrasi spektrum spasial U(x,y) ke A(fx,fy) (fondasi medan optik dan representasi frekuensi spasial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan integrasi spektrum spasial U(x,y) ke A(fx,fy) pada transformasi fourier dua dimensi untuk medan kompleks pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar integrasi spektrum spasial U(x,y) ke A(fx,fy); formulasi ∫∫ U(x,y) e^(-i2π(fx x + fy y)) dx dy; batas parameter fx, fy (siklus/mm); kaitan inversi Fourier.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja fx, fy (siklus/mm) mengikuti standar [S3] ([S4]) untuk kajian transformasi fourier dua dimensi untuk medan kompleks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait transformasi fourier dua dimensi untuk medan kompleks, terapkan ∫∫ U(x,y) e^(-i2π(fx x + fy y)) dx dy, lalu evaluasi inversi Fourier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen spektrum spasial fx = 50 siklus/mm diterangi cahaya λ = 532 nm. Sudut propagasi terkait memenuhi sin θx = fx·λ = 50 × 0,000532 = 0,0266, sehingga θx = 1,52°. Kunci jawaban: periode spasial 20,0 µm dan sudut difraksi 1,52°.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke integrasi spektrum spasial U(x,y) ke A(fx,fy) pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 1.A ke 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter fx, fy (siklus/mm) ditafsirkan tanpa memperhatikan inversi Fourier pada konteks transformasi fourier dua dimensi untuk medan kompleks ([S3]).</p>
  </details>
  <details>
  <summary><h3>C. Teorema Pergeseran, Penskalaan, dan Konvolusi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C: sifat linearitas dan konvolusi pada optika linier (fondasi medan optik dan representasi frekuensi spasial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi sifat linearitas dan konvolusi pada optika linier pada teorema pergeseran, penskalaan, dan konvolusi spasial guna perancangan bangku optik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip teorema pergeseran, penskalaan, dan konvolusi spasial; persamaan kerja F{U(x/a,y/b)} = |ab| A(afx,bfy); satuan a, b faktor skala; implikasi teorema Parseval.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci a, b faktor skala mengikuti standar [S4] ([S1]) untuk kajian teorema pergeseran, penskalaan, dan konvolusi spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait teorema pergeseran, penskalaan, dan konvolusi spasial, terapkan F{U(x/a,y/b)} = |ab| A(afx,bfy), lalu evaluasi teorema Parseval.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur celah satu dimensi memiliki lebar w = 0,15 mm. Nol pertama transformasi Fourier sinc(w·fx) terletak pada fx = 1/w = 6,67 siklus/mm. Kunci jawaban: posisi nol pertama fx = 6,67 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada sifat linearitas dan konvolusi pada optika linier pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 1.B ke 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter a, b faktor skala ditafsirkan tanpa memperhatikan teorema Parseval pada konteks teorema pergeseran, penskalaan, dan konvolusi spasial ([S4]).</p>
  </details>
  <details>
  <summary><h3>D. Konsep Sistem Linier Invarian-Pergeseran (LSI) Optik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D: respon impuls h(x,y) dan fungsi alih H(fx,fy) (fondasi medan optik dan representasi frekuensi spasial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi respon impuls h(x,y) dan fungsi alih H(fx,fy) pada konsep sistem linier invarian-pergeseran (lsi) optik memakai pendekatan skalar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian respon impuls h(x,y) dan fungsi alih H(fx,fy); struktur Uo = Ui * h; peran h(x,y) PSF; pengecekan superposisi koheren.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan h(x,y) PSF mengikuti standar [S1] ([S2]) untuk kajian konsep sistem linier invarian-pergeseran (lsi) optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait konsep sistem linier invarian-pergeseran (lsi) optik, terapkan Uo = Ui * h, lalu evaluasi superposisi koheren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur celah satu dimensi memiliki lebar w = 0,20 mm. Nol pertama transformasi Fourier sinc(w·fx) terletak pada fx = 1/w = 5,00 siklus/mm. Kunci jawaban: posisi nol pertama fx = 5,00 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di respon impuls h(x,y) dan fungsi alih H(fx,fy) pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 1.C ke 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter h(x,y) PSF ditafsirkan tanpa memperhatikan superposisi koheren pada konteks konsep sistem linier invarian-pergeseran (lsi) optik ([S1]).</p>
  </details>
  <details>
  <summary><h3>E. Fungsi Khusus: Rect, Circ, Comb, dan Fungsi Dirac</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E: representasi apertur bukaan optik standar (fondasi medan optik dan representasi frekuensi spasial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan representasi apertur bukaan optik standar pada fungsi khusus: rect, circ, comb, dan fungsi dirac untuk verifikasi laboratorium [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi representasi apertur bukaan optik standar; bentuk F{rect(x/w)} = |w| sinc(w fx); makna rect(x/w), circ(r/R); relasi terhadap fungsi Bessel J1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti rect(x/w), circ(r/R) mengikuti standar [S2] ([S3]) untuk kajian fungsi khusus: rect, circ, comb, dan fungsi dirac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait fungsi khusus: rect, circ, comb, dan fungsi dirac, terapkan F{rect(x/w)} = |w| sinc(w fx), lalu evaluasi fungsi Bessel J1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur celah satu dimensi memiliki lebar w = 0,25 mm. Nol pertama transformasi Fourier sinc(w·fx) terletak pada fx = 1/w = 4,00 siklus/mm. Kunci jawaban: posisi nol pertama fx = 4,00 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus representasi apertur bukaan optik standar pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 1.D ke Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter rect(x/w), circ(r/R) ditafsirkan tanpa memperhatikan fungsi Bessel J1 pada konteks fungsi khusus: rect, circ, comb, dan fungsi dirac ([S2]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teori Difraksi Skalar: Huygens-Fresnel dan Rayleigh-Sommerfeld</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan integral difraksi skalar dari persamaan Helmholtz dan kondisi batas Sommerfeld [S1], [S4] untuk menghubungkan distribusi medan di bidang apertur ke bidang pengamatan.</p>
  <details>
  <summary><h3>A. Dari Persamaan Maxwell ke Persamaan Helmholtz Skalar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A: pendekatan skalar untuk media homogen isotropik (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan pendekatan skalar untuk media homogen isotropik pada dari persamaan maxwell ke persamaan helmholtz skalar selaras literatur [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar pendekatan skalar untuk media homogen isotropik; formulasi ∇²U + k²U = 0; batas parameter k = 2π/λ; kaitan asumsi apertur besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis k = 2π/λ mengikuti standar [S3] ([S4]) untuk kajian dari persamaan maxwell ke persamaan helmholtz skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait dari persamaan maxwell ke persamaan helmholtz skalar, terapkan ∇²U + k²U = 0, lalu evaluasi asumsi apertur besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 100,0 µm disinari pada λ = 632,8 nm dan diamati pada z = 10 mm. Bilangan gelombang k = 2π/λ = 9,929 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 158,0. Kunci jawaban: k = 9,929 rad/µm; rasio d/λ = 158,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke pendekatan skalar untuk media homogen isotropik pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 1 menuju 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter k = 2π/λ ditafsirkan tanpa memperhatikan asumsi apertur besar pada konteks dari persamaan maxwell ke persamaan helmholtz skalar ([S3]).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Green dan Integral Difraksi Kirchhoff</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B: formulasi integral permukaan tertutup di sekitar titik pengamatan (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan formulasi integral permukaan tertutup di sekitar titik pengamatan pada teorema green dan integral difraksi kirchhoff memakai pendekatan skalar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip teorema green dan integral difraksi kirchhoff; persamaan kerja U(P) = (1/4π)∬ (U ∂G/∂n - G ∂U/∂n) dS; satuan r01, n satuan; implikasi inkonsistensi syarat batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur r01, n satuan mengikuti standar [S4] ([S1]) untuk kajian teorema green dan integral difraksi kirchhoff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait teorema green dan integral difraksi kirchhoff, terapkan U(P) = (1/4π)∬ (U ∂G/∂n - G ∂U/∂n) dS, lalu evaluasi inkonsistensi syarat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 50,0 µm disinari pada λ = 532,0 nm dan diamati pada z = 20 mm. Bilangan gelombang k = 2π/λ = 11,810 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 94,0. Kunci jawaban: k = 11,810 rad/µm; rasio d/λ = 94,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi formulasi integral permukaan tertutup di sekitar titik pengamatan pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 2.A ke 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter r01, n satuan ditafsirkan tanpa memperhatikan inkonsistensi syarat batas pada konteks teorema green dan integral difraksi kirchhoff ([S4]).</p>
  </details>
  <details>
  <summary><h3>C. Solusi Rayleigh-Sommerfeld Tipe I dan II</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C: penghapusan inkonsistensi syarat batas dengan fungsi Green ganjil (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan penghapusan inkonsistensi syarat batas dengan fungsi Green ganjil pada solusi rayleigh-sommerfeld tipe i dan ii sesuai kerangka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian penghapusan inkonsistensi syarat batas dengan fungsi Green ganjil; struktur U(x,y) = (1/iλ)∬ U(ξ,η) (e^(ikr)/r) cos θ dξ dη; peran G_- = e^(ikr)/r - e^(ikr')/r'; pengecekan faktor kemiringan cos θ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja G_- = e^(ikr)/r - e^(ikr')/r' mengikuti standar [S1] ([S2]) untuk kajian solusi rayleigh-sommerfeld tipe i dan ii.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait solusi rayleigh-sommerfeld tipe i dan ii, terapkan U(x,y) = (1/iλ)∬ U(ξ,η) (e^(ikr)/r) cos θ dξ dη, lalu evaluasi faktor kemiringan cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 20,0 µm disinari pada λ = 632,8 nm dan diamati pada z = 30 mm. Bilangan gelombang k = 2π/λ = 9,929 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 31,6. Kunci jawaban: k = 9,929 rad/µm; rasio d/λ = 31,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke penghapusan inkonsistensi syarat batas dengan fungsi Green ganjil pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 2.B ke 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter G_- = e^(ikr)/r - e^(ikr')/r' ditafsirkan tanpa memperhatikan faktor kemiringan cos θ pada konteks solusi rayleigh-sommerfeld tipe i dan ii ([S1]).</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Huygens-Fresnel sebagai Batas Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D: reduksi Rayleigh-Sommerfeld untuk r ≫ λ (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi reduksi Rayleigh-Sommerfeld untuk r ≫ λ pada prinsip huygens-fresnel sebagai batas jarak jauh mengacu konvensi [S2] dan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi reduksi Rayleigh-Sommerfeld untuk r ≫ λ; bentuk e^(ikr)/r dengan faktor obliquity; makna r ≫ λ; relasi terhadap gelombang sferis sekunder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci r ≫ λ mengikuti standar [S2] ([S3]) untuk kajian prinsip huygens-fresnel sebagai batas jarak jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait prinsip huygens-fresnel sebagai batas jarak jauh, terapkan e^(ikr)/r dengan faktor obliquity, lalu evaluasi gelombang sferis sekunder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 10,0 µm disinari pada λ = 589,0 nm dan diamati pada z = 40 mm. Bilangan gelombang k = 2π/λ = 10,668 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 17,0. Kunci jawaban: k = 10,668 rad/µm; rasio d/λ = 17,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada reduksi Rayleigh-Sommerfeld untuk r ≫ λ pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 2.C ke 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter r ≫ λ ditafsirkan tanpa memperhatikan gelombang sferis sekunder pada konteks prinsip huygens-fresnel sebagai batas jarak jauh ([S2]).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Validitas Teori Kirchhoff dan Rayleigh-Sommerfeld</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E: evaluasi galat pada jarak dekat terhadap λ (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi evaluasi galat pada jarak dekat terhadap λ pada perbandingan validitas teori kirchhoff dan rayleigh-sommerfeld dengan ketelitian numerik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek perbandingan validitas teori kirchhoff dan rayleigh-sommerfeld; ekspresi selisih faktor kemiringan (1+cos θ)/2 vs cos θ; tinjauan z/λ; dampak zona dekat vs jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan z/λ mengikuti standar [S3] ([S4]) untuk kajian perbandingan validitas teori kirchhoff dan rayleigh-sommerfeld.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait perbandingan validitas teori kirchhoff dan rayleigh-sommerfeld, terapkan selisih faktor kemiringan (1+cos θ)/2 vs cos θ, lalu evaluasi zona dekat vs jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 5,0 µm disinari pada λ = 632,8 nm dan diamati pada z = 50 mm. Bilangan gelombang k = 2π/λ = 9,929 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 7,9. Kunci jawaban: k = 9,929 rad/µm; rasio d/λ = 7,9.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di evaluasi galat pada jarak dekat terhadap λ pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 2.D ke 2.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter z/λ ditafsirkan tanpa memperhatikan zona dekat vs jauh pada konteks perbandingan validitas teori kirchhoff dan rayleigh-sommerfeld ([S3]).</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Teori Skalar dan Pengaruh Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.F: indikasi perlunya teori vektor pada bukaan sub-panjang gelombang (teori difraksi skalar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan indikasi perlunya teori vektor pada bukaan sub-panjang gelombang pada keterbatasan teori skalar dan pengaruh polarisasi dalam satuan SI baku [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar indikasi perlunya teori vektor pada bukaan sub-panjang gelombang; formulasi batas validitas skalar; batas parameter d/λ &lt; 1; kaitan transisi ke efek vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti d/λ &lt; 1 mengikuti standar [S4] ([S1]) untuk kajian keterbatasan teori skalar dan pengaruh polarisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait keterbatasan teori skalar dan pengaruh polarisasi, terapkan batas validitas skalar, lalu evaluasi transisi ke efek vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukaan optik berdiameter d = 0,3 µm disinari pada λ = 400,0 nm dan diamati pada z = 60 mm. Bilangan gelombang k = 2π/λ = 15,708 rad/µm, sedangkan rasio bukaan terhadap panjang gelombang adalah d/λ = 0,7. Kunci jawaban: k = 15,708 rad/µm; rasio d/λ = 0,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus indikasi perlunya teori vektor pada bukaan sub-panjang gelombang pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 2.E ke Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter d/λ &lt; 1 ditafsirkan tanpa memperhatikan transisi ke efek vektor pada konteks keterbatasan teori skalar dan pengaruh polarisasi ([S4]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Spektrum Sudut Gelombang Bidang (Angular Spectrum)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode propagasi gelombang berbasis dekomposisi bidang menjadi gelombang bidang miring sesuai Goodman [S1] dan Born &amp; Wolf [S4], termasuk gelombang evanescent.</p>
  <details>
  <summary><h3>A. Dekomposisi Spektrum Sudut di Bidang z = 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A: pemetaan amplitudo bidang ke arah kosinus α, β (spektrum sudut gelombang bidang (angular spectrum)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan pemetaan amplitudo bidang ke arah kosinus α, β pada dekomposisi spektrum sudut di bidang z = 0 sesuai kerangka [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip dekomposisi spektrum sudut di bidang z = 0; persamaan kerja A(fx,fy;0) = F{U(x,y;0)}; satuan α = λfx, β = λfy; implikasi frekuensi spasial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis α = λfx, β = λfy mengikuti standar [S4] ([S1]) untuk kajian dekomposisi spektrum sudut di bidang z = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait dekomposisi spektrum sudut di bidang z = 0, terapkan A(fx,fy;0) = F{U(x,y;0)}, lalu evaluasi frekuensi spasial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 632,8 nm (batas propagasi fc = 1/λ = 1.580,3 siklus/mm), komponen fx = 200,0 siklus/mm memiliki γ = √(1 - (λfx)²) = 0,9920. Kunci jawaban: mode merambat (propagating) dengan cosinus arah γ = 0,9920.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas pemetaan amplitudo bidang ke arah kosinus α, β pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 2 menuju 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter α = λfx, β = λfy ditafsirkan tanpa memperhatikan frekuensi spasial pada konteks dekomposisi spektrum sudut di bidang z = 0 ([S4]).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Alih Ruang Bebas H(fx,fy;z)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B: solusi persamaan Helmholtz di domain frekuensi (spektrum sudut gelombang bidang (angular spectrum)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan solusi persamaan Helmholtz di domain frekuensi pada fungsi alih ruang bebas h(fx,fy;z) berbasis bukti analitis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian solusi persamaan Helmholtz di domain frekuensi; struktur H(fx,fy;z) = exp(i2π z/λ √(1-(λfx)²-(λfy)²)); peran γ = √(1-(λfx)²-(λfy)²); pengecekan fasa propagasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis γ = √(1-(λfx)²-(λfy)²) mengikuti standar [S1] ([S2]) untuk kajian fungsi alih ruang bebas h(fx,fy;z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait fungsi alih ruang bebas h(fx,fy;z), terapkan H(fx,fy;z) = exp(i2π z/λ √(1-(λfx)²-(λfy)²)), lalu evaluasi fasa propagasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 532,0 nm (batas propagasi fc = 1/λ = 1.879,7 siklus/mm), komponen fx = 400,0 siklus/mm memiliki γ = √(1 - (λfx)²) = 0,9771. Kunci jawaban: mode merambat (propagating) dengan cosinus arah γ = 0,9771.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke solusi persamaan Helmholtz di domain frekuensi pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 3.A ke 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter γ = √(1-(λfx)²-(λfy)²) ditafsirkan tanpa memperhatikan fasa propagasi pada konteks fungsi alih ruang bebas h(fx,fy;z) ([S1]).</p>
  </details>
  <details>
  <summary><h3>C. Gelombang Propagasi vs Gelombang Evanescent</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C: batas frekuensi potong fc = 1/λ pada ruang bebas (spektrum sudut gelombang bidang (angular spectrum)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan batas frekuensi potong fc = 1/λ pada ruang bebas pada gelombang propagasi vs gelombang evanescent dengan ketelitian numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi batas frekuensi potong fc = 1/λ pada ruang bebas; bentuk κ = 2π√(fx²+fy²-1/λ²); makna fx² + fy² &gt; 1/λ²; relasi terhadap peluruhan eksponensial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur fx² + fy² &gt; 1/λ² mengikuti standar [S2] ([S3]) untuk kajian gelombang propagasi vs gelombang evanescent.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait gelombang propagasi vs gelombang evanescent, terapkan κ = 2π√(fx²+fy²-1/λ²), lalu evaluasi peluruhan eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 632,8 nm (fc = 1.580,3 siklus/mm), komponen evanescent fx = 1.896,3 siklus/mm mempunyai konstanta peluruhan κ = 2π√(fx²-fc²) = 6,586 rad/µm. Panjang peluruhan amplitudo δ = 1/κ = 151,8 nm. Kunci jawaban: mode evanescent dengan δ = 151,8 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi batas frekuensi potong fc = 1/λ pada ruang bebas pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 3.B ke 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter fx² + fy² &gt; 1/λ² ditafsirkan tanpa memperhatikan peluruhan eksponensial pada konteks gelombang propagasi vs gelombang evanescent ([S2]).</p>
  </details>
  <details>
  <summary><h3>D. Panjang Peluruhan Evanescent dan Batas Resolusi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D: hubungan batas difraksi dengan hilangnya komponen evanescent (spektrum sudut gelombang bidang (angular spectrum)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan hubungan batas difraksi dengan hilangnya komponen evanescent pada panjang peluruhan evanescent dan batas resolusi klasik pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek panjang peluruhan evanescent dan batas resolusi klasik; ekspresi I(z) ∝ exp(-2κz); tinjauan δ = 1/κ; dampak kedalaman penetrasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja δ = 1/κ mengikuti standar [S3] ([S4]) untuk kajian panjang peluruhan evanescent dan batas resolusi klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait panjang peluruhan evanescent dan batas resolusi klasik, terapkan I(z) ∝ exp(-2κz), lalu evaluasi kedalaman penetrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 532,0 nm (fc = 1.879,7 siklus/mm), komponen evanescent fx = 2.255,6 siklus/mm mempunyai konstanta peluruhan κ = 2π√(fx²-fc²) = 7,834 rad/µm. Panjang peluruhan amplitudo δ = 1/κ = 127,6 nm. Kunci jawaban: mode evanescent dengan δ = 127,6 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke hubungan batas difraksi dengan hilangnya komponen evanescent pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 3.C ke 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter δ = 1/κ ditafsirkan tanpa memperhatikan kedalaman penetrasi pada konteks panjang peluruhan evanescent dan batas resolusi klasik ([S3]).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Apertur Terbatas pada Spektrum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E: konvolusi spektrum dengan transformasi Fourier jendela (spektrum sudut gelombang bidang (angular spectrum)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi konvolusi spektrum dengan transformasi Fourier jendela pada pengaruh apertur terbatas pada spektrum sudut guna perancangan bangku optik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar konvolusi spektrum dengan transformasi Fourier jendela; formulasi A_terbatas = A * F{W}; batas parameter W(x,y) jendela; kaitan kebocoran spektral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci W(x,y) jendela mengikuti standar [S4] ([S1]) untuk kajian pengaruh apertur terbatas pada spektrum sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait pengaruh apertur terbatas pada spektrum sudut, terapkan A_terbatas = A * F{W}, lalu evaluasi kebocoran spektral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 632,8 nm (fc = 1.580,3 siklus/mm), komponen evanescent fx = 1.896,3 siklus/mm mempunyai konstanta peluruhan κ = 2π√(fx²-fc²) = 6,586 rad/µm. Panjang peluruhan amplitudo δ = 1/κ = 151,8 nm. Kunci jawaban: mode evanescent dengan δ = 151,8 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada konvolusi spektrum dengan transformasi Fourier jendela pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 3.D ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter W(x,y) jendela ditafsirkan tanpa memperhatikan kebocoran spektral pada konteks pengaruh apertur terbatas pada spektrum sudut ([S4]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Difraksi Fresnel dan Medan Dekat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendekatan paraksial Fresnel [S1], [S3] beserta bilangan Fresnel yang menentukan rezim propagasi optik.</p>
  <details>
  <summary><h3>A. Ekspansi Kuadratik Jarak dan Syarat Fresnel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A: aproksimasi binomial jarak r pada eksponensial fasa (difraksi fresnel dan medan dekat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung aproksimasi binomial jarak r pada eksponensial fasa pada ekspansi kuadratik jarak dan syarat fresnel dalam satuan SI baku [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian aproksimasi binomial jarak r pada eksponensial fasa; struktur r ≈ z + [(x-ξ)²+(y-η)²]/(2z); peran z³ ≫ (π/4λ)[(x-ξ)²+(y-η)²]²_max; pengecekan batas paraksial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama z³ ≫ (π/4λ)[(x-ξ)²+(y-η)²]²_max mengikuti standar [S1] ([S2]) untuk kajian ekspansi kuadratik jarak dan syarat fresnel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait ekspansi kuadratik jarak dan syarat fresnel, terapkan r ≈ z + [(x-ξ)²+(y-η)²]/(2z), lalu evaluasi batas paraksial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur berjari-jari a = 0,50 mm diterangi cahaya λ = 532,0 nm dan diamati pada jarak z = 25 cm. Bilangan Fresnel NF = a²/(λz) = (0,0005)² / (532,0×10⁻⁹ × 0,25) = 1,88. Kunci jawaban: NF = 1,88 (rezim Fresnel).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada aproksimasi binomial jarak r pada eksponensial fasa pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 3 menuju 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter z³ ≫ (π/4λ)[(x-ξ)²+(y-η)²]²_max ditafsirkan tanpa memperhatikan batas paraksial pada konteks ekspansi kuadratik jarak dan syarat fresnel ([S1]).</p>
  </details>
  <details>
  <summary><h3>B. Integral Difraksi Fresnel dalam Bentuk Konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B: penulisan Fresnel sebagai konvolusi dengan kernel fasa kuadratik (difraksi fresnel dan medan dekat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan penulisan Fresnel sebagai konvolusi dengan kernel fasa kuadratik pada integral difraksi fresnel dalam bentuk konvolusi pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi penulisan Fresnel sebagai konvolusi dengan kernel fasa kuadratik; bentuk U(x,y) = U0 * h; makna h(x,y) = (e^(ikz)/(iλz)) e^(iπ(x²+y²)/(λz)); relasi terhadap kernel Fresnel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis h(x,y) = (e^(ikz)/(iλz)) e^(iπ(x²+y²)/(λz)) mengikuti standar [S2] ([S3]) untuk kajian integral difraksi fresnel dalam bentuk konvolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait integral difraksi fresnel dalam bentuk konvolusi, terapkan U(x,y) = U0 * h, lalu evaluasi kernel Fresnel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur berjari-jari a = 1,00 mm diterangi cahaya λ = 632,8 nm dan diamati pada jarak z = 50 cm. Bilangan Fresnel NF = a²/(λz) = (0,0010)² / (632,8×10⁻⁹ × 0,50) = 3,16. Kunci jawaban: NF = 3,16 (rezim Fresnel).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas penulisan Fresnel sebagai konvolusi dengan kernel fasa kuadratik pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 4.A ke 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter h(x,y) = (e^(ikz)/(iλz)) e^(iπ(x²+y²)/(λz)) ditafsirkan tanpa memperhatikan kernel Fresnel pada konteks integral difraksi fresnel dalam bentuk konvolusi ([S2]).</p>
  </details>
  <details>
  <summary><h3>C. Integral Fresnel sebagai Transformasi Fourier Berbobot Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C: faktorisasi fasa kuadratik di luar dan di dalam integral (difraksi fresnel dan medan dekat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan faktorisasi fasa kuadratik di luar dan di dalam integral pada integral fresnel sebagai transformasi fourier berbobot fasa selaras literatur [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek integral fresnel sebagai transformasi fourier berbobot fasa; ekspresi U = (e^(ikz)/(iλz)) e^(iπ(x²+y²)/(λz)) F{U0 e^(iπ(ξ²+η²)/(λz))}; tinjauan fx = x/(λz); dampak penskalaan ruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis fx = x/(λz) mengikuti standar [S3] ([S4]) untuk kajian integral fresnel sebagai transformasi fourier berbobot fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait integral fresnel sebagai transformasi fourier berbobot fasa, terapkan U = (e^(ikz)/(iλz)) e^(iπ(x²+y²)/(λz)) F{U0 e^(iπ(ξ²+η²)/(λz))}, lalu evaluasi penskalaan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur berjari-jari a = 1,50 mm diterangi cahaya λ = 532,0 nm dan diamati pada jarak z = 75 cm. Bilangan Fresnel NF = a²/(λz) = (0,0015)² / (532,0×10⁻⁹ × 0,75) = 5,64. Kunci jawaban: NF = 5,64 (rezim Fresnel).</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke faktorisasi fasa kuadratik di luar dan di dalam integral pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 4.B ke 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter fx = x/(λz) ditafsirkan tanpa memperhatikan penskalaan ruang pada konteks integral fresnel sebagai transformasi fourier berbobot fasa ([S3]).</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Fresnel dan Pengelompokan Rezim Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D: penentuan dominasi pita terang-gelap sumbu berdasarkan NF (difraksi fresnel dan medan dekat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan penentuan dominasi pita terang-gelap sumbu berdasarkan NF pada bilangan fresnel dan pengelompokan rezim difraksi memakai pendekatan skalar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar penentuan dominasi pita terang-gelap sumbu berdasarkan NF; formulasi NF ≫ 1 (geometris), NF ~ 1 (Fresnel), NF ≪ 1 (Fraunhofer); batas parameter NF = a²/(λz); kaitan batas transisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur NF = a²/(λz) mengikuti standar [S4] ([S1]) untuk kajian bilangan fresnel dan pengelompokan rezim difraksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait bilangan fresnel dan pengelompokan rezim difraksi, terapkan NF ≫ 1 (geometris), NF ~ 1 (Fresnel), NF ≪ 1 (Fraunhofer), lalu evaluasi batas transisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur berjari-jari a = 2,00 mm diterangi cahaya λ = 632,8 nm dan diamati pada jarak z = 100 cm. Bilangan Fresnel NF = a²/(λz) = (0,0020)² / (632,8×10⁻⁹ × 1,00) = 6,32. Kunci jawaban: NF = 6,32 (rezim Fresnel).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi penentuan dominasi pita terang-gelap sumbu berdasarkan NF pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 4.C ke 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter NF = a²/(λz) ditafsirkan tanpa memperhatikan batas transisi pada konteks bilangan fresnel dan pengelompokan rezim difraksi ([S4]).</p>
  </details>
  <details>
  <summary><h3>E. Difraksi Fresnel pada Celah Lurus dan Tepi Tajam</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E: struktur pinggiran tepi menggunakan integral Fresnel C dan S (difraksi fresnel dan medan dekat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan struktur pinggiran tepi menggunakan integral Fresnel C dan S pada difraksi fresnel pada celah lurus dan tepi tajam sesuai kerangka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip difraksi fresnel pada celah lurus dan tepi tajam; persamaan kerja C(u), S(u); satuan u = ξ√(2/(λz)); implikasi spiral Cornu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja u = ξ√(2/(λz)) mengikuti standar [S1] ([S2]) untuk kajian difraksi fresnel pada celah lurus dan tepi tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait difraksi fresnel pada celah lurus dan tepi tajam, terapkan C(u), S(u), lalu evaluasi spiral Cornu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur berjari-jari a = 2,50 mm diterangi cahaya λ = 632,8 nm dan diamati pada jarak z = 125 cm. Bilangan Fresnel NF = a²/(λz) = (0,0025)² / (632,8×10⁻⁹ × 1,25) = 7,90. Kunci jawaban: NF = 7,90 (rezim Fresnel).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke struktur pinggiran tepi menggunakan integral Fresnel C dan S pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 4.D ke Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter u = ξ√(2/(λz)) ditafsirkan tanpa memperhatikan spiral Cornu pada konteks difraksi fresnel pada celah lurus dan tepi tajam ([S1]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Difraksi Fraunhofer dan Medan Jauh</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan transisi ke rezim medan jauh Fraunhofer ketika suku fasa kuadratik di dalam integral Fresnel dapat diabaikan [S1], [S3], [S4].</p>
  <details>
  <summary><h3>A. Syarat Fraunhofer dan Jarak Medan Jauh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A: kriteria fasa kuadratik π(ξ²+η²)max/(λz) ≪ 1 (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi kriteria fasa kuadratik π(ξ²+η²)max/(λz) ≪ 1 pada syarat fraunhofer dan jarak medan jauh selaras literatur [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kriteria fasa kuadratik π(ξ²+η²)max/(λz) ≪ 1; bentuk U(x,y) ∝ F{U0}|_{fx=x/(λz)}; makna zF = 2D²/λ; relasi terhadap jarak minimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif zF = 2D²/λ mengikuti standar [S2] ([S3]) untuk kajian syarat fraunhofer dan jarak medan jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait syarat fraunhofer dan jarak medan jauh, terapkan U(x,y) ∝ F{U0}|_{fx=x/(λz)}, lalu evaluasi jarak minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi amplitudo berperiode d = 10,0 µm disinari normal pada λ = 632,8 nm. Sudut orde difraksi pertama θ1 = arcsin(λ/d) = 3,63°. Kunci jawaban: θ1 = 3,63°.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada kriteria fasa kuadratik π(ξ²+η²)max/(λz) ≪ 1 pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 4 menuju 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter zF = 2D²/λ ditafsirkan tanpa memperhatikan jarak minimum pada konteks syarat fraunhofer dan jarak medan jauh ([S2]).</p>
  </details>
  <details>
  <summary><h3>B. Pola Difraksi Celah Tunggal Persegi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B: evaluasi fungsi sinc dan posisi minimum gelap (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung evaluasi fungsi sinc dan posisi minimum gelap pada pola difraksi celah tunggal persegi panjang untuk verifikasi laboratorium [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pola difraksi celah tunggal persegi panjang; ekspresi I = I0 sinc²(wx/(λz)); tinjauan w lebar celah; dampak lebar lobus utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama w lebar celah mengikuti standar [S3] ([S4]) untuk kajian pola difraksi celah tunggal persegi panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait pola difraksi celah tunggal persegi panjang, terapkan I = I0 sinc²(wx/(λz)), lalu evaluasi lebar lobus utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi amplitudo berperiode d = 20,0 µm disinari normal pada λ = 532,0 nm. Sudut orde difraksi pertama θ1 = arcsin(λ/d) = 1,52°. Kunci jawaban: θ1 = 1,52°.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada evaluasi fungsi sinc dan posisi minimum gelap pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 5.A ke 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter w lebar celah ditafsirkan tanpa memperhatikan lebar lobus utama pada konteks pola difraksi celah tunggal persegi panjang ([S3]).</p>
  </details>
  <details>
  <summary><h3>C. Pola Difraksi Apertur Lingkaran dan Cakram Airy</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C: distribusi Bessel order satu dan kriteria Rayleigh (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan distribusi Bessel order satu dan kriteria Rayleigh pada pola difraksi apertur lingkaran dan cakram airy sesuai kerangka [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar distribusi Bessel order satu dan kriteria Rayleigh; formulasi I = I0 [2 J1(πDr/(λz))/(πDr/(λz))]²; batas parameter D diameter apertur; kaitan sudut minimum 1,22 λ/D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis D diameter apertur mengikuti standar [S4] ([S1]) untuk kajian pola difraksi apertur lingkaran dan cakram airy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait pola difraksi apertur lingkaran dan cakram airy, terapkan I = I0 [2 J1(πDr/(λz))/(πDr/(λz))]², lalu evaluasi sudut minimum 1,22 λ/D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apertur lingkaran berdiameter D = 5,0 mm diterangi λ = 550 nm pada jarak medan jauh z = 0,5 m. Jari-jari cakram Airy pertama r1 = 1,22·λ·z/D = 67,10 µm. Kunci jawaban: jari-jari cakram Airy r1 = 67,10 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas distribusi Bessel order satu dan kriteria Rayleigh pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 5.B ke 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter D diameter apertur ditafsirkan tanpa memperhatikan sudut minimum 1,22 λ/D pada konteks pola difraksi apertur lingkaran dan cakram airy ([S4]).</p>
  </details>
  <details>
  <summary><h3>D. Pola Difraksi Celah Ganda dan Kisi Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D: interferensi banyak celah dan orde difraksi utama (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan interferensi banyak celah dan orde difraksi utama pada pola difraksi celah ganda dan kisi amplitudo berbasis bukti analitis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pola difraksi celah ganda dan kisi amplitudo; persamaan kerja d sin θ = mλ; satuan d periode kisi; implikasi selubung difraksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis d periode kisi mengikuti standar [S1] ([S2]) untuk kajian pola difraksi celah ganda dan kisi amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait pola difraksi celah ganda dan kisi amplitudo, terapkan d sin θ = mλ, lalu evaluasi selubung difraksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi amplitudo berperiode d = 40,0 µm disinari normal pada λ = 632,8 nm. Sudut orde difraksi pertama θ1 = arcsin(λ/d) = 0,91°. Kunci jawaban: θ1 = 0,91°.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke interferensi banyak celah dan orde difraksi utama pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 5.C ke 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter d periode kisi ditafsirkan tanpa memperhatikan selubung difraksi pada konteks pola difraksi celah ganda dan kisi amplitudo ([S1]).</p>
  </details>
  <details>
  <summary><h3>E. Kisi Fasa Sinusoidal dan Efisiensi Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E: ekspansi Jacobi-Anger untuk modulasi fasa murni (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan ekspansi Jacobi-Anger untuk modulasi fasa murni pada kisi fasa sinusoidal dan efisiensi difraksi dengan ketelitian numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian ekspansi Jacobi-Anger untuk modulasi fasa murni; struktur η_q = Jq²(m/2); peran m indeks modulasi; pengecekan energi orde nol dan ±1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur m indeks modulasi mengikuti standar [S2] ([S3]) untuk kajian kisi fasa sinusoidal dan efisiensi difraksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait kisi fasa sinusoidal dan efisiensi difraksi, terapkan η_q = Jq²(m/2), lalu evaluasi energi orde nol dan ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi amplitudo berperiode d = 50,0 µm disinari normal pada λ = 532,0 nm. Sudut orde difraksi pertama θ1 = arcsin(λ/d) = 0,61°. Kunci jawaban: θ1 = 0,61°.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi ekspansi Jacobi-Anger untuk modulasi fasa murni pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 5.D ke 5.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter m indeks modulasi ditafsirkan tanpa memperhatikan energi orde nol dan ±1 pada konteks kisi fasa sinusoidal dan efisiensi difraksi ([S2]).</p>
  </details>
  <details>
  <summary><h3>F. Teorema Babinet dalam Difraksi Medan Jauh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.F: hubungan pola difraksi apertur komplementer di luar sumbu (difraksi fraunhofer dan medan jauh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan hubungan pola difraksi apertur komplementer di luar sumbu pada teorema babinet dalam difraksi medan jauh pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi hubungan pola difraksi apertur komplementer di luar sumbu; bentuk I1(fx,fy) = I2(fx,fy) untuk fx,fy ≠ 0; makna U1 + U2 = U0; relasi terhadap konservasi energi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja U1 + U2 = U0 mengikuti standar [S3] ([S4]) untuk kajian teorema babinet dalam difraksi medan jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait teorema babinet dalam difraksi medan jauh, terapkan I1(fx,fy) = I2(fx,fy) untuk fx,fy ≠ 0, lalu evaluasi konservasi energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi amplitudo berperiode d = 60,0 µm disinari normal pada λ = 632,8 nm. Sudut orde difraksi pertama θ1 = arcsin(λ/d) = 0,60°. Kunci jawaban: θ1 = 0,60°.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke hubungan pola difraksi apertur komplementer di luar sumbu pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 5.E ke Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter U1 + U2 = U0 ditafsirkan tanpa memperhatikan konservasi energi pada konteks teorema babinet dalam difraksi medan jauh ([S3]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Lensa Tipis sebagai Transformator Fasa Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan transmisi lensa tipis sferis sebagai fungsi transmitansi fasa kuadratik paraksial dalam kerangka optika gelombang [S1], [S2].</p>
  <details>
  <summary><h3>A. Fungsi Transmitansi Fasa Lensa Tipis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A: selisih lintasan optik Δ(x,y) pada kelengkungan R1 dan R2 (lensa tipis sebagai transformator fasa kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis selisih lintasan optik Δ(x,y) pada kelengkungan R1 dan R2 pada fungsi transmitansi fasa lensa tipis mengacu konvensi [S3] dan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek fungsi transmitansi fasa lensa tipis; ekspresi tL(x,y) = exp(-iπ(x²+y²)/(λf)); tinjauan f panjang fokus; dampak persamaan pembuat lensa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan f panjang fokus mengikuti standar [S3] ([S4]) untuk kajian fungsi transmitansi fasa lensa tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait fungsi transmitansi fasa lensa tipis, terapkan tL(x,y) = exp(-iπ(x²+y²)/(λf)), lalu evaluasi persamaan pembuat lensa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lensa tipis berfokus f = 100 mm pada λ = 532,0 nm dievaluasi di jari-jari r = 5,0 mm. Besaran fasa kuadratik |φ(r)| = πr²/(λf) = 1.476,3 rad (235,0 siklus). Kunci jawaban: |φ| = 1.476,3 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup selisih lintasan optik Δ(x,y) pada kelengkungan R1 dan R2 pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 5 menuju 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter f panjang fokus ditafsirkan tanpa memperhatikan persamaan pembuat lensa pada konteks fungsi transmitansi fasa lensa tipis ([S3]).</p>
  </details>
  <details>
  <summary><h3>B. Tanda Fasa pada Lensa Cembung dan Cekung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B: konvensi tanda konvergen (+) versus divergen (-) (lensa tipis sebagai transformator fasa kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi konvensi tanda konvergen (+) versus divergen (-) pada tanda fasa pada lensa cembung dan cekung berbasis bukti analitis [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar konvensi tanda konvergen (+) versus divergen (-); formulasi exp(∓ i k (x²+y²)/(2|f|)); batas parameter f &gt; 0 vs f &lt; 0; kaitan kelengkungan muka gelombang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif f &gt; 0 vs f &lt; 0 mengikuti standar [S4] ([S1]) untuk kajian tanda fasa pada lensa cembung dan cekung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait tanda fasa pada lensa cembung dan cekung, terapkan exp(∓ i k (x²+y²)/(2|f|)), lalu evaluasi kelengkungan muka gelombang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lensa tipis berfokus f = 200 mm pada λ = 632,8 nm dievaluasi di jari-jari r = 5,0 mm. Besaran fasa kuadratik |φ(r)| = πr²/(λf) = 620,6 rad (98,8 siklus). Kunci jawaban: |φ| = 620,6 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada konvensi tanda konvergen (+) versus divergen (-) pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 6.A ke 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter f &gt; 0 vs f &lt; 0 ditafsirkan tanpa memperhatikan kelengkungan muka gelombang pada konteks tanda fasa pada lensa cembung dan cekung ([S4]).</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Pupil Lensa Terbatas dan Efek Vignetting</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C: pengalian transmitansi fasa dengan jendela biner P(x,y) (lensa tipis sebagai transformator fasa kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung pengalian transmitansi fasa dengan jendela biner P(x,y) pada fungsi pupil lensa terbatas dan efek vignetting dalam satuan SI baku [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip fungsi pupil lensa terbatas dan efek vignetting; persamaan kerja t_eff = P(x,y) tL(x,y); satuan P(x,y) pupil; implikasi pemotongan sinar miring.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama P(x,y) pupil mengikuti standar [S1] ([S2]) untuk kajian fungsi pupil lensa terbatas dan efek vignetting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait fungsi pupil lensa terbatas dan efek vignetting, terapkan t_eff = P(x,y) tL(x,y), lalu evaluasi pemotongan sinar miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lensa tipis berfokus f = 300 mm pada λ = 532,0 nm dievaluasi di jari-jari r = 5,0 mm. Besaran fasa kuadratik |φ(r)| = πr²/(λf) = 492,1 rad (78,3 siklus). Kunci jawaban: |φ| = 492,1 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada pengalian transmitansi fasa dengan jendela biner P(x,y) pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 6.B ke 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter P(x,y) pupil ditafsirkan tanpa memperhatikan pemotongan sinar miring pada konteks fungsi pupil lensa terbatas dan efek vignetting ([S1]).</p>
  </details>
  <details>
  <summary><h3>D. Propagasi Sinar Gauss melalui Lensa Tipis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D: transformasi jari-jari pinggang w0 dan parameter q (lensa tipis sebagai transformator fasa kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan transformasi jari-jari pinggang w0 dan parameter q pada propagasi sinar gauss melalui lensa tipis pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian transformasi jari-jari pinggang w0 dan parameter q; struktur 1/q' = 1/q - 1/f; peran q(z) = z + i zR; pengecekan fokus efektif Gauss.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis q(z) = z + i zR mengikuti standar [S2] ([S3]) untuk kajian propagasi sinar gauss melalui lensa tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait propagasi sinar gauss melalui lensa tipis, terapkan 1/q' = 1/q - 1/f, lalu evaluasi fokus efektif Gauss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lensa tipis berfokus f = 400 mm pada λ = 632,8 nm dievaluasi di jari-jari r = 5,0 mm. Besaran fasa kuadratik |φ(r)| = πr²/(λf) = 310,3 rad (49,4 siklus). Kunci jawaban: |φ| = 310,3 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas transformasi jari-jari pinggang w0 dan parameter q pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 6.C ke 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter q(z) = z + i zR ditafsirkan tanpa memperhatikan fokus efektif Gauss pada konteks propagasi sinar gauss melalui lensa tipis ([S2]).</p>
  </details>
  <details>
  <summary><h3>E. Deviasi Paraksial dan Aberasi Sferis Tingkat Keempat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E: suku fase tambahan O((x²+y²)²) dari ekspansi tepat (lensa tipis sebagai transformator fasa kuadratik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan suku fase tambahan O((x²+y²)²) dari ekspansi tepat pada deviasi paraksial dan aberasi sferis tingkat keempat selaras literatur [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi suku fase tambahan O((x²+y²)²) dari ekspansi tepat; bentuk Δφ_ab = k W040 (r/R)⁴; makna W040; relasi terhadap batas keakuratan lensa tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis W040 mengikuti standar [S3] ([S4]) untuk kajian deviasi paraksial dan aberasi sferis tingkat keempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait deviasi paraksial dan aberasi sferis tingkat keempat, terapkan Δφ_ab = k W040 (r/R)⁴, lalu evaluasi batas keakuratan lensa tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lensa tipis berfokus f = 500 mm pada λ = 532,0 nm dievaluasi di jari-jari r = 5,0 mm. Besaran fasa kuadratik |φ(r)| = πr²/(λf) = 295,3 rad (47,0 siklus). Kunci jawaban: |φ| = 295,3 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke suku fase tambahan O((x²+y²)²) dari ekspansi tepat pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 6.D ke Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter W040 ditafsirkan tanpa memperhatikan batas keakuratan lensa tipis pada konteks deviasi paraksial dan aberasi sferis tingkat keempat ([S3]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bidang Fokus Belakang sebagai Bidang Fourier</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara analitis bahwa distribusi medan pada bidang fokus belakang lensa merupakan transformasi Fourier spasial dari medan objek [S1], [S2].</p>
  <details>
  <summary><h3>A. Geometri Objek Tepat di Depan Lensa (d = 0)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A: penghapusan faktor kuadratik masukan sehingga menyisakan fasa keluar (bidang fokus belakang sebagai bidang fourier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan penghapusan faktor kuadratik masukan sehingga menyisakan fasa keluar pada geometri objek tepat di depan lensa (d = 0) dalam satuan SI baku [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar penghapusan faktor kuadratik masukan sehingga menyisakan fasa keluar; formulasi U(xf,yf) = (e^(ikf)/(iλf)) e^(iπ(xf²+yf²)/(λf)) F{U0}; batas parameter d = 0, z = f; kaitan skala frekuensi fx = xf/(λf).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti d = 0, z = f mengikuti standar [S4] ([S1]) untuk kajian geometri objek tepat di depan lensa (d = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait geometri objek tepat di depan lensa (d = 0), terapkan U(xf,yf) = (e^(ikf)/(iλf)) e^(iπ(xf²+yf²)/(λf)) F{U0}, lalu evaluasi skala frekuensi fx = xf/(λf).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 20 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 1,898 mm dari sumbu optik. Kunci jawaban: xf = 1,898 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus penghapusan faktor kuadratik masukan sehingga menyisakan fasa keluar pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 6 menuju 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter d = 0, z = f ditafsirkan tanpa memperhatikan skala frekuensi fx = xf/(λf) pada konteks geometri objek tepat di depan lensa (d = 0) ([S4]).</p>
  </details>
  <details>
  <summary><h3>B. Geometri Objek pada Jarak d dari Lensa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B: munculnya faktor fasa kuadratik (1 - d/f) di bidang Fourier (bidang fokus belakang sebagai bidang fourier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis munculnya faktor fasa kuadratik (1 - d/f) di bidang Fourier pada geometri objek pada jarak d dari lensa guna perancangan bangku optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip geometri objek pada jarak d dari lensa; persamaan kerja faktor exp(iπ(1-d/f)(xf²+yf²)/(λf)); satuan d ≠ f; implikasi invariansi intensitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan d ≠ f mengikuti standar [S1] ([S2]) untuk kajian geometri objek pada jarak d dari lensa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait geometri objek pada jarak d dari lensa, terapkan faktor exp(iπ(1-d/f)(xf²+yf²)/(λf)), lalu evaluasi invariansi intensitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 40 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 4,256 mm dari sumbu optik. Kunci jawaban: xf = 4,256 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup munculnya faktor fasa kuadratik (1 - d/f) di bidang Fourier pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 7.A ke 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter d ≠ f ditafsirkan tanpa memperhatikan invariansi intensitas pada konteks geometri objek pada jarak d dari lensa ([S1]).</p>
  </details>
  <details>
  <summary><h3>C. Geometri d = f: Transformasi Fourier Tepat Tanpa Fasa Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C: hilangnya faktor fasa kuadratik saat objek di bidang fokus depan (bidang fokus belakang sebagai bidang fourier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi hilangnya faktor fasa kuadratik saat objek di bidang fokus depan pada geometri d = f: transformasi fourier tepat tanpa fasa kuadratik selaras literatur [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian hilangnya faktor fasa kuadratik saat objek di bidang fokus depan; struktur U(xf,yf) = (1/(iλf)) F{U0(x,y)}; peran d = f; pengecekan sistem 2f simetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif d = f mengikuti standar [S2] ([S3]) untuk kajian geometri d = f: transformasi fourier tepat tanpa fasa kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait geometri d = f: transformasi fourier tepat tanpa fasa kuadratik, terapkan U(xf,yf) = (1/(iλf)) F{U0(x,y)}, lalu evaluasi sistem 2f simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 60 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 9,492 mm dari sumbu optik. Kunci jawaban: xf = 9,492 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada hilangnya faktor fasa kuadratik saat objek di bidang fokus depan pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 7.B ke 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter d = f ditafsirkan tanpa memperhatikan sistem 2f simetris pada konteks geometri d = f: transformasi fourier tepat tanpa fasa kuadratik ([S2]).</p>
  </details>
  <details>
  <summary><h3>D. Penskalaan Fisik Frekuensi Spasial pada Bidang Fourier</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D: konversi posisi detektor (mm) menjadi frekuensi spasial (lp/mm) (bidang fokus belakang sebagai bidang fourier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung konversi posisi detektor (mm) menjadi frekuensi spasial (lp/mm) pada penskalaan fisik frekuensi spasial pada bidang fourier untuk verifikasi laboratorium [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi konversi posisi detektor (mm) menjadi frekuensi spasial (lp/mm); bentuk Δfx = Δxf / (λ f); makna xf = λ f fx; relasi terhadap pengaruh panjang fokus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama xf = λ f fx mengikuti standar [S3] ([S4]) untuk kajian penskalaan fisik frekuensi spasial pada bidang fourier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait penskalaan fisik frekuensi spasial pada bidang fourier, terapkan Δfx = Δxf / (λ f), lalu evaluasi pengaruh panjang fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 80 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 7,594 mm dari sumbu optik. Kunci jawaban: xf = 7,594 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada konversi posisi detektor (mm) menjadi frekuensi spasial (lp/mm) pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 7.C ke 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter xf = λ f fx ditafsirkan tanpa memperhatikan pengaruh panjang fokus pada konteks penskalaan fisik frekuensi spasial pada bidang fourier ([S3]).</p>
  </details>
  <details>
  <summary><h3>E. Efek Jarak Objek terhadap Batas Lebar Apertur (Vignetting)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E: pembatasan komponen frekuensi tinggi ketika d > 0 (bidang fokus belakang sebagai bidang fourier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan pembatasan komponen frekuensi tinggi ketika d > 0 pada efek jarak objek terhadap batas lebar apertur (vignetting) sesuai kerangka [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek efek jarak objek terhadap batas lebar apertur (vignetting); ekspresi fx_max ≈ (R - r_obj)/(λ d); tinjauan R pupil lensa; dampak aturan pemilihan d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis R pupil lensa mengikuti standar [S4] ([S1]) untuk kajian efek jarak objek terhadap batas lebar apertur (vignetting).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait efek jarak objek terhadap batas lebar apertur (vignetting), terapkan fx_max ≈ (R - r_obj)/(λ d), lalu evaluasi aturan pemilihan d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 100 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 10,640 mm dari sumbu optik. Kunci jawaban: xf = 10,640 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas pembatasan komponen frekuensi tinggi ketika d > 0 pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 7.D ke Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter R pupil lensa ditafsirkan tanpa memperhatikan aturan pemilihan d pada konteks efek jarak objek terhadap batas lebar apertur (vignetting) ([S4]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Arsitektur Sistem 4f untuk Pemrosesan Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan rancangan kaskade dua lensa transformasi Fourier (konfigurasi 4f) yang menjadi tulang punggung pemfilteran spasial koheren [S1], [S2].</p>
  <details>
  <summary><h3>A. Tata Letak 4f Simetris dengan Dua Lensa Identik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A: urutan jarak f–L1–f–Filter–f–L2–f untuk inversi spasial (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi urutan jarak f–L1–f–Filter–f–L2–f untuk inversi spasial pada tata letak 4f simetris dengan dua lensa identik memakai pendekatan skalar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip tata letak 4f simetris dengan dua lensa identik; persamaan kerja Uo(x,y) = -Ui(-x,-y) * h(x,y); satuan f1 = f2 = f; implikasi pembalikan sumbu koordinat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan f1 = f2 = f mengikuti standar [S1] ([S2]) untuk kajian tata letak 4f simetris dengan dua lensa identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait tata letak 4f simetris dengan dua lensa identik, terapkan Uo(x,y) = -Ui(-x,-y) * h(x,y), lalu evaluasi pembalikan sumbu koordinat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 20 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 1,596 mm dari sumbu optik. Kunci jawaban: xf = 1,596 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di urutan jarak f–L1–f–Filter–f–L2–f untuk inversi spasial pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 7 menuju 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter f1 = f2 = f ditafsirkan tanpa memperhatikan pembalikan sumbu koordinat pada konteks tata letak 4f simetris dengan dua lensa identik ([S1]).</p>
  </details>
  <details>
  <summary><h3>B. Sistem 4f Asimetris dan Pembesaran Optik M = -f2/f1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B: skala ulang citra keluaran melalui rasio panjang fokus (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan skala ulang citra keluaran melalui rasio panjang fokus pada sistem 4f asimetris dan pembesaran optik m = -f2/f1 untuk verifikasi laboratorium [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian skala ulang citra keluaran melalui rasio panjang fokus; struktur Uo(x,y) ∝ Ui(-x/M,-y/M); peran M = -f2/f1; pengecekan perbesaran lateral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti M = -f2/f1 mengikuti standar [S2] ([S3]) untuk kajian sistem 4f asimetris dan pembesaran optik m = -f2/f1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait sistem 4f asimetris dan pembesaran optik m = -f2/f1, terapkan Uo(x,y) ∝ Ui(-x/M,-y/M), lalu evaluasi perbesaran lateral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 40 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 5,062 mm dari sumbu optik. Kunci jawaban: xf = 5,062 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus skala ulang citra keluaran melalui rasio panjang fokus pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 8.A ke 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter M = -f2/f1 ditafsirkan tanpa memperhatikan perbesaran lateral pada konteks sistem 4f asimetris dan pembesaran optik m = -f2/f1 ([S2]).</p>
  </details>
  <details>
  <summary><h3>C. Penjajaran Aksial dan Sensitivitas Pergeseran Bidang Filter</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C: toleransi defokus Δz terhadap pergeseran fasa kuadratik (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis toleransi defokus Δz terhadap pergeseran fasa kuadratik pada penjajaran aksial dan sensitivitas pergeseran bidang filter mengacu konvensi [S3] dan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi toleransi defokus Δz terhadap pergeseran fasa kuadratik; bentuk Δφ_err = π λ Δz (fx² + fy²); makna Δz; relasi terhadap kedalaman fokus Fourier.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan Δz mengikuti standar [S3] ([S4]) untuk kajian penjajaran aksial dan sensitivitas pergeseran bidang filter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait penjajaran aksial dan sensitivitas pergeseran bidang filter, terapkan Δφ_err = π λ Δz (fx² + fy²), lalu evaluasi kedalaman fokus Fourier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 60 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 7,980 mm dari sumbu optik. Kunci jawaban: xf = 7,980 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup toleransi defokus Δz terhadap pergeseran fasa kuadratik pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 8.B ke 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter Δz ditafsirkan tanpa memperhatikan kedalaman fokus Fourier pada konteks penjajaran aksial dan sensitivitas pergeseran bidang filter ([S3]).</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Ukuran Bidang Fourier dan Apertur Lensa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D: kapasitas ruang-lebar pita (Space-Bandwidth Product) (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi kapasitas ruang-lebar pita (Space-Bandwidth Product) pada keterbatasan ukuran bidang fourier dan apertur lensa berbasis bukti analitis [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek keterbatasan ukuran bidang fourier dan apertur lensa; ekspresi fx_max = D/(2λf); tinjauan SBP = L_obj · 2 fx_max; dampak kapasitas informasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif SBP = L_obj · 2 fx_max mengikuti standar [S4] ([S1]) untuk kajian keterbatasan ukuran bidang fourier dan apertur lensa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait keterbatasan ukuran bidang fourier dan apertur lensa, terapkan fx_max = D/(2λf), lalu evaluasi kapasitas informasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 80 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 7,594 mm dari sumbu optik. Kunci jawaban: xf = 7,594 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada kapasitas ruang-lebar pita (Space-Bandwidth Product) pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 8.C ke 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter SBP = L_obj · 2 fx_max ditafsirkan tanpa memperhatikan kapasitas informasi pada konteks keterbatasan ukuran bidang fourier dan apertur lensa ([S4]).</p>
  </details>
  <details>
  <summary><h3>E. Konfigurasi Iluminasi Kolimasi dan Koherensi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E: peran spatial pinhole filter dalam membentuk gelombang bidang bersih (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung peran spatial pinhole filter dalam membentuk gelombang bidang bersih pada konfigurasi iluminasi kolimasi dan koherensi spasial dalam satuan SI baku [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar peran spatial pinhole filter dalam membentuk gelombang bidang bersih; formulasi d_pinhole ≈ 2,44 λ f_obj / D; batas parameter d_pinhole, f_obj, D; kaitan ukuran lubang jarum dan kolimasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama d_pinhole, f_obj, D mengikuti standar [S1] ([S2]) untuk kajian konfigurasi iluminasi kolimasi dan koherensi spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait konfigurasi iluminasi kolimasi dan koherensi spasial, terapkan d_pinhole ≈ 2,44 λ f_obj / D, lalu evaluasi ukuran lubang jarum dan kolimasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 100 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 12,656 mm dari sumbu optik. Kunci jawaban: xf = 12,656 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada peran spatial pinhole filter dalam membentuk gelombang bidang bersih pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 8.D ke 8.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter d_pinhole, f_obj, D ditafsirkan tanpa memperhatikan ukuran lubang jarum dan kolimasi pada konteks konfigurasi iluminasi kolimasi dan koherensi spasial ([S1]).</p>
  </details>
  <details>
  <summary><h3>F. Stabilitas Mekanis dan Reduksi Refleksi Internal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.F: lapisan anti-refleksi dan manajemen hantu optik di bidang Fourier (arsitektur sistem 4f untuk pemrosesan optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan lapisan anti-refleksi dan manajemen hantu optik di bidang Fourier pada stabilitas mekanis dan reduksi refleksi internal pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip stabilitas mekanis dan reduksi refleksi internal; persamaan kerja rasio sinyal-terhadap-derau optik; satuan R &lt; 0,5%; implikasi kebersihan bidang filter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis R &lt; 0,5% mengikuti standar [S2] ([S3]) untuk kajian stabilitas mekanis dan reduksi refleksi internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait stabilitas mekanis dan reduksi refleksi internal, terapkan rasio sinyal-terhadap-derau optik, lalu evaluasi kebersihan bidang filter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 120 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 15,960 mm dari sumbu optik. Kunci jawaban: xf = 15,960 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas lapisan anti-refleksi dan manajemen hantu optik di bidang Fourier pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 8.E ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter R &lt; 0,5% ditafsirkan tanpa memperhatikan kebersihan bidang filter pada konteks stabilitas mekanis dan reduksi refleksi internal ([S2]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Prinsip Dasar Spatial Filtering dan Fungsi Alih</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana topeng amplitudo atau fasa di bidang Fourier memodifikasi spektrum frekuensi spasial objek secara selektif [S1], [S3].</p>
  <details>
  <summary><h3>A. Hubungan Fungsi Alih H(fx,fy) dan Masker Filter tF(xf,yf)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A: pemetaan langsung posisi fisik masker ke respon frekuensi (prinsip dasar spatial filtering dan fungsi alih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi pemetaan langsung posisi fisik masker ke respon frekuensi pada hubungan fungsi alih h(fx,fy) dan masker filter tf(xf,yf) mengacu konvensi [S2] dan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian pemetaan langsung posisi fisik masker ke respon frekuensi; struktur Uo = F⁻¹{H · F{Ui}}; peran H(fx,fy) = tF(λf fx, λf fy); pengecekan sintesis filter analog.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci H(fx,fy) = tF(λf fx, λf fy) mengikuti standar [S2] ([S3]) untuk kajian hubungan fungsi alih h(fx,fy) dan masker filter tf(xf,yf).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait hubungan fungsi alih h(fx,fy) dan masker filter tf(xf,yf), terapkan Uo = F⁻¹{H · F{Ui}}, lalu evaluasi sintesis filter analog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 20 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 1,898 mm dari sumbu optik. Kunci jawaban: xf = 1,898 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada pemetaan langsung posisi fisik masker ke respon frekuensi pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 8 menuju 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter H(fx,fy) = tF(λf fx, λf fy) ditafsirkan tanpa memperhatikan sintesis filter analog pada konteks hubungan fungsi alih h(fx,fy) dan masker filter tf(xf,yf) ([S2]).</p>
  </details>
  <details>
  <summary><h3>B. Filter Amplitudo Biner: Stop dan Celah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B: realisasi masker gelap/terang menggunakan logam terukir atau pelat film (prinsip dasar spatial filtering dan fungsi alih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi realisasi masker gelap/terang menggunakan logam terukir atau pelat film pada filter amplitudo biner: stop dan celah dengan ketelitian numerik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi realisasi masker gelap/terang menggunakan logam terukir atau pelat film; bentuk atenuasi komponen tertentu; makna tF ∈ {0, 1}; relasi terhadap ketajaman tepi potongan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan tF ∈ {0, 1} mengikuti standar [S3] ([S4]) untuk kajian filter amplitudo biner: stop dan celah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait filter amplitudo biner: stop dan celah, terapkan atenuasi komponen tertentu, lalu evaluasi ketajaman tepi potongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 40 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 4,256 mm dari sumbu optik. Kunci jawaban: xf = 4,256 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di realisasi masker gelap/terang menggunakan logam terukir atau pelat film pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 9.A ke 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter tF ∈ {0, 1} ditafsirkan tanpa memperhatikan ketajaman tepi potongan pada konteks filter amplitudo biner: stop dan celah ([S3]).</p>
  </details>
  <details>
  <summary><h3>C. Filter Fasa Murni dan Kombinasi Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C: manipulasi fasa tanpa membuang energi optik total (prinsip dasar spatial filtering dan fungsi alih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan manipulasi fasa tanpa membuang energi optik total pada filter fasa murni dan kombinasi kompleks dalam satuan SI baku [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek filter fasa murni dan kombinasi kompleks; ekspresi transmisi daya 100%; tinjauan tF = exp(iφ(fx,fy)); dampak modulasi fasa terarah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti tF = exp(iφ(fx,fy)) mengikuti standar [S4] ([S1]) untuk kajian filter fasa murni dan kombinasi kompleks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait filter fasa murni dan kombinasi kompleks, terapkan transmisi daya 100%, lalu evaluasi modulasi fasa terarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 60 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 9,492 mm dari sumbu optik. Kunci jawaban: xf = 9,492 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus manipulasi fasa tanpa membuang energi optik total pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 9.B ke 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter tF = exp(iφ(fx,fy)) ditafsirkan tanpa memperhatikan modulasi fasa terarah pada konteks filter fasa murni dan kombinasi kompleks ([S4]).</p>
  </details>
  <details>
  <summary><h3>D. Filter Redaman Gradual (Apodisasi) untuk Menekan Osilasi Gibbs</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D: fungsi Gauss atau Hamming guna mengurangi dering (ringing) (prinsip dasar spatial filtering dan fungsi alih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis fungsi Gauss atau Hamming guna mengurangi dering (ringing) pada filter redaman gradual (apodisasi) untuk menekan osilasi gibbs guna perancangan bangku optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar fungsi Gauss atau Hamming guna mengurangi dering (ringing); formulasi reduksi lobus samping PSF; batas parameter H(f) = exp(-f²/(2σ²)); kaitan kompromi lebar-pita.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan H(f) = exp(-f²/(2σ²)) mengikuti standar [S1] ([S2]) untuk kajian filter redaman gradual (apodisasi) untuk menekan osilasi gibbs.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait filter redaman gradual (apodisasi) untuk menekan osilasi gibbs, terapkan reduksi lobus samping PSF, lalu evaluasi kompromi lebar-pita.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 80 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 7,594 mm dari sumbu optik. Kunci jawaban: xf = 7,594 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup fungsi Gauss atau Hamming guna mengurangi dering (ringing) pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 9.C ke 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter H(f) = exp(-f²/(2σ²)) ditafsirkan tanpa memperhatikan kompromi lebar-pita pada konteks filter redaman gradual (apodisasi) untuk menekan osilasi gibbs ([S1]).</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Transmitansi dan Kalibrasi Filter Spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E: verifikasi profil fungsi alih memakai kisi uji standar USAF (prinsip dasar spatial filtering dan fungsi alih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi verifikasi profil fungsi alih memakai kisi uji standar USAF pada pengukuran transmitansi dan kalibrasi filter spasial selaras literatur [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pengukuran transmitansi dan kalibrasi filter spasial; persamaan kerja η = I_out / I_in; satuan MTF terukur; implikasi uji keterulangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif MTF terukur mengikuti standar [S2] ([S3]) untuk kajian pengukuran transmitansi dan kalibrasi filter spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait pengukuran transmitansi dan kalibrasi filter spasial, terapkan η = I_out / I_in, lalu evaluasi uji keterulangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 100 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 12,656 mm dari sumbu optik. Kunci jawaban: xf = 12,656 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada verifikasi profil fungsi alih memakai kisi uji standar USAF pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 9.D ke Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter MTF terukur ditafsirkan tanpa memperhatikan uji keterulangan pada konteks pengukuran transmitansi dan kalibrasi filter spasial ([S2]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Filter Low-Pass, High-Pass, dan Band-Pass Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga kelas filter frekuensi dasar untuk penghalusan, penajaman, dan isolasi pola periodik tertentu di bidang Fourier [S1], [S3].</p>
  <details>
  <summary><h3>A. Filter Low-Pass (Lubang Lingkaran) untuk Penghalusan Citra</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A: pemotongan komponen frekuensi tinggi dan penghilangan derau bintik (filter low-pass, high-pass, dan band-pass optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan pemotongan komponen frekuensi tinggi dan penghilangan derau bintik pada filter low-pass (lubang lingkaran) untuk penghalusan citra pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi pemotongan komponen frekuensi tinggi dan penghilangan derau bintik; bentuk H = circ(r/R); makna fc = R/(λf); relasi terhadap batas resolusi baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja fc = R/(λf) mengikuti standar [S3] ([S4]) untuk kajian filter low-pass (lubang lingkaran) untuk penghalusan citra.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait filter low-pass (lubang lingkaran) untuk penghalusan citra, terapkan H = circ(r/R), lalu evaluasi batas resolusi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 20 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 1,898 mm dari sumbu optik. Kunci jawaban: xf = 1,898 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke pemotongan komponen frekuensi tinggi dan penghilangan derau bintik pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 9 menuju 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter fc = R/(λf) ditafsirkan tanpa memperhatikan batas resolusi baru pada konteks filter low-pass (lubang lingkaran) untuk penghalusan citra ([S3]).</p>
  </details>
  <details>
  <summary><h3>B. Filter High-Pass (Penghalang Sumbu) untuk Penguatan Kontras Tepi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B: penghapusan komponen DC guna menyorot gradien intensitas tajam (filter low-pass, high-pass, dan band-pass optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi penghapusan komponen DC guna menyorot gradien intensitas tajam pada filter high-pass (penghalang sumbu) untuk penguatan kontras tepi guna perancangan bangku optik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek filter high-pass (penghalang sumbu) untuk penguatan kontras tepi; ekspresi H = 1 - circ(r/r_stop); tinjauan r_stop; dampak pergeseran rata-rata nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci r_stop mengikuti standar [S4] ([S1]) untuk kajian filter high-pass (penghalang sumbu) untuk penguatan kontras tepi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait filter high-pass (penghalang sumbu) untuk penguatan kontras tepi, terapkan H = 1 - circ(r/r_stop), lalu evaluasi pergeseran rata-rata nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 40 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 4,256 mm dari sumbu optik. Kunci jawaban: xf = 4,256 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada penghapusan komponen DC guna menyorot gradien intensitas tajam pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 10.A ke 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter r_stop ditafsirkan tanpa memperhatikan pergeseran rata-rata nol pada konteks filter high-pass (penghalang sumbu) untuk penguatan kontras tepi ([S4]).</p>
  </details>
  <details>
  <summary><h3>C. Filter Band-Pass (Cincin Anular) untuk Seleksi Skala Pola</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C: ekstraksi fitur berukuran khusus di antara frekuensi fc1 dan fc2 (filter low-pass, high-pass, dan band-pass optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi ekstraksi fitur berukuran khusus di antara frekuensi fc1 dan fc2 pada filter band-pass (cincin anular) untuk seleksi skala pola memakai pendekatan skalar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar ekstraksi fitur berukuran khusus di antara frekuensi fc1 dan fc2; formulasi H = circ(r/R2) - circ(r/R1); batas parameter fc1 &lt; f &lt; fc2; kaitan seleksi ukuran butir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan fc1 &lt; f &lt; fc2 mengikuti standar [S1] ([S2]) untuk kajian filter band-pass (cincin anular) untuk seleksi skala pola.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait filter band-pass (cincin anular) untuk seleksi skala pola, terapkan H = circ(r/R2) - circ(r/R1), lalu evaluasi seleksi ukuran butir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 60 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 9,492 mm dari sumbu optik. Kunci jawaban: xf = 9,492 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di ekstraksi fitur berukuran khusus di antara frekuensi fc1 dan fc2 pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 10.B ke 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter fc1 &lt; f &lt; fc2 ditafsirkan tanpa memperhatikan seleksi ukuran butir pada konteks filter band-pass (cincin anular) untuk seleksi skala pola ([S1]).</p>
  </details>
  <details>
  <summary><h3>D. Filter Band-Stop (Notch) untuk Penghapusan Pola Periodik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D: memblokir bintik difraksi spesifik dari kisi latar belakang (filter low-pass, high-pass, dan band-pass optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan memblokir bintik difraksi spesifik dari kisi latar belakang pada filter band-stop (notch) untuk penghapusan pola periodik untuk verifikasi laboratorium [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip filter band-stop (notch) untuk penghapusan pola periodik; persamaan kerja H = 0 di titik orde kisi; satuan (fx0, fy0); implikasi pembersihan garis raster.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti (fx0, fy0) mengikuti standar [S2] ([S3]) untuk kajian filter band-stop (notch) untuk penghapusan pola periodik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait filter band-stop (notch) untuk penghapusan pola periodik, terapkan H = 0 di titik orde kisi, lalu evaluasi pembersihan garis raster.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 80 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 7,594 mm dari sumbu optik. Kunci jawaban: xf = 7,594 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus memblokir bintik difraksi spesifik dari kisi latar belakang pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 10.C ke 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter (fx0, fy0) ditafsirkan tanpa memperhatikan pembersihan garis raster pada konteks filter band-stop (notch) untuk penghapusan pola periodik ([S2]).</p>
  </details>
  <details>
  <summary><h3>E. Analisis Rasio Sinyal-Derau dan Energi Keluaran Filter</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E: perhitungan daya yang diteruskan menggunakan teorema Parseval (filter low-pass, high-pass, dan band-pass optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis perhitungan daya yang diteruskan menggunakan teorema Parseval pada analisis rasio sinyal-derau dan energi keluaran filter mengacu konvensi [S3] dan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian perhitungan daya yang diteruskan menggunakan teorema Parseval; struktur efisiensi daya optik; peran ηE = ∬|H A|² / ∬|A|²; pengecekan evaluasi sensitivitas detektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan ηE = ∬|H A|² / ∬|A|² mengikuti standar [S3] ([S4]) untuk kajian analisis rasio sinyal-derau dan energi keluaran filter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait analisis rasio sinyal-derau dan energi keluaran filter, terapkan efisiensi daya optik, lalu evaluasi evaluasi sensitivitas detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 100 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 12,656 mm dari sumbu optik. Kunci jawaban: xf = 12,656 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup perhitungan daya yang diteruskan menggunakan teorema Parseval pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 10.D ke Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter ηE = ∬|H A|² / ∬|A|² ditafsirkan tanpa memperhatikan evaluasi sensitivitas detektor pada konteks analisis rasio sinyal-derau dan energi keluaran filter ([S3]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Deteksi Tepi Optik (Optical Edge Detection)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji metode optik murni untuk mengekstrak tepi objek menggunakan pemfilteran spasial termasuk filter DC-block, diferensiator orde satu, dan filter spiral [S1], [S2].</p>
  <details>
  <summary><h3>A. Deteksi Tepi melalui Pemblokiran Komponen DC (Dark-Field)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A: teknik medan gelap untuk menyorot kontur objek transparan atau biner (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan teknik medan gelap untuk menyorot kontur objek transparan atau biner pada deteksi tepi melalui pemblokiran komponen dc (dark-field) memakai pendekatan skalar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek deteksi tepi melalui pemblokiran komponen dc (dark-field); ekspresi I_out ∝ |Ui - Ūi|²; tinjauan r_DC; dampak kontur ganda simetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur r_DC mengikuti standar [S4] ([S1]) untuk kajian deteksi tepi melalui pemblokiran komponen dc (dark-field).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait deteksi tepi melalui pemblokiran komponen dc (dark-field), terapkan I_out ∝ |Ui - Ūi|², lalu evaluasi kontur ganda simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 20 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 1,898 mm dari sumbu optik. Kunci jawaban: xf = 1,898 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi teknik medan gelap untuk menyorot kontur objek transparan atau biner pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 10 menuju 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter r_DC ditafsirkan tanpa memperhatikan kontur ganda simetris pada konteks deteksi tepi melalui pemblokiran komponen dc (dark-field) ([S4]).</p>
  </details>
  <details>
  <summary><h3>B. Filter Diferensiator Spasial ∂/∂x dan ∂/∂y</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B: realisasi fungsi alih linier i2πfx secara optik (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan realisasi fungsi alih linier i2πfx secara optik pada filter diferensiator spasial ∂/∂x dan ∂/∂y sesuai kerangka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar realisasi fungsi alih linier i2πfx secara optik; formulasi F{∂U/∂x} = i2πfx A(fx,fy); batas parameter H(fx) = i2πfx / f_max; kaitan deteksi tepi terarah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja H(fx) = i2πfx / f_max mengikuti standar [S1] ([S2]) untuk kajian filter diferensiator spasial ∂/∂x dan ∂/∂y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait filter diferensiator spasial ∂/∂x dan ∂/∂y, terapkan F{∂U/∂x} = i2πfx A(fx,fy), lalu evaluasi deteksi tepi terarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 40 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 4,256 mm dari sumbu optik. Kunci jawaban: xf = 4,256 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke realisasi fungsi alih linier i2πfx secara optik pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 11.A ke 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter H(fx) = i2πfx / f_max ditafsirkan tanpa memperhatikan deteksi tepi terarah pada konteks filter diferensiator spasial ∂/∂x dan ∂/∂y ([S1]).</p>
  </details>
  <details>
  <summary><h3>C. Filter Laplacian Isotropik ∇² untuk Deteksi Tepi Segala Arah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C: fungsi alih kuadratik -(fx²+fy²) guna menonjolkan perubahan kelengkungan (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi fungsi alih kuadratik -(fx²+fy²) guna menonjolkan perubahan kelengkungan pada filter laplacian isotropik ∇² untuk deteksi tepi segala arah mengacu konvensi [S2] dan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip filter laplacian isotropik ∇² untuk deteksi tepi segala arah; persamaan kerja F{∇²U} = -4π²(fx²+fy²) A; satuan H(f) ∝ (fx² + fy²); implikasi ketajaman kontur isotropik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci H(f) ∝ (fx² + fy²) mengikuti standar [S2] ([S3]) untuk kajian filter laplacian isotropik ∇² untuk deteksi tepi segala arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait filter laplacian isotropik ∇² untuk deteksi tepi segala arah, terapkan F{∇²U} = -4π²(fx²+fy²) A, lalu evaluasi ketajaman kontur isotropik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 60 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 9,492 mm dari sumbu optik. Kunci jawaban: xf = 9,492 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada fungsi alih kuadratik -(fx²+fy²) guna menonjolkan perubahan kelengkungan pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 11.B ke 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter H(f) ∝ (fx² + fy²) ditafsirkan tanpa memperhatikan ketajaman kontur isotropik pada konteks filter laplacian isotropik ∇² untuk deteksi tepi segala arah ([S2]).</p>
  </details>
  <details>
  <summary><h3>D. Filter Fasa Spiral (Vortex) untuk Deteksi Tepi Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D: topeng fasa exp(iθ) sebagai transformasi Hilbert radial dua dimensi (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi topeng fasa exp(iθ) sebagai transformasi Hilbert radial dua dimensi pada filter fasa spiral (vortex) untuk deteksi tepi isotropik dengan ketelitian numerik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian topeng fasa exp(iθ) sebagai transformasi Hilbert radial dua dimensi; struktur peningkatan tepi fase &amp; amplitudo; peran H = exp(iφ); pengecekan muatan topologis l = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan H = exp(iφ) mengikuti standar [S3] ([S4]) untuk kajian filter fasa spiral (vortex) untuk deteksi tepi isotropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait filter fasa spiral (vortex) untuk deteksi tepi isotropik, terapkan peningkatan tepi fase &amp; amplitudo, lalu evaluasi muatan topologis l = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 150 mm dan cahaya λ = 532,0 nm. Komponen frekuensi spasial fx = 80 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 6,384 mm dari sumbu optik. Kunci jawaban: xf = 6,384 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di topeng fasa exp(iθ) sebagai transformasi Hilbert radial dua dimensi pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 11.C ke 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter H = exp(iφ) ditafsirkan tanpa memperhatikan muatan topologis l = 1 pada konteks filter fasa spiral (vortex) untuk deteksi tepi isotropik ([S3]).</p>
  </details>
  <details>
  <summary><h3>E. Filter Celah (Directional Slit) untuk Ekstraksi Orientasi Garis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E: pemisahan garis vertikal, horizontal, dan diagonal secara selektif (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan pemisahan garis vertikal, horizontal, dan diagonal secara selektif pada filter celah (directional slit) untuk ekstraksi orientasi garis dalam satuan SI baku [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi pemisahan garis vertikal, horizontal, dan diagonal secara selektif; bentuk isolasi pita ortogonal di bidang Fourier; makna θ_slit; relasi terhadap analisis arah serat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti θ_slit mengikuti standar [S4] ([S1]) untuk kajian filter celah (directional slit) untuk ekstraksi orientasi garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait filter celah (directional slit) untuk ekstraksi orientasi garis, terapkan isolasi pita ortogonal di bidang Fourier, lalu evaluasi analisis arah serat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 200 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 100 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 12,656 mm dari sumbu optik. Kunci jawaban: xf = 12,656 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus pemisahan garis vertikal, horizontal, dan diagonal secara selektif pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 11.D ke 11.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter θ_slit ditafsirkan tanpa memperhatikan analisis arah serat pada konteks filter celah (directional slit) untuk ekstraksi orientasi garis ([S4]).</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Lebar Tepi dan Artefak Dering Optik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.F: kuantifikasi lebar transisi 10%–90% pada citra deteksi tepi (deteksi tepi optik (optical edge detection)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis kuantifikasi lebar transisi 10%–90% pada citra deteksi tepi pada evaluasi lebar tepi dan artefak dering optik guna perancangan bangku optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek evaluasi lebar tepi dan artefak dering optik; ekspresi kompromi lebar-pita vs derau; tinjauan w_edge; dampak kriteria performa tepi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan w_edge mengikuti standar [S1] ([S2]) untuk kajian evaluasi lebar tepi dan artefak dering optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait evaluasi lebar tepi dan artefak dering optik, terapkan kompromi lebar-pita vs derau, lalu evaluasi kriteria performa tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem transformasi Fourier memakai lensa f = 250 mm dan cahaya λ = 632,8 nm. Komponen frekuensi spasial fx = 120 siklus/mm dipetakan ke posisi bidang fokus xf = λ·f·fx = 18,984 mm dari sumbu optik. Kunci jawaban: xf = 18,984 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup kuantifikasi lebar transisi 10%–90% pada citra deteksi tepi pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 11.E ke Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter w_edge ditafsirkan tanpa memperhatikan kriteria performa tepi pada konteks evaluasi lebar tepi dan artefak dering optik ([S1]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pemfilteran Fasa: Schlieren dan Mikroskopi Kontras Fasa Zernike</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan prinsip bidang Fourier untuk memvisualisasikan objek fasa transparan melalui metode Schlieren dan kontras fasa Zernike [S1], [S4].</p>
  <details>
  <summary><h3>A. Objek Fasa Lemah dan Pendekatan Linier exp(iφ) ≈ 1 + iφ</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A: pemisahan komponen DC (1) dan komponen terdifraksi (iφ) di bidang Fourier (pemfilteran fasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan pemisahan komponen DC (1) dan komponen terdifraksi (iφ) di bidang Fourier pada objek fasa lemah dan pendekatan linier exp(iφ) ≈ 1 + iφ berbasis bukti analitis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar pemisahan komponen DC (1) dan komponen terdifraksi (iφ) di bidang Fourier; formulasi U0 ≈ 1 + iφ(x,y); batas parameter φ ≪ 1 rad; kaitan ketidaklihatan pada citra biasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis φ ≪ 1 rad mengikuti standar [S1] ([S2]) untuk kajian objek fasa lemah dan pendekatan linier exp(iφ) ≈ 1 + iφ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait objek fasa lemah dan pendekatan linier exp(iφ) ≈ 1 + iφ, terapkan U0 ≈ 1 + iφ(x,y), lalu evaluasi ketidaklihatan pada citra biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek fasa lemah dengan pergeseran fasa lokal φ = 0,10 rad diamati memakai pelat fasa Zernike ±π/2 (a = 1). Intensitas ternormalisasi untuk kontras positif I+ ≈ 1 + 2φ = 1,20 dan negatif I− ≈ 1 − 2φ = 0,80. Kunci jawaban: I+ = 1,20 dan I− = 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke pemisahan komponen DC (1) dan komponen terdifraksi (iφ) di bidang Fourier pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 11 menuju 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter φ ≪ 1 rad ditafsirkan tanpa memperhatikan ketidaklihatan pada citra biasa pada konteks objek fasa lemah dan pendekatan linier exp(iφ) ≈ 1 + iφ ([S1]).</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Fasa Pelat Zernike ±π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B: mengubah kuadratur fasa iφ menjadi perubahan intensitas terukur (pemfilteran fasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan mengubah kuadratur fasa iφ menjadi perubahan intensitas terukur pada pergeseran fasa pelat zernike ±π/2 dengan ketelitian numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pergeseran fasa pelat zernike ±π/2; persamaan kerja I ≈ 1 ± 2φ(x,y); satuan H(0,0) = e^(±iπ/2); implikasi kontras positif vs negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur H(0,0) = e^(±iπ/2) mengikuti standar [S2] ([S3]) untuk kajian pergeseran fasa pelat zernike ±π/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait pergeseran fasa pelat zernike ±π/2, terapkan I ≈ 1 ± 2φ(x,y), lalu evaluasi kontras positif vs negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek fasa lemah dengan pergeseran fasa lokal φ = 0,20 rad diamati memakai pelat fasa Zernike ±π/2 (a = 1). Intensitas ternormalisasi untuk kontras positif I+ ≈ 1 + 2φ = 1,40 dan negatif I− ≈ 1 − 2φ = 0,60. Kunci jawaban: I+ = 1,40 dan I− = 0,60.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi mengubah kuadratur fasa iφ menjadi perubahan intensitas terukur pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 12.A ke 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter H(0,0) = e^(±iπ/2) ditafsirkan tanpa memperhatikan kontras positif vs negatif pada konteks pergeseran fasa pelat zernike ±π/2 ([S2]).</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Redaman Amplitudo pada Cincin Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C: penyeimbangan amplitudo latar belakang terhadap sinyal fasa lemah (pemfilteran fasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan penyeimbangan amplitudo latar belakang terhadap sinyal fasa lemah pada optimasi redaman amplitudo pada cincin fasa pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian penyeimbangan amplitudo latar belakang terhadap sinyal fasa lemah; struktur I ≈ a² ± 2aφ(x,y); peran a &lt; 1 transmitansi; pengecekan peningkatan visibilitas kontras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja a &lt; 1 transmitansi mengikuti standar [S3] ([S4]) untuk kajian optimasi redaman amplitudo pada cincin fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait optimasi redaman amplitudo pada cincin fasa, terapkan I ≈ a² ± 2aφ(x,y), lalu evaluasi peningkatan visibilitas kontras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek fasa lemah dengan pergeseran fasa lokal φ = 0,30 rad diamati memakai pelat fasa Zernike ±π/2 (a = 1). Intensitas ternormalisasi untuk kontras positif I+ ≈ 1 + 2φ = 1,60 dan negatif I− ≈ 1 − 2φ = 0,40. Kunci jawaban: I+ = 1,60 dan I− = 0,40.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke penyeimbangan amplitudo latar belakang terhadap sinyal fasa lemah pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 12.B ke 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter a &lt; 1 transmitansi ditafsirkan tanpa memperhatikan peningkatan visibilitas kontras pada konteks optimasi redaman amplitudo pada cincin fasa ([S3]).</p>
  </details>
  <details>
  <summary><h3>D. Optika Schlieren dengan Ujung Pisau (Knife-Edge)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D: pemblokiran setengah bidang Fourier untuk menampakkan gradien indeks bias (pemfilteran fasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi pemblokiran setengah bidang Fourier untuk menampakkan gradien indeks bias pada optika schlieren dengan ujung pisau (knife-edge) guna perancangan bangku optik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi pemblokiran setengah bidang Fourier untuk menampakkan gradien indeks bias; bentuk ΔI ∝ ∂n/∂x; makna H(fx) = u(fx); relasi terhadap aliran gas dan panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci H(fx) = u(fx) mengikuti standar [S4] ([S1]) untuk kajian optika schlieren dengan ujung pisau (knife-edge).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait optika schlieren dengan ujung pisau (knife-edge), terapkan ΔI ∝ ∂n/∂x, lalu evaluasi aliran gas dan panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek fasa lemah dengan pergeseran fasa lokal φ = 0,40 rad diamati memakai pelat fasa Zernike ±π/2 (a = 1). Intensitas ternormalisasi untuk kontras positif I+ ≈ 1 + 2φ = 1,80 dan negatif I− ≈ 1 − 2φ = 0,20. Kunci jawaban: I+ = 1,80 dan I− = 0,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada pemblokiran setengah bidang Fourier untuk menampakkan gradien indeks bias pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 12.C ke 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter H(fx) = u(fx) ditafsirkan tanpa memperhatikan aliran gas dan panas pada konteks optika schlieren dengan ujung pisau (knife-edge) ([S4]).</p>
  </details>
  <details>
  <summary><h3>E. Artefak Halo dan Shade-Off pada Kontras Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E: dampak ukuran fisik cakram fasa terhadap objek berukuran besar (pemfilteran fasa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi dampak ukuran fisik cakram fasa terhadap objek berukuran besar pada artefak halo dan shade-off pada kontras fasa memakai pendekatan skalar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek artefak halo dan shade-off pada kontras fasa; ekspresi distribusi cahaya di tepi objek lebar; tinjauan r_disk; dampak batas pemakaian kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan r_disk mengikuti standar [S1] ([S2]) untuk kajian artefak halo dan shade-off pada kontras fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait artefak halo dan shade-off pada kontras fasa, terapkan distribusi cahaya di tepi objek lebar, lalu evaluasi batas pemakaian kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek fasa lemah dengan pergeseran fasa lokal φ = 0,50 rad diamati memakai pelat fasa Zernike ±π/2 (a = 1). Intensitas ternormalisasi untuk kontras positif I+ ≈ 1 + 2φ = 2,00 dan negatif I− ≈ 1 − 2φ = 0,00. Kunci jawaban: I+ = 2,00 dan I− = 0,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di dampak ukuran fisik cakram fasa terhadap objek berukuran besar pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 12.D ke Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter r_disk ditafsirkan tanpa memperhatikan batas pemakaian kuantitatif pada konteks artefak halo dan shade-off pada kontras fasa ([S1]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis dan Seleksi Pola Periodik (Eksperimen Abbe)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan pembentukan citra mikroskop Abbe dengan rekonstruksi selektif komponen Fourier dari struktur periodik dan kisi [S3], [S4].</p>
  <details>
  <summary><h3>A. Eksperimen Abbe dan Orde Difraksi Primer di Bidang Belakang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A: hubungan periode kisi d dengan sudut difraksi θm (analisis dan seleksi pola periodik (eksperimen abbe)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan hubungan periode kisi d dengan sudut difraksi θm pada eksperimen abbe dan orde difraksi primer di bidang belakang pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip eksperimen abbe dan orde difraksi primer di bidang belakang; persamaan kerja jarak orde di bidang fokus Δxf = λf/d; satuan sin θm = mλ/d; implikasi batas resolusi dua berkas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis sin θm = mλ/d mengikuti standar [S2] ([S3]) untuk kajian eksperimen abbe dan orde difraksi primer di bidang belakang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait eksperimen abbe dan orde difraksi primer di bidang belakang, terapkan jarak orde di bidang fokus Δxf = λf/d, lalu evaluasi batas resolusi dua berkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi transmisi periodik dengan periode d = 50 µm disinari gelombang bidang λ = 550,0 nm. Jarak Talbot pertama zT = 2d²/λ = 9,09 mm (jarak setengah Talbot zT/2 = 4,55 mm). Kunci jawaban: zT = 9,09 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas hubungan periode kisi d dengan sudut difraksi θm pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 12 menuju 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter sin θm = mλ/d ditafsirkan tanpa memperhatikan batas resolusi dua berkas pada konteks eksperimen abbe dan orde difraksi primer di bidang belakang ([S2]).</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi Kisi dengan Memblokir Orde Ganjil atau Genap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B: pembentukan pola frekuensi ganda akibat penghapusan orde nol (analisis dan seleksi pola periodik (eksperimen abbe)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan pembentukan pola frekuensi ganda akibat penghapusan orde nol pada rekonstruksi kisi dengan memblokir orde ganjil atau genap selaras literatur [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian pembentukan pola frekuensi ganda akibat penghapusan orde nol; struktur periode tampak menjadi d/2; peran m = ±1 saja; pengecekan sintesis harmonik optik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis m = ±1 saja mengikuti standar [S3] ([S4]) untuk kajian rekonstruksi kisi dengan memblokir orde ganjil atau genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait rekonstruksi kisi dengan memblokir orde ganjil atau genap, terapkan periode tampak menjadi d/2, lalu evaluasi sintesis harmonik optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi transmisi periodik dengan periode d = 100 µm disinari gelombang bidang λ = 632,8 nm. Jarak Talbot pertama zT = 2d²/λ = 31,61 mm (jarak setengah Talbot zT/2 = 15,80 mm). Kunci jawaban: zT = 31,61 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke pembentukan pola frekuensi ganda akibat penghapusan orde nol pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 13.A ke 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter m = ±1 saja ditafsirkan tanpa memperhatikan sintesis harmonik optik pada konteks rekonstruksi kisi dengan memblokir orde ganjil atau genap ([S3]).</p>
  </details>
  <details>
  <summary><h3>C. Teori Efek Talbot (Pencitraan Ulang Sendiri Periodik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C: munculnya bayangan tajam kisi pada kelipatan jarak Talbot zT (analisis dan seleksi pola periodik (eksperimen abbe)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan munculnya bayangan tajam kisi pada kelipatan jarak Talbot zT pada teori efek talbot (pencitraan ulang sendiri periodik) memakai pendekatan skalar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi munculnya bayangan tajam kisi pada kelipatan jarak Talbot zT; bentuk z_half = d²/λ (pergeseran setengah periode); makna zT = 2d²/λ; relasi terhadap interferensi Fresnel periodik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur zT = 2d²/λ mengikuti standar [S4] ([S1]) untuk kajian teori efek talbot (pencitraan ulang sendiri periodik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait teori efek talbot (pencitraan ulang sendiri periodik), terapkan z_half = d²/λ (pergeseran setengah periode), lalu evaluasi interferensi Fresnel periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi transmisi periodik dengan periode d = 150 µm disinari gelombang bidang λ = 532,0 nm. Jarak Talbot pertama zT = 2d²/λ = 84,59 mm (jarak setengah Talbot zT/2 = 42,29 mm). Kunci jawaban: zT = 84,59 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi munculnya bayangan tajam kisi pada kelipatan jarak Talbot zT pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 13.B ke 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter zT = 2d²/λ ditafsirkan tanpa memperhatikan interferensi Fresnel periodik pada konteks teori efek talbot (pencitraan ulang sendiri periodik) ([S4]).</p>
  </details>
  <details>
  <summary><h3>D. Penyaringan Arah pada Jaringan Kain dan Pola Kisi 2D</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D: pemilihan baris atau kolom terpisah menggunakan celah Fourier (analisis dan seleksi pola periodik (eksperimen abbe)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan pemilihan baris atau kolom terpisah menggunakan celah Fourier pada penyaringan arah pada jaringan kain dan pola kisi 2d sesuai kerangka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek penyaringan arah pada jaringan kain dan pola kisi 2d; ekspresi pemisahan komponen 2D ortogonal; tinjauan celah horizontal vs vertikal; dampak inspeksi cacat tekstil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja celah horizontal vs vertikal mengikuti standar [S1] ([S2]) untuk kajian penyaringan arah pada jaringan kain dan pola kisi 2d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait penyaringan arah pada jaringan kain dan pola kisi 2d, terapkan pemisahan komponen 2D ortogonal, lalu evaluasi inspeksi cacat tekstil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi transmisi periodik dengan periode d = 200 µm disinari gelombang bidang λ = 632,8 nm. Jarak Talbot pertama zT = 2d²/λ = 126,42 mm (jarak setengah Talbot zT/2 = 63,21 mm). Kunci jawaban: zT = 126,42 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke pemilihan baris atau kolom terpisah menggunakan celah Fourier pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 13.C ke 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter celah horizontal vs vertikal ditafsirkan tanpa memperhatikan inspeksi cacat tekstil pada konteks penyaringan arah pada jaringan kain dan pola kisi 2d ([S1]).</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Cacat Periodik dengan Pemblokiran Bintik Orde Kisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E: isolasi anomali lokal non-periodik pada citra wafer atau masker (analisis dan seleksi pola periodik (eksperimen abbe)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi isolasi anomali lokal non-periodik pada citra wafer atau masker pada deteksi cacat periodik dengan pemblokiran bintik orde kisi mengacu konvensi [S2] dan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar isolasi anomali lokal non-periodik pada citra wafer atau masker; formulasi hanya cacat acak yang tampak terang; batas parameter filter notch terbalik; kaitan inspeksi optik semikonduktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci filter notch terbalik mengikuti standar [S2] ([S3]) untuk kajian deteksi cacat periodik dengan pemblokiran bintik orde kisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait deteksi cacat periodik dengan pemblokiran bintik orde kisi, terapkan hanya cacat acak yang tampak terang, lalu evaluasi inspeksi optik semikonduktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi transmisi periodik dengan periode d = 250 µm disinari gelombang bidang λ = 532,0 nm. Jarak Talbot pertama zT = 2d²/λ = 234,96 mm (jarak setengah Talbot zT/2 = 117,48 mm). Kunci jawaban: zT = 234,96 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada isolasi anomali lokal non-periodik pada citra wafer atau masker pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 13.D ke Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter filter notch terbalik ditafsirkan tanpa memperhatikan inspeksi optik semikonduktor pada konteks deteksi cacat periodik dengan pemblokiran bintik orde kisi ([S2]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Korelasi Optik dan Filter Cocok (Matched Filtering)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan korelasi silang optik dua dimensi menggunakan filter kompleks VanderLugt dan korelator transformasi gabungan (JTC) [S1], [S2].</p>
  <details>
  <summary><h3>A. Fungsi Korelasi Silang Spasial dan Puncak Korelasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A: pemetaan kemiripan antara citra masukan g dan templat s (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung pemetaan kemiripan antara citra masukan g dan templat s pada fungsi korelasi silang spasial dan puncak korelasi untuk verifikasi laboratorium [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian pemetaan kemiripan antara citra masukan g dan templat s; struktur F{Rgs} = G(fx,fy) S*(fx,fy); peran Rgs(Δx,Δy); pengecekan puncak autokorelasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama Rgs(Δx,Δy) mengikuti standar [S3] ([S4]) untuk kajian fungsi korelasi silang spasial dan puncak korelasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait fungsi korelasi silang spasial dan puncak korelasi, terapkan F{Rgs} = G(fx,fy) S*(fx,fy), lalu evaluasi puncak autokorelasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 632,8 nm) harus melewatkan spektrum hingga fx_max = 100 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 25,31 mm. Kunci jawaban: D_min = 25,31 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada pemetaan kemiripan antara citra masukan g dan templat s pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 13 menuju 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter Rgs(Δx,Δy) ditafsirkan tanpa memperhatikan puncak autokorelasi pada konteks fungsi korelasi silang spasial dan puncak korelasi ([S3]).</p>
  </details>
  <details>
  <summary><h3>B. Filter Cocok VanderLugt Berbasis Hologram Fourier</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B: perekaman fase konjugat S* sebagai pola interferensi pembawa (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan perekaman fase konjugat S* sebagai pola interferensi pembawa pada filter cocok vanderlugt berbasis hologram fourier sesuai kerangka [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi perekaman fase konjugat S* sebagai pola interferensi pembawa; bentuk suku konjugat G S* pada sudut miring; makna tF ∝ |R + S|²; relasi terhadap pemisahan orde keluaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis tF ∝ |R + S|² mengikuti standar [S4] ([S1]) untuk kajian filter cocok vanderlugt berbasis hologram fourier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait filter cocok vanderlugt berbasis hologram fourier, terapkan suku konjugat G S* pada sudut miring, lalu evaluasi pemisahan orde keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 632,8 nm) harus melewatkan spektrum hingga fx_max = 125 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 31,64 mm. Kunci jawaban: D_min = 31,64 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas perekaman fase konjugat S* sebagai pola interferensi pembawa pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 14.A ke 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter tF ∝ |R + S|² ditafsirkan tanpa memperhatikan pemisahan orde keluaran pada konteks filter cocok vanderlugt berbasis hologram fourier ([S4]).</p>
  </details>
  <details>
  <summary><h3>C. Korelator Transformasi Gabungan (Joint Transform Correlator)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C: pemrosesan paralel tanpa perlu filter terfabriksi presisi sebelumnya (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan pemrosesan paralel tanpa perlu filter terfabriksi presisi sebelumnya pada korelator transformasi gabungan (joint transform correlator) berbasis bukti analitis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek korelator transformasi gabungan (joint transform correlator); ekspresi suku silang pada bidang keluaran; tinjauan I_joint = |F{g + s}|²; dampak kepekaan jarak pemisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis I_joint = |F{g + s}|² mengikuti standar [S1] ([S2]) untuk kajian korelator transformasi gabungan (joint transform correlator).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait korelator transformasi gabungan (joint transform correlator), terapkan suku silang pada bidang keluaran, lalu evaluasi kepekaan jarak pemisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 532,0 nm) harus melewatkan spektrum hingga fx_max = 150 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 31,92 mm. Kunci jawaban: D_min = 31,92 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke pemrosesan paralel tanpa perlu filter terfabriksi presisi sebelumnya pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 14.B ke 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter I_joint = |F{g + s}|² ditafsirkan tanpa memperhatikan kepekaan jarak pemisah pada konteks korelator transformasi gabungan (joint transform correlator) ([S1]).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Filter Cocok terhadap Rotasi dan Penskalaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D: penurunan puncak korelasi saat templat berputar atau berubah skala (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan penurunan puncak korelasi saat templat berputar atau berubah skala pada sensitivitas filter cocok terhadap rotasi dan penskalaan dengan ketelitian numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar penurunan puncak korelasi saat templat berputar atau berubah skala; formulasi toleransi sudut beberapa derajat; batas parameter Δθ, ΔM; kaitan keterbatasan invariansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur Δθ, ΔM mengikuti standar [S2] ([S3]) untuk kajian sensitivitas filter cocok terhadap rotasi dan penskalaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait sensitivitas filter cocok terhadap rotasi dan penskalaan, terapkan toleransi sudut beberapa derajat, lalu evaluasi keterbatasan invariansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 632,8 nm) harus melewatkan spektrum hingga fx_max = 175 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 44,30 mm. Kunci jawaban: D_min = 44,30 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi penurunan puncak korelasi saat templat berputar atau berubah skala pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 14.C ke 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter Δθ, ΔM ditafsirkan tanpa memperhatikan keterbatasan invariansi pada konteks sensitivitas filter cocok terhadap rotasi dan penskalaan ([S2]).</p>
  </details>
  <details>
  <summary><h3>E. Pengenalan Pola Huruf dan Simbol Secara Paralel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E: deteksi posisi simultan beberapa karakter dalam satu bidang masukan (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menurunkan deteksi posisi simultan beberapa karakter dalam satu bidang masukan pada pengenalan pola huruf dan simbol secara paralel pada rezim paraksial [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pengenalan pola huruf dan simbol secara paralel; persamaan kerja posisi puncak korelasi di bidang keluaran; satuan lokasi (xi, yi); implikasi multiplexing spasial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kerja lokasi (xi, yi) mengikuti standar [S3] ([S4]) untuk kajian pengenalan pola huruf dan simbol secara paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penentuan: susun medan awal terkait pengenalan pola huruf dan simbol secara paralel, terapkan posisi puncak korelasi di bidang keluaran, lalu evaluasi multiplexing spasial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 532,0 nm) harus melewatkan spektrum hingga fx_max = 200 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 42,56 mm. Kunci jawaban: D_min = 42,56 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis difokuskan ke deteksi posisi simultan beberapa karakter dalam satu bidang masukan pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 14.D ke 14.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekurangtelitian lazim terjadi jika parameter lokasi (xi, yi) ditafsirkan tanpa memperhatikan multiplexing spasial pada konteks pengenalan pola huruf dan simbol secara paralel ([S3]).</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan SNR Korelasi pada Filter Klasik vs Phase-Only</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.F: peningkatan ketajaman puncak korelasi dengan menghilangkan amplitudo |S| (korelasi optik dan filter cocok (matched filtering)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi peningkatan ketajaman puncak korelasi dengan menghilangkan amplitudo |S| pada perbandingan snr korelasi pada filter klasik vs phase-only guna perancangan bangku optik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian peningkatan ketajaman puncak korelasi dengan menghilangkan amplitudo |S|; struktur rasio puncak terhadap latar; peran HPO = S*/|S|; pengecekan efisiensi difraksi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kunci HPO = S*/|S| mengikuti standar [S4] ([S1]) untuk kajian perbandingan snr korelasi pada filter klasik vs phase-only.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian analisis: susun medan awal terkait perbandingan snr korelasi pada filter klasik vs phase-only, terapkan rasio puncak terhadap latar, lalu evaluasi efisiensi difraksi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Korelator optik 4f (f = 200 mm, λ = 632,8 nm) harus melewatkan spektrum hingga fx_max = 225 siklus/mm. Diameter efektif minimum bidang filter D_min = 2λf·fx_max = 56,95 mm. Kunci jawaban: D_min = 56,95 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terfokus pada peningkatan ketajaman puncak korelasi dengan menghilangkan amplitudo |S| pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 14.E ke Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Bias perhitungan sering timbul saat parameter HPO = S*/|S| ditafsirkan tanpa memperhatikan efisiensi difraksi tinggi pada konteks perbandingan snr korelasi pada filter klasik vs phase-only ([S4]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Frekuensi Sistem Pencitraan Koheren dan Inkoheren</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan respon frekuensi sistem pencitraan optik terbatas-difraksi antara iluminasi koheren (ATF) dan inkoheren (OTF/MTF) [S1], [S2].</p>
  <details>
  <summary><h3>A. Fungsi Alih Amplitudo (ATF) untuk Sistem Koheren</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A: kesebandingan langsung ATF dengan fungsi pupil P(λdi fx, λdi fy) (analisis frekuensi sistem pencitraan koheren dan inkoheren).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi kesebandingan langsung ATF dengan fungsi pupil P(λdi fx, λdi fy) pada fungsi alih amplitudo (atf) untuk sistem koheren berbasis bukti analitis [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kesebandingan langsung ATF dengan fungsi pupil P(λdi fx, λdi fy); bentuk frekuensi potong f0 = R/(λdi); makna H_coh(fx,fy) = P(-λdi fx, -λdi fy); relasi terhadap respon biner ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif H_coh(fx,fy) = P(-λdi fx, -λdi fy) mengikuti standar [S4] ([S1]) untuk kajian fungsi alih amplitudo (atf) untuk sistem koheren.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait fungsi alih amplitudo (atf) untuk sistem koheren, terapkan frekuensi potong f0 = R/(λdi), lalu evaluasi respon biner ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objektif terbatas-difraksi memiliki bukaan numerik NA = 0,25 pada panjang gelombang λ = 550 nm. Frekuensi potong koheren f0 = NA/λ = 454,5 siklus/mm, sedangkan frekuensi potong inkoheren 2f0 = 909,1 siklus/mm. Kunci jawaban: koheren 454,5 siklus/mm; inkoheren 909,1 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada kesebandingan langsung ATF dengan fungsi pupil P(λdi fx, λdi fy) pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 14 menuju 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter H_coh(fx,fy) = P(-λdi fx, -λdi fy) ditafsirkan tanpa memperhatikan respon biner ideal pada konteks fungsi alih amplitudo (atf) untuk sistem koheren ([S4]).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Alih Optik (OTF) sebagai Autokorelasi Pupil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B: transformasi Fourier PSF intensitas |h|² pada pencitraan inkoheren (analisis frekuensi sistem pencitraan koheren dan inkoheren).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung transformasi Fourier PSF intensitas |h|² pada pencitraan inkoheren pada fungsi alih optik (otf) sebagai autokorelasi pupil dalam satuan SI baku [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek fungsi alih optik (otf) sebagai autokorelasi pupil; ekspresi frekuensi potong 2f0; tinjauan OTF = (P ⋆ P) / (P ⋆ P)_0; dampak rentang frekuensi dua kali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama OTF = (P ⋆ P) / (P ⋆ P)_0 mengikuti standar [S1] ([S2]) untuk kajian fungsi alih optik (otf) sebagai autokorelasi pupil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait fungsi alih optik (otf) sebagai autokorelasi pupil, terapkan frekuensi potong 2f0, lalu evaluasi rentang frekuensi dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objektif terbatas-difraksi memiliki bukaan numerik NA = 0,35 pada panjang gelombang λ = 550 nm. Frekuensi potong koheren f0 = NA/λ = 636,4 siklus/mm, sedangkan frekuensi potong inkoheren 2f0 = 1.272,7 siklus/mm. Kunci jawaban: koheren 636,4 siklus/mm; inkoheren 1.272,7 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada transformasi Fourier PSF intensitas |h|² pada pencitraan inkoheren pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 15.A ke 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter OTF = (P ⋆ P) / (P ⋆ P)_0 ditafsirkan tanpa memperhatikan rentang frekuensi dua kali pada konteks fungsi alih optik (otf) sebagai autokorelasi pupil ([S1]).</p>
  </details>
  <details>
  <summary><h3>C. MTF dan PTF: Modulasi Kontras dan Pergeseran Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C: dekomposisi polar OTF = MTF · exp(i PTF) (analisis frekuensi sistem pencitraan koheren dan inkoheren).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan dekomposisi polar OTF = MTF · exp(i PTF) pada mtf dan ptf: modulasi kontras dan pergeseran fasa pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar dekomposisi polar OTF = MTF · exp(i PTF); formulasi penurunan kontras terhadap frekuensi; batas parameter MTF = |OTF|; kaitan inversi kontras PTF = π.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis MTF = |OTF| mengikuti standar [S2] ([S3]) untuk kajian mtf dan ptf: modulasi kontras dan pergeseran fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait mtf dan ptf: modulasi kontras dan pergeseran fasa, terapkan penurunan kontras terhadap frekuensi, lalu evaluasi inversi kontras PTF = π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objektif terbatas-difraksi memiliki bukaan numerik NA = 0,45 pada panjang gelombang λ = 550 nm. Frekuensi potong koheren f0 = NA/λ = 818,2 siklus/mm, sedangkan frekuensi potong inkoheren 2f0 = 1.636,4 siklus/mm. Kunci jawaban: koheren 818,2 siklus/mm; inkoheren 1.636,4 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas dekomposisi polar OTF = MTF · exp(i PTF) pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 15.B ke 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter MTF = |OTF| ditafsirkan tanpa memperhatikan inversi kontras PTF = π pada konteks mtf dan ptf: modulasi kontras dan pergeseran fasa ([S2]).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Aberasi Gelombang terhadap OTF dan MTF</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D: penekanan MTF di frekuensi menengah akibat defokus atau aberasi sferis (analisis frekuensi sistem pencitraan koheren dan inkoheren).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan penekanan MTF di frekuensi menengah akibat defokus atau aberasi sferis pada pengaruh aberasi gelombang terhadap otf dan mtf selaras literatur [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pengaruh aberasi gelombang terhadap otf dan mtf; persamaan kerja penurunan area di bawah kurva MTF; satuan W(x,y); implikasi kriteria Strehl.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis W(x,y) mengikuti standar [S3] ([S4]) untuk kajian pengaruh aberasi gelombang terhadap otf dan mtf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait pengaruh aberasi gelombang terhadap otf dan mtf, terapkan penurunan area di bawah kurva MTF, lalu evaluasi kriteria Strehl.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objektif terbatas-difraksi memiliki bukaan numerik NA = 0,55 pada panjang gelombang λ = 550 nm. Frekuensi potong koheren f0 = NA/λ = 1.000,0 siklus/mm, sedangkan frekuensi potong inkoheren 2f0 = 2.000,0 siklus/mm. Kunci jawaban: koheren 1.000,0 siklus/mm; inkoheren 2.000,0 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke penekanan MTF di frekuensi menengah akibat defokus atau aberasi sferis pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 15.C ke 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter W(x,y) ditafsirkan tanpa memperhatikan kriteria Strehl pada konteks pengaruh aberasi gelombang terhadap otf dan mtf ([S3]).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kontras Koheren vs Inkoheren pada Objek Uji</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E: fenomena dering tepi koheren versus penghalusan inkoheren (analisis frekuensi sistem pencitraan koheren dan inkoheren).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca membandingkan fenomena dering tepi koheren versus penghalusan inkoheren pada perbandingan kontras koheren vs inkoheren pada objek uji memakai pendekatan skalar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian fenomena dering tepi koheren versus penghalusan inkoheren; struktur perbandingan spektrum daya; peran 2f0 vs f0; pengecekan pilihan mode iluminasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantitas terukur 2f0 vs f0 mengikuti standar [S4] ([S1]) untuk kajian perbandingan kontras koheren vs inkoheren pada objek uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung: susun medan awal terkait perbandingan kontras koheren vs inkoheren pada objek uji, terapkan perbandingan spektrum daya, lalu evaluasi pilihan mode iluminasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objektif terbatas-difraksi memiliki bukaan numerik NA = 0,25 pada panjang gelombang λ = 550 nm. Frekuensi potong koheren f0 = NA/λ = 454,5 siklus/mm, sedangkan frekuensi potong inkoheren 2f0 = 909,1 siklus/mm. Kunci jawaban: koheren 454,5 siklus/mm; inkoheren 909,1 siklus/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian hanya meliputi fenomena dering tepi koheren versus penghalusan inkoheren pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 15.D ke Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan tipikal muncul ketika parameter 2f0 vs f0 ditafsirkan tanpa memperhatikan pilihan mode iluminasi pada konteks perbandingan kontras koheren vs inkoheren pada objek uji ([S4]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Koherensi Parsial dalam Sistem Fourier Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku transformasi Fourier dan pencitraan ketika sumber cahaya tidak sepenuhnya koheren maupun inkoheren [S1], [S4].</p>
  <details>
  <summary><h3>A. Fungsi Koherensi Mutual dan Teorema Van Cittert-Zernike</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A: pembentukan koherensi spasial dari sumber inkoheren jauh (koherensi parsial dalam sistem fourier optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis pembentukan koherensi spasial dari sumber inkoheren jauh pada fungsi koherensi mutual dan teorema van cittert-zernike guna perancangan bangku optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek fungsi koherensi mutual dan teorema van cittert-zernike; ekspresi μ12 ∝ F{I_source}; tinjauan μ12(Δx,Δy); dampak lebar koherensi spasial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan μ12(Δx,Δy) mengikuti standar [S1] ([S2]) untuk kajian fungsi koherensi mutual dan teorema van cittert-zernike.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait fungsi koherensi mutual dan teorema van cittert-zernike, terapkan μ12 ∝ F{I_source}, lalu evaluasi lebar koherensi spasial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumber cahaya dengan panjang gelombang pusat λ = 550,0 nm memiliki lebar spektral Δλ = 1,0 nm. Panjang koherensi temporal Lc = λ²/Δλ = 302,50 µm. Kunci jawaban: Lc = 302,50 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup pembentukan koherensi spasial dari sumber inkoheren jauh pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 15 menuju 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter μ12(Δx,Δy) ditafsirkan tanpa memperhatikan lebar koherensi spasial pada konteks fungsi koherensi mutual dan teorema van cittert-zernike ([S1]).</p>
  </details>
  <details>
  <summary><h3>B. Panjang Koherensi Temporal dan Pengaruh Lebar Pita Spektral</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B: batasan beda lintasan optik ΔL terhadap visibilitas interferensi (koherensi parsial dalam sistem fourier optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi batasan beda lintasan optik ΔL terhadap visibilitas interferensi pada panjang koherensi temporal dan pengaruh lebar pita spektral selaras literatur [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar batasan beda lintasan optik ΔL terhadap visibilitas interferensi; formulasi ΔL &lt; Lc untuk interferensi tajam; batas parameter Lc = λ²/Δλ; kaitan pengaruh sumber LED vs laser.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif Lc = λ²/Δλ mengikuti standar [S2] ([S3]) untuk kajian panjang koherensi temporal dan pengaruh lebar pita spektral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait panjang koherensi temporal dan pengaruh lebar pita spektral, terapkan ΔL &lt; Lc untuk interferensi tajam, lalu evaluasi pengaruh sumber LED vs laser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumber cahaya dengan panjang gelombang pusat λ = 632,8 nm memiliki lebar spektral Δλ = 3,0 nm. Panjang koherensi temporal Lc = λ²/Δλ = 133,48 µm. Kunci jawaban: Lc = 133,48 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada batasan beda lintasan optik ΔL terhadap visibilitas interferensi pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 16.A ke 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter Lc = λ²/Δλ ditafsirkan tanpa memperhatikan pengaruh sumber LED vs laser pada konteks panjang koherensi temporal dan pengaruh lebar pita spektral ([S2]).</p>
  </details>
  <details>
  <summary><h3>C. Pencitraan Koheren Parsial menurut Formulasi Hopkins</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C: fungsi koherensi silang transmisi (TCC) untuk iluminasi sumber luas (koherensi parsial dalam sistem fourier optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung fungsi koherensi silang transmisi (TCC) untuk iluminasi sumber luas pada pencitraan koheren parsial menurut formulasi hopkins untuk verifikasi laboratorium [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pencitraan koheren parsial menurut formulasi hopkins; persamaan kerja TCC(f1,f2); satuan J_o; implikasi transisi kontinu ATF ke OTF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama J_o mengikuti standar [S3] ([S4]) untuk kajian pencitraan koheren parsial menurut formulasi hopkins.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait pencitraan koheren parsial menurut formulasi hopkins, terapkan TCC(f1,f2), lalu evaluasi transisi kontinu ATF ke OTF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumber cahaya dengan panjang gelombang pusat λ = 550,0 nm memiliki lebar spektral Δλ = 5,0 nm. Panjang koherensi temporal Lc = λ²/Δλ = 60,50 µm. Kunci jawaban: Lc = 60,50 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada fungsi koherensi silang transmisi (TCC) untuk iluminasi sumber luas pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 16.B ke 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter J_o ditafsirkan tanpa memperhatikan transisi kontinu ATF ke OTF pada konteks pencitraan koheren parsial menurut formulasi hopkins ([S3]).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Sudut Iluminasi Sumber terhadap Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D: pergeseran batas frekuensi efektif akibat iluminasi miring (NA_illum) (koherensi parsial dalam sistem fourier optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan pergeseran batas frekuensi efektif akibat iluminasi miring (NA_illum) pada pengaruh sudut iluminasi sumber terhadap resolusi sesuai kerangka [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian pergeseran batas frekuensi efektif akibat iluminasi miring (NA_illum); struktur faktor koherensi σ = NA_c/NA_obj; peran f_max = (NA_obj + NA_c)/λ; pengecekan prinsip iluminasi Köhler.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis f_max = (NA_obj + NA_c)/λ mengikuti standar [S4] ([S1]) untuk kajian pengaruh sudut iluminasi sumber terhadap resolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait pengaruh sudut iluminasi sumber terhadap resolusi, terapkan faktor koherensi σ = NA_c/NA_obj, lalu evaluasi prinsip iluminasi Köhler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumber cahaya dengan panjang gelombang pusat λ = 550,0 nm memiliki lebar spektral Δλ = 7,0 nm. Panjang koherensi temporal Lc = λ²/Δλ = 43,21 µm. Kunci jawaban: Lc = 43,21 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas pergeseran batas frekuensi efektif akibat iluminasi miring (NA_illum) pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 16.C ke 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter f_max = (NA_obj + NA_c)/λ ditafsirkan tanpa memperhatikan prinsip iluminasi Köhler pada konteks pengaruh sudut iluminasi sumber terhadap resolusi ([S4]).</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Bintik Laser (Speckle) dengan Reduksi Koherensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E: penggunaan diffuser berputar untuk menghaluskan derau koheren (koherensi parsial dalam sistem fourier optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca merumuskan penggunaan diffuser berputar untuk menghaluskan derau koheren pada mitigasi bintik laser (speckle) dengan reduksi koherensi berbasis bukti analitis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi penggunaan diffuser berputar untuk menghaluskan derau koheren; bentuk penurunan kontras speckle; makna C_speckle = 1/√N; relasi terhadap kualitas citra keluaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat analitis C_speckle = 1/√N mengikuti standar [S1] ([S2]) untuk kajian mitigasi bintik laser (speckle) dengan reduksi koherensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme kalkulasi: susun medan awal terkait mitigasi bintik laser (speckle) dengan reduksi koherensi, terapkan penurunan kontras speckle, lalu evaluasi kualitas citra keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumber cahaya dengan panjang gelombang pusat λ = 632,8 nm memiliki lebar spektral Δλ = 9,0 nm. Panjang koherensi temporal Lc = λ²/Δλ = 44,49 µm. Kunci jawaban: Lc = 44,49 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi terarah ke penggunaan diffuser berputar untuk menghaluskan derau koheren pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 16.D ke Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Ketidaktepatan lazim terlihat bila parameter C_speckle = 1/√N ditafsirkan tanpa memperhatikan kualitas citra keluaran pada konteks mitigasi bintik laser (speckle) dengan reduksi koherensi ([S1]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Modulasi Muka Gelombang: SLM dan Elemen Optik Difraktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras analog modern yang memodulasi amplitudo dan fasa langsung di bidang Fourier seperti SLM kristal cair dan DOE [S1], [S2].</p>
  <details>
  <summary><h3>A. Modulator Cahaya Spasial Kristal Cair (LC-SLM)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A: kendali fasa elektrik per piksel dengan pergeseran hingga 2π (modulasi muka gelombang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan kendali fasa elektrik per piksel dengan pergeseran hingga 2π pada modulator cahaya spasial kristal cair (lc-slm) untuk verifikasi laboratorium [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar kendali fasa elektrik per piksel dengan pergeseran hingga 2π; formulasi fx_Nyq = 1/(2p); batas parameter pitch p, N×N piksel; kaitan efisiensi orde nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pitch p, N×N piksel mengikuti standar [S2] ([S3]) untuk kajian modulator cahaya spasial kristal cair (lc-slm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait modulator cahaya spasial kristal cair (lc-slm), terapkan fx_Nyq = 1/(2p), lalu evaluasi efisiensi orde nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>SLM dengan pitch piksel p = 8,0 µm digunakan pada λ = 532,0 nm. Frekuensi Nyquist fx_Nyq = 1/(2p) = 62,50 siklus/mm dengan sudut difraksi maksimum θ_max = 1,91° (efisiensi DOE 2-level teoritis = 40,5%). Kunci jawaban: fx_Nyq = 62,50 siklus/mm; θ_max = 1,91°.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus kendali fasa elektrik per piksel dengan pergeseran hingga 2π pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 16 menuju 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter pitch p, N×N piksel ditafsirkan tanpa memperhatikan efisiensi orde nol pada konteks modulator cahaya spasial kristal cair (lc-slm) ([S2]).</p>
  </details>
  <details>
  <summary><h3>B. Sudut Difraksi Maksimum dan Replikasi Orde Tinggi SLM</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B: dampak struktur piksel diskret pada pembentukan bidang Fourier (modulasi muka gelombang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis dampak struktur piksel diskret pada pembentukan bidang Fourier pada sudut difraksi maksimum dan replikasi orde tinggi slm mengacu konvensi [S3] dan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip sudut difraksi maksimum dan replikasi orde tinggi slm; persamaan kerja selubung sinc(p fx); satuan θ_max ≈ λ/(2p); implikasi pemisahan orde replika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan θ_max ≈ λ/(2p) mengikuti standar [S3] ([S4]) untuk kajian sudut difraksi maksimum dan replikasi orde tinggi slm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait sudut difraksi maksimum dan replikasi orde tinggi slm, terapkan selubung sinc(p fx), lalu evaluasi pemisahan orde replika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>SLM dengan pitch piksel p = 10,0 µm digunakan pada λ = 532,0 nm. Frekuensi Nyquist fx_Nyq = 1/(2p) = 50,00 siklus/mm dengan sudut difraksi maksimum θ_max = 1,52° (efisiensi DOE 4-level teoritis = 81,1%). Kunci jawaban: fx_Nyq = 50,00 siklus/mm; θ_max = 1,52°.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup dampak struktur piksel diskret pada pembentukan bidang Fourier pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 17.A ke 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter θ_max ≈ λ/(2p) ditafsirkan tanpa memperhatikan pemisahan orde replika pada konteks sudut difraksi maksimum dan replikasi orde tinggi slm ([S3]).</p>
  </details>
  <details>
  <summary><h3>C. Cermin Terdeformasi (Deformable Mirrors) untuk Koreksi Fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C: kompensasi aberasi muka gelombang secara real-time di bidang pupil (modulasi muka gelombang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi kompensasi aberasi muka gelombang secara real-time di bidang pupil pada cermin terdeformasi (deformable mirrors) untuk koreksi fasa berbasis bukti analitis [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian kompensasi aberasi muka gelombang secara real-time di bidang pupil; struktur φ_kor = -φ_ab; peran stroke, jumlah aktuator; pengecekan peningkatan rasio Strehl.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif stroke, jumlah aktuator mengikuti standar [S4] ([S1]) untuk kajian cermin terdeformasi (deformable mirrors) untuk koreksi fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait cermin terdeformasi (deformable mirrors) untuk koreksi fasa, terapkan φ_kor = -φ_ab, lalu evaluasi peningkatan rasio Strehl.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>SLM dengan pitch piksel p = 12,0 µm digunakan pada λ = 632,8 nm. Frekuensi Nyquist fx_Nyq = 1/(2p) = 41,67 siklus/mm dengan sudut difraksi maksimum θ_max = 1,51° (efisiensi DOE 8-level teoritis = 95,0%). Kunci jawaban: fx_Nyq = 41,67 siklus/mm; θ_max = 1,51°.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada kompensasi aberasi muka gelombang secara real-time di bidang pupil pada optik koheren/parsial kontinu. Aspek mikroelektronika tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 17.B ke 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter stroke, jumlah aktuator ditafsirkan tanpa memperhatikan peningkatan rasio Strehl pada konteks cermin terdeformasi (deformable mirrors) untuk koreksi fasa ([S4]).</p>
  </details>
  <details>
  <summary><h3>D. Elemen Optik Difraktif (DOE) dan Kuantisasi Fasa Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D: hubungan jumlah tingkat fasa L dengan efisiensi difraksi maksimum (modulasi muka gelombang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung hubungan jumlah tingkat fasa L dengan efisiensi difraksi maksimum pada elemen optik difraktif (doe) dan kuantisasi fasa bertingkat dalam satuan SI baku [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi hubungan jumlah tingkat fasa L dengan efisiensi difraksi maksimum; bentuk η = sinc²(1/L); makna L = 2^m; relasi terhadap trade-off biaya fabrikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama L = 2^m mengikuti standar [S1] ([S2]) untuk kajian elemen optik difraktif (doe) dan kuantisasi fasa bertingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait elemen optik difraktif (doe) dan kuantisasi fasa bertingkat, terapkan η = sinc²(1/L), lalu evaluasi trade-off biaya fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>SLM dengan pitch piksel p = 14,0 µm digunakan pada λ = 532,0 nm. Frekuensi Nyquist fx_Nyq = 1/(2p) = 35,71 siklus/mm dengan sudut difraksi maksimum θ_max = 1,09° (efisiensi DOE 16-level teoritis = 98,7%). Kunci jawaban: fx_Nyq = 35,71 siklus/mm; θ_max = 1,09°.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada hubungan jumlah tingkat fasa L dengan efisiensi difraksi maksimum pada optik koheren/parsial kontinu. Algoritma citra komputer dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 17.C ke 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter L = 2^m ditafsirkan tanpa memperhatikan trade-off biaya fabrikasi pada konteks elemen optik difraktif (doe) dan kuantisasi fasa bertingkat ([S1]).</p>
  </details>
  <details>
  <summary><h3>E. Modulator Akusto-Optik (AOM) untuk Seleksi Frekuensi Temporal-Spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E: difraksi Bragg oleh gelombang ultrasonik berjalannya di kristal (modulasi muka gelombang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memetakan difraksi Bragg oleh gelombang ultrasonik berjalannya di kristal pada modulator akusto-optik (aom) untuk seleksi frekuensi temporal-spasial pada rezim paraksial [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek modulator akusto-optik (aom) untuk seleksi frekuensi temporal-spasial; ekspresi pergeseran frekuensi f_s; tinjauan θ_B = λ/(2Λ); dampak pemandu berkas cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol fisis θ_B = λ/(2Λ) mengikuti standar [S2] ([S3]) untuk kajian modulator akusto-optik (aom) untuk seleksi frekuensi temporal-spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: susun medan awal terkait modulator akusto-optik (aom) untuk seleksi frekuensi temporal-spasial, terapkan pergeseran frekuensi f_s, lalu evaluasi pemandu berkas cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>SLM dengan pitch piksel p = 16,0 µm digunakan pada λ = 632,8 nm. Frekuensi Nyquist fx_Nyq = 1/(2p) = 31,25 siklus/mm dengan sudut difraksi maksimum θ_max = 1,13° (efisiensi DOE 32-level teoritis = 99,7%). Kunci jawaban: fx_Nyq = 31,25 siklus/mm; θ_max = 1,13°.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian hanya mengupas difraksi Bragg oleh gelombang ultrasonik berjalannya di kristal pada optik koheren/parsial kontinu. Di luar domain DSP elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 17.D ke Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Penyimpangan hasil kerap disebabkan parameter θ_B = λ/(2Λ) ditafsirkan tanpa memperhatikan pemandu berkas cepat pada konteks modulator akusto-optik (aom) untuk seleksi frekuensi temporal-spasial ([S2]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Sistem Optika Fourier dan Batas Instrumentasi Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alur desain sistem 4f lengkap, toleransi optomekanik, dan batasan ketat antara pemrosesan analog optik versus domain digital [S1], [S2].</p>
  <details>
  <summary><h3>A. Metodologi Perancangan Sistem 4f dari Spesifikasi Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A: pemilihan f, D, λ, dan ukuran filter dari kebutuhan frekuensi spasial (sintesis sistem optika fourier dan batas instrumentasi fisik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengkuantifikasi pemilihan f, D, λ, dan ukuran filter dari kebutuhan frekuensi spasial pada metodologi perancangan sistem 4f dari spesifikasi resolusi dengan ketelitian numerik [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip metodologi perancangan sistem 4f dari spesifikasi resolusi; persamaan kerja cek SBP dan vignetting; satuan D ≥ 2 λ f fx_max; implikasi verifikasi batas paraksial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan D ≥ 2 λ f fx_max mengikuti standar [S3] ([S4]) untuk kajian metodologi perancangan sistem 4f dari spesifikasi resolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode pemecahan: susun medan awal terkait metodologi perancangan sistem 4f dari spesifikasi resolusi, terapkan cek SBP dan vignetting, lalu evaluasi verifikasi batas paraksial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perancangan sistem 4f memakai objek selebar L = 10 mm, lensa f = 200 mm, λ = 532,0 nm, dan batas frekuensi fx_max = 50 siklus/mm. Produk ruang-lebar pita satu dimensi SBP = L·2fx_max = 1.000 serta diameter minimum bidang filter D_min = 10,64 mm. Kunci jawaban: SBP = 1.000; D_min = 10,64 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang bahasan berhenti di pemilihan f, D, λ, dan ukuran filter dari kebutuhan frekuensi spasial pada optik koheren/parsial kontinu. Tanpa membahas FFT diskret (bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dari Bab 17 menuju 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kerap terjadi saat parameter D ≥ 2 λ f fx_max ditafsirkan tanpa memperhatikan verifikasi batas paraksial pada konteks metodologi perancangan sistem 4f dari spesifikasi resolusi ([S3]).</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Aberasi dan Kesesuaian Lensa Akromatik vs Planokonkaf</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B: pengurangan aberasi sferis pada bidang Fourier menggunakan dublet (sintesis sistem optika fourier dan batas instrumentasi fisik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memodelkan pengurangan aberasi sferis pada bidang Fourier menggunakan dublet pada anggaran aberasi dan kesesuaian lensa akromatik vs planokonkaf dalam satuan SI baku [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uraian pengurangan aberasi sferis pada bidang Fourier menggunakan dublet; struktur toleransi MTF desain; peran f/# ≥ 5; pengecekan pilihan kaca optik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti f/# ≥ 5 mengikuti standar [S4] ([S1]) untuk kajian anggaran aberasi dan kesesuaian lensa akromatik vs planokonkaf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: susun medan awal terkait anggaran aberasi dan kesesuaian lensa akromatik vs planokonkaf, terapkan toleransi MTF desain, lalu evaluasi pilihan kaca optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perancangan sistem 4f memakai objek selebar L = 20 mm, lensa f = 200 mm, λ = 532,0 nm, dan batas frekuensi fx_max = 50 siklus/mm. Produk ruang-lebar pita satu dimensi SBP = L·2fx_max = 2.000 serta diameter minimum bidang filter D_min = 10,64 mm. Kunci jawaban: SBP = 2.000; D_min = 10,64 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik dibatasi khusus pengurangan aberasi sferis pada bidang Fourier menggunakan dublet pada optik koheren/parsial kontinu. Tidak masuk ke teori kuantum medan.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 18.A ke 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tafsir sering berawal dari parameter f/# ≥ 5 ditafsirkan tanpa memperhatikan pilihan kaca optik pada konteks anggaran aberasi dan kesesuaian lensa akromatik vs planokonkaf ([S4]).</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Bidang Fourier dan Pengukuran dengan Target Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C: prosedur eksperimen validasi posisi fokus tepat dan skala fx (sintesis sistem optika fourier dan batas instrumentasi fisik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menganalisis prosedur eksperimen validasi posisi fokus tepat dan skala fx pada kalibrasi bidang fourier dan pengukuran dengan target resolusi guna perancangan bangku optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi prosedur eksperimen validasi posisi fokus tepat dan skala fx; bentuk pengukuran Δxf vs 1/d; makna USAF 1951; relasi terhadap akurasi penskalaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter dominan USAF 1951 mengikuti standar [S1] ([S2]) untuk kajian kalibrasi bidang fourier dan pengukuran dengan target resolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: susun medan awal terkait kalibrasi bidang fourier dan pengukuran dengan target resolusi, terapkan pengukuran Δxf vs 1/d, lalu evaluasi akurasi penskalaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perancangan sistem 4f memakai objek selebar L = 30 mm, lensa f = 200 mm, λ = 632,8 nm, dan batas frekuensi fx_max = 50 siklus/mm. Produk ruang-lebar pita satu dimensi SBP = L·2fx_max = 3.000 serta diameter minimum bidang filter D_min = 12,66 mm. Kunci jawaban: SBP = 3.000; D_min = 12,66 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup kerja mencakup prosedur eksperimen validasi posisi fokus tepat dan skala fx pada optik koheren/parsial kontinu. Pemrosesan piksel digital diserahkan ke Informatika.</p>
  <h4>Keterkaitan</h4>
  <p>Dari 18.B ke 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kerancuan konseptual muncul pada parameter USAF 1951 ditafsirkan tanpa memperhatikan akurasi penskalaan pada konteks kalibrasi bidang fourier dan pengukuran dengan target resolusi ([S1]).</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kebisingan Optik: Hamburan Debu, Speckle, dan Cahaya Liar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D: pengaruh partikel debu permukaan lensa pada bidang Fourier (sintesis sistem optika fourier dan batas instrumentasi fisik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi pengaruh partikel debu permukaan lensa pada bidang Fourier pada evaluasi kebisingan optik: hamburan debu, speckle, dan cahaya liar selaras literatur [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Aspek evaluasi kebisingan optik: hamburan debu, speckle, dan cahaya liar; ekspresi strategi pembersihan &amp; baffle; tinjauan SNR optik; dampak batas deteksi radiometrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kuantitatif SNR optik mengikuti standar [S2] ([S3]) untuk kajian evaluasi kebisingan optik: hamburan debu, speckle, dan cahaya liar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja analitis: susun medan awal terkait evaluasi kebisingan optik: hamburan debu, speckle, dan cahaya liar, terapkan strategi pembersihan &amp; baffle, lalu evaluasi batas deteksi radiometrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perancangan sistem 4f memakai objek selebar L = 40 mm, lensa f = 200 mm, λ = 532,0 nm, dan batas frekuensi fx_max = 50 siklus/mm. Produk ruang-lebar pita satu dimensi SBP = L·2fx_max = 4.000 serta diameter minimum bidang filter D_min = 10,64 mm. Kunci jawaban: SBP = 4.000; D_min = 10,64 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan terbatas pada pengaruh partikel debu permukaan lensa pada bidang Fourier pada optik koheren/parsial kontinu. Kecuali rekonstruksi hologram (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Dari 18.C ke 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan analisis sering terjadi akibat parameter SNR optik ditafsirkan tanpa memperhatikan batas deteksi radiometrik pada konteks evaluasi kebisingan optik: hamburan debu, speckle, dan cahaya liar ([S2]).</p>
  </details>
  <details>
  <summary><h3>E. Batas Disiplin: Pemrosesan Optik Analog vs Pengolahan Sinyal Digital</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E: perbandingan kecepatan cahaya dan paralelisme analog terhadap fleksibilitas digital (sintesis sistem optika fourier dan batas instrumentasi fisik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca menghitung perbandingan kecepatan cahaya dan paralelisme analog terhadap fleksibilitas digital pada batas disiplin: pemrosesan optik analog vs pengolahan sinyal digital untuk verifikasi laboratorium [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep dasar perbandingan kecepatan cahaya dan paralelisme analog terhadap fleksibilitas digital; formulasi transisi ke bidang 08 Ilmu Komputer; batas parameter latensi ~ L/c; kaitan kapan memilih optik analog.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku utama latensi ~ L/c mengikuti standar [S3] ([S4]) untuk kajian batas disiplin: pemrosesan optik analog vs pengolahan sinyal digital.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan derivasi: susun medan awal terkait batas disiplin: pemrosesan optik analog vs pengolahan sinyal digital, terapkan transisi ke bidang 08 Ilmu Komputer, lalu evaluasi kapan memilih optik analog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perancangan sistem 4f memakai objek selebar L = 50 mm, lensa f = 200 mm, λ = 632,8 nm, dan batas frekuensi fx_max = 50 siklus/mm. Produk ruang-lebar pita satu dimensi SBP = L·2fx_max = 5.000 serta diameter minimum bidang filter D_min = 12,66 mm. Kunci jawaban: SBP = 5.000; D_min = 12,66 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus dikunci pada perbandingan kecepatan cahaya dan paralelisme analog terhadap fleksibilitas digital pada optik koheren/parsial kontinu. Pencetakan hologram dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis akhir dari 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jebakan umum timbul bila parameter latensi ~ L/c ditafsirkan tanpa memperhatikan kapan memilih optik analog pada konteks batas disiplin: pemrosesan optik analog vs pengolahan sinyal digital ([S3]).</p>
  </details>
</details>
