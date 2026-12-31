<h1>Kuantisasi Medan Skalar Klein-Gordon</h1>

<h2>Identitas &amp; Batas Cakupan Buku 33</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Teori Kuantum Medan</p>
<p><strong>Konvensi Satuan &amp; Metrik:</strong> Kecuali dikonversi eksplisit ke satuan SI pada latihan numerik, seluruh formulasi memakai satuan natural &hbar; = c = 1 dan tanda metrik Minkowski g<sub>&mu;&nu;</sub> = diag(+1, &minus;1, &minus;1, &minus;1). Operator posisi-momentum empat-vektor memenuhi p&middot;x = p<sup>0</sup>x<sup>0</sup> &minus; p&middot;x.</p>
<p><strong>Batas Cakupan:</strong> Monograf mendalam khusus kuantisasi medan skalar Klein-Gordon &phi;(x): bentuk klasik dan kovarian, ekspansi mode diskrit maupun kontinu, operator penciptaan dan pemusnahan, representasi fungsional Schrödinger, fungsi korelasi Pauli-Jordan/Wightman/Hadamard/Green, simetri diskrit dan internal O(N), tensor energi-momentum Belinfante, efek batas energi titik-nol, suhu hingga (Matsubara), keadaan koheren dan terperas (squeezed), latar belakang massa waktu-bergantung, pemecahan simetri Z<sub>2</sub> klasik, serta pengantar swa-interaksi &phi;<sup>3</sup> dan &phi;<sup>4</sup>. <strong>Tidak</strong> membahas medan spinor (dibahas di Buku 34 pada rumpun yang sama) maupun teori gauge non-Abelian.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Peskin, M. E., &amp; Schroeder, D. V. (1995). <em>An Introduction to Quantum Field Theory</em>. Perseus Books / Westview Press. ISBN 978-0-201-50397-5. DOI: 10.1201/9780429503559.</li>
  <li>Schwartz, M. D. (2014). <em>Quantum Field Theory and the Standard Model</em>. Cambridge University Press. ISBN 978-1-107-03473-0. DOI: 10.1017/9781139540940.</li>
  <li>Weinberg, S. (1995). <em>The Quantum Theory of Fields, Volume I: Foundations</em>. Cambridge University Press. ISBN 978-0-521-55001-7.</li>
</ul>

