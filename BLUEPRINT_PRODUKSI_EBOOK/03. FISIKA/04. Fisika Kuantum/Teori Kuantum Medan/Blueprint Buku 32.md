<h1>Dari Kuantum Partikel ke Kuantum Medan: Second Quantization</h1>

<h2>Identitas &amp; Batas Cakupan Buku 32</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Teori Kuantum Medan</p>
<p><strong>Konvensi Satuan &amp; Metrik:</strong> Kecuali dinyatakan dalam satuan SI untuk uji numerik, seluruh persamaan memakai satuan natural &hbar; = c = 1 dan metrik Minkowski g<sub>&mu;&nu;</sub> = diag(+1, &minus;1, &minus;1, &minus;1). Notasi turunan empat-vektor adalah &part;<sub>&mu;</sub> = (&part;<sub>t</sub>, &nabla;), sedangkan normal ordering ditulis :&hellip;:.</p>
<p><strong>Batas Cakupan:</strong> Membahas kegagalan mekanika kuantum partikel tunggal pada rezim relativistik, konstruksi ruang Fock, operator medan &phi;(x) dan &psi;(x), aljabar komutator serta antikomutator kanonik, normal ordering, Hamiltonian medan bebas, simetri Noether, teorema spin-statistik, serta pengantar transisi ke teori interaksi dan teori gangguan. <strong>Tidak</strong> membahas aplikasi benda terkondensasi (di luar cakupan buku ini), diagram Feynman tingkat loop penuh, renormalisasi non-Abelian, maupun gravitasi kuantum.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Peskin, M. E., &amp; Schroeder, D. V. (1995). <em>An Introduction to Quantum Field Theory</em>. Perseus Books / Westview Press. ISBN 978-0-201-50397-5. DOI: 10.1201/9780429503559.</li>
  <li>Schwartz, M. D. (2014). <em>Quantum Field Theory and the Standard Model</em>. Cambridge University Press. ISBN 978-1-107-03473-0. DOI: 10.1017/9781139540940.</li>
  <li>Weinberg, S. (1995). <em>The Quantum Theory of Fields, Volume I: Foundations</em>. Cambridge University Press. ISBN 978-0-521-55001-7.</li>
</ul>

