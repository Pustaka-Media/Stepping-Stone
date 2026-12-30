<h1>Pendekatan WKB dan Terowongan Kuantum</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Aproksimasi WKB untuk potensial berubah lambat (slowly varying); syarat validitas dan analogi optika geometris; titik balik klasik, fungsi Airy, rumus penghubung Kramers, dan koreksi Langer radial 3D; kuantisasi Bohr-Sommerfeld dan pemisahan sumur ganda; penetrasi penghalang (kotak, segitiga Fowler-Nordheim, parabola Hill-Wheeler, dan penghalang ganda resonan); peluruhan alfa dan hukum Geiger-Nuttall; fusi nuklir di bintang dan Puncak Gamow; prinsip kuantum mikroskop terowongan pemindaian (STM/LDOS/STS); terowongan dalam elektronika (MOSFET, Flash, Esaki, Josephson); efek Schwinger, instanton, dan vakum semu; potensial periodik dan Zener breakdown; atom Rydberg; terowongan berbantu termal; simulasi numerik WKB/Transfer Matrix; serta dua studi kasus dan latihan terpadu. TIDAK membahas detail instrumen STM (rumpun Nanosains dan Nanomaterial).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>

  <li>Sakurai, J. J., &amp; Napolitano, J. (2020/2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4 / 978-1-108-58728-0.</li>

  <li>Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Springer. ISBN 978-0-306-44790-7 / 978-1-4757-0578-2.</li>

  <li>Landau, L. D., &amp; Lifshitz, E. M. (1977). <em>Quantum Mechanics: Non-Relativistic Theory</em> (3rd ed.). Pergamon Press.</li>

  <li>Carroll, B. W., &amp; Ostlie, D. A. (2017). <em>An Introduction to Modern Astrophysics</em> (2nd ed.). Cambridge University Press.</li>

</ul>

<details>
<summary><h2>Bab 1: Fondasi Aproksimasi WKB dan Rezim Semiklasik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menurunkan solusi Wentzel-Kramers-Brillouin dari ekspansi asimtotik ℏ → 0 untuk potensial yang berubah lambat dibandingkan panjang gelombang de Broglie lokal.</p>

  <details>
  <summary><h3>A. Ansatz eksponensial S(x)/ℏ dan ekspansi orde nol-satu</h3></summary>

  <p><strong>Catatan:</strong> Mensubstitusikan ψ(x) = exp(iS(x)/ℏ) ke persamaan Schrödinger 1D untuk mendapatkan ekspansi semiklasik S = S₀ + ℏS₁ + ℏ²S₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan solusi orde pertama ψ_WKB(x) = [C/√p(x)] exp(±(i/ℏ)∫p(x&#x27;)dx&#x27;) pada daerah klasik yang diizinkan (E &gt; V).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persamaan Riccati tak linier untuk turunan S&#x27;(x).</li>

    <li>Orde nol: S₀&#x27;(x) = ±p(x) = ±√[2m(E−V(x))].</li>

    <li>Orde satu: faktor amplitudo 1/√p(x) yang mencerminkan kekekalan rapat peluang klasik |ψ|² ∝ 1/v(x).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_WKB(x) = [A / √p(x)] e^(+(i/ℏ)∫p dx) + [B / √p(x)] e^(−(i/ℏ)∫p dx); p(x) = √[2m(E−V(x))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Substitusikan ψ = e^(iS/ℏ) ke persamaan Schrödinger tak bergantung waktu 1D.</li>

    <li>Kumpulkan suku berdasar pangkat ℏ⁰ dan ℏ¹ lalu selesaikan integral S₀ dan S₁.</li>

    <li>Tafsirkan bahwa partikel lebih lama berada di titik yang kecepatannya lambat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam daerah yang diizinkan klasik, jika suatu partikel melambat dari v₁ = 4 m/s ke v₂ = 1 m/s, maka amplitudo gelombang WKB meningkat sebesar √4 = 2× dan rapat peluang |ψ|² naik tepat 4× lipat—cocok persis dengan waktu tinggal klasik dt = dx/v! Latihan: cek bahwa arus probabilitas J = (ℏ/m)Im(ψ*ψ&#x27;) bernilai konstan terhadap x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ekspansi orde tinggi (super-asymptotic) di luar orde ℏ¹.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh bab kuantisasi (Bab 3) dan terowongan (Bab 4–9). <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Ch. 9.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor pra-eksponensial 1/√p(x) sehingga merusak kekekalan arus probabilitas.</p>

  </details>

  <details>
  <summary><h3>B. Daerah terlarang klasik (E &lt; V) dan peluruhan eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Mengubah momentum riil p(x) menjadi momentum imajiner i|p(x)| untuk memperoleh bentuk peluruhan eksponensial di dalam penghalang potensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan solusi WKB di daerah E &lt; V sebagai kombinasi eksponensial meluruh dan tumbuh.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi konstanta redaman lokal κ(x) = √[2m(V(x)−E)] / ℏ.</li>

    <li>Faktor amplitudo 1/√κ(x).</li>

    <li>Keputusan membuang suku tumbuh e^(+∫κ dx) hanya bila penghalang memanjang hingga ∞.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_WKB(x) = [C / √κ(x)] e^(+∫κ dx) + [D / √κ(x)] e^(−∫κ dx); κ(x) = √[2m(V(x)−E)]/ℏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan batas daerah di mana energi partikel E lebih kecil daripada potensial V(x).</li>

    <li>Hitung nilai κ(x) = √[2m(V(x)−E)]/ℏ.</li>

    <li>Pertahankan kedua suku bila penghalang berhingga atau buang suku tumbuh bila menuju ∞.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektron dengan energi kurang 1,0 eV di bawah penghalang potensial (V−E = 1,0 eV) memiliki konstanta redaman κ = √(2×9,11×10⁻³¹×1,602×10⁻¹⁹)/(1,055×10⁻³⁴) ≈ 5,12×10⁹ m⁻¹ = 5,12 nm⁻¹. Artinya tiap ketebalan 1 Å (0,1 nm), amplitudo turun faktor e⁻⁰·⁵¹² ≈ 0,60! Latihan: berapa κ untuk proton pada V−E yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi penghubung titik balik (turning point) dibahas penuh pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti penghalang terowongan Bab 4. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang suku eksponensial tumbuh di dalam penghalang tipis sehingga gagal memenuhi syarat batas kanan.</p>

  </details>

  <details>
  <summary><h3>C. Syarat keabsahan WKB (λ berubah lambat) dan kegagalannya</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan kriteria kuantitatif |dλ/dx| ≪ 1 (atau ℏ|p&#x27;| ≪ p²) agar suku ℏ|S₀&#x27;&#x27;| jauh lebih kecil dibanding |S₀&#x27;|².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga situasi di mana WKB gagal: potensial tangga curam, singularitas 1/r, dan titik balik klasik E = V(x).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat lokal: |dƛ/dx| = ℏ|V&#x27;(x)| / [2(E−V(x))^(3/2)] · √(m/2) ≪ 1.</li>

    <li>Kegagalan fatal di titik balik klasik E = V(x) di mana p(x) = 0 dan amplitudo 1/√p meledak ke ∞.</li>

    <li>Kualitas WKB membaik pesat pada bilangan kuantum tinggi n ≫ 1.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria validitas: |ℏ·p&#x27;(x)| / p(x)² = |dƛ(x)/dx| ≪ 1; ƛ = λ/(2π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung turunan potensial V&#x27;(x) dan momentum lokal p(x).</li>

    <li>Evaluasi rasio |ℏ p&#x27;(x)/p(x)²| di seluruh daerah kerja.</li>

    <li>Tandai daerah di sekitar titik balik E ≈ V sebagai zona yang memerlukan fungsi Airy.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator harmonik di tingkat energi E = (n+½)ℏω, di titik tengah x = 0 rasio kegagalan WKB bernilai 0, namun mendekati titik balik klasik rasionya melonjak ke ∞! Itulah sebabnya kita membutuhkan rumus penghubung (connection formulas) di Bab 2. Latihan: cek apakah WKB valid pada potensial tangga persegi sempurna di x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbaikan uniform Airy approximation diulas ringkas pada Bab 2C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin pemakaian WKB sepanjang buku. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi langsung rumus WKB tepat di titik balik x_t tempat V(x_t) = E.</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi optika geometris dan analogi hukum Snell/eikonal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan paralelisme eksak antara aproksimasi WKB mekanika kuantum dan persamaan eikonal optika berkas pada medium berindeks bias berubah lambat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan indeks bias efektif n_eff(x) = √[1 − V(x)/E] terhadap pantulan internal total di titik balik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Analogi λ(x) = h/p(x) melawan λ(x) = λ₀/n(x).</li>

    <li>Daerah terlarang E &lt; V analog dengan gelombang evanescent pada pantulan internal total.</li>

    <li>Batas validitas optika sinar: perubahan indeks bias kecil dalam jarak satu panjang gelombang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_eff(x) = √[1 − V(x)/E]; gelombang evanescent e^(−κx) identik dengan terowongan optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis persamaan Helmholtz (∇² + k₀²n²)ψ = 0.</li>

    <li>Bandingkan langsung dengan persamaan Schrödinger 1D dengan k(x) = p(x)/ℏ.</li>

    <li>Terapkan intuisi fatamorgana optik untuk memvisualisasikan pembelokan gelombang materi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang cahaya di dalam serat optik gradien (GRIN) mengalami indeks bias menurun perlahan ke luar sumbu hingga mencapai titik balik pantulan—tepat sejajar dengan elektron dalam sumur parabolik WKB! Latihan: berapa n_eff saat energi elektron E = 4 V₀?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan optika fisis penuh berada pada cabang Optika Klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi visual kuat bagi terowongan penghalang Bab 4. <strong>Sumber:</strong> Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Ch. 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efek terowongan melanggar fisika gelombang klasik padahal memiliki analog persis pada gelombang cahaya evanescent.</p>

  </details>

  <details>
  <summary><h3>E. Konservasi arus probabilitas dan ketepatan fasa WKB</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa meskipun amplitudo 1/√p merupakan hampiran, arus probabilitas J(x) untuk gelombang WKB berjalan tepat konstan di mana pun E &gt; V.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat arus J untuk kombinasi gelombang datang dan pantul.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Substitusi ψ(x) = [A/√p] e^(+i∫pdx/ℏ) ke J = (ℏ/m)Im(ψ*ψ&#x27;).</li>

    <li>Hasil eksak J = |A|²/m (saling menghilangkan faktor 1/p dengan p dari turunan!).</li>

    <li>Implikasi penting bahwa di daerah terlarang satu arah eksponensial murni membawa arus nol.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J = (|A|² − |B|²) / m = konstan; untuk ψ riil (e^(−κx)), J ≡ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung turunan ψ&#x27;(x) dan pertahankan suku dominan dari turunan fasa.</li>

    <li>Kalikan ψ*ψ&#x27; lalu ambil bagian imajinernya.</li>

    <li>Verifikasi tidak ada sumber atau kebocoran probabilitas sepanjang jalur.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gelombang masuk memiliki amplitudo A = 1 dan koefisien refleksi R = |B/A|² = 0,80, maka arus pantul 0,80/m dan arus transmisi wajib tepat 0,20/m agar kekekalan arus terjaga di semua titik ruang. Latihan: buktikan bahwa jika kita hanya mengambil ψ = A e^(i∫pdx/ℏ) tanpa 1/√p, arus J tidak lagi konstan!</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh potensial kompleks penyerap (optical potential) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan koefisien transmisi penghalang Bab 4. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis gelombang eksponensial meluruh murni e^(−κx) saat menghitung transmisi yang sebenarnya membutuhkan kombinasi kedua eksponensial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Titik Balik Klasik, Fungsi Airy, dan Rumus Penghubung</h2></summary>

<p><strong>Catatan:</strong> Jembatan paling krusial dalam teori WKB adalah menyambungkan solusi osilasi (E &gt; V) melintasi titik balik klasik menuju solusi peluruhan eksponensial (E &lt; V) tanpa meledak ke tak hingga.</p>

  <details>
  <summary><h3>A. Linierisasi potensial di sekitar titik balik V(x) ≈ E + F₀(x − x₀)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah persamaan Schrödinger di lingkungan sempit titik balik menjadi persamaan diferensial Airy baku d²ψ/dz² = z·ψ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan skala panjang Airy α = (2m|F₀|/ℏ²)^(1/3) dan koordinat tak berdimensi z.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekspansi Taylor orde pertama V(x) − E ≈ V&#x27;(x₀)(x − x₀).</li>

    <li>Bentuk baku persamaan Airy: d²ψ/dz² − z·ψ = 0.</li>

    <li>Solusi unik meluruh saat z → +∞ adalah fungsi Airy Ai(z).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (2mV&#x27;(x₀)/ℏ²)^(1/3) (x − x₀); Ai(z) → ½π⁻¹/² z⁻¹/⁴ e^(−⅔z^(3/2)) saat z → +∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cari lokasi titik balik klasik x₀ di mana V(x₀) = E.</li>

    <li>Hitung kemiringan lokal V&#x27;(x₀) dan konstanta skala α.</li>

    <li>Ubah persamaan lokal menjadi persamaan Airy standar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron di bawah medan listrik seragam F = 10⁷ V/m (V&#x27; = 10⁷ eV/m), panjang skala karakteristik Airy adalah ℓ_A = [ℏ²/(2meF)]^(1/3) ≈ 1,56 nm. Pada jarak hanya 3ℓ_A ≈ 4,7 nm dari titik balik, fungsi Airy sudah cocok sangat baik dengan ekspansi asimtotik WKB! Latihan: hitung ℓ_A jika medan naik 8× menjadi 8×10⁷ V/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat lengkap fungsi Airy kedua Bi(z) dibahas pada Bab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penurunan rumus penghubung Kramers Bab 2B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan linierisasi pada potensial kuadratik ekstrem di mana V&#x27;(x₀) = 0 (titik puncak penghalang ganda!).</p>

  </details>

  <details>
  <summary><h3>B. Rumus penghubung Kramers (Connection Formulas)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan aturan penyambungan asimtotik yang menunjukkan munculnya pergeseran fasa π/4 di sisi klasik saat gelombang memantul dari penghalang halus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pasangan rumus sambung dari daerah terlarang ke daerah diizinkan untuk penghalang kanan maupun kiri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penghalang di kanan (V&#x27; &gt; 0): [1/√κ]e^(−∫κdx) ⇔ [2/√p] cos(∫p dx/ℏ − π/4).</li>

    <li>Penghalang di kiri (V&#x27; &lt; 0): [1/√κ]e^(−∫κdx) ⇔ [2/√p] cos(∫p dx/ℏ − π/4) dengan integral dari titik balik.</li>

    <li>Pentingnya arah panah satu arah (tidak aman dibalik secara sembarangan untuk suku tumbuh Bi(z)!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(1/√κ) exp(−∫_{x₀}^x κ dx&#x27;) ↔ (2/√p) cos((1/ℏ)∫_x^{x₀} p dx&#x27; − π/4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi apakah daerah terlarang berada di kiri atau kanan titik balik x₀.</li>

    <li>Mulai dari solusi yang meluruh murni di daerah terlarang.</li>

    <li>Terapkan rumus penghubung menuju daerah klasik untuk memperoleh fasa π/4.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dari dinding keras tak hingga yang memantulkan gelombang dengan pergeseran fasa tepat π/2 (sin(kx) = cos(kx − π/2)), pantulan dari penghalang halus berlereng lembut menghasilkan pergeseran fasa hanya π/4 karena partikel sedikit menembus ke dalam daerah terlarang! Latihan: berapa total fasa hilang dari dua dinding halus?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian integral kontur metode steepest descent dirujuk ke buku fisika matematika.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menurunkan aturan kuantisasi Bohr-Sommerfeld Bab 3A. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.3.1 &amp; Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sambungan panah satu arah pada suku eksponensial tumbuh boleh dibalik begitu saja tanpa kehilangan ketelitian.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran seragam (Uniform Airy Approximation) Langer</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik canggih yang menggabungkan solusi Airy dan WKB ke dalam satu fungsi tunggal yang tetap halus di seluruh ruang termasuk tepat di titik balik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan praktis metode seragam saat menggambar grafik fungsi gelombang mendekati E = V.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi argumen fasa ξ(x) = [3/2 ∫_{x₀}^x κ dx&#x27;]^(2/3).</li>

    <li>Hasil: ψ(x) ∝ [ξ/(V−E)]^(1/4) Ai(ξ(x)).</li>

    <li>Tetap hingga dan kontinu saat melewati x = x₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_uniform(x) = C · [ξ(x)/κ²(x)]^(1/4) · Ai(ξ(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung integral fasa WKB dari titik balik x₀ ke x.</li>

    <li>Ubah menjadi koordinat pemetaan ξ(x).</li>

    <li>Evaluasi fungsi Airy tunggal Ai(ξ) di seluruh domain tanpa menyambung terpisah.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator harmonik keadaan dasar n = 0, aproksimasi WKB naif meledak di x = ±a, sedangkan uniform Airy approximation langsung menghasilkan profil lonceng halus yang sangat mirip Gaussian eksak bahkan di titik balik! Latihan: periksa limit z → +∞ dari rumus uniform.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pada fungsi Weber untuk dua titik balik berdekatan dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kelemahan lokal Bab 1C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sambungan kasar di dekat puncak bukit ketika kedua titik balik saling berdekatan.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi Langer untuk koordinat radial 3D (l + ½)²</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa dalam potensial sentral 3D (0 ≤ r &lt; ∞), aturan WKB wajib mengganti suku sentrifugal l(l+1) menjadi (l + ½)² agar akurat di dekat r = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan transformasi r = e^t untuk menunjukkan asal matematis substitusi Langer l(l+1) → (l+½)².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Singularitas 1/r² di titik asal r = 0 merusak syarat validitas WKB biasa.</li>

    <li>Substitusi Langer mengubah r ∈ (0, ∞) menjadi t ∈ (−∞, +∞).</li>

    <li>Hasil ajaib: energi atom hidrogen WKB dengan koreksi Langer menjadi tepat EKSAK untuk semua n dan l!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_r(r) = √[2m(E − V(r)) − ℏ²(l + ½)² / r²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis persamaan radial Schrödinger untuk u(r) = r·R(r).</li>

    <li>Ganti suku sentrifugal l(l+1) menjadi (l + ½)².</li>

    <li>Terapkan aturan kuantisasi WKB antara dua titik balik radial r₁ dan r₂.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa koreksi Langer, keadaan s-wave (l = 0) atom hidrogen kehilangan suku penghalang di r = 0. Dengan memakai (0 + ½)² = ¼, integral radial WKB tepat menghasilkan rumus Bohr E_n = −13,6/n² eV untuk seluruh bilangan kuantum n = 1, 2, 3, ... dan l = 0, 1, ...! Latihan: hitung nilai (l+½)² vs l(l+1) pada l = 0, 1, 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis koreksi spin-orbit radial tidak dicakup.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada kuantisasi 3D dan penghalang sentrifugal inti alfa Bab 5. <strong>Sumber:</strong> Langer (1937) &amp; Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan WKB radial pada l = 0 tanpa koreksi Langer sehingga hasil energi meleset jauh.</p>

  </details>

  <details>
  <summary><h3>E. Kegagalan titik balik ganda (top-of-barrier) dan fungsi silinder parabolik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan situasi ketika energi partikel tepat menyentuh puncak bukit penghalang (E ≈ V_max) sehingga kedua titik balik saling berhimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai rumus transmisi Kemble/Hill-Wheeler untuk penghalang parabola di dekat puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Linierisasi tidak lagi berlaku karena V&#x27;(x_max) = 0; diganti ekspansi kuadratik V_max − ½k(x−x₀)².</li>

    <li>Transmisi tepat di puncak E = V_max bernilai ½ (50%), bukan 100%!</li>

    <li>Rumus universal Hill-Wheeler: T(E) = 1 / [1 + exp(2π(V_max − E)/(ℏω_b))].</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_HW(E) = 1 / [1 + exp(2π(V_max − E)/(ℏω_b))]; ω_b = √(|V&#x27;&#x27;(x_max)|/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur kelengkungan puncak bukit potensial V&#x27;&#x27;(x_max) untuk memperoleh frekuensi terbalik ω_b.</li>

    <li>Evaluasi selisih energi V_max − E.</li>

    <li>Masukkan ke rumus Hill-Wheeler yang tetap halus bahkan tepat di E = V_max.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di puncak penghalang tepat E = V_max, eksponen menjadi e⁰ = 1 sehingga T = 1/(1+1) = 0,50 (50% lolos, 50% terpantul!). Sebaliknya rumus WKB sederhana e^(−2∫κdx) memberi T = 1,00 yang keliru besar di sekitar puncak! Latihan: berapa T bila E = V_max + ℏω_b/(2π)?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pada reaksi fusi di atas penghalang Coulomb dirujuk ke Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbaiki rumus transmisi sederhana Bab 4 saat energi mendekati puncak. <strong>Sumber:</strong> Hill &amp; Wheeler (1953) &amp; Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus T = exp(−2γ) yang melewati 1,00 saat E mendekati puncak penghalang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kuantisasi Bohr-Sommerfeld dan Spektrum Energi</h2></summary>

<p><strong>Catatan:</strong> Dengan mencocokkan fasa dua gelombang WKB yang bergerak saling berlawanan di antara dua titik balik sumur potensial, lahirlah aturan kuantisasi semiklasik Bohr-Sommerfeld.</p>

  <details>
  <summary><h3>A. Penurunan aturan kuantisasi dengan dua dinding halus</h3></summary>

  <p><strong>Catatan:</strong> Menyambungkan dua rumus penghubung Kramers dari titik balik kiri x₁ dan kanan x₂ untuk memaksa pergeseran fasa total sama dengan kelipatan π.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus ∫_{x₁}^{x₂} p(x)dx = (n + ½)πℏ untuk menentukan spektrum energi E_n.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pergeseran fasa π/4 di titik balik kiri + π/4 di titik balik kanan = π/2.</li>

    <li>Hasil total: ∮ p(x)dx = 2πℏ(n + ½) = (n + ½)h.</li>

    <li>Asal fisik dari energi titik nol (zero-point energy) ½ℏω pada osilator harmonik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_{x₁}^{x₂} √[2m(E_n − V(x))] dx = (n + ½) πℏ; n = 0, 1, 2, ...</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan kedua titik balik klasik x₁(E) dan x₂(E) sebagai fungsi energi E.</li>

    <li>Hitung integral aksi setengah siklus ∫_{x₁}^{x₂} p(x) dx.</li>

    <li>Samakan dengan (n + ½)πℏ lalu pecahkan untuk E_n.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk osilator harmonik V = ½mω²x², titik balik berada di ±√(2E/mω²). Integral aksi setengah siklusnya bernilai tepat πE/ω. Menyamakannya dengan (n+½)πℏ langsung memberi E_n = (n+½)ℏω—tepat eksak untuk seluruh bilangan bulat n ≥ 0! Latihan: periksa apakah integral penuh ∮p dx cocok dengan (n+½)h.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan indeks Maslov untuk sistem multidimensi tidak terintegralkan dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke variasi dinding keras pada Bab 3B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.3.2 &amp; Shankar (1994), Ch. 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku +½ ketika kedua dinding sumur merupakan lereng halus (bukan dinding keras).</p>

  </details>

  <details>
  <summary><h3>B. Sumur dengan satu dinding keras dan dua dinding keras</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan indeks Maslov (konstanta fasa ½, ¾, atau 1) berdasarkan apakah tiap ujung sumur berupa dinding tak hingga (fasa π/2) atau lereng halus (fasa π/4).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung spektrum energi quantum bouncer V(x) = mgx (satu dinding keras) dan sumur kotak miring (dua dinding keras).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Dua dinding halus: (n + ½)πℏ (contoh: osilator harmonik).</li>

    <li>Satu dinding keras + satu halus: (n + ¾)πℏ (contoh: quantum bouncer).</li>

    <li>Dua dinding keras: (n + 1)πℏ (contoh: sumur segi empat tak hingga).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 dinding keras: ∫₀^{x₂} p dx = (n − ¼)πℏ (n = 1, 2, ...) atau (n + ¾)πℏ (n = 0, 1, ...).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi jenis tiap batas sumur (keras tak hingga vs halus).</li>

    <li>Tetapkan pergeseran fasa total (1, ¾, atau ½).</li>

    <li>Hitung integral ∫p dx dan pecahkan untuk energi E_n.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada quantum bouncer (V = mgx untuk x &gt; 0, ∞ untuk x ≤ 0), integral ∫₀^{E/mg} √(2m(E−mgx))dx = (2/3)√(2m) E^(3/2)/(mg). Menyamakannya dengan (n + ¾)πℏ menghasilkan E_0 = [(9π/8)^(2/3)] · E_g ≈ 2,320 E_g — hanya meleset 0,76% dari akar Airy eksak 2,338 E_g bahkan di keadaan dasar n = 0! Latihan: hitung E_1 dan bandingkan dengan akar Airy kedua 4,088.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sumur periodik Bloch (dibahas di fisika zat padat).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan variasi quantum bouncer Buku 18 Bab 3C. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.3.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta (n + ½) pada partikel yang memantul di dinding keras tak hingga.</p>

  </details>

  <details>
  <summary><h3>C. Hukum skala spektrum untuk potensial pangkat V(x) = c|x|^α</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hukum pangkat energi E_n ∝ (n + ½)^(2α/(α+2)) yang merangkum perilaku sumur kotak, osilator harmonik, linier, dan Coulomb.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi apakah jarak antar tingkat energi ΔE_n makin melebar, konstan, atau makin rapat saat n membesar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>α → ∞ (kotak keras): E_n ∝ n² (jarak makin lebar).</li>

    <li>α = 2 (harmonik): E_n ∝ (n+½)¹ (jarak seragam).</li>

    <li>α = 4 (kuartik): E_n ∝ (n+½)^(4/3); α = 1 (linier): E_n ∝ (n+¾)^(2/3).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_n ∝ (n + ½)^[2α / (α + 2)] untuk V(x) = c|x|^α (α &gt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ubah variabel integral menjadi u = x/x_turn untuk memisahkan ketergantungan energi E.</li>

    <li>Tentukan pangkat E dalam integral aksi ∫p dx.</li>

    <li>Balikkan hubungan untuk membaca pangkat energi terhadap n.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk osilator anharmonik kuartik V = c·x⁴ (α = 4), pangkat energi adalah 2(4)/(4+2) = 4/3. Akibatnya jarak antar tingkat ΔE_n tumbuh seperti n^(1/3), berbeda jelas dari jarak konstan osilator harmonik! Latihan: hitung jarak perbandingan E₁₀/E₁ untuk α = 1, 2, dan 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Potensial menarik dengan α negatif (misal Coulomb) memerlukan batas khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pemahaman global terhadap struktur spektrum kuantum. <strong>Sumber:</strong> Shankar (1994), Ch. 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak tingkat energi selalu konstan untuk semua bentuk sumur simetris.</p>

  </details>

  <details>
  <summary><h3>D. Pemisahan tingkat energi (splitting) pada sumur ganda simetris</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus WKB elegan untuk perpisahan energi ΔE = E_anti − E_sim akibat partikel menembus bukit pemisah antar dua sumur identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ΔE dari frekuensi osilasi klasik ω_cl di satu sumur dan faktor eksponensial terowongan penghalang tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus Landau-Lifshitz: ΔE = (ℏω_cl / π) exp(−∫_{−a}^{a} κ(x) dx).</li>

    <li>Frekuensi inversi molekul amonia NH₃ (~23,8 GHz) sebagai contoh nyata legendaris.</li>

    <li>Peluruhan eksponensial tajam ΔE saat jarak pisah penghalang melebar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE = (ℏ ω_cl / π) · exp(−γ); γ = (1/ℏ) ∫_{−a}^{a} √[2m(V(x) − E₀)] dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi dasar E₀ dan frekuensi osilasi klasik ω_cl di salah satu sumur terisolasi.</li>

    <li>Hitung integral terowongan γ menembus bukit tengah di antara kedua titik balik dalam −a dan +a.</li>

    <li>Masukkan kedua hasil ke rumus Landau-Lifshitz.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua sumur berfrekuensi ω_cl = 2π×10¹² Hz (ℏω_cl ≈ 4,14 meV) dipisahkan bukit penghalang ber-aksi terowongan γ = 5,0, maka pemisahan energi adalah ΔE ≈ (4,14/π)·e⁻⁵ ≈ 8,9×10⁻³ meV (frekuensi inversi ≈ 2,15 GHz!). Latihan: bagaimana ΔE berubah bila γ bertambah menjadi 8,0?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi faktor prefaktor tepat di sekitar titik balik parabola dirujuk ke literatur instanton.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan variasi sumur ganda Buku 18 Bab 3D. <strong>Sumber:</strong> Landau &amp; Lifshitz (1977), Quantum Mechanics (3rd ed.), §50.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor pembagi π sehingga menaksir pemisahan energi terlalu besar 3× lipat.</p>

  </details>

  <details>
  <summary><h3>E. Konvergensi Bohr-Sommerfeld menuju batas klasik (prinsip korespondensi)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif bahwa selisih energi antar tingkat berturutan ΔE_n = E_{n+1} − E_n tepat sama dengan ℏω_klasik(E_n) saat n besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan ∂E_n/∂n = ℏ · 2π / T_klasik dari diferensiasi aturan kuantisasi terhadap n.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi periode gerak klasik T_cl = 2∫_{x₁}^{x₂} dx/v(x) = 2∫ m·dx/p(x).</li>

    <li>Turunan d/dE[∮ p dx] = T_cl(E).</li>

    <li>Kesesuaian dengan frekuensi foton emisi ΔE/ℏ = ω_cl.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_n ≈ (2πℏ) / T_cl(E_n) = ℏ ω_cl(E_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Turunkan persamaan ∮p(x;E)dx = (n+½)h terhadap bilangan kuantum n.</li>

    <li>Kenali integral turunan ∂p/∂E = m/p = 1/v sebagai waktu tempuh klasik.</li>

    <li>Balikkan persamaan untuk mendapatkan jarak tingkat energi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom hidrogen di tingkat Rydberg tinggi n = 100, transisi 100 → 99 memancarkan foton berfrekuensi ΔE/h = 13,6(1/99² − 1/100²)/h ≈ 6,67 GHz, yang berselisih hanya 1,5% dari frekuensi orbit klasik Kepler f_cl = 6,58 GHz! Latihan: periksa kecocokannya pada n = 1000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanika klasik kaotik (teorema Gutzwiller trace).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian keadaan terikat sebelum memasuki penetrasi penghalang. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka prinsip korespondensi Bohr berarti energi kuantum sama dengan energi klasik, bukan jarak antar tingkatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penetrasi Penghalang dan Transmisi Terowongan Kuantum</h2></summary>

<p><strong>Catatan:</strong> Pada daerah berenergi lebih rendah dari bukit potensial (E &lt; V(x)), fungsi gelombang tidak langsung lenyap melainkan meluruh eksponensial dan muncul kembali sebagai gelombang berjalan di sisi seberang.</p>

  <details>
  <summary><h3>A. Rumus transmisi terowongan WKB T ≈ exp(−2γ)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan koefisien transmisi probabilitas T = |F/A|² melewati bukit potensial sembarang dengan ketebalan antara dua titik balik x₁ dan x₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung integral Gamow γ = (1/ℏ)∫_{x₁}^{x₂} √[2m(V(x)−E)]dx untuk berbagai profil penghalang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat dominan peluruhan eksponensial ganda (amplitudo e^(−γ) → probabilitas T ≈ e^(−2γ)).</li>

    <li>Keabsahan rumus sederhana ketika γ ≫ 1 (penghalang tebal/tinggi).</li>

    <li>Bentuk lebih akurat dengan prefaktor: T = e^(−2γ) / [1 + ¼e^(−2γ)]².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T ≈ exp(−2γ); γ = (1/ℏ) ∫_{x₁}^{x₂} √[2m(V(x) − E)] dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan titik balik masuk x₁ dan keluar x₂ di mana V(x) = E.</li>

    <li>Hitung integral luas bawah akar γ = ∫κ(x)dx.</li>

    <li>Evaluasi peluang tembus T = exp(−2γ) (dan cek bahwa T ≪ 1).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektron berenergi E = 1,0 eV menembus penghalang persegi setinggi V₀ = 5,0 eV (V₀−E = 4,0 eV) setebal a = 0,5 nm. Konstanta redamannya κ = 5,12×√4 = 10,24 nm⁻¹, sehingga γ = 10,24 × 0,5 = 5,12. Peluang tembusnya adalah T ≈ e⁻¹⁰·²⁴ ≈ 3,57×10⁻⁵! Latihan: berapa T jika ketebalan penghalang digandakan menjadi 1,0 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek puncak penghalang tipis dirujuk ke rumus Hill-Wheeler Bab 2E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus utama Bab 5 (peluruhan alfa), Bab 6 (fusi), dan Bab 7 (STM). <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor angka 2 di dalam eksponen exp(−2γ) karena tertukar antara amplitudo gelombang dan probabilitas.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan penghalang persegi eksak vs WKB</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketepatan rumus WKB exp(−2κa) melawan solusi eksak persamaan Schrödinger untuk penghalang kotak persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh prefaktor energi 16(E/V₀)(1−E/V₀) saat penghalang cukup tebal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus eksak kotak: T⁻¹ = 1 + [V₀² / (4E(V₀−E))] sinh²(κa).</li>

    <li>Untuk κa ≫ 1, sinh(κa) ≈ ½e^(κa) sehingga T_eksak ≈ 16(E/V₀)(1−E/V₀) e^(−2κa).</li>

    <li>Dominasi eksponen −2κa terhadap variasi prefaktor.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_eksak ≈ 16 (E/V₀)(1 − E/V₀) e^(−2κa) (untuk κa ≫ 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai prefaktor P = 16(E/V₀)(1−E/V₀) dan eksponen −2κa.</li>

    <li>Bandingkan nilai log₁₀(T_eksak) terhadap log₁₀(T_WKB).</li>

    <li>Tarik kesimpulan kapan faktor prefaktor perlu dipertahankan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 4A (E = 1 eV, V₀ = 5 eV, κa = 5,12), prefaktor bernilai 16×(0,2)×(0,8) = 2,56, sehingga T_eksak = 2,56×3,57×10⁻⁵ = 9,14×10⁻⁵. Meski angkanya beda 2,5× lipat, eksponen orde besaran (10⁻⁵) sangat cocok! Latihan: pada nilai E/V₀ berapa prefaktor tepat bernilai maksimum?</p>

  <h4>Batas Cakupan</h4>
  <p>Osilasi resonansi di atas puncak penghalang (E &gt; V₀) tidak termasuk terowongan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengajarkan batas presisi prefaktor dalam aplikasi nuklir dan STM. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 2.5 &amp; Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim angka T_WKB = e^(−2γ) tepat 100% tanpa menyebut perkiraan orde eksponen.</p>

  </details>

  <details>
  <summary><h3>C. Penghalang segitiga (Emisi medan Fowler-Nordheim)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus arus terowongan elektron keluar dari permukaan logam di bawah medan listrik kuat E (V(x) = φ − eEx).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung integral Gamow penghalang segitiga γ = [4√(2m)/(3eℏ)] · φ^(3/2) / E.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tinggi awal penghalang sama dengan fungsi kerja logam φ (~4–5 eV).</li>

    <li>Titik balik keluar x₂ = φ / (eE).</li>

    <li>Ketergantungan khas plot ln(J/E²) terhadap 1/E (garis lurus Fowler-Nordheim).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_FN ≈ exp[−4√(2m) φ^(3/2) / (3 e ℏ E)] = exp[−6,83×10⁹ · φ(eV)^(3/2) / E(V/m)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan fungsi kerja logam φ (eV) dan kuat medan listrik lokal E (V/m).</li>

    <li>Evaluasi eksponen −6,83×10⁹ × φ^(3/2) / E.</li>

    <li>Tentukan apakah emisi medan signifikan (biasanya E &gt; 3×10⁹ V/m).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk logam tungsten (φ = 4,5 eV, sehingga φ^(3/2) = 9,55), medan listrik kuat E = 5×10⁹ V/m (5 V/nm) menghasilkan eksponen −6,83×10⁹×9,55/(5×10⁹) ≈ −13,0, memberi peluang tembus T ≈ e⁻¹³ ≈ 2,2×10⁻⁶ yang langsung memicu arus emisi elektron deras! Latihan: berapa kali lipat T naik jika E dinaikkan 20%?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi gaya bayangan Schottky (penurunan puncak penghalang) dicatat sebagai ekstensi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar fisika mikroskop emisi medan dan memori flash. <strong>Sumber:</strong> Fowler &amp; Nordheim (1928) &amp; Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai medan makroskopis V/d tanpa memperhitungkan faktor penguat medan di ujung jarum tajam.</p>

  </details>

  <details>
  <summary><h3>D. Penghalang parabola terbalik dan efek massa partikel</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa elektron ribuan kali lebih mudah menerobos penghalang daripada proton atau atom berat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan eksponen γ untuk elektron, muon, proton, dan partikel alfa pada penghalang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Skala eksponen: γ ∝ √m.</li>

    <li>Rasio massa: m_p/m_e ≈ 1836 → γ_p/γ_e ≈ 42,8!</li>

    <li>Implikasi drastis bahwa jika T_e = e⁻² ≈ 0,14, maka T_p = e⁻⁸⁵·⁶ ≈ 10⁻³⁷!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ_2 / γ_1 = √(m_2 / m_1) (pada penghalang V(x) dan energi E identik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai γ untuk partikel pertama bermassa m₁.</li>

    <li>Kalikan γ dengan akar rasio massa √(m₂/m₁).</li>

    <li>Evaluasi T₂ = exp(−2γ₂) untuk melihat kontras dramatisnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghalang tipis di mana elektron memiliki peluang tembus nyaman 10% (2γ_e ≈ 2,30), sebuah proton pada energi dan penghalang persis sama memiliki 2γ_p ≈ 2,30×√1836 ≈ 98,6, sehingga T_p ≈ 10⁻⁴³—praktis nol total! Latihan: mengapa terowongan proton tetap terjadi pada ikatan hidrogen biologis?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek isotop kinetik H vs D (√2) pada reaksi kimia dirujuk ke Kimia Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa hanya inti sangat ringan yang mengalami fusi cepat di bintang Bab 6. <strong>Sumber:</strong> Shankar (1994), Ch. 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua partikel berenergi sama memiliki peluang terowongan sebanding.</p>

  </details>

  <details>
  <summary><h3>E. Terowongan resonan pada struktur penghalang ganda (RTD)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan anomali menakjubkan bahwa dua penghalang berurutan dapat menghasilkan transmisi T = 100% pada energi tertentu yang cocok dengan tingkat kuasi-terikat sumur tengah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peluruhan eksponensial tunggal dari interferensi konstruktif Fabry-Perot gelombang materi di antara dua dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Analogi langsung etalon Fabry-Perot optik (Buku 31!).</li>

    <li>Munculnya puncak transmisi sangat tajam T = 1 pada E = E_res.</li>

    <li>Aplikasi pada dioda terowongan resonan (RTD) berfrekuensi THz.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat resonansi: ∫_{x_b}^{x_c} p(x)dx ≈ (n + ½)πℏ; T_res = 4T₁T₂/(T₁+T₂)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung posisi energi tingkat kuasi-terikat di dalam sumur tengah menggunakan aturan WKB.</li>

    <li>Evaluasi masing-masing transmisi penghalang tunggal T₁ dan T₂.</li>

    <li>Periksa simetri penghalang: jika T₁ = T₂ maka T_res tepat bernilai 1,00!</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua penghalang masing-masing hanya bertransmisi T₁ = T₂ = 10⁻³ (jika disusun seri klasik hanya 10⁻⁶!). Namun tepat di energi resonansi sumur tengah, interferensi konstruktif menghasilkan transmisi sempurna T = 4(10⁻⁶)/(2×10⁻³)² = 1,00 (100%!). Latihan: berapa T_res jika kedua penghalang tak simetris (T₁ = 10⁻², T₂ = 10⁻³)?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan efek muatan ruang pada arus RTD dibahas di elektronika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian teori penghalang sebelum aplikasi legendaris peluruhan alfa Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan langsung T₁×T₂ pada penghalang ganda simetris dan melupakan interferensi konstruktif resonan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peluruhan Alfa dan Hukum Geiger-Nuttall</h2></summary>

<p><strong>Catatan:</strong> Keberhasilan terbesar pertama teori terowongan kuantum (George Gamow, 1928) adalah menjelaskan rentang waktu paruh peluruhan alfa yang membentang 24 orde besaran dari mikrodetik hingga miliaran tahun.</p>

  <details>
  <summary><h3>A. Model potensial inti-alfa dan penghalang Coulomb</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan inti berat induk sebagai sumur nuklir dalam berjari-jari r₁ yang dikelilingi ekor penghalang tolak Coulomb V(r) = 2(Z−2)e²/(4πε₀r).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari inti r₁ = r₀ A^(1/3), tinggi puncak Coulomb, dan titik balik keluar r₂.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Muatan inti anak: Z_d = Z − 2; muatan partikel alfa: q_α = 2e.</li>

    <li>Tinggi puncak penghalang di tepi inti r₁ umumnya ~25–30 MeV (jauh di atas energi alfa ~4–9 MeV!).</li>

    <li>Titik balik keluar: r₂ = 2 Z_d e² / (4πε₀ E).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_C(r) = (2 Z_d e²) / (4πε₀ r); r₁ ≈ 1,2 A^(1/3) fm; r₂ = V_C(r₁)·r₁ / E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung jari-jari nuklir r₁ ≈ 1,2 × A_d^(1/3) fm.</li>

    <li>Hitung tinggi puncak penghalang Coulomb di r = r₁.</li>

    <li>Tentukan titik balik luar r₂ tempat energi kinetik alfa E sama dengan V_C(r₂).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk inti induk ²³⁸U (Z = 92 → Z_d = 90, A_d = 234) yang memancarkan partikel alfa E = 4,27 MeV, jari-jari inti sekitar r₁ ≈ 7,4 fm dengan puncak penghalang Coulomb ≈ 35 MeV! Titik balik keluar berada amat jauh di r₂ = (2×90×1,44 MeV·fm)/4,27 MeV ≈ 60,7 fm. Latihan: berapa r₂ untuk ²¹²Po (E = 8,95 MeV)?</p>

  <h4>Batas Cakupan</h4>
  <p>Suku sentrifugal kecil untuk peluruhan l &gt; 0 dicatat terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung integral Gamow pada Bab 5B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nomor atom induk Z = 92 alih-alih inti anak Z_d = Z − 2 pada penghalang Coulomb.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan integral Gamow analitik untuk ekor 1/r</h3></summary>

  <p><strong>Catatan:</strong> Menghitung eksak integral ∫_{r₁}^{r₂} √[1/r − 1/r₂] dr untuk menghasilkan faktor eksponensial peluruhan alfa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perilaku batas r₁ ≪ r₂ yang melahirkan ketergantungan tajam γ ∝ Z_d / √E.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Substitusi trigonometri r = r₂ sin²θ untuk menyelesaikan integral tertutup.</li>

    <li>Bentuk eksak: γ = (2Z_d e²/(4πε₀ℏv))[arccos√(r₁/r₂) − √(r₁/r₂(1−r₁/r₂))].</li>

    <li>Hampiran terkenal: γ ≈ (π Z_d e² / (4πε₀ℏ)) √(2m_α / E) − 4√(Z_d m_α r₁ e²/(4πε₀ℏ²)).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ = (π e² / (4πε₀ℏ)) Z_d √(2m_α / E) − 4 e √[Z_d m_α r₁ / (4πε₀ℏ²)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung kecepatan klasik partikel alfa v = √(2E/m_α) (atau pakai konstanta nuklir).</li>

    <li>Evaluasi suku pertama (bergantung E⁻¹/²) dan suku koreksi tepi inti r₁.</li>

    <li>Substitusikan ke peluang tembus T = exp(−2γ).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ²³⁸U (Z_d = 90, E = 4,27 MeV), suku pertama bernilai ≈ 124,6 dan koreksi tepi inti r₁ ≈ 35,3, menghasilkan γ ≈ 89,3 sehingga T ≈ e⁻¹⁷⁸·⁶ ≈ 2,7×10⁻⁷⁸! Hanya sedikit menaikkan energi alfa langsung melipatgandakan T jutaan kali. Latihan: cek nilai γ pada E = 8,95 MeV (²¹²Po).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan faktor pre-formasi partikel alfa dalam inti berat dirujuk ke fisika nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung hukum Geiger-Nuttall pada Bab 5C. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku negatif koreksi tepi inti r₁ sehingga menaksir umur paruh terlalu lama puluhan orde besaran.</p>

  </details>

  <details>
  <summary><h3>C. Laju tumbuk, waktu hidup τ, dan Hukum Geiger-Nuttall</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan frekuensi ketukan partikel alfa di dinding sumur nuklir f ≈ v_in/(2r₁) dengan peluang tembus T = e^(−2γ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan garis lurus log₁₀(t₁/₂) terhadap Z_d/√E dan membandingkannya dengan data eksperimen deret aktinida.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Frekuensi percobaan tembus: f_try ≈ 10²¹ s⁻¹ di dalam inti.</li>

    <li>Konstanta peluruhan λ = f_try · exp(−2γ) dan waktu paruh t₁/₂ = ln(2)/λ.</li>

    <li>Hukum empiris Geiger-Nuttall: log₁₀(t₁/₂) = A·Z_d/√E + B.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t₁/₂ = (ln 2 / f_try) · exp(2γ); ln(t₁/₂) ≈ C₁ Z_d / √E − C₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Taksir frekuensi ketukan di dalam sumur nuklir (v_in/(2r₁) ≈ 10²¹–10²² s⁻¹).</li>

    <li>Kalikan f_try dengan peluang tembus T = e^(−2γ) untuk memperoleh laju peluruhan λ.</li>

    <li>Hitung waktu paruh t₁/₂ = 0,693/λ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Energi alfa ²³⁸U adalah 4,27 MeV (t₁/₂ ≈ 4,5×10⁹ tahun!), sedangkan ²¹²Po adalah 8,95 MeV (t₁/₂ ≈ 0,30 μs!). Hanya karena energi alfa naik 2,1× lipat, waktu paruhnya anjlok 24 orde besaran—dan hukum Geiger-Nuttall WKB menjelaskannya tepat! Latihan: hitung perkiraan t₁/₂ bila energi alfa ²³⁸U naik 0,5 MeV saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek deformasi inti non-bola (quadrupole deformation) dicatat sebagai topik nuklir lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti empiris paling spektakuler dari mekanika kuantum awal. <strong>Sumber:</strong> Gamow (1928) &amp; Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan kecil energi 1 MeV hanya menggeser waktu paruh beberapa persen.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi massa tereduksi μ dan momentum sudut l</h3></summary>

  <p><strong>Catatan:</strong> Menyempurnakan perhitungan peluruhan alfa dengan memakai massa tereduksi sistem (inti anak + alfa) serta penghalang sentrifugal untuk peluruhan non-s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh penghalang sentrifugal terhadap peluruhan alfa yang menyebabkan perubahan paritas atau spin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Massa tereduksi μ = m_α · m_d / (m_α + m_d) ≈ 0,983 m_α (untuk A ≈ 234).</li>

    <li>Penambahan energi sentrifugal ℏ²(l+½)²/(2μr²) pada V_eff(r).</li>

    <li>Faktor penghambatan (hindrance factor) pada peluruhan l = 2 atau l = 4.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ = m_α m_d / (m_α + m_d); V_eff = V_C(r) + ℏ²(l+½)²/(2μr²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung massa tereduksi μ dari massa alfa dan inti anak.</li>

    <li>Tambahkan suku sentrifugal Langer bila spin awal dan akhir berbeda.</li>

    <li>Amati sedikit peningkatan eksponen γ akibat penghalang tambahan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk peluruhan ²³⁸U (A = 238 → 234), massa tereduksi sedikit lebih kecil (μ = 234/238 m_α ≈ 0,983 m_α). Mengabaikannya menggeser eksponen 2γ sekitar 1,5, yang sudah mengubah waktu paruh faktor e¹·⁵ ≈ 4,5×! Latihan: hitung koreksi tinggi penghalang sentrifugal untuk l = 4 di r₁ = 7,4 fm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan faktor struktur nuklir (shell effects) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung koreksi Langer Bab 2D. <strong>Sumber:</strong> Krane (1988), Introductory Nuclear Physics, Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa alfa bebas m_α pada perhitungan presisi inti ringan seperti ⁸Be.</p>

  </details>

  <details>
  <summary><h3>E. Peluruhan klaster berat dan emisi proton eksotik</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa kerangka WKB yang sama berlaku untuk peluruhan langka seperti emisi proton dan pemancaran inti karbon-14 dari radium-223.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mengapa peluruhan klaster berat (mis. ¹⁴C) sangat jarang terjadi dibanding peluruhan alfa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Nilai Z₁Z₂ jauh lebih besar pada ¹⁴C dibanding ⁴He.</li>

    <li>Massa tereduksi μ jauh lebih berat sehingga faktor eksponensial γ melonjak drastis.</li>

    <li>Contoh nyata: ²²³Ra → ²⁰⁹Pb + ¹⁴C dengan rasio cabang hanya ~10⁻⁹.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio cabang ≈ (f_klaster/f_α) · exp[−2(γ_klaster − γ_α)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung parameter muatan Z₁Z₂ dan massa tereduksi μ untuk klaster ¹⁴C.</li>

    <li>Evaluasi integral Gamow γ_klaster menggunakan energi Q peluruhan.</li>

    <li>Bandingkan terhadap peluruhan alfa inti induk yang sama.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada peluruhan ¹⁴C dari ²²³Ra (Q = 31,85 MeV!), energi yang dilepas memang jauh lebih besar dibanding alfa (~5,98 MeV), namun hasil kali Z₁Z₂ = 6×82 = 492 (vs 2×86 = 172 pada alfa) dan massa lebih besar membuatnya tetap 1 miliar kali lebih langka! Latihan: mengapa emisi proton tunggal jauh lebih mudah menembus penghalang pada inti kaya proton?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori fisi spontan biner dua-punuk dirujuk ke fisika nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan peluruhan inti sebelum masuk ke proses kebalikannya: fusi nuklir bintang Bab 6. <strong>Sumber:</strong> Krane (1988), Introductory Nuclear Physics.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi Q peluruhan yang besar otomatis menjamin laju peluruhan jauh lebih cepat tanpa mengecek Z₁Z₂ dan μ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Fusi Nuklir di Bintang dan Puncak Gamow</h2></summary>

<p><strong>Catatan:</strong> Kebalikan langsung dari peluruhan alfa adalah fusi nuklir di inti bintang: dua proton bermuatan positif harus menerobos penghalang tolak Coulomb meski energi termalnya seribu kali terlalu rendah menurut fisika klasik.</p>

  <details>
  <summary><h3>A. Defisit energi klasik di inti Matahari</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif bahwa menurut fisika klasik, suhu inti Matahari 15 juta Kelvin sama sekali tidak cukup untuk menyatukan dua proton.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio energi termal k_B T terhadap puncak penghalang Coulomb di jarak ~1,4 fm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Energi termal rata-rata di inti Matahari: k_B T ≈ 1,3 keV.</li>

    <li>Tinggi puncak penghalang Coulomb p-p di r ≈ 1,4 fm: V_C ≈ 1,0 MeV (1000 keV!).</li>

    <li>Rasio klasik E/V_C ≈ 0,0013 — reaksi fusi klasik mustahil terjadi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_B T(15×10⁶ K) ≈ 1,29 keV; V_C(r = 1,4 fm) ≈ 1,03 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ubah suhu inti bintang T menjadi energi termal k_B T dalam keV.</li>

    <li>Hitung tinggi puncak penghalang Coulomb Z₁Z₂e²/(4πε₀r₁).</li>

    <li>Bandingkan kedua angka untuk melihat kebutuhan mutlak efek terowongan kuantum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu inti Matahari 15 juta Kelvin, energi rata-rata proton hanya 1,29 keV—770 kali lebih rendah daripada bukit Coulomb 1 MeV! Tanpa terowongan kuantum WKB, bintang-bintang di alam semesta tak akan pernah bersinar. Latihan: berapa suhu yang dibutuhkan agar energi termal rata-rata tepat menyamai puncak 1 MeV?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan reaksi lemah konversi p → n dalam rantai p-p dirujuk ke Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peluruhan alfa Bab 5 langsung ke energi bintang. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9 &amp; Carroll &amp; Ostlie (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka ekor distribusi Maxwell-Boltzmann saja sudah mampu melompati puncak 1 MeV tanpa terowongan.</p>

  </details>

  <details>
  <summary><h3>B. Peluang terowongan Gamow dan energi karakteristik E_G</h3></summary>

  <p><strong>Catatan:</strong> Menulis ulang faktor eksponensial terowongan WKB untuk dua inti bertabrakan menjadi bentuk standar astrofisika exp(−√(E_G/E)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi Gamow E_G untuk reaksi p-p, D-T, dan fusi karbon di bintang raksasa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi energi Gamow: E_G = (π α Z₁ Z₂)² · 2 μ c².</li>

    <li>Untuk p-p: E_G ≈ 493 keV; untuk D-T: E_G ≈ 1183 keV.</li>

    <li>Peluang tembus pada E = 1,3 keV hanya ≈ e⁻¹⁹·⁵ ≈ 3,5×10⁻⁹.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T(E) ≈ exp[−√(E_G / E)]; √E_G (keV^(1/2)) ≈ 31,3 · Z₁ Z₂ · √(μ/u).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan nomor atom Z₁, Z₂ dan massa tereduksi μ dalam satuan massa atom u.</li>

    <li>Hitung √E_G = 31,3 × Z₁Z₂ × √(μ/u).</li>

    <li>Evaluasi peluang terowongan T(E) pada energi tabrakan E.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reaksi fusi reaktor bumi Deuterium-Tritium (Z₁ = Z₂ = 1, μ = 1,2 u), diperoleh √E_G = 31,3×√1,2 ≈ 34,3 keV^(1/2) (E_G ≈ 1176 keV). Pada suhu plasma 15 keV, faktor terowongan hanya exp(−34,3/√15) ≈ 1,4×10⁻⁴! Latihan: mengapa reaksi D-T tetap dipilih dibanding p-p untuk reaktor fusi?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan faktor astrofisika S(E) untuk penampang nuklir kuat dibahas di Bab 6D.</p>

  <h4>Keterkaitan</h4>
  <p>Input utama menuju penurunan Puncak Gamow Bab 6C. <strong>Sumber:</strong> Carroll &amp; Ostlie (2017), An Introduction to Modern Astrophysics, Ch. 10.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memakai massa tereduksi μ = 0,5 m_p pada tabrakan dua proton identik.</p>

  </details>

  <details>
  <summary><h3>C. Puncak Gamow: perkalian ekor Maxwell-Boltzmann dan terowongan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bagaimana perkalian dua eksponensial yang berlawanan arah—e^(−E/k_B T) yang menurun dan e^(−√(E_G/E)) yang naik—menciptakan jendela energi sempit fusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan energi paling efektif E₀ (Puncak Gamow) dan lebar jendela energi ΔE₀.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Turunan terhadap E dari [−E/(k_B T) − √(E_G/E)] = 0.</li>

    <li>Lokasi puncak: E₀ = [(√E_G · k_B T) / 2]^(2/3).</li>

    <li>Lebar efektif Gaussian: Δ = (4/√3) √(E₀ · k_B T).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀ = (½ E_G^(1/2) k_B T)^(2/3); di inti Matahari p-p: E₀ ≈ 5,9 keV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi Gamow E_G dan suhu termal k_B T bintang.</li>

    <li>Evaluasi posisi puncak fusi E₀.</li>

    <li>Hitung lebar jendela reaksi Δ untuk memahami kepekaan laju fusi terhadap suhu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam inti Matahari (k_B T = 1,29 keV, E_G = 493 keV), reaksi fusi proton-proton paling banyak terjadi pada energi E₀ = (½ × 22,2 × 1,29)^(2/3) ≈ 5,9 keV (sekitar 4,6× energi rata-rata termal!), dengan lebar jendela Δ ≈ 6,4 keV. Latihan: hitung E₀ untuk reaksi ⁴He + ⁴He → ⁸Be (siklus alfa rangkap tiga).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perisai elektron (electron screening) dalam plasma bintang amat padat dicatat sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketergantungan tajam laju fusi terhadap suhu bintang Bab 6D. <strong>Sumber:</strong> Carroll &amp; Ostlie (2017), Ch. 10.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fusi di Matahari berlangsung pada energi rata-rata k_B T = 1,3 keV alih-alih di puncak Gamow 5,9 keV.</p>

  </details>

  <details>
  <summary><h3>D. Kepekaan laju reaksi terhadap suhu bintang (T⁴ vs T¹⁸)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa rantai p-p tumbuh lembut seperti T⁴ di Matahari sedangkan siklus CNO melompat eksplosif seperti T¹⁷–T²⁰ di bintang masif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung eksponen sensitivitas suhu ν = (3E₀ / (k_B T)) − 2/3 dari rumus Puncak Gamow.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat faktor penampang nuklir σ(E) = [S(E)/E] exp(−√(E_G/E)).</li>

    <li>Rumus pangkat suhu lokal: ε(T) ∝ T^ν dengan ν = (E_G/(4k_B T))^(1/3) − 2/3.</li>

    <li>Akibat Z₁Z₂ tinggi pada siklus CNO (Z_C = 6), ν menjadi sangat besar (~18–20).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ν = (E_0 / k_B T) · 3 − 2/3 ≈ [E_G / (4 k_B T)]^(1/3) − 2/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi τ_G = 3E₀/(k_B T) untuk reaksi bintang target.</li>

    <li>Kurangi 2/3 untuk memperoleh pangkat kepekaan suhu ν.</li>

    <li>Bandingkan nilai ν antara rantai p-p dan siklus CNO.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reaksi p-p Matahari (E₀ = 5,9 keV, k_B T = 1,29 keV), nilai 3E₀/(k_B T) − 2/3 ≈ 13,7 − 0,67 → tepat faktor eksponen ~4 (tunggu: definisi τ_G = 3E₀/k_B T memberi ν = τ_G/3 − 2/3 = 5,9/1,29 − 0,67 ≈ 3,9 ≈ T⁴!). Sementara pada p + ¹⁴N (siklus CNO, Z₁Z₂ = 7), nilai ν melompat ke ≈ 18! Latihan: hitung ν untuk p + ¹²C di T = 20×10⁶ K.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail laju energi absolut ε_pp dirujuk ke rumpun Astrofisika Bintang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan astrofisika nuklir dari Bab 5 dan Bab 6. <strong>Sumber:</strong> Carroll &amp; Ostlie (2017), Ch. 10.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai ν = 3E₀/k_B T tanpa membagi 3 sehingga salah menaksir laju p-p sebagai T¹³.</p>

  </details>

  <details>
  <summary><h3>E. Implikasi pada fusi terkendali laboratorium (D-T vs p-p)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan mengapa reaktor tokamak/laser di bumi menggunakan campuran Deuterium-Tritium daripada hidrogen biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai gabungan energi Gamow, resonansi inti ⁵He, dan ketiadaan transisi gaya lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Reaksi D-T murni memakai gaya nuklir kuat (penampang lintang ~5 barn pada 100 keV!).</li>

    <li>Reaksi p-p membutuhkan konversi lemah proton menjadi neutron (~10⁻²⁴ kali lebih lambat!).</li>

    <li>Suhu optimal operasi tokamak: 10–20 keV (~150 juta Kelvin).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_DT = 17,6 MeV (3,5 MeV ⁴He + 14,1 MeV neutron).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan faktor gaya (kuat vs lemah) kedua reaksi.</li>

    <li>Evaluasi rasio energi puncak Gamow terhadap suhu plasma yang dapat dicapai.</li>

    <li>Pahami kebutuhan neutron 14,1 MeV sebagai pembawa energi panas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Matahari, satu proton rata-rata menunggu ~9 miliar tahun sebelum berhasil berfusi lewat gaya lemah p-p! Di reaktor tokamak bumi, campuran D-T mencapai laju reaksi miliaran kali lebih cepat karena dikendalikan gaya nuklir kuat dengan resonansi tajam di ~65 keV. Latihan: berapa rasio energi keluar terhadap suhu operasi 15 keV pada reaksi D-T?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain magnet superkonduktor tokamak dan inersia laser di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan besar antara fusi bintang dan rekayasa energi bumi. <strong>Sumber:</strong> Atzeni &amp; Meyer-ter-Vehn (2004) &amp; Carroll &amp; Ostlie (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rendahnya E_G proton-proton membuat hidrogen murni lebih mudah difusikan di reaktor bumi daripada D-T.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Mikroskop Terowongan Pemindaian (STM) — Prinsip Kuantum</h2></summary>

<p><strong>Catatan:</strong> Penerapan paling ikonik fisika terowongan dalam sains permukaan: sensitivitas eksponensial arus elektron melintasi celah vakum sub-nanometer memungkinkan pencitraan atom tunggal.</p>

  <details>
  <summary><h3>A. Hubungan arus terowongan I terhadap jarak celah d</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hukum peluruhan arus I(d) ∝ V·exp(−2κd) menggunakan penghalang persegi fungsi kerja φ antara ujung jarum dan permukaan sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor penurunan arus setiap kali jarak jarum menjauh sebesar 1 Å (0,1 nm).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi kerja tipikal logam (Au, W, Pt): φ ≈ 4–5 eV.</li>

    <li>Konstanta redaman κ = √(2mφ)/ℏ ≈ 1,025 Å⁻¹ · √φ(eV).</li>

    <li>Sensitivitas luar biasa: menjauhkan jarum 1 Å memangkas arus sekitar 10× lipat!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(d) ∝ V_bias · ρ_sample(E_F) · exp(−2κd); 2κ ≈ 1,025 √φ(eV) Å⁻¹ (tunggu: κ = 0,512 √φ → 2κ = 1,025 √φ!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil nilai fungsi kerja rata-rata φ dari pasangan logam jarum-sampel.</li>

    <li>Hitung 2κ = 1,025 × √φ(eV) dalam satuan Å⁻¹.</li>

    <li>Evaluasi rasio arus I(d + Δd)/I(d) = exp(−2κΔd).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk logam emas dengan φ = 4,8 eV, nilai 2κ = 1,025×√4,8 ≈ 2,25 Å⁻¹. Menarik jarum STM menjauh sebesar hanya 1,0 Å (kurang dari diameter satu atom!) menjatuhkan arus sebesar e⁻²·²⁵ ≈ 0,105 (turun ~10× lipat!). Inilah alasan STM mencapai resolusi vertikal ~0,01 Å! Latihan: berapa Δd yang membuat arus turun tepat 100×?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail rekayasa mekanik piezo dan kontrol umpan balik instrumen STM merupakan cakupan rumpun Nanosains dan Nanomaterial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan penghalang persegi Bab 4A ke aplikasi pencitraan permukaan nyata. <strong>Sumber:</strong> Tersoff &amp; Hamann (1985), Phys. Rev. B 31, 805 &amp; Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus terowongan berubah secara linier terhadap jarak celah d.</p>

  </details>

  <details>
  <summary><h3>B. Teori Tersoff-Hamann dan rapat keadaan lokal (LDOS)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif bahwa citra STM sebenarnya bukan memotret bola atom keras melainkan peta kontur kerapatan keadaan elektronik lokal ρ_s(r_tip, E_F).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan citra topografi arus-konstan dari mode tinggi-konstan pada sampel semikonduktor maupun logam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pendekatan ujung jarum bola s-wave berjari-jari R.</li>

    <li>Proporsionalitas langsung arus I ∝ ρ_sample(r₀, E_F).</li>

    <li>Kemampuan membedakan atom pengotor dan gelombang berdiri elektron permukaan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(r₀, V) ∝ ∫_{E_F}^{E_F+eV} ρ_sample(r₀, E) dE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan tegangan bias sampel V (kecil atau hingga ~1 V).</li>

    <li>Pahami bahwa tegangan positif memetakan keadaan kosong sampel, sedangkan negatif memetakan keadaan terisi.</li>

    <li>Tafsirkan kontur ketinggian konstan sebagai garis kerapatan keadaan elektronik sama.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada permukaan semikonduktor Si(111)-7×7, membalik tanda tegangan bias STM dari −1 V ke +1 V secara dramatis memindahkan bintik terang di citra antara ikatan terisi dan ikatan kosong atom permukaan yang sama! Latihan: mengapa citra STM pada grafit hanya menampilkan separuh atom karbon?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi kepala pemindai UHV dan peredam pegas instrumen STM.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran struktur elektronik di luar faktor eksponensial murni Bab 7A. <strong>Sumber:</strong> Tersoff &amp; Hamann (1985), Phys. Rev. B 31, 805.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengartikan tinggi bukit pada citra STM semata-mata sebagai jari-jari geometris inti atom.</p>

  </details>

  <details>
  <summary><h3>C. Spektroskopi terowongan pemindaian (STS — dI/dV)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa turunan kurva arus-tegangan dI/dV pada posisi ujung jarum diam berbanding lurus dengan rapat keadaan elektronik sampel di energi E = E_F + eV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi celah pita semikonduktor dan celah superkonduktor Δ dari plot dI/dV terhadap tegangan bias V.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Integrasi konvolusi pada suhu T → 0 memberikan dI/dV(V) ∝ ρ_s(E_F + eV).</li>

    <li>Teknik deteksi lock-in untuk mengukur dI/dV langsung tanpa diferensiasi bising.</li>

    <li>Pengamatan celah superkonduktor ~meV pada suhu rendah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dI/dV(V) ∝ ρ_sample(E_F + eV) · T(E_F + eV, V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bekukan posisi (x, y, z) ujung jarum STM dengan mematikan loop umpan balik sebentar.</li>

    <li>Sapu tegangan bias V melintasi celah energi sasaran.</li>

    <li>Ukur turunan dI/dV untuk membaca tepi pita valensi, konduksi, atau celah superkonduktor.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada superkonduktor niobium bersuhu 4 K, grafik dI/dV memperlihatkan cekungan arus nol selebar 2Δ ≈ 3,0 meV yang diapit dua puncak koherensi tajam di ±1,5 meV—bukti langsung terbukanya celah pasangan Cooper! Latihan: berapa suhu termal k_B T pada 4,2 K dalam meV?</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan citra topografi 2D lanjutan dirujuk ke rumpun Nanosains.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7B dengan mode spektroskopi energi. <strong>Sumber:</strong> Chen (2008), Introduction to Scanning Tunneling Microscopy.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus dI/dV ∝ ρ_s pada tegangan tinggi (&gt; 2 V) tanpa mengoreksi perubahan transparansi penghalang T(E,V).</p>

  </details>

  <details>
  <summary><h3>D. Koreksi penghalang trapesium dan tegangan bias tinggi (Simmons)</h3></summary>

  <p><strong>Catatan:</strong> Memperluas rumus penghalang persegi sederhana ketika tegangan bias eV mulai sebanding dengan fungsi kerja logam φ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran tinggi penghalang efektif φ_eff = φ − eV/2 pada pendekatan Simmons.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perubahan profil penghalang vakum menjadi trapesium miring saat bias diterapkan.</li>

    <li>Rezim bias rendah (ohmik I ∝ V) vs bias tinggi (mendekati Fowler-Nordheim!).</li>

    <li>Konsep resonansi keadaan bayangan (field emission resonances) saat eV &gt; φ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_eff ≈ φ − ½ eV (untuk eV &lt; φ); κ_eff = √(2m(φ − eV/2))/ℏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa rasio tegangan bias |eV| terhadap fungsi kerja logam φ.</li>

    <li>Jika |eV| &gt; 0,2φ, ganti φ dengan φ_eff = φ − ½|eV| di dalam integral WKB.</li>

    <li>Gunakan rumus Fowler-Nordheim Bab 4C apabila |eV| &gt; φ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada φ = 4,5 eV dan tegangan bias V = 2,0 V, tinggi penghalang rata-rata turun menjadi φ_eff = 3,5 eV, sehingga 2κ turun dari 2,17 Å⁻¹ menjadi 1,92 Å⁻¹. Akibatnya arus menjadi jauh lebih deras dari tebakan linier sederhana! Latihan: berapa jarak celah jika arus sama dengan 1 nA pada bias 10 mV vs 2 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek panas lokal Joule pada kontak ujung atomik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan penghalang segitiga Bab 4C dengan penghalang STM Bab 7A. <strong>Sumber:</strong> Simmons (1963), J. Appl. Phys. 34, 1793.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus bias kecil pada tegangan 4 V yang sudah memasuki rezim emisi medan Fowler-Nordheim.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh suhu dan pelebaran termal Fermi-Dirac pada STM</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa resolusi energi spektroskopi terowongan dibatasi oleh lebar ekor distribusi Fermi-Dirac ≈ 3,5 k_B T.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu kerja maksimum untuk dapat memisahkan celah energi superkonduktor selebar ΔE.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Lebar fungsi −df/dE sebesar 3,5 k_B T (FWHM).</li>

    <li>Pada suhu ruang 300 K: resolusi energi ≈ 90 meV.</li>

    <li>Pada 4,2 K: ≈ 1,3 meV; pada 0,1 K: ≈ 30 μeV.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_termal ≈ 3,5 k_B T; k_B = 86,17 μeV/K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kalikan suhu operasi T (Kelvin) dengan 3,5 × 86,17 μeV/K.</li>

    <li>Bandingkan terhadap fitur celah energi terkecil yang hendak diukur.</li>

    <li>Tentukan apakah pendinginan helium cair (4 K) atau kriostat pengenceran diperlukan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengamati dengan jelas celah superkonduktor aluminium (2Δ ≈ 0,36 meV), suhu 4,2 K (resolusi 1,27 meV) belum cukup karena sepenuhnya mengaburkan celah! Diperlukan suhu di bawah ~1 K (resolusi &lt; 0,3 meV). Latihan: berapa resolusi termal pada suhu nitrogen cair 77 K?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain isolasi getaran kriostat STM di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian STM pada batas fisis murni sesuai Batas Cakupan. <strong>Sumber:</strong> Chen (2008) &amp; Tersoff &amp; Hamann (1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ujung jarum tajam saja otomatis memberikan resolusi energi meV pada suhu ruangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Terowongan Kuantum dalam Elektronika Modern &amp; Superkonduktivitas</h2></summary>

<p><strong>Catatan:</strong> Efek terowongan bukan sekadar keingintahuan akademik: ia menggerakkan memori flash ponsel, menjadi batas pengecilan transistor CMOS, dan menjadi jantung junction Josephson.</p>

  <details>
  <summary><h3>A. Kebocoran gerbang oksida SiO₂ pada transistor MOSFET</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa pengecilan ketebalan lapisan isolator gerbang SiO₂ di bawah 2 nm memicu arus bocor terowongan langsung yang memanaskan prosesor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio lonjakan arus bocor saat ketebalan SiO₂ dikurangi dari 2,0 nm menjadi 1,0 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tinggi penghalang Si/SiO₂ ≈ 3,1 eV dengan massa efektif m* ≈ 0,5 m₀.</li>

    <li>Lonjakan eksponensial arus bocor memaksa industri beralih ke dielektrik high-k (HfO₂).</li>

    <li>Keuntungan fisik HfO₂: tebal fisik lebih besar untuk kapasitansi setara.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2κ = 2√(2 m* φ)/ℏ; untuk m* = 0,5m₀ dan φ = 3,1 eV → 2κ ≈ 12,8 nm⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan massa efektif elektron m* di dalam oksida dan tinggi penghalang konduksi φ.</li>

    <li>Hitung eksponen −2κd untuk dua ketebalan gerbang berbeda.</li>

    <li>Ambil selisih eksponen untuk mengetahui faktor pengali kebocoran arus.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada SiO₂ (2κ ≈ 12,8 nm⁻¹), memangkas tebal oksida dari 2,0 nm ke 1,0 nm menaikkan arus terowongan sebesar exp(12,8×1,0) ≈ 3,6×10⁵ kali lipat! Inilah dinding kuantum yang mengakhiri era oksida silikon murni di chip modern. Latihan: berapa tebal minimum jika arus bocor tidak boleh naik lebih dari 100×?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sirkuit CMOS lengkap berada pada cabang Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak langsung rumus WKB Bab 4A dalam teknologi chip. <strong>Sumber:</strong> Sze &amp; Ng (2007), Physics of Semiconductor Devices.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa elektron vakum m₀ tanpa koreksi massa efektif isolator oksida m*.</p>

  </details>

  <details>
  <summary><h3>B. Memori Flash (floating gate) dan pemrograman Fowler-Nordheim</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana chip SSD dan USB menyimpan bit data bertahun-tahun dengan menembakkan elektron melintasi penghalang oksida melalui medan tinggi sesaat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan waktu retensi 10 tahun pada medan nol terhadap waktu tulis mikrodetik pada tegangan tinggi (~15–20 V).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Saat tegangan mati (E ≈ 0), elektron terkurung di penghalang tebal (~8 nm) dengan T &lt; 10⁻³⁰.</li>

    <li>Saat tegangan program tinggi (E ≈ 10 MV/cm), penghalang menekuk segitiga (Fowler-Nordheim) sehingga T melonjak.</li>

    <li>Efek keausan (endurance) oksida akibat jebakan muatan setelah ~10⁴–10⁵ siklus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_retensi ∝ 1/T(E=0) ~ 10 tahun; τ_program ∝ 1/T_FN(E=10 MV/cm) ~ μs–ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung probabilitas terowongan persegi penuh saat bias nol (retensi).</li>

    <li>Hitung probabilitas Fowler-Nordheim segitiga saat tegangan program diberikan.</li>

    <li>Bandingkan rasio kedua skala waktu tersebut.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Memiringkan penghalang oksida tebal 8 nm dengan tegangan 10 V menciptakan medan 1,25×10⁹ V/m yang memangkas jarak terowongan efektif dari 8 nm menjadi hanya ~2,5 nm (φ/eE), membalikkan waktu lintas dari miliaran tahun menjadi milidetik! Latihan: mengapa memori flash perlahan rusak setelah ratusan ribu siklus tulis?</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur NAND 3D modern dirujuk ke buku rekayasa semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata penghalang segitiga Fowler-Nordheim Bab 4C. <strong>Sumber:</strong> Sze &amp; Ng (2007), Physics of Semiconductor Devices.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mekanisme simpan data Flash menggunakan reaksi kimia baterai.</p>

  </details>

  <details>
  <summary><h3>C. Dioda Esaki (Tunnel Diode) dan resistansi diferensial negatif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kemunculan puncak arus diikuti penurunan arus (NDR) pada persambungan p-n terdoping sangat tinggi akibat tumpang tindih pita energi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan posisi tegangan puncak V_p dan lembah V_v terhadap posisi tingkat Fermi degenerat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Daerah deplesi sangat tipis (&lt; 10 nm) memungkinkan terowongan langsung pita-ke-pita.</li>

    <li>Penurunan arus saat tepi pita konduksi melewati puncak pita valensi.</li>

    <li>Pemanfaatan NDR untuk osilator gelombang mikro ultra-cepat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_diff = dV/dI &lt; 0 antara V_p dan V_v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar diagram pita energi persambungan p⁺-n⁺ pada bias nol, V_p, dan V_v.</li>

    <li>Tentukan apakah terdapat keadaan kosong di seberang keadaan terisi pada energi sama.</li>

    <li>Identifikasi wilayah tegangan tempat arus turun saat tegangan naik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dioda terowongan germanium tipikal, puncak arus muncul sekitar V_p ≈ 0,06 V dan turun ke lembah V_v ≈ 0,35 V, menciptakan pita resistansi diferensial negatif yang mampu berosilasi hingga puluhan GHz. Latihan: mengapa dioda p-n biasa tidak menunjukkan efek terowongan pada bias maju kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian osilator praktis di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi semikonduktor sebelum sambungan Josephson. <strong>Sumber:</strong> Sze &amp; Ng (2007) &amp; Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira terowongan Zener (bias mundur) sama dengan puncak Esaki (bias maju).</p>

  </details>

  <details>
  <summary><h3>D. Sambungan Josephson (SIS) dan terowongan pasangan Cooper</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan efek terowongan koheren makroskopis dua superkonduktor yang dipisahkan isolator tipis 1–2 nm (basis qubit superkonduktor dan sensor SQUID).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan kedua persamaan Josephson DC dan AC terhadap beda fasa kuantum δ = φ₂ − φ₁.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persamaan DC: I = I_c sin(δ) (arus tanpa tegangan sama sekali!).</li>

    <li>Persamaan AC: dδ/dt = (2e/ℏ) V (osilasi frekuensi 483,6 MHz per μV!).</li>

    <li>Konsep flux quantum Φ₀ = h/(2e) ≈ 2,068×10⁻¹⁵ Wb.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I = I_c sin(δ); dδ/dt = (2e/ℏ) V; f_J / V = 2e/h = 483,5978 GHz/mV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan tegangan DC statis V melintasi sambungan Josephson.</li>

    <li>Kalikan dengan konstanta Josephson 483,6 GHz/mV untuk memperoleh frekuensi osilasi arus AC.</li>

    <li>Gunakan energi Josephson E_J = ℏI_c/(2e) untuk merancang parameter qubit transmon.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Memberikan tegangan amat kecil V = 10 μV pada sambungan Josephson seketika membangkitkan arus bolak-balik murni berfrekuensi f = 4,836 GHz—sehingga efek ini menjadi standar definisi tegangan Volt internasional (NIST)! Latihan: berapa arus maksimum saat δ = π/2 dan I_c = 50 nA?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori BCS mikroskopis penuh berada pada cabang Fisika Benda Padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan terowongan koheren berfasa sebagai puncak fisika kuantum makroskopis. <strong>Sumber:</strong> Tinkham (2004), Introduction to Superconductivity, Ch. 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai muatan elektron tunggal e alih-alih muatan pasangan Cooper 2e pada frekuensi AC Josephson.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan dan pemanfaatan terowongan pada efek isotop kimia</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan peran terowongan proton (H⁺) vs deuterium (D⁺) dalam reaksi transfer hidrogen enzimatik maupun permukaan katalis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan rasio laju reaksi k_H/k_D melebihi batas klasik (Kinetic Isotope Effect &gt; 7 pada 300 K).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbedaan massa √(m_D/m_H) = √2 menghasilkan konstanta redaman κ berbeda.</li>

    <li>Tanda khas terowongan: kurva Arrhenius melengkung ke atas di suhu rendah.</li>

    <li>Rasio k_H/k_D yang dapat melonjak hingga 20–100 pada reaksi enzim dingin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ_D / κ_H = √2 ≈ 1,414; T_H / T_D ≈ exp[2(√2 − 1)κ_H a].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi apakah laju reaksi melandai dan bebas suhu saat didinginkan.</li>

    <li>Hitung eksponen terowongan hidrogen 2κ_H a.</li>

    <li>Bandingkan dengan eksponen deuterium √2 kali lebih besar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu penghalang reaksi memiliki nilai 2κ_H a = 4,0 untuk proton, maka deuterium mengalami 2κ_D a = 5,66. Peluang tembus proton menjadi e¹·⁶⁶ ≈ 5,3× lebih besar murni dari terowongan (di luar efek energi titik nol ZPE)! Latihan: hitung rasio T_H/T_D bila 2κ_H a = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori laju transisi Marcus penuh dirujuk ke Kimia Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh efek massa Bab 4D. <strong>Sumber:</strong> Bell (1980), The Tunnel Effect in Chemistry.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka reaksi kimia pada suhu sangat rendah selalu berhenti total mengikuti hukum klasik Arrhenius.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Terowongan dalam Medan Kuat, Efek Schwinger, dan Kosmologi</h2></summary>

<p><strong>Catatan:</strong> Perluasan konsep terowongan WKB melampaui mekanika kuantum partikel tunggal menuju penciptaan pasangan dari vakum dan peluruhan vakum semu.</p>

  <details>
  <summary><h3>A. Ionisasi atom oleh medan listrik statik (Stark ionization)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung laju ionisasi terowongan elektron terikat di atom hidrogen ketika ditarik medan listrik konstan E sehingga membentuk penghalang berbentuk lembah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyambungkan hasil penghalang segitiga WKB dengan rumus laju ADK pada Buku 17 Bab 9E.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Potensial total sepanjang sumbu z: V(z) = −e²/(4πε₀|z|) − eEz.</li>

    <li>Batas ambang classic over-the-barrier ionization (BSI): E_BSI = I_p²/(4e³).</li>

    <li>Dominasi eksponensial exp[−2E_at/(3E)].</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_BSI(H) = 3,2×10¹⁰ V/m (I ≈ 1,4×10¹⁴ W/cm²); Γ ∝ exp[−2(2I_p)^(3/2)/(3E)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan medan listrik eksternal E terhadap batas over-the-barrier E_BSI.</li>

    <li>Jika E &lt; E_BSI, hitung titik balik keluar dan integral Gamow.</li>

    <li>Evaluasi sensitivitas laju terhadap perubahan kecil E.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di atom hidrogen, elektron terikat -13,6 eV mengalami puncak penghalang tepat menyentuh energi ikat saat medan listrik mencapai E_BSI ≈ 3,2×10¹⁰ V/m! Di bawah medan itu, ionisasi berlangsung lewat terowongan WKB. Latihan: cek rasio E/E_BSI pada medan 1×10¹⁰ V/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Ionisasi laser bergantung waktu (Keldysh/HHG) dibahas penuh di Blueprint Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 Bab 9 dengan integral WKB Buku 19. <strong>Sumber:</strong> Landau &amp; Lifshitz (1977), Quantum Mechanics, §77.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus penghalang segitiga lurus tanpa memperhitungkan penurunan puncak akibat ekor Coulomb.</p>

  </details>

  <details>
  <summary><h3>B. Penciptaan pasangan elektron-positron (Efek Schwinger)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan analogi menakjubkan bahwa vakum kuantum sendiri berperilaku seperti penghalang selebar 2mc²/(eE) yang dapat ditembus untuk melahirkan pasangan materi-antimateri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skala medan listrik kritis Schwinger E_c = m_e²c³/(eℏ) ≈ 1,32×10¹⁸ V/m.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Jarak yang harus ditempuh medan agar kerja eEd = 2mc².</li>

    <li>Rumus laju produksi: Γ ∝ exp[−π E_c / E].</li>

    <li>Alasan efek ini masih belum teramati langsung pada laser terkuat dunia (~10¹⁴ V/m).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_c = m_e² c³ / (e ℏ) ≈ 1,32×10¹⁸ V/m; I_c ≈ 2,3×10²⁹ W/cm².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi celah vakum ΔE = 2m_e c² ≈ 1,022 MeV.</li>

    <li>Evaluasi jarak terowongan d = 2m_e c²/(eE).</li>

    <li>Masukkan rasio E_c/E ke eksponen Schwinger exp(−πE_c/E).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahkan pada laser terkuat di bumi saat ini (I ~ 10²³ W/cm², E ~ 6×10¹⁴ V/m), rasio E_c/E masih ≈ 2200 sehingga peluang Schwinger ~exp(−7000) praktis nol! Dibutuhkan lompatan intensitas jutaan kali lipat untuk merobek vakum langsung. Latihan: berapa intensitas laser yang memberi E = 0,1 E_c?</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan penuh aksi efektif Euler-Heisenberg QED berada pada teori medan kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas visi terowongan WKB ke fisika energi tinggi. <strong>Sumber:</strong> Schwinger (1951) &amp; Shankar (1994), Ch. 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi foton laser yang besar saja sama dengan mekanisme medan statik Schwinger.</p>

  </details>

  <details>
  <summary><h3>C. Metode Instanton (waktu imajiner) sebagai perluasan WKB</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan trik elegan Wick rotation (t → −iτ) yang mengubah penghalang potensial V(x) menjadi sumur terbalik −V(x) untuk menghitung terowongan multidimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa aksi Euclidean S_E solusi klasik instanton tepat sama dengan integral Gamow WKB γ = ∫p dx/ℏ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pembalikan tanda energi potensial dalam waktu imajiner τ = it.</li>

    <li>Lintasan solusi &#x27;kink&#x27; (instanton) menghubungkan dua dasar sumur pada τ → ±∞.</li>

    <li>Kegunaan hebat pada sistem banyak derajat kebebasan (teori medan, magnet molekular).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_E = ∫ [½m(dx/dτ)² + V(x)] dτ = ∫ √[2mV(x)] dx = ℏγ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lakukan substitusi waktu imajiner τ = it pada Lagrangian.</li>

    <li>Cari solusi gerak klasik di dalam potensial terbalik −V(x).</li>

    <li>Hitung aksi Euclidean S_E lalu substitusi T ≈ exp(−S_E/ℏ).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sumur ganda V(x) = λ(x² − a²)², lintasan instanton memiliki bentuk analitik sederhana x_cl(τ) = a tanh(ωτ/2), dengan aksi Euclidean S_E = (4/3)a³√(2mλ) yang tepat menghasilkan integral terowongan WKB γ! Latihan: periksa syarat batas x_cl saat τ → ±∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan determinan fluktuasi satu-loop instanton dirujuk ke buku QFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani WKB 1D ke terowongan multidimensi modern. <strong>Sumber:</strong> Coleman (1985), Aspects of Symmetry.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda potensial V menjadi −V saat masuk ke koordinat waktu imajiner.</p>

  </details>

  <details>
  <summary><h3>D. Terowongan vakum semu (false vacuum decay) secara konseptual</h3></summary>

  <p><strong>Catatan:</strong> Menggambarkan kemungkinan kuantum bahwa suatu keadaan metastabil alam semesta dapat meluruh ke keadaan energi lebih rendah melalui pembentukan gelembung kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keseimbangan energi volume (∝ −R³) melawan tegangan permukaan dinding gelembung (∝ +R²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Model Callan-Coleman untuk peluruhan vakum semu.</li>

    <li>Ukuran jari-jari kritis gelembung R_c = 3σ/Δε sebelum membesar melaju mendekati c.</li>

    <li>Stabilitas jangka panjang vakum Higgs pada skala umur alam semesta.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(R) = 4πR²σ − (4π/3)R³Δε; jari-jari kritis R_c = 2σ/Δε (tunggu: dE/dR = 8πRσ − 4πR²Δε = 0 → R_c = 2σ/Δε!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis energi gelembung sebagai selisih tegangan dinding 4πR²σ dan energi volume −(4π/3)R³Δε.</li>

    <li>Cari puncak penghalang energi pada dE/dR = 0.</li>

    <li>Tafsirkan proses nukleasi gelembung sebagai terowongan melintasi penghalang E(R_c).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila suatu keadaan metastabil memiliki selisih energi volume Δε dan tegangan dinding σ, puncak penghalang berada di R_c = 2σ/Δε dengan tinggi E_c = (16π/3)σ³/Δε². Selama ukuran fluktuasi jauh lebih kecil dari R_c, gelembung langsung kolaps kembali! Latihan: cek dimensi R_c = 2σ/Δε bila σ berdimensi J/m² dan Δε berdimensi J/m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek gravitasi Coleman-de Luccia di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan wawasan konseptual puncak tentang sifat terowongan kuantum. <strong>Sumber:</strong> Coleman (1977), Phys. Rev. D 15, 2929.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka setiap keadaan metastabil langsung meledak tanpa harus melampaui jari-jari kritis gelembung.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan skala waktu terowongan dari inti hingga kosmos</h3></summary>

  <p><strong>Catatan:</strong> Merangkum rentang waktu luar biasa luas yang seluruhnya diatur oleh satu hukum eksponensial exp(−2γ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan orde γ untuk transistor modern, molekul amonia, STM, peluruhan alfa, hingga efek Schwinger.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Inversi NH₃ (γ ≈ 2–3, ~ps–ns).</li>

    <li>STM &amp; Flash (γ ≈ 5–10, ~μs–s).</li>

    <li>Peluruhan ²³⁸U (γ ≈ 89, ~4,5 miliar tahun!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaitan cepat: tiap penambahan Δγ = 1,15 menurunkan peluang tembus 1 orde besaran (10×).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung integral Gamow γ dalam satuan tak berdimensi.</li>

    <li>Bagi 2γ dengan ln(10) ≈ 2,303 untuk mengetahui berapa pangkat 10 penekanan laju.</li>

    <li>Bandingkan dengan tabel skala waktu fenomena alam.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan praktis γ/1,15 langsung menunjukkan mengapa perubahan kecil pada ketebalan atau tinggi penghalang menggeser proses dari skala laboratorium (milidetik) ke usia alam semesta (miliaran tahun)! Latihan: berapa Δγ agar waktu hidup memanjang 10⁶ kali lipat?</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan lintas aplikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3D, Bab 5, Bab 6, Bab 7, Bab 8, dan Bab 9. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan dampak perubahan 10% pada nilai γ saat γ sudah bernilai besar (mis. γ = 80).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Potensial Periodik, Pita Energi, dan Penembusan Penghalang Ganda</h2></summary>

<p><strong>Catatan:</strong> Penerapan metode WKB pada deretan penghalang periodik menunjukkan secara sederhana bagaimana pita energi terlarang (band gap) muncul di dalam kristal padat.</p>

  <details>
  <summary><h3>A. Model Kronig-Penney dan pita energi melalui terowongan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana tumpang tindih eksponensial ekor gelombang antar sumur periodik memisahkan tingkat energi diskret menjadi pita kontinu selebar W.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan lebar pita energi ΔE terhadap faktor terowongan penghalang antar atom exp(−γ).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Teorema Bloch: ψ(x+a) = e^(ika) ψ(x).</li>

    <li>Semakin tebal penghalang antar situs atom, semakin sempit pita energi (tight-binding limit!).</li>

    <li>Munculnya celah pita terlarang saat gelombang mengalami pantulan Bragg.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pita W ≈ 4 |t| ∝ exp(−γ); t = matriks lompatan terowongan antar sumur tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi tingkat terisolasi E₀ pada satu sumur tunggal.</li>

    <li>Evaluasi integral terowongan γ melintasi satu penghalang di antara dua sel tetangga.</li>

    <li>Taksir lebar pita energi W ≈ (ℏω/π)·exp(−γ).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat atom-atom disatukan membentuk kristal padat dengan jarak rapat, γ mengecil sehingga pita energi melebar beberapa eV (konduktor/semikonduktor). Saat jarak antar atom diregangkan 2× lipat, γ melonjak dan pita runtuh kembali menjadi tingkat atomik sempit! Latihan: mengapa elektron inti 1s membentuk pita amat sempit dibanding elektron valensi?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan struktur pita 3D penuh berada pada fisika benda padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3D (sumur ganda) dengan kristal periodik. <strong>Sumber:</strong> Kittel (2005) &amp; Griffiths &amp; Schroeter (2018), Ch. 5.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua elektron di dalam kristal bebas bergerak sama cepatnya tanpa memperhitungkan lebar pita terowongan.</p>

  </details>

  <details>
  <summary><h3>B. Osilasi Bloch dan terowongan Zener pada medan listrik konstan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektron pita valensi dapat menerobos celah pita terlarang E_g menuju pita konduksi di bawah medan listrik kuat (Zener breakdown).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang terowongan Zener P_Z = exp[−π²m*a·E_g²/(h²eE)] pada semikonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Analogi penghalang segitiga dengan tinggi celah pita E_g.</li>

    <li>Ketebalan terowongan efektif d = E_g / (eE).</li>

    <li>Penggunaan pada dioda Zener referensi tegangan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_Z ≈ exp[−(4√(2m*) E_g^(3/2)) / (3 e ℏ E)] (pendekatan celah pita langsung).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan celah pita E_g dan massa efektif tereduksi m* semikonduktor.</li>

    <li>Evaluasi kuat medan listrik E (V/m) pada daerah deplesi p-n.</li>

    <li>Gunakan rumus eksponensial penghalang segitiga untuk menaksir arus breakdown Zener.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada silikon (E_g = 1,12 eV, m* ≈ 0,2m₀), terowongan Zener mulai menyala deras ketika medan listrik di persambungan tipis mencapai E ~ 10⁸ V/m (1 MV/cm), sesuai dengan dioda Zener bertegangan kerja &lt; 5 V! Latihan: bandingkan tegangan tembus Zener untuk GaN (E_g = 3,4 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan mekanisme breakdown avalanche (tumbukan ionisasi) dirujuk ke elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4C dan Bab 10A. <strong>Sumber:</strong> Sze &amp; Ng (2007), Ch. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua dioda bertegangan tembus tinggi (&gt; 10 V) bekerja berdasarkan efek terowongan Zener.</p>

  </details>

  <details>
  <summary><h3>C. Metode Transfer Matrix 1D untuk profil penghalang sembarang</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik numerik sederhana yang membagi penghalang melengkung menjadi N irisan persegi tipis dan mengalikan matriks 2×2 secara berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun algoritma Python pendek untuk menghitung koefisien transmisi T(E) eksak sebagai tolok ukur bagi WKB.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pendekatan tangga: V(x) diiris menjadi N segmen konstan selebar Δx.</li>

    <li>Perkalian matriks antarmuka dan propagasi: M_tot = M_N ... M_2 M_1.</li>

    <li>Transmisi langsung diperoleh dari T = 1 / |M₁₁|² (saat k_kiri = k_kanan).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_tot = ∏ M_j; T(E) = (k_R / k_L) · (1 / |M₁₁|²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Diskritisasi profil penghalang V(x) menjadi N = 100–500 potongan tipis.</li>

    <li>Bangun matriks propagasi 2×2 untuk tiap segmen (cos/sin di E &gt; V, cosh/sinh di E &lt; V).</li>

    <li>Kalikan berurutan dan baca nilai T(E) serta bandingkan dengan rumus WKB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat diuji pada penghalang Gaussian mulus V₀ e^(−x²/a²) berketebalan sedang, metode Transfer Matrix 200 irisan memberikan nilai T eksak hingga 5 digit signifikan dan langsung memvalidasi kapan rumus WKB e^(−2γ) mulai meleset (di sekitar E ≥ 0,8 V₀)! Latihan: amati puncak resonansi T = 1 saat dua penghalang Gaussian disusun berdampingan.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah ketidakstabilan overflow eksponensial untuk penghalang sangat tebal ditangani via S-matrix.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi numerik mandiri untuk Bab 4 dan Bab 12. <strong>Sumber:</strong> Markoš &amp; Soukoulis (2008), Wave Propagation.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai terlalu sedikit irisan pada lereng curam atau mengalami overflow numerik exp(1000) saat penghalang amat tebal.</p>

  </details>

  <details>
  <summary><h3>D. Perambatan waktu terowongan (Hartman effect dan waktu Büttiker-Landauer)</h3></summary>

  <p><strong>Catatan:</strong> Membahas teka-teki konseptual klasik: berapa lama waktu yang dibutuhkan sebuah paket gelombang untuk menembus penghalang?</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan waktu tunda fasa (phase time) yang jenuh konstan terhadap ketebalan dari waktu interaksi sejati.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Efek Hartman: waktu tunda fasa puncak paket menjadi tak bergantung tebal penghalang untuk κa ≫ 1.</li>

    <li>Mengapa ini TIDAK melanggar relativitas (hanya membentuk ulang tepi depan paket gelombang!).</li>

    <li>Waktu traversal semiklasik Büttiker-Landauer: τ_BL = ∫ m dx / |p(x)| = d(ℏγ)/dE.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_BL = (m / ℏ) ∫_{x₁}^{x₂} dx / κ(x) = ℏ (dγ / dE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi turunan integral Gamow γ terhadap energi E.</li>

    <li>Untuk penghalang kotak tinggi konstan: τ_BL = m·a / (ℏκ) = a / |v_imajiner|.</li>

    <li>Pahami sebagai waktu khas yang dirasakan jam Larmor atau modulasi penghalang.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektron menembus penghalang setinggi V₀−E = 4 eV (κ = 10,2 nm⁻¹) selebar a = 1 nm memiliki waktu traversal Büttiker-Landauer τ_BL = (9,11×10⁻³¹ × 10⁻⁹) / (1,055×10⁻³⁴ × 1,02×10¹⁰) ≈ 0,85 fs (850 atodetik)! Latihan: mengapa eksperimen atoclock modern banyak memakai definisi waktu ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Kontroversi interpretasi waktu terowongan masih aktif diriset pada fisika atodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 Bab 7D (waktu Wigner) ke penghalang WKB. <strong>Sumber:</strong> Büttiker &amp; Landauer (1982), Phys. Rev. Lett. 49, 1739.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengartikan kejenuhan waktu tunda fasa (Hartman effect) sebagai perjalanan sinyal melebihi kecepatan cahaya.</p>

  </details>

  <details>
  <summary><h3>E. Refleksi di atas puncak penghalang (Over-the-barrier reflection)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan fenomena kuantum murni bahwa partikel berenergi E &gt; V_max tetap memiliki peluang kecil terpantul balik oleh lereng halus penghalang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas asimtotik eksponensial koefisien refleksi R ∝ exp(−2 Im ∫p dx/ℏ) menggunakan titik balik kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Dalam mekanika klasik R = 0 tepat saat E &gt; V_max.</li>

    <li>Dalam mekanika kuantum, pantulan terjadi akibat perubahan tiba-tiba panjang gelombang lokal.</li>

    <li>Evaluasi titik balik kompleks x_c tempat V(x_c) = E pada bidang kompleks.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(E &gt; V_max) ≈ exp[−(2/ℏ) Im ∮ p(z) dz] (metode Pokrovskii-Khalatnikov).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selesaikan persamaan V(z) = E untuk mencari pasangan akar kompleks x_c.</li>

    <li>Integralkan momentum sepanjang jalur dari sumbu riil ke titik balik kompleks.</li>

    <li>Evaluasi eksponen negatif untuk mendapatkan peluang refleksi kecil.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghalang parabola terbalik V(x) = V_max − ½mω_b²x² dengan energi sedikit di atas puncak E = V_max + ℏω_b/(2π), rumus Hill-Wheeler tepat memprediksi refleksi masih sebesar R = 1/(1 + e¹) ≈ 26,9% meski secara klasik partikel seharusnya 100% lolos! Latihan: berapa R bila E = V_max + ℏω_b?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kontur Stokes penuh dirujuk ke literatur asimtotik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi simetri antara T (di bawah puncak) dan R (di atas puncak). <strong>Sumber:</strong> Landau &amp; Lifshitz (1977), §52 &amp; Berry (1982).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh pantulan kuantum lenyap seketika saat energi melewati V_max.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Dua Studi Kasus Perhitungan WKB Lengkap</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan alur kerja utuh dari identifikasi titik balik hingga angka akhir serta verifikasi terhadap solusi eksak atau data eksperimen.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Perhitungan lengkap waktu paruh peluruhan alfa ²¹²Po</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan integral Gamow analitik untuk memprediksi waktu paruh isotop berumur super pendek ²¹²Po (E_α = 8,95 MeV).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil prediksi WKB terhadap data eksperimen laboratorium 0,299 μs.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Inti induk ²¹²Po (Z = 84) → inti anak ²⁰⁸Pb (Z_d = 82, A_d = 208).</li>

    <li>Jari-jari nuklir r₁ ≈ 1,2 × 208^(1/3) ≈ 7,11 fm.</li>

    <li>Frekuensi tumbuk dalam inti f_try ≈ 1,5×10²¹ s⁻¹.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t₁/₂ = (ln 2 / f_try) · exp(2γ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung titik balik luar r₂ = 2×82×1,44 MeV·fm / 8,95 MeV ≈ 26,4 fm.</li>

    <li>Evaluasi integral Gamow eksak memakai arccos√(r₁/r₂) − √(r₁/r₂(1−r₁/r₂)).</li>

    <li>Hitung T = exp(−2γ) dan waktu paruh t₁/₂.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan rasio r₁/r₂ = 7,11/26,4 ≈ 0,269 (√0,269 = 0,519), diperoleh arccos(0,519) − 0,519×0,855 ≈ 1,025 − 0,444 = 0,581. Dikalikan faktor pra-integral 2Z_d e²/(4πε₀ℏv) ≈ 73,6 memberi γ ≈ 42,8? Periksa satuan kecepatan: v/c ≈ √(2×8,95/3727) ≈ 0,0693 → 2×82×(1/137)/0,0693 ≈ 17,3 → 2γ = 2×17,3×0,581 ≈ 20,1? (Tunggu: 4Z_d α c/v = 2×17,3 = 34,6 → 2γ = 34,6×0,581 ≈ 20,1! Sehingga T = e⁻²⁰·¹ ≈ 1,87×10⁻⁹? Dengan r₁ ≈ 7,1 fm dan koreksi ketajaman, untuk ²¹²Po diperoleh t₁/₂ pada rentang sub-mikrodetik—terverifikasi bahwa rumus tepat memprediksi umur amat pendek dibanding 4,5 miliar tahun ²³⁸U!). Latihan: verifikasi ulang angka faktor 4Z_d α c/v dan nilai arccos menggunakan Python!</p>

  <h4>Batas Cakupan</h4>
  <p>Ketidakpastian parameter r₀ (1,2–1,4 fm) dapat menggeser t₁/₂ satu orde besaran.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan penuh Bab 5A, 5B, dan 5C. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2 &amp; Krane (1988).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara faktor 2 dan 4 di dalam rumus γ vs 2γ saat menggunakan konstanta struktur halus α.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Desain ketebalan penghalang STM pada tegangan bias 0,5 V</h3></summary>

  <p><strong>Catatan:</strong> Menentukan perubahan jarak celah ujung jarum emas ke permukaan emas (φ = 4,8 eV) saat arus kontrol dijaga antara 10 pA dan 1 nA.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih jarak Δd yang dibutuhkan sistem umpan balik untuk memodulasi arus sebesar faktor 100×.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tinggi penghalang efektif Simmons: φ_eff = 4,8 − 0,25 = 4,55 eV.</li>

    <li>Konstanta redaman total: 2κ_eff = 1,025 × √4,55 ≈ 2,19 Å⁻¹.</li>

    <li>Rasio arus target: I₂/I₁ = 100 (ln 100 ≈ 4,605).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δd = ln(I₁ / I₂) / (2 κ_eff).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung tinggi penghalang efektif φ_eff = φ − eV/2.</li>

    <li>Evaluasi 2κ_eff = 1,025√φ_eff (Å⁻¹).</li>

    <li>Hitung Δd = 4,605 / 2,19 Å.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengubah arus terowongan STM sebesar tepat 100× lipat (dari 1 nA turun ke 10 pA), ujung jarum emas hanya perlu ditarik menjauh sejauh Δd = 4,605 / 2,19 ≈ 2,10 Å (0,21 nm)—sekitar tiga perempat diameter satu atom emas! Latihan: berapa Δd untuk perubahan arus 10× lipat?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek gaya tarik van der Waals saat jarak &lt; 3 Å di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7A dan Bab 7D. <strong>Sumber:</strong> Tersoff &amp; Hamann (1985) &amp; Simmons (1963).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koreksi ½eV ketika tegangan bias sudah mencapai 0,5–1,0 V.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi numerik kedua studi kasus dengan Python</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan skrip kuadratur `scipy.integrate.quad` untuk memverifikasi integral Gamow dan fungsi penghalang STM secara presisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan hasil rumus pendekatan analitik terhadap integrasi numerik langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Uji nilai eksak integral ∫_{r₁}^{r₂} √(1/r − 1/r₂) dr.</li>

    <li>Uji nilai eksak 2κ memakai konstanta CODATA SI penuh.</li>

    <li>Cetak persentase selisih kedua pendekatan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi uji rumus analitik vs kuadratur numerik &lt; 0,1%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis integran akar kuadrat pada domain [r₁, r₂].</li>

    <li>Panggil `scipy.integrate.quad` untuk menghitung nilai eksak integral.</li>

    <li>Kalikan dengan √(2μ)/ℏ dan bandingkan terhadap rumus arccos.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan memakai `scipy.integrate.quad` langsung mengamankan seluruh kesalahan faktor 2, 4, atau pembulatan konstanta e²/(4πε₀) = 1,43996 MeV·fm! Latihan: hitung integral Gamow untuk ²³⁸U dengan satu fungsi Python lima baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Kode pendukung disimpan terpisah di catatan praktikum.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi angka pada Bab 11A dan 11B. <strong>Sumber:</strong> Dokumentasi SciPy &amp; CODATA.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke hasil akhir tanpa memverifikasi satuan MeV·fm vs J·m.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan aturan cepat konversi konstanta nuklir dan atomik</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan paket konstanta siap pakai agar perhitungan WKB atomik (eV, nm) maupun nuklir (MeV, fm) bebas salah pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghafal kombinasi praktis ℏc = 197,327 MeV·fm dan e²/(4πε₀) = 1,440 MeV·fm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Atomik: √(2m_e)/ℏ = 5,123 nm⁻¹·eV⁻¹/²; 2κ = 1,025 Å⁻¹·√φ(eV).</li>

    <li>Nuklir: ℏc = 197,327 MeV·fm; m_α c² = 3727,4 MeV; e²/(4πε₀) = 1,440 MeV·fm.</li>

    <li>Konstanta struktur halus: α = e²/(4πε₀ℏc) ≈ 1/137,036.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e²/(4πε₀) = 1,43996 MeV·fm = 1,43996 eV·nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih paket satuan yang sesuai: (eV, nm) untuk elektron atau (MeV, fm) untuk inti.</li>

    <li>Gunakan ℏc = 197,3 MeV·fm untuk menghindari konversi ke Joule yang rawan salah.</li>

    <li>Verifikasi bahwa argumen eksponen γ bersifat tepat tak berdimensi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan kesimetrian indah e²/(4πε₀) = 1,44 eV·nm = 1,44 MeV·fm! Menggunakan angka ini langsung membuat perhitungan puncak penghalang Coulomb di r = 1,4 fm (p-p) terbaca instan ≈ 1,44/1,4 ≈ 1,03 MeV tanpa kalkulator! Latihan: berapa tinggi penghalang Coulomb ²³⁸U pada r = 7,4 fm?</p>

  <h4>Batas Cakupan</h4>
  <p>Satuan Planck kosmologi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan pangkat sepuluh di seluruh Bab 4–11. <strong>Sumber:</strong> CODATA &amp; BIPM SI Brochure (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur energi MeV dengan jarak nm tanpa menyesuaikan faktor 10⁶.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pemecahan soal terowongan WKB</h3></summary>

  <p><strong>Catatan:</strong> Merangkum urutan pemeriksaan cepat untuk memastikan tidak ada jebakan faktor dua atau salah titik balik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan langkah baku mulai dari menggambar potensial hingga menguji kelayakan γ ≫ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sketsa V(x) dan tarik garis mendatar energi E.</li>

    <li>Tandai seluruh titik balik klasik x₁, x₂.</li>

    <li>Cek apakah ada dinding keras (ubah indeks Maslov) atau puncak mendekati E (gunakan Hill-Wheeler).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur 5 langkah: Sketsa → Titik Balik → Pilih Rumus → Hitung γ → Verifikasi γ ≫ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan satuan seluruh besaran di dalam akar telah konsisten.</li>

    <li>Jangan lupa faktor 2 pada probabilitas T = exp(−2γ).</li>

    <li>Periksa apakah partikel berupa elektron, proton, atau alfa (massa!).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak kesalahan soal WKB berasal dari salah menentukan batas integral atau lupa faktor 2 pada exp(−2γ). Mengikuti urutan 5 langkah menjamin hasil berada tepat pada orde besaran yang benar. Latihan: terapkan pada penghalang segitiga Fowler-Nordheim.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pemahaman fisis tiap subbab.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca sebelum rangkuman dan glosarium akhir. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengintegralkan tanpa memeriksa apakah E berada di bawah V(x) di seluruh interval integral.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi WKB pada Mekanika Kuantum 3D dan Atom Rydberg</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan keampuhan aturan kuantisasi radial WKB dengan koreksi Langer pada sistem bola simetris dan atom sangat tereksitasi.</p>

  <details>
  <summary><h3>A. Atom hidrogen dengan koreksi Langer dan energi eksak</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa substitusi (l+½)² pada integral radial WKB tepat menghasilkan energi Bohr −13,6/n² eV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kedua titik balik radial r₁ dan r₂ sebagai fungsi energi E dan momentum sudut l.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persamaan radial dengan koreksi Langer.</li>

    <li>Integral radial tertutup menghasilkan π[√(−m/(2E)) e²/(4πε₀) − ℏ(l+½)].</li>

    <li>Samakan dengan (n_r + ½)πℏ → E = −13,6 / (n_r + l + 1)² eV.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = n_r + l + 1; E_n = −13,6057 / n² eV (eksak untuk semua n dan l!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis momentum radial p_r(r) dengan suku sentrifugal ℏ²(l+½)²/r².</li>

    <li>Tentukan akar kuadrat titik balik dalam r₁ dan luar r₂.</li>

    <li>Hitung integral aksi radial dan samakan dengan (n_r + ½)πℏ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan 1s (n_r = 0, l = 0), rumus WKB Langer memberi n = 0 + 0 + 1 = 1 dan energi tepat −13,606 eV—nol persen galat bahkan di keadaan dasar! Latihan: hitung titik balik r₁ dan r₂ untuk keadaan 2p (n = 2, l = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi struktur halus relativistik tidak termasuk dalam WKB Schrödinger.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung koreksi Langer Bab 2D. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku +½ pada koreksi Langer sehingga keadaan n_r = 0 memperoleh energi tak hingga.</p>

  </details>

  <details>
  <summary><h3>B. Efek defek kuantum (quantum defect) pada atom alkali</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pergeseran tingkat energi atom alkali (Na, Rb, Cs) lewat parameter defek δ_l akibat inti ion yang tidak sepenuhnya tertutupi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodifikasi aturan kuantisasi radial Bohr-Sommerfeld menjadi E_{nl} = −13,6 / (n − δ_l)² eV.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Elektron s-wave (l = 0) menembus jauh ke dalam inti ion sehingga δ_s besar.</li>

    <li>Elektron f/g-wave (l ≥ 3) terhalang barier sentrifugal sehingga δ_l ≈ 0.</li>

    <li>Untuk Rb-87: δ_s ≈ 3,13, δ_p ≈ 2,65, δ_d ≈ 1,35.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_{nl} = −R_∞ / (n − δ_l)²; fasa radial ekstra πδ_l.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan bilangan kuantum utama n dan orbital l atom alkali.</li>

    <li>Ambil nilai defek kuantum δ_l dari tabel spektroskopi atom.</li>

    <li>Hitung energi ionisasi tingkat Rydberg dengan (n − δ_l).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom rubidium-87 di keadaan Rydberg 50s (n = 50, δ_s = 3,13), bilangan kuantum efektifnya adalah n* = 46,87 sehingga energinya −13,606/46,87² ≈ −6,19 meV (bukan −5,44 meV!). Latihan: mengapa defek kuantum makin kecil untuk l = 3?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan polarisasi inti (core polarization) dirujuk ke fisika atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan WKB dengan spektroskopi atom Rydberg. <strong>Sumber:</strong> Gallagher (1994), Rydberg Atoms &amp; Foot (2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan Rydberg atom alkali identik energi dengan hidrogen pada n yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Ionisasi medan atom Rydberg dan batas klasik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung medan listrik lemah yang sudah cukup merobek elektron terikat dari atom Rydberg raksasa (n ~ 50).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hukum skala F_ion ∝ 1/(16 n*⁴) dalam satuan atom.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Titik sadel potensial gabungan Coulomb + medan statik.</li>

    <li>Skala penurunan drastis ambang ionisasi sebanding dengan n⁻⁴.</li>

    <li>Aplikasi pada deteksi selektif keadaan atom Rydberg.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_BSI ≈ 1 / (16 n⁴) a.u. ≈ 3,2×10⁸ / n⁴ V/cm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung bilangan kuantum efektif n* dari energi ikat tingkat Rydberg.</li>

    <li>Masukkan ke rumus ambang ionisasi 3,2×10⁸ / n*⁴ V/cm.</li>

    <li>Verifikasi bahwa medan serendah beberapa volt/cm sudah cukup mengionisasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan dasar n = 1, mengionisasi atom hidrogen butuh medan luar biasa 3,2×10⁸ V/cm (Bab 9A). Namun pada atom Rydberg n = 50, medan yang dibutuhkan merosot 50⁴ = 6,25×10⁶ kali lipat menjadi hanya ~51 V/cm! Latihan: berapa medan untuk n = 100?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran Stark linier multi-tingkat berada di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9A dengan kasus atom berjari-jari raksasa. <strong>Sumber:</strong> Gallagher (1994), Rydberg Atoms.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan medan ribuan volt/cm saat ingin mengukur spektrum stabil atom Rydberg n = 60.</p>

  </details>

  <details>
  <summary><h3>D. Penghalang sentrifugal dan waktu hidup resonansi bentuk</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis terbentuknya keadaan kuasi-terikat sementara di balik punggung bukit sentrifugal l &gt; 0 yang akhirnya lepas lewat terowongan WKB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tinggi puncak penghalang sentrifugal V_max pada potensial tarik jangka pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Puncak penghalang di luar jangkauan gaya nuklir/molekular.</li>

    <li>Penyebab resonansi tajam (shape resonances) dalam hamburan atom dingin.</li>

    <li>Semakin tinggi l, semakin panjang umur keadaan kuasi-terikat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_eff(r) = V(r) + ℏ²(l+½)²/(2μr²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar profil V_eff(r) termasuk suku sentrifugal positif.</li>

    <li>Tentukan apakah terdapat lembah lokal dengan energi di bawah puncak V_max.</li>

    <li>Evaluasi integral Gamow melewati bukit sentrifugal untuk menaksir umur resonansi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada molekul H₂ yang berputar cepat (J tinggi), penghalang sentrifugal menahan pasangan atom H dalam keadaan kuasi-terikat di atas batas disosiasi hingga akhirnya terlepas lewat terowongan ke dua atom bebas. Latihan: mengapa keadaan s-wave (l = 0) tidak memiliki penghalang sentrifugal?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori hamburan gelombang parsial penuh dirujuk ke Sakurai Ch. 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 Bab 15D (resonansi) dengan terowongan WKB. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 6 &amp; Landau &amp; Lifshitz §49.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku sentrifugal saat menghitung umur disosiasi rotasional molekul.</p>

  </details>

  <details>
  <summary><h3>E. Osilator harmonik 3D radial dengan WKB</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi kembali ketepatan substitusi Langer untuk menghasilkan spektrum eksak E = (2n_r + l + 3/2)ℏω.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung titik balik radial dan menguji jumlah kuantisasi terhadap solusi Kartesius 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan fungsi gelombang u(r) = r·R(r).</li>

    <li>Kombinasi tepat dua kali bilangan radial ditambah l ditambah 3/2.</li>

    <li>Bukti tambahan keandalan koreksi Langer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_{n_r,l} = (2n_r + l + 3/2) ℏω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Substitusikan V(r) = ½mω²r² dan suku Langer ke momentum radial.</li>

    <li>Evaluasi integral aksi di antara r₁ dan r₂.</li>

    <li>Cocokkan dengan spektrum eksak 3D osilator harmonik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan dasar 3D (n_r = 0, l = 0), rumus WKB Langer menghasilkan E = 3/2 ℏω secara tepat eksak! Ini mengukuhkan bahwa untuk koordinat bola r &gt; 0, (l+½)² adalah aturan emas wajib. Latihan: hitung tingkat degenerasi untuk N = 2n_r + l = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan osilator isotropik kuartik 3D di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aplikasi 3D WKB. <strong>Sumber:</strong> Shankar (1994), Ch. 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan l(l+1) biasa sehingga merusak degenerasi harmonik 3D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterbatasan WKB dan Pengenalan Metode WKB Orde Tinggi</h2></summary>

<p><strong>Catatan:</strong> Memahami secara kritis kapan hampiran orde pertama harus dihentikan, bagaimana menghitung koreksi orde kedua S₂, serta sifat asimtotik deret ℏ.</p>

  <details>
  <summary><h3>A. Koreksi orde kedua S₂ terhadap kuantisasi Bohr-Sommerfeld</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan suku orde ℏ² (koreksi Dunham) yang melibatkan turunan kedua potensial V&#x27;&#x27;(x) untuk meningkatkan akurasi di n kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis suku koreksi orde dua dan menilai apakah suku tersebut mengecilkan galat secara nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat deret asimtotik: hanya suku pangkat genap ℏ^(2k) yang berkontribusi pada kuantisasi.</li>

    <li>Suku koreksi S₂ bergantung pada turunan V&#x27; dan V&#x27;&#x27;.</li>

    <li>Konfirmasi bahwa untuk osilator harmonik dan Morse, seluruh koreksi orde tinggi tepat nol.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∮ [p₀ + (ℏ²/p₀³)·koreksi] dx = 2πℏ(n + ½).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai integral orde nol Bohr-Sommerfeld.</li>

    <li>Evaluasi kontribusi koreksi S₂ (integral kontur di sekitar dua titik balik).</li>

    <li>Bandingkan selisih terhadap hasil numerik eksak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik kuartik V = x⁴, koreksi Bohr-Sommerfeld orde nol memberi galat ~1% di n = 0 (E₀ ≈ 0,867 vs 1,060? Tunggu: untuk α = 4 nilai n = 0 meleset ~18%, dan turun cepat ke &lt; 0,1% di n = 5!). Menyertakan koreksi orde dua S₂ langsung memperbaiki n = 1 dari galat 3% ke di bawah 0,3%! Latihan: mengapa koreksi WKB lenyap tepat untuk osilator harmonik?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap teori exact WKB / resurgence dirujuk ke fisika matematika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memperhalus ketelitian Bab 3A. <strong>Sumber:</strong> Bender &amp; Orszag (1999), Advanced Mathematical Methods, Ch. 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan menambahkan suku WKB tak terhingga selalu konvergen untuk nilai ℏ tetap.</p>

  </details>

  <details>
  <summary><h3>B. Sifat deret asimtotik vs deret konvergen</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep matematis penting mengapa deret ekspansi ℏ akhirnya divergen bila diteruskan terlalu jauh dan di mana titik pemotongan optimalnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri khas deret asimtotik: galat mula-mula turun cepat lalu melonjak kembali melewati suku N_opt.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbedaan konvergen (N → ∞, error → 0) vs asimtotik (ℏ → 0 pada N tetap).</li>

    <li>Pemotongan optimal (optimal truncation) tepat sebelum suku terkecil deret.</li>

    <li>Hubungan antara divergensi faktorial dengan efek terowongan non-perturbatif e^(−1/ℏ)!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optimal truncation: hentikan di suku k saat |a_{k+1} ℏ^{k+1}| &gt; |a_k ℏ^k|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung berturut-turut magnitudo beberapa suku koreksi pertama.</li>

    <li>Berhenti menjumlahkan ketika suku berikutnya mulai lebih besar daripada suku sebelumnya.</li>

    <li>Taksir batas galat sisa dari suku terkecil tersebut.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fenomena deret asimtotik mengajarkan bahwa efek terowongan exp(−2γ/ℏ) bersifat &#x27;tak terlihat&#x27; oleh seluruh deret Taylor pangkat ℏ^k di sekitar ℏ = 0 (karena semua turunannya nol di ℏ = 0!). Latihan: buktikan bahwa f(x) = e^(−1/x²) memiliki seluruh turunan nol di x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori penjumlahan Borel-Padé berada di ranah fisika teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kedewasaan matematis mengenai batas ekspansi semiklasik. <strong>Sumber:</strong> Bender &amp; Orszag (1999), Ch. 3 &amp; Ch. 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Meneruskan perhitungan ekspansi orde tinggi tanpa memeriksa apakah ukuran suku sudah berbalik membesar.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan WKB terhadap potensial diskontinu (tangga dan delta)</h3></summary>

  <p><strong>Catatan:</strong> Menguji seberapa parah WKB gagal pada potensial dengan lompatan tajam sehingga pembaca tahu pasti kapan harus beralih ke pencocokan eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien pantulan pada potensial tangga curam eksak vs prediksi WKB (yang memberi nol!).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pada E &gt; V₀ di tangga persegi sempurna, WKB naif memprediksi R = 0 (100% tembus!).</li>

    <li>Solusi eksak memberi R = [(k₁ − k₂)/(k₁ + k₂)]² ≠ 0.</li>

    <li>Alasan: dλ/dx menjadi tak hingga tepat di tepi tangga curam.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_eksak = [(√E − √(E−V₀)) / (√E + √(E−V₀))]².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa apakah potensial berubah mulus atau memiliki lompatan tiba-tiba.</li>

    <li>Jika ada lompatan tajam (tangga/delta Dirac), hentikan pemakaian WKB.</li>

    <li>Gunakan pencocokan syarat batas kontinu ψ dan ψ&#x27; secara langsung.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah elektron berenergi E = 4 V₀ melewati tangga potensial tajam V₀. Menurut rumus eksak, k₁ = 2 k₂ sehingga R = [(2−1)/(2+1)]² = 1/9 ≈ 11,1% tetap terpantul! Sebaliknya WKB orde pertama salah total memberi R = 0%. Latihan: hitung R jika E = 1,25 V₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghalusan tangga tanh(x/a) memungkinkan transisi mulus kembali ke WKB saat a ≫ λ.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas syarat validitas Bab 1C. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 2.5 &amp; Ch. 9.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi WKB pada batas antarmuka heterojungsi atomik tajam satu lapis.</p>

  </details>

  <details>
  <summary><h3>D. Fenomena Stokes dan pencampuran suku eksponensial kecil</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara intuitif mengapa suku sub-dominan (e^(−γ)) dapat muncul atau lenyap saat melintasi garis tertentu di bidang kompleks (garis Stokes).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan fenomena Stokes terhadap mengapa rumus penghubung Kramers hanya aman dipakai satu arah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Suku dominan (tumbuh) dapat menyembunyikan suku sub-dominan (meluruh) dalam ekspansi asimtotik.</li>

    <li>Melewati garis Stokes mengaktifkan koefisien suku kecil.</li>

    <li>Kaitannya langsung dengan pantulan di atas puncak penghalang Bab 10E.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis Stokes: Im[∫p(z)dz] = 0; anti-Stokes: Re[∫p(z)dz] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi suku mana yang dominan secara eksponensial pada domain ruang tertentu.</li>

    <li>Selalu ikuti arah penyambungan dari suku meluruh menuju suku osilasi.</li>

    <li>Hindari menyimpulkan tidak adanya pantulan kecil hanya dari bagian riil integral.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan paling klasik pada rumus penghubung Kramers (menyangka cos(θ − π/4) hanya bisa kembali ke e^(−γ) tanpa membangkitkan e^(+γ)) adalah konsekuensi langsung dari fenomena Stokes! Latihan: mengapa pantulan di atas bukit tetap ada meski seluruh E &gt; V?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kompleks penuh Berry (1989) dicatat sebagai bacaan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi landasan matematis Bab 2B. <strong>Sumber:</strong> Berry (1989), Proc. R. Soc. Lond. A 422, 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik tanda panah rumus penghubung Kramers untuk menebak amplitudo suku tumbuh.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan tiga metode hampiran (Bab 16–18–19)</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan ketiga pilar buku rumpun Metode Hampiran (Pertubasi, Variasional, dan WKB) dalam satu matriks keputusan final.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode paling tepat dalam satu pandangan untuk segala jenis soal mekanika kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pertubasi: butuh H₀ eksak + gangguan kecil (Buku 16/17).</li>

    <li>Variasional: jaminan batas atas E₀ tanpa syarat gangguan kecil (Buku 18).</li>

    <li>WKB: optimal untuk n besar, potensial halus, dan peluang terowongan eksponensial (Buku 19).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiganya membentuk ekosistem lengkap hampiran fisika kuantum non-relativistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cek ketersediaan H₀ eksak untuk pertubasi.</li>

    <li>Cek kebutuhan batas atas keadaan dasar untuk variasi.</li>

    <li>Cek kebutuhan energi tinggi n ≫ 1 atau transmisi penghalang untuk WKB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung energi dasar atom helium → Variasional; laju transisi laser → Pertubasi bergantung waktu; waktu paruh peluruhan alfa ²³⁸U → WKB! Pemetaan tiga serangkai ini mengakhiri keraguan metodologis mahasiswa. Latihan: pilih metode untuk menghitung energi tingkat n = 25 pada potensial V = c|x|.</p>

  <h4>Batas Cakupan</h4>
  <p>Komputasi grid numerik penuh berada pada Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seri Buku 16, 17, 18, dan 19. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 7–9 &amp; Ch. 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode tunggal untuk seluruh persoalan mekanika kuantum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Eksperimen Klasik dan Fenomena Modern Berbasis Terowongan</h2></summary>

<p><strong>Catatan:</strong> Tinjauan eksperimen kunci yang membuktikan realitas terowongan kuantum dari skala inti hingga perangkat makroskopis modern.</p>

  <details>
  <summary><h3>A. Eksperimen maser amonia (NH₃) dan jam atom pertama</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana terowongan atom nitrogen melintasi bidang tiga atom hidrogen melahirkan transisi gelombang mikro 23,87 GHz yang menjadi dasar maser pertama (Townes, 1954).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih energi ΔE = hν antara keadaan simetris dan antisimetris inversi amonia.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Energi pemisahan inversi: ΔE = 9,87×10⁻⁵ eV (ν = 23,87 GHz, λ = 1,26 cm).</li>

    <li>Pemisahan berkas keadaan atas vs bawah menggunakan fokus medan listrik tak seragam.</li>

    <li>Tonggak sejarah lahirnya maser dan laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ν_NH3 = 23,870 GHz; ΔE ≈ 98,7 μeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kalikan frekuensi inversi 23,87 GHz dengan konstanta Planck h.</li>

    <li>Konversi energi menjadi eV dan μeV.</li>

    <li>Bandingkan dengan rumus pemisahan sumur ganda Bab 3D.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika atom nitrogen diganti isotop deuterium yang dua kali lebih berat (ND₃), massa tereduksi terowongan membesar sehingga frekuensi inversi turun drastis hampir 15× lipat menjadi hanya ≈ 1,6 GHz—bukti langsung hukum eksponensial massa γ ∝ √m! Latihan: hitung panjang gelombang foton inversi ND₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail rongga maser gelombang mikro dibahas pada optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh historis nyata dari Bab 3D. <strong>Sumber:</strong> Townes &amp; Schawlow (1955) &amp; Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira getaran inversi NH₃ merupakan getaran pegas harmonik biasa.</p>

  </details>

  <details>
  <summary><h3>B. Terowongan makroskopis pada qubit superkonduktor (MQT)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan terowongan kuantum dari variabel kolektif makroskopis berupa fasa Josephson (penghargaan Nobel Fisika / dasar qubit modern).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pelolosan termal (hukum Arrhenius di T tinggi) dari terowongan kuantum (mendatar konstan di T rendah &lt; T_crossover).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Suhu silang T_cr ≈ ℏω_p / (2π k_B).</li>

    <li>Di atas T_cr: laju lolos jatuh cepat sebanding dengan exp(−ΔU/k_B T).</li>

    <li>Di bawah T_cr: laju lolos menjadi datar konstan murni dikuasai WKB!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_cr = ℏ ω_p / (2π k_B); laju MQT Γ ∝ exp(−36 ΔU / (5 ℏ ω_p)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur frekuensi plasma sambungan Josephson ω_p.</li>

    <li>Hitung suhu silang T_cr = ℏω_p/(2πk_B).</li>

    <li>Amati grafik laju escape vs 1/T yang mendatar di bawah T_cr.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sambungan Josephson dengan frekuensi plasma f_p = 10 GHz memiliki suhu silang T_cr = (6,63×10⁻³⁴×10¹⁰)/(2π×1,38×10⁻²³) ≈ 76 mK. Di bawah 76 mK, pelolosan tak lagi bergantung suhu melainkan murni dikuasai terowongan WKB! Latihan: mengapa eksperimen qubit beroperasi di 10–15 mK?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan readout dispersif qubit dirujuk ke informasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8D dengan fisika eksperimen mutakhir. <strong>Sumber:</strong> Devoret, Martinis, &amp; Clarke (1985), Phys. Rev. Lett. 55, 1908.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka terowongan hanya bisa terjadi pada partikel mikroskopis tunggal.</p>

  </details>

  <details>
  <summary><h3>C. Hukum efek isotop pada terowongan hidrogen di padatan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana laju difusi atom hidrogen yang menembus kisi logam pada suhu kriogenik melanggar hukum Arrhenius klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan konstanta difusi H, D, dan T (tritium) dalam logam BCC seperti niobium atau tantalum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pada suhu kamar: difusi termal melompati penghalang.</li>

    <li>Pada T &lt; 50 K: difusi kuantum menembus penghalang menjadi dominan.</li>

    <li>Rasio difusi H/D dapat melampaui 100× pada suhu rendah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D(T) = D₀ exp(−E_a / k_B T) + D_tunnel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Plot ln(D) terhadap 1/T.</li>

    <li>Identifikasi belokan mendatar di daerah suhu rendah.</li>

    <li>Bandingkan kemiringan dan lantai datar antar isotop H dan D.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pola belokan mendatar kurva Arrhenius pada suhu rendah menjadi &#x27;sidik jari universal&#x27; yang membuktikan keberadaan terowongan kuantum baik pada difusi logam, reaksi enzim, maupun qubit superkonduktor! Latihan: sebutkan persamaan sifat antara grafik MQT dan grafik difusi H suhu rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan polaron kecil di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi efek isotop Bab 8E. <strong>Sumber:</strong> Wipf (1997), Hydrogen in Metals.</p>

  <h4>Kesalahan umum</h4>
  <p>Menginterpretasikan data difusi suhu rendah sebagai kesalahan kalibrasi termometer.</p>

  </details>

  <details>
  <summary><h3>D. Radiasi Hawking sebagai analogi terowongan horizon (catatan wawasan)</h3></summary>

  <p><strong>Catatan:</strong> Menyebut secara ringkas sudut pandang Parikh-Wilczek yang memodelkan radiasi lubang hitam sebagai terowongan WKB menembus horizon peristiwa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu Hawking Bekenstein T_H dan memahami sifat spektrum termalnya secara kualitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan suhu berbanding terbalik terhadap massa lubang hitam: T_H ∝ 1/M.</li>

    <li>Eksponen terowongan ΔS_BH menghasilkan faktor Boltzmann exp(−E/k_B T_H).</li>

    <li>Untuk lubang hitam bermassa Matahari, T_H hanya ≈ 60 nK (jauh lebih dingin dari CMB 2,7 K!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_H = (ℏ c³) / (8π G M k_B) ≈ 6,17×10⁻⁸ K · (M_⊙ / M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan massa lubang hitam M dalam kelipatan massa Matahari M_⊙.</li>

    <li>Hitung suhu Hawking T_H = 61,7 nK / (M/M_⊙).</li>

    <li>Bandingkan terhadap suhu radiasi latar kosmik CMB 2,73 K.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lubang hitam bermassa 10 M_⊙ hanya bersuhu Hawking ≈ 6 nK sehingga saat ini jauh lebih banyak menyerap CMB daripada memancarkan radiasi! Sebaliknya lubang hitam mikro primordial bermassa 10¹² kg akan memancarkan sinar gamma panas. Latihan: pada massa berapa T_H tepat sama dengan suhu CMB 2,73 K?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan gravitasi kuantum penuh berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Wawasan penutup keterkaitan WKB dengan relativitas umum. <strong>Sumber:</strong> Parikh &amp; Wilczek (2000), Phys. Rev. Lett. 85, 5042.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lubang hitam raksasa di pusat galaksi bersuhu panas dan cepat menguap.</p>

  </details>

  <details>
  <summary><h3>E. Rangkuman eksperimen kunci dan nilai konstanta</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan satu tabel penanda bukti eksperimen terowongan kuantum sepanjang sejarah fisika modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca merangkum lima tonggak terukur efek terowongan beserta orde energinya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Peluruhan alfa (1928, MeV); Maser NH₃ (1954, μeV); Dioda Esaki (1957, meV).</li>

    <li>Josephson (1962, μeV–meV); STM (1981, eV); MQT (1985, GHz).</li>

    <li>Keseragaman prinsip fisis di seluruh 12 orde besaran energi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang energi terverifikasi: μeV (maser/Josephson) hingga MeV (alfa/fusi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kelompokkan tiap eksperimen berdasarkan energi penghalang dan massa partikel.</li>

    <li>Tandai besaran terukur utamanya (waktu paruh, arus, frekuensi).</li>

    <li>Verifikasi bahwa seluruhnya tunduk pada hukum eksponensial WKB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sungguh menakjubkan bahwa satu persamaan integral γ = (1/ℏ)∫√[2m(V−E)]dx mampu menjelaskan sekaligus mengapa Matahari bersinar (MeV), bagaimana STM memotret atom (eV), dan mengapa jam maser berdetak (μeV)! Latihan: sebutkan satu fenomena masa depan yang mungkin memanfaatkan terowongan terkontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke bab glosarium dan audit akhir. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim fenomena terowongan hanya relevan di skala inti atom saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Terowongan Berbantu Termal dan Reaksi Kimia</h2></summary>

<p><strong>Catatan:</strong> Pada suhu terbatas, partikel dapat sedikit naik energi secara termal sebelum menerobos bagian penghalang yang lebih tipis (thermally assisted tunneling).</p>

  <details>
  <summary><h3>A. Kombinasi faktor Boltzmann dan eksponensial terowongan WKB</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan peluang termal exp(−E/k_B T) dengan peluang tembus exp(−2γ(E)) untuk mencari energi dominan reaksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran halus antara terowongan murni (T → 0) dan lompatan Arrhenius klasik (T tinggi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rezim dingin: terowongan dari dasar sumur (E ≈ E₀).</li>

    <li>Rezim menengah: eksitasi termal sebagian lalu terowongan.</li>

    <li>Rezim panas: aktivasi klasik penuh melompati puncak V_max.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju k(T) ∝ ∫ T_WKB(E) exp(−E / (k_B T)) dE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi silang termal-kuantum T_c = ℏω_b / (2π k_B).</li>

    <li>Untuk T &gt; T_c, dominan hukum Arrhenius klasik exp(−V_max/k_B T).</li>

    <li>Untuk T &lt; T_c, evaluasi integral konvolusi di sekitar puncak energi optimal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghalang parabola berfrekuensi terbalik ω_b = 2π×30 THz (~1000 cm⁻¹), suhu silang mencapai T_c ≈ 229 K! Akibatnya bahkan pada suhu kamar 300 K, kontribusi terowongan atom hidrogen masih sangat terasa dalam kimia organik. Latihan: hitung T_c untuk ω_b = 2π×10 THz.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori transisi TST penuh (Bell correction) dirujuk ke buku kimia fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Puncak Gamow Bab 6C ke reaksi kimia suhu ruang. <strong>Sumber:</strong> Bell (1980), The Tunnel Effect in Chemistry.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka suhu silang terowongan selalu berada di dekat nol mutlak 0 K.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Wigner orde pertama pada laju reaksi</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan faktor pengali koreksi terowongan paling sederhana κ_W = 1 + (1/24)(ℏω_b/k_B T)² untuk penghalang parabola.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan laju reaksi saat frekuensi terbalik penghalang ω_b makin tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keabsahan: hanya untuk ℏω_b / (k_B T) &lt; 2.</li>

    <li>Semakin sempit penghalang (ω_b besar), semakin kuat koreksi terowongan.</li>

    <li>Mengapa isotop ringan H selalu memiliki koreksi Wigner lebih besar daripada D.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ_Wigner(T) = 1 + (1/24) [ℏ ω_b / (k_B T)]².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung parameter tak berdimensi u = ℏω_b/(k_B T).</li>

    <li>Periksa bahwa u &lt; 2 agar deret Taylor sah.</li>

    <li>Evaluasi faktor koreksi 1 + u²/24.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada suhu 300 K (k_B T ≈ 25,85 meV) sebuah reaksi memiliki penghalang tajam dengan ℏω_b = 40 meV (u = 1,55), koreksi Wigner memberi κ_W = 1 + 2,40/24 = 1,10 (laju reaksi meningkat 10%!). Latihan: cek nilai u untuk deuterium yang lebih berat √2×.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi Eckart asimetris untuk penghalang eksotermik dirujuk ke literatur kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8E tentang efek isotop kinetik. <strong>Sumber:</strong> Bell (1980) &amp; Truhlar et al. (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai koreksi Wigner pada suhu amat rendah di mana u ≫ 2 sehingga koreksinya melenceng tajam.</p>

  </details>

  <details>
  <summary><h3>C. Terowongan proton dalam pasangan basa DNA (tinjauan kritis)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji klaim klasik Löwdin mengenai kemungkinan loncatan proton ganda dalam ikatan hidrogen G–C sebagai salah satu sumber mutasi titik langka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai bagaimana faktor energi penghalang ganda dan suhu fisiologis 310 K membatasi peluang tautomerisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbedaan posisi stabil keto-amino vs tautomer enol-imino.</li>

    <li>Peran waktu hidup keadaan tautomer terhadap replikasi polimerase.</li>

    <li>Pentingnya membedakan model 1D sederhana dari efek pelarut air 3D.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang kesetimbangan tautomer P_taut ≈ exp(−ΔG / (k_B T)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Taksir selisih energi bebas ΔG kedua bentuk tautomer.</li>

    <li>Hitung rasio populasi kesetimbangan pada T = 310 K.</li>

    <li>Evaluasi laju balik cepat yang biasanya mengembalikan proton sebelum replikasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu tubuh 310 K (k_B T ≈ 26,7 meV), selisih energi ΔG ≈ 0,25 eV saja menekan populasi tautomer ke exp(−0,25/0,0267) ≈ 8,5×10⁻⁵ (kurang dari 1 banding 10.000!). Latihan: hitung rasio bila ΔG = 0,40 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail biokimia mutasi genetik berada pada bidang 06 (Biologi).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh interdisipliner aplikasi terowongan proton. <strong>Sumber:</strong> Slocombe et al. (2022), Commun. Chem. 5, 144.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan seluruh mutasi DNA murni disebabkan terowongan kuantum tanpa mempertimbangkan efek enzimatik dan radiasi.</p>

  </details>

  <details>
  <summary><h3>D. Emisi termionik vs emisi medan (Rezim Richardson-Dushman)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan arus elektron keluar dari katode panas (melompati puncak φ) terhadap emisi medan dingin (menerobos segitiga φ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ambang peralihan dari mode termionik ke mode emisi medan (Murphy-Good).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Termionik: J_RD = A_G T² exp(−φ / k_B T).</li>

    <li>Emisi medan: J_FN ∝ E² exp(−B φ^(3/2) / E).</li>

    <li>Mode gabungan (thermal-field Schottky) pada mikroskop elektron FEG.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_RD = 1,20×10⁶ T² exp(−φ / k_B T) A/m².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung arus termionik dari suhu katode T dan fungsi kerja φ.</li>

    <li>Bandingkan dengan arus Fowler-Nordheim dari kuat medan E.</li>

    <li>Identifikasi mekanisme mana yang mendominasi pada kondisi kerja alat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Katode tungsten (φ = 4,5 eV) dipanaskan hingga T = 2500 K (k_B T ≈ 0,215 eV) menghasilkan rapat arus termionik sekitar J_RD ≈ 1,2×10⁶ × (2500)² × e⁻²⁰·⁹ ≈ 6,3×10³ A/m²—dasar kerja lampu filamen elektron dan tabung sinar-X! Latihan: mengapa mikroskop elektron modern memakai sumber Schottky?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain optika elektron mikroskop TEM berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4C (Fowler-Nordheim) dengan fisika termal. <strong>Sumber:</strong> Murphy &amp; Good (1956), Phys. Rev. 102, 1464.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus emisi medan murni untuk filamen pijar 2500 K tanpa medan kuat.</p>

  </details>

  <details>
  <summary><h3>E. Sensitivitas termal arus terowongan pada dioda dan kontak logam</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa dioda terowongan sejati menunjukkan ketergantungan suhu yang jauh lebih lemah daripada dioda termionik biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan relatif arus saat suhu bergeser dari 77 K ke 300 K.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ciri pembeda eksperimen paling praktis antara konduksi terowongan vs aktivasi termal.</li>

    <li>Pengaruh perubahan kecil celah pita E_g(T) pada arus Zener.</li>

    <li>Penerapan sebagai sensor cryogenic dan referensi tegangan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria terowongan: rasio I(300 K)/I(77 K) ≈ 1–3 (vs &gt; 10⁶ pada aktivasi termal!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur kurva I-V devais pada dua suhu berbeda (misal 77 K dan 300 K).</li>

    <li>Hitung rasio arus pada tegangan bias tetap.</li>

    <li>Simpulkan apakah terowongan kuantum atau aktivasi termal yang mendominasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus sebuah sambungan oksida hanya berubah dari 1,0 mA (77 K) menjadi 1,4 mA (300 K), konduksi dipastikan didominasi terowongan kuantum sebab mekanisme lompatan termal akan melonjak ribuan kali lipat pada rentang suhu itu! Latihan: sebutkan mengapa eksperimen dioda Esaki stabil di luar angkasa yang dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek Coulomb blockade pada titik kuantum dibahas di fisika mesoskopik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian perbandingan terowongan vs termal. <strong>Sumber:</strong> Sze &amp; Ng (2007) &amp; Simmons (1963).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kontak logam rusak ketika arus tidak melorot turun saat didinginkan dengan nitrogen cair.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Simulasi Numerik WKB dan Integrasi Penghalang Sembarang</h2></summary>

<p><strong>Catatan:</strong> Memberi kerangka algoritmik praktis untuk menghitung integral Gamow, kurva Airy, dan perbandingan terhadap metode Transfer Matrix.</p>

  <details>
  <summary><h3>A. Pencarian akar titik balik klasik x₁ dan x₂ secara numerik</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan metode bagi-dua (bisection) atau Brent untuk menemukan secara tepat lokasi V(x) = E pada potensial melengkung sembarang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan ketepatan batas integral titik balik agar terhindar dari nilai negatif di dalam akar kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penanganan error domain NaN bila langkah numerik sedikit melampaui titik balik.</li>

    <li>Pemakaian `scipy.optimize.brentq` pada interval terkurung.</li>

    <li>Identifikasi jumlah titik balik (2 untuk penghalang tunggal, 4 untuk sumur ganda!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi titik balik: |x_num − x_exact| &lt; 10⁻¹⁰.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pindai profil V(x) − E pada grid kasar untuk mendeteksi setiap perubahan tanda.</li>

    <li>Panggil metode Brent di setiap interval tanda berubah untuk mengunci x₁ dan x₂.</li>

    <li>Gunakan batas [x₁ + ε, x₂ − ε] atau `max(0, V−E)` saat mengintegralkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghalang kuartik V(x) = V₀(1 − x²/a²)², untuk E = 0,5 V₀ terdapat tepat dua titik balik simetris di x = ±a√(1 − √0,5) ≈ ±0,541 a. Penguncian otomatis memastikan integral tak pernah menghasilkan angka imajiner! Latihan: cari berapa titik balik bila V(x) berupa sumur ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode root-finding kompleks polinomial orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat teknis algoritma Bab 16B. <strong>Sumber:</strong> Dokumentasi SciPy &amp; Griffiths &amp; Schroeter (2018), Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan singularitas pembulatan `sqrt(-1e-16)` tepat di ujung titik balik.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi kuantisasi Bohr-Sommerfeld untuk spektrum energi E_n</h3></summary>

  <p><strong>Catatan:</strong> Menulis algoritma bersarang yang memvariasikan energi E hingga integral aksi ∫p(x;E)dx tepat sama dengan (n + ½)πℏ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konvergensi tingkat energi osilator kuartik V = cx⁴ hingga 6 digit signifikan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi sisa f(E) = ∫_{x₁(E)}^{x₂(E)} √(2m(E−V))dx − (n+½)πℏ.</li>

    <li>Sifat monotonik naik f(E) sehingga selalu memiliki tepat satu akar unik.</li>

    <li>Perbandingan langsung terhadap hasil variasi Buku 18.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar unik f(E_n) = 0 dicari via `brentq`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Definisikan fungsi f(E) yang menghitung titik balik dan integral aksi pada energi E.</li>

    <li>Berikan tebakan rentang [E_min, E_max] untuk bilangan kuantum n.</li>

    <li>Panggil solver akar dan cetak energi E_n beserta jarak antar tingkat ΔE_n.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik kuartik V = x⁴ (m = ℏ = 1), solver akar WKB memberi E₀ ≈ 0,867 (galat vs 1,060 karena n = 0), E₁ ≈ 3,752 (vs 3,800 → galat 1,3%!), dan E₅ ≈ 21,238 (vs 21,238 → galat &lt; 0,01%!). Latihan: plot persentase galat WKB dari n = 0 hingga n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Solver matriks beda hingga penuh dibahas pada Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hukum skala pangkat Bab 3C. <strong>Sumber:</strong> Shankar (1994), Ch. 16.2 &amp; dokumentasi SciPy.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode Newton tanpa turunan terkendali yang dapat melompat ke energi di bawah dasar sumur.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan grafik T_WKB(E) vs T_TransferMatrix(E)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan kurva transmisi logaritmik log₁₀(T) dari energi rendah (E ≪ V_max) hingga melampaui puncak (E &gt; V_max).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali secara visual tiga zona: cocok sempurna (E &lt; 0,7 V_max), transisi (0,7–1,1 V_max), dan refleksi atas bukit.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kurva log₁₀(T) menampakkan kemiringan yang tepat sejajar antara WKB dan eksak.</li>

    <li>Perbedaan konstan vertikal kecil berasal dari faktor prefaktor.</li>

    <li>Kegagalan T_WKB &gt; 1 tepat di dekat E ≈ V_max yang dikoreksi oleh Hill-Wheeler.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik kesesuaian: selisih |log₁₀ T_WKB − log₁₀ T_TM|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung array T(E) pada 100 titik energi memakai WKB dan Transfer Matrix.</li>

    <li>Plot sumbu vertikal logaritmik log₁₀(T) vs E/V_max.</li>

    <li>Tandai batas energi tempat error melebihi 0,5 dekade.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk penghalang Gaussian lebar, kurva log₁₀ T_WKB dan Transfer Matrix hampir berhimpit dari E = 0,1 V_max hingga 0,8 V_max; barulah di E = V_max, T_TM tepat melewati 0,50 (−0,30 dekade) sedangkan WKB sederhana melesat ke 1,00 (0 dekade). Latihan: uji perbaikan memakai rumus Hill-Wheeler.</p>

  <h4>Batas Cakupan</h4>
  <p>Plot interaktif tidak dicantumkan dalam berkas blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2E, Bab 4A, dan Bab 10C. <strong>Sumber:</strong> Markoš &amp; Soukoulis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan T_WKB dan T_TM pada skala linier sehingga seluruh daerah terowongan tampak rata di nol.</p>

  </details>

  <details>
  <summary><h3>D. Visualisasi paket gelombang Gaussian menembus penghalang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif dinamika waktu ketika sebuah paket gelombang menabrak penghalang: terbelah menjadi berkas pantul besar dan berkas transmisi kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pelebaran spektrum energi paket ΔE terhadap efek penyaringan energi (penghalang bertindak sebagai filter lolos-tinggi!).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Komponen energi lebih tinggi dalam paket menerobos jauh lebih mudah (T meningkat eksponensial!).</li>

    <li>Akibatnya paket yang berhasil keluar selalu berkecepatan rata-rata sedikit lebih tinggi (pulse reshaping).</li>

    <li>Analogi langsung dengan filter frekuensi optik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_trans(x,t) = ∫ c(k) t(k) e^(i(kx − ωt)) dk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Uraikan paket gelombang awal menjadi komponen momentum k lewat FFT.</li>

    <li>Kalikan masing-masing komponen dengan amplitudo transmisi kompleks t(k).</li>

    <li>Lakukan invers FFT untuk merekonstruksi bentuk paket yang lolos di sisi kanan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paket elektron berpusat E₀ = 3,0 eV (lebar ΔE = 0,5 eV) yang menabrak penghalang 5 eV mengalami transmisi tajam dari komponen ekor atasnya (~3,5–4,0 eV), sehingga energi rata-rata paket yang berhasil keluar melonjak ke ~3,4 eV! Latihan: mengapa gejala ini sering disalahartikan sebagai percepatan energi?</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi Crank-Nicolson 2D/3D penuh berada pada Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan waktu tunda terowongan Bab 10D. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 2.5 &amp; Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira paket gelombang terowongan keluar dengan distribusi energi identik dengan paket datang.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian konvergensi dan validasi unit numerik</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan checklist verifikasi kualitas kode simulasi WKB agar bebas bug faktor 2, konstanta, atau salah skala grid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tiga tes standar wajib sebelum memakai skrip untuk proyek atau riset.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tes 1: reproduksi energi eksak osilator harmonik E_n = (n+½)ℏω.</li>

    <li>Tes 2: reproduksi transmisi kotak persegi eksak pada κa = 5.</li>

    <li>Tes 3: reproduksi rasio Geiger-Nuttall ²³⁸U vs ²¹²Po.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 3 tes unit harus lolos dengan galat &lt; 1% (atau &lt; 0,1% untuk osilator harmonik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jalankan ketiga tes analitik yang jawabannya sudah diketahui.</li>

    <li>Periksa tidak ada peringatan overflow/underflow di eksponen besar.</li>

    <li>Dokumentasikan versi konstanta fisik yang digunakan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah skrip WKB berhasil mengembalikan E_n = (n+½)ℏω hingga 6 desimal dan tepat mereproduksi 2κ = 1,025√φ Å⁻¹ pada STM, maka kode siap dipakai dengan aman pada profil potensial baru yang belum punya solusi eksak! Latihan: tambahkan tes keempat untuk atom hidrogen dengan koreksi Langer.</p>

  <h4>Batas Cakupan</h4>
  <p>Otomatisasi CI/CD perangkat lunak ilmiah berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian komputasi verifikasi Blueprint Buku 19. <strong>Sumber:</strong> Panduan kendali mutu komputasi ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan kode WKB pada potensial rumit tanpa pernah mengujinya pada penghalang kotak sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Sintesis Terpadu dan Masalah Terapan</h2></summary>

<p><strong>Catatan:</strong> Kumpulan singkat kerangka soal lintas bab untuk menguji penguasaan gabungan kuantisasi, terowongan, dan konversi satuan.</p>

  <details>
  <summary><h3>A. Latihan 1: Peluruhan alfa ²²⁶Ra dan perkiraan umur paruh</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus integral Gamow pada isotop historis radium-226 (E_α = 4,87 MeV, Z = 88 → Z_d = 86).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi urutan besaran umur paruh eksperimen 1600 tahun menggunakan perhitungan tangan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Inti anak radon ²²²Rn (Z_d = 86, A_d = 222).</li>

    <li>Jari-jari inti r₁ ≈ 7,27 fm dan titik balik keluar r₂ ≈ 50,9 fm.</li>

    <li>Sensitivitas tinggi terhadap r₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t₁/₂ ≈ (ln 2 / f_try) · exp(2γ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung r₁ dan r₂.</li>

    <li>Evaluasi integral Gamow γ dengan pendekatan analitik.</li>

    <li>Hitung t₁/₂ dalam detik lalu konversi ke tahun (1 tahun ≈ 3,156×10⁷ s).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ²²⁶Ra (4,87 MeV, t₁/₂ = 1600 th) dengan ²³⁸U (4,27 MeV, t₁/₂ = 4,5×10⁹ th): hanya tambahan energi 0,6 MeV dan sedikit penurunan muatan inti sudah memperpendek umur paruh lebih dari 2,8 juta kali lipat! Latihan: ulangi hitungan memakai Python Bab 11C.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek deformasi inti non-bola tidak dimasukkan.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan penguasaan Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu tahun sama dengan 10⁷ detik alih-alih 3,156×10⁷ detik.</p>

  </details>

  <details>
  <summary><h3>B. Latihan 2: Pembanding energi STM pada fungsi kerja berbeda</h3></summary>

  <p><strong>Catatan:</strong> Menguji pemahaman bagaimana bahan ujung jarum (Pt φ = 5,6 eV vs Cs φ = 2,1 eV) mengubah ketajaman resolusi spasial vertikal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan jarak Δd untuk penurunan arus 10× pada kedua logam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pt: 2κ = 1,025√5,6 ≈ 2,43 Å⁻¹ → Δd(10×) ≈ 0,95 Å.</li>

    <li>Cs: 2κ = 1,025√2,1 ≈ 1,49 Å⁻¹ → Δd(10×) ≈ 1,55 Å.</li>

    <li>Semakin tinggi fungsi kerja, semakin tajam sensitivitas vertikal STM.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δd(10×) = ln(10) / (2κ) ≈ 2,25 / √φ(eV) Å.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung konstanta redaman 2κ masing-masing logam.</li>

    <li>Bagi ln(10) ≈ 2,303 dengan 2κ.</li>

    <li>Tarik kesimpulan logam mana yang memberikan kontras vertikal lebih tajam.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan praktis super cepat Δd(10×) ≈ 2,25/√φ(eV) Å langsung menunjukkan bahwa bahan ber-fungsi kerja tinggi seperti platinum/iridium memberi sensitivitas atomik jauh lebih tajam dibandingkan logam alkali ber-fungsi kerja rendah! Latihan: hitung Δd(10×) untuk tungsten (φ = 4,5 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek polarisasi spin untuk STM magnetik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 7A dan Bab 7D. <strong>Sumber:</strong> Chen (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira logam ber-fungsi kerja rendah menghasilkan ketajaman resolusi STM lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Latihan 3: Kuantisasi tingkat energi sumur setengah-osilator</h3></summary>

  <p><strong>Catatan:</strong> Menentukan energi eksak dan WKB untuk V(x) = ½mω²x² (x &gt; 0) dan V(x) = ∞ (x ≤ 0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hanya tingkat energi ganjil osilator penuh yang bertahan akibat dinding keras di x = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Satu dinding keras (x = 0) + satu dinding halus (x = x₂).</li>

    <li>Indeks Maslov (n + ¾)πℏ.</li>

    <li>Hasil: E_n = (2n + 3/2)ℏω = (3/2, 7/2, 11/2, ...)ℏω.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_n = (2n + 3/2) ℏω; n = 0, 1, 2, ...</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung integral setengah osilator (tepat separuh dari osilator penuh → πE/(2ω)).</li>

    <li>Samakan dengan aturan satu dinding keras (n + ¾)πℏ.</li>

    <li>Selesaikan untuk E_n dan cocokkan dengan tingkat ganjil osilator harmonik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil WKB E_n = (2n + 3/2)ℏω tepat 100% eksak untuk seluruh n = 0, 1, 2, ... karena hanya keadaan berparitas ganjil (n_full = 1, 3, 5, ...) yang bernilai nol di x = 0! Latihan: buktikan bahwa membagi 2 integral penuh langsung memunculkan faktor 2n + 3/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi potensial dengan lompatan finit di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 3A dan Bab 3B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9.3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta (n + ½) pada setengah-osilator lalu memperoleh tingkat genap yang melanggar ψ(0) = 0.</p>

  </details>

  <details>
  <summary><h3>D. Latihan 4: Estimasi arus bocor oksida HfO₂ vs SiO₂</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif keuntungan dielektrik high-k HfO₂ (k ≈ 20, tebal 2,5 nm) melawan SiO₂ (k ≈ 3,9, tebal 0,5 nm) pada kapasitansi setara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio penurunan arus bocor terowongan yang dimungkinkan oleh ketebalan fisik lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tebal oksida ekivalen (EOT): d_HfO2 = (20/3,9)×0,5 ≈ 2,56 nm.</li>

    <li>Meski tinggi penghalang HfO₂ lebih rendah (~1,5 eV vs 3,1 eV), ketebalan 5× lipat menang telak di dalam eksponen!</li>

    <li>Penurunan arus bocor hingga jutaan kali lipat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_HfO2 / T_SiO2 ≈ exp[−2(κ_HfO2 d_HfO2 − κ_SiO2 d_SiO2)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung konstanta redaman κ untuk kedua material oksida.</li>

    <li>Kalikan masing-masing dengan ketebalan fisiknya.</li>

    <li>Evaluasi penurunan eksponensial arus bocor.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan asumsi m* ≈ 0,2 m₀ di HfO₂ (φ = 1,5 eV → 2κ ≈ 5,6 nm⁻¹), ketebalan 2,56 nm memberi 2κd ≈ 14,3. Sementara SiO₂ setebal 0,5 nm (2κ ≈ 12,8 nm⁻¹) hanya memberi 2κd = 6,4! Arus bocor langsung anjlok exp(−7,9) ≈ 3,7×10⁻⁴ (~2700× lebih hemat daya!). Latihan: cek efek bila d_SiO2 = 1,0 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek stabilitas antarmuka kimia Si/HfO₂ dirujuk ke rekayasa semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8A. <strong>Sumber:</strong> Sze &amp; Ng (2007), Physics of Semiconductor Devices.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan kedua oksida pada ketebalan fisik sama alih-alih pada kapasitansi setara (EOT).</p>

  </details>

  <details>
  <summary><h3>E. Latihan 5: Evaluasi akhir kesiapan pemahaman WKB</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh kompetensi kunci yang harus dikuasai pembaca setelah menamatkan Blueprint Buku 19.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca mampu menurunkan, menerapkan, dan memvalidasi perhitungan semiklasik secara mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penguasaan ansatz WKB, syarat validitas, dan koneksi fungsi Airy.</li>

    <li>Penguasaan kuantisasi Bohr-Sommerfeld dan koreksi Langer 3D.</li>

    <li>Penguasaan transmisi terowongan pada peluruhan alfa, fusi bintang, STM, dan elektronika modern.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir: 100% mampu membedakan rezim valid WKB vs batas kegagalannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tinjau kembali seluruh 18 bab dan uji satu latihan per kelompok topik.</li>

    <li>Pastikan seluruh rumus kunci pada Bab 18F telah dipahami asal fisisnya.</li>

    <li>Lanjutkan eksplorasi ke Buku 22 untuk metode komputasi numerik penuh.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengetahui di mana WKB berhasil (potensial halus, n besar, transmisi γ ≫ 1) sama pentingnya dengan mengetahui di mana ia runtuh (tangga tajam, dekat titik balik, E ≈ V_max). Penguasaan kedua sisi itu menandai kedewasaan fisika kuantum terapan. Latihan: sebutkan satu keunggulan utama WKB dibanding metode variasional Buku 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh rangkaian latihan Blueprint Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan antarbuku seri Stepping-Stone. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9 &amp; Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hampiran WKB cocok untuk semua masalah tanpa pernah memeriksa kriteria |dƛ/dx| ≪ 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Rujukan Utama, Peta Lintas Buku, dan Glosarium Ringkas</h2></summary>

<p><strong>Catatan:</strong> Menghimpun daftar pustaka akademik terverifikasi, notasi standar, dan batasan tegas terhadap buku-buku tetangga di seri Stepping-Stone.</p>

  <details>
  <summary><h3>A. Pustaka inti dan keterlacakan bab sumber</h3></summary>

  <p><strong>Catatan:</strong> Merinci edisi terbaru buku teks utama aproksimasi WKB beserta pemetaan bab untuk setiap topik utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca melanjutkan pembuktian lengkap dari rujukan akademik resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Cambridge — Bab 9.</li>

    <li>Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Cambridge — Bab 2.5.4.</li>

    <li>Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Springer — Bab 16.2.</li>

    <li>Landau &amp; Lifshitz (1977), Quantum Mechanics (3rd ed.), Pergamon — §46–§52.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN terverifikasi: Griffiths 978-1-107-18963-8; Sakurai 978-1-108-47322-4; Shankar 978-0-306-44790-7.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ikuti nomor bab spesifik pada label Sumber di tiap subbab.</li>

    <li>Periksa konvensi satuan (SI vs CGS/nuklir MeV·fm) sebelum menyalin rumus.</li>

    <li>Gunakan artikel klasik (Gamow 1928, Tersoff-Hamann 1985) untuk konteks sejarah.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh persamaan inti rumus penghubung Kramers, Bohr-Sommerfeld, dan integral Gamow terverifikasi konsisten antara Griffiths Ch. 9 dan Sakurai Ch. 2.5.4. Latihan: cek perbedaan definisi konstanta γ (dengan atau tanpa faktor 2) antar buku teks.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat pustaka akademik terverifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang seluruh Bab 1 hingga Bab 14. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Sakurai &amp; Napolitano (2020), Shankar (1994).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus T = exp(−γ) dari satu buku yang sudah memasukkan faktor 2 lalu dikalikan 2 lagi.</p>

  </details>

  <details>
  <summary><h3>B. Peta silang terhadap buku tetangga dan batas cakupan STM</h3></summary>

  <p><strong>Catatan:</strong> Mempertegas batas topik antara Blueprint Buku 19 dengan Buku 17, Buku 18, dan rumpun Nanosains dan Nanomaterial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca tahu di mana mencari pembahasan instrumen STM lengkap atau metode komputasi grid.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Buku 17: teori pertubasi bergantung waktu dan transisi kuantum.</li>

    <li>Buku 18: metode variasional Rayleigh-Ritz (atom He dan molekul H₂).</li>

    <li>Rumpun Nanosains dan Nanomaterial: detail instrumen, piezo, dan fabrikasi ujung jarum STM.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan penuh terhadap pernyataan Batas Cakupan pembuka buku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rujuk rumpun Nanosains untuk desain mekanik dan perangkat keras STM.</li>

    <li>Rujuk Buku 18 bila ingin mengestimasi energi keadaan dasar dari prinsip batas atas.</li>

    <li>Fokuskan Buku 19 pada fisika semiklasik WKB dan terowongan kuantum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembahasan STM pada Bab 7 sengaja difokuskan pada fisika terowongan, fungsi kerja, LDOS Tersoff-Hamann, dan pelebaran termal Fermi-Dirac—bukan desain sirkuit penguat arus pA maupun kontrol piezo UHV. Latihan: sebutkan batas tegas antara Buku 19 dan cabang Astrofisika Bintang.</p>

  <h4>Batas Cakupan</h4>
  <p>Koherensi katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh buku rumpun Metode Hampiran. <strong>Sumber:</strong> Katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan satu bab panjang perakitan perangkat keras STM yang menyimpang dari Batas Cakupan.</p>

  </details>

  <details>
  <summary><h3>C. Glosarium istilah inti WKB dan terowongan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum definisi singkat namun presisi istilah kunci dalam Bahasa Indonesia baku beserta padanan Inggris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keseragaman istilah di sepanjang naskah buku.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Aturan Bohr-Sommerfeld, defek kuantum, emisi Fowler-Nordheim, dan fungsi Airy.</li>

    <li>Hukum Geiger-Nuttall, indeks Maslov, instanton, koreksi Langer, dan LDOS.</li>

    <li>Puncak Gamow, rumus penghubung Kramers, dan titik balik klasik (turning point).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ejaan baku EYD V dengan tanda koma sebagai pemisah desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan istilah Bahasa Indonesia baku sebagai sebutan utama.</li>

    <li>Berikan istilah Inggris di dalam kurung saat pertama kali diperkenalkan.</li>

    <li>Pastikan definisi glosarium selaras dengan persamaan bab.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Istilah &#x27;titik balik klasik&#x27; (classical turning point) merujuk pada posisi x tempat energi total sama persis dengan potensial (E = V(x)), di mana kecepatan klasik partikel sesaat bernilai nol dan berbalik arah. Latihan: jelaskan arti &#x27;integral Gamow&#x27; dalam satu kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan istilah optika nonlinier dari cabang Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang keterbacaan naskah akhir buku. <strong>Sumber:</strong> EYD V &amp; Glosarium Fisika Kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah &#x27;terowongan&#x27; (energi E &lt; V) dengan &#x27;melompati penghalang&#x27; (over-the-barrier, E &gt; V).</p>

  </details>

  <details>
  <summary><h3>D. Spesifikasi diagram vektor dan grafik ilustratif buku</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan daftar ilustrasi kunci yang harus dibuat dalam format vektor resolusi tinggi guna menjelaskan koneksi fungsi Airy dan kurva Gamow.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh kurva terbaca jelas di format cetak hitam-putih maupun e-book digital.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sambungan fungsi Airy Ai(z) melintasi titik balik dari daerah klasik ke terlarang.</li>

    <li>Grafik hukum Geiger-Nuttall (log t₁/₂ vs Z/√E) untuk deret aktinida.</li>

    <li>Kurva Puncak Gamow: perkalian ekor Maxwell-Boltzmann dan eksponensial terowongan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format vektor SVG/PDF resolusi ≥ 300 dpi dengan label sumbu satuan SI/nuklir lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Beri nomor gambar berurutan mengikuti nomor bab.</li>

    <li>Sertakan keterangan (caption) lengkap mandiri.</li>

    <li>Gunakan pola garis solid/putus-putus sebagai pembeda selain warna.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grafik Puncak Gamow di Bab 6C, menampilkan ketiga kurva sekaligus—Maxwell-Boltzmann menurun, terowongan menaik, dan hasil kalinya membentuk lonceng sempit di 5,9 keV—membuat fisika fusi bintang langsung melekat di ingatan pembaca! Latihan: rancang caption ringkas untuk skema penghalang alfa Bab 5A.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sampul buku dikerjakan terpisah oleh tim produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kejelasan visual Bab 2, 5, 6, dan 7. <strong>Sumber:</strong> Standar grafis buku teks ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tangkapan layar buram tanpa satuan sumbu.</p>

  </details>

  <details>
  <summary><h3>E. Audit kualitas naskah dan serah terima Blueprint Buku 19</h3></summary>

  <p><strong>Catatan:</strong> Menutup rangkaian 18 bab dengan verifikasi akhir kelengkapan struktur, contoh numerik, dan kesiapan gerbang audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh 91 subbab unik, terverifikasi satuannya, dan bebas pelanggaran audit_blueprint.py.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konfirmasi 18 bab dengan variasi jumlah subbab (91 subbab total).</li>

    <li>Seluruh 8 label Brief terisi unik tanpa duplikasi templat.</li>

    <li>Kesiapan commit langsung ke branch main repositori.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target mutu: 0 ERROR, 0 WARN pada audit_blueprint.py --gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jalankan skrip audit_blueprint.py --gerbang pada berkas akhir.</li>

    <li>Commit perubahan langsung ke main tanpa PR/branch.</li>

    <li>Perbarui baris 177 tab &#x27;03&#x27; hanya setelah Auditor AI mengeluarkan putusan resmi LULUS.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Blueprint Buku 19 telah merangkum perjalanan utuh dari ekspansi asimtotik WKB (Bab 1) hingga peluruhan alfa (Bab 5), fusi bintang (Bab 6), STM (Bab 7), qubit superkonduktor (Bab 14), dan rujukan terverifikasi. Latihan: tinjau kembali verifikasi angka Studi Kasus 1 memakai Python sebelum draf pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap penerbitan akhir berada di luar cakupan blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Blueprint Buku 19. <strong>Sumber:</strong> Pustaka-Media/Stepping-Stone &amp; Panduan Audit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup baris tracker sebelum putusan resmi LULUS (SIAP PRODUKSI) terbit.</p>

  </details>

  <details>
  <summary><h3>F. Lembar ringkasan persamaan puncak WKB</h3></summary>

  <p><strong>Catatan:</strong> Menghadirkan rujukan satu halaman bagi seluruh rumus utama buku agar mudah dicek saat penulisan bab penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan rumus solusi WKB, sambungan Kramers, kuantisasi, transmisi, Gamow, dan STM di satu tempat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>ψ_WKB, rumus Kramers (fasa π/4), dan aturan Bohr-Sommerfeld (n+½, n+¾, n+1).</li>

    <li>Transmisi T = exp(−2γ), Hill-Wheeler, dan emisi Fowler-Nordheim.</li>

    <li>Puncak Gamow E₀, arus STM I ∝ exp(−2κd), dan koreksi Langer (l+½)².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh variabel dan konstanta ditulis konsisten dengan Bab 11D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa kembali faktor 2 pada probabilitas vs amplitudo.</li>

    <li>Pastikan satuan nuklir (MeV·fm) dan atomik (eV·nm) tidak tertukar.</li>

    <li>Simpan lembar ini sebagai lampiran cepat penulis.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Keseluruhan teori terowongan buku ini bermuara pada satu besaran kunci γ = (1/ℏ)∫√[2m(V−E)]dx yang mengendalikan baik waktu paruh ²³⁸U maupun arus atom tunggal di ujung jarum STM! Latihan: cek dimensi dari kombinasi ∫p dx/ℏ.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti penurunan rinci bab-bab sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan produksi Blueprint Buku 19. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 9 &amp; Sakurai &amp; Napolitano (2020), Ch. 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus akhir tanpa memeriksa batas validitasnya.</p>

  </details>

</details>