<h2>Daftar Bab Buku 33</h2>
<details>
<summary><h2>Bab 1: Geometri Minkowski dan Persamaan Klein-Gordon Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan kerangka ruang-waktu datar empat dimensi dan sifat aljabar solusi gelombang klasik persamaan Klein-Gordon.</p>
  <details>
  <summary><h3>A. Notasi Indeks Kovarian, Kontravarian, dan Operator d'Alembert</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantapkan manipulasi indeks Lorentz agar setiap persamaan medan skalar invarian secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor posisi x<sup>&mu;</sup> = (t, x) dan turunan empat-vektor &part;<sub>&mu;</sub> = (&part;<sub>t</sub>, &nabla;).</li>
    <li>Penurunan operator d'Alembert □ = g<sup>&mu;&nu;</sup>&part;<sub>&mu;</sub>&part;<sub>&nu;</sub> = &part;<sub>t</sub>² &minus; &nabla;².</li>
    <li>Invariansi hasil kali dalam empat-momentum p<sup>&mu;</sup>p<sub>&mu;</sub> = E² &minus; p² = m².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g<sub>&mu;&nu;</sub> = diag(+1, &minus;1, &minus;1, &minus;1); □ operator gelombang relativistik; &Lambda;<sup>&mu;</sup><sub>&nu;</sub> matriks transformasi Lorentz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa di bawah x'<sup>&mu;</sup> = &Lambda;<sup>&mu;</sup><sub>&nu;</sub>x<sup>&nu;</sup> dengan &Lambda;<sup>T</sup>g&Lambda; = g, operator &part;'<sub>&mu;</sub>&part;'<sup>&mu;</sup> sama dengan &part;<sub>&mu;</sub>&part;<sup>&mu;</sup>. Tulis persamaan Klein-Gordon dalam bentuk (□ + m²)&phi;(x) = 0. Rujuk Weinberg (1995, Bab 2.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan persamaan Klein-Gordon ke satuan SI sehingga muncul faktor (mc/&hbar;)² di depan &phi;, lalu hitung nilai numerik mc/&hbar; (dalam m<sup>&minus;1</sup>) untuk boson Higgs bermassa 125,1 GeV/c². Latihan: periksa perubahan tanda pada (□ + m²)&phi; = 0 bila metrik diganti menjadi (&minus;,+,+,+).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ruang-waktu Minkowski datar; tidak membahas turunan kovarian Riemannian pada ruang melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa baku seluruh 18 bab berikutnya mengenai medan skalar Klein-Gordon.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur suku (&part;<sub>&mu;</sub>&phi;)² dalam metrik (+,&minus;,&minus;,&minus;) dengan tanda energi kinetik minus dari literatur ber-metrik (&minus;,+,+,+).</p>
  </details>
  <details>
  <summary><h3>B. Relasi Dispersi, Kecepatan Fase, dan Kecepatan Grup</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perambatan paket gelombang skalar bermassa m &gt; 0 dan membuktikan tidak adanya sinyal superluminal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi dispersi &omega;(k) = &radic;(k² + m²) untuk mode bidang e<sup>&minus;i(&omega;t&minus;k&middot;x)</sup>.</li>
    <li>Kecepatan fase v<sub>f</sub> = &omega;/k &gt; 1 versus kecepatan grup v<sub>g</sub> = d&omega;/dk = k/&omega; &lt; 1.</li>
    <li>Limit tak bermassa m &rarr; 0 di mana v<sub>f</sub> = v<sub>g</sub> = 1 dan limit non-relativistik k &ll; m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k bilangan gelombang tiga-vektor; &omega;(k) frekuensi sudut; v<sub>f</sub> kecepatan fase; v<sub>g</sub> kecepatan grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan d&omega;/dk secara implisit dari &omega;² &minus; k² = m² sehingga diperoleh v<sub>f</sub>v<sub>g</sub> = 1. Buktikan bahwa v<sub>g</sub> = k/&radic;(k²+m²) selalu lebih kecil dari 1 untuk m &gt; 0. Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung v<sub>f</sub> dan v<sub>g</sub> untuk paket gelombang pion bermassa 139,6 MeV pada momentum k = 200 MeV. Latihan: sketsakan perilaku &omega;(k) untuk m = 0, m = 1, dan m = 3 dalam rentang k &isin; [0, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menganalisis kecepatan muka gelombang (front velocity) dalam medium dispersif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi geometri dasar Subbab 1.A sebelum konstruksi paket gelombang terlokalisasi di Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan v<sub>f</sub> &gt; c melanggar relativitas khusus; energi dan informasi bergerak pada kecepatan grup/muka gelombang yang tidak melebihi c.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Umum sebagai Integral Ruang-Momentum dan Masalah Nilai Awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah Cauchy bagi persamaan Klein-Gordon klasik dari data awal &phi;(x,0) dan &part;<sub>t</sub>&phi;(x,0).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Fourier spasial mengubah PDE menjadi ODE harmonik terlepas untuk tiap k.</li>
    <li>Penentuan koefisien mode A(k) dan B(k) secara unik dari pasangan syarat awal (&phi;<sub>0</sub>(x), &pi;<sub>0</sub>(x)).</li>
    <li>Kemandirian solusi frekuensi positif dan negatif dalam evolusi linier bebas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;<sub>0</sub>(x) = &phi;(x,0); &pi;<sub>0</sub>(x) = &part;<sub>t</sub>&phi;(x,0); &phi;&#771;(k,t) amplitudo spasial Fourier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan (&part;<sub>t</sub>² + k² + m²)&phi;&#771;(k,t) = 0 dalam bentuk &phi;&#771;(k,0)cos(&omega;<sub>k</sub>t) + [&pi;&#771;(k,0)/&omega;<sub>k</sub>]sin(&omega;<sub>k</sub>t). Periksa syarat realitas &phi;&#771;(&minus;k,t) = &phi;&#771;*(k,t). Rujuk Schwartz (2014, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi profil gelombang pada waktu t untuk pulsa Gaussian awal &phi;<sub>0</sub>(x) = exp(&minus;x²/2&sigma;²) dan &pi;<sub>0</sub>(x) = 0 pada batas 1+1D m = 0. Latihan: tuliskan koefisien mode e<sup>&minus;i&omega;t</sup> dan e<sup>+i&omega;t</sup> untuk pulsa diam m &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan linear homogen tanpa suku sumber eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa dua data awal bebas wajib diberikan per titik ruang, melandasi pasangan kanonik (&phi;, &pi;) di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan solusi Klein-Gordon hanya dari &phi;(x,0) seperti persamaan Schrödinger; persamaan orde dua waktu menuntut turunan waktu awal.</p>
  </details>
  <details>
  <summary><h3>D. Produk Dalam Klein-Gordon dan Sifat Ketidakpastian Tanda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan produk dalam sesquilinear Klein-Gordon yang konstan dalam waktu bagi sepasang solusi klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi (f, g)<sub>KG</sub> = i&int; d³x [f*(&part;<sub>t</sub>g) &minus; (&part;<sub>t</sub>f*)g].</li>
    <li>Bukti bahwa d(f, g)<sub>KG</sub>/dt = 0 memakai teorema divergensi.</li>
    <li>Ortogonalitas mode positif terhadap negatif: (u<sub>k</sub>, u<sub>q</sub>) = &delta;, (v<sub>k</sub>, v<sub>q</sub>) = &minus;&delta;, (u<sub>k</sub>, v<sub>q</sub>) = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(f, g)<sub>KG</sub> produk dalam Klein-Gordon; u<sub>k</sub>(x) mode positif; v<sub>k</sub>(x) mode negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan u<sub>k</sub>(x) = [2&omega;<sub>k</sub>(2&pi;)³]<sup>&minus;1/2</sup> e<sup>&minus;ik&middot;x</sup> dan v<sub>k</sub>(x) = u<sub>k</sub>*(x) untuk mengevaluasi ketiga produk dalam secara eksplisit. Rujuk Weinberg (1995, Bab 5) dan Klein (1926) / Gordon (1926).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (f, f)<sub>KG</sub> untuk superposisi f = &alpha;u<sub>k</sub> + &beta;v<sub>k</sub> sehingga muncul |&alpha;|² &minus; |&beta;|². Latihan: buktikan sifat (f, g)<sub>KG</sub>* = (g, f)<sub>KG</sub> serta (f*, g*)<sub>KG</sub> = &minus;(g, f)<sub>KG</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membangun ruang Hilbert satu partikel bermuatan negatif; dipakai murni untuk memproyeksikan operator a<sub>k</sub> di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Alat proyeksi tercepat untuk mengekstrak operator pemusnahan a<sub>k</sub> = (u<sub>k</sub>, &phi;)<sub>KG</sub> pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada (v<sub>k</sub>, v<sub>q</sub>)<sub>KG</sub> saat mengekstrak koefisien frekuensi negatif.</p>
  </details>
  <details>
  <summary><h3>E. Simetri Konformal pada Limit Tak Bermassa m = 0</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi invariansi skala dan konformal yang muncul ketika massa medan skalar ditetapkan nol di d dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi S = &frac12;&int; d<sup>d</sup>x (&part;<sub>&mu;</sub>&phi;)² di bawah penskalaan x &rarr; &lambda;x, &phi; &rarr; &lambda;<sup>&minus;(d&minus;2)/2</sup>&phi;.</li>
    <li>Perbedaan sifat perambatan kerucut cahaya tajam (prinsip Huygens) pada d = 4 m = 0 vs ekor timelike pada m &gt; 0.</li>
    <li>Parameter kopling kurvatur konformal &xi;<sub>c</sub> = (d&minus;2)/[4(d&minus;1)] sebagai catatan batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lambda; faktor dilatasi skala; &Delta;<sub>&phi;</sub> = (d&minus;2)/2 dimensi skala kanonik medan skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji invariansi S[&phi;] di bawah transformasi skala di d = 2, 3, 4 dimensi dan buktikan bahwa suku &minus;&frac12;m²&phi;² merusak simetri skala karena massa membawa dimensi eksplisit M<sup>1</sup>. Rujuk Schwartz (2014, Bab 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi dimensi skala &Delta;<sub>&phi;</sub> = 0 pada d = 2 dan &Delta;<sub>&phi;</sub> = 1 pada d = 4. Latihan: diskusikan mengapa muncul divergensi inframerah logaritmik khusus pada medan skalar tak bermassa 1+1D.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan skala klasik; teori medan konformal kuantum (CFT) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar formulasi Lagrangian &amp; Hamiltonian klasik di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan skalar bermassa nol di 1+1D bebas dari masalah inframerah; propagator posisinya mengandung fungsi ln(&mu;|x|).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Formulasi Lagrangian, Hamiltonian, dan Variasi Medan Real</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rapat Hamiltonian positif definit dan struktur kanonik medan skalar real klasik dari prinsip aksi stasioner.</p>
  <details>
  <summary><h3>A. Lagrangian Standar, Variasi Suku Batas, dan Medan Real</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun aksi skalar real bebas dan menguji keunikan persamaan gerak terhadap penambahan divergensi total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2112; = &frac12;g<sup>&mu;&nu;</sup>(&part;<sub>&mu;</sub>&phi;)(&part;<sub>&nu;</sub>&phi;) &minus; &frac12;m²&phi;².</li>
    <li>Variasi aksi &delta;S dan peran suku batas pada permukaan &part;&Omega;.</li>
    <li>Pembuktian bahwa &#x2112;<sub>2</sub> = &minus;&frac12;&phi;(□ + m²)&phi; setara secara klasik dengan &#x2112; melalui integrasi parsial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S[&phi;] aksi fungsional; &#x2112; rapat Lagrangian; n<sub>&mu;</sub> normal luar batas &part;&Omega;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan variasi &phi; &rarr; &phi; + &delta;&phi; dan pisahkan suku bulk dari integral permukaan &int;<sub>&part;&Omega;</sub> d&Sigma;<sub>&mu;</sub> (&part;<sup>&mu;</sup>&phi;)&delta;&phi;. Tunjukkan kedua Lagrangian menghasilkan persamaan gerak identik. Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi tanda energi kinetik &frac12;&phi;&#775;² dan gradien &minus;&frac12;(&nabla;&phi;)² dalam &int; d⁴x &#x2112;. Latihan: selesaikan variasi aksi bila terdapat syarat batas Neumann &part;<sub>n</sub>&phi; = 0 tanpa memaksa &delta;&phi; = 0 di batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Lagrangian orde satu/dua bebas; suku potensial kuartik dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan persamaan Klein-Gordon (Bab 1) ke struktur aljabar fungsional kanonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tanda suku &minus;&frac12;m²&phi;² menjadi +&frac12;m²&phi;² yang menghasilkan medan takyon bermassa imajiner.</p>
  </details>
  <details>
  <summary><h3>B. Dual Legendre: Momentum Konjugat &pi;(x) dan Hamiltonian Definit Positif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rapat Hamiltonian &amp; Hamiltonian total untuk membuktikan ketiadaan ketidakstabilan energi klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&pi;(x,t) = &part;&#x2112;/&part;(&part;<sub>t</sub>&phi;) = &part;<sub>t</sub>&phi;(x,t).</li>
    <li>&#x210B;(x,t) = &pi;&phi;&#775; &minus; &#x2112; = &frac12;&pi;² + &frac12;(&nabla;&phi;)² + &frac12;m²&phi;².</li>
    <li>Pembuktian dH/dt = 0 langsung dari persamaan gerak dan integrasi parsial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&pi;(x) momentum kanonik konjugat; &#x210B;(x) rapat energi; H = &int; d³x &#x210B;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &part;<sub>t</sub>&#x210B; = &pi;&pi;&#775; + &nabla;&phi;&middot;&nabla;&phi;&#775; + m²&phi;&phi;&#775; dan gabungkan dengan persamaan gerak untuk memperoleh bentuk persamaan kontinuitas &part;<sub>t</sub>&#x210B; + &nabla;&middot;(&minus;&pi;&nabla;&phi;) = 0. Rujuk Schwartz (2014, Bab 3.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi fluks energi S = &minus;&pi;&nabla;&phi; untuk gelombang bidang datar &phi;(x,t) = A cos(&omega;t &minus; k&middot;x) dan hitung rata-rata waktunya. Latihan: buktikan bahwa untuk medan real bebas, H &ge; 0 dan H = 0 hanya jika &phi; &equiv; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan tensor energi-momentum (ditempatkan di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk H yang siap diangkat menjadi operator kuantum di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap transformasi Legendre menghilangkan kovariansi fisika; meski waktu t dipilih istimewa, H tetap bagian dari empat-vektor terkonservasi P<sup>&mu;</sup>.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Hamilton Kontinu dan Turunan Fungsional</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan ulang dinamika medan Klein-Gordon dalam bentuk turunan fungsional terhadap &phi; dan &pi;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi turunan fungsional &delta;F/&delta;&phi;(x) melalui variasi &delta;F = &int; d³x (&delta;F/&delta;&phi;(x))&delta;&phi;(x).</li>
    <li>Persamaan Hamilton: &part;<sub>t</sub>&phi;(x) = &delta;H/&delta;&pi;(x) dan &part;<sub>t</sub>&pi;(x) = &minus;&delta;H/&delta;&phi;(x).</li>
    <li>Aturan rantai dan Leibniz pada kalkulus fungsional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&delta;/&delta;&phi;(x), &delta;/&delta;&pi;(x) turunan fungsional pada irisan waktu tetap t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &delta;H/&delta;&phi;(x) untuk suku &frac12;&int; d³y (&nabla;&phi;(y))² memakai variasi dan integrasi parsial untuk memperoleh &minus;&nabla;²&phi;(x). Rujuk Weinberg (1995, Bab 7.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &delta;/&delta;&phi;(x) dari fungsional F[&phi;] = &int; d³y e<sup>&minus;y²</sup>&phi;(y)³. Latihan: tuliskan persamaan Hamilton untuk Hamiltonian yang mengandung suku massa ruang-bergantung m²(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Kalkulus fungsional dibatasi pada aturan operasional; aspek ruang Banach/distribusi formal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam mendefinisikan kurung Poisson (Subbab 2.D) dan representasi Schrödinger (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan integral d³y saat mendefinisikan turunan fungsional &delta;/&delta;&phi;(x) sehingga satuan fungsional tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Aljabar Kurung Poisson Waktu-Sama dan Struktur Simplektik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun struktur simplektik klasik ruang fase medan kontinu (&phi;, &pi;).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi {F, G}<sub>PB</sub> = &int; d³z [(&delta;F/&delta;&phi;) (&delta;G/&delta;&pi;) &minus; (&delta;F/&delta;&pi;) (&delta;G/&delta;&phi;)].</li>
    <li>Kurung dasar: {&phi;(x,t), &pi;(y,t)}<sub>PB</sub> = &delta;<sup>(3)</sup>(x&minus;y).</li>
    <li>Hukum evolusi fungsional umum dF/dt = {F, H}<sub>PB</sub> + &part;F/&part;t.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>{F, G}<sub>PB</sub> kurung Poisson kanonik; &delta;<sup>(3)</sup> fungsi delta tiga dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan sifat antisimetri, aturan Leibniz, dan identitas Jacobi bagi kurung Poisson medan kontinu. Verifikasi {H, P<sub>i</sub>}<sub>PB</sub> = 0 secara langsung. Rujuk Weinberg (1995, Bab 7.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung {&phi;(x,t), &int; d³y &phi;(y,t)&pi;(y,t)}<sub>PB</sub> dan tafsirkan transformasi dilatasi yang dihasilkannya. Latihan: hitung kurung Poisson dua mode Fourier {a<sub>k</sub>, a*<sub>q</sub>}<sub>PB</sub> dan periksa faktor &minus;i.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang fase ber-kendala (Dirac brackets).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan pemetaan langsung ke aljabar komutator operator kuantum pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda &minus;i saat menghubungkan {a<sub>k</sub>, a*<sub>q</sub>}<sub>PB</sub> = &minus;i(2&pi;)³&delta;<sup>(3)</sup>(k&minus;q) dengan [a<sub>k</sub>, a<sup>&dagger;</sup><sub>q</sub>] = (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q).</p>
  </details>
  <details>
  <summary><h3>E. Medan Skalar dalam Kotak Periodik L³: Mode Osilator Diskrit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan ulang medan Klein-Gordon klasik di dalam volume kubus berhingga V = L³ dengan syarat batas periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuantisasi vektor gelombang k = (2&pi;/L)(n<sub>x</sub>, n<sub>y</sub>, n<sub>z</sub>).</li>
    <li>Dekomposisi real &phi;(x,t) = V<sup>&minus;1/2</sup> &Sigma;<sub>k</sub> q<sub>k</sub>(t) e<sup>ik&middot;x</sup> dengan syarat q<sub>&minus;k</sub> = q*<sub>k</sub>.</li>
    <li>Pemetaan eksak ke kumpulan osilator harmonik terlepas bermassa satuan dan frekuensi &omega;<sub>k</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V = L³ volume kotak kuantisasi; q<sub>k</sub>(t) koordinat normal mode; p<sub>k</sub>(t) = q&#775;*<sub>k</sub>(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan deret Fourier ke dalam &#x2112; dan gunakan ortogonalitas &int;<sub>V</sub> d³x e<sup>i(k+q)&middot;x</sup> = V&delta;<sub>k,&minus;q</sub> untuk mendapatkan L = &frac12;&Sigma;<sub>k</sub> (|q&#775;<sub>k</sub>|² &minus; &omega;<sub>k</sub>²|q<sub>k</sub>|²). Rujuk Schwartz (2014, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis ulang pasangan (q<sub>k</sub>, q<sub>&minus;k</sub>) ke dalam dua koordinat real terpisah untuk mode k &ne; 0 dan satu mode real tunggal untuk k = 0. Latihan: hitung selisih frekuensi minimum &Delta;&omega; antara mode k = 0 dan mode pertama pada kotak L = 10 fm untuk m = 140 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan syarat batas periodik; syarat batas dinding keras Dirichlet/Neumann dibahas khusus di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pembaca memahami regulasi volume inframerah sebelum mengambil limit V &rarr; &infin; di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap q<sub>k</sub> dan q<sub>&minus;k</sub> sebagai koordinat kompleks bebas ganda sehingga menghitung energi kinetik dua kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kuantisasi Kanonik, Operator Mode, dan Ruang Fock Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjalankan kuantisasi kanonik penuh medan Klein-Gordon real, menurunkan operator penciptaan-pemusnahan, Hamiltonian terurut normal, serta sifat ruang Fock.</p>
  <details>
  <summary><h3>A. Aturan Kuantisasi Kanonik dan Persamaan Heisenberg Operator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaikkan (&phi;, &pi;) menjadi operator Hermitian dan menurunkan persamaan gerak operator Klein-Gordon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>[&phi;(x,t), &pi;(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y), [&phi;(x,t), &phi;(y,t)] = [&pi;(x,t), &pi;(y,t)] = 0.</li>
    <li>Persamaan Heisenberg &part;<sub>t</sub>&phi; = i[H, &phi;] dan &part;<sub>t</sub>&pi; = i[H, &pi;].</li>
    <li>Verifikasi konsistensi bahwa operator &phi;(x,t) mematuhi (□ + m²)&phi; = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;(x,t), &pi;(x,t) operator Hermitian waktu-sama; H = &int; d³x [½&pi;² + ½(&nabla;&phi;)² + ½m²&phi;²].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi komutator [&phi;(x,t), &int; d³y &frac12;&pi;(y,t)²] dan [&pi;(x,t), &int; d³y &frac12;(&nabla;&phi;(y,t))²] menggunakan aturan Leibniz komutator dan integrasi parsial. Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi relasi ketidaktentuan medan lokal: jika &phi; dirata-ratakan pada volume bola R³, hitung batas bawah &Delta;&phi;&Delta;&pi;. Latihan: buktikan bahwa &phi;(x,t) Hermitian mengimplikasikan &pi;(x,t) = &part;<sub>t</sub>&phi;(x,t) juga Hermitian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya medan skalar real bebas; medan kompleks bermuatan ditangani pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan kurung Poisson (Bab 2.D) ke aljabar kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda pada persamaan Heisenberg sehingga menurunkan (□ &minus; m²)&phi; = 0 (persamaan takyon).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Operator a<sub>k</sub> dan a<sup>&dagger;</sup><sub>k</sub> di Dalam Kotak V = L³</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan operator tangga untuk setiap mode diskrit k dan mengonfirmasi aljabar osilator harmonik terlepas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a<sub>k</sub> = &radic;(&omega;<sub>k</sub>/2) q<sub>k</sub> + i/&radic;(2&omega;<sub>k</sub>) p<sub>&minus;k</sub>.</li>
    <li>Relasi [a<sub>k</sub>, a<sup>&dagger;</sup><sub>q</sub>] = &delta;<sub>kq</sub>.</li>
    <li>Bentuk ekspansi &phi;(x,t) = V<sup>&minus;1/2</sup> &Sigma;<sub>k</sub> (2&omega;<sub>k</sub>)<sup>&minus;1/2</sup> [a<sub>k</sub>e<sup>&minus;ik&middot;x</sup> + a<sup>&dagger;</sup><sub>k</sub>e<sup>ik&middot;x</sup>].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sub>k</sub>, a<sup>&dagger;</sup><sub>k</sub> operator diskrit tak berdimensi; k = 2&pi;n/L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [q<sub>k</sub>, p<sub>q</sub>] = i&delta;<sub>kq</sub> untuk menghitung [a<sub>k</sub>, a<sup>&dagger;</sup><sub>q</sub>] dan [a<sub>k</sub>, a<sub>q</sub>] secara aljabar penuh. Rujuk Schwartz (2014, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Substitusikan mode diskrit ini ke dalam H = &Sigma;<sub>k</sub> &omega;<sub>k</sub>(a<sup>&dagger;</sup><sub>k</sub>a<sub>k</sub> + &frac12;) dan perhatikan bahwa V tidak muncul secara eksplisit pada energi satu mode. Latihan: periksa dimensi massa [&phi;(x,t)] = M<sup>1</sup> dari ekspansi V<sup>&minus;1/2</sup>(2&omega;<sub>k</sub>)<sup>&minus;1/2</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Normalisasi diskrit V = L³; transisi kontinuum dibahas di Subbab 3.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan osilator diskrit (Bab 2.E) langsung ke konsep foton/kuantum mode.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ekspansi &phi; tanpa mengganti indeks k &rarr; &minus;k pada suku kedua sehingga melanggar realitas &phi;<sup>&dagger;</sup> = &phi;.</p>
  </details>
  <details>
  <summary><h3>C. Limit Kontinuum V &rarr; &infin; dan Normalisasi Kovarian Lorentz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil limit volume tak hingga untuk menghasilkan ekspansi operator medan skalar kontinuum kovarian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian V<sup>&minus;1</sup>&Sigma;<sub>k</sub> &rarr; &int; d³k/(2&pi;)³ dan V&delta;<sub>kq</sub> &rarr; (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q).</li>
    <li>Skala ulang a(k) = &radic;V a<sub>k</sub> sehingga [a(k), a<sup>&dagger;</sup>(q)] = (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q).</li>
    <li>Ekspansi kontinuum: &phi;(x) = &int; [d³k/(2&pi;)³] (2&omega;<sub>k</sub>)<sup>&minus;1/2</sup> [a(k)e<sup>&minus;ik&middot;x</sup> + a<sup>&dagger;</sup>(k)e<sup>ik&middot;x</sup>].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a(k) operator kontinuum berdimensi M<sup>&minus;3/2</sup>; &omega;<sub>k</sub> = &radic;(k² + m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak a(k) langsung memakai produk dalam Klein-Gordon Bab 1.D: a(k) = (u<sub>k</sub>, &phi;)<sub>KG</sub> = i&int; d³x e<sup>ik&middot;x</sup> (&part;<sub>t</sub>&phi; &minus; i&omega;<sub>k</sub>&phi;)/&radic;(2&omega;<sub>k</sub>). Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi dimensi massa [a(k)] = M<sup>&minus;3/2</sup> dari relasi [a(k), a<sup>&dagger;</sup>(q)] = (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q). Latihan: bandingkan dengan konvensi Weinberg yang mendefinisikan ukuran integrasi (2&pi;)<sup>&minus;3/2</sup> sehingga [a<sub>W</sub>(k), a<sub>W</sub><sup>&dagger;</sup>(q)] = &delta;<sup>(3)</sup>(k&minus;q).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi Peskin-Schroeder secara konsisten untuk sisa buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan ketergantungan buatan pada ukuran kotak L dalam seluruh perhitungan hamburan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan faktor &radic;(2&omega;<sub>k</sub>) ketika membandingkan normalisasi keadaan |k&rang; = &radic;(2&omega;<sub>k</sub>)a<sup>&dagger;</sup>(k)|0&rang; dengan |k&rang;<sub>NR</sub> = a<sup>&dagger;</sup>(k)|0&rang;.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan Vakum |0&rang;, Energi Titik-Nol, dan Normal Ordering</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sifat keadaan dasar vakum, divergensi energi titik-nol, dan peran normal ordering pada ruang datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi unik vakum: a(k)|0&rang; = 0 untuk seluruh k &isin; &#x211D;³.</li>
    <li>Hamiltonian mentah: H = &int; [d³k/(2&pi;)³] &omega;<sub>k</sub> [a<sup>&dagger;</sup>(k)a(k) + &frac12;(2&pi;)³&delta;<sup>(3)</sup>(0)].</li>
    <li>Normal ordering :H: = &int; [d³k/(2&pi;)³] &omega;<sub>k</sub> a<sup>&dagger;</sup>(k)a(k) sehingga :H:|0&rang; = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|0&rang; vakum Minkowski; E<sub>0</sub> = &lang;0|H|0&rang; energi titik-nol tak hingga; :&hellip;: normal ordering.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa &lang;0|&phi;(x)|0&rang; = 0 dan &lang;0|&pi;(x)|0&rang; = 0, namun fluktuasi kuadratik &lang;0|&phi;(x)²|0&rang; = &int; [d³k/(2&pi;)³]/(2&omega;<sub>k</sub>) divergen secara kuadratik UV. Rujuk Peskin & Schroeder (1995, Bab 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &lang;0|&phi;(x)²|0&rang; dengan batas potong momentum UV &Lambda; untuk m = 0 (hasil &Lambda;²/(4&pi;²)). Latihan: periksa apakah &lang;0|:&phi;(x)²:|0&rang; bernilai nol dan hitung &lang;k|:&phi;(0)²:|k&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fluktuasi energi vakum berbatas (Casimir) ditempatkan terpisah di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa normal ordering menggeser spektrum energi ke nilai teramati E &ge; 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa &lang;0|&phi;(x)|0&rang; = 0 berarti tidak ada fluktuasi kuantum medan; varians &lang;0|&phi;(x)²|0&rang; justru sangat besar pada skala jarak pendek.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum Kuanta: Keadaan Satu Partikel, Banyak Partikel, dan Boson Identik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun basis penuh ruang Fock skalar dan membuktikan sifat simetri Bose-Einstein otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan satu partikel |k&rang; = &radic;(2&omega;<sub>k</sub>)a<sup>&dagger;</sup>(k)|0&rang;.</li>
    <li>Keadaan n-partikel |k<sub>1</sub>, &hellip;, k<sub>n</sub>&rang; = a<sup>&dagger;</sup>(k<sub>1</sub>)&hellip;a<sup>&dagger;</sup>(k<sub>n</sub>)|0&rang;.</li>
    <li>Bukti bahwa |k<sub>1</sub>, k<sub>2</sub>&rang; = |k<sub>2</sub>, k<sub>1</sub>&rang; akibat [a<sup>&dagger;</sup>(k<sub>1</sub>), a<sup>&dagger;</sup>(k<sub>2</sub>)] = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N = &int; [d³k/(2&pi;)³] a<sup>&dagger;</sup>(k)a(k) operator jumlah partikel total; P<sup>&mu;</sup> empat-momentum total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali dalam &lang;q<sub>1</sub>, q<sub>2</sub>|k<sub>1</sub>, k<sub>2</sub>&rang; memakai komutator untuk menampilkan dua suku permutasi (langsung dan tukar). Rujuk Weinberg (1995, Bab 4.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi hasil kerja :H: dan P<sup>i</sup> pada keadaan tiga partikel |k<sub>1</sub>, k<sub>2</sub>, k<sub>3</sub>&rang;. Latihan: buktikan bahwa P<sub>&mu;</sub>P<sup>&mu;</sup>|k&rang; = m²|k&rang; dan P<sub>&mu;</sub>P<sup>&mu;</sup>|k<sub>1</sub>, k<sub>2</sub>&rang; = (k<sub>1</sub>+k<sub>2</sub>)²|k<sub>1</sub>, k<sub>2</sub>&rang; &ge; (2m)².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan terikat karena teori bebas tanpa interaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Memetakan seluruh struktur spektrum massa invariant dua-partikel di atas ambang 2m.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kuadrat massa invarian dua partikel P² sama dengan 2m²; nilai minimumnya adalah (2m)² = 4m² ketika kedua partikel diam.</p>
  </details>
  <details>
  <summary><h3>F. Paket Gelombang Terlokalisasi dan Nilai Harap Medan Lokal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk keadaan satu partikel realistis yang dapat dinormalisasi (&lang;&psi;|&psi;&rang; = 1) menggunakan fungsi selubung momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi |f&rang; = &int; [d³k/(2&pi;)³] [f(k)/&radic;(2&omega;<sub>k</sub>)] |k&rang; dengan &int; [d³k/(2&pi;)³] |f(k)|² = 1.</li>
    <li>Evaluasi amplitudo lokal &lang;0|&phi;(x)|f&rang; sebagai paket gelombang yang menyebar seiring waktu.</li>
    <li>Verifikasi norma berhingga &lang;f|f&rang; = 1 versus divergensi &lang;k|k&rang; = 2&omega;<sub>k</sub>(2&pi;)³&delta;<sup>(3)</sup>(0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(k) amplitudo paket gelombang ternormalisasi; &Delta;k lebar momentum; &Delta;x ~ 1/&Delta;k lebar spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &lang;f|f&rang; dan &lang;f|:H:|f&rang; = &int; [d³k/(2&pi;)³] &omega;<sub>k</sub>|f(k)|² secara langsung dari komutator a(k), a<sup>&dagger;</sup>(q). Rujuk Peskin & Schroeder (1995, Bab 4.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk paket Gaussian 1D f(k) = (2&pi;&sigma;²)<sup>&minus;1/4</sup> exp(&minus;(k&minus;k<sub>0</sub>)²/4&sigma;²), taksir waktu penyebaran paket &tau;<sub>spread</sub> bagi pion m = 140 MeV dengan &sigma; = 10 MeV. Latihan: buktikan bahwa &lang;f|&phi;(x)|f&rang; = 0 untuk setiap keadaan satu partikel |f&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada paket bebas tanpa penghalang atau potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pemakaian tak rigor keadaan momentum tajam dalam analisis pengukuran lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan &lang;f|&phi;(x)|f&rang; menunjukkan profil paket gelombang; karena &phi;(x) mengubah jumlah partikel sebesar &plusmn;1, nilai harap diagonalnya selalu nol pada eigenstate jumlah partikel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Medan Skalar Kompleks, Simetri U(1), dan Medan O(N)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kuantisasi Klein-Gordon ke medan kompleks bermuatan serta multiplet O(N) untuk memahami simetri internal global dan struktur antipartikel.</p>
  <details>
  <summary><h3>A. Kuantisasi Medan Kompleks &phi;(x) dengan Dua Keluarga Operator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaikkan medan skalar kompleks dan adjoinnya menjadi operator non-Hermitian dengan dua jenis kuanta bermassa sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2112; = (&part;<sub>&mu;</sub>&phi;<sup>&dagger;</sup>)(&part;<sup>&mu;</sup>&phi;) &minus; m²&phi;<sup>&dagger;</sup>&phi;.</li>
    <li>Ekspansi mode: &phi;(x) = &int; [d³k/(2&pi;)³] (2&omega;<sub>k</sub>)<sup>&minus;1/2</sup> [a(k)e<sup>&minus;ik&middot;x</sup> + b<sup>&dagger;</sup>(k)e<sup>ik&middot;x</sup>].</li>
    <li>Komutator kanonik waktu-sama [&phi;(x,t), &pi;(y,t)] = [&phi;<sup>&dagger;</sup>(x,t), &pi;<sup>&dagger;</sup>(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;, &phi;<sup>&dagger;</sup> operator skalar kompleks; a<sup>&dagger;</sup> partikel; b<sup>&dagger;</sup> antipartikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa &pi; = &part;<sub>t</sub>&phi;<sup>&dagger;</sup> menghasilkan [&phi;(x,t), &part;<sub>t</sub>&phi;<sup>&dagger;</sup>(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y), lalu inversikan Fourier untuk memverifikasi [a(k), a<sup>&dagger;</sup>(q)] = [b(k), b<sup>&dagger;</sup>(q)] = (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q). Rujuk Schwartz (2014, Bab 9.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Hamiltonian normal-ordered :H: dan tunjukkan nilainya sama dengan jumlah energi seluruh partikel a dan antipartikel b. Latihan: hitung energi vakum mentah medan kompleks dan bandingkan dengan medan real (tepat dua kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan kopling gauge U(1) lokal ke foton.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3 dari satu derajat kebebasan menjadi dua derajat kebebasan bermassa degenerat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan &phi;<sup>&dagger;</sup> tanpa menukar a dan b atau melupakan konjugasi kompleks pada eksponensial e<sup>&plusmn;ik&middot;x</sup>.</p>
  </details>
  <details>
  <summary><h3>B. Generator Muatan Global U(1) dan Aljabar Transformasi Fase</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator muatan Noether Q tepat berperan sebagai generator transformasi fase uniter medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Q = i&int; d³x :(&phi;<sup>&dagger;</sup>&part;<sub>t</sub>&phi; &minus; (&part;<sub>t</sub>&phi;<sup>&dagger;</sup>)&phi;): = &int; [d³k/(2&pi;)³] (a<sup>&dagger;</sup>a &minus; b<sup>&dagger;</sup>b).</li>
    <li>Relasi komutator [Q, &phi;(x)] = &minus;&phi;(x) dan [Q, &phi;<sup>&dagger;</sup>(x)] = +&phi;<sup>&dagger;</sup>(x).</li>
    <li>Transformasi hingga e<sup>i&alpha;Q</sup>&phi;(x)e<sup>&minus;i&alpha;Q</sup> = e<sup>&minus;i&alpha;</sup>&phi;(x).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q operator muatan global; &alpha; &isin; &#x211D; sudut fase global; U(&alpha;) = exp(i&alpha;Q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan lemma Baker-Campbell-Hausdorff e<sup>i&alpha;Q</sup>&phi;e<sup>&minus;i&alpha;Q</sup> = &phi; + i&alpha;[Q, &phi;] + &hellip; memakai nilai komutator [Q, a] = &minus;a dan [Q, b<sup>&dagger;</sup>] = &minus;b<sup>&dagger;</sup>. Rujuk Weinberg (1995, Bab 5.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi tanda nilai eigen Q pada keadaan a<sup>&dagger;</sup>(k)|0&rang; (+1) dan b<sup>&dagger;</sup>(k)|0&rang; (&minus;1). Latihan: buktikan [Q, :H:] = 0 dan [Q, P<sup>i</sup>] = 0 secara aljabar.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada simetri global (&alpha; konstan dalam ruang-waktu).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan dasar hukum konservasi muatan listrik/isospin bagi multiplet skalar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghasilkan tanda berlawanan antara [Q, a] dan [Q, b<sup>&dagger;</sup>]; bila tandanya berbeda, &phi;(x) tidak akan bertransformasi secara homogen di bawah U(1).</p>
  </details>
  <details>
  <summary><h3>C. Multiplet Medan Skalar Real O(N) dan Arus Terkonservasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggeneralisasi pasangan dua medan real menjadi N medan real bermassa sama dengan simetri rotasi internal O(N).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2112; = &frac12;&Sigma;<sub>a=1</sub><sup>N</sup> [(&part;<sub>&mu;</sub>&phi;<sub>a</sub>)² &minus; m²&phi;<sub>a</sub>²].</li>
    <li>N(N&minus;1)/2 generator antisimetris Q<sub>ab</sub> = &int; d³x :(&pi;<sub>a</sub>&phi;<sub>b</sub> &minus; &pi;<sub>b</sub>&phi;<sub>a</sub>):.</li>
    <li>Verifikasi aljabar Lie so(N) bagi komutator [Q<sub>ab</sub>, Q<sub>cd</sub>].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a, b &isin; {1, &hellip;, N} indeks flavor internal; Q<sub>ab</sub> = &minus;Q<sub>ba</sub> muatan rotasi internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah generator independen untuk N = 2 (U(1) &cong; SO(2), 1 generator), N = 3 (SO(3), 3 generator), dan N = 4 (SO(4), 4+2 = 6 generator untuk sektor Higgs Model Standar). Rujuk Peskin & Schroeder (1995, Bab 11.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara eksplisit untuk N = 3 bahwa Q<sub>i</sub> = &frac12;&epsilon;<sub>ijk</sub>Q<sub>jk</sub> memenuhi [Q<sub>i</sub>, Q<sub>j</sub>] = i&epsilon;<sub>ijk</sub>Q<sub>k</sub>. Latihan: identifikasi tiga muatan pion (&pi;<sup>+</sup>, &pi;<sup>0</sup>, &pi;<sup>&minus;</sup>) sebagai eigenstate Q<sub>3</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan simetri spontan O(N) &rarr; O(N&minus;1) (hanya simetri eksak bebas).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa kuantisasi skalar real dapat dirangkai menjadi teori multiplet modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacaukan jumlah generator O(N) dengan N²; jumlah generator grup ortogonal adalah N(N&minus;1)/2.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Konjugasi Muatan C pada Multiplet Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sifat transformasi C untuk medan skalar kompleks dan netral serta nilai eigen paritas muatan C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi &#x1D49E;a(k)&#x1D49E;<sup>&dagger;</sup> = b(k) dan &#x1D49E;b(k)&#x1D49E;<sup>&dagger;</sup> = a(k).</li>
    <li>Keadaan campuran simetris (|a,b&rang; + |b,a&rang;) dengan C = +1 vs antisimetris C = &minus;1.</li>
    <li>Syarat pelestarian muatan: &#x1D49E;Q&#x1D49E;<sup>&dagger;</sup> = &minus;Q.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x1D49E; operator uniter konjugasi muatan; C<sub>&pi;0</sub> = +1 untuk pion netral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa aksi &#x1D49E; pada keadaan dua partikel satu partikel &pi;<sup>+</sup> dan satu antipartikel &pi;<sup>&minus;</sup> dengan momentum sudut orbital L: tunjukkan nilai eigen C = (&minus;1)<sup>L</sup>. Rujuk Schwartz (2014, Bab 11.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa sistem dua pion netral |&pi;<sup>0</sup>&pi;<sup>0</sup>&rang; selalu memiliki C = +1. Latihan: jelaskan mengapa peluruhan &pi;<sup>0</sup> &rarr; 3&gamma; dilarang oleh invariansi C (setiap foton memiliki C = &minus;1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau sifat aljabar C bagi medan skalar; aturan peluruhan elektromagnetik penuh berada di buku QED.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi simetri internal ke hukum seleksi eksperimental fisika partikel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &pi;<sup>+</sup> atau &pi;<sup>&minus;</sup> tunggal adalah eigenstate operator C; hanya keadaan netral (Q = 0) yang dapat menjadi eigenstate C.</p>
  </details>
  <details>
  <summary><h3>E. Potensial Kimia &mu; untuk Medan Skalar Kompleks (Pratinjau Statistik)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodifikasi Hamiltonian dengan menambahkan &minus;&mu;Q untuk menyiapkan analisis termodinamika dan kondensasi Bose-Einstein relativistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>H<sub>eff</sub> = H &minus; &mu;Q dalam ensembel grand kanonik.</li>
    <li>Pergeseran energi efektif partikel (&omega;<sub>k</sub> &minus; &mu;) dan antipartikel (&omega;<sub>k</sub> + &mu;).</li>
    <li>Syarat stabilitas vakum |&mu;| &le; m agar energi eksitasi tetap non-negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu; potensial kimia muatan U(1); &omega;<sub>k</sub> &mp; &mu; energi efektif partikel/antipartikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan :H: dan Q dari Subbab 4.B ke H &minus; &mu;Q untuk membuktikan bahwa bila |&mu;| &gt; m, mode k = 0 memiliki energi efektif negatif sehingga memicu kondensasi spontan boson. Rujuk Kapusta & Gale (pendekatan standar QFT suhu hingga) dan Peskin & Schroeder (1995) untuk bentuk dasar Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung distribusi Bose-Einstein n<sub>&plusmn;</sub>(k) = 1/[exp(&beta;(&omega;<sub>k</sub> &mp; &mu;)) &minus; 1] untuk m = 140 MeV, T = 100 MeV, &mu; = 50 MeV pada k = 0. Latihan: buktikan bahwa pada &mu; = 0 jumlah rata-rata partikel sama dengan antipartikel sehingga &lang;Q&rang; = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan termodinamika lengkap (Matsubara dan fungsi partisi Z) ditempatkan khusus di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri U(1) dengan fisika materi berkerapatan tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih |&mu;| &gt; m pada teori bebas tanpa menambahkan interaksi penstabil &lambda;|&#x03D5;|⁴; tanpa interaksi stabilisasi, jumlah partikel di mode k = 0 meledak ke tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Representasi Fungsional Schrödinger untuk Medan Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan alternatif dari ruang Fock berupa gelombang fungsional &Psi;[&phi;] agar pembaca melihat analogi langsung dengan osilator harmonik mekanika kuantum dasar.</p>
  <details>
  <summary><h3>A. Fungsional Gelombang &Psi;[&phi;, t] dan Operator Momentum Fungsional</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi representasi di mana operator medan &phi;&#770;(x) bekerja secara perkalian dan &pi;&#770;(x) bekerja sebagai turunan fungsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi &phi;&#770;(x)&Psi;[&phi;] = &phi;(x)&Psi;[&phi;] dan &pi;&#770;(x)&Psi;[&phi;] = &minus;i(&delta;/&delta;&phi;(x))&Psi;[&phi;].</li>
    <li>Verifikasi komutator kanonik [&phi;&#770;(x), &pi;&#770;(y)]&Psi;[&phi;] = i&delta;<sup>(3)</sup>(x&minus;y)&Psi;[&phi;].</li>
    <li>Persamaan Schrödinger fungsional i&part;<sub>t</sub>&Psi;[&phi;, t] = H&#770;&Psi;[&phi;, t].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Psi;[&phi;, t] fungsional gelombang bernilai kompleks; &delta;/&delta;&phi;(x) turunan fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &pi;&#770;(x) = &minus;i&delta;/&delta;&phi;(x) ke dalam H&#770; = &frac12;&int; d³x [&minus;&delta;²/&delta;&phi;(x)² + (&nabla;&phi;)² + m²&phi;²]. Rujuk Weinberg (1995, Bab 7) dan Hatfield (pendekatan Schrödinger QFT standar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan H&#770; pada fungsional konstan &Psi;[&phi;] = 1 dan tunjukkan mengapa ia bukan eigenstate energi akibat suku (&nabla;&phi;)² + m²&phi;². Latihan: verifikasi sifat aturan Leibniz [&phi;&#770;(x), &minus;i&delta;/&delta;&phi;(y)]&Psi; = i&delta;<sup>(3)</sup>(x&minus;y)&Psi;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan skalar bebas tanpa masalah regularisasi ukuran fungsional formal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesetaraan penuh antara kuantisasi Fock (Bab 3) dan gambaran posisi fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis turunan biasa &part;/&part;&phi;(x) tanpa fungsi delta tiga dimensi; pada sistem kontinuum diperlukan turunan fungsional &delta;/&delta;&phi;(x).</p>
  </details>
  <details>
  <summary><h3>B. Fungsional Vakum Gaussian &Psi;<sub>0</sub>[&phi;] dan Energi Dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi keadaan dasar vakum eksak sebagai Gaussian fungsional dalam konfigurasi medan spasial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz Gaussian &Psi;<sub>0</sub>[&phi;] = N exp(&minus;&frac12;&int; d³x d³y &phi;(x)K(x&minus;y)&phi;(y)).</li>
    <li>Substitusi ke H&#770;&Psi;<sub>0</sub> = E<sub>0</sub>&Psi;<sub>0</sub> menghasilkan kernel K(x&minus;y) = &int; [d³k/(2&pi;)³] &omega;<sub>k</sub> e<sup>ik&middot;(x&minus;y)</sup>.</li>
    <li>Munculnya energi titik-nol E<sub>0</sub> = &frac12;&int; d³x K(0) = &frac12;V &int; [d³k/(2&pi;)³] &omega;<sub>k</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K(x&minus;y) kernel operator (&minus;&nabla;² + m²)<sup>1/2</sup>; N konstanta normalisasi fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan fungsional pertama dan kedua &delta;²&Psi;<sub>0</sub>/&delta;&phi;(x)² lalu samakan koefisien kuadratik &phi;(x)&phi;(y) dengan (&nabla;&phi;)² + m²&phi;². Konversikan ke ruang momentum untuk membuktikan K&#771;(k) = &radic;(k²+m²). Rujuk Peskin & Schroeder (1995, Bab 2) untuk analogi osilator harmonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk satu osilator tunggal 1D (&omega;), rumus ini mereduksi tepat menjadi &psi;<sub>0</sub>(q) = (&omega;/&pi;)<sup>1/4</sup> exp(&minus;&frac12;&omega;q²) dan E<sub>0</sub> = &frac12;&omega;. Latihan: periksa perilaku asimtotik K(r) untuk r &gg; 1/m (peluruhan eksponensial).</p>
  <h4>Batas Cakupan</h4>
  <p>Kernel K bersifat non-lokal pada skala &lambda;<sub>C</sub> walaupun persamaan geraknya lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan gambaran visual paling jelas mengenai apa arti "fluktuasi vakum konfigurasi medan".</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa vakum |0&rang; berpusat tajam hanya pada &phi;(x) = 0; sebaran Gaussian memiliki lebar tak nol di sekitar &phi; = 0.</p>
  </details>
  <details>
  <summary><h3>C. Fungsional Keadaan Satu dan Dua Partikel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun gelombang fungsional keadaan tereksitasi |k&rang; dan |k<sub>1</sub>, k<sub>2</sub>&rang; dengan menerapkan operator penciptaan a<sup>&dagger;</sup>(k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi fungsional a<sup>&dagger;</sup>(k) = &int; d³x e<sup>ik&middot;x</sup> [&radic;(&omega;<sub>k</sub>/2)&phi;(x) &minus; (1/&radic;(2&omega;<sub>k</sub>))&delta;/&delta;&phi;(x)].</li>
    <li>Keadaan satu partikel &Psi;<sub>k</sub>[&phi;] = &radic;(2&omega;<sub>k</sub>) &phi;&#771;(k) &Psi;<sub>0</sub>[&phi;].</li>
    <li>Keadaan dua partikel &Psi;<sub>k<sub>1</sub>k<sub>2</sub></sub>[&phi;] = [2&radic;(&omega;<sub>1</sub>&omega;<sub>2</sub>)&phi;&#771;(k<sub>1</sub>)&phi;&#771;(k<sub>2</sub>) &minus; (2&pi;)³&delta;<sup>(3)</sup>(k<sub>1</sub>+k<sub>2</sub>)] &Psi;<sub>0</sub>[&phi;].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;&#771;(k) = &int; d³x e<sup>&minus;ik&middot;x</sup>&phi;(x) komponen Fourier konfigurasi medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan operator a(k) pada &Psi;<sub>0</sub>[&phi;] dan buktikan hasilnya nol tepat. Kemudian terapkan a<sup>&dagger;</sup>(k) berturut-turut untuk menurunkan &Psi;<sub>k</sub> dan &Psi;<sub>k<sub>1</sub>k<sub>2</sub></sub>. Rujuk Peskin & Schroeder (1995, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa ketika k<sub>1</sub> = k<sub>2</sub> = k dalam mode diskrit, &Psi;<sub>2</sub>[&phi;] sebanding dengan polinomial Hermite orde dua H<sub>2</sub>(&radic;&omega;<sub>k</sub> q<sub>k</sub>)&Psi;<sub>0</sub>. Latihan: tuliskan ekspresi fungsional untuk keadaan tiga partikel &Psi;<sub>kkk</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan real bebas; konstruksi fungsional interaksi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung polinomial Hermite osilator mekanika kuantum ke ruang Fock QFT.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku kontraksi delta &minus;(2&pi;)³&delta;<sup>(3)</sup>(k<sub>1</sub>+k<sub>2</sub>) ketika membuat keadaan dua partikel agar ortogonal terhadap vakum.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi Spasial Vakum Langsung dari Integral Gaussian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fungsi korelasi waktu-sama &lang;0|&phi;(x)&phi;(y)|0&rang; langsung dari rata-rata statistik distribusi |&Psi;<sub>0</sub>[&phi;]|².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat probabilitas konfigurasi P[&phi;] = |&Psi;<sub>0</sub>[&phi;]|² = |N|² exp(&minus;&int; &phi; K &phi;).</li>
    <li>Identifikasi fungsi korelasi waktu-sama sebagai invers operator: &lang;0|&phi;(x)&phi;(y)|0&rang; = &frac12;K<sup>&minus;1</sup>(x&minus;y).</li>
    <li>Verifikasi kesamaan dengan &int; [d³k/(2&pi;)³] e<sup>ik&middot;(x&minus;y)</sup>/(2&omega;<sub>k</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K<sup>&minus;1</sup>(x&minus;y) fungsi invers operator K = (&minus;&nabla;² + m²)<sup>1/2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas integral Gaussian multivariat &lang;x<sub>i</sub>x<sub>j</sub>&rang; = (2K)<sup>&minus;1</sup><sub>ij</sub> untuk membuktikan &lang;0|&phi;(x)&phi;(y)|0&rang; = &frac12;K<sup>&minus;1</sup>(x&minus;y). Rujuk Schwartz (2014, Bab 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan sifat peluruhan jarak jauh &frac12;K<sup>&minus;1</sup>(r) &sim; exp(&minus;mr)/r<sup>3/2</sup> untuk m &gt; 0 terhadap peluruhan aljabar 1/(4&pi;²r²) untuk m = 0. Latihan: evaluasi korelasi waktu-sama &lang;0|&pi;(x)&pi;(y)|0&rang; = &frac12;K(x&minus;y).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada irisan waktu-sama x<sup>0</sup> = y<sup>0</sup>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsistensi antara representasi Schrödinger (Bab 5) dan operator Wightman (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan invers operator K sebagai 1/(&minus;&nabla;²+m²) alih-alih (&minus;&nabla;²+m²)<sup>&minus;1/2</sup>; pangkat &minus;1/2 berasal dari definisi akar frekuensi &omega;<sub>k</sub>.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan Konseptual dengan Entanglement Spasial Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa sifat non-lokal kernel K(x&minus;y) menyebabkan keterikatan kuantum antar-wilayah ruang yang terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakterfaktoran &Psi;<sub>0</sub>[&phi;] &ne; &Psi;<sub>A</sub>[&phi;<sub>A</sub>]&Psi;<sub>B</sub>[&phi;<sub>B</sub>] akibat suku gradien (&nabla;&phi;)².</li>
    <li>Korelasi spasial waktu-sama non-nol pada jarak r &le; &lambda;<sub>C</sub>.</li>
    <li>Pengantar kualitatif hukum luas (area law) entropi keterikatan vakum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V = A &cup; B partisi ruang tiga dimensi; &rho;<sub>A</sub> = Tr<sub>B</sub>|0&rang;&lang;0| matriks rapat tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan pada kisi 1D dua situs (&phi;<sub>1</sub>, &phi;<sub>2</sub>) yang terkopel oleh suku &frac12;(&phi;<sub>1</sub>&minus;&phi;<sub>2</sub>)² mengapa keadaan dasar Gaussian tidak dapat ditulis sebagai produk &psi;<sub>1</sub>(&phi;<sub>1</sub>)&psi;<sub>2</sub>(&phi;<sub>2</sub>). Rujuk Peskin & Schroeder (1995) untuk bentuk kisi dan diskusi standar entanglement QFT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kovarians &lang;&phi;<sub>1</sub>&phi;<sub>2</sub>&rang; untuk dua osilator terkopel bermassa 1 dan konstanta pegas k = 1. Latihan: jelaskan mengapa batas uv pada pemisah wilayah A dan B membuat entropi keterikatan vakum divergen sebanding dengan luas permukaan &part;A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung entropi entanglement secara analitik (metode replika di luar cakupan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan analisis fungsi korelasi kovarian di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap vakum bebas adalah keadaan produk tanpa keterikatan antar-titik ruang; suku gradien (&nabla;&phi;)² justru mengikat seluruh titik ruang secara kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Fungsi Dua-Titik Kovarian: Wightman, Pauli-Jordan, dan Hadamard</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan secara lengkap seluruh fungsi dua-titik bebas medan skalar Klein-Gordon dan hubungan aljabar antar-masing-masingnya.</p>
  <details>
  <summary><h3>A. Fungsi Dua-Titik Wightman D<sub>+</sub>(x&minus;y) dan Invariansi Poincaré</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan fungsi korelasi tak terurut waktu D<sub>+</sub> dan D<sub>&minus;</sub> serta membuktikan sifat kovariansinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>D<sub>+</sub>(x&minus;y) = &lang;0|&phi;(x)&phi;(y)|0&rang; = &int; [d³k/(2&pi;)³] e<sup>&minus;ik&middot;(x&minus;y)</sup>/(2&omega;<sub>k</sub>).</li>
    <li>D<sub>&minus;</sub>(x&minus;y) = &lang;0|&phi;(y)&phi;(x)|0&rang; = D<sub>+</sub>*(x&minus;y) = D<sub>+</sub>(y&minus;x).</li>
    <li>Bukti bahwa keduanya memenuhi persamaan Klein-Gordon homogen (□ + m²)D<sub>&plusmn;</sub> = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D<sub>+</sub>, D<sub>&minus;</sub> fungsi Wightman frekuensi positif dan negatif; x&minus;y selisih koordinat empat-vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ukuran integrasi ke &int; [d⁴k/(2&pi;)⁴] (2&pi;)&delta;(k²&minus;m²)&theta;(k<sup>0</sup>) e<sup>&minus;ik&middot;(x&minus;y)</sup> untuk memperlihatkan invariansi Lorentz ortokron secara langsung. Rujuk Weinberg (1995, Bab 5.1) dan Wightman (1956).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa sifat konjugasi D<sub>+</sub>(&minus;x) = D<sub>+</sub>*(x) dan evaluasi nilai D<sub>+</sub>(t, 0) untuk m = 0 (hasil &minus;1/[4&pi;²(t &minus; i&epsilon;)²]). Latihan: tunjukkan peranan tanda &minus;i&epsilon; agar D<sub>+</sub> terdefinisi sebagai nilai batas analitik.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ruang-waktu Minkowski datar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan penyusun utama fungsi Pauli-Jordan, Hadamard, dan propagator Feynman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap D<sub>+</sub>(x&minus;y) simetris di bawah x &harr; y; hanya pada interval spacelike D<sub>+</sub>(x&minus;y) = D<sub>+</sub>(y&minus;x).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Komutator Pauli-Jordan i&Delta;(x&minus;y) dan Bukti Nol Spacelike</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan fungsi komutator antisimetris &Delta;(x&minus;y) dan membuktikan sifat kausalitas mikroskopisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>i&Delta;(x&minus;y) = [&phi;(x), &phi;(y)] = D<sub>+</sub>(x&minus;y) &minus; D<sub>&minus;</sub>(x&minus;y).</li>
    <li>Representasi integral &Delta;(x) = &minus;i&int; [d⁴k/(2&pi;)³] &epsilon;(k<sup>0</sup>)&delta;(k²&minus;m²)e<sup>&minus;ik&middot;x</sup>.</li>
    <li>Sifat kunci: &Delta;(x) = 0 untuk x² &lt; 0, &Delta;(0, x) = 0, dan &part;<sub>t</sub>&Delta;(0, x) = &minus;&delta;<sup>(3)</sup>(x).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&epsilon;(k<sup>0</sup>) = sgn(k<sup>0</sup>) fungsi tanda; &Delta;(x) fungsi Pauli-Jordan real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi &Delta;(x) pada waktu sama x<sup>0</sup> = 0 secara eksplisit memakai paritas ganjil &epsilon;(k<sup>0</sup>) untuk mendapatkan &Delta;(0,x) = 0, lalu turunkan terhadap x<sup>0</sup> untuk memulihkan &minus;&delta;<sup>(3)</sup>(x). Rujuk Peskin & Schroeder (1995, Bab 2.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pada limit m = 0 di 3+1D bahwa &Delta;(t, r) = &minus;[1/(2&pi;)]&epsilon;(t)&delta;(t²&minus;r²), yakni hanya hidup tepat di permukaan kerucut cahaya. Latihan: bandingkan dengan limit m &gt; 0 yang memiliki ekor Bessel J<sub>1</sub>(m&radic;(t²&minus;r²)) di dalam kerucut cahaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan skalar bebas; teori interaksi ditangani aksioma Wightman.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa dua pengukuran lokal medan &phi; pada interval spacelike tidak saling mengganggu.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pada 3+1D m &gt; 0, fungsi Pauli-Jordan tidak nol di dalam kerucut cahaya (t² &gt; r²) karena partikel bermassa bergerak lebih lambat dari c.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Hadamard G<sup>(1)</sup>(x&minus;y) (Antikomutator Vakum)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan bagian simetris fungsi dua-titik yang merekam korelasi fluktuasi murni vakum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>G<sup>(1)</sup>(x&minus;y) = &lang;0|&lbrace;&phi;(x), &phi;(y)&rbrace;|0&rang; = D<sub>+</sub>(x&minus;y) + D<sub>&minus;</sub>(x&minus;y).</li>
    <li>Sifat realitas dan simetri G<sup>(1)</sup>(x) = G<sup>(1)</sup>(&minus;x).</li>
    <li>Dekomposisi fundamental D<sub>+</sub> = &frac12;(G<sup>(1)</sup> + i&Delta;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G<sup>(1)</sup> fungsi Hadamard simetris; &lbrace;A, B&rbrace; = AB + BA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa G<sup>(1)</sup>(x) = &int; [d⁴k/(2&pi;)³] &delta;(k²&minus;m²)e<sup>&minus;ik&middot;x</sup> memenuhi persamaan homogen (□ + m²)G<sup>(1)</sup> = 0 dan bernilai tak nol baik di dalam maupun di luar kerucut cahaya. Rujuk Birrell & Davies (konvensi standar fungsi dua-titik) dan Weinberg (1995, Bab 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi G<sup>(1)</sup>(0, r) untuk medan bermassa m dalam fungsi Bessel K<sub>1</sub>(mr). Latihan: pisahkan bagian real dan imajiner dari D<sub>+</sub>(x&minus;y) dalam suku G<sup>(1)</sup> dan &Delta;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondisi Hadamard pada ruang-waktu melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan informasi kausal (&Delta;, independen-keadaan) dari informasi korelasi kuantum (G<sup>(1)</sup>, bergantung-keadaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap antikomutator &lbrace;&phi;(x), &phi;(y)&rbrace; harus nol pada interval spacelike untuk boson; sifat itu hanya berlaku bagi komutator boson.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Antara Fungsi Dua-Titik Homogen dan Fungsi Green Inhomogen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta analitik lengkap yang menghubungkan fungsi homogen (&Delta;, G<sup>(1)</sup>) dengan propagator (G<sub>R</sub>, G<sub>A</sub>, G<sub>F</sub>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator retarded/advanced: G<sub>R</sub> = &theta;(t)&Delta;, G<sub>A</sub> = &minus;&theta;(&minus;t)&Delta;.</li>
    <li>Propagator Feynman: D<sub>F</sub> = &frac12;G<sup>(1)</sup> + &frac12;i&epsilon;(t)&Delta; = &frac12;G<sup>(1)</sup> + &frac12;i(G<sub>R</sub> + G<sub>A</sub>).</li>
    <li>Semua fungsi Green memenuhi (□<sub>x</sub> + m²)G(x&minus;y) = &minus;&delta;<sup>(4)</sup>(x&minus;y) (sesuai konvensi faktor i).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D<sub>F</sub> propagator Feynman; G<sub>R</sub>, G<sub>A</sub> propagator retarded dan advanced.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan identitas &theta;(t)D<sub>+</sub> + &theta;(&minus;t)D<sub>&minus;</sub> = &frac12;(D<sub>+</sub>+D<sub>&minus;</sub>) + &frac12;&epsilon;(t)(D<sub>+</sub>&minus;D<sub>&minus;</sub>) memakai &theta;(t) = &frac12;(1 + &epsilon;(t)). Rujuk Schwartz (2014, Bab 6.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa selisih G<sub>R</sub>(x) &minus; G<sub>A</sub>(x) = &Delta;(x) memenuhi persamaan homogen Klein-Gordon. Latihan: tunjukkan mengapa bagian imajiner propagator Feynman dalam ruang posisi persis bernilai rata-rata G<sub>R</sub> dan G<sub>A</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi faktor i dan tanda minus diperiksa secara eksplisit agar konsisten dengan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan khusus kontur kompleks dan residu propagator pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi faktor i pada definisi D<sub>F</sub> = &lang;0|T&phi;&phi;|0&rang; vs G<sub>F</sub> = &minus;i&lang;0|T&phi;&phi;|0&rang; sehingga menimbulkan salah tanda pada persamaan diferensial.</p>
  </details>
  <details>
  <summary><h3>E. Singularitas Kerucut Cahaya dan Ekspansi Jarak Pendek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perilaku divergen fungsi dua-titik saat (x&minus;y)² &rarr; 0 sebagai asal mula divergensi ultraviolet QFT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi asimtotik Hadamard di dekat x² = 0 pada d = 4 dimensi: G<sup>(1)</sup>(x) &sim; &minus;[1/(2&pi;²x²)] + [m²/(8&pi;²)]ln|m²x²| + berhingga.</li>
    <li>Perbandingan kekuatan singularitas pada d = 2 (logaritmik), d = 3 (1/|x|), dan d = 4 (1/x²).</li>
    <li>Hubungan langsung dengan regularisasi pemisahan titik (point-splitting).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma;(x,y) = &frac12;(x&minus;y)² fungsi dunia Synge (dalam ruang datar); singularitas 1/(x&minus;y)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi deret kecil K<sub>1</sub>(z) &approx; 1/z + (z/2)ln(z/2) pada D<sub>+</sub>(0, r) = [m/(4&pi;²r)]K<sub>1</sub>(mr) untuk menurunkan suku utama 1/(4&pi;²r²) dan suku sub-utama logaritmik. Rujuk Peskin & Schroeder (1995, Bab 2.4 &amp; 18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai suku utama 1/(4&pi;²r²) terhadap suku massa m²/(16&pi;²)ln(mr) pada mr = 0,01. Latihan: tentukan mengapa regularisasi point-splitting wajib mengurangi suku singular universal ini saat menghitung nilai harap &lang;T<sub>&mu;&nu;</sub>&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi produk operator (OPE) umum pada teori interaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa besaran komposit seperti &phi;(x)² memerlukan normal ordering atau pengurangan singularitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa divergensi hanya terjadi saat x = y tepat; dalam metrik Minkowski, fungsi dua-titik divergen di seluruh permukaan kerucut cahaya (x&minus;y)² = 0.</p>
  </details>
  <details>
  <summary><h3>F. Representasi Spektral pada Teori Skalar Umum (Pratinjau Källén-Lehmann)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum batasan eksak unitaritas dan Lorentz pada fungsi dua-titik untuk medan skalar berinteraksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisipan basis lengkap eigenstate P<sup>&mu;</sup> pada &lang;&Omega;|&phi;(x)&phi;(y)|&Omega;&rang;.</li>
    <li>Fungsi spektral &rho;(s) = Z&delta;(s &minus; m²) + &theta;(s &minus; 4m²)&sigma;(s) dengan &rho;(s) &ge; 0.</li>
    <li>Teorema jumlah: &int;<sub>0</sub><sup>&infin;</sup> [ds/(2&pi;)] &rho;(s) = 1 dari komutator waktu-sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&rho;(s) rapat spektral; Z konstanta renormalisasi fungsi gelombang; s = k².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi [&phi;(x,0), &pi;(y,0)] = i&delta;<sup>(3)</sup>(x&minus;y) memakai representasi Källén-Lehmann untuk membuktikan aturan jumlah &int; [ds/(2&pi;)] &rho;(s) = 1 dan ketidaksetaraan 0 &le; Z &le; 1. Rujuk Peskin & Schroeder (1995, Bab 7.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa teori bebas memiliki &sigma;(s) = 0 dan Z = 1. Latihan: jelaskan makna kondisi batas ambang s = (2m)² pada teori &phi;³ versus s = (3m)² pada teori &phi;⁴ ber-simetri Z<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan rumus eksak tanpa melakukan perhitungan loop.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh fungsi dua-titik bebas Bab 6 dengan struktur eksak QFT interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa aturan jumlah &int; &rho;(s) ds/(2&pi;) = 1 mengizinkan Z &gt; 1; kepositifan &sigma;(s) &ge; 0 dalam ruang Hilbert uniter memaksa Z &le; 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Propagator dan Analisis Kontur dalam Bidang Momentum Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan teknis evaluasi integral kontur p<sup>0</sup> untuk seluruh kelas fungsi Green persamaan Klein-Gordon.</p>
  <details>
  <summary><h3>A. Posisi Kutub p<sup>0</sup> = &plusmn;&omega;<sub>p</sub> dan Empat Pilihan Kontur Utama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh cara menghindari dua kutub real pada integral Fourier momentum [&part;² + m²]<sup>&minus;1</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kutub sederhana pada p<sup>0</sup> = +&omega;<sub>p</sub> dan p<sup>0</sup> = &minus;&omega;<sub>p</sub>.</li>
    <li>Kontur Retarded (keduanya di bawah sumbu real), Advanced (keduanya di atas), Feynman (&minus;&omega; di atas, +&omega; di bawah), dan Dyson (kebalikan Feynman).</li>
    <li>Makna teorema residu Cauchy pada x<sup>0</sup> &gt; y<sup>0</sup> dan x<sup>0</sup> &lt; y<sup>0</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>p</sub> = &radic;(p² + m²); &epsilon; &rarr; 0<sup>+</sup> pergeseran kutub infinitesimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan dekomposisi pecahan parsial 1/(p²&minus;m²) = (1/2&omega;<sub>p</sub>)[1/(p<sup>0</sup>&minus;&omega;<sub>p</sub>) &minus; 1/(p<sup>0</sup>+&omega;<sub>p</sub>)] dan terapkan Lemma Jordan untuk menutup kontur di setengah bidang atas atau bawah bergantung tanda t = x<sup>0</sup>&minus;y<sup>0</sup>. Rujuk Schwartz (2014, Bab 6.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi keempat integral residu untuk t &gt; 0 dan t &lt; 0 dalam tabel 4&times;2. Latihan: tunjukkan mengapa penyebut p² &minus; m² + i&epsilon; tepat setara dengan menggeser kutub ke p<sup>0</sup> = &plusmn;(&omega;<sub>p</sub> &minus; i&epsilon;).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontur Schwinger-Keldysh (closed-time path) untuk sistem non-setimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi hubungan Bab 6.D dengan bukti eksplisit bidang kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup kontur di setengah bidang atas saat x<sup>0</sup> &gt; y<sup>0</sup> sehingga eksponensial e<sup>&minus;ip<sup>0</sup>t</sup> meledak ke tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Resep i&epsilon; sebagai Pergeseran Energi atau Peredaman Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar mengapa tanda +i&epsilon; identik dengan memberi sedikit bagian imajiner negatif pada massa m &rarr; m &minus; i&epsilon;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas (m &minus; i&epsilon;)² &approx; m² &minus; i&epsilon;' dengan &epsilon;' = 2m&epsilon; &gt; 0.</li>
    <li>Ekuivalensi dengan peredaman waktu e<sup>&minus;&epsilon;&omega;<sub>p</sub>|t|</sup>.</li>
    <li>Keterkaitan langsung dengan rotasi Wick ke ruang Euclidean p<sub>E</sub>² + m².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p² &minus; (m &minus; i&epsilon;)² = p² &minus; m² + i&epsilon;'; p<sub>E</sub>² = (p<sub>E</sub><sup>0</sup>)² + p².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p<sup>0</sup> = ip<sub>E</sub><sup>0</sup> dan periksa posisi kedua kutub pada bidang kompleks agar rotasi sudut +&pi;/2 tidak pernah menyentuh kutub Feynman. Rujuk Peskin & Schroeder (1995, Bab 2.4 &amp; 9.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa pada ruang Euclidean tidak ada singularitas pada sumbu real p<sub>E</sub><sup>0</sup> karena p<sub>E</sub>² + m² &ge; m² &gt; 0. Latihan: tunjukkan bahwa pada propagator Retarded, rotasi Wick sederhana justru memotong salah satu kutub.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral multiloop Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin transisi mulus ke topik suhu hingga (Bab 12) dan integral fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &epsilon; sebagai parameter massa kecil fisik yang tidak perlu diambil limit &epsilon; &rarr; 0<sup>+</sup> pada akhir perhitungan.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Prinsip Cauchy dan Identitas Sokhotski-Plemelj</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan bagian real (dispersif) dan imajiner (absorptif/on-shell) propagator Feynman dalam ruang momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas 1/(x &plusmn; i&epsilon;) = P(1/x) &mp; i&pi;&delta;(x).</li>
    <li>Penerapan pada D<sub>F</sub>(p) = i/(p²&minus;m²+i&epsilon;) = iP[1/(p²&minus;m²)] + &pi;&delta;(p²&minus;m²).</li>
    <li>Makna fisis suku &pi;&delta;(p²&minus;m²) bagi partikel on-shell (teorema optik/Cutkosky).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P simbol nilai prinsip Cauchy (principal value); &delta;(p²&minus;m²) bagian on-shell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan identitas Sokhotski-Plemelj dengan menguji kedua ruas pada fungsi uji halus f(x) di sekitar x = 0. Terapkan pada i/(p²&minus;m²+i&epsilon;). Rujuk Schwartz (2014, Bab 6 &amp; 24).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa selisih propagator Feynman dan anti-Feynman (Dyson) tepat sama dengan 2&pi;&delta;(p²&minus;m²). Latihan: hitung bagian real dan imajiner D<sub>F</sub>(p) untuk p<sup>0</sup> = 200 MeV, |p| = 100 MeV, m = 140 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu propagator pohon; aturan pemotongan diagram loop (Cutkosky) berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan fondasi teknis untuk memahami hubungan unitaritas dan propagator.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i di depan P[1/(p²&minus;m²)] ketika menuliskan i/(p²&minus;m²+i&epsilon;), sehingga bagian on-shell dan off-shell tertukar.</p>
  </details>
  <details>
  <summary><h3>D. Batas Statis Yukawa: Penurunan Potensial e<sup>&minus;mr</sup>/(4&pi;r)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan propagator Feynman ruang momentum dengan potensial Yukawa antara dua sumber skalar diam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit transfer energi nol p<sup>0</sup> = 0 pada propagator D<sub>F</sub>(p) = &minus;i/(p² + m²).</li>
    <li>Evaluasi transformasi Fourier 3D: &int; [d³p/(2&pi;)³] e<sup>ip&middot;r</sup>/(p² + m²) = e<sup>&minus;mr</sup>/(4&pi;r).</li>
    <li>Limit massa nol m &rarr; 0 memulihkan potensial Coulomb 1/(4&pi;r).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V(r) = &minus;g² e<sup>&minus;mr</sup>/(4&pi;r) potensial Yukawa atraktif; r = |x|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat bola 3D, integrasikan sudut cos&theta;, perluas batas radial ke (&minus;&infin;, &infin;) lalu tutup kontur di setengah bidang atas pada kutub p = +im. Rujuk Peskin & Schroeder (1995, Bab 4.7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jarak jangkauan efektif 1/m (dalam femtometer) untuk pertukaran pion (m = 139,6 MeV) menggunakan &hbar;c &approx; 197,3 MeV&middot;fm. Latihan: jelaskan mengapa pertukaran medan skalar antara dua muatan sejenis bersifat tarik-menarik (berbeda dengan foton vektor yang tolak-menolak).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada batas non-relativistik Born orde pertama; koreksi recoil diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan validasi eksperimental konkret bagi bentuk propagator Klein-Gordon.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan tanda potensial antara pertukaran skalar (tarik-menarik untuk muatan sama) versus vektor (tolak-menolak untuk muatan sama).</p>
  </details>
  <details>
  <summary><h3>E. Sifat Konvolusi dan Komposisi Propagator Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat reproduksi gelombang bebas yang mendasari prinsip Huygens dalam ruang-waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan evolusi &int; d³z [&phi;(z)&harr;&part;<sub>t</sub> D<sub>+</sub>(x&minus;z)] = D<sub>+</sub>(x&minus;y).</li>
    <li>Verifikasi di ruang momentum untuk selisih waktu berturut-turut t<sub>1</sub> &gt; t<sub>2</sub> &gt; t<sub>3</sub>.</li>
    <li>Hubungan dengan aturan rantai ruang posisi pada teori gangguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A&harr;&part;<sub>0</sub>B = A(&part;<sub>0</sub>B) &minus; (&part;<sub>0</sub>A)B turunan dua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi Fourier D<sub>+</sub>(x&minus;z) dan D<sub>+</sub>(z&minus;y) ke dalam integral produk dalam Klein-Gordon pada permukaan waktu tetap z<sup>0</sup> = t<sub>2</sub>. Rujuk Weinberg (1995, Bab 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji identitas konvolusi untuk D<sub>+</sub>(t, x) di 1+1D dengan memilih t<sub>2</sub> = 0. Latihan: jelaskan mengapa pada integral D<sub>F</sub>(x&minus;z)D<sub>F</sub>(z&minus;y) di seluruh ruang-waktu d⁴z muncul pangkat kuadratik [i/(p²&minus;m²+i&epsilon;)]² di ruang momentum.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ruang datar bebas tanpa dinding penghalang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok fungsi Green Bab 6–7 sebelum mengkaji simetri diskrit dan tensor energi-momentum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &int; d⁴z D<sub>F</sub>(x&minus;z)D<sub>F</sub>(z&minus;y) sama dengan D<sub>F</sub>(x&minus;y); yang sama adalah konvolusi permukaan waktu tetap memakai produk dalam KG.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Simetri Diskrit P, C, T dan Representasi Grup Poincaré Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan secara eksak aksi operator transformasi ruang-waktu dan simetri diskrit pada operator medan skalar Klein-Gordon.</p>
  <details>
  <summary><h3>A. Transformasi Poincaré Operator Medan: Translasi dan Transformasi Lorentz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hukum transformasi U(&Lambda;, a)&phi;(x)U<sup>&dagger;</sup>(&Lambda;, a) = &phi;(&Lambda;x + a) dari transformasi operator a(k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi aksi uniter U(&Lambda;)a<sup>&dagger;</sup>(k)U<sup>&dagger;</sup>(&Lambda;) = &radic;(&omega;<sub>&Lambda;k</sub>/&omega;<sub>k</sub>) a<sup>&dagger;</sup>(&Lambda;k).</li>
    <li>Verifikasi transformasi operator medan &phi;(x) dengan menggunakan invariansi ukuran Lorentz d³k/(2&omega;<sub>k</sub>).</li>
    <li>Transformasi vakum invarian: U(&Lambda;, a)|0&rang; = |0&rang;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U(&Lambda;, a) representasi uniter grup Poincaré pada ruang Fock; &Lambda; &isin; SO<sup>+</sup>(1,3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan U(&Lambda;) ke dalam ekspansi mode &phi;(x) dari Bab 3.C lalu lakukan pergantian variabel momentum k' = &Lambda;k. Tunjukkan faktor &radic;(&omega;<sub>&Lambda;k</sub>/&omega;<sub>k</sub>) tepat memastikan kovariansi. Rujuk Weinberg (1995, Bab 5.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa di bawah translasi a<sup>&mu;</sup>, U(I, a) = exp(iP&middot;a) memberikan U(I,a)&phi;(x)U<sup>&dagger;</sup>(I,a) = &phi;(x+a). Latihan: uji invariansi fungsi dua-titik D<sub>+</sub>(&Lambda;x&minus;&Lambda;y) = D<sub>+</sub>(x&minus;y).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada komponen terhubung identitas SO<sup>+</sup>(1,3); transformasi diskrit dibahas di Subbab 8.B–8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar Fock (Bab 3) dengan syarat kovariansi relativistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor &radic;(&omega;<sub>&Lambda;k</sub>/&omega;<sub>k</sub>) ketika memakai konvensi Peskin-Schroeder; tanpa faktor tersebut transformasi &phi;(x) tidak menjadi skalar sejati.</p>
  </details>
  <details>
  <summary><h3>B. Paritas Kuantum P dan Perbedaan Skalar Sejati vs Pseudoskalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun operator uniter paritas &#x1D4AB; dan membedakan paritas intrinsik &eta;<sub>P</sub> = &plusmn;1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi &#x1D4AB;a(k)&#x1D4AB;<sup>&dagger;</sup> = &eta;<sub>P</sub> a(&minus;k) dengan &eta;<sub>P</sub> &isin; {+1, &minus;1}.</li>
    <li>Transformasi operator medan &#x1D4AB;&phi;(t, x)&#x1D4AB;<sup>&dagger;</sup> = &eta;<sub>P</sub> &phi;(t, &minus;x).</li>
    <li>Uji keabsahan suku interaksi &phi;³ (dilarang untuk pseudoskalar) vs &phi;⁴ (diizinkan keduanya).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x1D4AB; operator uniter paritas; &eta;<sub>P</sub> paritas intrinsik partikel skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa transformasi Hamiltonian :H: dan momentum P<sup>i</sup> di bawah &#x1D4AB; untuk membuktikan &#x1D4AB;H&#x1D4AB;<sup>&dagger;</sup> = H dan &#x1D4AB;P&#x1D4AB;<sup>&dagger;</sup> = &minus;P. Rujuk Peskin & Schroeder (1995, Bab 3.6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung paritas total keadaan dua pion netral dengan momentum sudut orbital L: P = (&minus;1)<sup>2</sup>(&minus;1)<sup>L</sup> = (&minus;1)<sup>L</sup>. Latihan: uji invariansi interaksi g&phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub> jika &phi;<sub>1,2</sub> adalah pseudoskalar dan &phi;<sub>3</sub> adalah skalar sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan eksperimental paritas pion via tangkapan deuteron secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan klasifikasi operator diskrit Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua medan ber-spin 0 memiliki paritas intrinsik +1; meson pion &pi;<sup>0,&plusmn;</sup> justru adalah pseudoskalar dengan &eta;<sub>P</sub> = &minus;1.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan Waktu Anti-Uniter T pada Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keharusan sifat anti-uniter operator pembalikan waktu &#x1D4AF; agar spektrum energi tetap non-negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontradiksi jika &#x1D4AF; uniter: &#x1D4AF;H&#x1D4AF;<sup>&dagger;</sup> = &minus;H membalik energi ke negatif.</li>
    <li>Definisi anti-uniter: &#x1D4AF;c|&psi;&rang; = c*&#x1D4AF;|&psi;&rang; dan &lang;&#x1D4AF;&alpha;|&#x1D4AF;&beta;&rang; = &lang;&beta;|&alpha;&rang;.</li>
    <li>Transformasi operator medan &#x1D4AF;&phi;(t, x)&#x1D4AF;<sup>&minus;1</sup> = &eta;<sub>T</sub> &phi;(&minus;t, x) dan &#x1D4AF;a(k)&#x1D4AF;<sup>&minus;1</sup> = &eta;<sub>T</sub> a(&minus;k).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x1D4AF; operator anti-uniter pembalikan waktu; |&eta;<sub>T</sub>| = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan dengan aljabar komutator [&phi;(x,t), &pi;(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y) bahwa penerapan &#x1D4AF; membalik tanda i &rarr; &minus;i di ruas kanan, yang tepat dikompensasi oleh pembalikan tanda &pi; = &part;<sub>t</sub>&phi; &rarr; &minus;&pi; akibat t &rarr; &minus;t. Rujuk Weinberg (1995, Bab 2.6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa transformasi eksponensial e<sup>&minus;ik&middot;x</sup> di bawah &#x1D4AF; (i &rarr; &minus;i, t &rarr; &minus;t, k &rarr; &minus;k) untuk memastikan ekspansi mode &phi; konsisten. Latihan: tunjukkan mengapa operator anti-uniter tetap melestarikan probabilitas transisi |&lang;&#x1D4AF;&alpha;|&#x1D4AF;&beta;&rang;|² = |&lang;&alpha;|&beta;&rang;|².</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada medan skalar tanpa spin (sehingga &#x1D4AF;² = +I).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi trio operator diskrit C, P, dan T pada medan skalar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis &#x1D4AF;&pi;(t,x)&#x1D4AF;<sup>&minus;1</sup> = +&pi;(&minus;t,x); karena &pi; = &part;<sub>t</sub>&phi;, pembalikan waktu membalik tanda momentum konjugat menjadi &minus;&pi;.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Eksplisit Teorema CPT pada Medan Skalar Kompleks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan invariansi penuh Lagrangian dan operator medan skalar kompleks di bawah gabungan &Theta; = &#x1D49E;&#x1D4AB;&#x1D4AF;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi gabungan &Theta;&phi;(x)&Theta;<sup>&minus;1</sup> = &eta;<sub>CPT</sub> &phi;<sup>&dagger;</sup>(&minus;x).</li>
    <li>Aksi pada momentum dan muatan: &Theta;P<sup>&mu;</sup>&Theta;<sup>&minus;1</sup> = P<sup>&mu;</sup> dan &Theta;Q&Theta;<sup>&minus;1</sup> = &minus;Q.</li>
    <li>Kesamaan langsung spektrum massa partikel dan antipartikel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Theta; = &#x1D49E;&#x1D4AB;&#x1D4AF; operator anti-uniter CPT; &eta;<sub>CPT</sub> = &eta;<sub>C</sub>&eta;<sub>P</sub>&eta;<sub>T</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan ketiga aturan transformasi dari Bab 4.D, 8.B, dan 8.C untuk menguji &#x2112;(&phi;, &part;<sub>&mu;</sub>&phi;) = |&part;<sub>&mu;</sub>&phi;|² &minus; m²|&phi;|² di bawah &Theta;. Rujuk Schwartz (2014, Bab 11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah suku interaksi g&phi;³ + g*&phi;*³ dengan kopling kompleks g melanggar C, T, atau CP secara terpisah namun tetap invarian di bawah CPT. Latihan: buktikan bahwa &Theta;D<sub>F</sub>(x)&Theta;<sup>&minus;1</sup> = D<sub>F</sub>*(&minus;x).</p>
  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk medan skalar; pembuktian umum untuk seluruh spin tidak diulas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh simetri diskrit dalam satu hukum fundamental.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &Theta; membalik tanda empat-momentum P<sup>&mu;</sup>; karena baik P maupun T membalik p spasial dan &Theta; anti-uniter, seluruh empat komponen P<sup>&mu;</sup> tetap positif dan invarian.</p>
  </details>
  <details>
  <summary><h3>E. Aljabar Poincaré Ruang Fock: Komutator P<sup>&mu;</sup> dan M<sup>&mu;&nu;</sup></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan generator translasi dan Lorentz yang dibangun dari operator medan memenuhi aljabar Lie Poincaré eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi P<sup>&mu;</sup> = &int; d³x :T<sup>0&mu;</sup>: dan M<sup>&mu;&nu;</sup> = &int; d³x :(x<sup>&mu;</sup>T<sup>0&nu;</sup> &minus; x<sup>&nu;</sup>T<sup>0&mu;</sup>):.</li>
    <li>Verifikasi komutator [P<sup>&mu;</sup>, P<sup>&nu;</sup>] = 0 dan [M<sup>&mu;&nu;</sup>, P<sup>&rho;</sup>] = i(g<sup>&nu;&rho;</sup>P<sup>&mu;</sup> &minus; g<sup>&mu;&rho;</sup>P<sup>&nu;</sup>).</li>
    <li>Bukti bahwa operator boost K<sub>i</sub> = M<sub>0i</sub> tidak memiliki masalah ordering pada medan skalar bebas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M<sup>&mu;&nu;</sup> enam generator Lorentz; K<sub>i</sub> = M<sub>0i</sub> tiga generator boost; J<sub>i</sub> = &frac12;&epsilon;<sub>ijk</sub>M<sub>jk</sub> tiga generator rotasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komutator [J<sub>3</sub>, P<sub>1</sub>] = iP<sub>2</sub> dan [K<sub>3</sub>, H] = &minus;iP<sub>3</sub> memakai relasi komutator waktu-sama [&phi;, &pi;] = i&delta;<sup>(3)</sup>. Rujuk Weinberg (1995, Bab 2.4 &amp; 7.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa K<sub>i</sub>(t) = &int; d³x x<sub>i</sub> :&#x210B;(x): &minus; tP<sub>i</sub> bersifat konstan dalam waktu (dK<sub>i</sub>/dt = 0) dengan menghitung &part;<sub>t</sub>K<sub>i</sub> + i[H, K<sub>i</sub>]. Latihan: periksa apakah operator boost K<sub>i</sub> tetap terdefinisi saat konstanta energi titik-nol tidak dikurangkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar diverifikasi secara langsung untuk medan bebas; dalam teori interaksi K<sub>i</sub> memuat suku V(&phi;).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan analisis rinci tensor energi-momentum di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa suku &minus;tP<sub>i</sub> saat memeriksa kekekalan generator boost K<sub>i</sub> pada waktu t &ne; 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tensor Energi-Momentum dan Perbaikan Belinfante-Callan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur tensor energi-momentum medan skalar, jejak konformal, serta modifikasi suku perbaikan untuk teori bermassa nol.</p>
  <details>
  <summary><h3>A. Tensor Energi-Momentum Kanonik Medan Skalar Real dan Kompleks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan seluruh komponen T<sup>&mu;&nu;</sup> kanonik dan menguji kesimetrisannya terhadap pertukaran indeks &mu; &harr; &nu;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T<sup>&mu;&nu;</sup> = (&part;<sup>&mu;</sup>&phi;)(&part;<sup>&nu;</sup>&phi;) &minus; g<sup>&mu;&nu;</sup>&#x2112; untuk medan real.</li>
    <li>Kelebihan medan skalar: tensor kanonik otomatis simetris tanpa memerlukan perbaikan Belinfante untuk konservasi momentum sudut.</li>
    <li>Komponen T<sup>00</sup> (rapat energi), T<sup>0i</sup> (fluks energi/rapat momentum), dan T<sup>ij</sup> (tensor tegangan Maxwell skalar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sup>&mu;&nu;</sup> tensor energi-momentum simetris; &sigma;<sub>ij</sub> = T<sub>ij</sub> tegangan spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &part;<sub>&mu;</sub>T<sup>&mu;&nu;</sup> secara langsung memakai (□ + m²)&phi; = 0 dan verifikasi bahwa T<sup>0i</sup> = &minus;&pi;&part;<sup>i</sup>&phi; sama dengan rapat momentum P<sup>i</sup>. Rujuk Peskin & Schroeder (1995, Bab 2.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi tekanan isotropik P = &frac13;&lang;T<sup>ii</sup>&rang; untuk gas foton-skalar tak bermassa dan tunjukkan persamaan keadaan P = &rho;/3. Latihan: hitung seluruh komponen T<sup>&mu;&nu;</sup> untuk gelombang bidang tunggal &phi; = A cos(k&middot;x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan suku gravitasi metrik melengkung; tinjauan T<sub>&mu;&nu;</sub> Hilbert disajikan singkat pada Subbab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2.B dengan komponen tegangan spasial yang diperlukan untuk gaya Casimir (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus metrik pada komponen kontravarian T<sup>0i</sup> = &minus;&phi;&#775;&part;<sub>i</sub>&phi; versus T<sub>0i</sub> = +&phi;&#775;&part;<sub>i</sub>&phi;.</p>
  </details>
  <details>
  <summary><h3>B. Tensor Energi-Momentum Hilbert dari Variasi Metrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan definisi geometris T<sub>&mu;&nu;</sub> = (2/&radic;&minus;g) &delta;S/&delta;g<sup>&mu;&nu;</sup> yang otomatis simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan determinan &delta;&radic;(&minus;g) = &minus;&frac12;&radic;(&minus;g) g<sub>&mu;&nu;</sub>&delta;g<sup>&mu;&nu;</sup>.</li>
    <li>Variasi aksi skalar terhadap g<sup>&mu;&nu;</sup> lalu mengambil batas datar g<sub>&mu;&nu;</sub> = &eta;<sub>&mu;&nu;</sub>.</li>
    <li>Kesamaan penuh antara T<sup>&mu;&nu;</sup> Hilbert dan T<sup>&mu;&nu;</sup> kanonik bagi medan skalar berkopling minimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g<sup>&mu;&nu;</sup> metrik umum; &radic;(&minus;g) faktor volume kovarian; &eta;<sub>&mu;&nu;</sub> metrik Minkowski datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan variasi &delta;(&radic;&minus;g [&frac12;g<sup>&alpha;&beta;</sup>&part;<sub>&alpha;</sub>&phi;&part;<sub>&beta;</sub>&phi; &minus; &frac12;m²&phi;²]) terhadap &delta;g<sup>&mu;&nu;</sup> untuk memperoleh kembali T<sub>&mu;&nu;</sub> = &part;<sub>&mu;</sub>&phi;&part;<sub>&nu;</sub>&phi; &minus; g<sub>&mu;&nu;</sub>&#x2112;. Rujuk Weinberg (1995, Bab 7.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa pada medan skalar berkopling kurvatur non-minimal &minus;&frac12;&xi;R&phi;², suku tambahan muncul pada T<sub>&mu;&nu;</sub> bahkan ketika batas ruang datar R &rarr; 0 diambil. Latihan: periksa jejak T<sup>&mu;</sup><sub>&mu;</sub> untuk &xi; = 0 pada d = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai jembatan definisi; tidak menyelesaikan persamaan Einstein.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis jejak konformal Callan-Coleman-Jackiw pada Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor &minus;&frac12; pada variasi &delta;&radic;(&minus;g) sehingga suku g<sub>&mu;&nu;</sub>&#x2112; memiliki tanda salah.</p>
  </details>
  <details>
  <summary><h3>C. Tensor Perbaikan Callan-Coleman-Jackiw dan Jejak Konformal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menambahkan divergensi total tak bermassa yang melestarikan kekekalan sekaligus membuat jejak T<sup>&mu;</sup><sub>&mu;</sub> lenyap pada m = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi T&#771;<sup>&mu;&nu;</sup> = T<sup>&mu;&nu;</sup> + &xi;<sub>c</sub>(g<sup>&mu;&nu;</sup>□ &minus; &part;<sup>&mu;</sup>&part;<sup>&nu;</sup>)&phi;².</li>
    <li>Bukti konservasi otomatis &part;<sub>&mu;</sub>(g<sup>&mu;&nu;</sup>□ &minus; &part;<sup>&mu;</sup>&part;<sup>&nu;</sup>)&phi;² &equiv; 0.</li>
    <li>Nilai parameter &xi;<sub>c</sub> = (d&minus;2)/[4(d&minus;1)] (= 1/6 pada d = 4) membuat T&#771;<sup>&mu;</sup><sub>&mu;</sub> = m²&phi;².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&xi;<sub>c</sub> = 1/6 (d = 4) parameter perbaikan konformal; T<sup>&mu;</sup><sub>&mu;</sub> jejak tensor energi-momentum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi T<sup>&mu;</sup><sub>&mu;</sub> untuk tensor kanonik di d = 4: T<sup>&mu;</sup><sub>&mu;</sub> = &minus;(&part;&phi;)² + 2m²&phi;² &ne; 0 saat m = 0. Kemudian tambahkan suku perbaikan &xi;<sub>c</sub>(3□)&phi;² dan pakai (□+m²)&phi; = 0 untuk membuktikan pembatalan suku (&part;&phi;)². Rujuk Schwartz (2014, Bab 3 &amp; 15) serta Weinberg (1995, Bab 7.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa &int; d³x T&#771;<sup>0&nu;</sup> sama persis dengan P<sup>&nu;</sup> kanonik selama medan meluruh cepat di tak hingga spasial. Latihan: hitung &xi;<sub>c</sub> untuk d = 2, d = 3, dan d = 6 dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan klasik dan nilai harap ter-renormalisasi bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.E (simetri konformal m = 0) dengan konstruksi tensor energi-momentum yang tepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan suku divergensi total mengubah energi total P<sup>0</sup>; suku batas itu hanya mengubah rapat energi lokal tanpa menggeser muatan global.</p>
  </details>
  <details>
  <summary><h3>D. Operator :T<sup>&mu;&nu;</sup>: dan Fluktuasi Kuantum Rapat Energi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rapat energi kuantum lokal :T<sup>00</sup>(x): dapat bernilai negatif secara lokal meski energi total H selalu positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa untuk superposisi |&psi;&rang; = &alpha;|0&rang; + &beta;|2k&rang;, nilai harap &lang;&psi;|:T<sup>00</sup>(x):|&psi;&rang; berosilasi negatif di sebagian ruang-waktu.</li>
    <li>Batas energi negatif rata-rata oleh ketidaksamaan kuantum (quantum energy inequalities).</li>
    <li>Ketiadaan kontradiksi dengan syarat :H: = &int; d³x :T<sup>00</sup>(x): &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|&psi;&rang; = &alpha;|0&rang; + &beta;|2k&rang; superposisi vakum dan keadaan dua partikel; :T<sup>00</sup>(x): operator rapat energi lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi elemen matriks &lang;0|:T<sup>00</sup>(x):|2k&rang; memakai ekspansi mode Bab 3.C untuk menampilkan suku interferensi cos(2k&middot;x). Tunjukkan bahwa untuk fase relatif yang sesuai, &lang;&psi;|:T<sup>00</sup>(x):|&psi;&rang; bernilai negatif di titik tertentu. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 2, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan mode diskrit |&psi;&rang; = cos&theta;|0&rang; + sin&theta;|2k&rang; (dengan m = 0), tentukan sudut &theta; yang meminimalkan &lang;:T<sup>00</sup>(0):&rang;. Latihan: buktikan bahwa integral ruang &int; d³x &lang;&psi;|:T<sup>00</sup>(x):|&psi;&rang; tetap sama dengan 2&omega;<sub>k</sub>sin²&theta; &ge; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi lubang cacing atau ketidaksamaan energi kuantum Ford secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan salah tafsir klasik bahwa kondisi energi lemah (WEC) selalu berlaku titik-demi-titik pada QFT.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa rapat energi negatif lokal berarti Hamiltonian total tidak terbatas ke bawah; itu hanyalah efek interferensi kuantum.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ekspektasi Tegangan Tekanan pada Keadaan Fock Banyak Partikel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara kerapatan energi &epsilon; dan tekanan P untuk gas boson skalar ideal pada momentum tajam maupun distribusi isotropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi &lang;k|:T<sup>00</sup>(0):|k&rang; = 2&omega;<sub>k</sub>² dan &lang;k|:T<sup>ii</sup>(0):|k&rang; = 2k² (dalam normalisasi kovarian).</li>
    <li>Rasio tekanan-energi w = P/&epsilon; = k²/(3&omega;<sub>k</sub>²).</li>
    <li>Batas ultrarelativistik (w &rarr; 1/3) dan non-relativistik (w &rarr; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w = P/&epsilon; parameter persamaan keadaan; &epsilon; kerapatan energi; P tekanan isotropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan normalisasi Lorentz |k&rang; = &radic;(2&omega;<sub>k</sub>)a<sup>&dagger;</sup>(k)|0&rang; untuk mengevaluasi &lang;k|:(&part;<sub>t</sub>&phi;)² + (&nabla;&phi;)² + m²&phi;²:|k&rang;/2. Rujuk Weinberg (1995, Bab 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung parameter w untuk partikel pion (m = 139,6 MeV) yang bergerak dengan momentum rata-rata k = 100 MeV dan k = 1 GeV. Latihan: tunjukkan bagaimana w &rarr; &minus;1 terjadi hanya ketika suku potensial V(&phi;<sub>0</sub>) mendominasi suku kinetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada keadaan bebas; tidak membahas fluida interaksi kosmologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung bagi tekanan vakum Casimir (Bab 11) dan gas termal (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor normalisasi volume atau faktor 2&omega;<sub>k</sub> ketika menafsirkan elemen matriks &lang;k|:T<sup>00</sup>:|k&rang; sebagai energi satu partikel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Medan Skalar dalam Kondisi Batas dan Efek Casimir Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantisasi medan Klein-Gordon di ruang berbatas dengan berbagai syarat batas fisik (Dirichlet, Neumann, Robin, periodik) serta menghitung energi Casimir.</p>
  <details>
  <summary><h3>A. Syarat Batas Dirichlet, Neumann, dan Robin pada Interval [0, L]</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan spektrum nilai eigen momentum k<sub>n</sub> untuk keempat jenis syarat batas standar pada 1+1 dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dirichlet (&phi;(0) = &phi;(L) = 0): k<sub>n</sub> = n&pi;/L (n = 1, 2, &hellip;).</li>
    <li>Neumann (&part;<sub>x</sub>&phi;(0) = &part;<sub>x</sub>&phi;(L) = 0): k<sub>n</sub> = n&pi;/L (n = 0, 1, 2, &hellip;).</li>
    <li>Periodik (&phi;(0) = &phi;(L)): k<sub>n</sub> = 2n&pi;/L dan campuran Dirichlet-Neumann: k<sub>n</sub> = (n + &frac12;)&pi;/L.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L panjang rongga; k<sub>n</sub> momentum diskrit; &chi;<sub>n</sub>(x) fungsi eigen spasial ortonormal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan Sturm-Liouville &minus;&chi;''(x) = k²&chi;(x) untuk masing-masing syarat batas dan tulis ekspansi mode operator &phi;(x,t) = &Sigma;<sub>n</sub> (2&omega;<sub>n</sub>)<sup>&minus;1/2</sup> [a<sub>n</sub>&chi;<sub>n</sub>(x)e<sup>&minus;i&omega;<sub>n</sub>t</sup> + a<sub>n</sub><sup>&dagger;</sup>&chi;<sub>n</sub>*(x)e<sup>+i&omega;<sub>n</sub>t</sup>]. Rujuk Schwartz (2014, Bab 15.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa ortonormalitas &int;<sub>0</sub><sup>L</sup> dx &chi;<sub>n</sub>(x)&chi;<sub>m</sub>(x) = &delta;<sub>nm</sub> untuk mode Dirichlet &radic;(2/L)sin(n&pi;x/L). Latihan: verifikasi apakah syarat batas campuran Dirichlet di x = 0 dan Neumann di x = L menghasilkan energi Casimir positif (tolak-menolak).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada geometri sejajar datar satu dimensi; rongga silinder/bola tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kuantisasi kotak periodik (Bab 2.E) ke geometri berbatas fisis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan mode nol n = 0 pada syarat batas Neumann ketika m &gt; 0; mode tersebut memberikan kontribusi nyata bagi energi vakum.</p>
  </details>
  <details>
  <summary><h3>B. Energi Casimir Skalar 1+1D Tak Bermassa: Menarik vs Menolak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi vakum hingga untuk keempat syarat batas dan menjelaskan munculnya gaya tolak pada batas campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dirichlet dan Neumann: E<sub>Cas</sub> = &minus;&pi;/(24L) (tarik-menarik).</li>
    <li>Periodik: E<sub>Cas</sub> = &minus;&pi;/(6L) (tarik-menarik, empat kali lebih kuat).</li>
    <li>Campuran (Dirichlet-Neumann): E<sub>Cas</sub> = +&pi;/(48L) (tolak-menolak).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&zeta;(&minus;1) = &minus;1/12; &zeta;(&minus;1, &frac12;) = +1/24 fungsi zeta Hurwitz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan regularisasi pemotong eksponensial e<sup>&minus;&alpha;k<sub>n</sub></sup> (atau fungsi zeta Hurwitz &Sigma;<sub>n=0</sub><sup>&infin;</sup>(n+&frac12;)e<sup>&minus;&epsilon;(n+&frac12;)</sup> = 1/&epsilon;² + 1/24) untuk mengekstrak suku hingga E<sub>Cas</sub>(L). Rujuk Schwartz (2014, Bab 15.2 &amp; 15.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nisbah gaya Casimir antara batas periodik, Dirichlet, dan campuran pada jarak L yang sama. Latihan: tunjukkan mengapa penggandaan jumlah mode periodik e<sup>&plusmn;2&pi;inx/L</sup> menghasilkan faktor 4 dibanding Dirichlet.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus bermassa m &gt; 0 dibahas terpisah di Subbab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan bahwa tanda gaya Casimir bergantung langsung pada geometri dan jenis syarat batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh efek Casimir selalu bersifat tarik-menarik; batas campuran D-N untuk medan skalar menghasilkan gaya tolak.</p>
  </details>
  <details>
  <summary><h3>C. Efek Massa m &gt; 0: Peluruhan Eksponensial Energi Casimir</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa massa medan skalar meredam gaya Casimir secara eksponensial ketika jarak pelat melebihi panjang gelombang Compton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi vakum E<sub>0</sub>(L) = &frac12;&Sigma;<sub>n=1</sub><sup>&infin;</sup> &radic;((n&pi;/L)² + m²).</li>
    <li>Evaluasi analitik memakai rumus penjumlahan Poisson atau fungsi Bessel K<sub>1</sub>.</li>
    <li>Perilaku asimtotik mL &gg; 1: E<sub>Cas</sub>(L) &sim; &minus;[&radic;(m)/(2&radic;(&pi;L))] e<sup>&minus;2mL</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>mL parameter tak berdimensi massa kali jarak rongga; K<sub>1</sub>(2nmL) fungsi Bessel termodifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus penjumlahan Poisson pada jumlah mode n untuk memisahkan suku volume bulk dari suku interaksi ber-eksponensial e<sup>&minus;2nmL</sup>. Rujuk Weinberg (1995) dan Schwartz (2014, Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan gaya Casimir skalar tak bermassa terhadap skalar bermassa pion (m = 139,6 MeV) pada jarak L = 10 fm (mL &approx; 7,1). Latihan: hitung pada jarak L berapa faktor e<sup>&minus;2mL</sup> meredam gaya sebesar 10<sup>&minus;6</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan koreksi suhu hingga pada rongga bermassa (dibatasi T = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan analisis massa (Bab 1) dengan metode regularisasi rongga (Bab 10.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendekatan deret Taylor langsung di sekitar m = 0 untuk memprediksi perilaku pada mL &gg; 1; efek massa bersifat non-analitik eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Energi Casimir Medan Skalar 3+1 Dimensi di Antara Dua Pelat Sejajar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rapat energi per satuan luas E/A = &minus;&pi;²/(1440 L³) bagi satu medan skalar real tak bermassa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode k = (k<sub>x</sub>, k<sub>y</sub>, n&pi;/L) dengan syarat batas Dirichlet pada z = 0, L.</li>
    <li>Integral polar transversal d²k<sub>&perp;</sub>/(2&pi;)² digabung Euler-Maclaurin orde keempat.</li>
    <li>Perbandingan langsung: tepat setengah dari efek Casimir elektromagnetik (satu polarisasi vs dua).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E/A energi Casimir per luas; P = &minus;&pi;²/(480 L⁴) tekanan Casimir skalar real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan substitusi u = k<sub>&perp;</sub>² + k<sub>z</sub>² pada integral energi lalu terapkan regularisasi dimensional atau Euler-Maclaurin dengan B<sub>4</sub> = &minus;1/30. Rujuk Schwartz (2014, Bab 15.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung tekanan Casimir skalar (dalam Pa) pada L = 1 &mu;m dan bandingkan dengan nilai elektromagnetik (~1,3 mPa). Latihan: tentukan nilai E/A untuk medan skalar kompleks bermassa nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada T = 0 dan pelat ideal tak berketebalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara transparan antara efek skalar teoretis dan pengukuran laboratorium foton.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa satu medan skalar real hanya memiliki 1 derajat kebebasan (bukan 2 seperti foton) sehingga hasil per luas bernilai setengahnya.</p>
  </details>
  <details>
  <summary><h3>E. Metode Regularisasi Fungsi Zeta untuk Rongga Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan teknik regularisasi analitik fungsi zeta Riemann sebagai alternatif elegan dari pemotong UV eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi energi zeta: E<sub>&zeta;</sub>(s) = &frac12;&mu;<sup>2s</sup> &Sigma;<sub>n</sub> &omega;<sub>n</sub><sup>1&minus;2s</sup>.</li>
    <li>Kelanjutan analitik dari Re(s) &gt; (d+1)/2 ke titik fisik s = 0.</li>
    <li>Pembuktian E<sub>&zeta;</sub>(0) = &minus;&pi;/(24L) memakai &zeta;(&minus;1) = &minus;1/12 di 1+1D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu; skala massa sembarang; &zeta;(z) = &Sigma;<sub>n=1</sub><sup>&infin;</sup> n<sup>&minus;z</sup> fungsi zeta Riemann.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &omega;<sub>n</sub> = n&pi;/L ke E<sub>&zeta;</sub>(s) = &frac12;&mu;<sup>2s</sup>(&pi;/L)<sup>1&minus;2s</sup>&zeta;(2s&minus;1). Ambil kelanjutan analitik pada s = 0 dengan memanfaatkan nilai klasik &zeta;(&minus;1) = &minus;1/12. Rujuk Elizalde (teknik standar zeta) dan Schwartz (2014, Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan persamaan refleksi fungsi zeta &zeta;(1&minus;z) = 2(2&pi;)<sup>&minus;z</sup>cos(&pi;z/2)&Gamma;(z)&zeta;(z) pada z = 2 untuk membuktikan &zeta;(&minus;1) = &minus;1/12 dari &zeta;(2) = &pi;²/6. Latihan: evaluasi &zeta;(&minus;3) = 1/120 untuk kasus 3+1D.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengilustrasikan regularisasi zeta tanpa membahas anomali konformal residu kutub s = 0 pada geometri melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan membandingkan metode regulator eksponensial dan kelanjutan analitik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap regularisasi fungsi zeta bekerja otomatis pada setiap geometri tanpa memeriksa apakah ada kutub di s = 0 (koefisien heat-kernel a<sub>d/2</sub>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Medan Skalar pada Suhu Hingga: Formalisme Matsubara dan KMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan medan Klein-Gordon bebas dalam kesetimbangan termal pada suhu T = 1/&beta; menggunakan baik operator jejak rapat maupun waktu imajiner periodik.</p>
  <details>
  <summary><h3>A. Operator Rapat Termal &rho; = Z<sup>&minus;1</sup>e<sup>&minus;&beta;H</sup> dan Fungsi Distribusi Bosonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai harap termal operator bilangan okupasi &lang;a<sup>&dagger;</sup>(k)a(q)&rang;<sub>&beta;</sub> langsung dari jejak ruang Fock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi partisi Z = Tr(e<sup>&minus;&beta;H</sup>) = &Pi;<sub>k</sub> [1 &minus; e<sup>&minus;&beta;&omega;<sub>k</sub></sup>]<sup>&minus;1</sup>.</li>
    <li>Nilai harap termal &lang;a<sup>&dagger;</sup>(k)a(q)&rang;<sub>&beta;</sub> = n<sub>B</sub>(&omega;<sub>k</sub>)(2&pi;)³&delta;<sup>(3)</sup>(k&minus;q).</li>
    <li>Distribusi Bose-Einstein n<sub>B</sub>(&omega;) = 1/[exp(&beta;&omega;) &minus; 1].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&beta; = 1/(k<sub>B</sub>T) suhu terbalik; Z fungsi partisi; n<sub>B</sub>(&omega;) bilangan okupasi termal rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi deret geometri Tr<sub>k</sub>(e<sup>&minus;&beta;&omega;N</sup>) = &Sigma;<sub>n=0</sub><sup>&infin;</sup> e<sup>&minus;&beta;&omega;n</sup> = 1/(1&minus;e<sup>&minus;&beta;&omega;</sup>) untuk satu mode diskrit. Gunakan &lang;N&rang; = &minus;&part;(ln Z)/&part;(&beta;&omega;) untuk memulihkan n<sub>B</sub>(&omega;). Rujuk Kapusta & Gale (pendekatan QFT termal) dan Weinberg (1995) untuk sifat jejak Fock.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung &lang;a(k)a<sup>&dagger;</sup>(k)&rang;<sub>&beta;</sub> = 1 + n<sub>B</sub>(&omega;<sub>k</sub>) dan tafsirkan suku 1 (emisi spontan/vakum) plus n<sub>B</sub> (emisi terinduksi termal). Latihan: evaluasi tekanan termal P(T) = (&pi;²/90)T⁴ untuk satu medan skalar real tak bermassa.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kesetimbangan termal global medan bebas tanpa interaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ruang Fock T = 0 (Bab 3) ke keadaan campuran statistik T &gt; 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor emisi terinduksi n<sub>B</sub> saat menghitung &lang;a a<sup>&dagger;</sup>&rang;<sub>&beta;</sub> atau memakai tanda +1 penyebut milik fermion.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Periodisitas KMS (Kubo-Martin-Schwinger) untuk Fungsi Dua-Titik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat periodik fungsi korelasi termal pada arah waktu imajiner dengan periode &beta;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi D<sub>+</sub><sup>&beta;</sup>(t, x) = Tr(&rho; &phi;(t, x)&phi;(0, 0)).</li>
    <li>Sifat siklik jejak Tr(e<sup>&minus;&beta;H</sup>&phi;(t)&phi;(0)) = Tr(&phi;(0)e<sup>&minus;&beta;H</sup>&phi;(t)).</li>
    <li>Identitas KMS: D<sub>+</sub><sup>&beta;</sup>(t &minus; i&beta;, x) = D<sub>&minus;</sub><sup>&beta;</sup>(t, x).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&rho; = e<sup>&minus;&beta;H</sup>/Z; t &minus; i&beta; pergeseran waktu imajiner; D<sub>+</sub><sup>&beta;</sup> korelator termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan evolusi Heisenberg e<sup>&beta;H</sup>&phi;(t)e<sup>&minus;&beta;H</sup> = &phi;(t &minus; i&beta;) dan sifat siklik jejak Tr(AB) = Tr(BA) untuk menurunkan D<sub>+</sub><sup>&beta;</sup>(t&minus;i&beta;, x) = D<sub>&minus;</sub><sup>&beta;</sup>(t, x). Rujuk Bellac (QFT termal standar) dan Schwartz (2014) untuk analogi Euclidean.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji identitas KMS secara langsung pada korelator satu osilator harmonik bebas. Latihan: buktikan bahwa untuk medan termal pun, komutator [&phi;(x), &phi;(y)] tetap independen-suhu dan nol pada interval spacelike.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sistem dalam kesetimbangan termal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar asal mula frekuensi Matsubara diskrit di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu T &gt; 0 merusak kausalitas mikroskopis; relasi komutator [&phi;(x), &phi;(y)] adalah c-number sehingga jejak termalnya identik dengan nilai vakum.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Matsubara Bosonik &omega;<sub>n</sub> = 2&pi;nT dan Propagator Euclidean</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan syarat periodisitas KMS ke ekspansi deret Fourier waktu imajiner &tau; &isin; [0, &beta;].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian waktu imajiner t = &minus;i&tau; dengan syarat batas periodik &phi;(&tau; + &beta;, x) = +&phi;(&tau;, x).</li>
    <li>Frekuensi Matsubara bosonik: &omega;<sub>n</sub> = 2&pi;n/&beta; = 2&pi;nT (n &isin; &#x2124;).</li>
    <li>Propagator termal Euclidean: &Delta;<sub>E</sub>(&omega;<sub>n</sub>, k) = 1/(&omega;<sub>n</sub>² + k² + m²).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&tau; &isin; [0, &beta;] waktu imajiner; &omega;<sub>n</sub> = 2&pi;nT frekuensi Matsubara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan deret Fourier &phi;(&tau;, x) = T&Sigma;<sub>n=&minus;&infin;</sub><sup>&infin;</sup> &int; [d³k/(2&pi;)³] e<sup>i(&omega;<sub>n</sub>&tau;+k&middot;x)</sup> &phi;&#771;<sub>n</sub>(k) ke dalam aksi Euclidean S<sub>E</sub> = &int;<sub>0</sub><sup>&beta;</sup> d&tau; &int; d³x [&frac12;(&part;<sub>&tau;</sub>&phi;)² + &frac12;(&nabla;&phi;)² + &frac12;m²&phi;²]. Rujuk Kapusta & Gale dan Peskin & Schroeder (1995, Bab 9.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa ketika T &rarr; 0 (&beta; &rarr; &infin;), penjumlahan T&Sigma;<sub>n</sub> berubah mulus menjadi integral kontinu &int; dk<sub>E</sub><sup>0</sup>/(2&pi;). Latihan: hitung nilai &lang;&phi;(0)²&rang;<sub>T</sub> &minus; &lang;&phi;(0)²&rang;<sub>0</sub> pada limit suhu tinggi T &gg; m (hasil T²/12).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontur real-time (Schwinger-Keldysh) atau viskositas plasma.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rotasi Wick langsung dengan mekanika statistik kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan frekuensi ganjil (2n+1)&pi;T untuk medan skalar; frekuensi ganjil khusus untuk fermion (antiperiodik).</p>
  </details>
  <details>
  <summary><h3>D. Energi Bebas Helmholtz dan Pergeseran Termal &lang;&phi;²&rang;<sub>T</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi energi bebas per satuan volume dan fluktuasi medan termal &lang;&phi;²&rang;<sub>T</sub> pada limit suhu tinggi maupun rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat energi bebas f(T) = &frac12;&int; [d³k/(2&pi;)³] &omega;<sub>k</sub> + T&int; [d³k/(2&pi;)³] ln(1 &minus; e<sup>&minus;&beta;&omega;<sub>k</sub></sup>).</li>
    <li>Pemisahan otomatis bagian vakum (T = 0) dan bagian termal berhingga (bebas divergensi UV).</li>
    <li>Ekspansi suhu tinggi: &lang;&phi;²&rang;<sub>T,fin</sub> = T²/12 &minus; mT/(4&pi;) + O(m²ln(m/T)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(T) = F/V rapat energi bebas; s = &minus;&part;f/&part;T rapat entropi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan integral standar &int;<sub>0</sub><sup>&infin;</sup> [u²du/(e<sup>u</sup>&minus;1)] = 2&zeta;(3) dan &int;<sub>0</sub><sup>&infin;</sup> [u³du/(e<sup>u</sup>&minus;1)] = &pi;⁴/15 untuk mengevaluasi tekanan P(T) = &minus;f(T) pada m = 0. Rujuk Kapusta, J. I., &amp; Gale, C. (2006, Finite-Temperature Field Theory, Cambridge University Press, ISBN 978-0-521-82082-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rapat energi &epsilon;(T) = (&pi;²/30)T⁴ dan rapat entropi s(T) = (2&pi;²/45)T³ pada suhu T = 100 MeV dalam satuan MeV⁴ dan MeV³. Latihan: taksir massa efektif termal m<sub>eff</sub>² = m² + &lambda;T²/24 pada interaksi &lambda;&phi;⁴ orde pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi massa efektif termal hanya berupa taksiran tadpole kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa simetri yang pecah spontan dapat dipulihkan pada suhu tinggi di alam semesta awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan normal ordering ulang bergantung-suhu lalu membuang bagian termal; bagian termal bebas UV dan menentukan seluruh termodinamika fisik.</p>
  </details>
  <details>
  <summary><h3>E. Efek Suhu Tinggi pada Rongga Casimir Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kompetisi antara skala rongga L dan panjang gelombang termal &beta; = 1/T pada pelat sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas kuantum (LT &ll; 1): gaya tarik Casimir &minus;&pi;²/(480 L⁴) mendominasi.</li>
    <li>Batas klasik/termal (LT &gg; 1): kontribusi termal &minus;&zeta;(3)T/(8&pi;L³) mendominasi.</li>
    <li>Dualisme geometri antara arah z periodik dan arah waktu imajiner &tau; periodik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LT parameter tak berdimensi jarak kali suhu; &zeta;(3) &approx; 1,202 konstanta Apéry.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri pertukaran z &harr; &tau; pada ruang Euclidean [0, &beta;] &times; [0, L] &times; &#x211D;² untuk menghubungkan energi bebas termal di batas LT &gg; 1 dengan energi Casimir 2+1D. Rujuk Schwartz (2014, Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T = 300 K (&hbar;c/k<sub>B</sub>T &approx; 7,6 &mu;m), tentukan apakah koreksi termal sudah penting pada jarak pelat L = 5 &mu;m. Latihan: hitung rasio tekanan termal terhadap tekanan vakum T = 0 di L = 10 &mu;m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk batas ideal tanpa dispersi material.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan topik rongga batas (Bab 10) dan suhu hingga (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi Casimir selalu mengalahkan energi termal pada semua jarak; pada jarak besar (LT &gg; 1), suku termal T/L³ meluruh lebih lambat dari 1/L⁴.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Keadaan Koheren, Keadaan Terperas (Squeezed), dan Batas Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji keadaan kuantum medan skalar yang paling dekat dengan gelombang klasik serta keadaan non-klasik berfluktuasi tertekan.</p>
  <details>
  <summary><h3>A. Keadaan Koheren Multi-Mode |&alpha;(k)&rang; dan Operator Pergeseran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun keadaan koheren medan kontinu sebagai eigenstate operator pemusnahan a(k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator pergeseran uniter D[&alpha;] = exp(&int; [d³k/(2&pi;)³] [&alpha;(k)a<sup>&dagger;</sup>(k) &minus; &alpha;*(k)a(k)]).</li>
    <li>Sifat eigen: a(k)|&alpha;&rang; = &alpha;(k)|&alpha;&rang;.</li>
    <li>Nilai harap medan &lang;&alpha;|&phi;(x)|&alpha;&rang; = &phi;<sub>cl</sub>(x) memenuhi persamaan Klein-Gordon klasik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&alpha;(k) amplitudo kompleks mode; D[&alpha;] operator displacement Glauber; &phi;<sub>cl</sub>(x) solusi gelombang klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lemma BCH untuk membuktikan D<sup>&dagger;</sup>[&alpha;]a(k)D[&alpha;] = a(k) + &alpha;(k). Substitusikan ke &lang;&alpha;|&phi;(x)|&alpha;&rang; dan tunjukkan kemunculan solusi gelombang real klasik penuh. Rujuk Schwartz (2014, Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rata-rata energi &lang;&alpha;|:H:|&alpha;&rang; = &int; [d³k/(2&pi;)³] &omega;<sub>k</sub>|&alpha;(k)|² dan rata-rata jumlah partikel &lang;N&rang; = &int; [d³k/(2&pi;)³] |&alpha;(k)|². Latihan: buktikan bahwa &lang;&alpha;|&phi;(x)²|&alpha;&rang; = &phi;<sub>cl</sub>(x)² + &lang;0|&phi;(x)²|0&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan bebas; keadaan koheren di bawah interaksi kuartik mengalami penyebaran (self-phase modulation).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung solusi gelombang klasik (Bab 1) ke teori kuantum (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua keadaan koheren berbeda |&alpha;&rang; dan |&beta;&rang; saling ortogonal; tumpang tindihnya adalah exp(&minus;&frac12;|&alpha;&minus;&beta;|² &gt; 0).</p>
  </details>
  <details>
  <summary><h3>B. Evolusi Waktu Keadaan Koheren dan Korespondensi Klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keadaan koheren tetap menjadi keadaan koheren sepanjang waktu di bawah Hamiltonian bebas Klein-Gordon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi e<sup>&minus;iHt</sup>|&alpha;(k)&rang; = |&alpha;(k)e<sup>&minus;i&omega;<sub>k</sub>t</sup>&rang;.</li>
    <li>Konservasi produk ketidakpastian minimum &Delta;X<sub>1</sub>&Delta;X<sub>2</sub> = 1/2 sepanjang evolusi.</li>
    <li>Batas makroskopis |&alpha;| &gg; 1 ketika fluktuasi relatif &Delta;N/&lang;N&rang; = 1/&radic;&lang;N&rang; menuju nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X<sub>1</sub> = (a + a<sup>&dagger;</sup>)/&radic;2, X<sub>2</sub> = (a &minus; a<sup>&dagger;</sup>)/(i&radic;2) operator kuadratur mode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung evolusi Heisenberg a(k,t) = a(k)e<sup>&minus;i&omega;<sub>k</sub>t</sup> dan tunjukkan bahwa nilai harap &phi;<sub>cl</sub>(x,t) tetap berpropagasi tanpa penyebaran paket koheren (selain dispersi relasi &omega;<sub>k</sub>). Rujuk Peskin & Schroeder (1995, Bab 2) untuk struktur operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung fluktuasi relatif jumlah partikel untuk pulsa klasik dengan &lang;N&rang; = 10<sup>12</sup> kuanta. Latihan: buktikan bahwa variansi energi pada keadaan koheren satu mode memenuhi &Delta;E = &omega;&radic;&lang;N&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan dekoherensi lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 12.A sebelum memperkenalkan manipulasi fluktuasi vakum di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan Fock |n&rang; dengan n besar mendekati gelombang medan klasik; pada |n&rang; fase sama sekali tidak terdefinisi dan &lang;n|&phi;|n&rang; = 0.</p>
  </details>
  <details>
  <summary><h3>C. Operator Pemerasan (Squeezing) Mode Tunggal dan Dua Mode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan keadaan vakum terperas yang meredam fluktuasi satu kuadratur medan di bawah batas vakum sambil memperbesar kuadratur pasangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator pemerasan satu mode S(&zeta;) = exp[&frac12;(&zeta;*a² &minus; &zeta;a<sup>&dagger;2</sup>)] dengan &zeta; = r e<sup>i&theta;</sup>.</li>
    <li>Transformasi Bogoliubov: S<sup>&dagger;</sup>aS = a cosh r &minus; a<sup>&dagger;</sup> e<sup>i&theta;</sup> sinh r.</li>
    <li>Variansi kuadratur: (&Delta;X<sub>1</sub>)² = &frac12;e<sup>&minus;2r</sup> dan (&Delta;X<sub>2</sub>)² = &frac12;e<sup>+2r</sup> (untuk &theta; = 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r parameter pemerasan (squeezing); &theta; sudut fase pemerasan; S(&zeta;) operator uniter pemerasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan S<sup>&dagger;</sup>aS untuk mengevaluasi &lang;0|S<sup>&dagger;</sup>X<sub>1</sub>²S|0&rang; dan &lang;0|S<sup>&dagger;</sup>X<sub>2</sub>²S|0&rang;, serta periksa hasil kali ketidakpastian (&Delta;X<sub>1</sub>)(&Delta;X<sub>2</sub>) = &frac12;. Rujuk Bogoliubov (1947) untuk struktur aljabar transformasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rata-rata jumlah partikel &lang;N&rang; = sinh²r pada vakum terperas untuk r = 1 dan r = 2. Latihan: tuliskan operator pemerasan dua mode S<sub>2</sub>(&zeta;) = exp(&zeta;*a<sub>k</sub>a<sub>&minus;k</sub> &minus; &zeta;a<sub>k</sub><sup>&dagger;</sup>a<sub>&minus;k</sub><sup>&dagger;</sup>) dan tunjukkan korelasi pasangan (k, &minus;k).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aljabar operator tanpa desain eksperimental interferometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan intuisi optis-kuantum bagi penciptaan pasangan oleh latar waktu-bergantung di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa squeezing menurunkan kedua variansi kuadratur sekaligus; prinsip Heisenberg mewajibkan satu kuadratur diperluas seimbang dengan penekanan pasangannya.</p>
  </details>
  <details>
  <summary><h3>D. Fluktuasi Medan Lokal &Delta;&phi;² dalam Keadaan Terperas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur bagaimana pemerasan mode memengaruhi nilai harap :T<sup>00</sup>(x): dan memungkinkan munculnya daerah rapat energi negatif lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi &lang;&zeta;|&phi;(x)|&zeta;&rang; = 0 (tetap nol meski &lang;N&rang; &gt; 0).</li>
    <li>Modulasi spasial-waktu variansi &lang;&zeta;|:&phi;(x)²:|&zeta;&rang; = [1/&omega;<sub>k</sub>][sinh²r &minus; sinh r cosh r cos(2k&middot;x &minus; &theta;)].</li>
    <li>Hubungan dengan rapat energi negatif lokal Bab 9.D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;&zeta;|:&phi;(x)²:|&zeta;&rang; fluktuasi medan ter-normal-order pada keadaan vakum terperas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan transformasi Bogoliubov ke dalam :&phi;(x)²: untuk satu mode tunggal lalu ambil nilai harap vakum |0&rang;. Identifikasi daerah fase di mana suku cos(2k&middot;x&minus;&theta;) membuat ekspresi bernilai negatif. Rujuk Peskin & Schroeder (1995) untuk definisi normal ordering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 0,5, hitung rasio amplitudo osilasi sinh r cosh r terhadap nilai rata-rata sinh²r. Latihan: jelaskan mengapa saat r &rarr; 0 (rezim gangguan kecil), amplitudo osilasi negatif sebanding dengan r sementara energi rata-rata sebanding dengan r².</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu mode diskrit; spektrum multi-mode penuh melibatkan integral &omega;<sub>k</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara konkret bagaimana keadaan terperas menembus batas energi klasik positif lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa rapat energi negatif pada vakum terperas membuat energi total negatif; integral ruang total tetap &omega;<sub>k</sub>sinh²r &gt; 0.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Statistik Foton-Skalar: Poisson vs Super-Poisson</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan fungsi autokorelasi orde dua g<sup>(2)</sup>(0) untuk keadaan Fock, koheren, termal, dan terperas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fock |n&rang;: g<sup>(2)</sup>(0) = 1 &minus; 1/n (sub-Poisson/antibunching).</li>
    <li>Koheren |&alpha;&rang;: g<sup>(2)</sup>(0) = 1 (Poisson).</li>
    <li>Termal: g<sup>(2)</sup>(0) = 2 (bunching Bose-Einstein); vakum terperas: g<sup>(2)</sup>(0) = 3 + 1/sinh²r.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g<sup>(2)</sup>(0) = &lang;a<sup>&dagger;</sup>a<sup>&dagger;</sup>aa&rang; / &lang;a<sup>&dagger;</sup>a&rang;² derajat koherensi orde dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pembilang dan penyebut g<sup>(2)</sup>(0) masing-masing untuk |n&rang;, |&alpha;&rang;, keadaan termal, dan |&zeta;&rang; memakai relasi komutasi dan transformasi Bogoliubov. Rujuk Weinberg (1995) untuk aljabar Fock.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung g<sup>(2)</sup>(0) untuk vakum terperas dengan &lang;N&rang; = sinh²r = 0,5 dan bandingkan dengan sumber termal pada rata-rata jumlah kuanta yang sama. Latihan: jelaskan secara fisik mengapa boson termal cenderung berkelompok (bunching).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferometri Hanbury Brown-Twiss secara eksperimental.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan pembeda operasional empat kelas keadaan medan skalar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keadaan koheren dan keadaan termal karena keduanya memiliki &lang;N&rang; yang dapat diatur sembarang; statistik fluktuasi orde duanya berbeda tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Medan Skalar dalam Latar Belakang Eksternal Waktu-Bergantung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku kuantisasi Klein-Gordon ketika massa efektif m(t) berubah terhadap waktu, yang secara langsung memproduksi pasangan partikel dari vakum.</p>
  <details>
  <summary><h3>A. Persamaan Mode Berfrekuensi Waktu-Bergantung dan Invariansi Wronskian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diferensial osilator parametrik untuk tiap mode momentum k ketika m = m(t).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian &#x2112; = &frac12;(&part;<sub>&mu;</sub>&phi;)² &minus; &frac12;m²(t)&phi;².</li>
    <li>Persamaan mode: f<sub>k</sub>''(t) + &omega;<sub>k</sub>²(t)f<sub>k</sub>(t) = 0 dengan &omega;<sub>k</sub>²(t) = k² + m²(t).</li>
    <li>Konservasi Wronskian W[f<sub>k</sub>, f<sub>k</sub>*] = f<sub>k</sub>f<sub>k</sub>'* &minus; f<sub>k</sub>*f<sub>k</sub>' = i.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>k</sub>(t) fungsi mode positif; W[f<sub>k</sub>, f<sub>k</sub>*] Wronskian konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dW/dt = 0 memakai persamaan mode dan syarat realitas &omega;<sub>k</sub>²(t). Tunjukkan bahwa pelestarian komutator kanonik [&phi;(x,t), &pi;(y,t)] = i&delta;<sup>(3)</sup>(x&minus;y) pada setiap waktu t persis setara dengan kondisi normalisasi W = i. Rujuk Birrell & Davies dan Weinberg (1995) untuk analisis mode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa untuk mode datar bebas f<sub>k</sub>(t) = e<sup>&minus;i&omega;t</sup>/&radic;(2&omega;), Wronskiannya persis bernilai +i. Latihan: uji apa yang terjadi pada Wronskian bila massa m(t) memiliki bagian imajiner.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada latar ruang-waktu homogen (m hanya bergantung t, tidak bergantung x).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode pencocokan asimtotik in-out pada Subbab 13.B–13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mempertahankan normalisasi W = i saat memilih solusi umum persamaan mode, yang mengakibatkan rusaknya relasi [a<sub>k</sub>, a<sup>&dagger;</sup><sub>q</sub>] = &delta;.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Massa Mendadak: Perhitungan Eksak Koefisien &alpha;<sub>k</sub> dan &beta;<sub>k</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan pencocokan kontinu f<sub>k</sub> dan f<sub>k</sub>' pada transisi massa instan dari m<sub>1</sub> ke m<sub>2</sub> di t = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil massa tangga: m(t) = m<sub>1</sub> (t &lt; 0) dan m<sub>2</sub> (t &gt; 0).</li>
    <li>Koefisien Bogoliubov: &alpha;<sub>k</sub> = (&omega;<sub>1</sub> + &omega;<sub>2</sub>)/(2&radic;(&omega;<sub>1</sub>&omega;<sub>2</sub>)) dan &beta;<sub>k</sub> = (&omega;<sub>2</sub> &minus; &omega;<sub>1</sub>)/(2&radic;(&omega;<sub>1</sub>&omega;<sub>2</sub>)).</li>
    <li>Jumlah rata-rata partikel tercipta per mode: |&beta;<sub>k</sub>|² = (&omega;<sub>2</sub> &minus; &omega;<sub>1</sub>)² / (4&omega;<sub>1</sub>&omega;<sub>2</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>1</sub> = &radic;(k²+m<sub>1</sub>²); &omega;<sub>2</sub> = &radic;(k²+m<sub>2</sub>²); |&beta;<sub>k</sub>|² spektrum produksi partikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan nilai f<sub>k</sub><sup>in</sup>(0<sup>&minus;</sup>) = &alpha;<sub>k</sub>f<sub>k</sub><sup>out</sup>(0<sup>+</sup>) + &beta;<sub>k</sub>f<sub>k</sub><sup>out*</sup>(0<sup>+</sup>) beserta turunan waktunya untuk menyelesaikan &alpha;<sub>k</sub> dan &beta;<sub>k</sub>, lalu periksa identitas |&alpha;<sub>k</sub>|² &minus; |&beta;<sub>k</sub>|² = 1. Rujuk Weinberg (1995) dan Peskin & Schroeder (1995) untuk koefisien Bogoliubov.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi |&beta;<sub>k</sub>|² pada k = 0 untuk m<sub>1</sub> = 1 dan m<sub>2</sub> = 4. Periksa perilaku ultraviolet k &gg; m<sub>1,2</sub>: |&beta;<sub>k</sub>|² &sim; (m<sub>2</sub>²&minus;m<sub>1</sub>²)²/(16k⁴), sehingga kerapatan jumlah partikel total &int; d³k |&beta;<sub>k</sub>|² konvergen di UV! Latihan: periksa apakah kerapatan energi total &int; d³k &omega;<sub>2</sub>|&beta;<sub>k</sub>|² juga konvergen UV (divergen logaritmik akibat perubahan mendadak).</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi instan mengabaikan waktu ramp-up &tau;; efek kehalusan dibahas di Subbab 13.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan ilustrasi analitik paling jernih mengenai penciptaan partikel murni akibat dinamika latar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah partikel tercipta bergantung pada tanda (m<sub>2</sub> &minus; m<sub>1</sub>); baik kenaikan maupun penurunan massa mendadak sama-sama menciptakan partikel.</p>
  </details>
  <details>
  <summary><h3>C. Profil Massa Halus (Tanh) dan Penekanan Eksponensial Adiabatik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ketika perubahan massa berlangsung lambat pada skala waktu &tau; &gg; 1/&omega;, produksi partikel tertekan secara eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model transisi halus m²(t) = A + B tanh(t/&tau;).</li>
    <li>Batas adiabatik (&omega;&tau; &gg; 1): |&beta;<sub>k</sub>|² &sim; exp(&minus;2&pi;&omega;<sub>min</sub>&tau;).</li>
    <li>Bandingkan sifat konvergensi kerapatan energi UV terhadap kasus tangga instan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&tau; skala waktu transisi massa; &omega;&tau; parameter adiabatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau hasil solusi fungsi hipergeometrik standar |&beta;<sub>k</sub>|² = sinh²(&pi;&omega;<sub>&minus;</sub>&tau;)/sinh(&pi;&omega;<sub>1</sub>&tau;)sinh(&pi;&omega;<sub>2</sub>&tau;) dengan &omega;<sub>&minus;</sub> = (&omega;<sub>2</sub>&minus;&omega;<sub>1</sub>)/2. Ambil limit &tau; &rarr; 0 (memulihkan Subbab 13.B) dan &tau; &rarr; &infin; (supresi eksponensial). Rujuk Birrell, N. D., &amp; Davies, P. C. W. (1982, Quantum Fields in Curved Space, Cambridge University Press, ISBN 978-0-521-27858-4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung |&beta;<sub>k</sub>|² untuk &omega;<sub>1</sub> = 1, &omega;<sub>2</sub> = 2 pada &tau; = 0,1 dan &tau; = 2. Latihan: jelaskan mengapa dalam limit k &rarr; &infin; profil halus bebas dari divergensi energi logaritmik UV.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian fungsi hipergeometrik diringkas melalui sifat limit asimtotik; penurunan ODE penuh bersifat pengayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas adiabatik mekanika kuantum ke pemanasan ulang (reheating) kosmologi secara konseptual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendekatan gangguan orde pertama untuk memprediksi limit adiabatik &tau; &gg; 1/&omega;; supresi eksponensial bersifat non-perturbatif dalam 1/&tau;.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Mode WKB dan Definisi Partikel Adiabatik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan ansatz WKB untuk mendefinisikan keadaan vakum sesaat yang paling sedikit menghasilkan partikel semu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz mode: f<sub>k</sub><sup>WKB</sup>(t) = [2W<sub>k</sub>(t)]<sup>&minus;1/2</sup> exp(&minus;i&int;<sup>t</sup> W<sub>k</sub>(t')dt').</li>
    <li>Persamaan non-linear untuk frekuensi efektif W<sub>k</sub>² = &omega;<sub>k</sub>² &minus; &frac12;(W<sub>k</sub>''/W<sub>k</sub> &minus; &frac32;(W<sub>k</sub>'/W<sub>k</sub>)²).</li>
    <li>Kriteria validitas adiabatik: |&omega;'|/&omega;² &ll; 1 dan |&omega;''|/&omega;³ &ll; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W<sub>k</sub>(t) fungsi frekuensi adiabatik efektif; syarat adiabatik orde dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ansatz WKB ke dalam f<sub>k</sub>'' + &omega;<sub>k</sub>²f<sub>k</sub> = 0 dan verifikasi bahwa Wronskiannya tetap tepat bernilai +i tanpa bergantung pada orde pemotongan W<sub>k</sub>. Rujuk Weinberg (1995) dan Birrell & Davies.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah massa eksponensial m(t) = m<sub>0</sub>e<sup>&gamma;t</sup> memenuhi kriteria adiabatik pada t awal versus t akhir untuk mode k tetap. Latihan: hitung koreksi orde pertama W<sub>k</sub><sup>(1)</sup> menggunakan iterasi &omega;<sub>k</sub>(t).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurangan UV adiabatik orde keempat untuk gravitasi semiklasik.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kriteria kuantitatif kapan interpretasi partikel tetap bermakna di latar yang berubah lambat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang faktor akar [2W<sub>k</sub>(t)]<sup>&minus;1/2</sup> dalam ansatz WKB; tanpa faktor pre-eksponensial itu, Wronskian tidak konstan.</p>
  </details>
  <details>
  <summary><h3>E. Instabilitas Tachyonic dan Resonansi Parametrik (Sketsa)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaparkan dua mekanisme penguatan eksponensial mode medan skalar saat &omega;<sub>k</sub>²(t) menjadi negatif atau berosilasi periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rezim takyonik (&omega;<sub>k</sub>² = k² &minus; &mu;² &lt; 0): pertumbuhan eksponensial e<sup>&radic;(&mu;²&minus;k²)t</sup> untuk mode k &lt; &mu;.</li>
    <li>Rezim resonansi parametrik: m²(t) = m<sub>0</sub>² + h cos(&Omega;t) yang mengarah ke persamaan Mathieu.</li>
    <li>Pita instabilitas utama di sekitar &omega;<sub>k</sub> &approx; &Omega;/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu; parameter massa imajiner; &Omega; frekuensi osilasi massa; peta instabilitas Mathieu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang persamaan mode dengan substitusi z = &Omega;t/2 ke bentuk baku Mathieu f'' + (A<sub>k</sub> &minus; 2q cos 2z)f = 0 dengan A<sub>k</sub> = 4(k²+m<sub>0</sub>²)/&Omega;² dan q = &minus;2h/&Omega;². Rujuk Kofman, L., Linde, A., &amp; Starobinsky, A. A. (1997, Phys. Rev. D 56, 3258) untuk analisis resonansi parametrik skalar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk instabilitas takyonik dengan &mu; = 100 MeV, hitung waktu pelipatan ganda e-folding mode k = 0 dan mode k = 80 MeV. Latihan: tentukan batas momentum atas k<sub>max</sub> agar mode berhenti bertumbuh secara eksponensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis nonlinear penghentian pertumbuhan (backreaction &lambda;&phi;⁴) berada di luar cakupan buku bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi fisis untuk pemecahan simetri spontan Z<sub>2</sub> pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pertumbuhan takyonik berarti partikel bergerak lebih cepat dari cahaya; itu hanya menandakan titik puncak potensial tidak stabil dan medan bergulir turun menuju minimum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kopling Medan Skalar pada Sumber Klasik dan Arus Eksternal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis respons eksak medan Klein-Gordon kuantum terhadap gaya luar klasik J(x) serta interaksi linear dengan arus statis.</p>
  <details>
  <summary><h3>A. Persamaan Inhomogen (□ + m²)&phi; = J(x) dan Solusi Retarded</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan solusi operator eksak medan skalar yang digerakkan sumber ruang-waktu c-number J(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2112; = &frac12;(&part;<sub>&mu;</sub>&phi;)² &minus; &frac12;m²&phi;² + J(x)&phi;(x).</li>
    <li>Solusi &phi;(x) = &phi;<sub>in</sub>(x) + &int; d⁴y G<sub>R</sub>(x&minus;y)J(y).</li>
    <li>Pergeseran operator mode asimtotik: a<sub>out</sub>(k) = a<sub>in</sub>(k) + iJ&#771;(k)/&radic;(2&omega;<sub>k</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J(x) sumber klasik real meluruh cepat saat t &rarr; &plusmn;&infin;; J&#771;(k) = &int; d⁴x e<sup>ik&middot;x</sup>J(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa [&phi;(x,t), &pi;(y,t)] tetap sama dengan i&delta;<sup>(3)</sup>(x&minus;y) sepanjang waktu karena suku tambahan dari sumber hanyalah fungsi c-number. Ambil limit t &rarr; +&infin; menggunakan residu G<sub>R</sub> untuk memperoleh a<sub>out</sub>(k). Rujuk Peskin & Schroeder (1995, Bab 2 Problem 2.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa J&#771;(k) dihitung tepat pada kulit massa k<sup>0</sup> = +&omega;<sub>k</sub>. Latihan: evaluasi rata-rata energi total yang disuntikkan sumber ke medan dalam bentuk &int; [d³k/(2&pi;)³] &frac12;|J&#771;(k)|².</p>
  <h4>Batas Cakupan</h4>
  <p>Sumber J(x) diasumsikan eksternal dan bebas dari efek reaksi balik (no backreaction).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan propagator Retarded Bab 6.D dan 7.A dalam konteks kuantum dinamis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi transformasi Fourier sumber J&#771;(k) pada energi nol atau off-shell untuk menghitung jumlah partikel radiasi asimtotik.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Operator Matriks-S Eksak dan Distribusi Poisson Emisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa matriks-S untuk sumber klasik berupa operator pergeseran Glauber yang menghasilkan emisi berdistribusi Poisson.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S = U<sub>I</sub>(&infin;, &minus;&infin;) = T exp(i&int; d⁴x J(x)&phi;<sub>in</sub>(x)).</li>
    <li>Penggunaan identitas Baker-Campbell-Hausdorff untuk memisahkan fasa vakum: S = exp(i&Phi;) :exp(i&int; J&phi;<sub>in</sub>):.</li>
    <li>Probabilitas vakum tetap vakum: |&lang;0|S|0&rang;|² = exp(&minus;&int; [d³k/(2&pi;)³] |J&#771;(k)|²/(2&omega;<sub>k</sub>)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Phi; fase vakum-ke-vakum yang melibatkan propagator Feynman &frac12;&int; J(x)D<sub>F</sub>(x&minus;y)J(y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fasa &Phi; dan eksponen peredam real memakai identitas Sokhotski-Plemelj dari Bab 7.C pada &frac12;&int; [d⁴k/(2&pi;)⁴] |J&#771;(k)|² [i/(k²&minus;m²+i&epsilon;)]. Rujuk Peskin & Schroeder (1995, Bab 2) dan Weinberg (1995).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumber pulsa Gaussian J(t, x) = g exp(&minus;t²/2&tau;² &minus; x²/2&sigma;²), hitung &lang;N&rang; dan probabilitas emisi tepat satu partikel P(1) = &lang;N&rang;e<sup>&minus;&lang;N&rang;</sup> secara simbolik. Latihan: verifikasi &Sigma;<sub>n=0</sub><sup>&infin;</sup> P(n) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sumber bergantung-operator (medan Dirac).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keadaan koheren (Bab 12.A) dengan elemen matriks-S interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku i&epsilon; dalam menghitung fasa &Phi; sehingga kehilangan bagian real &minus;&frac12;&lang;N&rang; yang menjaga unitaritas |&lang;0|S|0&rang;|² &le; 1.</p>
  </details>
  <details>
  <summary><h3>C. Fasa Vakum-ke-Vakum dan Energi Interaksi Dua Sumber Statis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan potensial tarik Yukawa langsung dari bagian imajiner fasa eksponen vakum-ke-vakum &lang;0|S|0&rang; = exp(&minus;iET).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan sumber berupa dua fungsi delta statis: J(x) = g<sub>1</sub>&delta;<sup>(3)</sup>(x&minus;x<sub>1</sub>) + g<sub>2</sub>&delta;<sup>(3)</sup>(x&minus;x<sub>2</sub>).</li>
    <li>Evaluasi eksponen &frac12;&int; d⁴x d⁴y J(x)D<sub>F</sub>(x&minus;y)J(y) pada waktu panjang T.</li>
    <li>Ekstraksi energi interaksi silang E(r) = &minus;[g<sub>1</sub>g<sub>2</sub>/(4&pi;r)] e<sup>&minus;mr</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r = |x<sub>1</sub> &minus; x<sub>2</sub>| jarak kedua sumber; T durasi interaksi adiabatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan J(x) ke dalam &int; [d⁴k/(2&pi;)⁴] |J&#771;(k)|² [i/(k²&minus;m²+i&epsilon;)]. Integral waktu menghasilkan 2&pi;&delta;(k<sup>0</sup>)T sehingga k<sup>0</sup> = 0 dan menyisakan transformasi Fourier potensial Yukawa Bab 7.D. Rujuk Schwartz (2014, Bab 7 &amp; 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi ikat interaksi (dalam MeV) antara dua sumber skalar sejenis g<sub>1</sub> = g<sub>2</sub> = 1 pada jarak r = 1 fm untuk m = 139,6 MeV. Latihan: abaikan suku energi-diri (self-energy) g<sub>1</sub>² dan g<sub>2</sub>² serta jelaskan alasan fisiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan koreksi energi-diri divergen pada masing-masing titik sumber delta.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan metode paling langsung dalam QFT untuk menurunkan hukum gaya makroskopis dari amplitudo vakum.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membaca tanda eksponen exp(&minus;iET) vs exp(+iET) sehingga menyimpulkan gaya pertukaran skalar bersifat tolak-menolak.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Bencana Inframerah pada Emisi Boson Tak Bermassa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa jumlah rata-rata partikel &lang;N&rang; divergen secara logaritmik saat m = 0 jika sumber berubah secara mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>J&#771;(k) &sim; 1/k<sup>0</sup> pada batas energi rendah k<sup>0</sup> &rarr; 0 untuk sumber yang melompat dari J<sub>1</sub> ke J<sub>2</sub>.</li>
    <li>Integral jumlah kuanta: &lang;N&rang; &sim; &int;<sub>&mu;<sub>IR</sub></sub> [d³k/|k|³] &sim; ln(E<sub>max</sub>/&mu;<sub>IR</sub>) &rarr; &infin;.</li>
    <li>Energi radiasi total &lang;E&rang; = &int; [d³k/(2&pi;)³] &frac12;|J&#771;(k)|² tetap berhingga!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu;<sub>IR</sub> cutoff inframerah; E<sub>max</sub> batas energi pulsa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau arus pulsa 1+1D atau sumber titik 3+1D yang bergerak dari kecepatan v<sub>1</sub> ke v<sub>2</sub>; tunjukkan mengapa integral &int; dk/k divergen namun &int; k(dk/k) = &int; dk konvergen. Rujuk Peskin & Schroeder (1995, Bab 6.5) untuk analogi Bloch-Nordsieck.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan nilai &lang;N&rang; versus &lang;E&rang; untuk integral skala model dengan E<sub>max</sub> = 1 GeV dan &mu;<sub>IR</sub> = 1 eV vs 1 &mu;eV. Latihan: jelaskan mengapa setiap eksperimen selalu mengukur penjumlahan emisi partikel lunak tak terbatas (energi di bawah ambang detektor E<sub>res</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sumber klasik skalar; pembatalan loop virtual QED penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisis keterbatasan definisi keadaan Fock tajam ketika m = 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bencana inframerah membuat teori medan tak bermassa tidak konsisten; besaran fisis yang dapat diukur (laju energi dan tampang lintang inklusif) selalu berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan dengan Fungsional Pembangkit Z[J] Euclidean</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hasil vakum-ke-vakum &lang;0|S|0&rang; ke fungsional pembangkit teori medan Euclidean.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas &lang;0|T exp(i&int; J&phi;)|0&rang; = Z<sub>0</sub>[J]/Z<sub>0</sub>[0].</li>
    <li>Ekstraksi seluruh fungsi korelasi bebas n-titik melalui turunan fungsional &delta;<sup>n</sup>/&delta;J<sup>n</sup>.</li>
    <li>Rumus Wick otomatis dari ekspansi deret eksponensial exp(&minus;&frac12;&int; J D<sub>F</sub> J).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>0</sub>[J] = Z<sub>0</sub>[0] exp(&minus;&frac12;&int; d⁴x d⁴y J(x)D<sub>F</sub>(x&minus;y)J(y)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan eksponensial hingga orde keempat dalam J dan ambil empat turunan fungsional terhadap J(x<sub>1</sub>), J(x<sub>2</sub>), J(x<sub>3</sub>), J(x<sub>4</sub>) di J = 0 untuk mendapatkan kembali tiga pasangan kontraksi D<sub>12</sub>D<sub>34</sub> + D<sub>13</sub>D<sub>24</sub> + D<sub>14</sub>D<sub>23</sub>. Rujuk Schwartz (2014, Bab 14.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa seluruh turunan orde ganjil &delta;<sup>2n+1</sup>Z<sub>0</sub>/&delta;J<sup>2n+1</sup>|<sub>J=0</sub> otomatis nol. Latihan: jelaskan hubungan antara ln(Z[J]/Z[0]) dan fungsi korelasi terhubung (connected correlators).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi efektif &Gamma;[&phi;] melalui transformasi Legendre.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan jembatan mulus menuju swa-interaksi &phi;⁴ pada Bab 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur faktor tanda i dalam definisi turunan fungsional (&minus;i&delta;/&delta;J) di Minkowski versus (&delta;/&delta;J) di Euclidean.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemecahan Simetri Z₂ Klasik dan Soliton Kink 1+1D</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fenomena pergeseran vakum klasik saat parameter kuadratik m² menjadi negatif pada potensial kuartik sumur ganda.</p>
  <details>
  <summary><h3>A. Potensial Sumur Ganda dan Ketidakstabilan Vakum &phi; = 0</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan titik minimum global potensial V(&phi;) = &minus;&frac12;&mu;²&phi;² + (&lambda;/4)&phi;⁴ dan pergeseran medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri diskrit Z<sub>2</sub>: &phi; &rarr; &minus;&phi; pada Lagrangian.</li>
    <li>Dua titik minimum degenerat: &phi; = &plusmn;v dengan v = &mu;/&radic;&lambda;.</li>
    <li>Massa fisik eksitasi di sekitar minimum: m<sub>phys</sub> = &radic;2 &mu;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu;² &gt; 0 parameter massa negatif (takyonik di &phi; = 0); &lambda; &gt; 0 kopling kuartik penstabil; v nilai harap vakum (VEV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung V'(&phi;) = &phi;(&minus;&mu;² + &lambda;&phi;²) = 0 dan periksa turunan kedua V''(0) = &minus;&mu;² &lt; 0 (maksimum lokal) serta V''(&plusmn;v) = +2&mu;² &gt; 0 (minimum global). Substitusikan &phi; = v + h untuk menurunkan &#x2112;(h). Rujuk Peskin & Schroeder (1995, Bab 11.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansikan V(v + h) secara penuh dan identifikasi koefisien massa h², kubik h³, dan kuartik h⁴. Latihan: periksa apakah simetri Z<sub>2</sub> masih tampak langsung pada Lagrangian yang sudah digeser &phi; = v + h.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada potensial klasik tingkat pohon; koreksi satu-loop Coleman-Weinberg tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali instabilitas takyonik (Bab 13.E) dengan mekanisme stabilisasi vakum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa massa partikel fisik di sekitar minimum adalah &mu; alih-alih &radic;2&mu;; faktor &radic;2 muncul dari turunan kedua potensial kuartik di &phi; = v.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Non-Perturbatif Kink dan Antikink 1+1 Dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan profil gelombang soliter topologis yang menghubungkan vakum &minus;v di x &rarr; &minus;&infin; ke +v di x &rarr; +&infin;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gerak statis: d²&phi;/dx² = V'(&phi;) = &lambda;&phi;(&phi;² &minus; v²).</li>
    <li>Metode Bogomolny: d&phi;/dx = &plusmn;&radic;(2V(&phi;)).</li>
    <li>Profil eksak: &phi;<sub>K</sub>(x) = &plusmn;v tanh[(&mu;/&radic;2)(x &minus; x<sub>0</sub>)].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;<sub>K</sub>(x) solusi kink (+)/antikink (&minus;); x<sub>0</sub> pusat posisi kink.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Geser konstanta potensial sehingga V(&plusmn;v) = 0, yakni V(&phi;) = (&lambda;/4)(&phi;² &minus; v²)². Integrasikan d&phi;/(v²&minus;&phi;²) = (&radic;(&lambda;/2))dx untuk memperoleh profil tanh. Rujuk Rajaraman (standar soliton klasik) dan Schwartz (2014) untuk konsep VEV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa lebar karakteristik kink berbanding terbalik dengan massa fisik m<sub>phys</sub> = &radic;2&mu;. Latihan: gunakan boost Lorentz x &rarr; &gamma;(x &minus; ut) untuk menuliskan profil kink yang bergerak dengan kecepatan u.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 1+1 dimensi; pada dimensi ruang lebih tinggi, teorema Derrick melarang soliton statis murni skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keberadaan konfigurasi non-perturbatif di luar ekspansi osilator Fock bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memperoleh profil kink melalui deret gangguan daya &lambda; di sekitar &phi; = v; karena amplitudo v &prop; 1/&radic;&lambda;, soliton bersifat non-perturbatif.</p>
  </details>
  <details>
  <summary><h3>C. Muatan Topologis Terkonservasi dan Energi (Massa) Kink</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung massa diam soliton kink serta membuktikan kestabilannya terhadap peluruhan menuju vakum konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus topologis: J<sup>&mu;</sup><sub>top</sub> = [1/(2v)] &epsilon;<sup>&mu;&nu;</sup>&part;<sub>&nu;</sub>&phi; dengan &part;<sub>&mu;</sub>J<sup>&mu;</sup><sub>top</sub> &equiv; 0 secara identik.</li>
    <li>Muatan topologis Q<sub>top</sub> = [&phi;(x=+) &minus; &phi;(x=&minus;)] / (2v) &isin; {0, +1, &minus;1}.</li>
    <li>Massa klasik kink: M<sub>K</sub> = &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> dx [½(&phi;')² + V(&phi;)] = (2&radic;2/3)(&mu;³/ &lambda;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>top</sub> bilangan lilitan topologis (winding number); M<sub>K</sub> massa diam soliton kink.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan batas energi Bogomolny (BPS) E = &int; dx [&frac12;(&phi;' &mp; &radic;(2V))² &plusmn; &phi;'&radic;(2V)] &ge; |&int;<sub>&minus;v</sub><sup>+v</sup> &radic;(2V) d&phi;|, lalu hitung integralnya secara eksplisit. Rujuk Peskin & Schroeder (1995) untuk konsep topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa M<sub>K</sub> &prop; 1/&lambda;: saat kopling &lambda; sangat kecil (teori lemah), soliton menjadi sangat berat dibanding massa meson m<sub>phys</sub> = &radic;2&mu;. Latihan: hitung rasio M<sub>K</sub> / m<sub>phys</sub> dalam suku &lambda;/&mu;².</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantisasi semi-klasik di sekitar latar kink (zero mode &amp; breathing mode) hanya disebut sepintas di Subbab 15.D.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan muatan topologis (identitas geometri tanpa simetri Noether) dari muatan Noether (Bab 4.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap stabilitas kink berasal dari simetri Lagrangian Z<sub>2</sub>; kestabilannya dijamin oleh hambatan energi tak hingga untuk mengubah syarat batas spasial di x = &plusmn;&infin;.</p>
  </details>
  <details>
  <summary><h3>D. Fluktuasi Kuantum Kecil di Sekitar Kink: Mode Nol dan Terikat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis persamaan Schrödinger linear bagi fluktuasi kecil &eta;(x,t) di sekitar profil statis kink &phi;<sub>K</sub>(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi &phi;(x,t) = &phi;<sub>K</sub>(x) + &eta;(x,t) menghasilkan [&minus;&part;<sub>x</sub>² + V''(&phi;<sub>K</sub>(x))]&eta; = &omega;²&eta;.</li>
    <li>Keberadaan mode translasi nol (&omega;<sub>0</sub> = 0) akibat invariansi posisi x<sub>0</sub> kink.</li>
    <li>Mode terikat bentuk (shape mode) pada &omega;<sub>1</sub> = &radic;(3/2)&mu; dan spektrum kontinuum hamburan &omega; &ge; &radic;2&mu;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&eta;(x,t) fluktuasi kecil; &omega;<sub>0</sub> = 0 zero mode (Goldstone translasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan persamaan gerak statis terhadap x<sub>0</sub> untuk membuktikan bahwa &eta;<sub>0</sub>(x) &prop; d&phi;<sub>K</sub>/dx adalah solusi eksak ber-nilai eigen &omega;<sub>0</sub> = 0. Identifikasi potensial Pöschl-Teller tak terpantul V''(&phi;<sub>K</sub>) = &mu;²[2 &minus; 3 sech²(&mu;x/&radic;2)]. Rujuk Rajaraman, R. (1982, Solitons and Instantons, North-Holland, ISBN 978-0-444-87047-6) untuk solusi Pöschl-Teller.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa &eta;<sub>0</sub>(x) tidak memiliki simpul (nodeless) sehingga berdasarkan teorema Sturm-Liouville ia pasti merupakan keadaan dasar (&omega;² &ge; 0, kink stabil secara linear). Latihan: periksa perilaku asimtotik V''(&phi;<sub>K</sub>) saat |x| &rarr; &infin;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan renormalisasi koreksi massa satu-loop Dashen-Hasslacher-Neveu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali teori spektrum mode bebas (Bab 3) dengan gangguan di atas latar non-trivial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &omega;<sub>0</sub> = 0 menandakan instabilitas; itu justru mencerminkan kebebasan menggeser pusat posisi soliton x<sub>0</sub> tanpa biaya energi.</p>
  </details>
  <details>
  <summary><h3>E. Dinding Domain (Domain Wall) dan Teorema Derrick</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa konfigurasi kink 1D hanya menjadi dinding domain 2D dalam ruang 3+1D dan batas stabilitas soliton dimensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penskalaan energi statis E(&lambda;) = &lambda;<sup>2&minus;d<sub>s</sub></sup> I<sub>kin</sub> + &lambda;<sup>&minus;d<sub>s</sub></sup> I<sub>pot</sub>.</li>
    <li>Teorema Derrick (1964): untuk d<sub>s</sub> &ge; 2 tidak ada soliton skalar statis murni yang stabil terhadap penyusutan.</li>
    <li>Dinding domain sebagai batas vakum +v dan &minus;v di alam semesta awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d<sub>s</sub> dimensi ruang spasial; I<sub>kin</sub> = &frac12;&int; (&nabla;&phi;)²; I<sub>pot</sub> = &int; V(&phi;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi skala spasial x &rarr; &lambda;x pada energi statis dan hitung dE/d&lambda;|<sub>&lambda;=1</sub> = (2&minus;d<sub>s</sub>)I<sub>kin</sub> &minus; d<sub>s</sub>I<sub>pot</sub> = 0. Karena I<sub>kin</sub>, I<sub>pot</sub> &ge; 0, tunjukkan tidak ada solusi nontrivial untuk d<sub>s</sub> &ge; 2. Rujuk Weinberg (1995) dan Derrick (1964).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji kasus d<sub>s</sub> = 1 dan buktikan kondisi virial I<sub>kin</sub> = I<sub>pot</sub> (terpenuhi tepat oleh solusi kink Bogomolny!). Latihan: verifikasi secara langsung bahwa untuk profil tanh kink, rapat energi kinetik dan potensial sama di setiap titik x.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi Q-ball berosilasi waktu atau soliton gauge ('t Hooft-Polyakov monopole).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan memperlihatkan batas berlakunya soliton skalar murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat statis dalam teorema Derrick; medan kompleks atau berputar dalam waktu (Q-ball) dapat menghindari teorema Derrick.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengantar Swa-Interaksi Skalar: Teori &phi;³ dan &phi;⁴</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teori medan skalar berinteraksi paling dasar untuk mempraktikkan deret gangguan, aturan simpul, dan teorema Wick khusus pada medan skalar.</p>
  <details>
  <summary><h3>A. Lagrangian &lambda;&phi;⁴, Analisis Dimensi, dan Stabilitas Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sifat klasik dan dimensi massa teori skalar kuartik serta membandingkannya dengan teori kubik g&phi;³.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2112; = &frac12;(&part;<sub>&mu;</sub>&phi;)² &minus; &frac12;m²&phi;² &minus; (&lambda;/4!)&phi;⁴ (di d = 4, [&lambda;] = M<sup>0</sup>).</li>
    <li>Teori &phi;³: &#x2112;<sub>int</sub> = &minus;(g/3!)&phi;³ (di d = 4, [g] = M<sup>1</sup>, potensial tak terbatas ke bawah).</li>
    <li>Simetri diskrit Z<sub>2</sub> (&phi; &rarr; &minus;&phi;) melindungi teori &phi;⁴ dari suku ganjil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lambda; &gt; 0 kopling kuartik tak berdimensi; g kopling kubik berdimensi massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat keterbatasan potensial dari bawah untuk &phi; &rarr; &plusmn;&infin; pada teori &phi;³ versus &phi;⁴. Tentukan dimensi massa kopling &phi;<sup>n</sup> dalam d dimensi: [&lambda;<sub>n</sub>] = M<sup>d &minus; n(d&minus;2)/2</sup>. Rujuk Peskin & Schroeder (1995, Bab 4.1) dan Schwartz (2014, Bab 7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa di d = 4 dimensi, hanya suku &phi;, &phi;², &phi;³, dan &phi;⁴ yang memiliki dimensi massa kopling non-negatif (sifat renormalisabilitas). Latihan: uji dimensi massa [&lambda;<sub>6</sub>] dalam d = 4 dan d = 3 dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi renormalisabilitas penuh (power counting) berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali analisis dimensi klasik dengan perhitungan gangguan Subbab 16.B–16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tanda +(&lambda;/4!)&phi;⁴ di dalam rapat Lagrangian &#x2112; dengan tujuan mendapat potensial positif; karena &#x2112; = T &minus; V, tanda minus di depan V wajib dipakai.</p>
  </details>
  <details>
  <summary><h3>B. Simpul Interaksi, Faktor Simetri, dan Korelator 2-Titik Orde &lambda;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi koreksi orde pertama &lambda; terhadap propagator Feynman skalar menggunakan ekspansi Wick.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelator dua-titik orde &lambda;: (&minus;i&lambda;/4!)&int; d⁴z &lang;0|T[&phi;(x)&phi;(y)&phi;(z)⁴]|0&rang;.</li>
    <li>Pembatalan diagram vakum tak terhubung oleh penyebut Gell-Mann-Low.</li>
    <li>Suku tadpole terhubung: (&minus;i&lambda;/2)&int; d⁴z D<sub>F</sub>(x&minus;z)D<sub>F</sub>(z&minus;y)D<sub>F</sub>(0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D<sub>F</sub>(0) = &int; [d⁴k/(2&pi;)⁴] [i/(k²&minus;m²+i&epsilon;)] kontraksi loop tadpole.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung secara kombinatorik: pilih 1 kaki z untuk x (4 cara), 1 kaki z untuk y (3 cara), sisa 2 kaki berkontraksi sendiri (1 cara) &rarr; 12/24 = 1/2. Ulangi untuk mengonfirmasi faktor simetri S = 2. Rujuk Peskin & Schroeder (1995, Bab 4.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tafsirkan kontribusi tadpole dalam ruang momentum: ia berfungsi menggeser kuadrat massa m² &rarr; m² + &delta;m² dengan &delta;m² = &frac12;&lambda;D<sub>F</sub>(0). Latihan: buktikan bahwa jika Hamiltonian interaksi memakai normal ordering :&phi;⁴:, maka kontraksi tadpole sesama simpul z hilang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengevaluasi regularisasi dimensional integral D<sub>F</sub>(0).</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi makna fisis normal ordering pada interaksi swa-medan sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tadpole hanya membatalkan diri secara otomatis tanpa normal ordering; pembatalan itu terjadi secara matematis hanya jika H<sub>int</sub> = (&lambda;/4!):&phi;⁴:.</p>
  </details>
  <details>
  <summary><h3>C. Korelator 4-Titik dan Faktor Simetri Diagram Orde &lambda;²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh topologi diagram terhubung orde kedua &lambda;² pada hamburan 2 &rarr; 2 dalam teori &lambda;&phi;⁴.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran s, t, dan u pada diagram satu-loop mata ikan (fish diagram).</li>
    <li>Faktor simetri masing-masing saluran adalah S = 2 karena dua garis internal identik.</li>
    <li>Korelasi dengan energi potong/ambang produksi pasangan s = 4m².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s = (p<sub>1</sub>+p<sub>2</sub>)², t = (p<sub>1</sub>&minus;p<sub>3</sub>)², u = (p<sub>1</sub>&minus;p<sub>4</sub>)² variabel Mandelstam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah kontraksi Wick pada [(&minus;i&lambda;)²/(2!(4!)²)] &phi;<sub>1</sub>&phi;<sub>2</sub>&phi;<sub>3</sub>&phi;<sub>4</sub> &phi;<sub>z</sub>⁴&phi;<sub>w</sub>⁴ yang menghasilkan satu saluran fish (mis. s-channel). Verifikasi hasilnya bernilai &frac12;(&minus;i&lambda;)²I(s). Rujuk Peskin & Schroeder (1995, Bab 4.4 &amp; 10.2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi identitas kinematika s + t + u = 4m² untuk hamburan elastis empat partikel bermassa sama m. Latihan: tentukan nilai minimum s agar kedua propagator internal loop dapat serentak berada on-shell.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan aljabar topologi dan faktor simetri; evaluasi integral loop I(s) ditangguhkan ke buku renormalisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa analisis Wick manual mulai digantikan diagram Feynman pada orde &lambda;².</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor 2! dari ekspansi deret Dyson orde dua atau lupa faktor simetri 2 dari dua propagator identik dalam satu loop.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Teori g&phi;³: Hamburan Pohon Saluran s, t, dan u</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung amplitudo tingkat pohon hamburan &phi;&phi; &rarr; &phi;&phi; dalam teori kubik g&phi;³ pada orde g².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga diagram pohon terhubung: pertukaran partikel tunggal di saluran s, t, dan u.</li>
    <li>Amplitudo total: i&#x2133; = (&minus;ig)² [i/(s&minus;m²+i&epsilon;) + i/(t&minus;m²+i&epsilon;) + i/(u&minus;m²+i&epsilon;)].</li>
    <li>Sifat simetri silang (crossing symmetry) terhadap seluruh permutasi momentum eksternal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vertex kubik &minus;ig; tiga kutub propagator pada s = m², t = m², dan u = m².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan Wick orde kedua [(&minus;ig)²/(2!(3!)²)] untuk memverifikasi bahwa setiap saluran (s, t, u) memiliki faktor kombinatorik tepat 1 (tanpa faktor simetri sisa). Rujuk Schwartz (2014, Bab 7.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa tanda i&#x2133; pada batas non-relativistik (t &approx; &minus;|q|², s &approx; 4m², u &approx; &minus;|q|²) dan pastikan suku saluran-t memulihkan potensial tarik Yukawa. Latihan: hitung amplitudo peluruhan 1 &rarr; 2 bila ada dua medan skalar berbeda &Phi; &rarr; &phi;&phi; dengan interaksi g&Phi;&phi;²/2 (syarat m<sub>&Phi;</sub> &gt; 2m<sub>&phi;</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan masalah ketidakstabilan non-perturbatif vakum teori &phi;³ (analisis murni perturbatif).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam penguasaan faktor simetri dan variabel Mandelstam melalui contoh eksplisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dalam teori &phi;³ hanya ada satu diagram pohon seperti teori &phi;⁴; pada teori kubik selalu ada tiga saluran pertukaran s, t, dan u.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Aturan Feynman Ruang Momentum untuk Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun buku saku ringkas aturan Feynman ruang momentum bagi teori skalar real &lambda;&phi;⁴ dan g&phi;³.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator garis internal: i/(p² &minus; m² + i&epsilon;).</li>
    <li>Vertex: &minus;i&lambda; (untuk &lambda;&phi;⁴) atau &minus;ig (untuk g&phi;³).</li>
    <li>Integral momentum loop &int; d⁴k/(2&pi;)⁴, kekekalan empat-momentum di tiap simpul, dan pembagian faktor simetri S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar aturan Feynman ruang momentum; S faktor simetri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan melalui transformasi Fourier bahwa kekekalan empat-momentum di setiap vertex timbul otomatis dari &int; d⁴z e<sup>i&Sigma;p&middot;z</sup> = (2&pi;)⁴&delta;<sup>(4)</sup>(&Sigma;p). Rujuk Peskin & Schroeder (1995, Bab 4.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun langkah penuh evaluasi satu diagram pilihan (mis. hamburan 2 &rarr; 3 pada teori &phi;³ orde g³). Latihan: riksa konsistensi dimensi massa [i&#x2133;] = M<sup>4&minus;n</sup> untuk n kaki eksternal pada &lambda;&phi;⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada aturan pohon dan penyusunan integrand loop; teknik evaluasi loop (Feynman parameter, dim-reg) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh topik interaksi skalar dasar pada Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor 1/4! di setiap vertex ruang momentum; faktor faktorial selalu hilang akibat simetrisasi kaki kecuali pada diagram dengan garis identik yang menghasilkan faktor simetri S.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tampang Lintang, Laju Peluruhan, dan Ruang Fase Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan amplitudo Lorentz-invarian &#x2133; dengan dua besaran observabel utama akselerator: laju peluruhan &Gamma; dan tampang lintang diferensial d&sigma;.</p>
  <details>
  <summary><h3>A. Ukuran Ruang Fase Invarian Lorentz Dua-Tubuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk eksplisit faktor ruang fase invarian d&Pi;<sub>2</sub> pada kerangka pusat massa (CM).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi d&Pi;<sub>n</sub> = (2&pi;)⁴&delta;<sup>(4)</sup>(P &minus; &Sigma;k<sub>f</sub>) &Pi;<sub>f=1</sub><sup>n</sup> d³k<sub>f</sub>/[(2&pi;)³ 2E<sub>f</sub>].</li>
    <li>Integrasi d&Pi;<sub>2</sub> pada kerangka CM P = (&radic;s, 0): d&Pi;<sub>2</sub> = [|k<sub>f</sub>| / (16&pi;²&radic;s)] d&Omega;<sub>CM</sub>.</li>
    <li>Integral penuh untuk dua partikel bermassa sama m: &Pi;<sub>2</sub> = [1/(8&pi;)] &radic;(1 &minus; 4m²/s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s = E<sub>CM</sub>² kuadrat energi pusat massa; |k<sub>f</sub>| besar momentum akhir; d&Omega;<sub>CM</sub> sudut ruang diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan integrasi d³k<sub>2</sub> memakai &delta;<sup>(3)</sup>(k<sub>1</sub>+k<sub>2</sub>), lalu konversikan integral radial d|k<sub>1</sub>| menggunakan &delta;(&radic;s &minus; E<sub>1</sub> &minus; E<sub>2</sub>) dan Jacobiaan |d(E<sub>1</sub>+E<sub>2</sub>)/d|k<sub>1</sub>|| = |k<sub>1</sub>|(E<sub>1</sub>+E<sub>2</sub>)/(E<sub>1</sub>E<sub>2</sub>). Rujuk Peskin & Schroeder (1995, Bab 4.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &Pi;<sub>2</sub> untuk peluruhan partikel bermassa M &rarr; m<sub>1</sub> + m<sub>2</sub> (pakai momentum Källén |k<sub>f</sub>| = &lambda;<sup>1/2</sup>(M²,m<sub>1</sub>²,m<sub>2</sub>²)/(2M)). Latihan: periksa limit ultrarelativistik m &rarr; 0 di mana &Pi;<sub>2</sub> &rarr; 1/(8&pi;).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ruang fase tiga-tubuh (plot Dalitz).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus laju peluruhan (Subbab 17.B) dan tampang lintang (Subbab 17.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagian faktor 2 untuk dua partikel akhir identik (seperti &Phi; &rarr; &phi;&phi;) sehingga menghitung ruang fase dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Laju Peluruhan Parsial &Gamma; dan Contoh &Phi; &rarr; &phi;&phi;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu hidup rata-rata partikel skalar tak stabil &tau; = &hbar;/&Gamma; untuk peluruhan dua-tubuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum: &Gamma; = [1/(2M)] &int; d&Pi;<sub>2</sub> |&#x2133;|² &times; (1/S<sub>f</sub>).</li>
    <li>Faktor partikel identik S<sub>f</sub> = 2! jika kedua produk akhir sama.</li>
    <li>Aplikasi pada interaksi g&Phi;&phi;²/2 (&#x2133; = &minus;g): &Gamma; = [g² / (32&pi;M)] &radic;(1 &minus; 4m²/M²).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Gamma; lebar peluruhan (dimensi M<sup>1</sup>); &tau; = 1/&Gamma; waktu hidup rata-rata (satuan natural); S<sub>f</sub> faktor statistik keadaan akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan mengapa amplitudo konstan |&#x2133;|² = g² menghasilkan integral sudut &int; d&Omega; = 4&pi;, lalu gabungkan dengan d&Pi;<sub>2</sub> dan faktor 1/2! untuk menurunkan &Gamma;. Rujuk Schwartz (2014, Bab 5.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan M = 1000 MeV, m = 140 MeV, dan g = 500 MeV. Hitung &Gamma; (dalam MeV) dan konversikan ke waktu hidup &tau; dalam detik (&hbar; = 6,582 &times; 10<sup>&minus;22</sup> MeV&middot;s). Latihan: periksa dimensi massa [&Gamma;] = M<sup>1</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi lebar sempit (narrow-width approximation); tidak membahas koreksi propagator Breit-Wigner penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan amplitudo interaksi g&Phi;&phi;² dari Bab 16.D ke observabel laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi satuan MeV<sup>&minus;1</sup> ke detik memakai &hbar; = 6,582 &times; 10<sup>&minus;22</sup> MeV&middot;s.</p>
  </details>
  <details>
  <summary><h3>C. Tampang Lintang Diferensial d&sigma;/d&Omega; dan Hamburan &lambda;&phi;⁴</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tampang lintang elastis 2 &rarr; 2 dalam kerangka CM untuk teori kuartik &lambda;&phi;⁴ tingkat pohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fluks invarian: d&sigma; = [1/(4E<sub>A</sub>E<sub>B</sub>|v<sub>A</sub>&minus;v<sub>B</sub>|)] |&#x2133;|² d&Pi;<sub>2</sub>.</li>
    <li>Sederhanakan pada CM untuk dua partikel bermassa sama: (d&sigma;/d&Omega;)<sub>CM</sub> = |&#x2133;|² / (64&pi;²s).</li>
    <li>Tampang lintang total &lambda;&phi;⁴ (dengan S<sub>f</sub> = 2!): &sigma;<sub>tot</sub> = &lambda;² / (32&pi;s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma; tampang lintang (dimensi M<sup>&minus;2</sup> atau barn/m²); faktor fluks 4&radic;((p<sub>A</sub>&middot;p<sub>B</sub>)² &minus; m<sub>A</sub>²m<sub>B</sub>²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan |&#x2133;| = &lambda; ke rumus d&sigma;/d&Omega;, integrasikan terhadap 4&pi; steradian, dan bagi dengan faktor identik 2!. Rujuk Peskin & Schroeder (1995, Bab 4.5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan tampang lintang &sigma;<sub>tot</sub> untuk &lambda; = 0,1 dan &radic;s = 1 GeV ke satuan milibarn (1 GeV<sup>&minus;2</sup> &approx; 0,3894 mb). Latihan: verifikasi bahwa d&sigma;/d&Omega; pada teori &lambda;&phi;⁴ tingkat pohon bersifat isotropik (independen sudut hamburan &theta;).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada hamburan elastis dua-ke-dua orde pohon.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan besaran observabel utama teori &lambda;&phi;⁴ yang dirintis sejak Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor identik 1/2! pada integral sudut penuh &int; d&Omega; untuk dua boson identik.</p>
  </details>
  <details>
  <summary><h3>D. Batas Unitaritas Parsial Gelombang-s pada Hamburan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana unitaritas matriks-S (|a<sub>0</sub>| &le; 1) membatasi nilai maksimum konstanta kopling &lambda;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi gelombang parsial: &#x2133;(s, &theta;) = 16&pi; &Sigma;<sub>l=0</sub><sup>&infin;</sup> (2l+1) a<sub>l</sub>(s) P<sub>l</sub>(cos&theta;).</li>
    <li>Batas unitaritas elastis untuk gelombang-s identik: |Re a<sub>0</sub>| &le; 1/2.</li>
    <li>Implikasi bagi &lambda;&phi;⁴: a<sub>0</sub> = &minus;&lambda;/(32&pi;) &rArr; &lambda; &le; 16&pi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>l</sub>(cos&theta;) polinomial Legendre; a<sub>l</sub>(s) amplitudo gelombang parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teorema optik Im &#x2133;(&theta;=0) = [|k|/(8&pi;&radic;s)] &int; d&Omega; |&#x2133;|² pada kasus gelombang-s murni (&#x2133; konstan) dengan faktor identik 1/2! untuk menurunkan Im a<sub>0</sub> = |a<sub>0</sub>|², sehingga lingkaran Argand membatasi |Re a<sub>0</sub>| &le; 1/2. Rujuk Schwartz (2014, Bab 5 &amp; 24).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung batas numerik maksimum &lambda; dari |Re a<sub>0</sub>| &le; 1/2 dan bandingkan dengan batas keabsahan teori gangguan &lambda;/(16&pi;²) &ll; 1. Latihan: jelaskan mengapa teori pohon murni gagal memenuhi Im a<sub>0</sub> = |a<sub>0</sub>|² (seluruh koreksi imajiner datang dari loop!).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sederhana satu saluran elastis gelombang-s.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali syarat unitaritas matriks-S dengan batas parameter model.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas unitaritas pohon berarti teori rusak bila &lambda; = 1; ia hanya menunjukkan bahwa deret gangguan orde pohon tidak lagi memadai saat &lambda; mendekati 16&pi;.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Kinematika Mandelstam dan Batas Fisik Wilayah s-Channel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan daerah kinematika fisik (s, t, u) bagi hamburan elastis skalar bermassa sama m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan sudut hamburan CM: t = &minus;2|k|²(1 &minus; cos&theta;) dan u = &minus;2|k|²(1 + cos&theta;).</li>
    <li>Syarat wilayah fisik s-channel: s &ge; 4m², t &le; 0, u &le; 0.</li>
    <li>Pergantian saluran s &harr; t &harr; u dalam simetri silang (crossing symmetry).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&theta; sudut hamburan di kerangka CM; s, t, u invarian Mandelstam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dari p<sub>1</sub> = (E, 0, 0, k), p<sub>3</sub> = (E, k sin&theta;, 0, k cos&theta;) bahwa t = (p<sub>1</sub>&minus;p<sub>3</sub>)² = &minus;2k²(1&minus;cos&theta;) &le; 0. Tunjukkan bahwa s + t + u = 4m² terpenuhi tepat. Rujuk Peskin & Schroeder (1995, Bab 5.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk hamburan pion-pion pada E<sub>CM</sub> = 500 MeV dan sudut &theta; = 90&deg;, hitung nilai numerik s, t, dan u (dalam MeV²). Latihan: tentukan batas sudut &theta; yang memetakan t = 0 (forward scattering) dan u = 0 (backward scattering).</p>
  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk massa seragam m<sub>1</sub>=m<sub>2</sub>=m<sub>3</sub>=m<sub>4</sub>=m.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan ketrampilan kinematika wajib untuk seluruh perhitungan QFT.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda t = +(p<sub>1</sub>&minus;p<sub>3</sub>)² &gt; 0 pada wilayah fisik hamburan elastis; dalam metrik (+,&minus;,&minus;,&minus;) transfer empat-momentum t dan u selalu non-positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aspek Matematis dan Uji Validitas Kuantisasi Skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum dasar aksiomatik Wightman yang menjamin konsistensi medan skalar, regularisasi pemisahan titik, serta daftar periksa verifikasi.</p>
  <details>
  <summary><h3>A. Ringkasan Aksioma Wightman untuk Medan Skalar Real</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaparkan keempat aksioma Wightman (kovariansi, spektralitas, lokalitas, dan kelengkapan) dalam bahasa fisikawan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>W1: Representasi uniter Poincaré dengan vakum unik |0&rang; dan kondisi spektrum P<sup>0</sup> &ge; 0, P² &ge; 0.</li>
    <li>W2: &phi;[f] adalah operator ber-nilai distribusi terdefinisi pada domain padat D.</li>
    <li>W3: Lokalitas kausal [&phi;[f], &phi;[g]] = 0 jika supp(f) dan supp(g) terpisah spacelike.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f, g &isin; &Sscr;(&#x211D;⁴) fungsi uji Schwartz; supp(f) penyangga fungsi uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pemenuhan seluruh aksioma W1–W3 oleh medan Klein-Gordon bebas bermassa m &gt; 0 memakai hasil Bab 3, 6, dan 8. Rujuk Streater & Wightman dan Weinberg (1995, Bab 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi aksioma mana yang langsung dilanggar oleh: (a) medan takyon m² &lt; 0, (b) medan skalar dengan tanda kinetik negatif (ghost), dan (c) medan non-lokal dengan [&phi;(x), &phi;(y)] &ne; 0 di luar kerucut cahaya. Latihan: tuliskan syarat spektralitas P<sup>&mu;</sup> dalam ruang Minkowski.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan bukti teorema rekonstruksi Wightman.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan rigor matematis atas seluruh konstruksi Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aksioma Wightman hanya hiasan formal; tanpa kondisi spektrum dan lokalitas, pembuktian CPT dan spin-statistik kehilangan pijakannya.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Renormalisasi Medan Skalar sebagai Teori Medan Efektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara modern mengapa suku &phi;⁶, &phi;⁸ atau turunan tinggi dapat diabaikan pada energi jauh di bawah skala cutoff &Lambda;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi operator menurut dimensi massa: &#x2112;<sub>eff</sub> = &#x2112;<sub>ren</sub> + (c<sub>6</sub>/&Lambda;²) &phi;⁶ + (c<sub>8</sub>/&Lambda;⁴) &phi;⁸ + &hellip;</li>
    <li>Penekanan kontribusi operator tak-renormalisabel sebesar (E/&Lambda;)<sup>d<sub>op</sub>&minus;4</sup> pada energi E &ll; &Lambda;.</li>
    <li>Peran parameter telanjang (bare) versus parameter terukur fisik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Lambda; skala energi baru (cutoff fisik); c<sub>2n</sub> koefisien Wilson tak berdimensi orde ~1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir ukuran relatif suku (c<sub>6</sub>/&Lambda;²)&phi;⁶ terhadap (&lambda;/4!)&phi;⁴ pada energi eksperimen E = 1 GeV jika &Lambda; = 1 TeV. Rujuk Schwartz (2014, Bab 15 &amp; 22) dan Weinberg (1995).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji mengapa pada ruang-waktu d = 4 dimensi, suku interaksi (&part;<sub>&mu;</sub>&phi;)⁴ memiliki penekanan (E/&Lambda;)⁴. Latihan: urutkan operator &phi;², &phi;⁴, &phi;⁶, dan &phi;²(&part;&phi;)² berdasarkan derajat kepentingannya pada energi rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung aliran grup renormalisasi &beta;(&lambda;) secara eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bebas dan pohon Buku 33 dengan paradigma fisika partikel modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operator berdimensi tinggi (&gt;4) mustahil muncul di alam; mereka justru muncul secara alami sebagai jejak fisika berenergi lebih tinggi yang tertekan oleh pangkat 1/&Lambda;.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Konversi Satuan SI &harr; Natural untuk Besaran Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan tabel konversi praktis agar mahasiswa dapat berpindah mulus antara satuan natural dan satuan eksperimental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kunci: &hbar;c &approx; 197,327 MeV&middot;fm dan 1 GeV<sup>&minus;2</sup> &approx; 0,38938 mb.</li>
    <li>Konversi energi, panjang, waktu, rapat energi, tekanan, dan tampang lintang.</li>
    <li>Validasi dimensi otomatis dengan memulihkan &hbar; dan c.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&hbar;c = 197,327 MeV&middot;fm; &hbar; = 6,5821 &times; 10<sup>&minus;22</sup> MeV&middot;s; 1 eV = 1,6022 &times; 10<sup>&minus;19</sup> J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pulihkan faktor &hbar; dan c pada tekanan Casimir skalar P = &minus;&pi;²/(480L⁴) sehingga muncul P = &minus;&pi;²&hbar;c/(480L⁴) dengan satuan J/m³ = Pa. Rujuk Peskin & Schroeder (1995, Lampiran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan rapat energi termal P = (&pi;²/90)T⁴ pada suhu T = 300 K (k<sub>B</sub>T &approx; 0,02585 eV) ke satuan Pascal (Pa). Latihan: konversikan massa pion m = 139,6 MeV menjadi panjang gelombang Compton dalam meter dan frekuensi sudut dalam rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Berupa panduan komputasi; tidak memperkenalkan hukum fisika baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan satuan berulang ketika menguji angka numerik di seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan &hbar;c = 197,3 tanpa memperhatikan prefiks energi (MeV&middot;fm versus GeV&middot;fm).</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Diagnostik Enam Kesalahan Umum dalam Kuantisasi Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum enam kekeliruan paling sering terjadi saat mengkuantisasi medan Klein-Gordon beserta cara mendeteksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Mencampur metrik (+,&minus;,&minus;,&minus;) dengan (&minus;,+,+,+).</li>
    <li>2. Lupa syarat waktu-sama pada komutator [&phi;, &pi;] = i&delta;<sup>(3)</sup>.</li>
    <li>3. Mengira D<sub>+</sub>(x&minus;y) lenyap di luar kerucut cahaya (yang lenyap adalah D<sub>+</sub> &minus; D<sub>&minus;</sub>).</li>
    <li>4. Menggunakan normal ordering naif per-geometri pada perhitungan Casimir.</li>
    <li>5. Melupakan faktor identik 1/S<sub>f</sub> pada ruang fase boson akhir.</li>
    <li>6. Salah tanda fasa i&epsilon; pada propagator Feynman vs Retarded.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa diagnostik pra-ujian dan pra-riset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap butir kesalahan, lakukan uji cepat: periksa tanda komponen kinetik, uji limit m &rarr; 0, uji limit non-relativistik, uji dimensi massa, dan uji kesimetrian indeks. Rujuk Peskin & Schroeder (1995, Bab 2 &amp; 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan potongan ekspresi D<sub>F</sub>(p) = 1/(p²+m²&minus;i&epsilon;), identifikasi sekaligus tiga kesalahan konvensi (faktor i, tanda m², dan tanda i&epsilon;) terhadap metrik (+,&minus;,&minus;,&minus;). Latihan: periksa keabsahan formula &int; [d³k/(2&pi;)³] &omega;<sub>k</sub>a<sup>&dagger;</sup>a tanpa normal ordering.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis kendali mutu konseptual; tidak memuat teori baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang evaluasi akhir sebelum pembaca melangkah ke Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji dimensi massa dan tanda metrik sebagai pemeriksaan akhir di setiap derivasi.</p>
  </details>
  <details>
  <summary><h3>E. Mini-Proyek Sintesis: Analisis Penuh Satu Model Medan Skalar Pilihan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca mempraktikkan seluruh alur buku dari Lagrangian klasik hingga prediksi observabel pada satu model terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan model uji: medan skalar real bermassa m dengan interaksi (&lambda;/4!)&phi;⁴ dan rongga batas Dirichlet.</li>
    <li>Tahapan proyek: aksi &rarr; Hamiltonian &rarr; kuantisasi &rarr; propagator &rarr; efek batas &rarr; koreksi termal &rarr; tampang lintang.</li>
    <li>Rubrik ketepatan matematis, konsistensi tanda, dan kejelasan interpretasi fisis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model terpadu: &#x2112; = &frac12;(&part;<sub>&mu;</sub>&phi;)² &minus; &frac12;m²&phi;² &minus; (&lambda;/4!)&phi;⁴.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan tujuh langkah proyek berurutan menggunakan formula Bab 2, 3, 6, 7, 10, 11, 16, dan 17 dengan memilih parameter uji m = 100 MeV, &lambda; = 0,2, L = 1 fm, T = 50 MeV, dan &radic;s = 500 MeV. Rujuk Peskin & Schroeder (1995) dan Schwartz (2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung secara numerik keempat keluaran akhir model: (a) &lambda;<sub>C</sub> dalam fm, (b) taksiran m<sub>eff</sub>(T) termal, (c) &sigma;<sub>tot</sub> dalam mb, dan (d) rasio mL yang menunjukkan apakah efek Casimir teredam eksponensial. Latihan: tuliskan paragraf refleksi mengenai keterbatasan orde pohon proyek tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek berskala ringkas; tidak mensyaratkan kode simulasi kisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh 18 bab sebelumnya dalam satu siklus kerja rekayasa fisika teoretis.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah verifikasi dimensi pada salah satu tahap antara sehingga hasil numerik akhir meleset beberapa orde besaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Penutup, Ringkasan Lintas Bab, dan Jembatan ke Medan Spinor (Buku 34)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memetakan penguasaan tuntas medan skalar Klein-Gordon dan menegaskan transisi terstruktur ke Buku 34 mengenai kuantisasi medan spinor Dirac.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Buku 33: Empat Pilar Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh materi Buku 33 ke dalam empat pilar konseptual utama yang saling menguatkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilar 1 (Kanonisasi &amp; Ruang Fock): Bab 1–5.</li>
    <li>Pilar 2 (Kausalitas, Propagator &amp; Simetri): Bab 6–9.</li>
    <li>Pilar 3 (Vakum Non-Trivial: Batas, Termal, Squeezed &amp; Latar): Bab 10–14.</li>
    <li>Pilar 4 (Interaksi, Soliton &amp; Observabel): Bab 15–18.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pilar penguasaan teori medan skalar Klein-Gordon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun peta ketergantungan konseptual yang menunjukkan bagaimana fungsi dua-titik Bab 6 menjadi simpul utama bagi efek Casimir, suhu hingga, sumber eksternal, dan teori gangguan. Rujuk Weinberg (1995, Vol. I).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lakukan uji keterhubungan: jelaskan dalam 3 kalimat bagaimana sifat nol komutator spacelike [&phi;(x), &phi;(y)] = 0 di Bab 6 terhubung langsung dengan sifat antikomutasi spinor yang akan dihadapi di Buku 34. Latihan: identifikasi satu bab dari tiap pilar yang paling perlu ditinjau ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan struktural tanpa penambahan rumus baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh struktur monograf 19 bab sebelum memetakan Buku 34.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari Bab 16–17 (diagram dan tampang lintang) secara terisolasi tanpa menguasai struktur kausalitas dan fungsi Green Bab 6–7.</p>
  </details>
  <details>
  <summary><h3>B. Apa yang Berubah Ketika Kita Beralih ke Spin-1/2 (Pratinjau Buku 34)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual lima perbedaan mendasar saat meninggalkan medan skalar menuju medan spinor Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gerak orde satu (i&not;&part; &minus; m)&psi; = 0 menggantikan orde dua (□ + m²)&phi; = 0.</li>
    <li>Representasi empat komponen spinor menggantikan skalar satu komponen.</li>
    <li>Aljabar antikomutasi kanonik menggantikan komutasi kanonik.</li>
    <li>Tanda minus energi titik-nol vakum (&minus;2&Sigma;E<sub>p</sub>) dan larangan Pauli.</li>
    <li>Propagator matriks 4&times;4 S<sub>F</sub>(p) menggantikan propagator skalar D<sub>F</sub>(p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi spin-0 (Bose-Einstein) menuju spin-1/2 (Fermi-Dirac).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan secara paralel persamaan Lagrangian, dimensi massa ([&phi;] = M vs [&psi;] = M<sup>3/2</sup>), dan struktur statistik untuk menyiapkan kesiapan mental pembaca memasuki Buku 34. Rujuk Peskin & Schroeder (1995, Bab 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat tabel perbandingan dua kolom (Skalar Buku 33 vs Spinor Buku 34) berisi 6 parameter struktural. Latihan: identifikasi satu sifat fisik dari Buku 33 yang tetap tidak berubah di Buku 34 (mis. mikrokausalitas observabel terukur dan kesamaan massa partikel-antipartikel).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pratinjau konseptual; seluruh penurunan aljabar Clifford dan spinor ditempatkan secara penuh di Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan batas cakupan Buku 33 bersih tanpa menginvasi materi Buku 34.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa asumsi bahwa fungsi korelasi &lang;&psi;&psi;&#772;&rang; bersifat simetris terhadap pertukaran x &harr; y seperti medan skalar.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kesiapan Komprehensif Menuju Buku 34</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan seperangkat soal diagnostik pendek yang menguji penguasaan aljabar dan konsep kunci sebelum naik ke medan spinor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi kuantisasi kanonik dan normal ordering.</li>
    <li>Evaluasi residu kontur Feynman dan kausalitas.</li>
    <li>Evaluasi kinematika Mandelstam dan ruang fase.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kesiapan &ge; 80% benar tanpa membuka catatan konvensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga soal kilat terukur: (1) buktikan kembali [a(k), a<sup>&dagger;</sup>(q)] = (2&pi;)³&delta;<sup>(3)</sup>(k&minus;q) dari [&phi;, &pi;] = i&delta;<sup>(3)</sup>, (2) turunkan tanda residu propagator Feynman untuk t &lt; 0, (3) hitung &sigma;<sub>tot</sub> untuk &lambda;&phi;⁴. Rujuk Schwartz (2014, Bab 2–7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan skor diri pada skala 1–5 untuk masing-masing domain: aljabar Fourier, kontur kompleks, simetri Noether, normal ordering, dan kinematika 2 &rarr; 2. Latihan: jika ada domain berskor &le; 3, kerjakan ulang dua latihan di bab terkait sebelum membuka Buku 34.</p>
  <h4>Batas Cakupan</h4>
  <p>Instrumen diagnostik mandiri; tidak menggantikan ujian komprehensif mata kuliah QFT.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi kompetensi Buku 33 secara operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru mempelajari matriks gamma Dirac padahal masih sering keliru tanda eksponensial e<sup>&plusmn;ik&middot;x</sup> atau metrik Minkowski.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi Cepat Persamaan Kunci Medan Skalar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghimpun dalam satu tempat seluruh persamaan kanonik Buku 33 yang paling sering dirujuk ulang saat membaca literatur QFT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian, Hamiltonian, dan momentum konjugat.</li>
    <li>Ekspansi mode, komutator ruang momentum, dan relasi keadaan satu partikel.</li>
    <li>Seluruh fungsi dua-titik (D<sub>+</sub>, &Delta;, G<sup>(1)</sup>, D<sub>F</sub>, G<sub>R</sub>, G<sub>A</sub>).</li>
    <li>Hasil utama Casimir, Matsubara, dan amplitudo &lambda;&phi;⁴.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar rujuk cepat konvensi (+,&minus;,&minus;,&minus;) dan &hbar; = c = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap persamaan yang dikumpulkan ke tabel memakai konvensi Peskin-Schroeder secara seragam tanpa mencampur faktor (2&pi;)³. Rujuk Peskin & Schroeder (1995, Lampiran Formula Referensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa secara acak tiga persamaan di tabel dengan melakukan uji dimensi massa [M] di kedua ruas. Latihan: cetak atau salin tabel ini sebagai panduan pendamping ketika menyelesaikan soal-soal latihan di Buku 34.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan persamaan referensi; detail penurunan tetap merujuk ke bab asalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan transisi praktis ke buku-buku lanjutan di rumpun Teori Kuantum Medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dari referensi luar tanpa memeriksa tanda metrik atau faktor normalisasi &radic;(2&omega;<sub>k</sub>).</p>
  </details>
  <details>
  <summary><h3>E. Bibliografi Teranotasi dan Rekomendasi Bacaan Lanjutan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan daftar pustaka lengkap Buku 33 disertai panduan singkat kekuatan masing-masing referensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peskin & Schroeder (1995): kekuatan pada komputasi eksplisit, Feynman rules, dan Källén-Lehmann.</li>
    <li>Schwartz (2014): kekuatan pada kejelasan pedagogis, efek Casimir, dan transisi ke integral lintasan.</li>
    <li>Weinberg (1995, Vol. I): kekuatan pada rigor representasi Poincaré, kausalitas, dan CPT.</li>
    <li>Makalah klasik: Klein (1926), Gordon (1926), Pauli & Weisskopf (1934), Derrick (1964).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ISBN, DOI, dan edisi terverifikasi bagi tiga buku teks utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan rujukan tiap bab dengan edisi resmi: Peskin &amp; Schroeder (1995, ISBN 978-0-201-50397-5, DOI 10.1201/9780429503559), Schwartz (2014, ISBN 978-1-107-03473-0, DOI 10.1017/9781139540940), dan Weinberg (1995, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pilih satu bab paralel dari Schwartz (2014) yang membahas efek Casimir (Bab 15) dan bandingkan notasi regulatornya dengan Bab 10 buku ini. Latihan: catat tiga perbedaan konvensi notasi antara Peskin & Schroeder dan Weinberg yang perlu diwaspadai.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar pustaka dikhususkan untuk literatur inti medan skalar dan fondasi QFT.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh 19 bab Buku 33 dengan keterlacakan bibliografis yang penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip makalah atau nomor bab textbook tanpa memverifikasi kecocokan edisi dan konvensi metrik.</p>
  </details>
</details>