<h2>Daftar Bab Buku 32</h2>
<details>
<summary><h2>Bab 1: Kegagalan Mekanika Kuantum Partikel Tunggal pada Rezim Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan alasan fisis dan matematis mengapa persamaan gelombang satu partikel tidak memadai saat energi kinetik sebanding dengan energi diam mc².</p>
  <details>
  <summary><h3>A. Ketidakcocokan Energi-Momentum Relativistik dan Persamaan Schrödinger</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi akar kegagalan persamaan Schrödinger terhadap transformasi Lorentz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan waktu orde pertama versus turunan ruang orde kedua dalam persamaan Schrödinger bebas.</li>
    <li>Batas energi relativistik E² = p²c² + m²c⁴ dibandingkan aproksimasi p²/(2m).</li>
    <li>Hilangnya kovariansi Lorentz dan ketidakmampuan mempertahankan kerucut cahaya kausal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E energi total (J atau GeV); p momentum tiga-vektor; m massa diam; c kelajuan cahaya vakum; &hbar; konstanta Planck tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan operator E = i&hbar;&part;<sub>t</sub> dan p = &minus;i&hbar;&nabla;. Substitusi ke E = p²/(2m) menghasilkan fungsi gelombang &psi;(x,t) yang tidak invarian terhadap boost Lorentz. Rujuk Peskin & Schroeder (1995, Bab 1–2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nisbah koreksi relativistik &minus;p⁴/(8m³c²) terhadap p²/(2m) untuk elektron dengan energi kinetik 511 keV. Latihan: tentukan momentum p (dalam MeV/c) ketika koreksi relativistik mencapai 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Dirac atau medan Klein-Gordon terkuantisasi; hanya membuktikan keterbatasan persamaan Schrödinger.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan bagi Subbab 1.B mengenai kegagalan interpretasi rapat probabilitas Klein-Gordon.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap substitusi akar kuadrat &radic;(p²c² + m²c⁴) menyelesaikan masalah lokalitas; padahal ekspansi deretnya mengandung turunan spasial orde tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Probabilitas Negatif pada Persamaan Klein-Gordon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis munculnya rapat arus ke-empat yang tidak definit positif pada persamaan Klein-Gordon satu partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi arus Noether empat-vektor j<sup>&mu;</sup> = i(&phi;*&part;<sup>&mu;</sup>&phi; &minus; &phi;&part;<sup>&mu;</sup>&phi;*).</li>
    <li>Tanda j<sup>0</sup> yang bergantung pada nilai awal &phi; dan &part;<sub>t</sub>&phi; secara independen.</li>
    <li>Keterkaitan antara rapat negatif dan solusi berenergi negatif E = &minus;&radic;(p² + m²).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>j<sup>&mu;</sup> arus empat-vektor; &rho; = j<sup>0</sup> komponen waktu; &phi; fungsi gelombang skalar kompleks; □ = &part;<sub>&mu;</sub>&part;<sup>&mu;</sup> operator d'Alembert.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)&phi; = 0, kalikan dengan &phi;* dan kurangkan konjugatnya untuk memperoleh &part;<sub>&mu;</sub>j<sup>&mu;</sup> = 0. Uji pada gelombang bidang &phi;(x) = N e<sup>&minus;iEt+ip&middot;x</sup> sehingga j<sup>0</sup> = 2E|N|². Rujuk Pauli & Weisskopf (1934) dan Schwartz (2014, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi j<sup>0</sup> untuk &phi; = N e<sup>+i|E|t&minus;ip&middot;x</sup> dengan |E| = 2m. Latihan: buktikan bahwa kombinasi linear mode positif dan negatif dapat memiliki j<sup>0</sup> = 0 secara lokal meski &phi; &ne; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkuantisasi ulang &phi; menjadi operator medan; reinterpretasi muatan listrik diserahkan ke Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan memotivasi diskusi laut Dirac serta produksi pasangan pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanda negatif j<sup>0</sup> dengan kesalahan aljabar; tanda itu adalah ciri inheren persamaan orde dua dalam waktu.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakstabilan Spektrum Energi Negatif dan Produksi Pasangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa batas ambang energi 2mc² memicu penciptaan pasangan partikel-antipartikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakstabilan kaskade radiatif menuju energi tak terbatas ke bawah tanpa mekanisme penahan.</li>
    <li>Ambang energi minimum &Delta;E = 2mc² dalam lokalisasi ruang skala panjang gelombang Compton &lambda;<sub>C</sub> = &hbar;/(mc).</li>
    <li>Pelanggaran asumsi konservasi jumlah partikel tunggal dalam eksperimen hamburan berenergi tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lambda;<sub>C</sub> = &hbar;/(mc) panjang gelombang Compton tereduksi; &Delta;x ketidakpastian posisi; &Delta;p ketidakpastian momentum; &Delta;E = 2mc² ambang pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip ketidakpastian Heisenberg &Delta;x&Delta;p &ge; &hbar;/2. Saat &Delta;x &le; &hbar;/(2mc), diperoleh &Delta;p &ge; mc sehingga fluktuasi energi &Delta;E &ge; c&Delta;p memadai untuk menciptakan pasangan e<sup>&minus;</sup>e<sup>+</sup>. Rujuk Peskin & Schroeder (1995, Bab 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang gelombang Compton tereduksi untuk elektron (m<sub>e</sub> = 0,511 MeV/c²) dan proton (m<sub>p</sub> = 938,3 MeV/c²). Latihan: tentukan batas skala &Delta;x agar produksi pasangan &mu;<sup>&minus;</sup>&mu;<sup>+</sup> (m<sub>&mu;</sub> = 105,7 MeV/c²) terbuka secara energetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi analisis pada argumen skala Heisenberg dan energi ambang; tidak menghitung tampang lintang e<sup>&minus;</sup>e<sup>+</sup>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kegagalan Klein-Gordon (Subbab 1.B) ke evaluasi kritis hipotesis laut Dirac (Subbab 1.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produksi pasangan hanya berlaku bagi fermion; pasangan boson skalar seperti &pi;<sup>+</sup>&pi;<sup>&minus;</sup> juga tercipta di atas ambang 2m<sub>&pi;</sub>c².</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan dan Keterbatasan Hipotesis Laut Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi keberhasilan historis laut Dirac sekaligus alasan fisika modern beralih ke teori medan kuantum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian keadaan berenergi negatif fermion berdasarkan prinsip larangan Pauli.</li>
    <li>Prediksi lubang bermuatan positif sebagai positron (Dirac 1928; terkonfirmasi Anderson 1932).</li>
    <li>Kegagalan laut Dirac untuk menjelaskan boson (tidak tunduk pada larangan Pauli) serta rapat muatan vakum tak hingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|0<sub>Dirac</sub>&rang; keadaan vakum laut terisi penuh; E &lt; &minus;mc² pita keadaan negatif; e<sup>+</sup> lubang bermuatan +e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kekosongan pada keadaan (E = &minus;|E|, p, s) sebagai partikel fisik bermuatan +e, energi +|E|, momentum &minus;p, dan spin berlawanan. Bandingkan dengan medan skalar bosonik yang tak memiliki larangan Pauli. Rujuk Weinberg (1995, Bab 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara skematis mengapa satu lubang di pita negatif meningkatkan muatan total sistem sebesar +e. Latihan: uraikan dua alasan mengapa hipotesis laut Dirac gagal diterapkan pada boson &pi;<sup>&plusmn;</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan bersifat konseptual dan historis; aljabar spinor Dirac formal dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan ambang pasangan (Subbab 1.C) dan mengantar pelanggaran kausalitas ruang luar kerucut cahaya (Subbab 1.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mekanika kuantum modern masih membutuhkan lautan elektron tak terhingga untuk mendefinisikan positron; teori medan kuantum tidak memerlukan lautan itu.</p>
  </details>
  <details>
  <summary><h3>E. Pelanggaran Kausalitas pada Propagator Partikel Tunggal Relativistik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa amplitudo perpindahan satu partikel relativistik tidak lenyap di luar kerucut cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi amplitudo U(t) = &lang;x|exp(&minus;iHt)|x<sub>0</sub>&rang; untuk H = &radic;(p² + m²).</li>
    <li>Ekspansi integral Fourier momentum dan perilaku asimtotik Bessel termodifikasi K<sub>1</sub>(mr).</li>
    <li>Akar pelanggaran kausalitas: &Delta;x² &minus; c²t² &lt; 0 menghasilkan peluruhan eksponensial e<sup>&minus;mr</sup> yang tak nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r = |x &minus; x<sub>0</sub>| jarak spasial; x&sup2; = t&sup2; &minus; r&sup2; interval Minkowski; K<sub>1</sub> fungsi Bessel termodifikasi orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi U(t) = (2&pi;)<sup>&minus;3</sup> &int; d³p e<sup>ip&middot;(x&minus;x<sub>0</sub>)&minus;it&radic;(p²+m²)</sup> pada t = 0 atau interval spacelike. Untuk mr &gg; 1, amplitudo meluruh sebagai exp(&minus;mr) namun tidak nol tepat. Rujuk Peskin & Schroeder (1995, Bab 2.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai exp(&minus;mr) untuk elektron pada jarak r = 10 &lambda;<sub>C</sub>. Latihan: bandingkan peluruhan pada r = 5 &lambda;<sub>C</sub> terhadap r = 20 &lambda;<sub>C</sub> dan jelaskan mengapa sinyal antar-peristiwa spacelike harus dibatalkan oleh antipartikel dalam QFT.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan operator medan [&phi;(x), &phi;(y)] = 0; pembatalan kausal penuh diuraikan pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan memotivasi transisi dari fungsi gelombang &psi;(x) menuju formalisme medan klasik pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap peluruhan eksponensial kecil berarti nol secara kausal; dalam teori relativistik, nilai non-nol sekecil apa pun pada interval spacelike melanggar prinsip relativitas khusus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dari Sistem Partikel Diskrit ke Kontinuum Medan Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan formalisme Lagrangian dan Hamiltonian klasik untuk medan kontinu melalui batas kontinuum rantai osilator harmonik terkopel.</p>
  <details>
  <summary><h3>A. Batas Kontinuum Rantai Osilator Harmonik Tergandeng</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rapat Lagrangian medan skalar bebas dari sistem N massa bermassa m yang dihubungkan pegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian diskrit rantai pegas dengan jarak setimbang a dan konstanta pegas k.</li>
    <li>Limit N &rarr; &infin;, a &rarr; 0 dengan rapat massa linear &mu; = m/a dan modulus &kappa; = ka dijaga tetap.</li>
    <li>Identifikasi perpindahan diskrit q<sub>i</sub>(t) menjadi medan kontinu &phi;(x,t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>q<sub>i</sub>(t) simpangan massa ke-i; a jarak antar-massa; k konstanta pegas; &mu; = m/a; &kappa; = ka; L = &int; dx &#x2112;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari L = &Sigma;<sub>i</sub> [½m q&#775;<sub>i</sub>² &minus; ½k(q<sub>i+1</sub> &minus; q<sub>i</sub>)²]. Substitusi (q<sub>i+1</sub> &minus; q<sub>i</sub>)/a &rarr; &part;<sub>x</sub>&phi; saat a &rarr; 0 menghasilkan &#x2112; = ½&mu;(&part;<sub>t</sub>&phi;)² &minus; ½&kappa;(&part;<sub>x</sub>&phi;)². Rujuk Schwartz (2014, Bab 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan kecepatan rambat gelombang c<sub>s</sub> = &radic;(&kappa;/&mu;) untuk rantai dengan m = 0,01 kg, a = 0,02 m, dan k = 50 N/m. Latihan: tambahkan potensial penambat lokal ½m&omega;<sub>0</sub>²q<sub>i</sub>² dan turunkan suku massa &minus;½m<sub>&phi;</sub>²&phi;² pada &#x2112;.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada satu dimensi ruang; generalisasi ke 3+1 dimensi dibahas di Subbab 2.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan mekanika klasik dengan bahasa medan kontinu yang dipakai di seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor a ketika mengganti penjumlahan &Sigma;<sub>i</sub> dengan integral &int; dx; hal itu menyebabkan satuan rapat Lagrangian menjadi salah.</p>
  </details>
  <details>
  <summary><h3>B. Aksi, Rapat Lagrangian, dan Persamaan Euler-Lagrange Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip aksi stasioner Hamilton untuk medan skalar klasik di ruang-waktu Minkowski 3+1 dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional aksi S[&phi;] = &int; d⁴x &#x2112;(&phi;, &part;<sub>&mu;</sub>&phi;).</li>
    <li>Variasi &delta;S = 0 dengan syarat batas &delta;&phi; = 0 pada batas ruang-waktu &part;&Omega;.</li>
    <li>Penurunan persamaan Euler-Lagrange kovarian &part;<sub>&mu;</sub>(&part;&#x2112;/&part;(&part;<sub>&mu;</sub>&phi;)) &minus; &part;&#x2112;/&part;&phi; = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S aksi; &#x2112; rapat Lagrangian (dimensi M⁴ pada satuan natural); d⁴x = dt d³x; &delta;&phi; variasi medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan integrasi parsial pada suku (&part;&#x2112;/&part;(&part;<sub>&mu;</sub>&phi;))&part;<sub>&mu;</sub>(&delta;&phi;) dan buang suku batas. Terapkan pada &#x2112; = ½(&part;<sub>&mu;</sub>&phi;)(&part;<sup>&mu;</sup>&phi;) &minus; ½m²&phi;² untuk memperoleh (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)&phi; = 0. Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa penambahan divergensi total &part;<sub>&mu;</sub>K<sup>&mu;</sup>(&phi;) pada &#x2112; tidak mengubah persamaan Euler-Lagrange. Latihan: turunkan persamaan gerak dari &#x2112; = ½(&part;<sub>&mu;</sub>&phi;)² &minus; ½m²&phi;² &minus; (&lambda;/4!)&phi;⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau turunan orde pertama dalam rapat Lagrangian; teori turunan tinggi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 2.A ke 3+1 dimensi dan menjadi dasar momentum konjugat di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menaikkan atau menurunkan indeks Lorentz sehingga tanda suku turunan ruang pada &part;<sub>&mu;</sub>&part;<sup>&mu;</sup> menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Momentum Konjugat dan Rapat Hamiltonian Klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rapat Hamiltonian klasik dari transformasi Legendre atas rapat Lagrangian medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi momentum konjugat kanonik &pi;(x) = &part;&#x2112;/&part;&phi;&#775;(x).</li>
    <li>Transformasi Legendre &#x210B; = &pi;&phi;&#775; &minus; &#x2112; dan Hamiltonian total H = &int; d³x &#x210B;.</li>
    <li>Persamaan Hamilton kanonik untuk medan: &phi;&#775; = &delta;H/&delta;&pi; dan &pi;&#775; = &minus;&delta;H/&delta;&phi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&pi;(x) kerapatan momentum konjugat; &#x210B; kerapatan Hamiltonian; &delta;/&delta;&phi; turunan fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan skalar bebas &#x2112; = ½&phi;&#775;² &minus; ½(&nabla;&phi;)² &minus; ½m²&phi;², hitung &pi; = &phi;&#775; lalu substitusikan ke &#x210B; untuk mendapatkan &#x210B; = ½&pi;² + ½(&nabla;&phi;)² + ½m²&phi;². Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara eksplisit bahwa seluruh tiga suku pada &#x210B; bernilai non-negatif untuk medan real &phi;. Latihan: hitung &pi; dan &#x210B; untuk medan kompleks dengan &#x2112; = |&part;<sub>&mu;</sub>&phi;|² &minus; m²|&phi;|².</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi tetap klasik; tidak ada operator atau hubungan komutasi pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kurung Poisson medan di Subbab 2.D dan kuantisasi kanonik di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacaukan momentum konjugat &pi;(x) dengan rapat momentum spasial lapangan T<sup>0i</sup> = &minus;&pi;&part;<sup>i</sup>&phi;; keduanya berbeda secara fisis maupun satuan.</p>
  </details>
  <details>
  <summary><h3>D. Turunan Fungsional dan Kurung Poisson Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan aljabar kurung Poisson waktu-sama bagi fungsional medan kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma turunan fungsional &delta;&phi;(x)/&delta;&phi;(y) = &delta;<sup>(3)</sup>(x &minus; y).</li>
    <li>Definisi kurung Poisson {F, G}<sub>PB</sub> = &int; d³z [(&delta;F/&delta;&phi;) (&delta;G/&delta;&pi;) &minus; (&delta;F/&delta;&pi;) (&delta;G/&delta;&phi;)].</li>
    <li>Kurung Poisson fundamental waktu-sama {&phi;(x,t), &pi;(y,t)}<sub>PB</sub> = &delta;<sup>(3)</sup>(x &minus; y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&delta;<sup>(3)</sup>(x &minus; y) fungsi delta Dirac tiga dimensi; {&middot;,&middot;}<sub>PB</sub> kurung Poisson klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung {&phi;(x,t), H}<sub>PB</sub> dan {&pi;(x,t), H}<sub>PB</sub> menggunakan aturan rantai turunan fungsional untuk membuktikan kembali persamaan gerak Klein-Gordon. Rujuk Weinberg (1995, Bab 7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan identitas Jacobi untuk kurung Poisson tiga fungsional medan. Latihan: evaluasi {&phi;(x,t), P<sub>i</sub>}<sub>PB</sub> dengan P<sub>i</sub> = &minus;&int; d³y &pi;&part;<sub>i</sub>&phi; dan tafsirkan hasilnya sebagai generator translasi ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sistem tanpa kendala (unconstrained); kurung Dirac untuk teori gauge dibahas sepintas pada pengantar Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan aljabar langsung menuju penggantian {&middot;,&middot;}<sub>PB</sub> &rarr; (1/i&hbar;)[&middot;,&middot;] di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan label waktu-sama t pada kurung Poisson fundamental; pada waktu berbeda kurung Poisson melibatkan fungsi propagator klasik yang tidak berupa fungsi delta.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Dimensi Massa Medan dalam Satuan Natural</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan dimensi massa kanonik seluruh medan dan konstanta kopling dalam ruang-waktu d dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi aksi tak berdimensi [S] = M<sup>0</sup> dan [d<sup>d</sup>x] = M<sup>&minus;d</sup>.</li>
    <li>Penurunan [&#x2112;] = M<sup>d</sup>, [&phi;] = M<sup>(d&minus;2)/2</sup>, dan [&psi;] = M<sup>(d&minus;1)/2</sup>.</li>
    <li>Implikasi dimensi kopling g pada &phi;⁴ (tak berdimensi di d = 4) dan &phi;³ (berdimensi M di d = 4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>[X] dimensi massa besaran X dalam satuan &hbar; = c = 1; d dimensi ruang-waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan dimensi suku kinetik [&int; d⁴x (&part;&phi;)²] = M<sup>0</sup> sehingga &minus;4 + 2 + 2[&phi;] = 0 &rarr; [&phi;] = M<sup>1</sup>. Lakukan hal sama untuk suku interaksi &lambda;&phi;<sup>n</sup>. Rujuk Schwartz (2014, Bab 3 &amp; 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan dimensi massa kopling Yukawa y dalam y&psi;&#772;&psi;&phi; di d = 4 dimensi. Latihan: hitung dimensi massa [&phi;] dan [&lambda;] untuk teori &lambda;&phi;⁴ di d = 3 dan d = 6 dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup renormalisasi; analisis dimensi hanya memprediksi sifat kopling pada tingkat klasik/pohon.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu validasi konsistensi setiap ekspresi Lagrangian pada Bab 3 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dimensi massa untuk &part;<sub>&mu;</sub> sebagai M<sup>&minus;1</sup>; padahal &part;<sub>&mu;</sub> = &part;/&part;x<sup>&mu;</sup> berdimensi M<sup>+1</sup>.</p>
  </details>
  <details>
  <summary><h3>F. Gelombang Bidang Klasik dan Dekomposisi Mode Fourier</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mewakili solusi umum persamaan Klein-Gordon klasik sebagai superposisi osilator harmonik terlepas di ruang momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi transformasi Fourier spasial &phi;(x,t) = &int; (d³p/(2&pi;)³) &phi;&#771;(p,t) e<sup>ip&middot;x</sup>.</li>
    <li>Persamaan osilator harmonik terlepas (&part;<sub>t</sub>² + &omega;<sub>p</sub>²)&phi;&#771;(p,t) = 0 dengan &omega;<sub>p</sub> = &radic;(p² + m²).</li>
    <li>Syarat realitas &phi;(x) = &phi;*(x) yang mengaitkan koefisien mode a(p) dan a*(p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>p</sub> = &radic;(p² + m²) frekuensi sudut mode p; a(p) amplitudo mode gelombang positif; a*(p) konjugat kompleks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &phi;(x,t) = &int; [d³p/(2&pi;)³] (1/&radic;(2&omega;<sub>p</sub>)) [a(p)e<sup>&minus;ip&middot;x</sup> + a*(p)e<sup>ip&middot;x</sup>] ke dalam H klasik untuk mendapatkan H = &int; [d³p/(2&pi;)³] &omega;<sub>p</sub> |a(p)|². Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi normalisasi faktor 1/&radic;(2&omega;<sub>p</sub>) sehingga integral &int; d³x e<sup>i(p&minus;q)&middot;x</sup> = (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q) menghasilkan bentuk kanonik. Latihan: tuliskan ekspansi serupa untuk &pi;(x,t) = &phi;&#775;(x,t).</p>
  <h4>Batas Cakupan</h4>
  <p>Amplitudo a(p) masih berupa bilangan kompleks klasik, belum dinaikkan menjadi operator penciptaan-pemusnahan.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan mode Fourier ini adalah cetakan biru langsung bagi operator medan terkuantisasi di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mempertahankan faktor 1/&radic;(2&omega;<sub>p</sub>) saat membandingkan kovariansi ukuran Lorentz-invarian d³p/[(2&pi;)³ 2&omega;<sub>p</sub>].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Simetri Kontinu dan Teorema Noether dalam Teori Medan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan simetri kontinu Lagrangian dengan hukum kekekalan energi, momentum, momentum sudut, dan muatan internal.</p>
  <details>
  <summary><h3>A. Teorema Noether untuk Transformasi Internal Kontinu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan arus terkonservasi dari invariansi aksi terhadap transformasi medan lokal tanpa mengubah koordinat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi infinitesimal &phi;<sub>a</sub> &rarr; &phi;<sub>a</sub> + &alpha;&Delta;&phi;<sub>a</sub> dengan &alpha; parameter konstan.</li>
    <li>Syarat kuasi-invariansi &delta;&#x2112; = &alpha;&part;<sub>&mu;</sub>&#x2130;<sup>&mu;</sup>.</li>
    <li>Definisi arus Noether j<sup>&mu;</sup> = (&part;&#x2112;/&part;(&part;<sub>&mu;</sub>&phi;<sub>a</sub>))&Delta;&phi;<sub>a</sub> &minus; &#x2130;<sup>&mu;</sup> dan hukum konservasi &part;<sub>&mu;</sub>j<sup>&mu;</sup> = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&alpha; parameter transformasi kontinu; &Delta;&phi;<sub>a</sub> variasi medan; &#x2130;<sup>&mu;</sup> suku batas divergensi total; Q = &int; d³x j<sup>0</sup> muatan terkonservasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan dQ/dt = &int; d³x &part;<sub>0</sub>j<sup>0</sup> = &minus;&int; d³x &nabla;&middot;j = 0 bila medan lenyap cukup cepat pada tak hingga spasial. Terapkan pada simetri U(1) medan skalar kompleks. Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung arus j<sup>&mu;</sup> dan muatan Q untuk transformasi &phi; &rarr; e<sup>&minus;i&alpha;</sup>&phi; pada medan Klein-Gordon kompleks. Latihan: turunkan arus untuk simetri internal SO(3) pada triplet medan skalar real &phi;<sub>1,2,3</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada simetri global (&alpha; konstan); simetri gauge lokal (&alpha;(x)) dibahas singkat di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Lagrangian kovarian (Bab 2) dan menjadi alat pembentuk generator translasi serta muatan di Bab 5 dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharuskan &delta;&#x2112; = 0 tepat padahal syarat cukup teorema Noether hanyalah &delta;&#x2112; berupa divergensi total &alpha;&part;<sub>&mu;</sub>&#x2130;<sup>&mu;</sup>.</p>
  </details>
  <details>
  <summary><h3>B. Tensor Energi-Momentum Kanonik dari Invariansi Translasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tensor energi-momentum T<sup>&mu;&nu;</sup> sebagai arus Noether akibat simetri translasi ruang-waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi koordinat x<sup>&mu;</sup> &rarr; x<sup>&mu;</sup> + a<sup>&mu;</sup> yang menginduksi &delta;&phi; = &minus;a<sup>&nu;</sup>&part;<sub>&nu;</sub>&phi;.</li>
    <li>Ekspresi T<sup>&mu;&nu;</sup> = (&part;&#x2112;/&part;(&part;<sub>&mu;</sub>&phi;))&part;<sup>&nu;</sup>&phi; &minus; g<sup>&mu;&nu;</sup>&#x2112;.</li>
    <li>Identifikasi T<sup>00</sup> = &#x210B; sebagai kerapatan energi dan T<sup>0i</sup> sebagai kerapatan momentum spasial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sup>&mu;&nu;</sup> tensor energi-momentum kanonik; P<sup>&nu;</sup> = &int; d³x T<sup>0&nu;</sup> empat-momentum total medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi T<sup>00</sup> dan T<sup>0i</sup> untuk medan skalar real bebas dan buktikan &part;<sub>&mu;</sub>T<sup>&mu;&nu;</sup> = 0 menggunakan persamaan Euler-Lagrange. Rujuk Schwartz (2014, Bab 3.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa P<sup>0</sup> = H dan P<sup>i</sup> = &minus;&int; d³x &pi;&part;<sup>i</sup>&phi; untuk medan skalar real. Latihan: hitung T<sup>&mu;&nu;</sup> medan elektromagnetik bebas dan tunjukkan mengapa versi kanoniknya belum simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan perbaikan Belinfante-Rosenfeld hanya disinggung sebagai catatan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan operator momentum total P<sup>&mu;</sup> yang diperlukan saat mengkuantisasi medan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tensor energi-momentum kanonik selalu simetris T<sup>&mu;&nu;</sup> = T<sup>&nu;&mu;</sup>; untuk medan ber-spin &ge; 1/2 diperlukan suku divergensi tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Lorentz dan Tensor Momentum Sudut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan arus terkonservasi momentum sudut orbital dan intrinsik akibat simetri rotasi dan boost.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Lorentz infinitesimal &Lambda;<sup>&mu;</sup><sub>&nu;</sub> = &delta;<sup>&mu;</sup><sub>&nu;</sub> + &omega;<sup>&mu;</sup><sub>&nu;</sub> dengan &omega;<sub>&mu;&nu;</sub> = &minus;&omega;<sub>&nu;&mu;</sub>.</li>
    <li>Konstruksi arus tensor M<sup>&mu;&rho;&sigma;</sup> = x<sup>&rho;</sup>T<sup>&mu;&sigma;</sup> &minus; x<sup>&sigma;</sup>T<sup>&mu;&rho;</sup> + S<sup>&mu;&rho;&sigma;</sup>.</li>
    <li>Enam muatan terkonservasi: tiga momentum sudut J<sub>i</sub> dan tiga generator boost K<sub>i</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>&mu;&nu;</sub> parameter antisimetris Lorentz; M<sup>&mu;&rho;&sigma;</sup> rapat arus momentum sudut; S<sup>&mu;&rho;&sigma;</sup> kontribusi spin intrinsik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invariansi &#x2112; di bawah x'<sup>&mu;</sup> = x<sup>&mu;</sup> + &omega;<sup>&mu;</sup><sub>&nu;</sub>x<sup>&nu;</sup> untuk menurunkan konservasi &part;<sub>&mu;</sub>M<sup>&mu;&rho;&sigma;</sup> = 0. Rujuk Weinberg (1995, Bab 7.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa komponen J<sub>3</sub> = &int; d³x (x<sup>1</sup>T<sup>02</sup> &minus; x<sup>2</sup>T<sup>01</sup>) untuk medan skalar real sesuai dengan momentum sudut orbital biasa. Latihan: identifikasi bagian spin S<sup>&mu;&rho;&sigma;</sup> pada medan vektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan ekspresi klasik; representasi spinor grup Lorentz dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya simetri translasi (Subbab 3.B) menuju struktur penuh aljabar Poincaré pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa boost Lorentz juga menghasilkan kuantitas terkonservasi K<sub>i</sub> yang bergantung eksplisit pada waktu t melalui suku tP<sub>i</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Diskrit: Paritas (P), Konjugasi Muatan (C), dan Pembalikan Waktu (T)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat transformasi medan klasik terhadap operator diskrit P, C, dan T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi paritas spasial (t, x) &rarr; (t, &minus;x) pada skalar sejati vs pseudoskalar.</li>
    <li>Aksi konjugasi muatan C: &phi; &rarr; &phi;* pada medan skalar kompleks.</li>
    <li>Aksi pembalikan waktu T: (t, x) &rarr; (&minus;t, x) dan sifat anti-uniternya pada teori kuantum kelak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P paritas; C konjugasi muatan; T pembalikan waktu; &eta;<sub>P</sub> = &plusmn;1 paritas intrinsik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji invariansi &#x2112; = |&part;<sub>&mu;</sub>&phi;|² &minus; m²|&phi;|² di bawah masing-masing transformasi P, C, dan T secara terpisah. Rujuk Peskin & Schroeder (1995, Bab 3.6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa tanda transformasi suku interaksi pseudoskalar g&phi;&psi;&#772;&gamma;<sup>5</sup>&psi; di bawah P. Latihan: tunjukkan mengapa suku &lambda;&phi;³ pada skalar real mempertahankan invariansi P bila &phi; adalah skalar sejati, tetapi melanggarnya bila &phi; pseudoskalar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema CPT umum; hanya membangun klasifikasi medan klasik dan pengantar operator diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Membekali analisis simetri medan kompleks (Bab 7) dan medan Dirac (Bab 11–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan operator T sebagai operator linear uniter biasa; dalam teori kuantum T bersifat anti-uniter agar energi tetap positif.</p>
  </details>
  <details>
  <summary><h3>E. Arus Terkonservasi dalam Teori Medan Interaksi dan Muatan Noether</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji bagaimana penambahan suku interaksi mempertahankan atau merusak hukum kekekalan klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi suku interaksi yang invarian terhadap U(1), SO(N), atau Z<sub>2</sub>.</li>
    <li>Pemecahan simetri eksplisit versus simetri yang tetap eksak saat &lambda; &ne; 0.</li>
    <li>Makna fisis konservasi muatan saat terjadi penciptaan dan pemusnahan partikel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>2</sub> simetri diskrit &phi; &rarr; &minus;&phi;; U(1) simetri fase global; &lambda;(|&phi;|²)² potensial interaksi kuartik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan V(&phi;) = &lambda;(&phi;*&phi;)² pada medan skalar kompleks dan verifikasi bahwa arus j<sup>&mu;</sup> = i(&phi;*&part;<sup>&mu;</sup>&phi; &minus; &phi;&part;<sup>&mu;</sup>&phi;*) tetap memenuhi &part;<sub>&mu;</sub>j<sup>&mu;</sup> = 0. Rujuk Schwartz (2014, Bab 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah suku interaksi &mu;(&phi;³ + &phi;*³) mempertahankan simetri U(1) global atau hanya menyisakan subgrup Z<sub>3</sub>. Latihan: tentukan muatan yang terkonservasi pada interaksi g&phi;<sub>1</sub>&phi;<sub>2</sub>*&phi;<sub>3</sub> + h.c.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas simetri spontan (Goldstone/Higgs) maupun anomali kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka simetri klasik Bab 3 sebelum memasuki struktur ruang Fock pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap suku interaksi merusak konservasi arus; selama V hanya bergantung pada invarian seperti |&phi;|², arus Noether tetap sama persis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang Fock dan Sistem Banyak Partikel Identik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun ruang Hilbert untuk jumlah partikel variabel (ruang Fock) serta memperkenalkan operator penciptaan dan pemusnahan bagi boson dan fermion.</p>
  <details>
  <summary><h3>A. Keterbatasan Ruang Hilbert N-Partikel Tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ruang tensor N-partikel tunggal tidak sanggup menampung proses relativistik penciptaan dan peluruhan partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur ruang simetris &Sscr;(&Hscr;<sup>&otimes;N</sup>) untuk boson dan antisimetris &Ascr;(&Hscr;<sup>&otimes;N</sup>) untuk fermion.</li>
    <li>Ledakan kombinatorik simetrisasi manual saat N besar atau berubah selama interaksi.</li>
    <li>Kebutuhan atas jumlah langsung seluruh sektor N dari vakum N = 0 hingga N &rarr; &infin;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Hscr; ruang Hilbert satu partikel; &Sscr; proyektor simetrisasi; &Ascr; proyektor antisimetrisasi; &Fscr; ruang Fock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan &Fscr; = &bigoplus;<sub>N=0</sub><sup>&infin;</sup> &Hscr;<sub>N</sub> dengan &Hscr;<sub>0</sub> = &#x2102;|0&rang; adalah sektor vakum berdimensi satu. Hitung jumlah komponen bebas untuk tiga boson dan tiga fermion dalam empat orbital. Rujuk Weinberg (1995, Bab 4.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dimensi ruang keadaan 3 boson dan 3 fermion yang menempati 4 mode energi berbeda. Latihan: tuliskan keadaan antisimetris ternormalisasi untuk dua fermion di mode p<sub>1</sub> dan p<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada struktur aljabar ruang keadaan abstrak; belum mengaitkan indeks mode dengan medan lokal ruang-waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi representasi bilangan okupasi di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keadaan vakum |0&rang; dengan vektor nol 0 dalam ruang Hilbert; |0&rang; memiliki norma &lang;0|0&rang; = 1.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Bilangan Okupasi dan Aljabar Bosonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan operator penciptaan a<sup>&dagger;</sup><sub>p</sub> dan pemusnahan a<sub>p</sub> untuk boson identik beserta relasi komutasi kanoniknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi vektor basis |n<sub>1</sub>, n<sub>2</sub>, &hellip;&rang; dengan n<sub>k</sub> &isin; {0, 1, 2, &hellip;}.</li>
    <li>Relasi komutasi [a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] = &delta;<sub>pq</sub>, [a<sub>p</sub>, a<sub>q</sub>] = 0, [a<sup>&dagger;</sup><sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] = 0.</li>
    <li>Aksi operator jumlah N<sub>p</sub> = a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub> dan konstruksi keadaan N-partikel dari vakum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sup>&dagger;</sup><sub>p</sub> operator penciptaan; a<sub>p</sub> operator pemusnahan; n<sub>p</sub> bilangan okupasi mode p; N = &Sigma;<sub>p</sub> N<sub>p</sub> operator jumlah total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dari [a, a<sup>&dagger;</sup>] = 1 dan a|0&rang; = 0 bahwa |n&rang; = (n!)<sup>&minus;1/2</sup>(a<sup>&dagger;</sup>)<sup>n</sup>|0&rang; memenuhi &lang;m|n&rang; = &delta;<sub>mn</sub> serta a<sup>&dagger;</sup>|n&rang; = &radic;(n+1)|n+1&rang;. Rujuk Fock (1932) dan Schwartz (2014, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi nilai harap &lang;2|a<sup>&dagger;</sup>a a<sup>&dagger;</sup>a|2&rang; dan &lang;2|a a<sup>&dagger;</sup>|2&rang;. Latihan: buktikan bahwa untuk boson, [N<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] = &delta;<sub>pq</sub>a<sup>&dagger;</sup><sub>q</sub> dan tafsirkan maknanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Indeks mode masih diskrit (volume kotak V hingga); normalisasi kontinuum Lorentz-invarian dibahas di Subbab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan ruang Fock (Subbab 4.A) dan dikontraskan dengan aljabar fermionik pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/&radic;(n!) saat menormalisasi keadaan bosonik terisi ganda sehingga probabilitas transisi terhitung terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Aljabar Fermionik dan Prinsip Larangan Pauli</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun operator penciptaan dan pemusnahan fermion dengan relasi antikomutasi Jordan-Wigner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi antikomutasi kanonik {b<sub>p</sub>, b<sup>&dagger;</sup><sub>q</sub>} = &delta;<sub>pq</sub>, {b<sub>p</sub>, b<sub>q</sub>} = 0, {b<sup>&dagger;</sup><sub>p</sub>, b<sup>&dagger;</sup><sub>q</sub>} = 0.</li>
    <li>Pembuktian langsung (b<sup>&dagger;</sup><sub>p</sub>)² = 0 sehingga n<sub>p</sub> &isin; {0, 1}.</li>
    <li>Konvensi pengurutan kanonik indeks mode untuk menentukan tanda (&minus;1) pada keadaan banyak fermion.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>{A, B} = AB + BA antikomutator; b<sup>&dagger;</sup><sub>p</sub>, b<sub>p</sub> operator penciptaan/pemusnahan fermion.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa N<sub>p</sub>² = b<sup>&dagger;</sup><sub>p</sub>b<sub>p</sub>b<sup>&dagger;</sup><sub>p</sub>b<sub>p</sub> = b<sup>&dagger;</sup><sub>p</sub>(1 &minus; b<sup>&dagger;</sup><sub>p</sub>b<sub>p</sub>)b<sub>p</sub> = N<sub>p</sub> sehingga nilai eigennya hanya 0 atau 1. Rujuk Jordan & Wigner (1928) dan Weinberg (1995, Bab 4.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil kerja b<sub>2</sub> pada keadaan terurut b<sup>&dagger;</sup><sub>1</sub>b<sup>&dagger;</sup><sub>2</sub>b<sup>&dagger;</sup><sub>3</sub>|0&rang; dan catat tanda negatif yang muncul. Latihan: buktikan [N<sub>p</sub>, b<sup>&dagger;</sup><sub>q</sub>] = &delta;<sub>pq</sub>b<sup>&dagger;</sup><sub>q</sub> tetap berupa komutator meski b<sup>&dagger;</sup> memenuhi antikomutator.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas spinor Dirac; indeks p dianggap merangkum momentum dan spin secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aljabar bosonik (Subbab 4.B) dan menyiapkan konstruksi operator satu-badan dan dua-badan di Subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan dua operator penciptaan fermion tanpa membalik tanda; hal ini merusak tanda interferensi pada matriks hamburan.</p>
  </details>
  <details>
  <summary><h3>D. Operator Satu-Badan dan Dua-Badan dalam Bahasa Second Quantization</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan operator simetris satu-badan dan dua-badan dari bentuk N-partikel ke ekspresi universal ruang Fock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi operator satu-badan O<sub>1</sub> = &Sigma;<sub>i,j</sub> &lang;i|o<sub>1</sub>|j&rang; a<sup>&dagger;</sup><sub>i</sub>a<sub>j</sub>.</li>
    <li>Ekspresi operator dua-badan O<sub>2</sub> = ½&Sigma;<sub>i,j,k,l</sub> &lang;ij|o<sub>2</sub>|kl&rang; a<sup>&dagger;</sup><sub>i</sub>a<sup>&dagger;</sup><sub>j</sub>a<sub>l</sub>a<sub>k</sub>.</li>
    <li>Keunggulan ekspresi independen-N dan sifat pengurutan indeks pada fermion.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;i|o<sub>1</sub>|j&rang; elemen matriks satu-partikel; &lang;ij|o<sub>2</sub>|kl&rang; elemen matriks dua-partikel tak tersimetrisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kerja O<sub>1</sub> pada keadaan dua fermion b<sup>&dagger;</sup><sub>&alpha;</sub>b<sup>&dagger;</sup><sub>&beta;</sub>|0&rang; dan tunjukkan hasilnya setara dengan o<sub>1</sub>(1) + o<sub>1</sub>(2). Perhatikan urutan terbalik a<sub>l</sub>a<sub>k</sub> pada O<sub>2</sub> agar tanda fermion konsisten. Rujuk Weinberg (1995, Bab 4.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan operator momentum total P dan energi kinetik T bebas dalam basis momentum diskrit. Latihan: buktikan bahwa O<sub>2</sub> menghasilkan faktor 1/2 yang tepat tanpa double counting saat bekerja pada keadaan dua partikel |&alpha;&beta;&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada interaksi non-relativistik antar-partikel sebagai latihan aljabar; interaksi lokal relativistik dibahas pada Bab 14–16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi mekanika kuantum lanjut dengan operator medan lokal &psi;(x) di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis urutan indeks operator dua-badan fermion sebagai a<sup>&dagger;</sup><sub>i</sub>a<sup>&dagger;</sup><sub>j</sub>a<sub>k</sub>a<sub>l</sub> yang membalik tanda elemen matriks langsung.</p>
  </details>
  <details>
  <summary><h3>E. Normalisasi Kontinuum Lorentz-Invarian pada Ruang Fock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi normalisasi kotak diskrit menjadi normalisasi kontinuum yang kovarian terhadap transformasi Lorentz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi &Sigma;<sub>p</sub> &rarr; V &int; d³p/(2&pi;)³ dan &delta;<sub>pq</sub> &rarr; (2&pi;)³&delta;<sup>(3)</sup>(p &minus; q)/V.</li>
    <li>Keadaan satu partikel kovarian |p&rang; = &radic;(2&omega;<sub>p</sub>) a<sup>&dagger;</sup><sub>p</sub>|0&rang; dengan &lang;p|q&rang; = 2&omega;<sub>p</sub>(2&pi;)³&delta;<sup>(3)</sup>(p &minus; q).</li>
    <li>Ukuran integrasi Lorentz-invarian d³p/[(2&pi;)³ 2&omega;<sub>p</sub>] = &int; d⁴p/(2&pi;)⁴ (2&pi;)&delta;(p² &minus; m²)&theta;(p<sup>0</sup>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>p</sub> = E<sub>p</sub> = &radic;(p² + m²); &theta;(p<sup>0</sup>) fungsi tangga Heaviside; |p&rang; keadaan ternormalisasi Lorentz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan invariansi Lorentz d³p/(2E<sub>p</sub>) dengan mengevaluasi &int; d⁴p &delta;(p² &minus; m²)&theta;(p<sup>0</sup>) menggunakan identitas &delta;(f(p<sup>0</sup>)) = &delta;(p<sup>0</sup> &minus; E<sub>p</sub>)/|2p<sup>0</sup>|. Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan transformasi faktor 2E<sub>p</sub>&delta;<sup>(3)</sup>(p &minus; q) di bawah boost sepanjang sumbu-z dengan kecepatan &beta;. Latihan: konversi operator identitas &int; d³p/(2&pi;)³ |p&rang;<sub>NR</sub>&lang;p|<sub>NR</sub> ke bentuk kovarian.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada partikel bermassa m &gt; 0; kasus limit tak bermassa m &rarr; 0 membutuhkan kehati-hatian inframerah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi bahasa baku seluruh kuantisasi medan skalar (Bab 5) dan spinor (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi normalisasi Peskin-Schroeder (faktor &radic;(2E<sub>p</sub>) di dalam definisi keadaan) dengan konvensi Weinberg tanpa menyesuaikan faktor (2&pi;)³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kuantisasi Kanonik Medan Skalar Real Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan kuantisasi kanonik pada medan Klein-Gordon real, menurunkan operator medan &phi;(x), Hamiltonian ruang momentum, serta sifat normal ordering.</p>
  <details>
  <summary><h3>A. Postulat Komutasi Kanonik Waktu-Sama untuk Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengangkat medan klasik &phi;(x,t) dan momentum konjugat &pi;(x,t) menjadi operator pada ruang Fock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Promosi {&phi;(x,t), &pi;(y,t)}<sub>PB</sub> = &delta;<sup>(3)</sup>(x &minus; y) menjadi [&phi;(x,t), &pi;(y,t)] = i&delta;<sup>(3)</sup>(x &minus; y).</li>
    <li>Hubungan [&phi;(x,t), &phi;(y,t)] = 0 dan [&pi;(x,t), &pi;(y,t)] = 0 pada waktu yang sama.</li>
    <li>Persamaan gerak Heisenberg i&part;<sub>t</sub>&phi; = [&phi;, H] dan i&part;<sub>t</sub>&pi; = [&pi;, H].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;(x), &pi;(x) operator Hermitian pada gambaran Heisenberg; H Hamiltonian kuantum medan bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi komutator [&phi;(x,t), H] dengan H = &int; d³y [½&pi;² + ½(&nabla;&phi;)² + ½m²&phi;²] dan tunjukkan kembali &phi;&#775; = &pi; serta &pi;&#775; = (&nabla;² &minus; m²)&phi;. Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi secara eksplisit bahwa operator medan &phi;(x,t) tetap memenuhi (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)&phi;(x,t) = 0 sebagai persamaan operator. Latihan: periksa dimensi massa [&phi;(x,t)] dan [&pi;(x,t)] dari relasi komutasi waktu-sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan skalar real bebas (&phi;<sup>&dagger;</sup> = &phi;); medan kompleks dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kurung Poisson (Bab 2.D) dan normalisasi ruang Fock (Bab 4.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap [&phi;(x), &pi;(y)] = i&delta;<sup>(3)</sup>(x&minus;y) berlaku untuk dua waktu berbeda x<sup>0</sup> &ne; y<sup>0</sup>; relasi tersebut hanya berlaku pada permukaan waktu-sama (equal-time).</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Mode Operator Medan &phi;(x) dan Komutator a<sub>p</sub>, a<sup>&dagger;</sup><sub>p</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi antara relasi komutasi ruang posisi dan relasi komutasi ruang momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi &phi;(x) = &int; [d³p/(2&pi;)³] (1/&radic;(2&omega;<sub>p</sub>)) [a<sub>p</sub> e<sup>&minus;ip&middot;x</sup> + a<sup>&dagger;</sup><sub>p</sub> e<sup>ip&middot;x</sup>].</li>
    <li>Inversi Fourier untuk mengekspresikan a<sub>p</sub> dan a<sup>&dagger;</sup><sub>p</sub> sebagai integral spasial &phi;(x) dan &pi;(x).</li>
    <li>Bukti bahwa [a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] = (2&pi;)³&delta;<sup>(3)</sup>(p &minus; q).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sub>p</sub>, a<sup>&dagger;</sup><sub>p</sub> operator pemusnahan dan penciptaan momentum p; p&middot;x = &omega;<sub>p</sub>t &minus; p&middot;x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan inversi a<sub>p</sub> = &int; d³x e<sup>ip&middot;x</sup> [&radic;(&omega;<sub>p</sub>/2)&phi;(x) + (i/&radic;(2&omega;<sub>p</sub>))&pi;(x)] lalu hitung [a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] langsung dari komutator waktu-sama. Rujuk Schwartz (2014, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa [a<sub>p</sub>, a<sub>q</sub>] = 0 dengan cara inversi serupa. Latihan: periksa ke-Hermitianan operator &phi;(x) dengan menghitung &phi;<sup>&dagger;</sup>(x) secara eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan solusi dengan sumber eksternal j(x)&phi;(x); itu ditangani oleh Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dekomposisi Fourier klasik (Bab 2.F) ke konstruksi ruang Fock kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada turunan waktu eksponensial e<sup>&minus;ip&middot;x</sup> saat mengevaluasi &pi;(x) = &part;<sub>t</sub>&phi;(x), sehingga koefisien a<sub>p</sub> dan a<sup>&dagger;</sup><sub>p</sub> tertukar.</p>
  </details>
  <details>
  <summary><h3>C. Hamiltonian Medan Bebas dan Divergensi Energi Titik-Nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk diagonal Hamiltonian medan skalar bebas dan menyoroti suku energi vakum tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ekspansi mode &phi; dan &pi; ke dalam H = &int; d³x [½&pi;² + ½(&nabla;&phi;)² + ½m²&phi;²].</li>
    <li>Penyederhanaan ke H = &int; [d³p/(2&pi;)³] &omega;<sub>p</sub> [a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub> + ½(2&pi;)³&delta;<sup>(3)</sup>(0)].</li>
    <li>Interpretasi fisik &delta;<sup>(3)</sup>(0) = V/(2&pi;)³ sebagai divergensi inframerah volume dan &int; d³p &omega;<sub>p</sub> sebagai divergensi ultraviolet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>0</sub> = &frac12;&Sigma;<sub>p</sub> &omega;<sub>p</sub> energi titik-nol vakum; &Lambda; batas potong momentum ultraviolet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan substitusi aljabar penuh sambil menjaga urutan a<sub>p</sub>a<sup>&dagger;</sup><sub>p</sub> = a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub> + (2&pi;)³&delta;<sup>(3)</sup>(0). Amati bahwa rapat energi vakum E<sub>0</sub>/V divergen secara kuartik sebagai &Lambda;⁴/(16&pi;²). Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Taksir rapat energi vakum &rho;<sub>vac</sub> = (1/2) &int;<sub>0</sub><sup>&Lambda;</sup> [4&pi;p²dp/(2&pi;)³] p untuk cutoff massa Planck &Lambda; &approx; 10<sup>19</sup> GeV (dalam GeV⁴). Latihan: bandingkan dengan batas kerapatan energi gelap teramati (~10<sup>&minus;47</sup> GeV⁴).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan efek fisis energi titik-nol pada batas pelat konduktor (efek Casimir) ditempatkan secara khusus di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi secara langsung definisi normal ordering di Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku (2&pi;)³&delta;<sup>(3)</sup>(0) dengan asumsi salah bahwa [a<sub>p</sub>, a<sup>&dagger;</sup><sub>p</sub>] = 0; suku itu divergen secara nyata dan wajib diatasi secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Normal Ordering (:...:) dan Pengurangan Energi Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan operator normal ordering untuk menghilangkan kontribusi tak hingga energi titik-nol pada ruang-waktu datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi :a<sub>p</sub>a<sup>&dagger;</sup><sub>q</sub>: = a<sup>&dagger;</sup><sub>q</sub>a<sub>p</sub> (operator penciptaan di kiri, pemusnahan di kanan).</li>
    <li>Penerapan pada Hamiltonian: :H: = &int; [d³p/(2&pi;)³] &omega;<sub>p</sub> a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub> sehingga &lang;0|:H:|0&rang; = 0.</li>
    <li>Catatan linearitas :A + B: = :A: + :B: dan ketidakbergantungan pada urutan boson di dalam simbol normal ordering.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>:&hellip;: normal ordering (pengurutan Wick); :H: Hamiltonian terurut normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan :&hellip;: pada setiap suku bilinear dalam &#x210B;(x) dan buktikan bahwa :H: = H &minus; &lang;0|H|0&rang;. Rujuk Peskin & Schroeder (1995, Bab 2.3 &amp; 4.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi :&phi;(x)&phi;(y): secara eksplisit dalam bentuk operator a<sub>p</sub>, a<sup>&dagger;</sup><sub>p</sub> dan buktikan &lang;0|:&phi;(x)&phi;(y):|0&rang; = 0. Latihan: tunjukkan mengapa :H: dan H menghasilkan persamaan gerak Heisenberg yang identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Normal ordering hanya sah mengeliminasi konstanta aditif di ruang-waktu Minkowski datar tanpa gravitasi; dalam relativitas umum kelengkungan peka terhadap E<sub>0</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat utama untuk teorema Wick di Bab 15 dan pengantar normal ordering fermion (dengan tanda minus) di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap normal ordering bersifat linear terhadap perkalian biasa (yaitu :AB: &ne; :A::B:); kesalahan ini fatal saat menghitung kontraksi Wick.</p>
  </details>
  <details>
  <summary><h3>E. Operator Momentum Total P<sup>i</sup> dan Generator Translasi Ruang-Waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk diagonal operator momentum spasial dan membuktikan peran P<sup>&mu;</sup> sebagai generator translasi operator medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ekspansi mode ke dalam P<sup>i</sup> = &minus;&int; d³x :&pi;(x)&part;<sup>i</sup>&phi;(x):.</li>
    <li>Bentuk diagonal P<sup>&mu;</sup> = &int; [d³p/(2&pi;)³] p<sup>&mu;</sup> a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub>.</li>
    <li>Bukti transformasi e<sup>iP&middot;a</sup>&phi;(x)e<sup>&minus;iP&middot;a</sup> = &phi;(x + a).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sup>&mu;</sup> = (H, P) operator empat-momentum; a<sup>&mu;</sup> vektor translasi ruang-waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komutator [P<sup>&mu;</sup>, a<sup>&dagger;</sup><sub>p</sub>] = p<sup>&mu;</sup>a<sup>&dagger;</sup><sub>p</sub> dan gunakan lemma Baker-Campbell-Hausdorff untuk membuktikan e<sup>iP&middot;a</sup>a<sup>&dagger;</sup><sub>p</sub>e<sup>&minus;iP&middot;a</sup> = e<sup>ip&middot;a</sup>a<sup>&dagger;</sup><sub>p</sub>. Rujuk Weinberg (1995, Bab 5.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa suku energi titik-nol pada P<sup>i</sup> otomatis saling meniadakan karena simetri inversi p &rarr; &minus;p tanpa bergantung pada normal ordering. Latihan: buktikan bahwa P<sup>&mu;</sup>|p<sub>1</sub>, p<sub>2</sub>&rang; = (p<sub>1</sub><sup>&mu;</sup> + p<sub>2</sub><sup>&mu;</sup>)|p<sub>1</sub>, p<sub>2</sub>&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada translasi ruang-waktu datar; operator boost K<sub>i</sub> diuji ringkas pada latihan akhir bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tensor Noether (Bab 3.B) dengan spektrum partikel satu dan banyak kuantum di Subbab 5.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih tanda pada eksponen transformasi translasi e<sup>&plusmn;iP&middot;a</sup> sehingga menghasilkan pergeseran x &minus; a bukannya x + a.</p>
  </details>
  <details>
  <summary><h3>F. Interpretasi Partikel: Keadaan Satu dan Banyak Kuantum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keadaan yang dibentuk operator medan &phi;(x) pada vakum merupakan superposisi keadaan satu partikel bermassa m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi &phi;(x)|0&rang; = &int; [d³p/(2&pi;)³] [1/(2&omega;<sub>p</sub>)] e<sup>ip&middot;x</sup> |p&rang;.</li>
    <li>Verifikasi sifat gelombang &lang;0|&phi;(x)|p&rang; = e<sup>&minus;ip&middot;x</sup> sebagai amplitudo pemusnahan partikel di titik x.</li>
    <li>Keadaan banyak partikel simetris |p<sub>1</sub>, &hellip;, p<sub>n</sub>&rang; = a<sup>&dagger;</sup><sub>p<sub>1</sub></sub>&hellip;a<sup>&dagger;</sup><sub>p<sub>n</sub></sub>|0&rang;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;0|&phi;(x)|p&rang; = e<sup>&minus;ip&middot;x</sup> fungsi gelombang efektif satu partikel; |p<sub>1</sub>, p<sub>2</sub>&rang; keadaan dua boson identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan normalisasi Lorentz |p&rang; = &radic;(2&omega;<sub>p</sub>)a<sup>&dagger;</sup><sub>p</sub>|0&rang; untuk mengevaluasi &lang;0|&phi;(x)|p&rang;. Bandingkan dengan definisi posisi mekanika kuantum non-relativistik &lang;x|p&rang; = e<sup>ip&middot;x</sup>. Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung elemen matriks &lang;p<sub>1</sub>, p<sub>2</sub>|:&phi;(0)²:|0&rang; dan tunjukkan adanya faktor simetri 2. Latihan: buktikan bahwa massa invarian P<sub>&mu;</sub>P<sup>&mu;</sup>|p&rang; = m²|p&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas keadaan terikat atau paket gelombang hamburan asimtotik (LSZ).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan landasan bagi interpretasi operator medan lokal &psi;(x) di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan &lang;0|&phi;(x)|p&rang; sebagai kerapatan probabilitas klasik posisi partikel; ia adalah amplitudo transisi menuju vakum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Operator Medan &psi;(x) dan Struktur Lokalitas dalam Ruang-Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan operator medan lokal &psi;(x) secara umum, membedakan gambaran Schrödinger versus Heisenberg, dan mengkaji arti matematis operator bernilai distribusi.</p>
  <details>
  <summary><h3>A. Hubungan antara Basis Momentum a<sub>p</sub> dan Operator Medan Lokal &psi;(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi operator penciptaan dan pemusnahan dalam ruang momentum ke medan lokal di titik ruang x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Fourier spasial &psi;(x) = &int; [d³p/(2&pi;)³] e<sup>ip&middot;x</sup> a<sub>p</sub> (kasus non-relativistik).</li>
    <li>Interpretasi &psi;<sup>&dagger;</sup>(x)|0&rang; sebagai penciptaan eksitasi terlokalisasi di titik x.</li>
    <li>Perbandingan langsung dengan medan Klein-Gordon relativistik yang memuat a<sub>p</sub> dan a<sup>&dagger;</sup><sub>p</sub> sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi;(x), &psi;<sup>&dagger;</sup>(x) operator medan Schrödinger/non-relativistik; |x&rang; = &psi;<sup>&dagger;</sup>(x)|0&rang; keadaan terlokalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung [&psi;(x), &psi;<sup>&dagger;</sup>(y)]<sub>&mp;</sub> untuk boson (&minus;) dan fermion (+) dari relasi [a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>]<sub>&mp;</sub> = (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q). Buktikan bahwa medan non-relativistik hanya mengandung bagian frekuensi positif. Rujuk Schwartz (2014, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa operator jumlah total N = &int; d³x &psi;<sup>&dagger;</sup>(x)&psi;(x) sama dengan &int; [d³p/(2&pi;)³] a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub>. Latihan: tuliskan rapat energi kinetik non-relativistik (1/2m)|&nabla;&psi;(x)|² dalam bentuk operator medan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanika statistik atau superfluiditas; fokus pada jembatan konseptual menuju medan relativistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam perbedaan antara &psi;(x) non-relativistik (hanya pemusnahan) dan &phi;(x) relativistik (penciptaan plus pemusnahan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &psi;(x) adalah fungsi gelombang klasik yang dikalikan operator; &psi;(x) adalah operator pada ruang Fock yang bekerja pada seluruh keadaan N-partikel sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Gambaran Schrödinger, Heisenberg, dan Interaksi untuk Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan evolusi waktu operator medan serta vektor keadaan dalam tiga gambaran standar mekanika kuantum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi gambaran Heisenberg: &phi;<sub>H</sub>(x,t) = e<sup>iHt</sup>&phi;<sub>S</sub>(x)e<sup>&minus;iHt</sup>.</li>
    <li>Dekomposisi H = H<sub>0</sub> + H<sub>int</sub> untuk membangun gambaran interaksi Dirac &phi;<sub>I</sub>(x,t) = e<sup>iH<sub>0</sub>t</sup>&phi;<sub>S</sub>(x)e<sup>&minus;iH<sub>0</sub>t</sup>.</li>
    <li>Keunggulan gambaran Heisenberg untuk kovariansi Lorentz dan gambaran interaksi untuk deret Dyson.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;<sub>S</sub>, &phi;<sub>H</sub>, &phi;<sub>I</sub> operator medan pada gambaran Schrödinger, Heisenberg, dan Interaksi; U<sub>I</sub>(t,t<sub>0</sub>) operator evolusi interaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan persamaan gerak d&phi;<sub>I</sub>/dt = i[H<sub>0</sub>, &phi;<sub>I</sub>] dan id|&Psi;<sub>I</sub>&rang;/dt = H<sub>I</sub>(t)|&Psi;<sub>I</sub>&rang; dengan H<sub>I</sub>(t) = e<sup>iH<sub>0</sub>t</sup>H<sub>int</sub>e<sup>&minus;iH<sub>0</sub>t</sup>. Rujuk Peskin & Schroeder (1995, Bab 4.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa pada teori medan bebas (H<sub>int</sub> = 0), operator &phi;<sub>I</sub>(x,t) sama persis dengan solusi gelombang bidang &phi;(x,t) dari Bab 5. Latihan: turunkan hubungan antara H<sub>int</sub>(&phi;<sub>S</sub>) dan H<sub>I</sub>(t) untuk interaksi &lambda;&phi;⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Haag mengenai ketidak-ekuivalenan uniter eksak hanya disinggung sebagai catatan batas di Subbab 6.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perumusan deret gangguan evolusi waktu pada Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa kondisi batas asimtotik pada t &rarr; &plusmn;&infin; sama persis antara keadaan vakum bebas |0&rang; dan vakum interaksi |&Omega;&rang;.</p>
  </details>
  <details>
  <summary><h3>C. Operator Medan sebagai Distribusi Bernilai Operator (Smearing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis mengapa &phi;(x) pada satu titik ruang-waktu bukanlah operator terdefinisi tajam tanpa fungsi uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi norma &Vert;&phi;(x)|0&rang;&Vert;² = &lang;0|&phi;(x)&phi;(x)|0&rang; = &infin; akibat frekuensi tinggi tak terhingga.</li>
    <li>Konstruksi operator ter-smear &phi;[f] = &int; d⁴x f(x)&phi;(x) dengan fungsi uji Schwartz f &isin; &Sscr;(&#x211D;⁴).</li>
    <li>Peran konsep ini dalam aksioma Wightman dan regularisasi UV konseptual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) fungsi uji halus meluruh cepat (Schwartz function); &phi;[f] operator terdistribusi terdefinisi pada domain padat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &lang;0|&phi;[f]<sup>&dagger;</sup>&phi;[f]|0&rang; = &int; [d³p/(2&pi;)³] |f&#771;(&omega;<sub>p</sub>, p)|²/(2&omega;<sub>p</sub>) dan buktikan konvergensinya karena transformasi Fourier fungsi Schwartz meluruh lebih cepat dari polinomial apa pun. Rujuk Weinberg (1995, Bab 5) dan aksioma Wightman (1956).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan konvergensi integral tersebut untuk f(x) = &delta;<sup>(4)</sup>(x) (konstan di ruang momentum) versus fungsi Gaussian f(x) = exp(&minus;x²/2&sigma;²). Latihan: jelaskan secara fisis mengapa &sigma; berperan sebagai batas resolusi instrumen detektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengembangkan analisis fungsional distribusi tempered secara mendalam; hanya memberikan intuisi rigor bagi fisikawan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas akar divergensi ultraviolet yang dijumpai pada energi titik-nol (Bab 5.C) dan fungsi korelasi (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk dua operator medan di titik yang sama &phi;(x)² selalu terdefinisi tanpa normal ordering atau regularisasi pemisahan titik.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas Gelombang-Partikel dalam Sudut Pandang Kuantum Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana partikel muncul sebagai eksitasi diskrit medan kontinu sedangkan interferensi berasal dari superposisi amplitudo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak adanya konflik ontologis antara lokasi partikel dan sifat gelombang dalam ruang Fock.</li>
    <li>Keadaan koheren medan bosonik sebagai batas klasik gelombang elektromagnetik atau skalar makroskopis.</li>
    <li>Peran ketidakpastian jumlah-fase &Delta;N&Delta;&theta; &ge; 1/2 dalam mengembalikan medan klasik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|&alpha;&rang; = exp(&minus;|&alpha;|²/2) exp(&alpha;a<sup>&dagger;</sup>)|0&rang; keadaan koheren Glauber; &lang;&alpha;|&phi;(x)|&alpha;&rang; nilai harap medan klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa a|&alpha;&rang; = &alpha;|&alpha;&rang; dan hitung nilai harap &lang;&alpha;|&phi;(x)|&alpha;&rang; untuk satu mode tunggal sehingga muncul osilasi klasik cos(&omega;t &minus; p&middot;x + &theta;). Rujuk Schwartz (2014, Bab 1–2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rata-rata jumlah partikel &lang;N&rang; = |&alpha;|² dan fluktuasi relatif &Delta;N/&lang;N&rang; = 1/|&alpha;| untuk |&alpha;| = 100. Latihan: tunjukkan mengapa keadaan Fock |n&rang; memiliki nilai harap medan &lang;n|&phi;(x)|n&rang; = 0 meski energinya tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengantar konseptual keadaan koheren satu mode; optika kuantum lanjut tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bahasa klasik (Bab 2) dan kuantum partikel (Bab 5) secara fisis sebelum beralih ke medan bermuatan (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan kuantum adalah gelombang di ruang tiga dimensi fisik biasa; medan kuantum adalah peta titik ruang-waktu ke aljabar operator.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Arsitektur Formal: Dari Medan Klasik ke QFT Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum peta jalan kanonisasi dan menyiapkan syarat kovariansi untuk medan ber-spin lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema lima langkah: Lagrangian kovarian &rarr; momentum konjugat &rarr; komutator/antikomutator waktu-sama &rarr; ekspansi mode &rarr; normal ordering.</li>
    <li>Identifikasi kendala khusus yang muncul pada medan Dirac (spin-1/2) dan medan vektor (spin-1).</li>
    <li>Daftar periksa uji konsistensi: unitaritas, positivitas energi, dan lokalitas kausal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S, &#x2112;, &pi;, H, P<sup>&mu;</sup>, [&middot;,&middot;]<sub>&mp;</sub>, :&hellip;: elemen inti arsitektur QFT kanonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel verifikasi untuk medan skalar real: derajat kebebasan per titik momentum = 1; tanda energi = positif; batas [&phi;(x), &phi;(y)] pada (x&minus;y)² &lt; 0 = 0 (akan dibuktikan di Bab 8). Rujuk Weinberg, S. (1995, <em>The Quantum Theory of Fields</em>, Vol. I, Bab 5, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah teori dengan Lagrangian &minus;½(&part;<sub>&mu;</sub>&phi;)² + ½m²&phi;² (tanda kinetik terbalik / ghost) lolos uji positivitas energi. Latihan: identifikasi langkah mana dari skema lima langkah yang gagal jika konstanta &lambda;&phi;⁴ ditambahkan sejak awal tanpa interaksi bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai sintesis penutup sepertiga pertama buku; tidak memperkenalkan teorema baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke medan skalar kompleks bermuatan pada Bab 7 dan uji kausalitas penuh pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji positivitas energi saat merancang Lagrangian model baru, sehingga menghasilkan teori tak stabil secara vakum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Medan Skalar Kompleks, Muatan, dan Antipartikel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantisasi medan Klein-Gordon kompleks untuk menunjukkan munculnya antipartikel secara otomatis beserta operator muatan terkonservasi Q.</p>
  <details>
  <summary><h3>A. Dekomposisi Dua Medan Real dan Lagrangian Medan Kompleks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi medan skalar kompleks dari dua medan skalar real bermassa sama dan menetapkan momentum konjugat masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi &phi; = (&phi;<sub>1</sub> + i&phi;<sub>2</sub>)/&radic;2 dan &phi;<sup>&dagger;</sup> = (&phi;<sub>1</sub> &minus; i&phi;<sub>2</sub>)/&radic;2.</li>
    <li>Lagrangian &#x2112; = (&part;<sub>&mu;</sub>&phi;<sup>&dagger;</sup>)(&part;<sup>&mu;</sup>&phi;) &minus; m²&phi;<sup>&dagger;</sup>&phi;.</li>
    <li>Momentum konjugat &pi; = &phi;&#775;<sup>&dagger;</sup> dan &pi;<sup>&dagger;</sup> = &phi;&#775;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;, &phi;<sup>&dagger;</sup> operator medan skalar non-Hermitian; &pi;, &pi;<sup>&dagger;</sup> pasangan momentum konjugat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &part;&#x2112;/&part;&phi;&#775; = &phi;&#775;<sup>&dagger;</sup> dan buktikan ekuivalensi [&phi;(x,t), &pi;(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y) dengan relasi komutasi independen dua medan real &phi;<sub>1</sub>, &phi;<sub>2</sub>. Rujuk Schwartz (2014, Bab 9.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa [&phi;(x,t), &phi;<sup>&dagger;</sup>(y,t)] = 0 dan [&phi;(x,t), &pi;<sup>&dagger;</sup>(y,t)] = 0 pada waktu yang sama. Latihan: tuliskan rapat Hamiltonian &#x210B; dalam variabel &phi;, &phi;<sup>&dagger;</sup>, &pi;, &pi;<sup>&dagger;</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kopling ke medan elektromagnetik A<sub>&mu;</sub> (scalar QED).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kuantisasi skalar real (Bab 5) dan simetri U(1) (Bab 3.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan momentum konjugat &pi; = &phi;&#775; alih-alih &phi;&#775;<sup>&dagger;</sup>; kelalaian ini menghasilkan [&phi;, &phi;<sup>&dagger;</sup>] yang salah.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Mode dengan Dua Jenis Operator: a<sub>p</sub> dan b<sup>&dagger;</sup><sub>p</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ekspansi mode medan kompleks yang memuat pemusnahan partikel (a<sub>p</sub>) dan penciptaan antipartikel (b<sup>&dagger;</sup><sub>p</sub>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi &phi;(x) = &int; [d³p/(2&pi;)³] (1/&radic;(2&omega;<sub>p</sub>)) [a<sub>p</sub>e<sup>&minus;ip&middot;x</sup> + b<sup>&dagger;</sup><sub>p</sub>e<sup>ip&middot;x</sup>].</li>
    <li>Hubungan a<sub>p</sub> = (a<sub>1,p</sub> + ia<sub>2,p</sub>)/&radic;2 dan b<sub>p</sub> = (a<sub>1,p</sub> &minus; ia<sub>2,p</sub>)/&radic;2.</li>
    <li>Komutator independen [a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>] = [b<sub>p</sub>, b<sup>&dagger;</sup><sub>q</sub>] = (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q) dan [a<sub>p</sub>, b<sub>q</sub>] = [a<sub>p</sub>, b<sup>&dagger;</sup><sub>q</sub>] = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sup>&dagger;</sup><sub>p</sub> operator penciptaan partikel; b<sup>&dagger;</sup><sub>p</sub> operator penciptaan antipartikel bermassa sama m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan a<sub>p</sub> dan b<sub>p</sub> ke dalam dua ekspansi medan real &phi;<sub>1</sub>, &phi;<sub>2</sub> dan periksa konjugat Hermitian &phi;<sup>&dagger;</sup>(x). Rujuk Peskin & Schroeder (1995, Bab 2 Problem 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa a<sub>p</sub> dan b<sup>&dagger;</sup><sub>q</sub> saling berkomutasi sehingga keduanya adalah derajat kebebasan independen. Latihan: tuliskan :H: dan :P<sup>i</sup>: dalam basis a<sub>p</sub>, b<sub>p</sub> dan tunjukkan energi keduanya positif definit.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan bebas; proses produksi pasangan nyata oleh foton dibahas secara kualitatif saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan paradoks energi negatif Bab 1.B karena baik partikel maupun antipartikel membawa energi +&omega;<sub>p</sub>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap b<sup>&dagger;</sup><sub>p</sub> menciptakan partikel bermuatan sama namun berenergi negatif; ia menciptakan antipartikel bermuatan berlawanan dan berenergi positif.</p>
  </details>
  <details>
  <summary><h3>C. Operator Muatan Terkonservasi Q dan Resolusi Masalah Klein-Gordon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa rapat arus Klein-Gordon setelah kuantisasi mengukur selisih jumlah partikel dan antipartikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi operator muatan normal-ordered Q = i&int; d³x :(&phi;<sup>&dagger;</sup>&pi;<sup>&dagger;</sup> &minus; &pi;&phi;):.</li>
    <li>Penyederhanaan ke Q = &int; [d³p/(2&pi;)³] (b<sup>&dagger;</sup><sub>p</sub>b<sub>p</sub> &minus; a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub>).</li>
    <li>Nilai eigen Q = +1 untuk b<sup>&dagger;</sup><sub>p</sub>|0&rang; dan Q = &minus;1 untuk a<sup>&dagger;</sup><sub>p</sub>|0&rang;, dengan [Q, H] = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q operator muatan global U(1); N<sub>a</sub> = a<sup>&dagger;</sup><sub>p</sub>a<sub>p</sub>; N<sub>b</sub> = b<sup>&dagger;</sup><sub>p</sub>b<sub>p</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi mode &phi; dan &phi;<sup>&dagger;</sup> ke dalam Q lalu periksa tanda komutator [Q, &phi;(x)] = +&phi;(x) dan [Q, &phi;<sup>&dagger;</sup>(x)] = &minus;&phi;<sup>&dagger;</sup>(x). Bandingkan hasil ini dengan paradoks probabilitas negatif di Bab 1.B. Rujuk Weinberg (1995, Bab 5.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi nilai eigen Q pada keadaan campuran a<sup>&dagger;</sup><sub>p<sub>1</sub></sub>b<sup>&dagger;</sup><sub>p<sub>2</sub></sub>b<sup>&dagger;</sup><sub>p<sub>3</sub></sub>|0&rang;. Latihan: tunjukkan bahwa bila konvensi tanda arus dibalik, muatan partikel a menjadi +1 dan antipartikel b menjadi &minus;1 tanpa mengubah fisika.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai muatan listrik q disetel ke satuan elementer 1 (tanpa kopling e ke A<sub>&mu;</sub>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab secara tuntas pertanyaan Bab 1.B mengenai mengapa j<sup>0</sup> Klein-Gordon boleh bernilai negatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan normal ordering pada Q dan mendapati konstanta tak hingga jika memakai urutan non-simetris; pada bentuk simetris Q otomatis meniadakan divergensi vakum.</p>
  </details>
  <details>
  <summary><h3>D. Konjugasi Muatan Kuantum C dan Kesamaan Massa Partikel-Antipartikel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan operator uniter konjugasi muatan &#x1D49E; pada ruang Fock dan membuktikan kesamaan massa serta energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi &#x1D49E;a<sub>p</sub>&#x1D49E;<sup>&dagger;</sup> = b<sub>p</sub> dan &#x1D49E;b<sub>p</sub>&#x1D49E;<sup>&dagger;</sup> = a<sub>p</sub>.</li>
    <li>Transformasi operator medan &#x1D49E;&phi;(x)&#x1D49E;<sup>&dagger;</sup> = &phi;<sup>&dagger;</sup>(x).</li>
    <li>Bukti bahwa &#x1D49E;H&#x1D49E;<sup>&dagger;</sup> = H dan &#x1D49E;Q&#x1D49E;<sup>&dagger;</sup> = &minus;Q.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x1D49E; operator uniter konjugasi muatan dengan &#x1D49E;|0&rang; = |0&rang; dan &#x1D49E;² = I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi &#x1D49E;:H:&#x1D49E;<sup>&dagger;</sup> dan &#x1D49E;:Q:&#x1D49E;<sup>&dagger;</sup> langsung dari aturan pertukaran a<sub>p</sub> &harr; b<sub>p</sub>. Rujuk Schwartz (2014, Bab 11.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan aksi &#x1D49E; pada keadaan dua partikel simetris a<sup>&dagger;</sup><sub>p</sub>b<sup>&dagger;</sup><sub>&minus;p</sub>|0&rang;. Latihan: buktikan bahwa jika massa partikel a berbeda dari b (m<sub>a</sub> &ne; m<sub>b</sub>), maka operator medan lokal &phi;(x) gagal memenuhi kausalitas spacelike.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelanggaran C pada interaksi lemah; hanya untuk teori skalar bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan simetri klasik Bab 3.D ke representasi operator ruang Fock.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira &#x1D49E; hanya mengubah tanda fungsi gelombang kompleks seperti konjugasi kompleks; &#x1D49E; adalah operator uniter yang menukar operator penciptaan a<sup>&dagger;</sup> dan b<sup>&dagger;</sup>.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Fisis: Meson Pion Bermuatan &pi;<sup>&plusmn;</sup> dan Netral &pi;<sup>0</sup></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan triplet medan skalar bebas dengan representasi efektif meson pion dalam fisika partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&pi;<sup>0</sup> sebagai medan skalar real (antipartikelnya adalah dirinya sendiri, Q = 0).</li>
    <li>&pi;<sup>+</sup> dan &pi;<sup>&minus;</sup> sebagai pasangan eksitasi medan skalar kompleks (Q = &plusmn;1).</li>
    <li>Perbandingan massa teramati (m<sub>&pi;&plusmn;</sub> &approx; 139,57 MeV, m<sub>&pi;0</sub> &approx; 134,98 MeV) dan batas model bebas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m<sub>&pi;&plusmn;</sub> &approx; 139,57 MeV/c²; m<sub>&pi;0</sub> &approx; 134,98 MeV/c²; isospin triplet SU(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun triplet (&pi;<sub>1</sub>, &pi;<sub>2</sub>, &pi;<sub>3</sub>) dengan &pi;<sup>&plusmn;</sup> = (&pi;<sub>1</sub> &mp; i&pi;<sub>2</sub>)/&radic;2 dan &pi;<sup>0</sup> = &pi;<sub>3</sub>. Rujuk Schwartz (2014, Bab 9) dan Peskin & Schroeder (1995, Bab 11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang gelombang Compton tereduksi untuk &pi;<sup>&plusmn;</sup> dalam femtometer (1 fm = 10<sup>&minus;15</sup> m; gunakan &hbar;c &approx; 197,3 MeV&middot;fm). Latihan: jelaskan mengapa selisih massa ~4,6 MeV antara &pi;<sup>&plusmn;</sup> dan &pi;<sup>0</sup> tidak dapat dijelaskan oleh teori bebas dan memerlukan efek elektromagnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Meson pion adalah partikel komposit kuark-antikuark; model skalar ini hanya berlaku sebagai teori medan efektif energi rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan jembatan konkret ke eksperimen sebelum memeriksa struktur kausalitas di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap model medan skalar kompleks menjelaskan struktur internal pion atau waktu hidup peluruhannya tanpa interaksi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kausalitas, Komutator Covariant, dan Propagator Medan Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat bahwa operator medan skalar memenuhi mikrokausalitas pada interval spacelike dan menurunkan propagator Feynman.</p>
  <details>
  <summary><h3>A. Pembuktian Mikrokausalitas [&phi;(x), &phi;(y)] = 0 pada Interval Spacelike</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fungsi komutator Lorentz-invarian D(x&minus;y) &minus; D(y&minus;x) dan membuktikan sifat nol di luar kerucut cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi dua-titik Wightman D(x&minus;y) = &lang;0|&phi;(x)&phi;(y)|0&rang;.</li>
    <li>Ekspresi integral [&phi;(x), &phi;(y)] = D(x&minus;y) &minus; D(y&minus;x) = i&Delta;(x&minus;y).</li>
    <li>Bukti bahwa untuk (x&minus;y)² &lt; 0 terdapat transformasi Lorentz yang memetakan x &minus; y &rarr; &minus;(x &minus; y) sehingga D(x&minus;y) &minus; D(y&minus;x) = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D(x&minus;y) = &int; [d³p/(2&pi;)³] [1/(2&omega;<sub>p</sub>)] e<sup>&minus;ip&middot;(x&minus;y)</sup>; i&Delta;(x&minus;y) fungsi Pauli-Jordan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung [&phi;(x), &phi;(y)] langsung dari ekspansi mode Bab 5.B. Karena [&phi;(x), &phi;(y)] berupa bilangan-c (c-number), nilai harap vakumnya sama dengan operatornya. Gunakan invariansi Lorentz ukuran d³p/(2&omega;<sub>p</sub>) untuk interval spacelike. Rujuk Peskin & Schroeder (1995, Bab 2.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa pada waktu sama (x<sup>0</sup> = y<sup>0</sup>), &Delta;(0, x&minus;y) = 0 tetapi &part;<sub>t</sub>&Delta;(0, x&minus;y) = &minus;&delta;<sup>(3)</sup>(x&minus;y). Latihan: uji argumen pembatalan serupa untuk medan kompleks [&phi;(x), &phi;<sup>&dagger;</sup>(y)] dan jelaskan peran antipartikel.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan bebas; bukti mikrokausalitas penuh pada teori interaksi berada pada ranah QFT aksiomatik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan paradoks pelanggaran kausalitas partikel tunggal yang ditemukan pada Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira D(x&minus;y) sendiri bernilai nol pada interval spacelike; yang bernilai nol adalah selisih D(x&minus;y) &minus; D(y&minus;x) (yaitu komutator), bukan D(x&minus;y).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Dua-Titik Wightman dan Perilaku Asimtotik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi perilaku fungsi D(x&minus;y) di dalam dan di luar kerucut cahaya untuk menafsirkan korelasi vakum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi analitik D(x) di luar kerucut cahaya dalam fungsi Bessel termodifikasi K<sub>1</sub>.</li>
    <li>Singularitas kerucut cahaya x² = 0 dan hubungannya dengan divergensi produk operator lokal.</li>
    <li>Korelasi vakum non-nol di luar kerucut cahaya tanpa melanggar transmisi sinyal kausal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x² = t² &minus; r²; r = |x|; K<sub>1</sub>(m&radic;(&minus;x²)) fungsi Bessel termodifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi D(0, r) = [m/(4&pi;²r)] K<sub>1</sub>(mr). Untuk mr &gg; 1, gunakan aproksimasi K<sub>1</sub>(z) &sim; &radic;(&pi;/2z) e<sup>&minus;z</sup> untuk melihat peluruhan eksponensial korelasi vakum. Rujuk Peskin & Schroeder (1995, Bab 2.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nisbah D(0, 2/m) / D(0, 1/m) menggunakan nilai numerik standar K<sub>1</sub>(1) &approx; 0,602 dan K<sub>1</sub>(2) &approx; 0,140. Latihan: bedakan antara korelasi vakum D(x&minus;y) &ne; 0 dan transmisi informasi kausal [&phi;(x), &phi;(y)] = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Reeh-Schlieder secara formal; hanya memberikan intuisi korelasi vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas sifat matematis D(x&minus;y) sebelum membangun propagator terurut waktu (Feynman) di Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan korelasi ruang-luar kerucut cahaya dalam vakum dengan pengiriman sinyal superluminal; pengukuran lokal yang saling berkomutasi tidak dapat mengirimkan pesan.</p>
  </details>
  <details>
  <summary><h3>C. Propagator Retarded dan Advanced sebagai Fungsi Green Klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fungsi Green persamaan Klein-Gordon yang mematuhi syarat batas kausal maju dan mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi D<sub>R</sub>(x&minus;y) = &theta;(x<sup>0</sup>&minus;y<sup>0</sup>)&lang;0|[&phi;(x), &phi;(y)]|0&rang;.</li>
    <li>Definisi D<sub>A</sub>(x&minus;y) = &minus;&theta;(y<sup>0</sup>&minus;x<sup>0</sup>)&lang;0|[&phi;(x), &phi;(y)]|0&rang;.</li>
    <li>Bukti bahwa (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)D<sub>R/A</sub>(x&minus;y) = &minus;i&delta;<sup>(4)</sup>(x&minus;y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&theta;(t) fungsi tangga Heaviside; D<sub>R</sub> propagator retarded; D<sub>A</sub> propagator advanced.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan operator (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²) pada D<sub>R</sub>(x&minus;y) memakai &part;<sub>0</sub>&theta;(x<sup>0</sup>&minus;y<sup>0</sup>) = &delta;(x<sup>0</sup>&minus;y<sup>0</sup>) serta komutator waktu-sama [&phi;, &pi;] = i&delta;<sup>(3)</sup>. Rujuk Peskin & Schroeder (1995, Bab 2.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan posisi kedua kutub p<sup>0</sup> = &plusmn;&omega;<sub>p</sub> di bidang kompleks p<sup>0</sup> untuk kontur integrasi D<sub>R</sub> (geser kedua kutub ke setengah bidang bawah). Latihan: verifikasi kontur integrasi untuk D<sub>A</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ruang-waktu Minkowski datar; tidak membahas fungsi Green di ruang-waktu melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah antara menuju kontur Feynman yang digunakan secara universal dalam QFT.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan fungsi tangga &theta;(x<sup>0</sup>&minus;y<sup>0</sup>) dua kali saat menerapkan &part;<sub>0</sub>², sehingga suku &minus;i&delta;<sup>(4)</sup>(x&minus;y) tidak muncul.</p>
  </details>
  <details>
  <summary><h3>D. Propagator Feynman D<sub>F</sub>(x&minus;y) dan Resep i&epsilon;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan propagator terurut waktu sebagai fungsi korelasi dua-titik vakum dalam ruang posisi dan momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pengurutan waktu T&phi;(x)&phi;(y) = &theta;(x<sup>0</sup>&minus;y<sup>0</sup>)&phi;(x)&phi;(y) + &theta;(y<sup>0</sup>&minus;x<sup>0</sup>)&phi;(y)&phi;(x).</li>
    <li>Ekspresi momentum D<sub>F</sub>(x&minus;y) = &int; [d⁴p/(2&pi;)⁴] [i/(p² &minus; m² + i&epsilon;)] e<sup>&minus;ip&middot;(x&minus;y)</sup>.</li>
    <li>Arti fisis resep +i&epsilon; sebagai pergeseran kutub p<sup>0</sup> = &plusmn;(&omega;<sub>p</sub> &minus; i&epsilon;) agar gelombang frekuensi positif merambat maju dalam waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T simbol time-ordering; D<sub>F</sub> propagator Feynman; &epsilon; &rarr; 0<sup>+</sup> regulator infinitesimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teorema residu Cauchy pada integral p<sup>0</sup>: tutup kontur di bawah untuk x<sup>0</sup> &gt; y<sup>0</sup> (mengambil kutub +&omega;<sub>p</sub>&minus;i&epsilon;) dan di atas untuk x<sup>0</sup> &lt; y<sup>0</sup> (mengambil kutub &minus;&omega;<sub>p</sub>+i&epsilon;). Rujuk Schwartz (2014, Bab 6.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi secara langsung bahwa (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)D<sub>F</sub>(x&minus;y) = &minus;i&delta;<sup>(4)</sup>(x&minus;y) di ruang momentum. Latihan: bandingkan tanda i&epsilon; untuk D<sub>F</sub>, D<sub>R</sub>, dan D<sub>A</sub> dalam satu tabel kontur kutub.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kaitan i&epsilon; dengan rotasi Wick ke ruang Euclidean secara penuh (cukup disebut singkat).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan tulang punggung teorema Wick (Bab 15) dan semua perhitungan amplitudo gangguan.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan tanda &minus;i&epsilon; alih-alih +i&epsilon; pada penyebut propagator Feynman sehingga menghasilkan propagator anti-time-ordered.</p>
  </details>
  <details>
  <summary><h3>E. Kausalitas untuk Medan Bermuatan dan Konsekuensi Terhadap Spektrum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan peran simetri partikel-antipartikel dalam menjaga nolnya komutator spacelike pada medan kompleks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi [&phi;(x), &phi;<sup>&dagger;</sup>(y)] untuk medan skalar kompleks.</li>
    <li>Kegagalan kausalitas jika operator a<sub>p</sub> dan b<sup>&dagger;</sup><sub>p</sub> memiliki koefisien tidak sama atau massa berbeda.</li>
    <li>Hubungan langsung dengan keharusan eksistensi antipartikel bermassa identik (CPT).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>[&phi;(x), &phi;<sup>&dagger;</sup>(y)] = D(x&minus;y) &minus; D(y&minus;x) untuk medan kompleks bermassa sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan &phi;(x) menggunakan koefisien &alpha; untuk a<sub>p</sub> dan &beta; untuk b<sup>&dagger;</sup><sub>p</sub>; tunjukkan [&phi;(x), &phi;<sup>&dagger;</sup>(y)] = |&alpha;|²D(x&minus;y) &minus; |&beta;|²D(y&minus;x) hanya lenyap di luar kerucut cahaya bila |&alpha;| = |&beta;| dan m<sub>a</sub> = m<sub>b</sub>. Rujuk Weinberg (1995, Bab 5.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pula bahwa [&phi;(x), &phi;(y)] = 0 di seluruh ruang-waktu untuk medan kompleks bebas. Latihan: diskusikan mengapa partikel netral (&pi;<sup>0</sup>) tidak memerlukan pasangan terpisah agar memenuhi kausalitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen CPT hanya diilustrasikan untuk medan skalar bebas tanpa spin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dan Bab 8 serta menjadi pengantar langsung menuju teorema spin-statistik di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberadaan antipartikel hanya kesimpulan kebetulan persamaan Dirac; antipartikel adalah konsekuensi wajib lokalitas kausal dan relativitas khusus.</p>
  </details>
  <details>
  <summary><h3>F. Representasi Spektral Källén-Lehmann untuk Teori Umum (Pengantar)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan bentuk eksak fungsi dua-titik vakum di luar teori medan bebas sebagai jendela ke teori interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisipan resolusi identitas ruang Fock lengkap &Sigma;<sub>n</sub> |n&rang;&lang;n| = I.</li>
    <li>Kerapatan spektral positif &rho;(s) &ge; 0 yang memuat kutub satu-partikel Z&delta;(s &minus; m²) dan kontinum multi-partikel.</li>
    <li>Batas renormalisasi kekuatan medan 0 &le; Z &le; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&rho;(s) rapat spektral Källén-Lehmann; Z konstanta renormalisasi medan; s = p² invarian massa kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan &lang;&Omega;|&phi;(x)&phi;(y)|&Omega;&rang; = &int;<sub>0</sub><sup>&infin;</sup> [ds/(2&pi;)] &rho;(s) D(x&minus;y; s) memakai invariansi translasi dan Lorentz. Rujuk Peskin & Schroeder (1995, Bab 7.1) dan Källén (1952) / Lehmann (1954).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk teori bebas, &rho;(s) = 2&pi;&delta;(s &minus; m²) dan Z = 1. Latihan: jelaskan makna fisis ambang s = (2m)² atau (3m)² pada awal spektrum kontinuum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung koreksi loop untuk Z; hanya memperkenalkan struktur non-perturbatifnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan memperkaya pemahaman mengenai batas validitas propagator bebas pada Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konstanta Z selalu bernilai 1 dalam teori interaksi; karena partikel fisik sebagian waktu berupa keadaan multi-partikel virtual, unitaritas memaksa 0 &le; Z &lt; 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Energi Vakum Teramati dan Efek Casimir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa divergensi energi titik-nol dari Bab 5.C meninggalkan selisih energi terukur dan gaya tarik makroskopis ketika dibatasi syarat batas geometris.</p>
  <details>
  <summary><h3>A. Syarat Batas Dirichlet pada Pelat Paralel 1+1 Dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi vakum medan skalar bebas tak bermassa antara dua titik batas terpisah jarak L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskritisasi momentum k<sub>n</sub> = n&pi;/L (n = 1, 2, 3, &hellip;) dari syarat batas &phi;(0) = &phi;(L) = 0.</li>
    <li>Jumlah energi titik-nol formal E<sub>0</sub>(L) = (&pi;/2L) &Sigma;<sub>n=1</sub><sup>&infin;</sup> n.</li>
    <li>Fungsi regulator eksponensial e<sup>&minus;&alpha;k<sub>n</sub></sup> untuk memisahkan suku divergen dari suku hingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L jarak antar-pelat; k<sub>n</sub> = n&pi;/L bilangan gelombang terkuantisasi; &alpha; regulator UV dengan dimensi panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &Sigma;<sub>n=1</sub><sup>&infin;</sup> n e<sup>&minus;n&epsilon;</sup> = &minus;d/d&epsilon;[1/(e<sup>&epsilon;</sup> &minus; 1)] dan ekspansi Laurent di sekitar &epsilon; = &alpha;&pi;/L &rarr; 0 untuk memperoleh 1/&epsilon;² &minus; 1/12 + O(&epsilon;²). Rujuk Schwartz (2014, Bab 15.1–15.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa suku 1/&epsilon;² berbanding lurus dengan L dan saling meniadakan saat dibandingkan dengan ruang bebas di luar pelat, menyisakan E<sub>Cas</sub>(L) = &minus;&pi;&hbar;c/(24L). Latihan: hitung gaya F = &minus;dE<sub>Cas</sub>/dL dalam satuan Newton untuk L = 1 &mu;m (pada model 1+1D yang setara).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan skalar 1+1 dimensi sebagai pemodelan analitik transparan; kasus 3+1 dimensi dibahas di Subbab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan makna fisis terukur bagi suku energi titik-nol yang dihapus normal ordering di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis langsung 1 + 2 + 3 + &hellip; = &minus;1/12 sebagai kesamaan deret konvergen biasa tanpa menyebutkan prosedur regularisasi dan pengurangan ruang bebas.</p>
  </details>
  <details>
  <summary><h3>B. Ketidaktergantungan pada Regulator (Regulator Independence)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa suku hingga gaya Casimir bersifat universal dan tidak bergantung pada bentuk fungsi pemotong UV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan rumus Euler-Maclaurin pada selisih jumlah diskrit dan integral kontinu.</li>
    <li>Bilangan Bernoulli B<sub>2</sub> = 1/6 dan B<sub>4</sub> = &minus;1/30.</li>
    <li>Pembatalan seluruh ketergantungan pada fungsi peredam halus f(k/&Lambda;) yang memenuhi f(0) = 1 dan f(&infin;) = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B<sub>2k</sub> bilangan Bernoulli; f(k/&Lambda;) fungsi regulator UV mulus sembarang; &zeta;(s) fungsi zeta Riemann.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus Euler-Maclaurin &Sigma;<sub>n=0</sub><sup>&infin;</sup> g(n) &minus; &int;<sub>0</sub><sup>&infin;</sup> g(x)dx = &frac12;g(0) &minus; (B<sub>2</sub>/2!)g'(0) &minus; (B<sub>4</sub>/4!)g'''(0) &minus; &hellip; pada g(n) = (n&pi;/L)f(n&pi;/&Lambda;L). Rujuk Schwartz (2014, Bab 15.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa g'(0) = (&pi;/L)f(0) = &pi;/L menghasilkan nilai E<sub>Cas</sub> = &minus;&pi;/(24L) untuk fungsi regulator Gaussian f(u) = e<sup>&minus;u²</sup> maupun rasional f(u) = (1+u²)<sup>&minus;2</sup>. Latihan: identifikasi alasan matematis mengapa B<sub>2</sub> menentukan kasus 1+1D sedangkan B<sub>4</sub> menentukan kasus 3+1D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas geometri konduktor melengkung (bola/silinder) atau pelat dielektrik tidak ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keabsahan fisis hasil Subbab 9.A sekaligus menjadi latihan regularisasi sebelum renormalisasi QFT lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil Casimir hanyalah artefak pilihan regulator eksponensial tertentu; ia invarians terhadap kelas luas regulator halus.</p>
  </details>
  <details>
  <summary><h3>C. Efek Casimir Elektromagnetik 3+1 Dimensi di Antara Pelat Konduktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan gaya tarik per satuan luas Casimir antara dua pelat logam sejajar ideal dalam 3+1 dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua polarisasi gelombang elektromagnetik dengan syarat batas logam ideal pada z = 0 dan z = L.</li>
    <li>Integral momentum transversal k<sub>&perp;</sub> digabung penjumlahan diskrit k<sub>z</sub> = n&pi;/L.</li>
    <li>Rumus Casimir terkenal: E/A = &minus;&pi;²&hbar;c/(720 L³) dan tekanan P = &minus;&pi;²&hbar;c/(240 L⁴).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A luas pelat; P = F/A tekanan Casimir (Pa); &hbar;c &approx; 3,1615 &times; 10<sup>&minus;26</sup> J&middot;m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan integral polar transversal &int;<sub>0</sub><sup>&infin;</sup> (k<sub>&perp;</sub>dk<sub>&perp;</sub>/2&pi;) lalu terapkan rumus Euler-Maclaurin orde keempat dengan B<sub>4</sub> = &minus;1/30. Kalikan faktor 2 untuk dua polarisasi foton. Rujuk Casimir (1948) dan Schwartz (2014, Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung tekanan tarik Casimir P (dalam Pascal) untuk dua pelat konduktor ideal terpisah L = 1 &mu;m (harus sekitar &minus;1,3 mPa). Latihan: hitung pada L = 100 nm dan perhatikan penskalaan L<sup>&minus;4</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pelat konduktor sempurna pada suhu T = 0 K tanpa kekasaran permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep energi vakum buku ini dengan verifikasi eksperimental presisi (mis. Lamoreaux 1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua polarisasi hanya di tengah derivasi dan melupakan mode n = 0 yang hanya memiliki satu polarisasi (TM), sehingga memberi koefisien salah.</p>
  </details>
  <details>
  <summary><h3>D. Peran Fluktuasi Medan dalam Fisika Mikro dan Batas Model Ideal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah koreksi nyata terhadap rumus Casimir ideal serta interpretasi alternatif gaya van der Waals teretardasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi konduktivitas hingga (frekuensi plasma &omega;<sub>p</sub>) dan suhu hingga T &gt; 0 K.</li>
    <li>Koreksi kekasaran permukaan pada jarak nanometer.</li>
    <li>Dualisme interpretasi: energi vakum medan versus gaya dipole-dipole terfluktuasi (van der Waals/Lifshitz).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>p</sub> frekuensi plasma logam; &lambda;<sub>T</sub> = &hbar;c/(k<sub>B</sub>T) panjang gelombang termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan skala panjang jarak pelat L terhadap panjang gelombang kulit/plasma &lambda;<sub>p</sub> = 2&pi;c/&omega;<sub>p</sub> dan panjang termal &lambda;<sub>T</sub> (~7,6 &mu;m pada 300 K). Rujuk Weinberg (1995) dan Schwartz (2014, Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung &lambda;<sub>T</sub> pada T = 300 K dan tentukan pada jarak L berapa efek termal mulai mendominasi efek vakum kuantum. Latihan: uraikan mengapa eksperimen menggunakan konfigurasi bola-pelat alih-alih dua pelat sejajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teori Lifshitz untuk bahan dielektrik umum; hanya sebagai analisis batas fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup diskusi energi vakum sebelum berpindah ke ruang-waktu dipercepat dan partikel termal di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa efek Casimir adalah bukti mutlak bahwa kerapatan energi vakum tak terbatas di ruang kosong harus sama dengan energi gelap kosmologis.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Energi Vakum dengan Normal Ordering pada Ruang Terbatas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan kapan prosedur normal ordering sah digunakan dan kapan pergeseran konstanta vakum tidak boleh dibuang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang-waktu homogen tak terbatas: E<sub>0</sub> konstan dan tak bergantung parameter eksperimen.</li>
    <li>Ruang berbatas atau berlatar belakang klasik: E<sub>0</sub>(L) bergantung pada koordinat makroskopis L sehingga turunannya terukur.</li>
    <li>Prinsip praktis: kurangkan nilai referensi E<sub>0</sub>(&infin;), bukan langsung menetapkan setiap mode nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>ren</sub>(L) = E<sub>0</sub>(L) &minus; E<sub>0</sub>(&infin;) energi vakum ter-renormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara formal bahwa :H<sub>L</sub>: membuang konstanta berbeda untuk setiap L, sehingga selisih energi &lang;0<sub>L</sub>|H<sub>L</sub>|0<sub>L</sub>&rang; &minus; &lang;0<sub>&infin;</sub>|H<sub>&infin;</sub>|0<sub>&infin;</sub>&rang; hilang jika normal ordering diterapkan naif per-geometri. Rujuk Peskin & Schroeder (1995, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji perbandingan pada sistem 1+1D dengan dua pelat: satu pada x = 0, satu pada x = L, dan satu pelat referensi jauh di x = D &gg; L sehingga volume total tetap. Latihan: buktikan bahwa energi total E(L) + E(D&minus;L) memberikan gaya yang sama tanpa membuang volume luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasangan efek Casimir dinamis (pelat bergerak).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 9 dan memberi peringatan penting bagi diskusi ketak-unikan vakum pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan normal ordering terpisah untuk setiap konfigurasi jarak pelat L lalu menyimpulkan gaya Casimir bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transformasi Bogoliubov dan Ketidakunikan Keadaan Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan bagaimana pilihan basis mode frekuensi positif dapat berbeda antar-pengamat atau antar-rezim waktu, melahirkan konsep penciptaan partikel dari vakum.</p>
  <details>
  <summary><h3>A. Transformasi Kanonik Linear (Bogoliubov) untuk Boson</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan transformasi linear pencampur operator penciptaan dan pemusnahan yang melestarikan aljabar komutasi bosonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi b<sub>k</sub> = &Sigma;<sub>j</sub> (&alpha;<sub>kj</sub> a<sub>j</sub> + &beta;<sub>kj</sub> a<sup>&dagger;</sup><sub>j</sub>).</li>
    <li>Syarat pelestarian komutator [b<sub>k</sub>, b<sup>&dagger;</sup><sub>l</sub>] = &delta;<sub>kl</sub>: |&alpha;<sub>k</sub>|² &minus; |&beta;<sub>k</sub>|² = 1.</li>
    <li>Identifikasi bilangan partikel baru &lang;0<sub>a</sub>|b<sup>&dagger;</sup><sub>k</sub>b<sub>k</sub>|0<sub>a</sub>&rang; = &Sigma;<sub>j</sub> |&beta;<sub>kj</sub>|².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&alpha;<sub>kj</sub>, &beta;<sub>kj</sub> koefisien Bogoliubov; |0<sub>a</sub>&rang; vakum mode a; |0<sub>b</sub>&rang; vakum mode b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan untuk satu mode tunggal b = &alpha;a + &beta;a<sup>&dagger;</sup> bahwa [b, b<sup>&dagger;</sup>] = |&alpha;|² &minus; |&beta;|² = 1. Evaluasi &lang;0<sub>a</sub>|b<sup>&dagger;</sup>b|0<sub>a</sub>&rang; = |&beta;|² langsung memakai a|0<sub>a</sub>&rang; = 0. Rujuk Bogoliubov (1947) dan Schwartz (2014, Bab 12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan parametrisasi hiperbolik &alpha; = cosh r dan &beta; = sinh r e<sup>i&theta;</sup> untuk menghitung rata-rata jumlah partikel dan variansinya pada |0<sub>a</sub>&rang;. Latihan: buktikan bahwa jika &beta; &ne; 0, maka |0<sub>a</sub>&rang; adalah superposisi keadaan pasangan |2n<sub>b</sub>&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aplikasi superfluiditas Helium-4 atau teori BCS; hanya struktur aljabar QFT.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ruang Fock Bab 4 ke konteks dekomposisi mode non-unik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap transformasi Bogoliubov bersifat satu arah; matriks inversnya selalu ada karena syarat hiperbolik |&alpha;|² &minus; |&beta;|² = 1.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Bogoliubov untuk Fermion</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan syarat pelestarian antikomutasi pada pencampuran operator penciptaan dan pemusnahan fermion.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi c<sub>k</sub> = u<sub>k</sub>b<sub>k</sub> + v<sub>k</sub>b<sup>&dagger;</sup><sub>&minus;k</sub>.</li>
    <li>Syarat pelestarian {c<sub>k</sub>, c<sup>&dagger;</sup><sub>k</sub>} = 1: |u<sub>k</sub>|² + |v<sub>k</sub>|² = 1.</li>
    <li>Konsekuensi batas okupasi: jumlah rata-rata partikel baru &lang;0<sub>b</sub>|c<sup>&dagger;</sup><sub>k</sub>c<sub>k</sub>|0<sub>b</sub>&rang; = |v<sub>k</sub>|² &le; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u<sub>k</sub>, v<sub>k</sub> koefisien Bogoliubov fermionik; parametrisasi sudut &theta;<sub>k</sub> dengan u<sub>k</sub> = cos&theta;<sub>k</sub>, v<sub>k</sub> = sin&theta;<sub>k</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung {c<sub>k</sub>, c<sup>&dagger;</sup><sub>k</sub>} dan {c<sub>k</sub>, c<sub>&minus;k</sub>} secara eksplisit memakai {b<sub>k</sub>, b<sup>&dagger;</sup><sub>k</sub>} = 1. Buktikan bahwa &lang;0<sub>b</sub>|c<sup>&dagger;</sup><sub>k</sub>c<sub>k</sub>|0<sub>b</sub>&rang; = |v<sub>k</sub>|² memenuhi prinsip larangan Pauli. Rujuk Bogoliubov (1958).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan sifat hiperbolik boson (tidak terbatas) terhadap sifat trigonometri fermion (dibatasi 1). Latihan: tuliskan keadaan vakum baru |0<sub>c</sub>&rang; dalam basis |0<sub>b</sub>&rang; untuk sepasang mode k dan &minus;k.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pasangan dua mode sederhana; tidak menurunkan celah energi superkonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 10.A dengan kontras boson vs fermion.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis syarat normalisasi fermion sebagai |u|² &minus; |v|² = 1 mengikuti boson; tanda plus wajib karena relasi antikomutator.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakunikan Vakum pada Ruang-Waktu Berlatar Waktu-Bergantung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara konseptual mengapa ekspansi partikel berubah saat massa efektif m(t) bergantung pada waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan mode (&part;<sub>t</sub>² + &omega;<sub>k</sub>²(t))f<sub>k</sub>(t) = 0 dengan &omega;<sub>k</sub>(t) = &radic;(k² + m²(t)).</li>
    <li>Kondisi vakum in (t &rarr; &minus;&infin;) versus vakum out (t &rarr; +&infin;).</li>
    <li>Produksi pasangan spontan dari perubahan latar waktu-bergantung m(t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>k</sub><sup>in</sup>(t), f<sub>k</sub><sup>out</sup>(t) basis solusi positif di masa lalu dan masa depan asimtotik; &beta;<sub>k</sub> koefisien pencampuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan kedua basis lewat f<sub>k</sub><sup>in</sup>(t) = &alpha;<sub>k</sub>f<sub>k</sub><sup>out</sup>(t) + &beta;<sub>k</sub>f<sub>k</sub><sup>out*</sup>(t). Gunakan Wronskian konstan untuk membuktikan |&alpha;<sub>k</sub>|² &minus; |&beta;<sub>k</sub>|² = 1. Rujuk Weinberg (1995) serta Birrell & Davies.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis kasus transisi massa mendadak dari m<sub>1</sub> ke m<sub>2</sub> pada t = 0 dengan mencocokkan f<sub>k</sub> dan f&#775;<sub>k</sub> di t = 0. Latihan: hitung |&beta;<sub>k</sub>|² sebagai fungsi dari &omega;<sub>1</sub> = &radic;(k²+m<sub>1</sub>²) dan &omega;<sub>2</sub> = &radic;(k²+m<sub>2</sub>²).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan model mainan medan skalar pada ruang datar dengan m(t); tidak menyelesaikan metrik FLRW penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aljabar Subbab 10.A pada contoh dinamika QFT.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah partikel terdefinisi secara unik sepanjang waktu saat m(t) berubah cepat; definisi partikel hanya tajam pada rezim adiabatik.</p>
  </details>
  <details>
  <summary><h3>D. Pengamat Dipercepat dan Efek Unruh (Tinjauan Konseptual)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pengamat dengan percepatan konstan a mendeteksi spektrum termal Bose-Einstein dalam vakum Minkowski.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat Rindler (&eta;, &xi;) untuk pengamat dipercepat uniform di kuadran kanan ruang-waktu.</li>
    <li>Pencampuran mode Minkowski dan mode Rindler melalui koefisien Bogoliubov.</li>
    <li>Suhu Unruh T<sub>U</sub> = &hbar;a / (2&pi;ck<sub>B</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a percepatan proper (m/s²); T<sub>U</sub> suhu Unruh (K); &eta;, &xi; koordinat Rindler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan transformasi koordinat t = &xi; sinh(a&eta;), x = &xi; cosh(a&eta;) untuk memetakan horizon Rindler x = |t|. Nyatakan bentuk akhir distribusi termal n<sub>&omega;</sub> = 1/[exp(2&pi;&omega;/a) &minus; 1]. Rujuk Unruh (1976).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung percepatan proper a (dalam m/s²) yang dibutuhkan agar suhu Unruh mencapai 1 K (gunakan &hbar;/(2&pi;ck<sub>B</sub>) &approx; 4,055 &times; 10<sup>&minus;21</sup> s²K/m). Latihan: evaluasi T<sub>U</sub> pada percepatan gravitasi bumi g = 9,8 m/s².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada intuisi transformasi mode dan skala orde besaran; tidak menurunkan integral analitik kontinum Rindler lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat lokalitas operator medan (Bab 6 &amp; 8) dengan konsep ketergantungan pengamat atas partikel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efek Unruh melanggar invariansi Lorentz; percepatan proper bukan transformasi Lorentz inersial.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kapan Vakum dan Definisi Partikel Bersifat Unik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan peran vektor Killing waktu-seperti (timelike) dan simetri Poincaré dalam menjamin keunikan vakum Minkowski.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat invarian translasi waktu agar mode e<sup>&minus;i&omega;t</sup> terpisah tegas dari e<sup>+i&omega;t</sup>.</li>
    <li>Peran teorema Haag dalam mengingatkan bahwa ruang Fock interaksi tidak ekuivalen uniter dengan ruang Fock bebas.</li>
    <li>Batas praktis untuk perhitungan hamburan energi tinggi di laboratorium.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&xi;<sup>&mu;</sup> vektor Killing timelike; |0&rang; vakum Minkowski invarian Poincaré; |&Omega;&rang; vakum sejati teori interaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga syarat keunikan vakum: ruang-waktu datar, ketiadaan batas/latar waktu-bergantung, dan teori bebas. Rujuk Weinberg (1995, Bab 2–4) dan Haag (1955).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun matriks keputusan: pada situasi mana konsep "jumlah partikel" berlaku eksak (ruang datar bebas), asimtotik (hamburan), atau bergantung pengamat (Rindler / m(t)). Latihan: jelaskan mengapa perbedaan |0&rang; dan |&Omega;&rang; penting bagi perumusan formula LSZ nanti.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Haag dibahas secara kualitatif tanpa pembuktian analisis fungsional C*-aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian medan skalar (Bab 1–10) sebelum beralih ke medan spin-1/2 Dirac pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena partikel bergantung pengamat dalam ruang melengkung, konsep partikel menjadi tidak berguna dalam fisika akselerator ruang datar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Persamaan Dirac dan Aljabar Spinor Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan relativistik orde pertama Dirac, aljabar matriks Clifford &gamma;<sup>&mu;</sup>, serta solusi gelombang bidang spinor u(p,s) dan v(p,s).</p>
  <details>
  <summary><h3>A. Motivasi Dirac: Persamaan Relativistik Orde Pertama dan Matriks &gamma;<sup>&mu;</sup></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aljabar Clifford dari syarat agar persamaan orde pertama tetap mengimplikasikan relasi dispersi Klein-Gordon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz (i&gamma;<sup>&mu;</sup>&part;<sub>&mu;</sub> &minus; m)&psi; = 0 dengan notasi Feynman slash &not;&part; = &gamma;<sup>&mu;</sup>&part;<sub>&mu;</sub>.</li>
    <li>Syarat penguadratan yang memaksa antikomutator Clifford {&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>} = 2g<sup>&mu;&nu;</sup>I<sub>4</sub>.</li>
    <li>Kebutuhan dimensi matriks minimum 4&times;4 di ruang-waktu 3+1 dimensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&gamma;<sup>&mu;</sup> matriks Dirac 4&times;4; &psi; spinor Dirac empat komponen; &psi;&#772; = &psi;<sup>&dagger;</sup>&gamma;<sup>0</sup> spinor adjoin Dirac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan (i&gamma;<sup>&mu;</sup>&part;<sub>&mu;</sub> &minus; m)&psi; = 0 di kiri dengan (&minus;i&gamma;<sup>&nu;</sup>&part;<sub>&nu;</sub> &minus; m) dan gunakan simetri &part;<sub>&mu;</sub>&part;<sub>&nu;</sub> untuk menurunkan {&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>} = 2g<sup>&mu;&nu;</sup>. Rujuk Dirac (1928) dan Peskin & Schroeder (1995, Bab 3.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi sifat ke-Hermitianan matriks Dirac: (&gamma;<sup>0</sup>)<sup>&dagger;</sup> = &gamma;<sup>0</sup> dan (&gamma;<sup>i</sup>)<sup>&dagger;</sup> = &minus;&gamma;<sup>i</sup>, yang diringkas sebagai &gamma;<sup>0</sup>(&gamma;<sup>&mu;</sup>)<sup>&dagger;</sup>&gamma;<sup>0</sup> = &gamma;<sup>&mu;</sup>. Latihan: buktikan mengapa tidak ada matriks 2&times;2 atau 3&times;3 yang memenuhi aljabar Clifford empat dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Spin(1,3) secara abstrak; fokus pada manipulasi matriks yang dipakai di seluruh QFT.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari masalah turunan waktu orde kedua Klein-Gordon (Bab 1.B) dan menyiapkan representasi Weyl/Dirac di Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis konjugat Lorentz-kovarian sebagai &psi;<sup>&dagger;</sup>&psi; alih-alih &psi;&#772;&psi;; &psi;<sup>&dagger;</sup>&psi; adalah komponen waktu suatu empat-vektor, bukan skalar Lorentz.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Weyl (Kiral) dan Representasi Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan dua basis matriks &gamma;<sup>&mu;</sup> utama dan membedakan kegunaan masing-masing pada batas ultrarelativistik versus non-relativistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi Weyl (kiral): &gamma;<sup>0</sup> dan &gamma;<sup>i</sup> blok anti-diagonal memakai matriks Pauli &sigma;<sup>i</sup>.</li>
    <li>Representasi Dirac (standar): &gamma;<sup>0</sup> = diag(I<sub>2</sub>, &minus;I<sub>2</sub>) untuk memisahkan komponen besar dan kecil saat p &ll; m.</li>
    <li>Transformasi kesamaan uniter &gamma;'<sup>&mu;</sup> = U&gamma;<sup>&mu;</sup>U<sup>&dagger;</sup> yang mempertahankan seluruh fisika.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma;<sup>&mu;</sup> = (1, &sigma;), &sigma;&#772;<sup>&mu;</sup> = (1, &minus;&sigma;); &gamma;<sup>5</sup> = i&gamma;<sup>0</sup>&gamma;<sup>1</sup>&gamma;<sup>2</sup>&gamma;<sup>3</sup> matriks kiralitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &gamma;<sup>5</sup> secara eksplisit dalam representasi Weyl: &gamma;<sup>5</sup> = diag(&minus;I<sub>2</sub>, +I<sub>2</sub>) dan buktikan {&gamma;<sup>5</sup>, &gamma;<sup>&mu;</sup>} = 0 serta (&gamma;<sup>5</sup>)² = I<sub>4</sub>. Rujuk Schwartz (2014, Bab 10.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan transformasi uniter U = (1/&radic;2)(&gamma;<sup>0</sup> + &gamma;<sup>5</sup>) yang memetakan basis Weyl ke basis Dirac. Latihan: periksa apakah (&gamma;<sup>0</sup>)² = +I<sub>4</sub> dan (&gamma;<sup>i</sup>)² = &minus;I<sub>4</sub> terpenuhi pada kedua representasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi Majorana hanya disinggung sekilas pada latihan konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan penyelesaian gelombang bidang di Subbab 11.D dan identifikasi helisitas/kiralitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan basis matriks &gamma;<sup>&mu;</sup> mengubah nilai eigen massa atau probabilitas hamburan; semua besaran terukur bersifat bebas-representasi.</p>
  </details>
  <details>
  <summary><h3>C. Lagrangian Dirac, Persamaan Adjoin, dan Arus Vektor Terkonservasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan Dirac dan adjoinnya dari prinsip variasi serta membuktikan kepositifan rapat probabilitas semu klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat Lagrangian &#x2112;<sub>Dirac</sub> = &psi;&#772;(i&gamma;<sup>&mu;</sup>&part;<sub>&mu;</sub> &minus; m)&psi;.</li>
    <li>Variasi independen terhadap &psi;&#772; menghasilkan (i&not;&part; &minus; m)&psi; = 0; terhadap &psi; menghasilkan &psi;&#772;(&minus;i&larr;&not;&part; &minus; m) = 0.</li>
    <li>Arus Noether U(1) j<sup>&mu;</sup> = &psi;&#772;&gamma;<sup>&mu;</sup>&psi; dengan j<sup>0</sup> = &psi;<sup>&dagger;</sup>&psi; &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&larr;&part;<sub>&mu;</sub> turunan yang bekerja ke kiri; j<sup>&mu;</sup> = &psi;&#772;&gamma;<sup>&mu;</sup>&psi; arus vektor Dirac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan persamaan Euler-Lagrange pada &#x2112;<sub>Dirac</sub> untuk &psi;&#772; dan &psi;. Gunakan simetri global &psi; &rarr; e<sup>&minus;i&alpha;</sup>&psi; untuk menurunkan &part;<sub>&mu;</sub>(&psi;&#772;&gamma;<sup>&mu;</sup>&psi;) = 0. Rujuk Peskin & Schroeder (1995, Bab 3.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi dimensi massa [&psi;] = M<sup>3/2</sup> dalam d = 4 dimensi dari syarat [&#x2112;<sub>Dirac</sub>] = M<sup>4</sup>. Latihan: turunkan arus aksial j<sub>5</sub><sup>&mu;</sup> = &psi;&#772;&gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>&psi; dan buktikan &part;<sub>&mu;</sub>j<sub>5</sub><sup>&mu;</sup> = 2im&psi;&#772;&gamma;<sup>5</sup>&psi;.</p>
  <h4>Batas Cakupan</h4>
  <p>Meninjau Lagrangian klasik/Grassmann sebelum kuantisasi di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab masalah j<sup>0</sup> negatif Klein-Gordon pada tingkat fungsi gelombang, namun tetap belum menghentikan energi negatif tanpa kuantisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam teori kuantum mendatang, &psi; adalah medan bernilai operator Grassmann sehingga &psi;<sup>&dagger;</sup>&psi; bukan lagi probabilitas tunggal melainkan bagian dari rapat muatan.</p>
  </details>
  <details>
  <summary><h3>D. Solusi Gelombang Bidang u(p,s) dan v(p,s) serta Hubungan Kelengkapan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan empat solusi bebas persamaan Dirac momentum tetap beserta identitas penjumlahan spin yang krusial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz frekuensi positif &psi;(x) = u(p,s)e<sup>&minus;ip&middot;x</sup> dan negatif &psi;(x) = v(p,s)e<sup>+ip&middot;x</sup>.</li>
    <li>Bentuk eksplisit dalam representasi Weyl menggunakan matriks akar (&radic;(p&middot;&sigma;), &radic;(p&middot;&sigma;&#772;)).</li>
    <li>Normalisasi kovarian u&#772;(p,r)u(p,s) = 2m&delta;<sub>rs</sub>, v&#772;(p,r)v(p,s) = &minus;2m&delta;<sub>rs</sub>, dan hubungan kelengkapan &Sigma;<sub>s</sub> u(p,s)u&#772;(p,s) = &not;p + m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u(p,s) spinor partikel; v(p,s) spinor antipartikel; s &isin; {1, 2} indeks spin; &xi;<sup>s</sup> spinor Pauli dua komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p<sup>&mu;</sup> = (m, 0) (kerangka diam) terlebih dahulu untuk menyelesaikan u(m,s) = &radic;m (&xi;<sup>s</sup>, &xi;<sup>s</sup>)<sup>T</sup>, lalu terapkan boost Lorentz untuk memperoleh bentuk umum u(p,s) = (&radic;(p&middot;&sigma;)&xi;<sup>s</sup>, &radic;(p&middot;&sigma;&#772;)&xi;<sup>s</sup>)<sup>T</sup>. Rujuk Peskin & Schroeder (1995, Bab 3.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi identitas penjumlahan spin &Sigma;<sub>s=1,2</sub> v(p,s)v&#772;(p,s) = &not;p &minus; m secara eksplisit untuk kerangka diam p = (m, 0). Latihan: hitung u<sup>&dagger;</sup>(p,r)u(p,s) = 2E<sub>p</sub>&delta;<sub>rs</sub> dan v<sup>&dagger;</sup>(p,r)v(p,s) = 2E<sub>p</sub>&delta;<sub>rs</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi terikat atom hidrogen dalam potensial Coulomb eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung sebagai koefisien ekspansi mode operator medan Dirac terkuantisasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada normalisasi v&#772;v menjadi +2m atau pada hubungan kelengkapan &Sigma; v v&#772; menjadi &not;p + m.</p>
  </details>
  <details>
  <summary><h3>E. Kiralitas versus Helisitas pada Partikel Bermassa dan Tak Bermassa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan operator proyeksi kiral P<sub>L/R</sub> yang invarian Lorentz dari operator helisitas h yang bergantung kerangka pengamat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyektor kiral P<sub>L</sub> = (1 &minus; &gamma;<sup>5</sup>)/2 dan P<sub>R</sub> = (1 + &gamma;<sup>5</sup>)/2.</li>
    <li>Helisitas h = (p&#770;&middot;&Sigma;)/2 dengan &Sigma;<sup>i</sup> = diag(&sigma;<sup>i</sup>, &sigma;<sup>i</sup>).</li>
    <li>Kesamaan helisitas dan kiralitas tepat ketika m = 0, tetapi berbeda saat m &gt; 0 karena suku massa mencampur &psi;<sub>L</sub> dan &psi;<sub>R</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>L</sub>, P<sub>R</sub> proyektor kiral; h operator helisitas; &psi;<sub>L</sub> = P<sub>L</sub>&psi;, &psi;<sub>R</sub> = P<sub>R</sub>&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang &#x2112;<sub>Dirac</sub> dalam komponen kiral: &#x2112; = &psi;&#772;<sub>L</sub>i&not;&part;&psi;<sub>L</sub> + &psi;&#772;<sub>R</sub>i&not;&part;&psi;<sub>R</sub> &minus; m(&psi;&#772;<sub>L</sub>&psi;<sub>R</sub> + &psi;&#772;<sub>R</sub>&psi;<sub>L</sub>). Amati bahwa suku massa mengkopel kiralitas kiri dan kanan. Rujuk Schwartz (2014, Bab 11.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan dengan boost Lorentz ke kerangka yang menyalip elektron bermassa m &gt; 0 mengapa tanda helisitasnya berbalik sedangkan kiralitas tetap invarian. Latihan: buktikan bahwa P<sub>L</sub>² = P<sub>L</sub>, P<sub>R</sub>² = P<sub>R</sub>, dan P<sub>L</sub>P<sub>R</sub> = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme Higgs pembentuk massa fermion kiral dalam Model Standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas struktur spinor menjelang kuantisasi fermion Bab 12 dan bukti spin-statistik Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah helisitas dan kiralitas secara bergantian untuk elektron bermassa; keduanya hanya identik pada limit tak bermassa m &rarr; 0.</p>
  </details>
  <details>
  <summary><h3>F. Bilinear Lorentz dari Spinor Dirac dan Transformasi Diskritnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan 16 kombinasi matriks bilinear &psi;&#772;&Gamma;&psi; berdasarkan sifat transformasi Lorentz dan paritasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lima kelas bilinear: skalar (1), pseudoskalar (1), vektor (4), aksial-vektor (4), dan tensor antisimetris (6).</li>
    <li>Hukum transformasi paritas P: &psi;(t, x) &rarr; &gamma;<sup>0</sup>&psi;(t, &minus;x).</li>
    <li>Penggunaan bilinear dalam membangun suku interaksi yang sah secara Lorentz.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Gamma; &isin; {I, i&gamma;<sup>5</sup>, &gamma;<sup>&mu;</sup>, &gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>, &sigma;<sup>&mu;&nu;</sup> = (i/2)[&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>]}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa transformasi masing-masing kelas di bawah P dengan memanfaatkan (&gamma;<sup>0</sup>)² = I dan &gamma;<sup>0</sup>&gamma;<sup>i</sup>&gamma;<sup>0</sup> = &minus;&gamma;<sup>i</sup>. Rujuk Peskin & Schroeder (1995, Bab 3.4 &amp; 3.6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah komponen independen 1 + 1 + 4 + 4 + 6 = 16 dan kaitkan dengan ruang matriks kompleks 4&times;4. Latihan: buktikan sifat transformasi paritas bagi &psi;&#772;&gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>&psi; dan tentukan tanda komponen waktu dan ruangnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau transformasi bilinear klasik; verifikasi operator &#x1D49E;, &#x1D4AB;, &#x1D4AF; penuh pada medan kuantum diulas singkat di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan kosakata interaksi fermionik (mis. Yukawa &phi;&psi;&#772;&psi; dan arus QED A<sub>&mu;</sub>&psi;&#772;&gamma;<sup>&mu;</sup>&psi;).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &psi;&#772;i&gamma;<sup>5</sup>&psi; bersifat skalar di bawah paritas; faktor &gamma;<sup>5</sup> membalik tanda saat cerminan spasial dilakukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kuantisasi Kanonik Medan Dirac (Fermion)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan kegagalan kuantisasi komutator pada medan Dirac dan menerapkan antikomutasi kanonik untuk menghasilkan spektrum positif definit serta muatan partikel-antipartikel.</p>
  <details>
  <summary><h3>A. Kegagalan Kuantisasi Komutator untuk Medan Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mencoba mengkuantisasi medan Dirac dengan relasi komutator menghasilkan Hamiltonian tanpa batas bawah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi mode &psi;(x) = &int; [d³p/(2&pi;)³] (1/&radic;(2E<sub>p</sub>)) &Sigma;<sub>s</sub> [a<sub>p</sub><sup>s</sup>u<sup>s</sup>(p)e<sup>&minus;ip&middot;x</sup> + b<sub>p</sub><sup>s&dagger;</sup>v<sup>s</sup>(p)e<sup>ip&middot;x</sup>].</li>
    <li>Hitung H = &int; d³x &psi;<sup>&dagger;</sup>(&minus;i&alpha;&middot;&nabla; + &beta;m)&psi;.</li>
    <li>Kemunculan tanda minus pada suku b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup>: H = &int; [d³p/(2&pi;)³] &Sigma;<sub>s</sub> E<sub>p</sub> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> &minus; b<sub>p</sub><sup>s</sup>b<sub>p</sub><sup>s&dagger;</sup>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&alpha;<sup>i</sup> = &gamma;<sup>0</sup>&gamma;<sup>i</sup>, &beta; = &gamma;<sup>0</sup> matriks Dirac lama; E<sub>p</sub> = &radic;(p² + m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ortogonalitas u<sup>&dagger;</sup>(p,r)u(p,s) = v<sup>&dagger;</sup>(p,r)v(p,s) = 2E<sub>p</sub>&delta;<sub>rs</sub> untuk menunjukkan tanda minus relatif di depan b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup>. Jika [b, b<sup>&dagger;</sup>] = +1 dipakai, mengganti b b<sup>&dagger;</sup> menjadi b<sup>&dagger;</sup>b + 1 menyisakan tanda minus &minus;E<sub>p</sub>b<sup>&dagger;</sup>b sehingga energi tak terbatas ke bawah. Rujuk Peskin & Schroeder (1995, Bab 3.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah memilih tanda [b, b<sup>&dagger;</sup>] = &minus;1 dapat menyelamatkan positivitas energi; tunjukkan bahwa pilihan itu justru menghasilkan keadaan bernorma negatif &lang;0|b b<sup>&dagger;</sup>|0&rang; = &minus;1. Latihan: rangkum kedua kegagalan tersebut (energi negatif vs norma negatif) dalam argumen logis singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti spin-statistik lengkap lintas seluruh spin dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi langsung peralihan ke relasi antikomutasi pada Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda minus pada b b<sup>&dagger;</sup> dapat dihapus begitu saja dengan normal ordering tanpa mengganti tanda operator penciptaan-pemusnahan.</p>
  </details>
  <details>
  <summary><h3>B. Relasi Antikomutasi Kanonik Waktu-Sama untuk &psi;(x) dan &psi;<sup>&dagger;</sup>(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan relasi antikomutasi pada operator medan Dirac dan membuktikan ekuivalensinya dengan antikomutator a<sub>p</sub><sup>s</sup>, b<sub>p</sub><sup>s</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Postulat {&psi;<sub>a</sub>(x,t), &psi;<sub>b</sub><sup>&dagger;</sup>(y,t)} = &delta;<sup>(3)</sup>(x&minus;y)&delta;<sub>ab</sub> dan {&psi;<sub>a</sub>, &psi;<sub>b</sub>} = {&psi;<sub>a</sub><sup>&dagger;</sup>, &psi;<sub>b</sub><sup>&dagger;</sup>} = 0.</li>
    <li>Momentum konjugat &pi;(x) = &part;&#x2112;/&part;&psi;&#775; = i&psi;<sup>&dagger;</sup>(x).</li>
    <li>Bukti bahwa {a<sub>p</sub><sup>r</sup>, a<sub>q</sub><sup>s&dagger;</sup>} = {b<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s&dagger;</sup>} = (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q)&delta;<sup>rs</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a, b indeks spinor 1..4; r, s indeks spin 1..2; &pi;<sub>a</sub> = i&psi;<sub>a</sub><sup>&dagger;</sup> momentum konjugat Dirac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi mode ke dalam {&psi;<sub>a</sub>(x,t), &psi;<sub>b</sub><sup>&dagger;</sup>(y,t)} dan manfaatkan hubungan kelengkapan &Sigma;<sub>s</sub> u<sup>s</sup>u<sup>s&dagger;</sup> + &Sigma;<sub>s</sub> v<sup>s</sup>v<sup>s&dagger;</sup> = 2E<sub>p</sub>I<sub>4</sub> untuk mendapatkan &delta;<sup>(3)</sup>(x&minus;y)&delta;<sub>ab</sub>. Rujuk Schwartz (2014, Bab 12.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa {&psi;(x,t), &pi;(y,t)} = i&delta;<sup>(3)</sup>(x&minus;y) sesuai dengan aturan penggantian kurung klasik. Latihan: buktikan bahwa antikomutator silang {a<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s</sup>} = {a<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s&dagger;</sup>} = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas medan Weyl murni maupun medan Majorana.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi aljabar Jordan-Wigner (Bab 4.C) ke medan spinor relativistik lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda i di depan fungsi delta pada {&psi;(x,t), &psi;<sup>&dagger;</sup>(y,t)}; faktor i sudah diserap oleh definisi momentum konjugat &pi; = i&psi;<sup>&dagger;</sup>.</p>
  </details>
  <details>
  <summary><h3>C. Hamiltonian Dirac Terurut Normal dan Energi Titik-Nol Negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa antikomutasi membalik tanda suku energi antipartikel menjadi positif sekaligus menghasilkan energi vakum negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup> = &minus;b<sub>p</sub><sup>&dagger;</sup>b<sub>p</sub> + (2&pi;)³&delta;<sup>(3)</sup>(0).</li>
    <li>Bentuk akhir H = &int; [d³p/(2&pi;)³] &Sigma;<sub>s</sub> E<sub>p</sub> [a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> + b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup> &minus; 2(2&pi;)³&delta;<sup>(3)</sup>(0)].</li>
    <li>Aturan normal ordering fermionik :b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup>: = &minus;b<sub>p</sub><sup>&dagger;</sup>b<sub>p</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>0,Dirac</sub> = &minus;2&Sigma;<sub>p</sub> E<sub>p</sub> energi vakum fermionik (faktor 2 untuk dua keadaan spin, tanda minus karena statistik Fermi-Dirac).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan seluruh langkah aljabar dari H = &int; d³x &psi;<sup>&dagger;</sup>(&minus;i&alpha;&middot;&nabla; + &beta;m)&psi; hingga munculnya energi positif untuk partikel (a<sup>&dagger;</sup>a) maupun antipartikel (b<sup>&dagger;</sup>b). Rujuk Peskin & Schroeder (1995, Bab 3.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan energi vakum satu medan skalar real (+&frac12;&Sigma;&omega;<sub>p</sub>) dengan satu medan Dirac (&minus;2&Sigma;E<sub>p</sub>). Latihan: tentukan berapa banyak derajat kebebasan bosonik real bermassa sama yang diperlukan untuk membatalkan divergensi energi titik-nol satu medan Dirac (dasar intuisi supersimetri).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas supersimetri secara penuh; hanya perbandingan tanda vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke energi titik-nol Bab 5.C dan efek Casimir Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif ketika melakukan normal ordering dua operator fermionik sehingga menghasilkan tanda energi atau muatan yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Muatan Q, Momentum P<sup>&mu;</sup>, dan Spin Intrinsik Medan Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan operator muatan terkonservasi Q dan empat-momentum P<sup>&mu;</sup> dalam basis partikel-antipartikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Q = &int; d³x :&psi;<sup>&dagger;</sup>&psi;: = &int; [d³p/(2&pi;)³] &Sigma;<sub>s</sub> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> &minus; b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>).</li>
    <li>P<sup>i</sup> = &int; d³x :&psi;<sup>&dagger;</sup>(&minus;i&part;<sup>i</sup>)&psi;: = &int; [d³p/(2&pi;)³] &Sigma;<sub>s</sub> p<sup>i</sup> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> + b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>).</li>
    <li>Operator spin pada kerangka diam S<sub>z</sub> = &frac12;&int; d³x :&psi;<sup>&dagger;</sup>&Sigma;<sup>3</sup>&psi;:.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N<sub>a</sub> = a<sup>&dagger;</sup>a jumlah elektron; N<sub>b</sub> = b<sup>&dagger;</sup>b jumlah positron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tanda Q pada a<sub>p</sub><sup>s&dagger;</sup>|0&rang; (+1 atau &minus;e) dan b<sub>p</sub><sup>s&dagger;</sup>|0&rang; (&minus;1 atau +e). Periksa komutator [H, Q] = 0 dan [P<sup>i</sup>, a<sub>p</sub><sup>s&dagger;</sup>] = p<sup>i</sup>a<sub>p</sub><sup>s&dagger;</sup>. Rujuk Peskin & Schroeder (1995, Bab 3.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai eigen S<sub>z</sub> pada keadaan satu partikel diam a<sub>0</sub><sup>&uparrow;&dagger;</sup>|0&rang; dan satu antipartikel diam b<sub>0</sub><sup>&uparrow;&dagger;</sup>|0&rang;, perhatikan pembalikan tanda spin antipartikel pada definisi v(p,s). Latihan: buktikan bahwa &lang;0|:&psi;<sup>&dagger;</sup>&psi;:|0&rang; = 0 tanpa membuang derajat kebebasan fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan bebas; tidak menyertakan interaksi elektromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh besaran terkonservasi medan Dirac bebas setara dengan Bab 7.C pada medan skalar kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operator b<sub>p</sub><sup>&dagger;</sup> memiliki momentum &minus;p atau spin yang sama dengan indeks v(p,s); tanda pada suku e<sup>+ip&middot;x</sup> membalik momentum dan spin antipartikel.</p>
  </details>
  <details>
  <summary><h3>E. Propagator Feynman Fermion S<sub>F</sub>(x&minus;y)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fungsi korelasi dua-titik terurut waktu untuk medan Dirac beserta resep pengurutan waktu fermionik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi T&psi;(x)&psi;&#772;(y) = &theta;(x<sup>0</sup>&minus;y<sup>0</sup>)&psi;(x)&psi;&#772;(y) &minus; &theta;(y<sup>0</sup>&minus;x<sup>0</sup>)&psi;&#772;(y)&psi;(x).</li>
    <li>Ekspresi momentum S<sub>F</sub>(x&minus;y) = &int; [d⁴p/(2&pi;)⁴] [i(&not;p + m)/(p² &minus; m² + i&epsilon;)] e<sup>&minus;ip&middot;(x&minus;y)</sup>.</li>
    <li>Hubungan operator (i&not;&part;<sub>x</sub> &minus; m)S<sub>F</sub>(x&minus;y) = i&delta;<sup>(4)</sup>(x&minus;y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S<sub>F</sub>(x&minus;y) matriks propagator Dirac 4&times;4; tanda minus pada T&psi;&psi;&#772; akibat statistik fermionik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hubungan kelengkapan &Sigma;<sub>s</sub> u(p,s)u&#772;(p,s) = &not;p + m dan &Sigma;<sub>s</sub> v(p,s)v&#772;(p,s) = &not;p &minus; m saat mengevaluasi kedua suku fungsi tangga &theta;. Rujuk Peskin & Schroeder (1995, Bab 3.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa S<sub>F</sub>(x&minus;y) = (i&not;&part;<sub>x</sub> + m)D<sub>F</sub>(x&minus;y) dengan D<sub>F</sub> propagator Feynman skalar Bab 8.D. Latihan: periksa dimensi massa [S<sub>F</sub>(p)] = M<sup>&minus;1</sup> versus [D<sub>F</sub>(p)] = M<sup>&minus;2</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi jejak matriks gamma untuk tampang lintang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan propagator D<sub>F</sub> dalam perluasan teorema Wick Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada suku &theta;(y<sup>0</sup>&minus;x<sup>0</sup>) dalam definisi T&psi;(x)&psi;&#772;(y); tanpa tanda minus tersebut, S<sub>F</sub> gagal menjadi fungsi Green persamaan Dirac.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Teorema Spin-Statistik dan Kausalitas Medan Fermion</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan mikrokausalitas antikomutator medan Dirac serta menjelaskan alasan fisis-relativistik mengapa spin bulat wajib tunduk pada statistik Bose-Einstein dan spin setengah bulat pada Fermi-Dirac.</p>
  <details>
  <summary><h3>A. Mikrokausalitas Antikomutator {&psi;(x), &psi;&#772;(y)} = 0 di Luar Kerucut Cahaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk operator fermionik, besaran observabel kuadratik memenuhi komutator kausal tepat karena antikomutator medan bernilai nol pada interval spacelike.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi {&psi;<sub>a</sub>(x), &psi;&#772;<sub>b</sub>(y)} = (i&not;&part;<sub>x</sub> + m)<sub>ab</sub> i&Delta;(x&minus;y).</li>
    <li>Bukti bahwa {&psi;(x), &psi;&#772;(y)} = 0 untuk (x&minus;y)² &lt; 0 akibat sifat fungsi Pauli-Jordan &Delta;(x&minus;y).</li>
    <li>Bukti bahwa besaran terukur seperti arus j<sup>&mu;</sup>(x) = &psi;&#772;(x)&gamma;<sup>&mu;</sup>&psi;(x) memenuhi [j<sup>&mu;</sup>(x), j<sup>&nu;</sup>(y)] = 0 pada interval spacelike.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;(x&minus;y) fungsi Pauli-Jordan dari Bab 8.A; j<sup>&mu;</sup>(x) arus terukur kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas operator [AB, CD] = A{B,C}D &minus; AC{B,D} + {A,C}DB &minus; C{A,D}B untuk membuktikan [j<sup>&mu;</sup>(x), j<sup>&nu;</sup>(y)] = 0 selama {&psi;(x), &psi;&#772;(y)} = 0. Rujuk Peskin & Schroeder (1995, Bab 3.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi apakah [j<sup>&mu;</sup>(x), j<sup>&nu;</sup>(y)] tetap lenyap bila medan Dirac dipaksa memenuhi komutator [&psi;(x), &psi;&#772;(y)] = 0; periksa kemunculan suku selisih D(x&minus;y) + D(y&minus;x) yang tidak lenyap di luar kerucut cahaya. Latihan: uji identitas yang sama bagi rapat Hamiltonian &#x210B;(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau medan bebas spin-0 dan spin-1/2.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan mikrokausalitas skalar (Bab 8) ke medan Dirac (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira observabel fisik adalah &psi;(x) sendiri; untuk fermion, hanya kombinasi bilangan genap medan (bilinear seperti j<sup>&mu;</sup> dan &#x210B;) yang dapat diamati dan wajib saling berkomutasi pada interval spacelike.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Spin-0 Gagal dengan Statistik Fermi-Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa memaksakan antikomutator pada medan skalar Klein-Gordon melanggar kausalitas di luar kerucut cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji substitusi {a<sub>p</sub>, a<sup>&dagger;</sup><sub>q</sub>} = (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q) ke dalam &phi;(x).</li>
    <li>Munculnya antikomutator {&phi;(x), &phi;(y)} = D(x&minus;y) + D(y&minus;x) yang bertanda tambah.</li>
    <li>Ketidakmampuan D(x&minus;y) + D(y&minus;x) untuk lenyap di luar kerucut cahaya (2D(0,r) &ne; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D(x&minus;y) fungsi Wightman Bab 8.B; &sigma; tanda statistik (+1 boson, &minus;1 fermion).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung [&phi;(x)², &phi;(y)²] atau {&phi;(x), &phi;(y)} saat &phi; memenuhi antikomutator. Pada interval spacelike (0, r), D(0, r) + D(0, &minus;r) = 2D(0, r) = [m/(2&pi;²r)]K<sub>1</sub>(mr) &gt; 0. Rujuk Schwartz (2014, Bab 12.6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai numerik 2D(0, 1/m) dalam satuan m² menggunakan K<sub>1</sub>(1) &approx; 0,602. Latihan: jelaskan pula kegagalan kedua berupa munculnya suku &minus;a<sup>&dagger;</sup>a pada Hamiltonian jika antikomutator dipakai untuk boson skalar.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis khusus pada medan skalar Hermitian; kasus skalar kompleks memberikan kesimpulan identik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembuktian kegagalan komutator untuk Dirac pada Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap larangan Pauli hanya sifat kimiawi elektron; untuk partikel skalar relativistik, statistik Fermi-Dirac secara langsung merusak kausalitas ruang-waktu.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan Spin, Representasi Lorentz, dan Tanda Rotasi 2&pi;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual bagaimana sifat transformasi rotasi 2&pi; mengaitkan spin setengah bulat dengan tanda minus antikomutasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi grup rotasi SU(2): R(2&pi;) = (&minus;1)<sup>2s</sup>.</li>
    <li>Hubungan antara pertukaran dua partikel identik dan rotasi 2&pi; di ruang konfigurasi (argumen Dirac-Feynman).</li>
    <li>Klasifikasi umum: spin bulat (s = 0, 1, 2, &hellip;) &harr; boson; spin setengah bulat (s = 1/2, 3/2, &hellip;) &harr; fermion.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s bilangan kuantum spin; R(2&pi;) operator rotasi penuh 360&deg;; SU(2) selimut ganda SO(3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau jalur pertukaran dua partikel identik sebagai deformasi topologis sabuk (Dirac belt trick) dalam ruang SO(3). Hubungkan dengan pernyataan formal teorema Pauli (1940) bahwa medan spin-s wajib memakai komutator (s bulat) atau antikomutator (s setengah bulat). Rujuk Weinberg (1995, Bab 5.7) dan Schwartz (2014, Bab 12.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun tabel pasangan spin, jenis medan (skalar, Dirac, vektor), relasi aljabar ([&middot;,&middot;] vs {&middot;,&middot;}), dan tanda di bawah pertukaran 2&pi; untuk s = 0, 1/2, 1, 3/2, 2. Latihan: jelaskan mengapa dalam 2+1 dimensi (anyon) teorema spin-statistik tidak lagi membatasi fase pertukaran pada &plusmn;1 saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen sabuk bersifat heuristik-topologis; bukti aksiomatik Streater-Wightman berada di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat aljabar Bab 4, 8, dan 12 ke dalam satu hukum universal alam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa teorema spin-statistik juga berlaku bagi partikel non-relativistik tanpa syarat kausalitas Lorentz; mekanika kuantum non-relativistik sebenarnya mengizinkan statistik terbalik secara konsisten matematis.</p>
  </details>
  <details>
  <summary><h3>D. Simetri CPT sebagai Konsekuensi Lokalitas Lorentz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan struktur teorema CPT secara ringkas sebagai jaminan kesamaan massa dan waktu hidup partikel-antipartikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi operator anti-uniter &Theta; = CPT pada medan lokal.</li>
    <li>Invariansi setiap QFT lokal, Lorentz-invarian, dan Hermitian di bawah CPT.</li>
    <li>Implikasi uji presisi eksperimental: |m<sub>p</sub> &minus; m<sub>p&#772;</sub>|/m<sub>p</sub> &lt; 10<sup>&minus;10</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Theta; = CPT operator anti-uniter gabungan; C, P, T operator diskrit Bab 3.D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa aksi &Theta;&phi;(x)&Theta;<sup>&minus;1</sup> = &phi;<sup>&dagger;</sup>(&minus;x) pada medan skalar kompleks dan tunjukkan invariansi aksi S = &int; d⁴x &#x2112;. Rujuk Schwartz (2014, Bab 11) dan Weinberg (1995, Bab 5.8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa teori yang melanggar paritas (P) dan CP secara individual (seperti interaksi lemah) tetap dapat mempertahankan simetri CPT. Latihan: jelaskan implikasi eksperimental jika ditemukan selisih massa antara proton dan antiproton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan bukti penuh teorema Lüders-Pauli untuk spin sebarang; hanya verifikasi pada skalar dan tinjauan teorema.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi diskusi kesamaan massa partikel-antipartikel dari Bab 7.D dan 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena CPT selalu lestari dalam QFT lokal, maka C, P, dan T secara terpisah juga wajib selalu lestari.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Uji Konsistensi Medan Spin-0 dan Spin-1/2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun perbandingan sistematis antara kuantisasi medan skalar Klein-Gordon dan medan spinor Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan orde turunan Lagrangian, dimensi massa medan, dan jumlah derajat kebebasan per titik momentum.</li>
    <li>Perbandingan tanda energi vakum, normal ordering, dan struktur propagator Feynman.</li>
    <li>Evaluasi kesiapan untuk melangkah ke medan gauge ber-spin 1 dan teori interaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>[&phi;] = M, [&psi;] = M<sup>3/2</sup>; D<sub>F</sub> vs S<sub>F</sub>; derajat kebebasan spin (1 vs 2 + 2 antipartikel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks perbandingan 8 atribut utama antara medan skalar real, skalar kompleks, dan Dirac (derajat kebebasan, aljabar waktu-sama, bentuk H bebas, tanda E<sub>0</sub>, bentuk muatan Q, propagator, statistik, batas interaksi). Rujuk Peskin & Schroeder (1995, Bab 2–3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi konsistensi dimensi massa untuk kombinasi y&phi;&psi;&#772;&psi; (interaksi Yukawa) dan g(&phi;<sup>&dagger;</sup>&phi;)². Latihan: identifikasi tiga perubahan tanda wajib saat mengubah ekspresi aljabar bosonik ke fermionik.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis perbandingan; tidak menambahkan materi baru di luar Bab 5–12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok medan bebas spin-0 dan spin-1/2 sebelum masuk ke medan elektromagnetik pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai propagator D<sub>F</sub> untuk fermion atau melupakan faktor &not;p + m pada pembilang S<sub>F</sub>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Kuantisasi Medan Elektromagnetik (Spin-1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tantangan unik kuantisasi medan tak bermassa ber-spin 1 akibat invariansi gauge dan menjelaskan dua pendekatan kanonik utama (gauge Coulomb dan gauge kovarian).</p>
  <details>
  <summary><h3>A. Lagrangian Maxwell, Tensor F<sub>&mu;&nu;</sub>, dan Kendala Momentum Konjugat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa kuantisasi kanonik langsung gagal pada medan vektor empat-komponen A<sub>&mu;</sub> karena lenyapnya &pi;<sup>0</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi F<sub>&mu;&nu;</sub> = &part;<sub>&mu;</sub>A<sub>&nu;</sub> &minus; &part;<sub>&nu;</sub>A<sub>&mu;</sub> dan &#x2112;<sub>Maxwell</sub> = &minus;&frac14;F<sub>&mu;&nu;</sub>F<sup>&mu;&nu;</sup>.</li>
    <li>Invariansi gauge A<sub>&mu;</sub> &rarr; A<sub>&mu;</sub> + &part;<sub>&mu;</sub>&chi;(x).</li>
    <li>Momentum konjugat &pi;<sup>&mu;</sup> = &part;&#x2112;/&part;(&part;<sub>0</sub>A<sub>&mu;</sub>) = &minus;F<sup>0&mu;</sup> sehingga &pi;<sup>0</sup> = 0 secara identik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A<sub>&mu;</sub> = (&Phi;, A) empat-potensial elektromagnetik; F<sub>&mu;&nu;</sub> tensor kuat medan; &pi;<sup>i</sup> = &minus;E<sup>i</sup> medan listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &pi;<sup>0</sup> = &part;&#x2112;/&part;(&part;<sub>0</sub>A<sub>0</sub>) = 0 karena F<sub>00</sub> = 0 secara antisimetris. Amati bahwa [A<sub>0</sub>(x,t), &pi;<sup>0</sup>(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y) menjadi kontradiktif (0 = i&delta;). Rujuk Peskin & Schroeder (1995, Bab 9.4) dan Weinberg (1995, Bab 8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa &#x2112;<sub>Maxwell</sub> = &frac12;(E² &minus; B²) dalam notasi tiga-vektor dengan konvensi metrik (+,&minus;,&minus;,&minus;). Latihan: verifikasi bahwa persamaan Euler-Lagrange terhadap A<sub>&nu;</sub> menghasilkan &part;<sub>&mu;</sub>F<sup>&mu;&nu;</sup> = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas medan Yang-Mills non-Abelian; terbatas pada teori Abelian U(1) bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengontraskan kendala medan gauge terhadap kuantisasi mulus medan skalar (Bab 5) dan Dirac (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengkuantisasi A<sub>&mu;</sub> seperti empat medan skalar independen tanpa memperbaiki gauge; hal itu menghasilkan derajat kebebasan hantu bernorma negatif.</p>
  </details>
  <details>
  <summary><h3>B. Gauge Coulomb (&nabla;&middot;A = 0) dan Dua Polarisasi Transversal Foton</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan derajat kebebasan tak fisis melalui pemilihan gauge Coulomb untuk mempertahankan positivitas ruang Hilbert secara terang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi A<sub>0</sub> melalui hukum Gauss &nabla;²A<sub>0</sub> = &minus;&rho; (bernilai nol pada medan bebas).</li>
    <li>Ekspansi mode A(x) dengan dua vektor polarisasi transversal &epsilon;<sup>&lambda;</sup>(p) yang memenuhi p&middot;&epsilon;<sup>&lambda;</sup>(p) = 0.</li>
    <li>Hamiltonian bebas H = &int; [d³p/(2&pi;)³] &Sigma;<sub>&lambda;=1,2</sub> |p| a<sub>p</sub><sup>&lambda;&dagger;</sup>a<sub>p</sub><sup>&lambda;</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lambda; = 1, 2 indeks polarisasi transversal; &epsilon;<sup>&lambda;</sup>(p) vektor polarisasi ternormalisasi; &omega;<sub>p</sub> = |p|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi komutasi transversal [A<sub>i</sub>(x,t), &minus;E<sub>j</sub>(y,t)] = i&delta;<sub>ij</sub><sup>&perp;</sup>(x&minus;y) dengan proyektor transversal &int; [d³k/(2&pi;)³] (&delta;<sub>ij</sub> &minus; k<sub>i</sub>k<sub>j</sub>/k²)e<sup>ik&middot;(x&minus;y)</sup>. Rujuk Weinberg (1995, Bab 8.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa untuk foton bergerak di arah +z, vektor polarisasi &epsilon;<sup>(1)</sup> = (1,0,0) dan &epsilon;<sup>(2)</sup> = (0,1,0) memenuhi &Sigma;<sub>&lambda;</sub> &epsilon;<sub>i</sub><sup>&lambda;</sup>&epsilon;<sub>j</sub><sup>&lambda;</sup> = &delta;<sub>ij</sub> &minus; p&#770;<sub>i</sub>p&#770;<sub>j</sub>. Latihan: tuliskan vektor polarisasi helisitas sirkular &epsilon;<sup>&plusmn;</sup> = (&epsilon;<sup>(1)</sup> &plusmn; i&epsilon;<sup>(2)</sup>)/&radic;2.</p>
  <h4>Batas Cakupan</h4>
  <p>Gauge Coulomb kehilangan kovariansi Lorentz eksplisit walaupun tetap menghasilkan besaran fisis yang invarian Lorentz.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung ke dua polarisasi foton yang digunakan pada efek Casimir 3+1D di Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi delta biasa &delta;<sub>ij</sub>&delta;<sup>(3)</sup>(x&minus;y) dalam gauge Coulomb; hal itu melanggar syarat &nabla;&middot;E = 0.</p>
  </details>
  <details>
  <summary><h3>C. Gauge Kovarian Lorenz (Gupta-Bleuler) dan Penetapan Gauge &xi;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan suku penetapan gauge &minus;(1/2&xi;)(&part;<sub>&mu;</sub>A<sup>&mu;</sup>)² agar kuantisasi tetap kovarian Lorentz secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian termodifikasi &#x2112; = &minus;&frac14;F<sub>&mu;&nu;</sub>F<sup>&mu;&nu;</sup> &minus; (1/2&xi;)(&part;<sub>&mu;</sub>A<sup>&mu;</sup>)².</li>
    <li>Pilihan gauge Feynman (&xi; = 1): persamaan gerak menjadi □A<sub>&mu;</sub> = 0.</li>
    <li>Munculnya komutator kovarian [a<sub>p</sub><sup>&lambda;</sup>, a<sub>q</sub><sup>&lambda;'&dagger;</sup>] = &minus;g<sup>&lambda;&lambda;'</sup>(2&pi;)³&delta;<sup>(3)</sup>(p&minus;q) dan keadaan timelike bernorma negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&xi; parameter gauge R<sub>&xi;</sub>; g<sup>00</sup> = +1, g<sup>ii</sup> = &minus;1 sehingga polarisasi &lambda; = 0 memiliki norma negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &pi;<sup>0</sup> = &minus;(1/&xi;)&part;<sub>&mu;</sub>A<sup>&mu;</sup> &ne; 0. Pada &xi; = 1, terapkan kondisi fisik Gupta-Bleuler (&part;<sub>&mu;</sub>A<sup>&mu;</sup>)<sup>(+)</sup>|&Psi;<sub>phys</sub>&rang; = 0 untuk menyingkirkan foton timelike dan longitudinal yang saling meniadakan dalam energi. Rujuk Schwartz (2014, Bab 8.4) dan Peskin & Schroeder (1995, Bab 9.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa pada |&Psi;<sub>phys</sub>&rang;, kontribusi mode &lambda; = 0 dan mode longitudinal &lambda; = 3 pada nilai harap Hamiltonian saling membatalkan tepat. Latihan: tuliskan syarat Gupta-Bleuler dalam ruang momentum sebagai (a<sub>p</sub><sup>0</sup> &minus; a<sub>p</sub><sup>3</sup>)|&Psi;<sub>phys</sub>&rang; = 0 untuk p = (&omega;, 0, 0, &omega;).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hantu Faddeev-Popov (yang hanya diperlukan pada teori non-Abelian).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk propagator foton kovarian pada Subbab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus syarat Gupta-Bleuler dan tetap menganggap seluruh empat polarisasi foton adalah keadaan fisik berprobabilitas positif.</p>
  </details>
  <details>
  <summary><h3>D. Propagator Foton dalam Gauge Feynman dan Gauge Umum R<sub>&xi;</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan propagator terurut waktu untuk medan vektor tak bermassa dan menjelaskan ketergantungannya pada parameter gauge &xi;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator umum D<sub>&mu;&nu;</sub>(p) = [&minus;i/(p² + i&epsilon;)][g<sub>&mu;&nu;</sub> &minus; (1&minus;&xi;)p<sub>&mu;</sub>p<sub>&nu;</sub>/p²].</li>
    <li>Gauge Feynman (&xi; = 1): D<sub>&mu;&nu;</sub>(p) = &minus;ig<sub>&mu;&nu;</sub>/(p² + i&epsilon;).</li>
    <li>Gauge Landau (&xi; = 0): propagator bersifat transversal tepat p<sup>&mu;</sup>D<sub>&mu;&nu;</sub>(p) = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D<sub>&mu;&nu;</sub>(x&minus;y) = &lang;0|TA<sub>&mu;</sub>(x)A<sub>&nu;</sub>(y)|0&rang; propagator foton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inversikan operator kuadratik dalam aksi momentum &minus;[p²g<sup>&mu;&nu;</sup> &minus; (1 &minus; 1/&xi;)p<sup>&mu;</sup>p<sup>&nu;</sup>] dengan ansatz Ag<sub>&nu;&rho;</sub> + Bp<sub>&nu;</sub>p<sub>&rho;</sub>/p² untuk menurunkan D<sub>&mu;&nu;</sub>(p). Rujuk Schwartz (2014, Bab 8.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa jika propagator foton dikontraksikan dengan arus terkonservasi (p<sup>&mu;</sup>J<sub>&mu;</sub>(p) = 0, identitas Ward), suku (1&minus;&xi;)p<sub>&mu;</sub>p<sub>&nu;</sub>/p² lenyap otomatis. Latihan: periksa batas gauge Feynman &xi; = 1 dan Landau &xi; = 0 dari ekspresi umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada propagator pohon bebas; tidak menghitung polarisasi vakum QED.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar propagator bebas buku (D<sub>F</sub> skalar, S<sub>F</sub> fermion, D<sub>&mu;&nu;</sub> foton).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa besaran terukur seperti tampang lintang hamburan bergantung pada nilai &xi;; suku bergantung-&xi; wajib batal oleh konservasi arus.</p>
  </details>
  <details>
  <summary><h3>E. Medan Vektor Bermassa Proca (Perbandingan Singkat)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan medan vektor tak bermassa Maxwell dengan medan Proca bermassa m &gt; 0 untuk memperjelas asal derajat kebebasan ketiga (longitudinal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian Proca: &#x2112; = &minus;&frac14;F<sub>&mu;&nu;</sub>F<sup>&mu;&nu;</sup> + &frac12;m²A<sub>&mu;</sub>A<sup>&mu;</sup>.</li>
    <li>Pelanggaran invariansi gauge oleh suku massa m²A<sub>&mu;</sub>A<sup>&mu;</sup>.</li>
    <li>Kondisi tambahan otomatis &part;<sub>&mu;</sub>A<sup>&mu;</sup> = 0 dan tiga polarisasi fisik (2 transversal + 1 longitudinal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m massa boson vektor (mis. W<sup>&plusmn;</sup>, Z<sup>0</sup>); &epsilon;<sup>L</sup>(p) polarisasi longitudinal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil divergensi &part;<sub>&nu;</sub> dari persamaan gerak Proca &part;<sub>&mu;</sub>F<sup>&mu;&nu;</sup> + m²A<sup>&nu;</sup> = 0. Karena &part;<sub>&nu;</sub>&part;<sub>&mu;</sub>F<sup>&mu;&nu;</sup> = 0, diperoleh m²&part;<sub>&nu;</sub>A<sup>&nu;</sup> = 0 sehingga &part;<sub>&mu;</sub>A<sup>&mu;</sup> = 0 untuk m &ne; 0. Rujuk Schwartz (2014, Bab 8.7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan hubungan kelengkapan tiga polarisasi &Sigma;<sub>&lambda;=1..3</sub> &epsilon;<sub>&mu;</sub><sup>&lambda;</sup>(p)&epsilon;<sub>&nu;</sub><sup>&lambda;*</sup>(p) = &minus;g<sub>&mu;&nu;</sub> + p<sub>&mu;</sub>p<sub>&nu;</sub>/m² dalam kerangka diam p = (m, 0). Latihan: periksa apakah limit m &rarr; 0 pada propagator Proca [&minus;i(g<sub>&mu;&nu;</sub> &minus; p<sub>&mu;</sub>p<sub>&nu;</sub>/m²)/(p²&minus;m²)] bersifat mulus atau divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme Higgs pembentuk massa boson gauge.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan kontras tajam antara spin-1 bermassa (3 polarisasi) dan tak bermassa (2 polarisasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap foton tak bermassa hanya kasus khusus Proca dengan membuang m di akhir perhitungan; batas m &rarr; 0 menuntut konservasi arus karena derajat longitudinal memisahkan diri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Medan Interaksi, Deret Dyson, dan Teorema Wick</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teori gangguan bergantung waktu dalam gambaran interaksi dan menurunkan teorema Wick sebagai mesin aljabar utama penghubung time-ordering dengan normal ordering.</p>
  <details>
  <summary><h3>A. Operator Evolusi Waktu U<sub>I</sub>(t, t<sub>0</sub>) dan Deret Dyson</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun solusi deret gangguan bagi evolusi keadaan dalam gambaran interaksi Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial i&part;<sub>t</sub>U<sub>I</sub>(t,t<sub>0</sub>) = H<sub>I</sub>(t)U<sub>I</sub>(t,t<sub>0</sub>) dengan U<sub>I</sub>(t<sub>0</sub>,t<sub>0</sub>) = I.</li>
    <li>Iterasi integral dan pengenalan operator time-ordering T untuk menyatukan batas integral segitiga.</li>
    <li>Ekspresi eksponensial terurut waktu U<sub>I</sub>(t,t<sub>0</sub>) = T exp(&minus;i&int;<sub>t<sub>0</sub></sub><sup>t</sup> dt' H<sub>I</sub>(t')).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H = H<sub>0</sub> + H<sub>int</sub>; H<sub>I</sub>(t) = e<sup>iH<sub>0</sub>t</sup>H<sub>int</sub>e<sup>&minus;iH<sub>0</sub>t</sup>; U<sub>I</sub>(t,t<sub>0</sub>) operator uniter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi sampai orde dua: I &minus; i&int;<sub>t<sub>0</sub></sub><sup>t</sup> dt<sub>1</sub> H<sub>I</sub>(t<sub>1</sub>) + (&minus;i)²&int;<sub>t<sub>0</sub></sub><sup>t</sup> dt<sub>1</sub>&int;<sub>t<sub>0</sub></sub><sup>t<sub>1</sub></sup> dt<sub>2</sub> H<sub>I</sub>(t<sub>1</sub>)H<sub>I</sub>(t<sub>2</sub>). Simetrisasi daerah integrasi dengan faktor 1/2! menghasilkan T[H<sub>I</sub>(t<sub>1</sub>)H<sub>I</sub>(t<sub>2</sub>)]. Rujuk Dyson (1949) dan Peskin & Schroeder (1995, Bab 4.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi sifat grup U<sub>I</sub>(t<sub>3</sub>,t<sub>2</sub>)U<sub>I</sub>(t<sub>2</sub>,t<sub>1</sub>) = U<sub>I</sub>(t<sub>3</sub>,t<sub>1</sub>) dan ke-uniteran U<sub>I</sub><sup>&dagger;</sup>(t,t<sub>0</sub>) = U<sub>I</sub>(t<sub>0</sub>,t). Latihan: tuliskan suku orde tiga dari deret Dyson lengkap dengan faktor 1/3!.</p>
  <h4>Batas Cakupan</h4>
  <p>Deret Dyson umumnya bersifat asimtotik, bukan konvergen penuh; aspek konvergensi non-perturbatif tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan gambaran interaksi dari Bab 6.B langsung ke teori interaksi seperti &lambda;&phi;⁴.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda pengurutan waktu T dan menganggap U<sub>I</sub> = exp(&minus;i&int;H<sub>I</sub>dt); operator H<sub>I</sub>(t<sub>1</sub>) dan H<sub>I</sub>(t<sub>2</sub>) pada waktu berbeda umumnya tidak saling berkomutasi.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Vakum Interaksi |&Omega;&rang; dan Rumus Gell-Mann-Low</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan fungsi korelasi pada vakum sejati interaksi |&Omega;&rang; terhadap nilai harap pada vakum bebas |0&rang;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi asimtotik e<sup>&minus;iH T</sup>|0&rang; &rarr; e<sup>&minus;iE<sub>0</sub>T</sup>&lang;&Omega;|0&rang;|&Omega;&rang; saat T &rarr; &infin;(1 &minus; i&epsilon;).</li>
    <li>Penurunan rumus fungsi korelasi n-titik: &lang;&Omega;|T&phi;(x<sub>1</sub>)&hellip;&phi;(x<sub>n</sub>)|&Omega;&rang; = &lang;0|T[&phi;<sub>I</sub>(x<sub>1</sub>)&hellip;&phi;<sub>I</sub>(x<sub>n</sub>)e<sup>&minus;i&int;H<sub>I</sub></sup>]|0&rang; / &lang;0|Te<sup>&minus;i&int;H<sub>I</sub></sup>|0&rang;.</li>
    <li>Peran penyebut dalam membatalkan gelembung vakum (vacuum bubbles) tak terhubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|&Omega;&rang; keadaan dasar eksak H; |0&rang; keadaan dasar H<sub>0</sub>; T(1&minus;i&epsilon;) limit asimtotik kompleks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan basis lengkap eigenstate H di antara e<sup>&minus;iHT</sup> dan |0&rang;, lalu gunakan limit T &rarr; &infin;(1&minus;i&epsilon;) untuk meredam seluruh keadaan tereksitasi E<sub>n</sub> &gt; E<sub>0</sub>. Asumsikan &lang;&Omega;|0&rang; &ne; 0. Rujuk Peskin & Schroeder (1995, Bab 4.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa faktor fasa &lang;&Omega;|0&rang; dan e<sup>&minus;iE<sub>0</sub>(2T)</sup> tepat terhapus antara pembilang dan penyebut. Latihan: identifikasi secara kualitatif asumsi mana yang gagal bila interaksi bersifat sangat kuat (mis. pengurungan QCD).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengantar konseptual; tidak membahas teori gangguan non-adiabatik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan target utama yang dievaluasi menggunakan teorema Wick pada Subbab 15.C–15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi &lang;0|T exp(&minus;i&int;H<sub>I</sub>dt)|0&rang; sehingga amplitudo korelasi tercemar divergensi volume ruang-waktu dari diagram vakum.</p>
  </details>
  <details>
  <summary><h3>C. Kontraksi Wick dan Pembuktian untuk Dua dan Tiga Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan kontraksi dua operator medan sebagai propagator Feynman dan membuktikan teorema Wick dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi &phi;(x) = &phi;<sup>+</sup>(x) + &phi;<sup>&minus;</sup>(x) (bagian pemusnahan + dan penciptaan &minus;).</li>
    <li>Definisi kontraksi &phi;(x)&#x20DF;&phi;(y) = T&phi;(x)&phi;(y) &minus; :&phi;(x)&phi;(y): = D<sub>F</sub>(x&minus;y).</li>
    <li>Perluasan untuk tiga operator: T(&phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub>) = :&phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub>: + :&phi;<sub>1</sub>&#x20DF;&phi;<sub>2</sub>&phi;<sub>3</sub>: + :&phi;<sub>1</sub>&#x20DF;&phi;<sub>3</sub>&phi;<sub>2</sub>: + :&phi;<sub>2</sub>&#x20DF;&phi;<sub>3</sub>&phi;<sub>1</sub>:.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;<sup>+</sup> bagian frekuensi positif (memuat a<sub>p</sub>); &phi;<sup>&minus;</sup> bagian frekuensi negatif (memuat a<sup>&dagger;</sup><sub>p</sub>); D<sub>F</sub> propagator Feynman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x<sup>0</sup> &gt; y<sup>0</sup>, evaluasi T&phi;(x)&phi;(y) &minus; :&phi;(x)&phi;(y): = [&phi;<sup>+</sup>(x), &phi;<sup>&minus;</sup>(y)] = D(x&minus;y). Lakukan hal sama untuk x<sup>0</sup> &lt; y<sup>0</sup> agar diperoleh D<sub>F</sub>(x&minus;y) berupa bilangan-c. Rujuk Wick (1950) dan Peskin & Schroeder (1995, Bab 4.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan kasus tiga medan dengan mengalikan hasil dua medan dari kanan oleh &phi;(z) (dengan x<sup>0</sup>, y<sup>0</sup> &gt; z<sup>0</sup>) lalu memindahkan &phi;<sup>&minus;</sup>(z) ke kiri. Latihan: hitung jumlah suku total dalam perluasan Wick untuk 4 medan skalar.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada medan skalar real sebelum diperluas ke fermion di Subbab 15.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan normal ordering (Bab 5.D) dan propagator Feynman (Bab 8.D) menjadi satu alat komputasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bagian &phi;<sup>+</sup> memuat operator penciptaan karena tanda plus; menurut konvensi Peskin-Schroeder, tanda plus berarti frekuensi positif e<sup>&minus;ip&middot;x</sup> yang membawa operator pemusnahan a<sub>p</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Wick Umum untuk Produk N-Medan dan Perhitungan Orde Pertama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teorema Wick pada nilai harap vakum produk genap medan skalar dalam teori &lambda;&phi;⁴.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan umum: T(&phi;<sub>1</sub>&hellip;&phi;<sub>n</sub>) = :&phi;<sub>1</sub>&hellip;&phi;<sub>n</sub>: + jumlah semua kemungkinan kontraksi tunggal, ganda, hingga penuh.</li>
    <li>Hilangnya seluruh suku yang masih menyisakan operator tak terkontraksi saat diambil nilai harap vakum &lang;0|&hellip;|0&rang;.</li>
    <li>Contoh korelator dua-titik orde pertama &lambda; dalam &lambda;&phi;⁴: munculnya 12 cara kontraksi yang mereduksi menjadi 1/2 faktor simetri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai harap vakum &lang;0|T(&phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub>&phi;<sub>4</sub>)|0&rang; = D<sub>12</sub>D<sub>34</sub> + D<sub>13</sub>D<sub>24</sub> + D<sub>14</sub>D<sub>23</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema Wick pada (&minus;i&lambda;/4!)&int; d⁴z &lang;0|T[&phi;(x)&phi;(y)&phi;(z)⁴]|0&rang;. Hitung kombinatorika: 4&times;3 = 12 cara menghubungkan x dan y ke z, dikalikan 1 sisa pasangan di z (tadpole), menghasilkan (&minus;i&lambda;/2)&int; d⁴z D<sub>F</sub>(x&minus;z)D<sub>F</sub>(z&minus;y)D<sub>F</sub>(0). Rujuk Schwartz (2014, Bab 7.A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung berapa banyak suku kontraksi penuh yang muncul pada &lang;0|T(&phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub>&phi;<sub>4</sub>&phi;<sub>5</sub>&phi;<sub>6</sub>)|0&rang; (rumus ganda faktorial (2n&minus;1)!! = 5&times;3&times;1 = 15). Latihan: tunjukkan mengapa korelator ganjil selalu nol dalam teori &lambda;&phi;⁴ bebas-sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas renormalisasi divergensi loop tadpole D<sub>F</sub>(0); fokus pada kombinatorika Wick.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan struktur dasar yang diringkas oleh diagram Feynman di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kontraksi otomatis hanya pada satu pengurutan indeks; setiap pasangan berbeda memberikan suku terpisah dan menentukan faktor simetri diagram.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Wick untuk Medan Fermionik dan Aturan Tanda Minus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan definisi normal ordering dan kontraksi Wick bagi medan Dirac yang memenuhi antikomutasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda minus setiap kali dua operator fermionik bertukar posisi di dalam :&hellip;:.</li>
    <li>Kontraksi bukan-nol hanya terjadi antara &psi;(x) dan &psi;&#772;(y) menghasilkan propagator S<sub>F</sub>(x&minus;y).</li>
    <li>Kontraksi &psi;(x)&psi;(y) dan &psi;&#772;(x)&psi;&#772;(y) selalu nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x23B4;&psi;(x)&psi;&#772;(y) = S<sub>F</sub>(x&minus;y); &#x23B4;&psi;&#772;(y)&psi;(x) = &minus;S<sub>F</sub><sup>T</sup>(x&minus;y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai harap vakum &lang;0|T[&psi;<sub>a</sub>(x<sub>1</sub>)&psi;&#772;<sub>b</sub>(y<sub>1</sub>)&psi;<sub>c</sub>(x<sub>2</sub>)&psi;&#772;<sub>d</sub>(y<sub>2</sub>)]|0&rang; = S<sub>F,ab</sub>(x<sub>1</sub>&minus;y<sub>1</sub>)S<sub>F,cd</sub>(x<sub>2</sub>&minus;y<sub>2</sub>) &minus; S<sub>F,ad</sub>(x<sub>1</sub>&minus;y<sub>2</sub>)S<sub>F,cb</sub>(x<sub>2</sub>&minus;y<sub>1</sub>). Perhatikan tanda minus relatif pada pertukaran dua kaki fermion. Rujuk Peskin & Schroeder (1995, Bab 4.7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung tanda relatif yang timbul ketika membentuk satu loop fermion tertutup &psi;&#772;(z)&psi;(z)&psi;&#772;(w)&psi;(w) &rarr; &minus;Tr[S<sub>F</sub>(z&minus;w)S<sub>F</sub>(w&minus;z)]. Latihan: jelaskan mengapa aturan "&minus;1 per loop fermion" muncul langsung dari teorema Wick.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan perhitungan jejak gamma (trace) atau diagram QED penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan propagator fermion Bab 12.E dengan mesin gangguan Wick.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembalikan tanda ketika mengontraksikan dua operator fermion yang tidak bersebelahan; hal itu membalik tanda interferensi antar-diagram.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Efisiensi: Teorema Wick versus Aturan Diagramatik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana setiap suku kontraksi Wick dapat diterjemahkan secara satu-ke-satu ke gambar grafik terhubung dan tak terhubung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan visual: titik eksternal, simpul interaksi (vertex), garis internal (propagator), dan simpul vakum.</li>
    <li>Alasan historis mengapa diagram Feynman menggantikan penulisan aljabar Wick manual pada orde tinggi.</li>
    <li>Aturan faktor simetri sebagai jumlah cara memetakan kaki simpul yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vertex interaksi &minus;i&lambda; (untuk &lambda;&phi;⁴); garis propagator D<sub>F</sub>(x&minus;y); faktor simetri S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan secara paralel seluruh suku korelator &lang;0|T(&phi;(x<sub>1</sub>)&phi;(x<sub>2</sub>)&phi;(x<sub>3</sub>)&phi;(x<sub>4</sub>))|0&rang; orde satu &lambda; dalam teori &lambda;&phi;⁴ dari ekspresi Wick ke gambar 1 simpul terhubung (salib) dan gambar tak terhubung. Rujuk Schwartz (2014, Bab 7.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan faktor simetri untuk diagram dua-simpul (sunset) pada korelator dua-titik &lambda;&phi;⁴. Latihan: tuliskan daftar periksa 4 langkah dari H<sub>int</sub> ke diagram ruang posisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada ruang posisi dan aturan pohon/simpul sederhana; perhitungan integral loop momentum berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke aplikasi penuh interaksi pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap diagram berbeda selalu memiliki bobot 1; faktor simetri tetap muncul pada teori skalar akibat garis internal identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Awal Teori Interaksi: Sumber Eksternal dan Matriks-S</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan seluruh formalisme second quantization pada dua sistem interaksi mendasar: medan skalar dengan sumber klasik J(x) serta hubungan fungsi korelasi dengan matriks hamburan S.</p>
  <details>
  <summary><h3>A. Medan Skalar Bebas dengan Sumber Klasik Eksternal J(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan secara eksak kuantisasi medan skalar real yang digerakkan sumber ruang-waktu J(x) terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian &#x2112; = &frac12;(&part;<sub>&mu;</sub>&phi;)² &minus; &frac12;m²&phi;² + J(x)&phi;(x).</li>
    <li>Persamaan gerak tidak homogen (&part;<sub>&mu;</sub>&part;<sup>&mu;</sup> + m²)&phi;(x) = J(x).</li>
    <li>Solusi umum &phi;(x) = &phi;<sub>in</sub>(x) + i&int; d⁴y D<sub>R</sub>(x&minus;y)J(y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J(x) sumber klasik lokal yang lenyap saat |t| &rarr; &infin;; &phi;<sub>in</sub>(x) medan bebas asimtotik masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan transformasi Fourier D<sub>R</sub>(x&minus;y) dan periksa pergeseran operator pemusnahan a<sub>out</sub>(p) = a<sub>in</sub>(p) + iJ&#771;(p)/&radic;(2&omega;<sub>p</sub>) dengan J&#771;(p) = &int; d⁴x e<sup>ip&middot;x</sup>J(x). Rujuk Peskin & Schroeder (1995, Bab 2 Problem 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rata-rata jumlah partikel yang tercipta dari vakum oleh sumber klasik J(x): &lang;0<sub>in</sub>|N<sub>out</sub>|0<sub>in</sub>&rang; = &int; [d³p/(2&pi;)³] |J&#771;(p)|²/(2&omega;<sub>p</sub>). Latihan: verifikasi bahwa bila J(x) konstan dalam waktu (&omega;<sub>p</sub> &gt; 0), maka J&#771;(&omega;<sub>p</sub>, p) = 0 sehingga tidak ada partikel nyata tercipta.</p>
  <h4>Batas Cakupan</h4>
  <p>Sumber J(x) diasumsikan tetap (c-number), bukan operator dinamis yang bereaksi balik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan propagator retarded (Bab 8.C) dengan penciptaan partikel nyata dan persiapan fungsional pembangkit Z[J].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sumber statis seperti muatan diam menciptakan radiasi nyata; hanya komponen Fourier pada kulit massa p² = m² yang memproduksi partikel asimtotik.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Poisson dalam Penciptaan Partikel oleh Sumber Klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa probabilitas terciptanya n boson dari vakum oleh sumber klasik mengikuti distribusi Poisson.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk keadaan akhir |0<sub>in</sub>&rang; dalam basis keluar sebagai keadaan koheren.</li>
    <li>Probabilitas vakum-ke-vakum P(0) = |&lang;0<sub>out</sub>|0<sub>in</sub>&rang;|² = exp(&minus;&lang;N&rang;).</li>
    <li>Probabilitas menghasilkan tepat n partikel: P(n) = (&lang;N&rang;<sup>n</sup>/n!) exp(&minus;&lang;N&rang;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P(n) probabilitas emisi n boson; &lang;N&rang; = &int; [d³p/(2&pi;)³] |J&#771;(p)|²/(2&omega;<sub>p</sub>) rata-rata jumlah partikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan normalisasi keadaan koheren Glauber (Bab 6.D) untuk mengevaluasi &lang;0<sub>in</sub>|S|0<sub>in</sub>&rang; = exp(&minus;&frac12;&lang;N&rang; + i&Theta;). Buktikan &Sigma;<sub>n=0</sub><sup>&infin;</sup> P(n) = 1. Rujuk Peskin & Schroeder (1995, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumber pulsa yang memiliki &lang;N&rang; = 2,5, hitung peluang tidak ada partikel tercipta P(0) dan peluang tepat tiga partikel P(3). Latihan: tunjukkan makna fisis ketidakterhinggaan &lang;N&rang; saat massa m &rarr; 0 (bencana inframerah).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatalan divergensi inframerah Bloch-Nordsieck pada QED.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan hubungan nyata antara keadaan koheren, propagator Feynman, dan unitaritas matriks-S.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa |&lang;0<sub>out</sub>|0<sub>in</sub>&rang;|² &lt; 1 bukan karena pelanggaran unitaritas, melainkan karena probabilitas berpindah ke sektor n &ge; 1.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Matriks Hamburan S dan Amplitudo Invarian &#x2133;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan matriks uniter S yang memetakan keadaan bebas asimtotik masuk ke keadaan bebas asimtotik keluar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan |p<sub>1</sub>, p<sub>2</sub>; in&rang; dan &lang;k<sub>1</sub>, k<sub>2</sub>; out| melalui S = U<sub>I</sub>(&infin;, &minus;&infin;).</li>
    <li>Dekomposisi S = I + iT dan pemisahan delta kekekalan empat-momentum: &lang;f|iT|i&rang; = (2&pi;)⁴&delta;<sup>(4)</sup>(&Sigma;p<sub>i</sub> &minus; &Sigma;p<sub>f</sub>) i&#x2133;(i &rarr; f).</li>
    <li>Teorema optik (konsekuensi unitaritas S<sup>&dagger;</sup>S = I): 2 Im &#x2133;(i &rarr; i) = &Sigma;<sub>f</sub> |&#x2133;(i &rarr; f)|².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S matriks hamburan; T matriks transisi; &#x2133; amplitudo hamburan Lorentz-invarian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan persamaan unitaritas &minus;i(T &minus; T<sup>&dagger;</sup>) = T<sup>&dagger;</sup>T dari (I &minus; iT<sup>&dagger;</sup>)(I + iT) = I. Evaluasi elemen diagonal &lang;i|&hellip;|i&rang; dengan menyisipkan resolusi identitas ruang Fock. Rujuk Peskin & Schroeder (1995, Bab 4.5 &amp; 7.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan dimensi massa [&#x2133;] untuk proses hamburan 2 &rarr; 2 dalam ruang-waktu 4 dimensi dari normalisasi Lorentz |p&rang;. Latihan: verifikasi dimensi massa yang sama untuk proses peluruhan 1 &rarr; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menurunkan hubungan tampang lintang d&sigma; atau laju peluruhan d&Gamma; lengkap; fokus pada struktur matriks-S.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret Dyson (Bab 15.A) ke besaran eksperimental.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor (2&pi;)⁴&delta;<sup>(4)</sup> ketika menulis hubungan S = I + iT; hal ini mengacaukan analisis dimensi antara operator T dan amplitudo skalar &#x2133;.</p>
  </details>
  <details>
  <summary><h3>D. Rumus Reduksi LSZ (Lehmann-Symanzik-Zimmermann) secara Konseptual</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaparkan bagaimana elemen matriks-S diperoleh langsung dari kutub momentum pada fungsi korelasi waktu-terurut eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara keadaan asimtotik in/out dan operator medan interaksi ter-normalisasi ulang Z<sup>&minus;1/2</sup>&phi;.</li>
    <li>Ekstraksi kutub massa 1/(p<sub>k</sub>² &minus; m² + i&epsilon;) pada setiap kaki eksternal transformasi Fourier fungsi korelasi n-titik.</li>
    <li>Alasan mengapa diagram yang tidak terhubung pada kaki eksternal (amputasi) tidak berkontribusi pada amplitudo hamburan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z kekuatan medan dari representasi Källén-Lehmann (Bab 8.F); p<sub>k</sub>² = m² kondisi on-shell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan rumus LSZ untuk hamburan 2 &rarr; 2 medan skalar: kalikan fungsi korelasi momentum dengan &Pi;<sub>k=1..4</sub> [&minus;i(p<sub>k</sub>² &minus; m²)/&radic;Z] lalu ambil limit p<sub>k</sub>² &rarr; m². Rujuk Lehmann, Symanzik, & Zimmermann (1955) dan Schwartz (2014, Bab 6.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan secara skematis mengapa pada teori bebas (hanya propagator tanpa vertex), pengalian faktor (p² &minus; m²) membunuh seluruh suku korelasi kecuali bagian identitas I pada matriks-S. Latihan: kaitkan faktor &radic;Z dengan definisi probabilitas satu-partikel dari Bab 8.F.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi paket gelombang ketat untuk LSZ diserahkan pada buku teks lanjutan (mis. Peskin & Schroeder Bab 7.2).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan representasi spektral (Bab 8.F) dan rumus Gell-Mann-Low (Bab 15.B) ke dalam resep perhitungan hamburan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa fungsi korelasi waktu-terurut dapat langsung dievaluasi on-shell tanpa memotong (amputasi) propagator eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Tingkat Pohon: Hamburan &phi;&phi; &rarr; &phi;&phi; dalam Teori &lambda;&phi;⁴</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan resep Wick dan LSZ pada teori interaksi paling sederhana untuk memperoleh amplitudo i&#x2133; = &minus;i&lambda;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku orde pertama deret Dyson: (&minus;i&lambda;/4!)&int; d⁴z &lang;p<sub>3</sub>p<sub>4</sub>|T[:&phi;(z)⁴:]|p<sub>1</sub>p<sub>2</sub>&rang;.</li>
    <li>Kombinatorika 4! = 24 cara menghubungkan empat kaki eksternal ke satu simpul z yang membatalkan penyebut 1/4!.</li>
    <li>Integrasi ruang-waktu &int; d⁴z e<sup>i(p<sub>3</sub>+p<sub>4</sub>&minus;p<sub>1</sub>&minus;p<sub>2</sub>)&middot;z</sup> = (2&pi;)⁴&delta;<sup>(4)</sup>(&Sigma;p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>int</sub> = (&lambda;/4!)&int; d³x :&phi;⁴:; &#x2133; = &minus;&lambda; amplitudo hamburan pohon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kontraksi eksternal &phi;(z)|p&rang; = e<sup>&minus;ip&middot;z</sup>|0&rang; dan &lang;p|&phi;(z) = &lang;0|e<sup>ip&middot;z</sup> untuk keempat operator medan. Rujuk Peskin & Schroeder (1995, Bab 4.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung amplitudo tingkat pohon jika interaksi diubah menjadi &minus;(g/3!)&phi;³ pada orde kedua g² (saluran s, t, dan u dengan propagator i/(q² &minus; m²)). Latihan: periksa apakah &#x2133; = &minus;&lambda; bersifat invarian terhadap pertukaran variabel Mandelstam s, t, u.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada orde terendah (tree-level); tidak menghitung loop orde &lambda;².</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kulminasi komputasi konkret seluruh teori medan skalar yang dibangun sejak Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan faktor 1/4! di jawaban akhir; penyebut tersebut sengaja ditaruh dalam Lagrangian agar tepat dibatalkan oleh 4! permutasi kaki di satu simpul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jembatan ke Formalisme Integral Lintasan (Path Integral)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan kuantisasi fungsional Feynman sebagai perspektif komplementer yang setara terhadap kuantisasi kanonik operator ruang Fock.</p>
  <details>
  <summary><h3>A. Amplitudo Transisi Mekanika Kuantum sebagai Jumlah Atas Lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulas penurunan integral lintasan Feynman satu partikel melalui pemotongan interval waktu N langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyisipan N&minus;1 basis posisi dan momentum pada &lang;q<sub>f</sub>|e<sup>&minus;iHT</sup>|q<sub>i</sub>&rang;.</li>
    <li>Bentuk integral fungsional &int; &Dscr;q(t) exp(iS[q]/&hbar;).</li>
    <li>Batas klasik &hbar; &rarr; 0 dari metode fase stasioner yang memulihkan &delta;S = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Dscr;q ukuran integrasi lintasan; S[q] = &int; dt L(q, q&#775;) aksi klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan faktor Gaussian dari integral momentum &int; dp exp(i&Delta;t[p(q<sub>k+1</sub>&minus;q<sub>k</sub>)/&Delta;t &minus; p²/2m]) yang menghasilkan &Delta;t &middot; &frac12;m[(q<sub>k+1</sub>&minus;q<sub>k</sub>)/&Delta;t]². Rujuk Peskin & Schroeder (1995, Bab 9.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi perbedaan fasa antara lintasan klasik dan lintasan menyimpang dengan &delta;S = 100&hbar; versus &delta;S = 0,1&hbar;. Latihan: jelaskan mengapa jalur jauh dari fase stasioner saling membatalkan secara destruktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi eksplisit determinan fungsional osilator harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka sudut pandang kedua yang lebih praktis untuk teori gauge dan medan berinteraksi kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral lintasan meniadakan prinsip superposisi atau ketidakpastian; ia justru merupakan penjumlahan seluruh amplitudo jalur yang mungkin secara koheren.</p>
  </details>
  <details>
  <summary><h3>B. Integral Fungsional Medan Skalar dan Fungsi Pembangkit Z[J]</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas integral lintasan dari variabel q(t) ke konfigurasi medan &phi;(x,t) serta mendefinisikan fungsional pembangkit Z[J].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Z[J] = &int; &Dscr;&phi; exp(i&int; d⁴x [&#x2112;(&phi;) + J(x)&phi;(x)]).</li>
    <li>Ekstraksi fungsi korelasi n-titik melalui turunan fungsional (&minus;i&delta;/&delta;J(x<sub>1</sub>))&hellip;(&minus;i&delta;/&delta;J(x<sub>n</sub>)) Z[J]/Z[0]|<sub>J=0</sub>.</li>
    <li>Pemulihan propagator Feynman D<sub>F</sub>(x&minus;y) dari Z<sub>0</sub>[J] = Z<sub>0</sub>[0] exp(&minus;&frac12;&int; J D<sub>F</sub> J).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[J] fungsional pembangkit fungsi Green; &delta;/&delta;J(x) turunan fungsional terhadap sumber klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan kuadrat sempurna (completing the square) pada eksponen aksi bebas + sumber menggunakan fungsi Green (&part;²+m²)D<sub>F</sub> = &minus;i&delta;<sup>(4)</sup> untuk menurunkan Z<sub>0</sub>[J]. Rujuk Schwartz (2014, Bab 14.2–14.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil dua turunan fungsional berturut-turut terhadap J(x) dan J(y) pada Z<sub>0</sub>[J]/Z<sub>0</sub>[0] lalu tetapkan J = 0 untuk mendapatkan kembali D<sub>F</sub>(x&minus;y). Latihan: ambil empat turunan fungsional dan verifikasi kembali tiga suku kontraksi Wick D<sub>12</sub>D<sub>34</sub> + D<sub>13</sub>D<sub>24</sub> + D<sub>14</sub>D<sub>23</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada medan skalar bosonik bebas dan pengantar &lambda;&phi;⁴.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi bahwa metode fungsional menghasilkan fungsi korelasi terurut waktu identik dengan teorema Wick Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &phi;(x) di dalam integral lintasan masih berupa operator non-komutatif; dalam integral lintasan, &phi;(x) adalah fungsi bilangan-c biasa dan pengurutan waktu muncul otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Variabel Grassmann untuk Integral Lintasan Fermion (Sketsa)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan bilangan antikomutasi Grassmann yang diperlukan agar integral fungsional mereproduksi statistik Fermi-Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma bilangan Grassmann: &theta;<sub>i</sub>&theta;<sub>j</sub> = &minus;&theta;<sub>j</sub>&theta;<sub>i</sub> dan &theta;<sub>i</sub>² = 0.</li>
    <li>Aturan integrasi Berezin: &int; d&theta; = 0 dan &int; d&theta; &theta; = 1.</li>
    <li>Hasil Gaussian fermionik menghasilkan determinan det(M), kebalikan dari boson (det M)<sup>&minus;1/2</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&theta;, &theta;* variabel Grassmann antikomutasi; integrasi Berezin; det(i&not;&part; &minus; m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &int; d&theta;* d&theta; exp(&minus;&theta;* a &theta;) = &int; d&theta;* d&theta; (1 &minus; &theta;* a &theta;) = a. Bandingkan dengan integral Gaussian kompleks bosonik &int; dz* dz exp(&minus;z* a z) = &pi;/a. Rujuk Peskin & Schroeder (1995, Bab 9.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa aturan integrasi Berezin bersifat invarian terhadap translasi &theta; &rarr; &theta; + &eta;. Latihan: verifikasi identitas &int; d&theta;*<sub>1</sub>d&theta;<sub>1</sub>d&theta;*<sub>2</sub>d&theta;<sub>2</sub> exp(&minus;&theta;<sup>&dagger;</sup>M&theta;) = det M untuk matriks 2&times;2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan aljabar inti Grassmann dua variabel; tidak menurunkan aturan Feynman fermion fungsional penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat antikomutator kanonik (Bab 12) dengan bahasa integral lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Gaussian biasa 1/&radic;(det M) ketika mengintegralkan medan Dirac; variabel Grassmann menempatkan determinan di pembilang.</p>
  </details>
  <details>
  <summary><h3>D. Rotasi Wick dan Kaitan QFT dengan Mekanika Statistik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana substitusi waktu imajiner t = &minus;i&tau; mengubah aksi Minkowski menjadi energi bebas sistem statistik Euclidean.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t = &minus;i&tau; dan p<sup>0</sup> = ip<sub>E</sub><sup>0</sup> sehingga d⁴x = &minus;id⁴x<sub>E</sub>.</li>
    <li>Transformasi faktor osilasi exp(iS) menjadi faktor bobot Boltzmann exp(&minus;S<sub>E</sub>).</li>
    <li>Konvergensi integral lintasan Euclidean dan analogi suhu T = 1/(&beta;&hbar;k<sub>B</sub>) pada waktu periodik &tau; &isin; [0, &beta;].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&tau; waktu imajiner Euclidean; S<sub>E</sub> aksi Euclidean definit positif; &beta; = 1/(k<sub>B</sub>T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &part;<sub>t</sub> = i&part;<sub>&tau;</sub> ke dalam S = &int; d⁴x [&frac12;(&part;<sub>t</sub>&phi;)² &minus; &frac12;(&nabla;&phi;)² &minus; &frac12;m²&phi;²] untuk memperoleh iS = &minus;S<sub>E</sub> = &minus;&int; d⁴x<sub>E</sub> [&frac12;(&part;<sub>&tau;</sub>&phi;)² + &frac12;(&nabla;&phi;)² + &frac12;m²&phi;²]. Rujuk Peskin & Schroeder (1995, Bab 9.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa resep i&epsilon; Feynman pada p² &minus; m² + i&epsilon; menjamin rotasi kontur p<sup>0</sup> berlawanan arah jarum jam tanpa memotong kutub propagator. Latihan: tuliskan syarat batas periodik untuk boson (&phi;(&tau;+&beta;) = +&phi;(&tau;)) dan antiperiodik untuk fermion (&psi;(&tau;+&beta;) = &minus;&psi;(&tau;)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi kisi (lattice QFT) atau eksponen kritis grup renormalisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh resep +i&epsilon; buku (Bab 8.D dan 15.B) dengan landasan analitik yang jelas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan rotasi Wick searah jarum jam sehingga memotong kutub propagator Feynman di kuadran kedua dan keempat.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Strategis: Kuantisasi Kanonik versus Integral Lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan kapan fisikawan memilih bahasa operator second quantization dan kapan memilih bahasa fungsional integral lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan kanonik: kejelasan interpretasi partikel, unitaritas ruang Hilbert, dan sifat kausalitas operator.</li>
    <li>Keunggulan integral lintasan: kovariansi Lorentz eksplisit, penanganan teori gauge non-Abelian (Faddeev-Popov), dan koneksi ke fisika statistik.</li>
    <li>Kesetaraan hasil fisis pada seluruh amplitudo gangguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kanonik: [&phi;, &pi;] = i&delta;, |p&rang;, H, Wick; Fungsional: Z[J], &Dscr;&phi;, S<sub>E</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan kedua pendekatan dalam 5 kriteria: manifestasi kovariansi Lorentz, transparansi unitaritas, kemudahan menurunkan aturan Feynman interaksi, penanganan simetri gauge, dan sifat visualisasi klasik. Rujuk Schwartz (2014, Bab 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi pendekatan mana yang lebih mudah dipakai untuk: (a) membuktikan teorema spin-statistik, (b) mengkuantisasi medan gluon non-Abelian, dan (c) menjelaskan efek Casimir. Latihan: jelaskan mengapa kedua metode tetap perlu dikuasai bersama oleh mahasiswa QFT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada materi teknis baru; berfungsi sebagai kompas metodologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan dua pilar kuantisasi sebelum sintesis akhir pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kuantisasi kanonik telah usang sejak ditemukannya integral lintasan; dalam pembuktian unitaritas, kausalitas, dan keadaan terikat, operator ruang Fock tetap tak tergantikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Batas Validitas, dan Transisi ke QFT Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pencapaian konseptual dari mekanika kuantum partikel tunggal hingga second quantization, menguji batas validitasnya, serta memetakan peta belajar menuju QED, renormalisasi, dan Model Standar.</p>
  <details>
  <summary><h3>A. Rekapitulasi Transformasi Paradigma: Dari Fungsi Gelombang ke Operator Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau ulang penyelesaian seluruh paradoks Bab 1 melalui kerangka ruang Fock dan operator medan lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan satu-satu: probabilitas negatif Klein-Gordon &rarr; operator muatan Q = N<sub>b</sub> &minus; N<sub>a</sub>.</li>
    <li>Pemetaan kedua: energi negatif Dirac &rarr; antikomutasi kanonik menghasilkan H positif definit.</li>
    <li>Pemetaan ketiga: pelanggaran kausalitas partikel tunggal &rarr; pembatalan [&phi;(x), &phi;(y)] = 0 di luar kerucut cahaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>QFT bebas, mikrokausalitas, ruang Fock, normal ordering, propagator D<sub>F</sub>, S<sub>F</sub>, D<sub>&mu;&nu;</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel resolusi tiga kolom yang membandingkan gejala kegagalan QM partikel tunggal (Bab 1), mekanisme perbaikan QFT (Bab 5–13), dan verifikasi matematis kunci. Rujuk Weinberg (1995, Bab 1 &amp; 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lakukan uji refleksi konseptual: jelaskan dalam 150 kata mengapa ungkapan "second quantization" sebenarnya kurang tepat secara historis karena alam semesta tidak dikuantisasi dua kali, melainkan medan klasiklah yang dikuantisasi pertama kali. Latihan: periksa kembali seluruh 3 paradoks Bab 1 tanpa membuka catatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan teorema atau penurunan baru; murni sintesis konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat benang merah dari Bab 1 hingga Bab 17 menjadi satu struktur pemahaman utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Masih menggunakan istilah "fungsi gelombang elektron &psi;(x)" secara tidak hati-hati untuk menafsirkan operator medan Dirac dalam konteks relativistik.</p>
  </details>
  <details>
  <summary><h3>B. Batas Validitas Teori Medan Kuantum Bebas dan Orde Pohon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyadari kapan aproksimasi medan bebas dan teori gangguan tingkat pohon berhenti akurat dalam dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya divergensi ultraviolet pada loop pertama (koreksi massa, muatan, dan tadpole).</li>
    <li>Munculnya divergensi inframerah akibat partikel tak bermassa seperti foton.</li>
    <li>Batas energi tinggi/kopling kuat ketika deret gangguan berhenti bersifat informatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala cutoff UV &Lambda;; konstanta kopling struktur halus &alpha; &approx; 1/137; skala QCD &Lambda;<sub>QCD</sub> &approx; 200 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kekuatan koreksi orde satu loop ~&alpha;/&pi; &approx; 2,3 &times; 10<sup>&minus;3</sup> pada QED terhadap orde pohon 1 untuk memahami mengapa QED bebas/pohon sudah mendekati akurasi persen. Bandingkan dengan kopling kuat &alpha;<sub>s</sub> ~ 1 pada skala hadronik. Rujuk Peskin & Schroeder (1995, Bab 6 &amp; 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Taksir seberapa besar koreksi relatif orde dua loop (&alpha;/&pi;)² pada momen magnetik elektron anomali (g&minus;2)/2. Latihan: sebutkan dua gejala eksperimental nyata yang tidak dapat dijelaskan oleh QFT bebas atau orde pohon (mis. pergeseran Lamb dan momen anomali elektron).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan perhitungan integral loop maupun regularisasi dimensional.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan motivasi fisis mengapa renormalisasi diperlukan pada jilid QFT lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa divergensi UV berarti QFT salah total; divergensi menandakan teori bersifat efektif hingga batas skala energi tertentu dan parameter telanjang perlu direnormalisasi ulang.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Audit Konsep dan Kesiapan Komputasi Pembaca</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan instrumen uji mandiri kuantitatif dan konseptual untuk memastikan penguasaan tuntas materi Buku 32.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan menurunkan ekspansi mode dan relasi komutasi/antikomutasi untuk spin-0 dan spin-1/2.</li>
    <li>Kemampuan menghitung energi bebas, momentum total, muatan Q, dan menerapkan normal ordering tanpa salah tanda.</li>
    <li>Kemampuan menggunakan teorema Wick dan menyusun amplitudo tingkat pohon sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan kompetensi 5 domain inti QFT dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rubrik lima butir evaluasi: (1) analisis dimensi massa medan, (2) konversi satuan SI ke natural &hbar;=c=1, (3) bukti mikrokausalitas, (4) derivasi tanda antikomutator Dirac, dan (5) perhitungan faktor simetri Wick. Rujuk Schwartz (2014, Bab 1–12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan komprehensif mini: diberikan &#x2112; = &frac12;(&part;&phi;)² &minus; &frac12;m²&phi;² + &psi;&#772;(i&not;&part; &minus; M)&psi; &minus; y&phi;&psi;&#772;&psi;, tentukan (a) dimensi [y], (b) seluruh persamaan gerak Euler-Lagrange, dan (c) struktur suku kontraksi Wick orde y² untuk hamburan &phi;&psi; &rarr; &phi;&psi;. Latihan: verifikasi apakah arus vektor fermion tetap terkonservasi ketika y &ne; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berupa instrumen evaluasi akhir; tidak menggantikan bank soal penuh buku teks.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan pembaca siap melangkah ke buku-buku lanjutan di rumpun Teori Kuantum Medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke perhitungan diagram Feynman QED sebelum mantap dengan tanda minus fermionik dan konvensi normalisasi faktor 2E<sub>p</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Peta Jalan Menuju QED, Diagram Feynman, dan Renormalisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana materi Buku 32 diperluas langsung pada buku berikutnya di rumpun Teori Kuantum Medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Aturan Feynman momentum dan perhitungan tampang lintang QED (Compton, Möller, Bhabha).</li>
    <li>Langkah 2: Koreksi radiatif satu-loop, regularisasi dimensional, dan persamaan Callan-Symanzik.</li>
    <li>Langkah 3: Teori gauge non-Abelian (Yang-Mills), QCD, dan pemecahan simetri spontan (Mekanisme Higgs).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>QED (U(1)), QCD (SU(3)), Elektrolemah (SU(2)&times;U(1)), Grup Renormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan diagram ketergantungan topik dari Buku 32 (Second Quantization &amp; Free Fields) &rarr; Aturan Feynman &amp; QED &rarr; Renormalisasi &amp; RG &rarr; Model Standar. Rujuk Peskin & Schroeder (1995, Bagian I–III).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cocokkan tiga bab lanjutan pada buku teks Peskin &amp; Schroeder (1995) atau Schwartz (2014) yang langsung melanjutkan Bab 15 dan 16 buku ini. Latihan: tuliskan satu suku interaksi QED (&minus;e&psi;&#772;&gamma;<sup>&mu;</sup>&psi;A<sub>&mu;</sub>) dan periksa dimensi massa konstanta e.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta jalan saja; tidak merangkum isi teknis buku-buku QFT berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tumpang tindih cakupan dengan buku-buku tetangga di rumpun Teori Kuantum Medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penguasaan aljabar operator bebas sudah cukup untuk memahami penormalan muatan lari (running coupling) tanpa mempelajari grup renormalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Glosarium Ringkas Simbol dan Bibliografi Terkurasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghimpun tabel simbol baku yang dipakai konsisten sepanjang Buku 32 dan daftar bacaan primer terkurasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi metrik (+,&minus;,&minus;,&minus;), satuan &hbar; = c = 1, dan konvensi faktor (2&pi;)³.</li>
    <li>Daftar rujukan buku teks utama dan makalah historis primer (Dirac 1928, Pauli-Weisskopf 1934, Wick 1950, Casimir 1948, Unruh 1976).</li>
    <li>Penandaan batas antara materi kanonik dan bacaan pengayaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g<sub>&mu;&nu;</sub>, &part;<sub>&mu;</sub>, &phi;, &psi;, &psi;&#772;, :&hellip;:, T, D<sub>F</sub>, S<sub>F</sub>, D<sub>&mu;&nu;</sub>, Z[J], &#x2133;, S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan daftar referensi terstruktur dengan informasi lengkap: Peskin &amp; Schroeder (1995, ISBN 978-0-201-50397-5), Schwartz (2014, ISBN 978-1-107-03473-0), dan Weinberg (1995, Vol. I, ISBN 978-0-521-55001-7), serta makalah primer terkait yang dirujuk di bab masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji konsistensi konvensi: periksa apakah tanda propagator Feynman skalar i/(p²&minus;m²+i&epsilon;) berubah jika konvensi metrik diganti menjadi (&minus;,+,+,+). Latihan: konversikan persamaan Klein-Gordon dan suku massa Dirac ke metrik (&minus;,+,+,+) agar pembaca terbiasa membaca literatur berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium terbatas pada simbol yang digunakan di Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 32 secara rapi dan terdokumentasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan persamaan dari dua buku teks dengan konvensi metrik berlawanan tanpa mengubah tanda suku massa m² dan tanda turunan &part;<sub>&mu;</sub>&part;<sup>&mu;</sup>.</p>
  </details>
</details>

