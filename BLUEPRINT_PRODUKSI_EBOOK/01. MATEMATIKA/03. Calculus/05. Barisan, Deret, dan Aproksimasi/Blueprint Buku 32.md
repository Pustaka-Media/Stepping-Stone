<h1>Deret Taylor dan Maclaurin</h1>

<p><strong>Catatan:</strong> Batas: deret Taylor dan Maclaurin beserta koefisien turunan, pengembangan fungsi dasar, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, batas galat, syarat kesetaraan fungsi dengan deretnya, serta aplikasi perhitungan nilai, limit, dan integral; barisan beserta kekonvergenannya dibangun pada Buku 29, deret tak hingga beserta uji konvergensinya dibangun pada Buku 30, deret pangkat umum beserta radius dan operasinya dibangun pada Buku 31, metode numerik praktis menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan analisis riil menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menuntaskan gagasan aproksimasi analitik yang dimulai dari deret pangkat. Rangkaiannya meliputi gagasan Taylor dari garis singgung ke orde tinggi, rumus koefisien Taylor dan Maclaurin, pengembangan eksponen dan trigonometri, deret logaritma dan pangkat pecah, deret binomial, ekspansi pada pusat sembarang dan pergeseran sumbu, sisa Lagrange dan pembatasan galat, pemilihan orde yang cukup, syarat fungsi analitik, contoh fungsi tandingan C^∞ non-analitik, perhitungan limit, deret fungsi komposisi, dua bab latihan pengembangan dan pembatasan galat, kesalahan umum, peta keputusan, tinjauan terpadu, aplikasi numerik presisi, latihan lintas topik, serta studi kasus pemilihan orde aproksimasi.</p>

<details>
<summary><h2>Bab 1: Gagasan Taylor: Dari Garis Singgung ke Aproksimasi Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya membangun motivasi geometris dan analitis dari aproksimasi polinomial bertingkat. Penurunan umum rumus koefisien serta analisis sisa Lagrange dibahas pada Bab 2 dan Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menjembatani aproksimasi linear kalkulus diferensial menuju polinomial berderajat n yang mencocokkan nilai dan turunan fungsi di satu titik pusat.</p>

  <details>
  <summary><h3>A. Aproksimasi linear dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan aproksimasi linear T₁(x) di sekitar titik pusat dan menjelaskan batas ketelitiannya secara geometris maupun numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan garis singgung L(x) = f(a) + f'(a)(x − a)</li>
    <li>Kesamaan nilai dan laju perubahan pertama di pusat x = a</li>
    <li>Penyimpangan kuadratik ketika |x − a| membesar atau kelengkungan tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear (polinomial Taylor orde satu T₁) dari fungsi terdiferensialkan f di pusat x = a adalah fungsi affine T₁(x) = f(a) + f'(a)(x − a) yang grafik garisnya menyinggung kurva y = f(x) di (a, f(a)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung f(a) dan f'(a). 2. Bentuk T₁(x) = f(a) + f'(a)(x − a). 3. Bandingkan galat |f(x) − T₁(x)| pada jarak kecil dan sedang dari a untuk mengamati pengaruh kelengkungan f''(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = eˣ di a = 0, diperoleh f(0) = 1 dan f'(0) = 1, sehingga T₁(x) = 1 + x. Pada x = 0,1, T₁(0,1) = 1,1 sedangkan e^{0,1} ≈ 1,105171 (galat ≈ 0,005171); pada x = 1, T₁(1) = 2 sedangkan e ≈ 2,718282 (galat ≈ 0,718282). Latihan: Tentukan T₁(x) untuk f(x) = √(1 + x) di a = 0, lalu hampiri √1,04. Kunci: T₁(x) = 1 + x/2; T₁(0,04) = 1,02 (nilai eksak √1,04 ≈ 1,019804).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau orde satu dan pengamatan galat secara empiris; rumus batas galat formal tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep garis singgung dari kalkulus diferensial menuju kebutuhan polinomial berderajat lebih tinggi pada Subbab B. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi garis singgung pada titik yang jauh dari pusat a tanpa memeriksa seberapa besar kelengkungan kurva di selang tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Menambah kesesuaian turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan aproksimasi kuadratik T₂(x) untuk menangkap kelengkungan grafik di sekitar pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pencocokan T₂(a) = f(a), T₂'(a) = f'(a), dan T₂''(a) = f''(a)</li>
    <li>Munculnya faktor pembagi 2! = 2 dari turunan kedua (x − a)²</li>
    <li>Perbaikan kelengkungan parabola terhadap garis singgung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi kuadratik T₂(x) di pusat a adalah polinomial berderajat paling tinggi dua yang menyamakan nilai fungsi, turunan pertama, dan turunan kedua dengan f di x = a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T₂(x) = f(a) + f'(a)(x − a) + [f''(a)/2!](x − a)². Prosedur: 1. Hitung f(a), f'(a), dan f''(a). 2. Bagi f''(a) dengan 2! = 2. 3. Susun T₂(x) dan uji kedekatannya terhadap f(x) di sekitar a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = cos x di a = 0, f(0) = 1, f'(0) = 0, f''(0) = −1, sehingga T₂(x) = 1 − x²/2. Pada x = 0,2 rad, T₂(0,2) = 1 − 0,02 = 0,98 sedangkan cos(0,2) ≈ 0,980067 (galat ≈ 6,7×10⁻⁵). Latihan: Bentuk T₂(x) untuk f(x) = ln(1 + x) di a = 0 dan hitung T₂(0,1). Kunci: T₂(x) = x − x²/2; T₂(0,1) = 0,095 (eksak ≈ 0,095310).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas sampai turunan kedua; bentuk umum berderajat n dibahas pada Subbab C dan Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dengan menambahkan suku kelengkungan orde dua sebelum digeneralisasi ke orde n. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis koefisien suku kuadratik sebagai f''(a) saja tanpa membagi dengan 2!, sehingga T₂''(a) menjadi dua kali lipat f''(a).</p>

  </details>

  <details>
  <summary><h3>C. Pola umum: menyesuaikan turunan sampai orde n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pola faktor n! saat menaikkan derajat polinomial aproksimasi hingga orde n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan ke-k dari (x − a)ⁿ bernilai n! saat k = n dan 0 saat k &gt; n di x = a</li>
    <li>Penyesuaian berjenjang dari T₁ hingga Tₙ</li>
    <li>Kestabilan koefisien sebelumnya saat derajat dinaikkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor berderajat n, dilambangkan Tₙ(x) atau Pₙ(x), adalah polinomial unik berderajat ≤ n yang memenuhi Tₙ⁽ᵏ⁾(a) = f⁽ᵏ⁾(a) untuk seluruh k = 0, 1, …, n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tₙ(x) = ∑_{k=0}^n c_k (x − a)ᵏ dengan c_k = f⁽ᵏ⁾(a)/k!. Setiap kenaikan orde dari T_{n−1} ke Tₙ hanya menambahkan satu suku baru [f⁽ⁿ⁾(a)/n!](x − a)ⁿ tanpa mengubah koefisien sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = eˣ di a = 0, f⁽ᵏ⁾(0) = 1 untuk semua k ≥ 0, sehingga T₃(x) = 1 + x + x²/2 + x³/6 dan T₄(x) = T₃(x) + x⁴/24. Pada x = 0,5, T₃(0,5) = 1,645833 sedangkan T₄(0,5) = 1,648438 (e^{0,5} ≈ 1,648721). Latihan: Tentukan T₃(x) untuk f(x) = sin x di a = 0 dan hitung T₃(0,3). Kunci: T₃(x) = x − x³/6; T₃(0,3) = 0,2955 (eksak ≈ 0,295520).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola koefisien dijelaskan secara induktif; pembuktian formal ketunggalan dan syarat sisa dibahas pada Bab 2 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari contoh kuadratik Subbab B ke penurunan koefisien umum di Bab 2. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan orde mengharuskan penghitungan ulang seluruh koefisien dari awal seperti pada interpolasi polinomial umum.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa pusat dipilih di titik yang mudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik pusat ekspansi a yang tepat agar turunan mudah dihitung dan jarak |x − a| tetap kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kriteria pusat ideal: nilai fungsi/turunan eksak dan kedekatan dengan titik target x</li>
    <li>Pertukaran antara kemudahan hitung di a = 0 dan kedekatan di a ≠ 0</li>
    <li>Contoh pemilihan pusat pada fungsi trigonometri dan akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pusat ekspansi a adalah titik tumpu tempat f(a) dan seluruh f⁽ᵏ⁾(a) dievaluasi untuk membangun polinomial Taylor Tₙ(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih a sedemikian rupa sehingga: (1) f(a), f'(a), … dapat dihitung secara eksak tanpa kalkulator, dan (2) jarak h = |x − a| sekecil mungkin agar suku (x − a)ⁿ cepat mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri √4,2, memilih a = 4 jauh lebih baik daripada a = 0 karena f(x) = √x tidak terdiferensialkan di 0 dan |4,2 − 4| = 0,2 kecil; diperoleh T₁(4,2) = 2 + (1/4)(0,2) = 2,05 (eksak ≈ 2,04939). Untuk cos(61°), pilih a = π/3 (60°) sehingga h = π/180 ≈ 0,01745 rad. Latihan: Tentukan pusat ideal untuk menghampiri ∛8,12 dan hitung T₁(8,12). Kunci: Pusat a = 8; T₁(8,12) = 2 + (1/12)(0,12) = 2,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kriteria pemilihan pusat secara intuitif; teknik pergeseran aljabar dibahas penuh pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk Bab 6 (pusat sembarang) dan Bab 18 (strategi pemilihan pusat numerik). Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai pusat a = 0 pada titik sasaran yang jauh (misalnya menghampiri sin(3,1) dari Maclaurin orde rendah) atau pada fungsi yang turunannya tak terdefinisi di nol.</p>

  </details>

  <details>
  <summary><h3>E. Dari aproksimasi ke deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan polinomial Taylor berhingga Tₙ(x) dengan deret Taylor tak hingga serta memahami arti konvergensi pointwise-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial Tₙ(x) sebagai jumlah parsial ke-n</li>
    <li>Transisi lim_{n→∞} Tₙ(x) menjadi deret pangkat tak hingga</li>
    <li>Perbedaan antara konvergensi deret dan kesamaan nilai dengan f(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor dari f di sekitar a adalah deret pangkat tak hingga ∑_{k=0}^∞ [f⁽ᵏ⁾(a)/k!](x − a)ᵏ yang barisan jumlah parsialnya adalah {Tₙ(x)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tₙ(x) = ∑_{k=0}^n [f⁽ᵏ⁾(a)/k!](x − a)ᵏ → ∑_{k=0}^∞ [f⁽ᵏ⁾(a)/k!](x − a)ᵏ saat n → ∞. Kesetaraan f(x) = ∑_{k=0}^∞ [f⁽ᵏ⁾(a)/k!](x − a)ᵏ berlaku hanya jika lim_{n→∞} [f(x) − Tₙ(x)] = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/(1 − x) di a = 0, Tₙ(x) = 1 + x + x² + … + xⁿ; saat n → ∞, deret konvergen ke 1/(1 − x) hanya untuk |x| &lt; 1, sedangkan pada x = 2 jumlah parsialnya divergen meski f(2) = −1 terdefinisi. Latihan: Tuliskan jumlah parsial T₂(x) dan bentuk deret tak hingga dari f(x) = 1/(1 + x) di a = 0 beserta daerah berlakunya. Kunci: T₂(x) = 1 − x + x²; deret ∑_{k=0}^∞ (−1)ᵏ xᵏ berlaku untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Radius dan uji konvergensi deret pangkat umum menjadi cakupan Buku 30 dan Buku 31; di sini fokus pada kaitan Tₙ(x) dan deret Taylor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar langsung ke penurunan koefisien formal pada Bab 2 serta konsep analitik pada Bab 9. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret Taylor otomatis konvergen dan sama dengan f(x) di seluruh domain f hanya karena semua turunan f⁽ⁿ⁾(a) ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Rumus Deret Taylor dan Maclaurin (Koefisien Turunan ke-n)</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menurunkan rumus koefisien Taylor/Maclaurin dan struktur polinomialnya; sisa Lagrange serta batas galat dibahas pada Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini membakukan notasi turunan tingkat tinggi f⁽ⁿ⁾(a), pembuktian rumus koefisien dari asumsi representasi deret pangkat, dan pembedaan polinomial vs deret.</p>

  <details>
  <summary><h3>A. Penurunan koefisien langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus koefisien cₙ = f⁽ⁿ⁾(a)/n! melalui diferensiasi suku demi suku terhadap deret pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi f(x) = ∑_{k=0}^∞ c_k (x − a)ᵏ pada selang terbuka sekitar a</li>
    <li>Evaluasi di x = a setelah diferensiasi berulang k kali</li>
    <li>Hubungan dengan teorema keunikan deret pangkat dari Buku 31</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f memiliki representasi deret pangkat ∑_{k=0}^∞ c_k (x − a)ᵏ dengan radius konvergensi R &gt; 0, maka deret tersebut dapat diturunkan suku demi suku pada (a − R, a + R) untuk mengisolasi setiap c_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi x = a memberi f(a) = c₀. 2. Turunkan ke-n kali: f⁽ⁿ⁾(x) = ∑_{k=n}^∞ k(k−1)…(k−n+1) c_k (x − a)^{k−n}. 3. Evaluasi di x = a: f⁽ⁿ⁾(a) = n! cₙ ⇒ cₙ = f⁽ⁿ⁾(a)/n! (dengan 0! = 1 dan f⁽⁰⁾ = f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f(x) = c₀ + c₁(x − 1) + c₂(x − 1)² + c₃(x − 1)³ + … memenuhi f(1) = 4, f'(1) = −2, f''(1) = 6, f'''(1) = −12, maka c₀ = 4, c₁ = −2, c₂ = 6/2! = 3, dan c₃ = −12/3! = −2. Latihan: Diketahui f(x) = ∑ c_k (x + 2)ᵏ dengan f⁽³⁾(−2) = 30 dan f⁽⁴⁾(−2) = −48. Tentukan c₃ dan c₄. Kunci: c₃ = 30/6 = 5; c₄ = −48/24 = −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat diferensiasi suku demi suku pada interior selang konvergensi diambil sebagai hasil dari Buku 31 tanpa dibuktikan ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 31 (keunikan dan turunan deret pangkat) dengan rumus resmi deret Taylor pada Subbab B. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengevaluasi turunan di x = a setelah menurunkan deret, atau menulis f⁽ⁿ⁾(x)/n! sebagai koefisien konstan padahal bergantung pada x.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Taylor di pusat a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menyusun deret Taylor suatu fungsi di pusat sembarang x = a dengan notasi sigma yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk lengkap ∑_{n=0}^∞ [f⁽ⁿ⁾(a)/n!](x − a)ⁿ</li>
    <li>Syarat eksistensi turunan semua orde di x = a</li>
    <li>Contoh penyusunan tabel turunan di pusat a ≠ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor bagi fungsi f yang memiliki turunan semua orde di x = a adalah deret pangkat ∑_{n=0}^∞ [f⁽ⁿ⁾(a)/n!](x − a)ⁿ = f(a) + f'(a)(x − a) + [f''(a)/2!](x − a)² + …</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tabel: 1. Buat kolom n = 0, 1, 2, 3, … 2. Hitung f⁽ⁿ⁾(x). 3. Evaluasi f⁽ⁿ⁾(a). 4. Hitung cₙ = f⁽ⁿ⁾(a)/n!. 5. Kalikan dengan (x − a)ⁿ dan tulis dalam notasi sigma jika polanya teratur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/x di a = 2, f⁽ⁿ⁾(x) = (−1)ⁿ n! x^{−(n+1)}, sehingga f⁽ⁿ⁾(2) = (−1)ⁿ n! / 2^{n+1}. Maka cₙ = (−1)ⁿ / 2^{n+1}, menghasilkan deret Taylor ∑_{n=0}^∞ [(−1)ⁿ / 2^{n+1}](x − 2)ⁿ = 1/2 − (x−2)/4 + (x−2)²/8 − … (berlaku untuk 0 &lt; x &lt; 4). Latihan: Susun deret Taylor untuk f(x) = e^{2x} di a = 1 dalam notasi sigma. Kunci: ∑_{n=0}^∞ [2ⁿ e² / n!](x − 1)ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik pergeseran sumbu cepat untuk memperoleh deret di pusat a ≠ 0 tanpa menghitung turunan berulang dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus induk bagi deret Maclaurin pada Subbab C dan seluruh aplikasi di bab-bab berikutnya. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan xⁿ menggantikan (x − a)ⁿ pada deret yang berpusat di a ≠ 0, atau mengevaluasi f⁽ⁿ⁾ pada x alih-alih pada a.</p>

  </details>

  <details>
  <summary><h3>C. Deret Maclaurin sebagai kasus pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menyusun deret Maclaurin sebagai bentuk khusus deret Taylor pada pusat a = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi a = 0 menghasilkan ∑_{n=0}^∞ [f⁽ⁿ⁾(0)/n!]xⁿ</li>
    <li>Penyederhanaan bentuk pangkat (x − 0)ⁿ menjadi xⁿ</li>
    <li>Syarat domain bahwa x = 0 harus berada di interior domain f</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Maclaurin dari fungsi f adalah deret Taylor f yang berpusat di a = 0, yaitu ∑_{n=0}^∞ [f⁽ⁿ⁾(0)/n!]xⁿ = f(0) + f'(0)x + [f''(0)/2!]x² + [f'''(0)/3!]x³ + …</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil a = 0 pada rumus Taylor: cₙ = f⁽ⁿ⁾(0)/n!. Prosedur: pastikan f dan seluruh turunannya terdefinisi di 0 (misalnya ln x dan √x tidak punya deret Maclaurin, melainkan ln(1 + x) dan √(1 + x)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = cos(2x), f(0) = 1, f'(0) = 0, f''(0) = −4, f'''(0) = 0, f⁽⁴⁾(0) = 16, sehingga deret Maclaurin-nya 1 − 2x² + (2/3)x⁴ − … = ∑_{k=0}^∞ [(−1)ᵏ (2x)^{2k} / (2k)!]. Latihan: Tentukan tiga suku tak nol pertama deret Maclaurin untuk f(x) = tan x. Kunci: x + (1/3)x³ + (2/15)x⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan lengkap fungsi dasar eˣ, sin x, cos x, dan ln(1 + x) dibahas khusus pada Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus spesial paling sering dipakai dari Subbab B sebelum memasuki deret baku di Bab 3. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari deret Maclaurin untuk fungsi yang tidak terdiferensialkan atau tidak terdefinisi di x = 0 seperti ln x atau 1/x.</p>

  </details>

  <details>
  <summary><h3>D. Polinomial Taylor dan sukunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan derajat polinomial Taylor Tₙ(x) dengan banyaknya suku tak nol yang muncul, serta menulisnya secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi derajat n pada Tₙ(x) sebagai indeks batas atas ∑_{k=0}^n</li>
    <li>Kasus koefisien nol pada fungsi genap atau ganjil</li>
    <li>Perbedaan antara polinomial Tₙ(x) (berhingga) dan deret Taylor (tak hingga)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor berderajat n di a adalah jumlah parsial Tₙ(x) = ∑_{k=0}^n [f⁽ᵏ⁾(a)/k!](x − a)ᵏ. Jika f⁽ⁿ⁾(a) = 0, derajat efektif polinomial Tₙ(x) dapat lebih kecil dari n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi genap di a = 0 (seperti cos x), koefisien pangkat ganjil nol sehingga T_{2m}(x) = T_{2m+1}(x). Untuk fungsi ganjil di a = 0 (seperti sin x), koefisien pangkat genap nol sehingga T_{2m−1}(x) = T_{2m}(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = cos x di a = 0, T₄(x) = 1 − x²/2! + x⁴/4! dan T₅(x) = 1 − x²/2! + x⁴/4! + 0·x⁵ = T₄(x); keduanya memiliki 3 suku tak nol, bukan 5 atau 6 suku. Latihan: Tuliskan T₄(x) dan T₅(x) untuk f(x) = sin x di a = 0. Kunci: T₄(x) = x − x³/6; T₅(x) = x − x³/6 + x⁵/120.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan orde n berdasarkan target galat tidak dibahas di sini melainkan pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas notasi jumlah parsial yang dipakai untuk mendefinisikan sisa Rₙ(x) = f(x) − Tₙ(x) di Bab 7. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira T₄(x) harus selalu memiliki 5 suku tak nol, atau menyamakan 'polinomial orde 4' dengan '4 suku tak nol pertama' pada fungsi seperti sin x dan cos x.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan penulisan rumus yang lazim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan penulisan notasi pada rumus deret Taylor dan Maclaurin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda sama dengan (=) yang tidak sah tanpa syarat sisa atau domain</li>
    <li>Kelalaian faktorial k! dan kekacauan indeks k dengan n</li>
    <li>Pencampuran pusat a = 0 dan a ≠ 0 dalam satu deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi deret Taylor yang sah harus membedakan secara tegas antara fungsi eksak f(x), polinomial hampiran Tₙ(x) (tanda ≈), dan deret tak hingga beserta interval berlakunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan baku: (1) Tulis f(x) ≈ Tₙ(x) atau f(x) = Tₙ(x) + Rₙ(x) untuk jumlah berhingga; (2) Tulis f(x) = ∑_{k=0}^∞ [f⁽ᵏ⁾(a)/k!](x − a)ᵏ hanya beserta domain konvergensinya; (3) Pastikan indeks k pada c_k, k!, dan (x − a)ᵏ serasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penulisan 'eˣ = 1 + x + x²/2 + x³/6' salah karena ruas kanan berderajat 3 sedangkan eˣ bukan polinomial; penulisan yang benar adalah eˣ ≈ 1 + x + x²/2 + x³/6 atau eˣ = 1 + x + x²/2 + x³/6 + R₃(x). Latihan: Perbaiki penulisan 'ln(1 + x) = ∑_{n=0}^∞ (−1)ⁿ xⁿ/n! untuk semua x'. Kunci: ∑_{n=1}^∞ (−1)^{n−1} xⁿ/n untuk −1 &lt; x ≤ 1 (tanpa faktorial dan indeks mulai n = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyoroti kesalahan penulisan rumus dan notasi; kesalahan konseptual tentang batas galat dikumpulkan secara khusus pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontrol mutu penulisan sebelum memasuki pengembangan deret fungsi dasar pada Bab 3–5. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda sama dengan di antara fungsi dan polinomial Taylor berhingga atau menyertakan faktorial pada deret ln(1 + x) dan deret geometri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mengembangkan Fungsi Dasar: e pangkat x, sin, dan cos</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada penurunan dan penggunaan deret Maclaurin fungsi eˣ, sin x, dan cos x beserta variasinya. Bukti formal bahwa sisa Rₙ(x) → 0 untuk semua x real dibahas pada Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini membangun tiga deret Maclaurin paling mendasar dalam kalkulus beserta sifat turunan, kombinasi linear, dan aproksimasi awalnya.</p>

  <details>
  <summary><h3>A. Deret Maclaurin e pangkat x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret Maclaurin eˣ dan memanfaatkannya untuk ekspansi fungsi eksponensial terkait seperti e^{−x} dan e^{kx}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat invarians turunan d/dx(eˣ) = eˣ sehingga f⁽ⁿ⁾(0) = 1</li>
    <li>Deret ∑_{n=0}^∞ xⁿ/n! dengan radius konvergensi R = ∞</li>
    <li>Substitusi eksponen linear seperti e^{−x} dan e^{2x}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi eksponensial alami eˣ memiliki deret Maclaurin ∑_{n=0}^∞ xⁿ/n! = 1 + x + x²/2! + x³/3! + … yang konvergen dan sama dengan eˣ untuk seluruh x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>eˣ = ∑_{n=0}^∞ xⁿ/n! (∀ x ∈ ℝ). Dengan uji rasio pada Buku 31: lim_{n→∞} |x^{n+1}/(n+1)!| · |n!/xⁿ| = lim_{n→∞} |x|/(n+1) = 0 &lt; 1, sehingga R = ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengganti x → −x/2, diperoleh e^{−x/2} = ∑_{n=0}^∞ (−1)ⁿ xⁿ / (2ⁿ n!) = 1 − x/2 + x²/8 − x³/48 + … (∀ x ∈ ℝ). Latihan: Tentukan empat suku pertama deret Maclaurin untuk f(x) = x² e^{−x}. Kunci: x² − x³ + x⁴/2 − x⁵/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti bahwa lim_{n→∞} Rₙ(x) = 0 bagi eˣ ditunda hingga Bab 9 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus Maclaurin dari Bab 2 dan menjadi dasar penurunan fungsi hiperbolik pada Subbab D. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memangkatkan konstanta pengali pada substitusi, misalnya menulis e^{2x} = 1 + 2x + 2x²/2! alih-alih 1 + 2x + (2x)²/2! = 1 + 2x + 2x².</p>

  </details>

  <details>
  <summary><h3>B. Deret Maclaurin sin dan cos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret Maclaurin sin x dan cos x dari siklus turunan orde empat serta menghafalkan bentuk bakunya dalam radian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus turunan sin x: sin, cos, −sin, −cos berulang tiap 4 orde</li>
    <li>Kesejajaran fungsi ganjil (pangkat ganjil) untuk sin x dan fungsi genap (pangkat genap) untuk cos x</li>
    <li>Syarat mutlak sudut x dalam satuan radian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam satuan radian, sin x = ∑_{k=0}^∞ (−1)ᵏ x^{2k+1}/(2k+1)! = x − x³/3! + x⁵/5! − … dan cos x = ∑_{k=0}^∞ (−1)ᵏ x^{2k}/(2k)! = 1 − x²/2! + x⁴/4! − … untuk semua x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sin x: f⁽ⁿ⁾(0) = 0 (n genap), (−1)^k (n = 2k+1). Untuk cos x: f⁽ⁿ⁾(0) = 0 (n ganjil), (−1)^k (n = 2k). Kedua deret memiliki R = ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan deret Maclaurin untuk sin(x²) hingga derajat 6: ganti x → x² pada deret sin x sehingga sin(x²) = x² − x⁶/6 + … Latihan: Tuliskan tiga suku tak nol pertama deret Maclaurin untuk f(x) = cos(3x). Kunci: 1 − (9/2)x² + (27/8)x⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Komposisi yang lebih kompleks dan pembuktian sisa dibahas pada Bab 12 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi deret dasar eˣ dari Subbab A dan langsung diuji sifat turunannya pada Subbab C. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai sudut dalam derajat (misalnya x = 30) langsung ke dalam deret Maclaurin tanpa mengonversinya ke radian (π/6).</p>

  </details>

  <details>
  <summary><h3>C. Turunan deret sinus dan kosinus saling bertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi identitas d/dx(sin x) = cos x dan d/dx(cos x) = −sin x melalui diferensiasi dan integrasi suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi suku demi suku terhadap ∑ (−1)ᵏ x^{2k+1}/(2k+1)!</li>
    <li>Penyederhanaan (2k+1)/(2k+1)! = 1/(2k)!</li>
    <li>Integrasi suku demi suku deret sin x dan penentuan konstanta integrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena radius konvergensi deret sin x dan cos x adalah R = ∞, keduanya dapat diturunkan dan diintegralkan suku demi suku di seluruh ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d/dx [∑_{k=0}^∞ (−1)ᵏ x^{2k+1}/(2k+1)!] = ∑_{k=0}^∞ (−1)ᵏ x^{2k}/(2k)! = cos x. Sebaliknya, d/dx(cos x) = ∑_{k=1}^∞ (−1)ᵏ x^{2k−1}/(2k−1)! = −∑_{m=0}^∞ (−1)ᵐ x^{2m+1}/(2m+1)! = −sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Integralkan deret cos t dari 0 ke x: ∫₀ˣ (1 − t²/2! + t⁴/4! − …) dt = x − x³/3! + x⁵/5! − … = sin x. Latihan: Buktikan dengan diferensiasi suku demi suku bahwa fungsi y(x) = ∑_{k=0}^∞ (−1)ᵏ x^{2k}/(2k)! memenuhi persamaan y'' + y = 0. Kunci: y''(x) = ∑_{k=1}^∞ (−1)ᵏ x^{2k−2}/(2k−2)! = −y(x), sehingga y'' + y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema diferensiasi deret pangkat diambil dari Buku 31; penggunaan deret untuk PDB penuh menjadi cakupan Buku 35–37.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat aljabar deret pangkat Buku 31 dengan deret trigonometri Subbab B. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menggeser indeks penjumlahan saat suku konstan k = 0 hilang setelah diferensiasi pada deret cos x.</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret Maclaurin baru lewat penjumlahan, pengurangan, dan perkalian polinomial dengan eˣ, sin x, dan cos x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi linear untuk membangun cosh x = (eˣ + e^{−x})/2 dan sinh x = (eˣ − e^{−x})/2</li>
    <li>Perkalian deret dengan xᵐ atau dengan deret lain hingga derajat tertentu</li>
    <li>Penyederhanaan suku sejenis dan pengenalan pola genap/ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua deret Maclaurin yang sama-sama konvergen pada R = ∞ dapat dijumlahkan, dikurangkan, atau dikalikan secara Cauchy untuk menghasilkan deret Maclaurin hasil kombinasi pada seluruh ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>cosh x = (eˣ + e^{−x})/2 = ∑_{k=0}^∞ x^{2k}/(2k)!; sinh x = (eˣ − e^{−x})/2 = ∑_{k=0}^∞ x^{2k+1}/(2k+1)!. Untuk perkalian f(x)g(x) hingga derajat n, kalikan polinomial Tₙ(x) dari masing-masing fungsi lalu buang suku berderajat &gt; n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan deret Maclaurin eˣ cos x hingga derajat 3. Tulis eˣ = 1 + x + x²/2 + x³/6 + … dan cos x = 1 − x²/2 + …; kalikan: 1 + x + (1/2 − 1/2)x² + (1/6 − 1/2)x³ + … = 1 + x − x³/3 + … Latihan: Tentukan deret Maclaurin untuk f(x) = eˣ + e^{−x} − 2 cos x hingga derajat 4. Kunci: (2 + x² + x⁴/12) − (2 − x² + x⁴/12) = 2x² (suku derajat 4 saling meniadakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian dua deret pangkat secara umum dibahas ringkas pada Bab 12; perkalian deret formal sudah diperkenalkan di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan deret baku Subbab A–B untuk memperluas perbendaharaan deret tanpa perlu menurunkan ulang turunan orde tinggi. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perkalian suku demi suku seperti penjumlahan (mengalikan koefisien seletak aₙ bₙ), bukannya perkalian distributif (konvolusi Cauchy).</p>

  </details>

  <details>
  <summary><h3>E. Nilai pendekatan dari deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai numerik e, sin x, dan cos x di sekitar 0 menggunakan polinomial Maclaurin dan membandingkannya dengan tanda suku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung e ≈ 1 + 1 + 1/2! + … + 1/n!</li>
    <li>Menghitung sin(0,1) dan cos(0,1) dalam radian</li>
    <li>Mengamati konvergensi cepat untuk |x| ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai hampiran dari deret dasar diperoleh dengan memotong deret pada orde n yang cukup kecil sehingga kontribusi suku tersisa dapat diabaikan sesuai ketelitian yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk deret berganti tanda seperti sin x dan cos x dengan |x| ≤ 1, syarat uji deret berganti tanda (Buku 30) memberi taksiran cepat |Rₙ(x)| ≤ |suku tak nol pertama yang dibuang|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung e dengan T₅(1) = 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 = 2 + 0,5 + 0,166667 + 0,041667 + 0,008333 = 2,716667 (eksak e ≈ 2,718282). Untuk sin(0,1), T₃(0,1) = 0,1 − 0,001/6 ≈ 0,0998333 dengan suku buangan pertama (0,1)⁵/120 ≈ 8,33×10⁻⁸. Latihan: Hampiri cos(0,2) menggunakan T₄(0,2). Kunci: 1 − 0,04/2 + 0,0016/24 = 0,9800667.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran formal sisa untuk deret yang tidak berganti tanda (seperti eˣ pada x &gt; 0) dibahas penuh menggunakan sisa Lagrange pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret dasar Subbab A–B dengan motivasi numerik Bab 1 dan pendahuluan batas galat Bab 7. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan batas suku pertama yang dibuang pada deret bertanda sama (seperti eˣ untuk x &gt; 0) seolah-olah deret tersebut berganti tanda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Deret Maclaurin Logaritma dan Pangkat Pecah</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menurunkan deret ln(1 + x), arctan x, dan pengantar (1 + x)^{1/2} dari integrasi dan perbandingan deret geometri, dengan penekanan pada batas interval konvergensi. Teori penuh deret binomial umum dibahas pada Bab 5.</p>

<p><strong>Catatan:</strong> Berbeda dengan eˣ, sin x, dan cos x yang berlaku di seluruh ℝ, deret logaritma dan pangkat pecah memiliki radius konvergensi berhingga R = 1 akibat singularitas di bidang kompleks atau titik batas domain.</p>

  <details>
  <summary><h3>A. Deret ln(1 + x) lewat integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret Maclaurin ln(1 + x) dengan mengintegralkan deret geometri 1/(1 + t) suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi 1/(1 + t) = ∑_{n=0}^∞ (−1)ⁿ tⁿ untuk |t| &lt; 1</li>
    <li>Integrasi ∫₀ˣ dt/(1 + t) menghasilkan ln(1 + x)</li>
    <li>Pengecekan kesesuaian lewat turunan langsung di x = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Maclaurin untuk ln(1 + x) adalah ∑_{n=1}^∞ (−1)^{n−1} xⁿ/n = x − x²/2 + x³/3 − x⁴/4 + … yang diturunkan dari antiturunan deret geometri 1/(1 + t) pada |t| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ln(1 + x) = ∫₀ˣ [1/(1 + t)] dt = ∫₀ˣ (∑_{n=0}^∞ (−1)ⁿ tⁿ) dt = ∑_{n=0}^∞ (−1)ⁿ x^{n+1}/(n+1) = ∑_{n=1}^∞ (−1)^{n−1} xⁿ/n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengganti x → −x, diperoleh ln(1 − x) = −∑_{n=1}^∞ xⁿ/n = −x − x²/2 − x³/3 − …; dengan mengurangkan keduanya didapat ln[(1 + x)/(1 − x)] = 2(x + x³/3 + x⁵/5 + …) yang konvergen jauh lebih cepat. Latihan: Tentukan tiga suku tak nol pertama deret Maclaurin untuk f(x) = ln(1 + 2x²) dan tentukan radius konvergensinya. Kunci: 2x² − 2x⁴ + (8/3)x⁶; radius R = 1/√2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perilaku konvergensi di kedua titik ujung x = ±1 dibahas rinci pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik integrasi suku demi suku dari Buku 31 untuk menghasilkan deret baru tanpa turunan berulang. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan penyebut n! pada deret ln(1 + x) karena tertukar dengan deret sin x atau eˣ.</p>

  </details>

  <details>
  <summary><h3>B. Batas daerah deret logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan interval konvergensi lengkap (−1, 1] untuk deret Maclaurin ln(1 + x) beserta alasan perilaku di kedua titik ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius konvergensi R = 1 dari uji rasio</li>
    <li>Divergensi deret harmonik negatif di x = −1 (berpadanan dengan asimtot ln 0)</li>
    <li>Konvergensi bersyarat deret harmonik berganti tanda ke ln 2 di x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval konvergensi deret Maclaurin ln(1 + x) adalah (−1, 1], yaitu terbuka di kiri karena divergen di x = −1 dan tertutup di kanan karena konvergen di x = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik ujung: (1) Untuk x = −1, deret menjadi −∑_{n=1}^∞ 1/n (deret harmonik, divergen ke −∞). (2) Untuk x = 1, deret menjadi ∑_{n=1}^∞ (−1)^{n−1}/n = ln 2 (konvergen oleh uji deret berganti tanda dan teorema Abel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan deret di x = 1/3 memberi ln(4/3) ≈ 1/3 − 1/18 + 1/81 ≈ 0,2901 (eksak ≈ 0,2877), jauh lebih cepat daripada memakai x = 1 untuk ln 2 yang baru mencapai 0,693 setelah ratusan suku. Latihan: Tentukan interval konvergensi lengkap untuk deret Maclaurin f(x) = ln(1 − x). Kunci: [−1, 1) (konvergen di x = −1 menuju ln 2, divergen di x = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap teorema Abel tentang kekontinuan hingga batas x = 1 menjadi bagian dari analisis riil pada Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan uji deret harmonik dan deret berganti tanda dari Buku 30 dengan fungsi logaritma. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret Maclaurin ln(1 + x) untuk menghitung ln 3 dengan mensubstitusi x = 2 yang berada di luar (−1, 1].</p>

  </details>

  <details>
  <summary><h3>C. Deret untuk pangkat pecahan satu per dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan empat suku pertama deret Maclaurin √(1 + x) lewat turunan berulang sebelum mengenal rumus binomial umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan ke-1 hingga ke-3 dari (1 + x)^{1/2} di x = 0</li>
    <li>Pola tanda berganti mulai suku kuadratik</li>
    <li>Penerapan aproksimasi akar untuk |x| &lt; 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi Maclaurin untuk f(x) = (1 + x)^{1/2} adalah deret pangkat dengan koefisien bertanda berganti setelah suku linear yang berlaku pada |x| &lt; 1 (dan sebenarnya hingga |x| ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(0) = 1; f'(0) = 1/2; f''(0) = −1/4; f'''(0) = 3/8. Maka √(1 + x) = 1 + x/2 − x²/8 + x³/16 − (5/128)x⁴ + … untuk |x| &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri √1,2, tulis √(1 + 0,2) ≈ 1 + 0,1 − 0,04/8 + 0,008/16 = 1 + 0,1 − 0,005 + 0,0005 = 1,0955 (nilai eksak √1,2 ≈ 1,095445, galat ≈ 5,5×10⁻⁵). Latihan: Gunakan tiga suku pertama deret √(1 + x) untuk menghampiri √0,98 (ambil x = −0,02). Kunci: 1 − 0,01 − 0,00005 = 0,98995 (eksak ≈ 0,989949).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup koefisien binomial (α pilih k) untuk sebarang pangkat rasional α dibahas khusus pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan motivasi konkret terhadap pola perkalian pecahan yang akan dirumuskan sebagai deret binomial pada Bab 5. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi f''(0) = −1/4 dengan 2! dan f'''(0) = 3/8 dengan 3!, sehingga salah menulis −x²/4 + 3x³/8.</p>

  </details>

  <details>
  <summary><h3>D. Deret 1/(1 − x) sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan deret geometri 1/(1 − x) dengan deret ln(1 + x) dan arctan x dari segi laju peluruhan suku dan daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan koefisien: 1 (geometri) vs 1/n (logaritma) vs 1/(2n+1) (arctan)</li>
    <li>Persamaan radius konvergensi R = 1 akibat kutub/singularitas di jarak 1 dari pusat</li>
    <li>Perbedaan perilaku pada titik ujung |x| = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret 1/(1 − x) = ∑_{n=0}^∞ xⁿ berfungsi sebagai deret pembanding baku untuk memeriksa struktur koefisien dan daerah konvergensi fungsi-fungsi beradius R = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1/(1 − x) = ∑ xⁿ (konvergen pada (−1, 1)); ln(1 + x) = ∑ (−1)^{n−1} xⁿ/n (konvergen pada (−1, 1]); arctan x = ∑ (−1)ⁿ x^{2n+1}/(2n+1) (konvergen pada [−1, 1]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = 1, deret 1/(1 − x) dan 1/(1 + x) divergen karena suku ke-n tidak menuju nol, sedangkan deret arctan x konvergen ke π/4 = 1 − 1/3 + 1/5 − 1/7 + … (deret Gregory-Leibniz). Latihan: Bandingkan jumlah suku yang dibutuhkan agar |suku berikutnya| &lt; 0,01 pada x = 0,5 untuk 1/(1 − x) dan ln(1 + x). Kunci: Untuk 1/(1−x), (0,5)ⁿ &lt; 0,01 dicapai pada n = 7; untuk ln(1+x), (0,5)ⁿ/n &lt; 0,01 dicapai pada n = 5 ((0,5)⁵/5 = 0,00625).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis titik singular kompleks secara mendalam hanya disinggung secara intuitif karena kalkulus kompleks berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan deret geometri Buku 31 dengan hasil integrasi pada Bab 4 Subbab A. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karena 1/(1 + x²) terdefinisi di seluruh ℝ, deret Maclaurin arctan x juga harus memiliki radius konvergensi R = ∞.</p>

  </details>

  <details>
  <summary><h3>E. Menulis hasil dengan batas berlakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan setiap deret Maclaurin yang diturunkan secara lengkap beserta interval konvergensi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan tiga komponen jawaban: rumus suku umum, beberapa suku awal, dan interval berlaku</li>
    <li>Penyesuaian interval setelah substitusi seperti x → ax atau x → x²</li>
    <li>Verifikasi titik ujung ketika dibutuhkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan jawaban deret Taylor yang lengkap dan sah selalu menyertakan himpunan nilai x tempat deret tersebut konvergen menuju fungsi asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(u) = ∑ cₙ uⁿ berlaku untuk |u| &lt; R, maka substitusi u = g(x) mengubah syarat daerah berlaku menjadi |g(x)| &lt; R (dengan titik ujung diuji secara terpisah bila diperlukan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena ln(1 + u) berlaku pada −1 &lt; u ≤ 1, maka untuk u = 3x, deret ln(1 + 3x) = ∑_{n=1}^∞ (−1)^{n−1} (3x)ⁿ/n berlaku pada −1 &lt; 3x ≤ 1, yakni −1/3 &lt; x ≤ 1/3. Latihan: Tentukan rumus deret Maclaurin untuk x arctan(x/2) beserta interval konvergensinya. Kunci: ∑_{n=0}^∞ [(−1)ⁿ x^{2n+2}] / [(2n+1) 2^{2n+1}] untuk −2 ≤ x ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji konvergensi titik ujung yang memerlukan uji perbandingan rumit tetap merujuk pada teknik di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin penulisan syarat daerah berlaku sebelum memasuki deret binomial pada Bab 5. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'untuk |x| &lt; 1' secara otomatis padahal variabel telah disubstitusi menjadi 2x atau x/3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Deret Binomial untuk Pangkat Rasional</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas deret binomial Newton untuk pangkat real/rasional α, termasuk pangkat pecahan dan negatif, beserta radius dan aplikasinya pada akar. Bukti konvergensi di titik ujung |x| = 1 bergantung pada nilai α dan tidak dibuktikan secara analitik penuh (cakupan Buku 39).</p>

<p><strong>Catatan:</strong> Deret binomial memperluas segitiga Pascal dari bilangan bulat positif ke sembarang pangkat real α, menyatukan akar dan pecahan rasional dalam satu rumus.</p>

  <details>
  <summary><h3>A. Koefisien binomial untuk pangkat real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan menghitung koefisien binomial umum (α pilih k) untuk sembarang bilangan real α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perluasan definisi C(n, k) tanpa memerlukan α! di pembilang</li>
    <li>Nilai konvensi (α pilih 0) = 1</li>
    <li>Kasus berhenti (terminasi) bila α bilangan bulat non-negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang bilangan real α dan bilangan bulat k ≥ 1, koefisien binomial umum didefinisikan sebagai (α pilih k) = α(α − 1)(α − 2)…(α − k + 1) / k!, dengan (α pilih 0) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(α pilih k) = [∏_{j=0}^{k−1} (α − j)] / k!. Jika α ∈ {0, 1, 2, …}, maka untuk k &gt; α terdapat faktor (α − α) = 0 sehingga koefisien menjadi 0 dan deret berhenti menjadi polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk α = 1/2 dan k = 3, (1/2 pilih 3) = [(1/2)(−1/2)(−3/2)] / 3! = (3/8)/6 = 1/16. Untuk α = −2 dan k = 3, (−2 pilih 3) = [(−2)(−3)(−4)] / 6 = −4. Latihan: Hitung koefisien binomial (1/3 pilih 3) dan (−1/2 pilih 2). Kunci: (1/3 pilih 3) = [(1/3)(−2/3)(−5/3)]/6 = 5/81; (−1/2 pilih 2) = [(−1/2)(−3/2)]/2 = 3/8.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada penghitungan koefisien; penerapannya dalam deret tak hingga dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi koefisien turunan Bab 2 dan contoh akar Bab 4 Subbab C. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menggunakan rumus α! / [k!(α − k)!] untuk α pecahan atau negatif padahal faktorial hanya terdefinisi untuk bilangan bulat non-negatif (atau lewat fungsi Gamma).</p>

  </details>

  <details>
  <summary><h3>B. Rumus deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret binomial Newton untuk (1 + x)^α dan membuktikan keterkaitan koefisiennya dengan turunan ke-k di x = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan ke-k dari (1 + x)^α adalah α(α − 1)…(α − k + 1)(1 + x)^{α − k}</li>
    <li>Bentuk deret (1 + x)^α = ∑_{k=0}^∞ (α pilih k) xᵏ</li>
    <li>Penulisan suku-suku awal hingga derajat 3 atau 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial adalah deret Maclaurin dari fungsi f(x) = (1 + x)^α yang dinyatakan sebagai ∑_{k=0}^∞ (α pilih k) xᵏ untuk |x| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1 + x)^α = 1 + αx + [α(α − 1)/2!]x² + [α(α − 1)(α − 2)/3!]x³ + … (berlaku untuk |x| &lt; 1 bila α bukan bilangan bulat non-negatif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk (1 + x)^{−1/2}, koefisiennya α = −1/2, sehingga (1 + x)^{−1/2} = 1 − (1/2)x + (3/8)x² − (5/16)x³ + … untuk |x| &lt; 1. Latihan: Tuliskan empat suku pertama deret binomial untuk (1 − x)^{1/2}. Kunci: 1 − x/2 − x²/8 − x³/16.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus pangkat negatif bulat dan pecahan dibahas lebih terperinci di Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan rumus Maclaurin Bab 2 dengan koefisien Subbab A. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda x menjadi −x pada setiap suku pangkat ganjil dan genap saat mengembangkan (1 − x)^α.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat negatif dan tanda koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pola tanda koefisien deret binomial saat α &lt; 0 dan melihat hubungannya dengan deret geometri terdiferensiasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk α = −m (m &gt; 0), seluruh faktor pembilang bertanda negatif</li>
    <li>Rumus (−m pilih k) = (−1)ᵏ C(m + k − 1, k)</li>
    <li>Verifikasi dengan turunan deret geometri untuk m = 1, 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika α = −m &lt; 0, hasil kali k faktor negatif (−m)(−m − 1)…(−m − k + 1) memberi tanda (−1)ᵏ, sehingga suku pada (1 + x)^{−m} bertanda selang-seling, sedangkan pada (1 − x)^{−m} semuanya bertanda positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1 + x)^{−m} = ∑_{k=0}^∞ (−1)ᵏ C(m + k − 1, k) xᵏ dan (1 − x)^{−m} = ∑_{k=0}^∞ C(m + k − 1, k) xᵏ untuk |x| &lt; 1 (m ∈ ℤ⁺).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk (1 + x)^{−2}, (−2 pilih k) = (−1)ᵏ (k + 1), sehingga (1 + x)^{−2} = 1 − 2x + 3x² − 4x³ + …; hasil ini tepat sama dengan −d/dx [1/(1 + x)]. Latihan: Tuliskan empat suku pertama deret Maclaurin untuk 1/(1 − x)³ dan nyatakan dalam notasi sigma. Kunci: 1 + 3x + 6x² + 10x³ = ∑_{k=0}^∞ [(k+1)(k+2)/2] xᵏ (|x| &lt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit kombinatorika secara luas (itu ranah Matematika Diskrit).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan deret binomial pangkat negatif dengan diferensiasi deret geometri dari Buku 31. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan tanda pada suku berderajat tinggi ketika α negatif dan variabelnya bertanda minus seperti (1 − 2x)^{−3}.</p>

  </details>

  <details>
  <summary><h3>D. Batas berlakunya deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan radius konvergensi R = 1 untuk deret binomial tak hingga serta memfaktorkan konstanta agar bentuknya menjadi (a + b)^α = a^α (1 + b/a)^α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rasio memberi lim_{k→∞} |c_{k+1}/c_k| |x| = |x| ⇒ R = 1</li>
    <li>Penarikan faktor konstanta dari (c + dx)^α = c^α (1 + dx/c)^α</li>
    <li>Syarat |dx/c| &lt; 1 atau |x| &lt; |c/d|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α bukan bilangan bulat non-negatif, deret binomial ∑_{k=0}^∞ (α pilih k) xᵏ memiliki radius konvergensi tepat R = 1, dan untuk bentuk (A + Bx)^α harus difaktorkan menjadi A^α (1 + Bx/A)^α dengan syarat |Bx/A| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio suku: |a_{k+1}/a_k| = |(α − k)/(k + 1)| · |x| → |x| saat k → ∞, sehingga konvergen mutlak untuk |x| &lt; 1 dan divergen untuk |x| &gt; 1. Untuk (A + Bx)^α: (A + Bx)^α = A^α ∑_{k=0}^∞ (α pilih k) (Bx/A)ᵏ pada |x| &lt; |A/B|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = √(4 + x), tarik faktor 4: √(4 + x) = 2(1 + x/4)^{1/2} = 2[1 + x/8 − x²/128 + x³/1024 − …] = 2 + x/4 − x²/64 + x³/512 − … yang berlaku untuk |x/4| &lt; 1 atau |x| &lt; 4. Latihan: Tentukan tiga suku pertama ekspansi Maclaurin untuk (9 − x)^{−1/2} dan radius konvergensinya. Kunci: 1/3 + x/54 + x²/648; radius R = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian konvergensi di titik ujung x = ±1 (yang bergantung pada α &gt; −1, −1 &lt; α ≤ 0, atau α ≤ −1) hanya dirangkum tanpa bukti analitik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan uji rasio dari Buku 30 dan teknik substitusi radius Buku 31 pada deret binomial. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mensubstitusikan (4 + x)^{1/2} ke rumus (1 + u)^{1/2} dengan u = 3 + x, padahal u = 3 + x membuat |u| ≥ 1 di sekitar x = 0 sehingga deret divergen.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian binomial untuk aproksimasi akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah bilangan di bawah tanda akar menjadi aⁿ(1 + r) dengan |r| kecil untuk menghitung nilai akar secara presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih bilangan kuadrat/pangkat sempurna terdekat dari sasaran</li>
    <li>Menjamin |r| &lt; 1 sekecil mungkin agar konvergensi cepat</li>
    <li>Mengukur selisih dua suku berurutan sebagai panduan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi akar menggunakan deret binomial dilakukan dengan menuliskan √N = √(A² + d) = A(1 + d/A²)^{1/2} di mana A² adalah kuadrat sempurna terdekat sehingga |d/A²| sekecil mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari bilangan pangkat sempurna Aᵐ terdekat ke N sehingga N = Aᵐ + d. 2. Tulis N^{1/m} = A(1 + d/Aᵐ)^{1/m}. 3. Terapkan deret binomial dengan u = d/Aᵐ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri √101 dengan 3 suku: pilih 10² = 100, sehingga √101 = 10(1 + 0,01)^{1/2} ≈ 10(1 + 0,005 − 0,0001/8) = 10(1,0049875) = 10,049875 (eksak ≈ 10,04987562). Latihan: Hampiri √24 menggunakan kuadrat sempurna terdekat hingga 3 suku. Kunci: 5(1 − 1/25)^{1/2} ≈ 5(1 − 0,02 − 0,0002) = 4,899 (eksak ≈ 4,898979).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau penghitungan praktis orde 2–3; jaminan batas galat formal dengan sisa Lagrange dibahas pada Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi numerik langsung dari Subbab D sebelum membandingkan dengan metode Newton-Raphson pada Buku 33. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pemecahan yang tidak optimal seperti √101 = √(81 + 20) = 9(1 + 20/81)^{1/2}, sehingga r lebih besar dan memerlukan jauh lebih banyak suku.</p>

  </details>

  <details>
  <summary><h3>F. Deret binomial untuk akar pangkat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan deret binomial untuk pangkat α = 1/3 maupun α = −1/3 pada aproksimasi akar pangkat tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien α = 1/3: 1, 1/3, −1/9, 5/81, −10/243</li>
    <li>Koefisien α = −1/3: 1, −1/3, 2/9, −14/81</li>
    <li>Pemilihan kubus sempurna terdekat (8, 27, 64, 125, …)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial untuk akar pangkat tiga (1 + x)^{1/3} = 1 + x/3 − x²/9 + 5x³/81 − … berlaku untuk |x| &lt; 1 dan dipakai untuk menghitung ∛N dengan memecah N di sekitar kubus sempurna terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1 + x)^{1/3} = 1 + (1/3)x − (1/9)x² + (5/81)x³ − (10/243)x⁴ + … (|x| &lt; 1). Untuk N = A³ + d, ∛N = A(1 + d/A³)^{1/3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri ∛28 dengan 3 suku: pilih A³ = 27 (A = 3), sehingga ∛28 = 3(1 + 1/27)^{1/3} ≈ 3[1 + 1/81 − 1/(9·729)] = 3(1 + 0,012346 − 0,000152) ≈ 3,03658 (eksak ≈ 3,036589). Latihan: Hampiri ∛7,92 menggunakan kubus sempurna 8 hingga 2 suku. Kunci: 2(1 − 0,01)^{1/3} ≈ 2(1 − 0,01/3) = 1,993333 (eksak ≈ 1,993311).</p>
  <h4>Batas Cakupan</h4>
  <p>Berhenti pada aproksimasi akar pangkat tiga orde rendah; pangkat rasional lain mengikuti pola koefisien Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan memperluas keterampilan aproksimasi akar kuadrat ke akar pangkat tiga. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung penyebut 3! pada suku kubik (1/3)(−2/3)(−5/3)/6 sehingga menulis 10/81 alih-alih 5/81.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ekspansi Taylor pada Titik Sembarang dan Pergeseran Sumbu</h2></summary>

<p><strong>Batas bab:</strong> Bab ini mengulas teknik membangun deret Taylor di pusat a ≠ 0 baik lewat turunan langsung maupun substitusi pergeseran u = x − a, serta transformasi daerah konvergensinya.</p>

<p><strong>Catatan:</strong> Banyak masalah tidak berpusat di nol. Bab ini memberi dua jalur: menghitung turunan di x = a atau menggeser deret Maclaurin baku yang sudah dikenal.</p>

  <details>
  <summary><h3>A. Pusat sembarang dan bentuk pangkatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor suatu fungsi di pusat a ≠ 0 dan menafsirkan pergeseran variabel u = x − a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pangkat (x − a)ⁿ sebagai koordinat lokal berpusat di a</li>
    <li>Simetri selang konvergensi (a − R, a + R) di sekitar pusat a</li>
    <li>Perbedaan koefisien antara pusat a = 0 dan pusat a ≠ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi Taylor di pusat a adalah representasi f(x) dalam pangkat (x − a), di mana perubahan variabel u = x − a memindahkan pusat a ke u = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan u = x − a atau x = a + u, lalu definisikan g(u) = f(a + u). Deret Taylor f(x) di pusat a tepat sama dengan deret Maclaurin g(u) dalam variabel u, kemudian substitusi kembali u = x − a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = cos x di pusat a = π/2, tulis x = π/2 + u sehingga f(π/2 + u) = cos(π/2 + u) = −sin u = −u + u³/3! − u⁵/5! + … Jadi cos x = −(x − π/2) + (x − π/2)³/6 − (x − π/2)⁵/120 + … (∀ x ∈ ℝ). Latihan: Tentukan deret Taylor untuk f(x) = sin x di pusat a = π. Kunci: −(x − π) + (x − π)³/3! − (x − π)⁵/5! + … = ∑_{k=0}^∞ (−1)^{k+1} (x − π)^{2k+1}/(2k+1)!.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas fungsi rasional bertingkat yang memerlukan pemecahan pecahan parsial atau manipulasi aljabar lanjutan (Subbab B &amp; D).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan rumus umum Bab 2 Subbab B dengan teknik substitusi variabel u = x − a. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Setelah memperoleh deret Maclaurin dalam u, lupa mengembalikan u menjadi (x − a) atau tetap membiarkan pangkat xⁿ.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi rasional di pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret Taylor fungsi rasional sederhana di pusat a ≠ 0 dengan menghitung pola turunan ke-n di x = a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola turunan ke-n dari (x − c)^{−1}</li>
    <li>Pembatalan faktorial n! pada koefisien Taylor</li>
    <li>Verifikasi pola pada n = 0, 1, 2, 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi rasional berbentuk 1/(cx + d), turunan ke-n menghasilkan faktorial n! yang saling meniadakan dengan penyebut n! pada koefisien Taylor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(x) = 1/(x − b) dengan a ≠ b, maka f⁽ⁿ⁾(x) = (−1)ⁿ n! (x − b)^{−(n+1)}. Evaluasi di x = a memberi cₙ = f⁽ⁿ⁾(a)/n! = (−1)ⁿ / (a − b)^{n+1}, sehingga f(x) = ∑_{n=0}^∞ [(−1)ⁿ / (a − b)^{n+1}](x − a)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/(1 − x) di pusat a = 2, f⁽ⁿ⁾(x) = n!(1 − x)^{−(n+1)}, sehingga f⁽ⁿ⁾(2) = n!(−1)^{−(n+1)} = (−1)^{n+1} n!. Maka f(x) = ∑_{n=0}^∞ (−1)^{n+1} (x − 2)ⁿ = −1 + (x − 2) − (x − 2)² + … yang berlaku untuk |x − 2| &lt; 1 atau 1 &lt; x &lt; 3. Latihan: Tentukan deret Taylor f(x) = 1/(x + 1) di pusat a = 1 dalam notasi sigma. Kunci: ∑_{n=0}^∞ [(−1)ⁿ / 2^{n+1}](x − 1)ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi rasional berpenyebut kuadrat tidak dapat dipecah di sini; jika dapat difaktorkan menjadi pecahan parsial, masing-masing suku diperlakukan seperti rumus di atas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jalur langsung lewat turunan sebagai pembanding bagi jalur aljabar pada Subbab D. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda (−1)ⁿ akibat lupa aturan rantai saat menurunkan (b − x)^{−k} dibandingkan (x − b)^{−k}.</p>

  </details>

  <details>
  <summary><h3>C. Daerah berlaku setelah pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat, radius konvergensi R, dan interval konvergensi baru yang terpusat di a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak dari pusat a ke titik singular terdekat menentukan R</li>
    <li>Menyatakan |x − a| &lt; R sebagai a − R &lt; x &lt; a + R</li>
    <li>Mengapa pemindahan pusat mengubah radius konvergensi R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika pusat ekspansi dipindahkan dari 0 ke a, radius konvergensi R untuk fungsi yang memiliki titik singular di x = s berubah menjadi jarak R = |s − a|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat deret geometri 1/(1 − r) adalah |r| &lt; 1. Setelah memfaktorkan ke bentuk K/[1 − (x − a)/L], radius konvergensi menjadi R = |L| dan interval terbukanya adalah (a − |L|, a + |L|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/x yang memiliki singularitas di x = 0, ekspansi di pusat a = 3 memiliki jarak ke singularitas R = |3 − 0| = 3, sehingga interval konvergensinya adalah (0, 6). Sedangkan di pusat a = 1, intervalnya hanya (0, 2). Latihan: Tanpa menurunkan seluruh deretnya, tentukan radius dan interval terbuka konvergensi deret Taylor f(x) = ln(x − 1) di pusat a = 5. Kunci: Singularitas logaritma di x = 1; R = |5 − 1| = 4, sehingga interval terbuka (1, 9) (dengan x = 9 juga konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji titik ujung tetap dilakukan bila diperlukan dengan substitusi ke uji deret Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep titik singular dari Buku 31 dengan ekspansi pusat sembarang di Bab 6. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radius konvergensi R adalah besaran tetap milik fungsi yang tidak berubah meskipun pusat ekspansi a digeser.</p>

  </details>

  <details>
  <summary><h3>D. Menggeser hasil deret yang sudah dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun deret Taylor di pusat a ≠ 0 secara cepat dengan memanipulasi deret Maclaurin baku tanpa menghitung turunan berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Manipulasi eˣ = eᵃ · e^{x − a}</li>
    <li>Identitas penjumlahan sudut sin x = sin(a + (x − a)) dan cos x</li>
    <li>Rekayasa aljabar 1/x = 1/[a + (x − a)] = (1/a)/[1 + (x − a)/a]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran deret baku adalah metode aljabar menulis ulang variabel x menjadi a + (x − a) lalu menerapkan sifat fungsi (eksponen, logaritma, trigonometri, atau pecahan) agar muncul deret baku dalam (x − a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. eˣ = eᵃ ∑_{n=0}^∞ (x − a)ⁿ/n!. 2. ln x = ln a + ln(1 + (x − a)/a) = ln a + ∑_{n=1}^∞ (−1)^{n−1} [(x − a)/a]ⁿ/n. 3. sin x = sin a cos(x − a) + cos a sin(x − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi f(x) = ln x di a = 2: ln x = ln 2 + ln(1 + (x − 2)/2) = ln 2 + (x − 2)/2 − (x − 2)²/8 + (x − 2)³/24 − … untuk 0 &lt; x ≤ 4. Latihan: Gunakan sifat eksponen untuk menulis deret Taylor f(x) = e^{3x} di pusat a = 1 dalam notasi sigma. Kunci: e³ ∑_{n=0}^∞ [3ⁿ (x − 1)ⁿ / n!] (∀ x ∈ ℝ).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk fungsi komposisi yang tidak memiliki identitas penjumlahan sederhana, teknik substitusi bertingkat dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat kerja Subbab A dan B serta dipakai pada perhitungan numerik berpusat dekat sasaran pada Bab 18. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ln(a + u) = ln a + ln u alih-alih ln a + ln(1 + u/a) saat menggeser fungsi logaritma.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan lazim pada pusat bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan memperbaiki kesalahan penulisan serta konvergensi yang sering terjadi pada ekspansi di pusat a ≠ 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda minus vs plus pada (x − a) saat a negatif (misal a = −2 menjadi x + 2)</li>
    <li>Tertukarnya faktor pengali eᵃ atau 1/a di depan deret</li>
    <li>Salah menuliskan syarat |x| &lt; R alih-alih |x − a| &lt; R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan pusat bergeser muncul akibat pencampuran koordinat global x dengan koordinat lokal u = x − a dalam koefisien, pangkat, maupun syarat konvergensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa pusat bergeser: (1) Jika a &lt; 0, pangkat harus (x − a) = (x + |a|); (2) Evaluasi deret di x = a harus tepat menghasilkan f(a); (3) Pertidaksamaan konvergensi harus berpusat di a, yaitu |x − a| &lt; R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'deret 1/(1 + x) di a = 1 adalah ∑ (−1)ⁿ (x − 1)ⁿ/2ⁿ untuk |x| &lt; 2' mengandung dua kesalahan: koefisien awal seharusnya 1/2^{n+1} (bukan 1/2ⁿ) dan daerahnya |x − 1| &lt; 2 (−1 &lt; x &lt; 3), bukan |x| &lt; 2. Latihan: Perbaiki kesalahan pada ekspansi eˣ di a = −1 yang ditulis 'e^{−1} ∑ (x − 1)ⁿ/n!'. Kunci: Bentuk yang benar adalah e^{−1} ∑_{n=0}^∞ (x + 1)ⁿ/n!.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus menangani kesalahan terkait pusat bergeser; kesalahan umum terkait sisa Lagrange dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan verifikasi mandiri sebelum memasuki teori sisa dan galat di Bab 7. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan uji cepat x = a pada deret akhir untuk memastikan suku konstannya benar-benar sama dengan f(a).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sisa Lagrange dan Pembatasan Galat Aproksimasi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memperkenalkan rumus sisa Lagrange Rₙ(x) dari Teorema Taylor dan metode menentukan batas atas M untuk membatasi galat |f(x) − Tₙ(x)|. Pemilihan orde n berdasarkan target toleransi dibahas khusus pada Bab 8.</p>

<p><strong>Catatan:</strong> Tanpa batas galat, polinomial Taylor hanyalah tebakan numerik. Sisa Lagrange memberi jaminan matematis seberapa jauh Tₙ(x) dari nilai eksak f(x).</p>

  <details>
  <summary><h3>A. Definisi sisa dan perannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan sisa ke-n Rₙ(x) sebagai selisih eksak antara fungsi f(x) dan polinomial Taylor Tₙ(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan identitas f(x) = Tₙ(x) + Rₙ(x)</li>
    <li>Arti |Rₙ(x)| sebagai galat mutlak hampiran</li>
    <li>Ketergantungan Rₙ(x) pada fungsi f, pusat a, orde n, dan titik x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa (remainder) orde n dari aproksimasi Taylor fungsi f di pusat a adalah fungsi Rₙ(x) = f(x) − Tₙ(x), sehingga nilai mutlak |Rₙ(x)| merupakan besar galat mutlak saat f(x) dihampiri oleh Tₙ(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) = Tₙ(x) + Rₙ(x) ⇒ galat mutlak = |f(x) − Tₙ(x)| = |Rₙ(x)|. Jika kita dapat membuktikan |Rₙ(x)| ≤ ε, maka nilai sejati f(x) dijamin berada pada selang [Tₙ(x) − ε, Tₙ(x) + ε].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = eˣ di a = 0 dan n = 2, T₂(0,1) = 1 + 0,1 + 0,005 = 1,105. Karena e^{0,1} ≈ 1,105171, sisa sejatinya adalah R₂(0,1) = 1,105171 − 1,105 = 0,000171. Latihan: Jika T₃(0,2) untuk sin(0,2) adalah 0,198667 dan nilai eksaknya 0,1986693, tentukan R₃(0,2) dan galat mutlaknya. Kunci: R₃(0,2) ≈ +2,3×10⁻⁶; galat mutlak ≈ 2,3×10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini bersifat eksak namun belum dapat dipakai menaksir galat bila f(x) belum diketahui; untuk itu dibutuhkan bentuk Lagrange pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pengenalan polinomial Taylor di Bab 1–2 dengan Teorema Taylor pada Subbab B. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda Rₙ(x) selalu positif; padahal Rₙ(x) bisa negatif bila Tₙ(x) melebihi f(x) (overestimate).</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Lagrange untuk sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan Teorema Taylor dengan Sisa Lagrange serta memaknai peran bilangan antara c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keterdiferensialan f hingga orde n + 1 pada selang I</li>
    <li>Rumus Rₙ(x) = [f⁽ⁿ⁺¹⁾(c)/(n+1)!] (x − a)^{n+1} dengan c di antara a dan x</li>
    <li>Kemiripan bentuk dengan suku ke-(n + 1) deret Taylor, namun dievaluasi di c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Taylor menyatakan bahwa jika f memiliki turunan hingga orde n + 1 pada selang terbuka I yang memuat a dan x, maka terdapat paling sedikit satu bilangan c di antara a dan x sedemikian rupa sehingga Rₙ(x) = [f⁽ⁿ⁺¹⁾(c)/(n+1)!](x − a)^{n+1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|Rₙ(x)| = |f⁽ⁿ⁺¹⁾(c)| / (n + 1)! · |x − a|^{n+1}, di mana c ∈ (a, x) jika x &gt; a atau c ∈ (x, a) jika x &lt; a. Kasus n = 0 tepat merupakan Teorema Nilai Rata-Rata: f(x) − f(a) = f'(c)(x − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin x di a = 0 dengan n = 3 pada x = 0,5, turunan ke-4 adalah f⁽⁴⁾(t) = sin t, sehingga R₃(0,5) = [sin c / 24] (0,5)⁴ untuk suatu c ∈ (0, 0,5). Latihan: Tuliskan bentuk sisa Lagrange R₂(x) untuk f(x) = √(1 + x) di a = 0 pada x = 0,1. Kunci: R₂(0,1) = [3 / (8·6·(1 + c)^{5/2})] (0,1)³ = (0,1)³ / [16(1 + c)^{5/2}] untuk suatu c ∈ (0, 0,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Taylor memakai Teorema Rolle berulang hanya diringkas idenya; penekanan di buku ini pada penggunaan rumus sisa untuk pembatasan galat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teorema inti Bab 7 yang langsung dipakai mencari batas atas M pada Subbab C. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti c dengan pusat a pada rumus sisa Lagrange, sehingga memperoleh nilai nol pada fungsi yang kebetulan f⁽ⁿ⁺¹⁾(a) = 0 (seperti sin x orde genap) atau mengecilkan galat secara keliru.</p>

  </details>

  <details>
  <summary><h3>C. Mencari batas atas turunan pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas atas M ≥ |f⁽ⁿ⁺¹⁾(t)| pada seluruh selang antara a dan x menggunakan sifat monoton dan batas trigonometri/eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip bahwa nilai c tidak diketahui secara pasti sehingga harus diambil nilai maksimum di seluruh selang</li>
    <li>Batas |sin t| ≤ 1 dan |cos t| ≤ 1 untuk fungsi trigonometri</li>
    <li>Batas fungsi monoton seperti eᵗ ≤ eˣ (x &gt; 0) dan (1 + t)^{−k} ≤ 1 (t ≥ 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta M adalah sembarang batas atas yang sah bagi |f⁽ⁿ⁺¹⁾(t)| untuk seluruh t di antara a dan x (termasuk titik ujung), sehingga |f⁽ⁿ⁺¹⁾(c)| ≤ M terjamin tanpa perlu mengetahui nilai eksak c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mencari M: 1. Hitung f⁽ⁿ⁺¹⁾(t). 2. Identifikasi selang tertutup J antara a dan x. 3. Jika |f⁽ⁿ⁺¹⁾(t)| monoton naik pada J, ambil M = nilai di ujung kanan; jika monoton turun, ambil nilai di ujung kiri; untuk sin/cos, pakai M = 1 (atau batas yang lebih ketat jika selang sempit). 4. Untuk e^b dengan b &gt; 0 belum diketahui nilainya, pakai batas atas kasar e &lt; 3 (atau 2,72).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = ln(1 + x) pada selang [0, 0,2] dengan n = 3, f⁽⁴⁾(t) = −6/(1 + t)⁴. Karena |f⁽⁴⁾(t)| = 6/(1 + t)⁴ monoton turun pada [0, 0,2], nilai terbesarnya terjadi di ujung kiri t = 0, sehingga M = 6/(1 + 0)⁴ = 6. Untuk f(x) = eˣ pada [0, 0,5], eᵗ naik sehingga eᵗ ≤ e^{0,5} &lt; √4 = 2 (atau e^{0,5} &lt; 3^{0,5} &lt; 1,75). Latihan: Tentukan batas atas M yang sah untuk |f⁽⁴⁾(t)| bagi f(x) = (1 + x)^{1/2} pada selang [−0,1, 0]. Kunci: f⁽⁴⁾(t) = −15/[16(1 + t)^{7/2}], maksimum mutlak di ujung kiri t = −0,1, yakni M = 15/[16(0,9)^{7/2}] ≈ 1,357 (atau M = 15/[16(0,9)⁴] &lt; 1,43).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencari nilai maksimum global dengan turunan orde lebih tinggi bila batas monoton atau batas konstanta sederhana sudah cukup tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan input M untuk dimasukkan ke dalam ketaksamaan batas galat pada Subbab D. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai turunan di titik tengah atau di ujung yang salah pada fungsi monoton turun seperti (1 + t)^{−k} ketika t &gt; 0 (memakai t = 0,2 padahal maksimum ada di t = 0).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas atas galat aproksimasi Taylor |Rₙ(x)| ≤ M |x − a|^{n+1}/(n + 1)! secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi M, n, dan jarak |x − a| ke dalam ketaksamaan Taylor</li>
    <li>Membedakan antara batas galat |Rₙ(x)| ≤ E dan selang kepercayaan [Tₙ(x) − E, Tₙ(x) + E]</li>
    <li>Penulisan angka batas galat dengan pembulatan ke atas agar jaminan tetap sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat (error bound) E adalah bilangan positif yang memenuhi |Rₙ(x)| ≤ [M / (n + 1)!] |x − a|^{n+1} ≤ E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|f(x) − Tₙ(x)| = |Rₙ(x)| ≤ [M / (n + 1)!] |x − a|^{n+1}. Catatan pembulatan: saat menyederhanakan batas atas menjadi desimal, selalu bulatkan ke atas (ceiling) agar tanda ≤ tetap berlaku sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri e^{0,2} dengan T₃(0,2) = 1 + 0,2 + 0,02 + 0,001333 = 1,221333. Pada [0, 0,2], f⁽⁴⁾(t) = eᵗ ≤ e^{0,2} &lt; 3^{0,2} &lt; 1,3 (atau pakai batas aman e^{0,2} &lt; e &lt; 3). Dengan M = 3, |R₃(0,2)| ≤ [3 / 24] (0,2)⁴ = 0,125 × 0,0016 = 0,0002 = 2×10⁻⁴. Latihan: Hitung batas galat T₂(0,1) untuk f(x) = cos x di a = 0 dengan M = 1 (ingat T₂(x) = T₃(x) sehingga boleh memakai n = 3!). Kunci: Menggunakan n = 3 karena koefisien x³ adalah 0, |R₃(0,1)| ≤ [1/24](0,1)⁴ ≈ 4,17×10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan n dari target toleransi E yang diberikan di muka menjadi bahasan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi langkah C dengan hasil numerik jaminan ketelitian yang dipakai dalam aplikasi Bab 18. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan nilai batas atas galat ke bawah (misal 4,17×10⁻⁶ ditulis ≤ 4×10⁻⁶), yang dapat merusak kesahihan ketaksamaan.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan batas galat dengan galat sebenarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan mengapa batas galat Lagrange umumnya lebih besar (konservatif) daripada galat mutlak sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan |Rₙ(x)| sejati dengan batas atas M|x − a|^{n+1}/(n + 1)!</li>
    <li>Sumber kekonservatifan: penggantian f⁽ⁿ⁺¹⁾(c) oleh supremum M dan pembulatan M</li>
    <li>Kapan batas Lagrange sudah cukup tajam vs terlalu longgar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat Lagrange adalah jaminan terburuk (worst-case upper bound), sehingga selalu memenuhi |Rₙ(x)|_{sejati} ≤ E_{Lagrange}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio ketajaman = |Rₙ(x)|_{sejati} / E_{Lagrange} ≤ 1. Semakin sempit selang [a, x] dan semakin ketat pilihan M, semakin mendekati 1 rasio tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cos(0,1) dengan T₂(0,1) = 0,995, nilai eksak cos(0,1) ≈ 0,995004165, sehingga galat sejati ≈ 4,165×10⁻⁶. Jika memakai n = 2 (M = 1), batas Lagrange memberi |R₂(0,1)| ≤ (0,1)³/6 ≈ 1,67×10⁻⁴ (40 kali lebih besar dari galat sejati); namun dengan mengenali T₂ = T₃ dan memakai n = 3 (M = 1), batas menjadi (0,1)⁴/24 ≈ 4,167×10⁻⁶ yang nyaris tepat sama dengan galat sejati! Latihan: Bandingkan galat sejati T₁(0,1) untuk eˣ (e^{0,1} ≈ 1,105171) dengan batas Lagrange memakai M = 3. Kunci: Galat sejati = 0,005171; batas Lagrange = 3(0,1)²/2 = 0,015 (sekitar 3 kali lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk sisa lain seperti sisa Cauchy atau sisa integral yang lebih lanjut (disinggung singkat pada Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan memotivasi strategi pemilihan orde pada Bab 8. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hitungan salah hanya karena batas galat Lagrange lebih besar daripada galat sebenarnya, atau mengira batas galat sama dengan galat sejati.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Galat Jumlah Terpotong dan Pemilihan Orde yang Cukup</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada masalah terbalik dari Bab 7: menentukan derajat n minimum agar galat kurang dari toleransi ε, serta membandingkan taksiran Lagrange dengan taksiran deret berganti tanda. Analisis komputasi mesin dan floating-point menjadi milik Buku 33.</p>

<p><strong>Catatan:</strong> Dalam praktik sains dan rekayasa, pengguna sering menuntut ketelitian tertentu (misalnya 10⁻⁴ atau 5 angka di belakang koma), sehingga penentuan orde n menjadi langkah krusial.</p>

  <details>
  <summary><h3>A. Menyusun ketaksamaan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan target ketelitian ε ke dalam ketaksamaan sisa Lagrange atau suku deret berganti tanda untuk dicari nilai n-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Merumuskan [M/(n+1)!] |x − a|^{n+1} ≤ ε</li>
    <li>Menentukan apakah M bergantung pada n (misal ln(1+x)) atau konstan (sin x, cos x, eˣ)</li>
    <li>Menangani toleransi yang dinyatakan dalam jumlah angka desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan desain orde adalah syarat cukup [Mₙ / (n + 1)!] |x − a|^{n+1} ≤ ε (untuk sisa Lagrange) atau |a_{n+1}(x)| ≤ ε (untuk deret berganti tanda yang memenuhi syarat Leibniz) agar hampiran memenuhi toleransi ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desimal: ketelitian 'd angka di belakang koma' atau 'galat kurang dari 0,5 × 10^{−d}' mensyaratkan |Rₙ(x)| ≤ 5 × 10^{−(d+1)} (atau secara konservatif &lt; 10^{−d} jika didefinisikan sebagai batas mutlak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar eˣ di selang [0, 1] memiliki galat &lt; 0,001, dengan M = 3 (karena e¹ &lt; 3), susun ketaksamaan 3 / (n + 1)! &lt; 0,001 ⇔ (n + 1)! &gt; 3000. Latihan: Susun ketaksamaan Lagrange untuk mencari n agar Tₙ(x) bagi sin x di a = 0 memiliki galat &lt; 10⁻⁵ pada seluruh selang [−0,5, 0,5]. Kunci: [1 / (n + 1)!] (0,5)^{n+1} &lt; 10⁻⁵ atau (n + 1)! · 2^{n+1} &gt; 10⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian numerik ketaksamaan dengan mencoba nilai n dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Membalik prosedur Bab 7 Subbab D dari 'diberikan n, cari galat' menjadi 'diberikan galat, cari n'. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai toleransi 10⁻⁴ sebagai ε ketika soal meminta 'benar sampai 4 angka desimal' yang lebih ketat (biasanya 0,5×10⁻⁴ = 5×10⁻⁵).</p>

  </details>

  <details>
  <summary><h3>B. Mencoba orde bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan ketaksamaan faktorial secara sistematis dengan menguji nilai n = 1, 2, 3, … hingga syarat terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung tabel nilai (n + 1)! dan pangkat |x − a|^{n+1}</li>
    <li>Menentukan nilai n terkecil yang memenuhi ketaksamaan</li>
    <li>Mengenali efisiensi orde pada fungsi genap/ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode uji bertahap adalah pencarian bilangan bulat non-negatif terkecil n sehingga nilai batas galat E(n) ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung E(1), E(2), E(3), … secara berurutan (memanfaatkan E(n) = E(n − 1) · [|x − a| / (n + 1)] bila M tetap). 2. Berhenti tepat pada n pertama yang memenuhi E(n) ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan 3/(n+1)! &lt; 0,001 ((n+1)! &gt; 3000): untuk n = 5, 6! = 720 (belum); untuk n = 6, 7! = 5040 &gt; 3000 (terpenuhi). Jadi orde n = 6 cukup menjamin galat eˣ di [0, 1] &lt; 0,001. Latihan: Cari n terkecil agar [1/(n+1)!](0,5)^{n+1} &lt; 10⁻⁵ untuk sin x di [−0,5, 0,5]. Kunci: Uji n = 5: 6!·64 = 46.080 (&lt; 10⁵); uji n = 6: 7!·128 = 645.120 &gt; 10⁵. Jadi n = 6 (atau T₅ cukup jika dihitung langsung? Tidak, T₅ untuk sin x punya R₅ = R₆ karena koefisien x⁶ = 0, sehingga R₅ memakai turunan ke-7: (0,5)⁷/7! ≈ 1,55×10⁻⁶ &lt; 10⁻⁵, jadi T₅(x) sudah cukup!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan fungsi invers faktorial atau aproksimasi Stirling karena tidak diperlukan untuk nilai n kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan ketaksamaan dari Subbab A dan memperhatikan efisiensi fungsi genap/ganjil dari Bab 2 Subbab D. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan n = k padahal nilai k tersebut adalah (n + 1) pada faktorial (misalnya 7! &gt; 3000 lalu menjawab n = 7 padahal n + 1 = 7 ⇒ n = 6).</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh jarak ke pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis bagaimana pelebaran jarak h = |x − a| menuntut kenaikan orde n secara drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju pertumbuhan h^{n+1} vs (n + 1)!</li>
    <li>Perbandingan jumlah suku saat h = 0,1, h = 1, dan h = 5</li>
    <li>Mengapa pemindahan pusat lebih hemat daripada menaikkan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas jarak menyatakan ketergantungan kuat batas galat terhadap h = |x − a| melalui faktor h^{n+1}/(n + 1)!.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk h &lt; 1, h^{n+1} menyusut secara eksponensial sehingga orde kecil (n = 2..4) sudah memadai. Untuk h &gt; 1, h^{n+1} membesar lebih dulu sebelum (n + 1)! menyalip saat n + 1 &gt; h (berdasarkan uji rasio).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri sin x dengan galat &lt; 10⁻⁴: di x = 0,1 (h = 0,1), T₁(0,1) = 0,1 memiliki R₁ = R₂ ≤ (0,1)³/6 ≈ 1,67×10⁻⁴ (hampir cukup) dan T₃ cukup dengan galat ≈ 8,3×10⁻⁸. Namun di x = 3 (h = 3) dari pusat a = 0, suku baru mulai mengecil setelah n &gt; 3 dan memerlukan n ≥ 11 agar 3^{12}/12! &lt; 10⁻⁴; jauh lebih hemat menggeser pusat ke a = π sehingga h = |3 − π| ≈ 0,1416! Latihan: Tentukan berapa kali lipat batas galat R₃ membesar jika jarak |x − a| digandakan dari 0,1 menjadi 0,2 (dengan M tetap). Kunci: Faktor pembesaran = 2^{3+1} = 16 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi perancangan pemindahan pusat untuk target tertentu dipraktikkan penuh pada Bab 18 dan Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil Bab 6 (pergeseran pusat) dengan efisiensi orde pada Subbab B. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan jarak |x − a| hanya menggandakan galat Tₙ(x), padahal galat membesar sebesar 2^{n+1} kali.</p>

  </details>

  <details>
  <summary><h3>D. Galat jumlah terpotong pada deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan estimasi galat deret berganti tanda (uji Leibniz) dapat menggantikan sisa Lagrange dengan lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat uji deret berganti tanda: tanda berselang-seling, |b_{k+1}| ≤ |b_k|, dan lim b_k = 0</li>
    <li>Taksiran |Rₙ(x)| ≤ |suku tak nol pertama yang dibuang|</li>
    <li>Kapan syarat monoton gagal untuk |x| besar sebelum suku tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret Taylor yang membentuk deret berganti tanda monoton menuju nol di titik x tertentu, galat pemotongan Tₙ(x) tidak melebihi nilai mutlak suku tak nol pertama yang diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∑ (−1)ᵏ b_k memenuhi b_{k+1} ≤ b_k dan b_k → 0, maka |f(x) − Sₙ(x)| ≤ b_{n+1}. Bila syarat hanya mulai berlaku setelah indeks k₀, taksiran hanya sah untuk n ≥ k₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cos(1) = 1 − 1/2! + 1/4! − 1/6! + …, tanda berganti dan suku turun monoton sejak awal, sehingga |cos(1) − T₄(1)| ≤ 1/6! = 1/720 ≈ 0,001389. Untuk e^{−0,5} = 1 − 0,5 + 0,5²/2! − …, |R₃(−0,5)| ≤ (0,5)⁴/24 ≈ 0,002604. Latihan: Tentukan banyak suku tak nol minimum deret Maclaurin arctan(0,2) agar galat &lt; 10⁻⁴ menggunakan taksiran deret berganti tanda. Kunci: Suku ke-k bernilai (0,2)^{2k+1}/(2k+1); untuk k = 0: 0,2; k = 1: 0,008/3 ≈ 0,00267; k = 2: (0,2)⁵/5 = 6,4×10⁻⁵ &lt; 10⁻⁴. Jadi 2 suku tak nol pertama (x − x³/3) sudah cukup!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori umum deret berganti tanda tidak dibuktikan ulang karena sudah menjadi materi inti Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan uji deret berganti tanda Buku 30 secara langsung dengan pembatasan galat Taylor Bab 7–8. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas suku pertama yang dibuang pada deret yang tidak berganti tanda (seperti e^{0,5} atau ln(1 − 0,5)) atau saat suku masih membesar di awal (misal sin(5) sebelum k = 2).</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan hasil lengkap dengan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun penyajian akhir hampiran numerik yang memuat polinomial, nilai hampiran, orde terpilih, dan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan nilai Tₙ(x) dan selang nilai sejati [Tₙ(x) − E, Tₙ(x) + E]</li>
    <li>Menghindari penulisan digit lebih banyak daripada jaminan galat</li>
    <li>Format ringkas namun dapat diaudit ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil hampiran berorde cukup adalah pernyataan lengkap yang mencantumkan pusat a, orde n, bentuk Tₙ(x), nilai numerik, serta ketaksamaan jaminan |f(x) − Tₙ(x)| ≤ E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format baku: f(x) ≈ Tₙ(x) (pusat a, orde n), dengan |Rₙ(x)| ≤ E, sehingga f(x) ∈ [Tₙ(x) − E, Tₙ(x) + E]. Pastikan angka signifikan pada Tₙ(x) tidak menyesatkan pembaca di luar orde galat E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri e^{0,1} dengan galat &lt; 10⁻⁵: pilih a = 0, M = 2 (karena e^{0,1} &lt; 2); untuk n = 3, |R₃(0,1)| ≤ 2(0,1)⁴/24 ≈ 8,33×10⁻⁶ &lt; 10⁻⁵. Nilai T₃(0,1) = 1 + 0,1 + 0,005 + 0,0001667 = 1,1051667, sehingga e^{0,1} ∈ [1,105158, 1,105175]. Latihan: Susun kesimpulan lengkap untuk hampiran sin(0,1) menggunakan T₃(0,1) beserta jaminan galatnya (M = 1). Kunci: sin(0,1) ≈ T₃(0,1) = 0,09983333 (pusat 0, orde 3); karena koefisien x⁴ = 0, |R₄(0,1)| ≤ (0,1)⁵/120 ≈ 8,33×10⁻⁸, sehingga sin(0,1) ∈ [0,09983325, 0,09983342].</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus penuh penyusunan laporan pemilihan orde di berbagai skenario dirangkum di Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan langsung menjadi format standar bagi soal latihan Bab 14 serta aplikasi Bab 18. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka hampiran hingga 10 desimal padahal batas galat yang dijamin hanya 10⁻², sehingga 8 digit terakhir bersifat palsu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Analitik dan Kapan Deret Taylor Mewakili Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menetapkan syarat perlu dan cukup agar deret Taylor benar-benar sama dengan f(x), yakni lim_{n→∞} Rₙ(x) = 0, serta membuktikannya untuk fungsi elementer dasar. Konstruksi lengkap fungsi tandingan non-analitik dibahas pada Bab 10.</p>

<p><strong>Catatan:</strong> Memiliki semua turunan di x = a dan bahkan konvergennya deret Taylor belum menjamin deret tersebut konvergen ke f(x) sendiri. Bab ini membahas syarat kesetaraan itu secara formal.</p>

  <details>
  <summary><h3>A. Syarat sisa menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan membuktikan kriteria kesetaraan f(x) = ∑_{k=0}^∞ [f⁽ᵏ⁾(a)/k!](x − a)ᵏ melalui lim_{n→∞} Rₙ(x) = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan eksak f(x) − Tₙ(x) = Rₙ(x)</li>
    <li>Limit barisan jumlah parsial Tₙ(x) menuju f(x) ekuivalen dengan Rₙ(x) → 0</li>
    <li>Peran batas atas Lagrange sebagai alat bukti Rₙ(x) → 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor suatu fungsi f di pusat a konvergen ke f(x) pada suatu titik x jika dan hanya jika lim_{n→∞} Rₙ(x) = 0, di mana Rₙ(x) = f(x) − Tₙ(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema: Jika terdapat konstanta M(x) (atau batas atas seragam M pada selang) atau pertumbuhan polinomial terkendali sehingga lim_{n→∞} [sup_{t∈[a,x]} |f⁽ⁿ⁺¹⁾(t)| · |x − a|^{n+1}/(n + 1)!] = 0, maka lim_{n→∞} Rₙ(x) = 0 dan deret Taylor mewakili f(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |f⁽ⁿ⁾(t)| ≤ C · Kⁿ pada selang [a − r, a + r], maka |Rₙ(x)| ≤ C · (K|x − a|)^{n+1}/(n + 1)! → 0 saat n → ∞ untuk setiap x pada selang itu karena limit suku eksponensial dibagi faktorial selalu nol. Latihan: Misalkan f memenuhi |f⁽ⁿ⁾(t)| ≤ 2ⁿ⁺¹ untuk semua t ∈ [−1, 1] dan semua n ≥ 0. Buktikan deret Maclaurin f konvergen ke f(x) pada [−1, 1]. Kunci: |Rₙ(x)| ≤ 2^{n+2} |x|^{n+1}/(n + 1)! ≤ 2 · 2^{n+1}/(n + 1)! → 0 saat n → ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk sisa integral secara mendalam; penekanan tetap pada syarat limit sisa Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Mengangkat konsep sisa Bab 7 dari alat estimasi numerik berhingga menjadi teorema konvergensi tak hingga. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cukup menunjukkan koefisien cₙ = f⁽ⁿ⁾(a)/n! ada dan deret ∑ cₙ(x−a)ⁿ konvergen, lalu menyimpulkan jumlahnya pasti sama dengan f(x).</p>

  </details>

  <details>
  <summary><h3>B. Fungsi analitik pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan fungsi analitik real (kelas C^ω) serta membedakannya dari fungsi licin tak hingga (kelas C^∞).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi analitik di sekitar titik a dan pada selang terbuka I</li>
    <li>Hierarki kelas fungsi: C⁰ ⊃ C¹ ⊃ … ⊃ C^∞ ⊃ C^ω (analitik)</li>
    <li>Sifat ketertutupan fungsi analitik terhadap operasi aljabar dan komposisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f dikatakan analitik real (ditulis f ∈ C^ω(I)) pada selang terbuka I jika untuk setiap titik a ∈ I, terdapat selang terbuka di sekitar a di mana f(x) tepat sama dengan deret Taylor-nya di pusat a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap fungsi analitik pasti terdiferensialkan tak hingga kali (C^ω ⊂ C^∞), tetapi tidak sebaliknya (C^∞ ⊄ C^ω). Polinomial, fungsi rasional pada domainnya, eˣ, sin x, cos x, dan ln x (pada x &gt; 0) semuanya analitik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/(1 + x²) analitik di seluruh ℝ meskipun deret Maclaurin-nya hanya beradius R = 1, sebab di setiap pusat a ∈ ℝ ia memiliki deret Taylor lokal yang konvergen ke f(x) pada selang (a − √(1+a²), a + √(1+a²)). Latihan: Jelaskan mengapa f(x) = |x|³ termasuk C²(ℝ) tetapi bukan analitik di x = 0. Kunci: Turunan ketiga f'''(0) tidak ada (loncat dari −6 ke +6), sehingga f ∉ C^∞ dan otomatis bukan analitik di 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori fungsi analitik kompleks (holomorfik) yang menjadi alasan radius konvergensi di bidang kompleks berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan istilah resmi 'analitik' yang akan diuji batasnya melalui contoh tandingan pada Bab 10. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'punya turunan semua orde (C^∞)' dengan 'analitik (C^ω)'.</p>

  </details>

  <details>
  <summary><h3>C. Bukti sisa menuju nol untuk fungsi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara lengkap bahwa deret Maclaurin eˣ, sin x, dan cos x sama dengan fungsinya untuk seluruh x ∈ ℝ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta kunci: lim_{n→∞} xⁿ/n! = 0 untuk setiap x ∈ ℝ</li>
    <li>Bukti untuk sin x dan cos x memakai batas seragam |f⁽ⁿ⁺¹⁾(c)| ≤ 1</li>
    <li>Bukti untuk eˣ memakai batas eᶜ ≤ max(1, eˣ) yang bebas dari n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian kesetaraan deret Maclaurin fungsi dasar membuktikan bahwa lim_{n→∞} Rₙ(x) = 0 berlaku untuk setiap bilangan real x yang dipilih tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk sin x dan cos x: |Rₙ(x)| ≤ |x|^{n+1}/(n+1)! → 0 (∀ x ∈ ℝ). 2. Untuk eˣ: f⁽ⁿ⁺¹⁾(c) = eᶜ ≤ M_x dengan M_x = 1 jika x ≤ 0 dan M_x = eˣ jika x &gt; 0; maka |Rₙ(x)| ≤ M_x |x|^{n+1}/(n+1)! → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengapa lim_{n→∞} |x|ⁿ/n! = 0 untuk x = 100? Karena deret ∑ 100ⁿ/n! konvergen oleh uji rasio (rasio 100/(n+1) → 0 &lt; 1), maka oleh uji suku ke-n (Buku 30) sukunya harus menuju nol. Latihan: Buktikan bahwa deret Maclaurin cosh x = (eˣ + e^{−x})/2 sama dengan cosh x untuk semua x ∈ ℝ. Kunci: Karena eˣ dan e^{−x} masing-masing sama dengan deret Maclaurin-nya di seluruh ℝ, kombinasi linear (eˣ + e^{−x})/2 juga sama dengan jumlah deretnya di seluruh ℝ (atau pakai |Rₙ(x)| ≤ cosh(|x|)|x|^{n+1}/(n+1)! → 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti Rₙ(x) → 0 untuk ln(1 + x) pada (−1, 1] lebih rumit menggunakan sisa bentuk integral/Cauchy sehingga tidak dibuktikan penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan klaim yang sebelumnya hanya dipakai sebagai fakta pada Bab 3. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Dalam bukti eˣ, membiarkan c bergantung pada n tanpa membatasinya oleh konstanta M_x yang independen terhadap n.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang deretnya tidak mewakili</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua mekanisme kegagalan deret Taylor mewakili f(x): deret divergen di luar radius atau deret konvergen ke fungsi lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: Deret hanya berlaku di sebagian domain fungsi (misal 1/(1+x²) untuk |x| ≥ 1)</li>
    <li>Kasus 2: Deret konvergen di seluruh ℝ, tetapi jumlahnya bukan f(x) (fungsi non-analitik C^∞)</li>
    <li>Peran batas Rₙ(x) ≠ 0 sebagai penyebab bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah fungsi f gagal diwakili oleh deret Taylor-nya di titik x apabila deret tersebut divergen di x atau konvergen menuju nilai g(x) ≠ f(x), yang berarti lim_{n→∞} Rₙ(x) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kemungkinan di titik x: (a) deret divergen ⇒ gagal; (b) deret konvergen ke g(x) = f(x) ⇒ berhasil (Rₙ → 0); (c) deret konvergen ke g(x) ≠ f(x) ⇒ gagal (Rₙ → f(x) − g(x) ≠ 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1/(1 + x²) di pusat 0, pada x = 2 fungsi bernilai 1/5 = 0,2, tetapi deret Maclaurin-nya 1 − 4 + 16 − 64 + … divergen (Kasus 1). Contoh Kasus 2 adalah fungsi datar f(x) = e^{−1/x²} (x ≠ 0), f(0) = 0 yang deret Maclaurin-nya 0 + 0x + 0x² + … konvergen ke 0 untuk semua x, namun f(x) &gt; 0 untuk x ≠ 0. Latihan: Tentukan apakah f(x) = ln(1 + x) di x = 2 termasuk Kasus 1 atau Kasus 2. Kunci: Kasus 1, karena deret Maclaurin-nya divergen di x = 2 (di luar (−1, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap sifat turunan f(x) = e^{−1/x²} dikhususkan pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori kesetaraan Subbab A–C menuju studi kasus tandingan pada Bab 10. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa asalkan deret Taylor konvergen (misalnya konvergen ke 0), hasilnya pasti sama dengan fungsi f(x) semula.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan dengan benar pada soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen yang sah saat diminta membuktikan atau menyangkal kesetaraan suatu fungsi dengan deret Taylor-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa eksistensi turunan semua orde di pusat</li>
    <li>Menentukan interval konvergensi deret pangkatnya</li>
    <li>Membuktikan lim_{n→∞} Rₙ(x) = 0 pada interval tersebut (atau memberi contoh tandingan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan kesetaraan f(x) = ∑ cₙ(x − a)ⁿ hanya sah apabila dua hal terpenuhi: deret konvergen pada x dan sisa Rₙ(x) menuju nol saat n → ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur verifikasi: 1. Hitung deret Taylor di a. 2. Cari interval konvergensi I (teknik Buku 31). 3. Untuk fungsi elementer baku (eˣ, sin x, cos x, geometri, binomial), gunakan teorema kesetaraan yang sudah terbukti; untuk fungsi abstrak atau khusus, cek Rₙ(x) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ditanya 'Apakah ∑_{n=0}^∞ xⁿ/n! = eˣ untuk semua x?', jawabannya ya karena R = ∞ dan |Rₙ(x)| ≤ max(1, eˣ)|x|^{n+1}/(n+1)! → 0. Latihan: Jika diketahui f(x) = sin x + g(x) di mana g(x) = e^{−1/x²} (x ≠ 0), g(0) = 0, apakah deret Maclaurin f sama dengan sin x atau sama dengan f(x)? Kunci: Deret Maclaurin f tepat sama dengan deret Maclaurin sin x (karena semua g⁽ⁿ⁾(0) = 0), sehingga deretnya konvergen ke sin x, bukan ke f(x) untuk x ≠ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema unik kelanjutan analitik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan panggung bagi pembuktian penuh fungsi tandingan Cauchy pada Bab 10. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada langkah 'uji rasio menunjukkan R = ∞' lalu langsung menyimpulkan deret sama dengan f(x) tanpa meninjau sisa Rₙ(x).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh Fungsi dengan Turunan Semua Orde Nol yang Bukan Nol</h2></summary>

<p><strong>Batas bab:</strong> Bab ini mengulas secara konseptual dan analitis contoh tandingan klasik Cauchy f(x) = e^{−1/x²} (dan versi nol di nol) untuk menunjukkan batas antara C^∞ dan analitik. Penghitungan turunan ke-n secara umum hanya diringkas strukturnya tanpa induksi panjang yang berbelit.</p>

<p><strong>Catatan:</strong> Contoh tandingan Cauchy adalah salah satu pelajaran paling terkenal dalam analisis kalkulus: sebuah fungsi bisa sangat mulus (turunan semua orde ada dan nol di titik pusat) namun sama sekali tidak tertangkap oleh deret Taylor-nya.</p>

  <details>
  <summary><h3>A. Bentuk fungsi tandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi fungsi tandingan f(x) = e^{−1/x²} (x ≠ 0), f(0) = 0 dan menjelaskan perilaku peluruhannya di dekat nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sepotong-sepotong di x ≠ 0 dan x = 0</li>
    <li>Mengapa e^{−1/x²} meluruh lebih cepat dari xⁿ mana pun saat x → 0</li>
    <li>Positifitas nilai f(x) &gt; 0 untuk setiap x ≠ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tandingan Cauchy didefinisikan oleh f(x) = e^{−1/x²} untuk x ≠ 0 dan f(0) = 0, yang bersifat kontinu, positif untuk x ≠ 0, serta sangat datar di sekitar x = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan t = 1/x². Saat x → 0, t → +∞. Karena eᵗ tumbuh lebih cepat daripada pangkat tᵐ mana pun (lim_{t→∞} tᵐ / eᵗ = 0), maka lim_{x→0} e^{−1/x²} / |x|^{2m} = lim_{t→∞} tᵐ e^{−t} = 0 untuk semua m &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = 0,1, f(0,1) = e^{−100} ≈ 3,7×10⁻⁴⁴, sudah jauh lebih kecil daripada (0,1)⁴⁰ = 10⁻⁴⁰. Namun pada x = 1, f(1) = e^{−1} ≈ 0,3679 &gt; 0. Latihan: Hitung lim_{x→0} f(x)/x⁴ untuk fungsi Cauchy f(x) = e^{−1/x²}. Kunci: Dengan t = 1/x², limit menjadi lim_{t→∞} t²/eᵗ = 0 (melalui aturan L'Hôpital dua kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau perilaku di sekitar x = 0; sifat di jauh dari nol tidak diperlukan untuk sangkalan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Kasus 2 yang diperkenalkan pada Bab 9 Subbab D. Sumber: Stewart Calculus §11.10 (latihan konseptual fungsi non-analitik).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(x) tidak kontinu di x = 0 hanya karena rumusnya mengandung pembagian 1/x².</p>

  </details>

  <details>
  <summary><h3>B. Deret Taylor yang dihasilkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa seluruh turunan f⁽ⁿ⁾(0) fungsi Cauchy bernilai nol sehingga deret Maclaurin-nya identik dengan deret nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur turunan untuk x ≠ 0: f⁽ⁿ⁾(x) = Pₙ(1/x) · e^{−1/x²}</li>
    <li>Pembuktian f'(0) = 0 lewat definisi limit hasil bagi beda</li>
    <li>Induksi konseptual bahwa f⁽ⁿ⁾(0) = 0 untuk semua n ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh koefisien Maclaurin dari fungsi tandingan Cauchy memenuhi cₙ = f⁽ⁿ⁾(0)/n! = 0, sehingga deret Maclaurin-nya adalah ∑_{n=0}^∞ 0 · xⁿ ≡ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 1: f'(0) = lim_{h→0} [e^{−1/h²} − 0]/h = 0 (karena (1/h)e^{−1/h²} → 0). Secara umum, f⁽ⁿ⁾(x) berbentuk polinomial dalam (1/x) dikali e^{−1/x²}, sehingga lim_{h→0} [f⁽ⁿ⁾(h) − 0]/h = 0 oleh dominasi eksponensial terhadap pangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x ≠ 0, f'(x) = (2/x³)e^{−1/x²}, sehingga f''(0) = lim_{h→0} [(2/h³)e^{−1/h²} − 0]/h = lim_{h→0} (2/h⁴)e^{−1/h²} = 0. Latihan: Tuliskan T₅(x) dan deret Maclaurin lengkap untuk fungsi Cauchy f(x). Kunci: T₅(x) = 0 dan deret Maclaurin = ∑_{n=0}^∞ 0·xⁿ = 0 (konvergen ke 0 untuk semua x ∈ ℝ).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian rumus eksplisit polinomial Pₙ(1/x) tidak dituntut untuk diturunkan secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat limit dominasi eksponensial dengan definisi turunan berulang Bab 2. Sumber: MIT OCW 18.01SC (catatan tambahan fungsi C^∞).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung f'(0) dengan mensubstitusikan x = 0 langsung ke rumus f'(x) = (2/x³)e^{−1/x²} dan menyimpulkan turunan di nol tidak ada.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa ketunggalan koefisien tidak dilanggar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa keberadaan dua fungsi berbeda (f(x) dan fungsi nol) dengan deret Maclaurin sama tidak melanggar Teorema Ketunggalan Deret Pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis Teorema Ketunggalan: fungsi HARUS sama dengan jumlah deret pangkatnya</li>
    <li>Fungsi Cauchy tidak memiliki representasi deret pangkat di sekitar 0</li>
    <li>Perbedaan antara keunikan deret (sebagai objek formal) dan keunikan fungsi asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Ketunggalan menyatakan bahwa jika suatu fungsi f sudah diketahui sama dengan ∑ cₙ xⁿ pada selang terbuka (−R, R), maka cₙ unik; teorema ini tidak menjamin bahwa dua fungsi berbeda tidak bisa menghasilkan deret Taylor yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) = 0 + Rₙ(x) dengan Rₙ(x) = f(x) = e^{−1/x²}. Jadi lim_{n→∞} Rₙ(x) = e^{−1/x²} ≠ 0 untuk setiap x ≠ 0, yang berarti fungsi Cauchy memang tidak melanggar syarat apa pun—ia hanya gagal memenuhi syarat Rₙ → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kedua fungsi g(x) = cos x dan h(x) = cos x + e^{−1/x²} (h(0) = 1) memiliki deret Maclaurin yang tepat sama, yakni 1 − x²/2! + x⁴/4! − …, tetapi hanya g(x) yang sama dengan jumlah deret itu di sekitar x = 0. Latihan: Jelaskan mengapa fungsi g(x) = eˣ dan h(x) = eˣ + 5e^{−1/x²} memiliki deret Maclaurin identik, dan sebutkan mana yang diwakili deret tersebut. Kunci: Semua turunan 5e^{−1/x²} di 0 adalah 0 sehingga deret Maclaurin keduanya sama-sama ∑ xⁿ/n!; hanya g(x) = eˣ yang diwakili oleh deret itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menekankan aspek logika implikasi teorema tanpa membahas ruang fungsi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan potensi salah paham antara Teorema Ketunggalan Buku 31 dengan fenomena non-analitik di Subbab B. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Teorema Ketunggalan berarti setiap deret Taylor hanya bisa berasal dari satu fungsi C^∞ tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Istilah analitik dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan fungsi tandingan Cauchy sebagai batas pembeda tegas antara C^∞(ℝ) dan C^ω(ℝ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Cauchy terdiferensialkan tak hingga kali di seluruh ℝ (termasuk x = 0)</li>
    <li>Gagalnya representasi lokal di sekitar x = 0 membuatnya bukan fungsi analitik di 0</li>
    <li>Mengapa fungsi analitik jauh lebih 'kaku' (rigid) daripada fungsi C^∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah fungsi berada di kelas C^∞ tetapi di luar kelas analitik C^ω apabila di suatu titik pusat, nilai fungsi di sekitar pusat tidak dapat direkonstruksi dari seluruh turunan titik pusatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat kekakuan analitik: jika f analitik pada selang terhubung dan f⁽ⁿ⁾(a) = 0 untuk semua n ≥ 0 di satu titik a, maka f(x) ≡ 0 di seluruh selang. Sifat ini tidak berlaku untuk fungsi C^∞ umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah kurva analitik bernilai 0 di selang (−0,1, 0,1), kurva itu wajib 0 di seluruh domainnya; sedangkan fungsi C^∞ seperti f(x) = e^{−1/x²} (x &gt; 0) dan 0 (x ≤ 0) bisa bernilai 0 penuh di sebelah kiri nol lalu melengkung naik mulus di sebelah kanan nol! Latihan: Benar atau salah: 'Jika f ∈ C^∞(ℝ) memenuhi f⁽ⁿ⁾(0) = 0 untuk semua n ≥ 0, maka f(x) = 0 untuk semua x ∈ ℝ.' Kunci: Salah (contoh tandingan: fungsi Cauchy f(x) = e^{−1/x²} untuk x ≠ 0, f(0) = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema kelanjutan analitik kompleks secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam definisi fungsi analitik dari Bab 9 Subbab B lewat sifat kekakuannya. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sifat fungsi analitik (seperti ditentukan penuh oleh turunannya di satu titik) berlaku untuk semua fungsi yang mulus tak hingga kali.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran untuk pemakaian aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menarik kesimpulan praktis bahwa informasi lokal di satu titik bisa saja 'buta' terhadap perubahan sangat datar di sekitarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa polinomial Taylor Tₙ(x) untuk e^{−1/x²} di a = 0 selalu nol untuk semua n</li>
    <li>Bahaya mempercayai deret Taylor tanpa verifikasi sisa pada fungsi sepotong-sepotong</li>
    <li>Bagaimana mengubah pusat ke a ≠ 0 memulihkan informasi aproksimasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelajaran praktis non-analitik adalah kesadaran bahwa bila perilaku fungsi di sekitar pusat lebih datar daripada setiap polinomial, ekspansi Taylor di titik tersebut tidak mampu mendeteksi pertumbuhan fungsi di luar pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x) = e^{−1/x²}, meskipun semua Tₙ(x) di a = 0 adalah 0, di pusat a = 1 fungsi ini analitik dan T₁(x) = e^{−1} + 2e^{−1}(x − 1) memberi hampiran yang baik di sekitar x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang yang hanya mengevaluasi e^{−1/x²} beserta turunannya di x = 0 akan mengira fungsi itu nol di mana-mana, padahal pada x = 1 nilainya 0,3679. Dengan memindah pusat ke a = 1, T₁(1,1) = e^{−1}(1 + 0,2) ≈ 0,4415 (nilai eksak e^{−1/1,21} ≈ 0,4376). Latihan: Mengapa fungsi Cauchy bersifat analitik di sekitar a = 1 meskipun tidak analitik di a = 0? Kunci: Di sekitar a = 1 (pada selang x &gt; 0), f(x) = e^{−1/x²} merupakan komposisi fungsi analitik −1/x² dan fungsi eksponensial eᵘ sehingga sisa Rₙ → 0 secara lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek pemilihan pusat dan kehati-hatian pemodelan fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran teoretis Bab 10 dengan strategi pemilihan pusat Bab 6 dan Bab 16. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Cauchy tidak analitik di titik mana pun di ℝ, padahal kegagalan analitik hanya terjadi di satu titik yaitu x = 0.</p>

  </details>

  <details>
  <summary><h3>F. Fungsi tandingan yang bernilai nol di sekitar satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal konstruksi fungsi 'bump' (benjolan) C^∞ sepihak yang bernilai nol identik pada seluruh setengah garis x ≤ 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi g(x) = e^{−1/x} untuk x &gt; 0 dan g(x) = 0 untuk x ≤ 0</li>
    <li>Kegunaan fungsi transisi halus (smooth cutoff) dalam analisis dan pemodelan</li>
    <li>Mengapa fungsi ini mustahil dibuat dari fungsi analitik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sepihak mulus g(x) = e^{−1/x} (x &gt; 0), 0 (x ≤ 0) adalah fungsi kelas C^∞(ℝ) yang bernilai nol pada seluruh selang (−∞, 0] tetapi positif pada (0, ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x → 0⁺, lim_{x→0⁺} (1/xᵏ) e^{−1/x} = 0 sehingga turunan kanan di 0 adalah 0 untuk semua orde, sama dengan turunan kiri di 0 yang bernilai 0. Maka g ∈ C^∞(ℝ), namun deret Maclaurin-nya 0 sedangkan g(x) &gt; 0 untuk x &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengalikan g(x) · g(1 − x), diperoleh fungsi benjolan mulus C^∞(ℝ) yang bernilai 0 di luar (0, 1) dan positif di dalam (0, 1), berguna untuk menyambung dua kurva secara mulus tanpa sudut. Latihan: Tunjukkan bahwa g'(0) = 0 untuk g(x) = e^{−1/x} (x &gt; 0), 0 (x ≤ 0). Kunci: Turunan kiri g'_(0) = 0; turunan kanan g'₊(0) = lim_{h→0⁺} e^{−1/h}/h = lim_{t→∞} t/eᵗ = 0. Karena kiri = kanan = 0, maka g'(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan fungsi bump pada ruang Sobolev atau persamaan diferensial parsial berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan varian sepihak dari fungsi Cauchy yang sering dipakai sebagai batu bangunan analisis lanjutan (Buku 39). Sumber: MIT OCW 18.01SC (topik lanjutan C^∞).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi yang bernilai nol pada (−∞, 0] wajib tidak terdiferensialkan atau memiliki patahan di x = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Menghitung Limit dan Pendekatan Nilai melalui Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menerapkan ekspansi Taylor/Maclaurin orde rendah untuk mengevaluasi limit bentuk tak tentu 0/0 dan menaksir perilaku asimtotik lokal fungsi di sekitar titik limit. Penggunaan aturan L'Hôpital secara penuh adalah materi kalkulus diferensial dasar, di sini hanya dijadikan pembanding.</p>

<p><strong>Catatan:</strong> Deret Taylor sering kali jauh lebih cepat dan lebih informatif daripada aturan L'Hôpital berulang untuk limit bentuk tak tentu karena langsung memperlihatkan suku dominan tak nol pertama.</p>

  <details>
  <summary><h3>A. Prinsip memilih orde pada limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sampai orde berapa setiap fungsi harus dikembangkan agar suku tak nol terendah pembilang dan penyebut tidak saling meniadakan seluruhnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep suku dominan o(xⁿ) saat x → 0</li>
    <li>Mengembangkan pembilang minimal sampai derajat penyebut (atau hingga suku tak nol pertama muncul)</li>
    <li>Menyederhanakan suku sisa orde tinggi menjadi o(xᵏ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Peano (little-o) o(xⁿ) menyatakan fungsi sisa yang memenuhi lim_{x→0} o(xⁿ)/xⁿ = 0, sehingga setiap deret Maclaurin dapat ditulis berhingga sebagai Tₙ(x) + o(xⁿ) saat menghitung limit x → 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: 1. Amati pangkat terkecil pada penyebut (misal xᵐ). 2. Kembangkan tiap fungsi di pembilang setidaknya hingga derajat m (atau lebih jika suku berderajat ≤ m saling meniadakan). 3. Bagi pembilang dan penyebut dengan pangkat terkecil lalu ambil x → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung lim_{x→0} (sin x − x) / x³. Penyebut berderajat 3; kembangkan sin x = x − x³/6 + o(x³), sehingga pembilang = −x³/6 + o(x³). Maka limitnya = lim_{x→0} (−1/6 + o(x³)/x³) = −1/6. Latihan: Hitung lim_{x→0} (1 − cos x) / x². Kunci: cos x = 1 − x²/2 + o(x²) ⇒ (x²/2 + o(x²))/x² → 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas limit x → a (terutama x → 0) yang dapat direduksi ke bentuk polinomial lokal; limit x → ∞ tidak memakai deret Maclaurin langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan deret baku Bab 3–4 untuk menggantikan diferensiasi berulang pada kalkulus limit. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan ekspansi terlalu awal (misalnya memakai sin x ≈ x pada (sin x − x)/x³ sehingga mendapat 0/x³ = 0, yang keliru).</p>

  </details>

  <details>
  <summary><h3>B. Limit dengan penyebut berpangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan limit pecahan dengan penyebut x⁴, x⁵, atau lebih tinggi secara efisien menggunakan perkalian dan komposisi deret berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuang suku berderajat &gt; m di tengah perhitungan perkalian</li>
    <li>Kasus penyebut berbentuk fungsi (misal (1 − cos x)² atau x sin³ x)</li>
    <li>Menentukan orde dominan penyebut terlebih dahulu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika penyebut berupa hasil kali atau pangkat fungsi yang menuju nol, derajat efektif penyebut ditentukan dari suku tak nol pertamanya sebelum mencocokkan orde pembilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika penyebut g(x) = c xᵐ + o(xᵐ) dengan c ≠ 0 dan pembilang f(x) = d xᵐ + o(xᵐ), maka lim_{x→0} f(x)/g(x) = d/c. Jika derajat terendah pembilang &gt; m, limitnya 0; jika &lt; m, limitnya ±∞ (atau tidak ada).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung lim_{x→0} (e^{x²} − 1 − x²) / (x² sin² x). Penyebut: x²(x − x³/6 + …)² = x⁴ + o(x⁴), derajat efektif 4. Pembilang: e^{x²} = 1 + x² + x⁴/2 + o(x⁴), sehingga e^{x²} − 1 − x² = x⁴/2 + o(x⁴). Jadi limitnya = (1/2)/1 = 1/2. Latihan: Hitung lim_{x→0} (ln(1 + x) − x + x²/2) / x³. Kunci: ln(1 + x) = x − x²/2 + x³/3 + o(x³) ⇒ limit = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit fungsi multivariabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perkalian dan pemotongan deret dari Bab 3 Subbab D ke masalah limit pecahan. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembangkan hanya sampai orde 2 pada contoh seperti (e^{x²} − 1 − x²)/x⁴ karena lupa bahwa substitusi x² menggandakan derajat suku.</p>

  </details>

  <details>
  <summary><h3>C. Limit dengan selisih dua ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pembatalan antarsuku (cancellation) pada selisih dua fungsi dan menambah orde hingga suku tak nol muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali pembatalan koefisien konstan, linear, dan kuadratik</li>
    <li>Contoh klasik seperti (tan x − sin x)/x³ atau (eˣ − 1 − x − x²/2)/x³</li>
    <li>Mencegah kesalahan akibat pemotongan tidak konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatalan pada selisih terjadi saat f(x) dan g(x) memiliki polinomial Taylor yang sama hingga orde k − 1, sehingga f(x) − g(x) baru mulai membedakan diri pada suku berderajat ≥ k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lim_{x→0} [f(x) − g(x)]/h(x): kembangkan f(x) dan g(x) dengan orde sama hingga koefisien xᵏ pada f dan g berbeda (atau mencapai derajat penyebut).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung lim_{x→0} (tan x − sin x) / x³. Kembangkan hingga x³: tan x = x + x³/3 + o(x³) dan sin x = x − x³/6 + o(x³). Selisihnya: (x + x³/3) − (x − x³/6) + o(x³) = (1/2)x³ + o(x³), sehingga limitnya = 1/2. Latihan: Hitung lim_{x→0} (cos x − e^{−x²/2}) / x⁴. Kunci: cos x = 1 − x²/2 + x⁴/24 + o(x⁴); e^{−x²/2} = 1 − x²/2 + x⁴/8 + o(x⁴). Selisih = (1/24 − 1/8)x⁴ = −x⁴/12 ⇒ limit = −1/12.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterbatasan pembatalan numerik akibat presisi floating-point pada komputer dibahas pada Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan deret Taylor dalam mengisolasi selisih halus dua fungsi. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembangkan fungsi pertama hingga derajat 3 tetapi fungsi kedua hanya hingga derajat 2, lalu menyimpulkan koefisien x³ langsung berasal dari fungsi pertama saja.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dengan aturan L'Hôpital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efisiensi metode deret Taylor vs aturan L'Hôpital pada limit berorde tinggi dan memilih metode tercepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L'Hôpital praktis untuk orde 1–2 (sekali atau dua kali turun)</li>
    <li>Deret Taylor jauh lebih ringkas untuk orde ≥ 3 atau bentuk hasil kali</li>
    <li>Keduanya harus memberi hasil identik bila syarat terpenuhi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan L'Hôpital menggunakan turunan berulang pembilang dan penyebut satu demi satu, sedangkan metode deret Taylor langsung mengganti komponen pembilang dan penyebut dengan ekspansi polinomial lokalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya kerja: pada lim_{x→0} [f(x)/x⁴], L'Hôpital memerlukan 4 kali penurunan berturut-turut, sedangkan metode Taylor cukup mencocokkan ekspansi baku hingga derajat 4 dalam satu langkah aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lim_{x→0} (sin(x²) − x²) / (x²(cos x − 1)), memakai L'Hôpital memerlukan aturan perkalian dan rantai berulang 6 kali, sedangkan deret Maclaurin langsung memberi [−x⁶/6 + o(x⁶)] / [x²(−x²/2 + o(x²))] = lim (−x⁶/6)/(−x⁴/2) = lim x²/3 = 0. Latihan: Hitung lim_{x→0} (eˣ − 1 − x − x²/2) / (x − sin x) dengan metode Taylor dan cek apakah lebih cepat dari L'Hôpital 3 kali. Kunci: Pembilang = x³/6 + o(x³); penyebut = x³/6 + o(x³); limit = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat formal aturan L'Hôpital tidak dibuktikan ulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi limit kalkulus diferensial dengan kekuatan komputasi deret Taylor. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai L'Hôpital berulang pada ekspresi hasil kali berderajat tinggi hingga terjebak kesalahan aljabar pada turunan ke-3 atau ke-4.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir nilai fungsi dari hasil limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan suku dominan pertama dari ekspansi Taylor untuk menaksir perilaku fungsi di dekat titik singular semu (removable singularity).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperluas fungsi 0/0 secara kontinu dengan nilai limitnya</li>
    <li>Menaksir nilai fungsi di sekitar x = 0 dengan dua suku pertama deret hasil bagi</li>
    <li>Mengidentifikasi perilaku asimtotik f(x) ~ c xᵏ saat x → 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f(x) = N(x)/D(x) berbentuk 0/0 di x = 0 dan memiliki ekspansi N(x)/D(x) = L + c₁ x + c₂ x² + …, maka fungsi tersebut terdefinisi secara analitik di x = 0 dengan nilai L dan garis singgung L + c₁ x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menaksir f(x) = [g(x) − T_{k−1}(x)] / xᵏ di dekat 0: kembangkan g(x) hingga derajat k + 2, kurangkan T_{k−1}(x), lalu bagi dengan xᵏ untuk memperoleh L + c₁ x + c₂ x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = (sin x − x)/x³ di x = 0,1: dari sin x = x − x³/6 + x⁵/120 − …, diperoleh f(x) = −1/6 + x²/120 − …, sehingga f(0,1) ≈ −0,166667 + 0,01/120 ≈ −0,166583. Latihan: Tentukan hampiran kuadratik untuk f(x) = (1 − cos x)/x² di dekat x = 0 dan taksir nilainya di x = 0,2. Kunci: f(x) ≈ 1/2 − x²/24; f(0,2) ≈ 0,5 − 0,04/24 ≈ 0,498333.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret Laurent untuk singularitas sejati (kutub) yang memerlukan pangkat negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan menyambungkan limit teoretis ke aproksimasi numerik praktis di sekitar titik 0/0. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi seperti (sin x)/x tidak bisa dihampiri dengan polinomial Maclaurin karena penyebutnya bernilai nol di x = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Deret Taylor Fungsi Komposisi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas cara membentuk deret Maclaurin/Taylor dari fungsi komposisi f(g(x)) lewat substitusi deret, pembagian/invers deret hingga orde tertentu, serta penentuan daerah berlakunya. Perhitungan manual turunan berulang f(g(x)) hanya dipakai sebagai pembanding atau saat g(0) ≠ 0.</p>

<p><strong>Catatan:</strong> Fungsi seperti e^{sin x}, ln(cos x), atau tan x akan sangat melelahkan jika diturunkan berkali-kali. Substitusi deret ke dalam deret memberikan jalan pintas aljabar yang elegan.</p>

  <details>
  <summary><h3>A. Substitusi ke deret baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret Maclaurin f(g(x)) dengan mensubstitusikan ekspansi g(x) ke dalam deret baku f(u) bila g(0) = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kunci g(0) = 0 agar pangkat [g(x)]ᵏ berderajat minimal k</li>
    <li>Mengelompokkan suku menurut pangkat x yang sama</li>
    <li>Membuang suku berderajat melebihi batas target</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi komposisi adalah proses mengganti variabel u pada deret Maclaurin f(u) = ∑ a_k uᵏ dengan deret u = g(x) yang memenuhi g(0) = 0, lalu menyusun ulang suku menurut pangkat x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan u = g(x) = b₁x + b₂x² + … (tanpa suku konstan, g(0) = 0). Untuk mencari deret f(g(x)) hingga derajat n: 1. Tulis f(u) hingga uⁿ. 2. Substitusikan polinomial g(x) hingga xⁿ. 3. Ekspansikan pangkat uᵏ dan simpan hanya suku berderajat ≤ n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan deret Maclaurin e^{sin x} hingga x⁴. Tulis u = sin x = x − x³/6 + o(x⁴) dan eᵘ = 1 + u + u²/2 + u³/6 + u⁴/24 + … Hitung tiap pangkat hingga x⁴: u = x − x³/6; u²/2 = (x² − x⁴/3)/2 = x²/2 − x⁴/6; u³/6 = x³/6; u⁴/24 = x⁴/24. Jumlahkan: 1 + x + x²/2 + (−1/6 + 1/6)x³ + (−1/6 + 1/24)x⁴ = 1 + x + x²/2 − x⁴/8 + … Latihan: Tentukan deret Maclaurin ln(cos x) hingga x⁴ (petunjuk: cos x = 1 + u dengan u = −x²/2 + x⁴/24). Kunci: −x²/2 − x⁴/12.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika g(0) = c ≠ 0, substitusi langsung ke deret Maclaurin f(u) tidak menghasilkan deret pangkat x; hal itu diselesaikan dengan menggeser f di sekitar c (Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas operasi substitusi linear Buku 31 menjadi substitusi deret tak hingga. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mensubstitusikan g(x) yang memiliki suku konstan tak nol (seperti cos x = 1 − x²/2 + …) ke dalam deret Maclaurin eᵘ secara langsung tanpa memisahkan faktor e¹.</p>

  </details>

  <details>
  <summary><h3>B. Daerah berlaku setelah komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat daerah berlaku |g(x)| &lt; R_f sekaligus x ∈ daerah konvergensi g(x) pada fungsi komposisi f(g(x)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat simultan: x harus masuk domain konvergensi g dan nilai g(x) harus masuk domain konvergensi f</li>
    <li>Contoh radius tak hingga pada e^{sin x} (R = ∞)</li>
    <li>Contoh radius terbatas pada ln(1 + sin x) atau 1/(1 − x²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah konvergensi deret komposisi f(g(x)) memuat titik-titik x di sekitar 0 yang memenuhi x berada di dalam daerah konvergensi g dan |g(x)| &lt; R_f (radius konvergensi deret luar f).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat cukup konvergensi: (1) |x| &lt; R_g, dan (2) |g(x)| &lt; R_f. Jika g(x) = c xᵐ, cukup selesaikan |c xᵐ| &lt; R_f; jika g(x) berupa deret penuh, cari selang di sekitar 0 yang menjamin |g(x)| &lt; R_f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = ln(1 − x²), deret luar ln(1 + u) berlaku untuk −1 &lt; u ≤ 1. Dengan u = −x², syarat menjadi −1 &lt; −x² ≤ 1 ⇔ x² &lt; 1 ⇔ |x| &lt; 1 (di x = ±1, u = −1 sehingga divergen). Untuk e^{sin x}, karena R_f = ∞ dan R_g = ∞, deretnya berlaku untuk semua x ∈ ℝ. Latihan: Tentukan radius konvergensi deret Maclaurin untuk 1 / (1 − 2x³). Kunci: |2x³| &lt; 1 ⇔ |x| &lt; 2^{−1/3} = 1/∛2.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis batas radius komposisi akibat singularitas kompleks di luar sumbu real (seperti pada ln(cos x) yang beradius π/2) hanya dicatat sebagai fakta tanpa teori fungsi kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan syarat radius Bab 4–5 dengan aturan komposisi Subbab A. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radius konvergensi f(g(x)) selalu sama dengan radius fungsi luar f atau selalu sama dengan radius fungsi dalam g.</p>

  </details>

  <details>
  <summary><h3>C. Komposisi menghasilkan deret berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola 'deret berlubang' (sparse series / koefisien nol berkala) akibat komposisi dengan pangkat xᵐ atau simetri genap/ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = c xᵐ menghasilkan deret yang hanya memuat kelipatan pangkat m</li>
    <li>Menemukan koefisien turunan tinggi f⁽ᵏ⁾(0) langsung dari deret berlubang tanpa menurunkan</li>
    <li>Aplikasi cepat untuk integral dan persamaan diferensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berlubang adalah deret pangkat yang sebagian besar koefisiennya bernilai nol secara teratur (misalnya hanya pangkat kelipatan 2, 3, atau 4 yang muncul), biasanya akibat substitusi x → c xᵐ atau sifat simetri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(x) = ∑_{k=0}^∞ a_k x^{mk}, maka untuk setiap indeks n: f⁽ⁿ⁾(0) = 0 jika m tidak membagi n, dan f⁽ᵐᵏ⁾(0) = (mk)! · a_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^{−x²} = ∑_{k=0}^∞ (−1)ᵏ x^{2k}/k!, koefisien x⁶ adalah (−1)³/3! = −1/6, sehingga f⁽⁶⁾(0) = 6! · (−1/6) = −120, dan f⁽⁵⁾(0) = 0; ini jauh lebih cepat daripada menurunkan e^{−x²} enam kali! Latihan: Tentukan f⁽¹⁰⁾(0) dan f⁽⁹⁾(0) untuk f(x) = cos(x³). Kunci: cos(x³) = ∑_{k=0}^∞ (−1)ᵏ x^{6k}/(2k)! hanya memuat pangkat kelipatan 6, sehingga f⁽¹⁰⁾(0) = 0 dan f⁽⁹⁾(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret lakunar dalam teori fungsi kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat koefisien Bab 2 dengan efisiensi substitusi Bab 12 untuk soal evaluasi turunan tingkat tinggi. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f⁽⁶⁾(0) tepat sama dengan koefisien x⁶ (−1/6), lupa mengalikan dengan 6!.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dan turunan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan metode substitusi deret dengan aturan rantai/hasil kali dalam mencari turunan orde tinggi fungsi komposisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan ke-1 sampai ke-3 secara langsung vs substitusi deret</li>
    <li>Verifikasi silang koefisien deret komposisi</li>
    <li>Mengapa metode substitusi unggul untuk orde ≥ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi turunan berulang memastikan bahwa koefisien xᵏ dari metode substitusi deret identik dengan f⁽ᵏ⁾(0)/k! yang dihitung menggunakan aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk h(x) = f(g(x)) dengan g(0) = 0: h'(0) = f'(0)g'(0), h''(0) = f''(0)[g'(0)]² + f'(0)g''(0). Bagi dengan 1!, 2! untuk memeriksa koefisien substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h(x) = e^{sin x}, aturan rantai memberi h'(x) = cos x · e^{sin x} ⇒ h'(0) = 1; h''(x) = (−sin x + cos² x)e^{sin x} ⇒ h''(0) = 1 ⇒ c₂ = 1/2!; h'''(0) = 0 ⇒ c₃ = 0, tepat cocok dengan hasil substitusi 1 + x + x²/2 − x⁴/8 pada Subbab A! Latihan: Verifikasi koefisien x² dari ln(cos x) (yakni −1/2) dengan menghitung turunan kedua langsung di x = 0. Kunci: (ln cos x)' = −tan x (0 di x=0); (ln cos x)'' = −sec² x (−1 di x=0), sehingga c₂ = −1/2! = −1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum Faà di Bruno untuk turunan ke-n komposisi tidak dibahas karena tidak diperlukan pada tingkat kalkulus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan metode aljabar Subbab A melalui pemeriksaan kalkulus diferensial klasik. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menerapkan aturan rantai pada turunan kedua komposisi dengan menulis [f(g(x))]'' = f''(g(x))[g'(x)]² saja tanpa suku + f'(g(x))g''(x).</p>

  </details>

  <details>
  <summary><h3>E. Menyusun deret komposisi yang lebih rumit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus komposisi ketika g(0) ≠ 0 serta pembagian deret hingga derajat tertentu (seperti tan x atau sec x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani g(0) = c ≠ 0 dengan memfaktorkan atau menggeser pusat fungsi luar ke c</li>
    <li>Metode koefisien tak tentu untuk hasil bagi P(x)/Q(x)</li>
    <li>Contoh menyusun deret tan x = sin x / cos x hingga x⁵</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk komposisi f(g(x)) dengan g(0) = c ≠ 0, tulislah g(x) = c + w(x) di mana w(0) = 0, lalu ekspansikan f(c + w) di sekitar c. Untuk pembagian f(x)/h(x) dengan h(0) ≠ 0, nyatakan f(x) = h(x) · Q(x) lalu samakan koefisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika g(0) = c ≠ 0: hitung ekspansi f(c + w) terhadap w (memakai Bab 6), lalu substitusi w = g(x) − c. 2. Untuk f/h = ∑ q_k xᵏ: kalikan (∑ b_k xᵏ)(∑ q_k xᵏ) = ∑ a_k xᵏ dan selesaikan q₀, q₁, q₂, … secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^{cos x} di sekitar x = 0 (di sini g(0) = cos 0 = 1 ≠ 0), tulis cos x = 1 + w dengan w = −x²/2 + x⁴/24 − … Maka e^{cos x} = e¹ · eʷ = e(1 + w + w²/2 + …) = e[1 − x²/2 + (1/24 + 1/8)x⁴ + …] = e(1 − x²/2 + x⁴/6 + …). Latihan: Gunakan metode koefisien tak tentu atau deret geometri untuk mencari deret Maclaurin sec x = 1/cos x hingga x⁴. Kunci: 1/(1 − (x²/2 − x⁴/24)) = 1 + (x²/2 − x⁴/24) + (x²/2)² + o(x⁴) = 1 + x²/2 + (5/24)x⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian panjang polinomial untuk derajat sangat tinggi atau inversi deret Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan menggabungkan teknik pergeseran Bab 6 dan aljabar deret pangkat Buku 31. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengeluarkan faktor e^{g(0)} saat menghitung e^{cos x} atau menulis e^{cos x} ≈ 1 + cos x + (cos x)²/2 di sekitar x = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Pengembangan Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini berisi himpunan latihan berjenjang untuk membangun deret Taylor/Maclaurin beserta pusat dan daerah konvergensinya. Latihan batas galat dan estimasi sisa dikelompokkan khusus di Bab 14.</p>

<p><strong>Catatan:</strong> Keterampilan menyusun deret membutuhkan latihan variasi fungsi agar pembaca terbiasa memilih strategi tercepat: turunan langsung, substitusi deret baku, atau pergeseran pusat.</p>

  <details>
  <summary><h3>A. Latihan fungsi elementer di pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melatih penyusunan deret Maclaurin untuk fungsi eksponensial, trigonometri, dan logaritma dengan substitusi dan perkalian dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan deret baku yang tepat</li>
    <li>Pengaturan faktor pengali dan pergeseran indeks sigma</li>
    <li>Penentuan interval konvergensi setelah substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengembangan fungsi elementer di a = 0 adalah penulisan deret ∑ cₙ xⁿ disertai interval konvergensi penuh melalui manipulasi deret baku Bab 3–4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standar: 1. Identifikasi deret induk (eᵘ, sin u, cos u, ln(1+u), 1/(1−u)). 2. Substitusi u = g(x) dan kalikan faktor luar xᵐ. 3. Tentukan interval konvergensi dari syarat pada u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan deret Maclaurin x² cos(2x) beserta radius konvergensinya: cos(2x) = ∑_{k=0}^∞ (−1)ᵏ (2x)^{2k}/(2k)!, sehingga x² cos(2x) = ∑_{k=0}^∞ (−1)ᵏ 2^{2k} x^{2k+2}/(2k)! = x² − 2x⁴ + (2/3)x⁶ − … (R = ∞). Latihan: Tentukan deret Maclaurin dalam notasi sigma dan radius konvergensi untuk f(x) = x e^{−3x}. Kunci: ∑_{n=0}^∞ [(−3)ⁿ / n!] x^{n+1}; R = ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi elementer di pusat a = 0; pusat bukan nol ada di Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan keterampilan Bab 3–4 sebelum latihan pusat bergeser pada Subbab B. Sumber: OpenStax Calculus Volume 2 §6.3–6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan pangkat x setelah mengalikan dengan xᵐ (misal x · xⁿ ditulis xⁿ alih-alih x^{n+1}).</p>

  </details>

  <details>
  <summary><h3>B. Latihan pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun deret Taylor di pusat a ≠ 0 untuk fungsi trigonometri, eksponensial, logaritma, dan rasional beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih antara rumus turunan langsung f⁽ⁿ⁾(a)/n! atau pergeseran u = x − a</li>
    <li>Menuliskan pangkat dalam (x − a)ⁿ secara konsisten</li>
    <li>Menentukan interval konvergensi |x − a| &lt; R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pusat bukan nol menguji ketepatan koordinat lokal (x − a) serta kesesuaian pergeseran interval konvergensi di sekitar titik a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan u = x − a untuk mengubah fungsi ke bentuk f(a + u), kembangkan dalam u, lalu kembalikan u = x − a dan uji f(a) pada suku konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan deret Taylor f(x) = ln x di pusat a = 1: dengan u = x − 1, ln(1 + u) = ∑_{n=1}^∞ (−1)^{n−1} uⁿ/n, sehingga ln x = ∑_{n=1}^∞ (−1)^{n−1} (x − 1)ⁿ/n untuk 0 &lt; x ≤ 2. Latihan: Tentukan deret Taylor f(x) = cos x di pusat a = π/3 hingga derajat 3. Kunci: 1/2 − (√3/2)(x − π/3) − (1/4)(x − π/3)² + (√3/12)(x − π/3)³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pusat kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih seluruh teknik dari Bab 6 dalam bentuk soal mandiri. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai sin(π/3) dan cos(π/3) yang tertukar atau lupa tanda minus pada turunan cos x.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret binomial dan pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan berbagai bentuk (A + Bx)^α untuk α pecahan dan negatif beserta syarat radiusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memfaktorkan A^α di depan kurung (1 + Bx/A)^α</li>
    <li>Menghitung 3–4 suku awal secara teliti</li>
    <li>Menentukan radius R = |A/B|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan deret binomial menekankan penyederhanaan bentuk akar dan pecahan tak bulat ke dalam bentuk standar (1 + u)^α sebelum menghitung koefisien (α pilih k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(A + Bx)^α = A^α ∑_{k=0}^∞ (α pilih k) (Bx/A)ᵏ untuk |x| &lt; |A/B| (dengan A &gt; 0 untuk pangkat pecahan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kembangkan 1/√(1 − 4x²) hingga derajat 4: tulis (1 − 4x²)^{−1/2}, dengan α = −1/2 dan u = −4x², diperoleh 1 + (−1/2)(−4x²) + (3/8)(−4x²)² + … = 1 + 2x² + 6x⁴ + … (berlaku untuk |x| &lt; 1/2). Latihan: Tentukan tiga suku pertama deret Maclaurin untuk f(x) = (8 + x)^{1/3} beserta radius konvergensinya. Kunci: 2 + x/12 − x²/288; R = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvergensi titik ujung |x| = R tidak diwajibkan pada latihan dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan rumus dan pemfaktoran Bab 5. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan 8^{1/3} = 2 keluar dari tanda kurung atau salah memangkatkan u = x/8 pada suku kuadratik.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memeriksa hasil dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kebenaran koefisien deret yang diperoleh lewat substitusi dengan menghitung turunan awal di titik pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tiga suku pertama melalui f(a), f'(a), dan f''(a)/2</li>
    <li>Mendeteksi kesalahan tanda atau faktorial secara cepat</li>
    <li>Membiasakan uji silang sebelum melanjutkan ke perhitungan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi turunan adalah pemeriksaan ulang independen untuk memastikan c₀ = f(a), c₁ = f'(a), dan c₂ = f''(a)/2 cocok dengan hasil metode aljabar/substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan deret ∑ c_k (x − a)ᵏ hasil substitusi: hitung f(a), f'(a), dan f''(a) secara langsung dan pastikan c₀ = f(a), c₁ = f'(a), c₂ = f''(a)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan diperoleh 1/(2 − x) ≈ 1/2 + x/4 + x²/8. Cek dengan turunan di 0: f(0) = 1/2 (= c₀); f'(x) = (2−x)^{−2} ⇒ f'(0) = 1/4 (= c₁); f''(x) = 2(2−x)^{−3} ⇒ f''(0)/2! = (2/8)/2 = 1/8 (= c₂). Semua cocok. Latihan: Periksa apakah ekspansi Maclaurin f(x) = eˣ sin x yang ditulis sebagai x + x² + x³/2 sudah benar hingga derajat 3. Kunci: Salah pada x³; f'(0) = 1, f''(0) = 2 (c₂ = 1), f'''(0) = 2 (c₃ = 2/6 = 1/3, bukan 1/2). Bentuk benar: x + x² + x³/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dibatasi hingga orde 2 atau 3 agar tetap cepat dan efektif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali keterkaitan Bab 2 dan Bab 12 Subbab D sebagai kebiasaan verifikasi. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa kebenaran deret dengan mensubstitusikan balik nilai ke deret yang sama secara melingkar, bukan lewat turunan independen.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan jawaban akhir pengembangan deret yang memenuhi standar lengkap: ekspansi/rumus umum, pusat, dan interval berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format tiga komponen wajib pada setiap jawaban akhir</li>
    <li>Kesesuaian notasi batas terbuka vs tertutup</li>
    <li>Kejelasan transisi dari suku-suku awal ke bentuk sigma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban pengembangan deret dinyatakan lengkap hanya apabila memuat: (1) ekspansi (minimal 3–4 suku tak nol dan rumus sigma bila ada), (2) titik pusat ekspansi, dan (3) daerah/interval berlakunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat jawaban: f(x) = [suku awal] + … = ∑ [rumus umum](x − a)ⁿ (pusat a), berlaku untuk [interval konvergensi].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x / (1 + 4x²) di pusat 0: x / (1 + 4x²) = x − 4x³ + 16x⁵ − … = ∑_{n=0}^∞ (−1)ⁿ 4ⁿ x^{2n+1} (pusat a = 0), berlaku untuk |4x²| &lt; 1 ⇔ −1/2 &lt; x &lt; 1/2. Latihan: Tuliskan jawaban lengkap (4 suku awal, bentuk sigma, pusat, dan interval konvergensi) untuk f(x) = ln(2 + x) di pusat a = 0. Kunci: ln 2 + x/2 − x²/8 + x³/24 − … = ln 2 + ∑_{n=1}^∞ [(−1)^{n−1} / (n·2ⁿ)] xⁿ (pusat 0), berlaku untuk −2 &lt; x ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian kelengkapan difokuskan pada pengembangan deret; soal penaksiran numerik dan galat dirangkum di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan membakukan format jawaban sebelum memasuki latihan galat Bab 14. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan empat suku pertama tanpa tanda '…' atau tanpa menyebut interval konvergensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Perhitungan dan Pembatasan Galat</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menghimpun latihan kuantitatif untuk menghitung nilai hampiran, batas galat Lagrange maupun deret berganti tanda, serta penentuan orde n. Konsep dasar masing-masing metode telah dibahas di Bab 7 dan Bab 8.</p>

<p><strong>Catatan:</strong> Ketelitian dalam menghitung faktorial, menentukan supremum turunan M pada selang, dan memilih metode taksiran galat yang tepat dilatih secara intensif di bab ini.</p>

  <details>
  <summary><h3>A. Latihan menghitung nilai dan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai Tₙ(x) sekaligus batas atas galat Lagrange |Rₙ(x)| pada titik sasaran yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan akurat polinomial Tₙ(x)</li>
    <li>Penentuan M yang sah pada selang [a, x] atau [x, a]</li>
    <li>Penghitungan [M/(n+1)!] |x − a|^{n+1} dengan pembulatan ke atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini melatih eksekusi lengkap pasangan angka: nilai hampiran Tₙ(x₀) dan batas atas mutlak galatnya E sehingga f(x₀) ∈ [Tₙ(x₀) − E, Tₙ(x₀) + E].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi Tₙ(x₀). 2. Cari f⁽ⁿ⁺¹⁾(t) dan batas M ≥ |f⁽ⁿ⁺¹⁾(t)| di antara a dan x₀. 3. Hitung E = M|x₀ − a|^{n+1}/(n+1)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri √(1,02) dengan T₂(x) untuk f(x) = (1 + x)^{1/2} di a = 0 pada x₀ = 0,02, lalu batasi galatnya. T₂(0,02) = 1 + 0,01 − (0,0004)/8 = 1,00995. Turunan f'''(t) = (3/8)(1 + t)^{−5/2}, pada [0, 0,02] maksimumnya di t = 0 yaitu M = 3/8. Maka |R₂(0,02)| ≤ (3/8)(0,02)³/6 = (0,000008)/16 = 5×10⁻⁷. Latihan: Gunakan T₂(x) untuk f(x) = ln(1 + x) di a = 0 untuk menghampiri ln(1,1) dan tentukan batas galat Lagrange-nya. Kunci: T₂(0,1) = 0,1 − 0,005 = 0,095; f'''(t) = 2/(1 + t)³ ≤ 2 di [0, 0,1], sehingga |R₂(0,1)| ≤ 2(0,1)³/6 ≈ 3,34×10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada evaluasi satu titik; pencarian orde dari toleransi ada di Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih langsung prosedur Bab 7 Subbab C–D pada berbagai fungsi dasar. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai |f'''(0,1)| alih-alih |f'''(0)| untuk fungsi monoton turun 2/(1 + t)³ pada [0, 0,1], sehingga menghasilkan batas galat yang tidak sah (terlalu kecil).</p>

  </details>

  <details>
  <summary><h3>B. Latihan menentukan orde dari toleransi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan derajat polinomial minimum n agar hampiran memenuhi batas toleransi ε yang diminta pada suatu selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun ketaksamaan untuk selang [a − d, a + d]</li>
    <li>Mengambil jarak terjauh d dalam selang sebagai |x − a|</li>
    <li>Menguji nilai n berurutan hingga syarat terpenuhi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan orde pada suatu selang I mencari n terkecil agar sup_{x ∈ I} |Rₙ(x)| ≤ ε, sehingga satu polinomial Tₙ(x) menjamin ketelitian di seluruh selang I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk I = [a − d, a + d], ganti |x − a| dengan batas maksimum d dan cari M = sup_{t ∈ I} |f⁽ⁿ⁺¹⁾(t)|, lalu selesaikan M d^{n+1}/(n+1)! ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan n terkecil agar polinomial Maclaurin cos x akurat dengan galat &lt; 10⁻⁴ pada selang [−0,4, 0,4]. Dengan M = 1 dan d = 0,4: untuk n = 3 (T₃ = T₂), R₃ ≤ (0,4)⁴/24 ≈ 1,067×10⁻³ (gagal); untuk n = 4 (T₄ = T₅), pakai R₅ ≤ (0,4)⁶/720 ≈ 5,69×10⁻⁶ &lt; 10⁻⁴. Jadi n = 4 (T₄(x) = 1 − x²/2 + x⁴/24) sudah memenuhi! Latihan: Tentukan n terkecil agar Tₙ(x) untuk eˣ di a = 0 memiliki galat &lt; 0,0005 pada selang [0, 0,5] (gunakan e^{0,5} &lt; 2). Kunci: 2(0,5)^{n+1}/(n+1)! &lt; 0,0005 ⇔ (n+1)! · 2ⁿ &gt; 2000; uji n = 4: 120·16 = 1920 (&lt; 2000); uji n = 5: 720·32 = 23.040 &gt; 2000. Jadi n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polinomial aproksimasi terbaik seragam (Chebyshev) yang merupakan cakupan analisis numerik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode Bab 8 Subbab A–B pada masalah selang penuh. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk cos x dan sin x di a = 0, T₂ = T₃ dan T₄ = T₅ sehingga R₄ juga dapat dibatasi menggunakan turunan ke-6 pada R₅.</p>

  </details>

  <details>
  <summary><h3>C. Latihan batas galat pada pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat Taylor ketika pusat ekspansi a ≠ 0 dan jarak diukur sebagai |x − a|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung jarak h = |x − a| dengan benar (termasuk dalam radian)</li>
    <li>Mencari batas atas M pada selang [a, x] atau [x, a]</li>
    <li>Menghindari kesalahan mengganti h dengan x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspansi berpusat di a ≠ 0, faktor jarak dalam sisa Lagrange adalah |x − a|^{n+1}, bukan |x|^{n+1}, dan selang pencarian M adalah antara a dan x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|Rₙ(x)| ≤ [sup_{t antara a dan x} |f⁽ⁿ⁺¹⁾(t)| / (n + 1)!] · |x − a|^{n+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri cos(62°) menggunakan T₂(x) di pusat a = π/3 (60°) dan tentukan batas galatnya. Di sini x − a = 2° = π/90 ≈ 0,03491 rad. T₂(x) = 1/2 − (√3/2)(π/90) − (1/4)(π/90)² ≈ 0,469467. Dengan M = 1 (untuk f'''(t) = sin t), |R₂| ≤ (0,035)³/6 ≈ 7,15×10⁻⁶. Latihan: Hampiri √9,2 menggunakan T₁(x) untuk √x di pusat a = 9, lalu tentukan batas galat Lagrange-nya. Kunci: T₁(9,2) = 3 + (1/6)(0,2) = 3,03333; f''(t) = −1/(4 t^{3/2}), pada [9, 9,2] maksimum mutlaknya di t = 9 yaitu M = 1/(4·27) = 1/108, sehingga |R₁(9,2)| ≤ (1/108)(0,2)²/2 ≈ 1,852×10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meninjau konversi sudut di luar satuan radian.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 (pusat sembarang) dan Bab 7 (sisa Lagrange) dalam satu soal utuh. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai x = 9,2 ke dalam pangkat x^{n+1} alih-alih selisih (x − a)^{n+1} = (0,2)^{n+1}.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memilih antara dua aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua metode atau dua pusat aproksimasi secara objektif menggunakan batas galat masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan pusat a₁ vs pusat a₂ untuk sasaran sama</li>
    <li>Membandingkan batas galat Lagrange vs batas deret berganti tanda</li>
    <li>Menentukan pilihan yang lebih kecil galatnya atau lebih sedikit sukunya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan aproksimasi terbaik dilakukan dengan membandingkan batas galat E₁ dan E₂ pada orde yang sama, atau membandingkan jumlah suku n₁ dan n₂ untuk toleransi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan E₁(n) vs E₂(n) secara langsung; pilih metode dengan E lebih kecil untuk n sama, atau n lebih kecil untuk E sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri ln(1,5) dengan galat &lt; 0,01: Metode A memakai ln(1 + x) di x = 0,5 (deret berganti tanda, butuh suku (0,5)⁵/5 = 0,00625 &lt; 0,01, yakni 4 suku). Metode B memakai identitas ln[(1 + u)/(1 − u)] = 2(u + u³/3 + …) dengan u = 1/5 = 0,2 (karena (1+0,2)/(1−0,2) = 1,5), hanya dengan 2 suku 2(0,2 + 0,008/3) = 0,405333 galatnya sudah &lt; 2·(0,2)⁵/(5·(1−0,04)) ≈ 1,3×10⁻⁴! Latihan: Mana yang memberi batas galat Lagrange lebih kecil untuk T₁ menghampiri √10: pusat a = 9 atau pusat a = 16? Kunci: Pusat a = 9 jauh lebih kecil karena |10 − 9|² = 1 sedangkan |10 − 16|² = 36 (dan M di a = 9 masih wajar, 1/108 vs 1/256; total galat a = 9 sekitar 1/(216) ≈ 0,0046 sedangkan a = 16 sekitar 36/512 ≈ 0,07).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan biaya komputasi CPU di luar kalkulus berada di ranah Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kemampuan pengambilan keputusan strategis yang dirumuskan di Bab 16 dan Bab 20. Sumber: OpenStax Calculus Volume 2 §6.3–6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat hanya karena nilai M lebih kecil (seperti a = 16 pada √10) tanpa memperhitungkan bahwa |x − a|^{n+1} membesar secara kuadratik/pangkat tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis laporan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan pembatasan galat yang runtut, lengkap dengan semua bukti langkah penentuan M dan pembulatan yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan rumus Rₙ(x) dan turunan ke-(n+1)</li>
    <li>Menjelaskan justifikasi matematis batas atas M pada selang</li>
    <li>Menyatakan selang kepercayaan akhir bagi nilai eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan galat lengkap adalah paparan terstruktur yang memungkinkan pemeriksa lain memverifikasi setiap ketaksamaan dari turunan ke-(n+1) hingga selang nilai akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 5 langkah: 1. Pusat &amp; Orde; 2. Nilai Tₙ(x); 3. Rumus f⁽ⁿ⁺¹⁾(t) dan justifikasi M; 4. Hitung batas E; 5. Kesimpulan selang [Tₙ − E, Tₙ + E].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan untuk e^{−0,2} orde 2 di a = 0: (1) Pusat 0, n = 2; (2) T₂(−0,2) = 1 − 0,2 + 0,02 = 0,82; (3) f'''(t) = eᵗ, pada [−0,2, 0] maksimumnya e⁰ = 1 sehingga M = 1; (4) |R₂(−0,2)| ≤ 1·(0,2)³/6 ≈ 0,001334; (5) Kesimpulan: e^{−0,2} ∈ [0,818666, 0,821334] (dan karena deret berganti tanda di x = −0,2, T₂ &gt; e^{−0,2} sehingga sebenarnya e^{−0,2} ∈ [0,818666, 0,82]). Latihan: Susun laporan galat 5 langkah untuk hampiran sin(0,3) dengan T₃(0,3) di a = 0. Kunci: (1) Pusat 0, n = 3 (efektif n = 4 karena koefisien x⁴ = 0); (2) T₃(0,3) = 0,3 − 0,027/6 = 0,2955; (3) f⁽⁵⁾(t) = cos t, |cos t| ≤ 1 ⇒ M = 1; (4) |R₄(0,3)| ≤ 1·(0,3)⁵/120 = 2,025×10⁻⁵; (5) sin(0,3) ∈ [0,295479, 0,295521].</p>
  <h4>Batas Cakupan</h4>
  <p>Laporan ini berfokus pada analisis galat teoretis satu kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menjadi kerangka baku untuk studi kasus Bab 20. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'M = 1' tanpa menjelaskan fungsi turunannya dan pada selang mana batas itu berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Deret Taylor dan Penulisan Galat</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membedah secara sistematis enam kategori kesalahan konseptual dan komputasional yang paling sering muncul dalam penggunaan deret Taylor dan penaksiran galat. Pencegahan salah tulis rumus dasar sudah dibahas di Bab 2 Subbab E.</p>

<p><strong>Catatan:</strong> Mempelajari di mana letak jebakan umum—mulai dari kelalaian faktorial hingga penafsiran batas galat yang keliru—mencegah kesalahan fatal saat menurunkan maupun menerapkan deret Taylor.</p>

  <details>
  <summary><h3>A. Faktorial yang terlewat dan salah pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kelalaian faktorial n! serta kesalahan pangkat (x − a)ⁿ saat menurunkan deret secara manual maupun substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan deret dengan penyebut n! (eˣ, sin x, cos x) vs penyebut n (ln(1+x), arctan x)</li>
    <li>Kesalahan mengaplikasikan rumus koefisien tanpa membagi k!</li>
    <li>Kesalahan eksponen pada substitusi bentuk (c x)ᵏ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan struktural koefisien terjadi ketika faktor 1/k! pada rumus Taylor terabaikan, tertukar dengan 1/k, atau konstanta pengali c pada variabel pengganti tidak ikut dipangkatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan uji cepat: untuk sembarang koefisien c_k hasil hitungan, pastikan c_k · k! tepat sama dengan f⁽ᵏ⁾(a), dan dalam substitusi x → cx, setiap suku xᵏ harus berubah menjadi cᵏ xᵏ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Salah: cos(2x) ≈ 1 − 2x²/2! + 2x⁴/4!. Benar: 1 − (2x)²/2! + (2x)⁴/4! = 1 − 2x² + (2/3)x⁴. Salah lain: ln(1 + x) ≈ x − x²/2! + x³/3!. Benar: x − x²/2 + x³/3 (tanpa faktorial). Latihan: Temukan dan perbaiki dua kesalahan pada penulisan 'sin(3x) = 3x − 3x³/6 + 3x⁵/120 − …'. Kunci: Faktor 3 harus ikut dipangkatkan menjadi (3x)³/6 = 27x³/6 = 9x³/2 dan (3x)⁵/120 = 243x⁵/120 = 81x⁵/40.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kesalahan aljabar suku dan faktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kontrol mutu Bab 2 Subbab E pada konteks substitusi dan deret baku Bab 3–4. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal koefisien secara mekanis tanpa memeriksa satu-dua suku awal lewat turunan langsung.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat yang tidak sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi batas atas M yang tidak sah akibat evaluasi di titik pusat saja atau di ujung selang yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti f⁽ⁿ⁺¹⁾(c) dengan f⁽ⁿ⁺¹⁾(a) di pusat</li>
    <li>Mengambil nilai minimum fungsi monoton alih-alih maksimumnya</li>
    <li>Melupakan nilai mutlak pada turunan bertanda negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat dinyatakan tidak sah apabila nilai M yang dipilih ternyata lebih kecil daripada sup_{t antara a dan x} |f⁽ⁿ⁺¹⁾(t)|, sehingga jaminan |Rₙ(x)| ≤ E berisiko dilanggar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesahihan M: pastikan untuk SEMUA t ∈ [min(a, x), max(a, x)], ketaksamaan |f⁽ⁿ⁺¹⁾(t)| ≤ M benar-benar terpenuhi tanpa pengecualian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri eˣ di x = 1 dengan T₂(1), seseorang menulis |R₂(1)| ≤ f'''(0)·1³/6 = 1/6. Ini tidak sah karena f'''(t) = eᵗ mencapai maksimum di t = 1 (e¹ ≈ 2,718 &gt; 1), bukan di t = 0; galat sejati e − 2,5 ≈ 0,2183 memang lebih besar dari 1/6 ≈ 0,1667! Latihan: Mengapa batas M = 1/(1 + 0,5)⁴ = 16/81 tidak sah untuk |f⁽⁴⁾(t)| dari ln(1 + x) pada [0, 0,5]? Kunci: Karena |f⁽⁴⁾(t)| = 6/(1 + t)⁴ monoton turun, nilai di t = 0 adalah 6 &gt; 16/81; batas yang sah adalah M = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik interval aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang kehati-hatian prosedur Bab 7 Subbab C. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nilai turunan di titik pusat a selalu mewakili besar turunan di seluruh selang aproksimasi.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kesetaraan tanpa memeriksa sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa konvergensi deret Taylor saja tidak cukup untuk menyimpulkan deret itu sama dengan f(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi deret ∑ cₙ(x−a)ⁿ hanya menjamin deret punya jumlah g(x)</li>
    <li>Perlunya lim_{n→∞} Rₙ(x) = 0 agar g(x) = f(x)</li>
    <li>Mengingat kembali pelajaran fungsi Cauchy Bab 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan logika konvergensi-ke-kesetaraan adalah lompatan kesimpulan bahwa deret Taylor yang konvergen pada suatu selang otomatis bernilai sama dengan fungsi pembentuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Implikasi yang sah: [Deret konvergen ke f(x)] ⇔ [lim_{n→∞} Rₙ(x) = 0]. Sementara [Deret konvergen] saja hanya berarti barisan jumlah parsial Tₙ(x) punya limit g(x), yang belum tentu sama dengan f(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f(x) = x + e^{−1/x²} (f(0) = 0), deret Maclaurin-nya adalah x + 0x² + … yang konvergen di seluruh ℝ (R = ∞), tetapi jumlahnya adalah x, bukan f(x) untuk x ≠ 0. Latihan: Jika uji rasio pada deret Taylor suatu fungsi h(x) menghasilkan R = ∞, apakah pasti h(x) sama dengan deret Taylor-nya? Jelaskan singkat. Kunci: Tidak pasti; harus dibuktikan lim_{n→∞} Rₙ(x) = 0 (atau diketahui h analitik / terbentuk dari operasi fungsi analitik).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kesadaran konseptual dan syarat kecukupan analisis real dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali inti Bab 9 dan Bab 10 sebagai pengingat permanen. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji rasio pada koefisien deret Taylor lalu menulis 'karena R = ∞, maka f(x) = deretnya untuk semua x'.</p>

  </details>

  <details>
  <summary><h3>D. Salah menafsirkan suku pertama sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan suku pertama yang dibuang boleh dipakai sebagai batas galat mutlak dan kapan tidak boleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat deret berganti tanda monoton (uji Leibniz) vs deret bertanda sama</li>
    <li>Contoh bahaya pada deret eˣ untuk x &gt; 0 atau deret 1/(1 − x) untuk x &gt; 0</li>
    <li>Mengapa pada deret bertanda sama sisa selalu lebih besar daripada suku pertama yang dibuang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan suku buangan terjadi ketika aturan |Rₙ(x)| ≤ |suku ke-(n+1)| diterapkan pada deret yang semua sukunya bertanda sama atau pada deret berganti tanda sebelum sukunya mulai turun monoton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada deret positif ∑ a_k dengan a_k &gt; 0, Rₙ = a_{n+1} + a_{n+2} + … &gt; a_{n+1}, sehingga suku pertama yang dibuang justru merupakan BATAS BAWAH galat, bukan batas atas!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 1/(1 − 0,5) = 2 dengan T₁(0,5) = 1 + 0,5 = 1,5: suku pertama yang dibuang adalah (0,5)² = 0,25, tetapi galat sejatinya 2 − 1,5 = 0,5 &gt; 0,25! Latihan: Mengapa untuk sin(10) kita tidak boleh langsung memakai |R₁(10)| ≤ 10³/3! sebagai batas galat meskipun deret sin(10) berganti tanda? Kunci: Karena pada x = 10, suku awal masih membesar (10 &gt; 10³/6 ≈ 166,7 &lt; 10⁵/120 ≈ 833,3); syarat turun monoton baru berlaku setelah k ≥ 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas percepatan konvergensi deret seperti transformasi Euler.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas syarat ketat Bab 8 Subbab D agar tidak disalahgunakan. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan besar suku berikutnya sebagai batas atas galat pada x &gt; 0 untuk eˣ, 1/(1−x), atau (1−x)^{−1/2}.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada pemilihan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pemilihan pusat ekspansi yang jauh dari titik sasaran atau berada di titik singular fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai a = 0 untuk fungsi tak terdiferensialkan di 0 seperti √x atau ln x</li>
    <li>Memakai a = 0 untuk titik sasaran besar sehingga suku awal meledak</li>
    <li>Lupa mengonversi sudut ke radian sebelum mengukur jarak |x − a|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan pusat adalah pemilihan titik a yang menyebabkan f⁽ⁿ⁾(a) tidak ada, tidak eksak, atau jarak |x − a| terlalu besar sehingga konvergensi menjadi sangat lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua syarat sebelum menghitung: (1) Apakah f ∈ C^∞ di sekitar a? (2) Apakah |x − a| &lt; R dan cukup kecil (idealnya |x − a| &lt; 0,5) untuk orde rendah?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghampiri ln(10) memakai deret Maclaurin ln(1 + x) dengan x = 9 akan divergen karena 9 ∉ (−1, 1]; solusinya adalah menggeser pusat ke e² ≈ 7,389 atau memakai identitas ln 10 = 2 ln 3 + ln(10/9) dengan ekspansi di u = 1/9. Latihan: Sebutkan dua kesalahan jika seseorang mencoba menghampiri cos(44°) memakai T₂(x) di pusat a = 0 dengan x = 44. Kunci: (1) Sudut 44° harus diubah ke radian; (2) pusat a = 0 terlalu jauh dari 44°, jauh lebih baik memilih a = π/4 (45°) sehingga |x − a| = π/180 ≈ 0,0175 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pemilihan pusat untuk aproksimasi polinomial Taylor.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan prinsip Bab 1 Subbab D dan Bab 6 secara ringkas. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung polinomial Maclaurin di titik x di luar interval konvergensi deretnya.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan pada batas daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kesalahan penentuan interval konvergensi setelah operasi substitusi, integrasi, atau pergeseran pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa mengubah syarat |u| &lt; R menjadi pertidaksamaan dalam x</li>
    <li>Lupa menguji ulang titik ujung setelah diferensiasi atau integrasi</li>
    <li>Menganggap interval konvergensi sama untuk seluruh fungsi komposisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan batas daerah terjadi saat daerah berlaku deret induk disalin mentah-mentah tanpa disesuaikan terhadap transformasi variabel atau perilaku titik ujung yang berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat aturan Buku 31: diferensiasi suku demi suku dapat menghilangkan konvergensi di titik ujung (misal ln(1+x) di (−1,1] menjadi 1/(1+x) di (−1,1)), sedangkan integrasi dapat menambah konvergensi di titik ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena 1/(1 + x²) berlaku di (−1, 1), hasil integralnya arctan x justru berlaku di [−1, 1] (tertutup di kedua ujung). Sebaliknya, jika f(x) = ln(1 + 2x), syaratnya bukan −1 &lt; x ≤ 1 melainkan −1 &lt; 2x ≤ 1 ⇒ −1/2 &lt; x ≤ 1/2. Latihan: Jika ∑_{n=1}^∞ xⁿ/n berlaku pada [−1, 1), tentukan interval konvergensi turunannya ∑_{n=1}^∞ x^{n−1}. Kunci: (−1, 1) — titik ujung x = −1 hilang karena deret menjadi ∑ (−1)^{n−1} yang divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji konvergensi titik ujung yang kompleks merujuk kembali ke Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan interval konvergensi Buku 31 dengan semua transformasi Bab 4–6 dan Bab 12. Sumber: Stewart Calculus §11.9–11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin interval (−1, 1] secara otomatis untuk turunan ln(1 + x) tanpa memeriksa titik ujung x = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Peta Keputusan: Aproksimasi Linear, Pangkat, atau Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menyusun kerangka keputusan untuk memilih alat aproksimasi yang paling proporsional antara garis singgung (T₁), deret baku/pangkat (Buku 31), Taylor pusat a ≠ 0, atau metode numerik non-Taylor (Buku 33).</p>

<p><strong>Catatan:</strong> Tidak semua masalah memerlukan polinomial Taylor berderajat tinggi. Pembaca perlu mengenali kapan aproksimasi linear sudah memadai dan kapan metode numerik seperti Newton-Raphson atau Simpson lebih unggul.</p>

  <details>
  <summary><h3>A. Kapan aproksimasi linear cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi ketika polinomial Taylor orde satu T₁(x) sudah memenuhi kebutuhan ketelitian tanpa harus menghitung turunan lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak h = |x − a| sangat kecil (misal h ≤ 0,05)</li>
    <li>Target galat seorde dengan M₂ h²/2 sudah memadai</li>
    <li>Fungsi hampir linear (|f''(t)| kecil) di sekitar pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear T₁(x) memadai apabila batas sisa orde satu |R₁(x)| ≤ (M₂/2)|x − a|² lebih kecil daripada toleransi ε yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat cukup T₁: (M₂ / 2) |x − a|² ≤ ε ⇔ |x − a| ≤ √(2ε / M₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri e^{0,01} dengan toleransi 10⁻³, dengan M₂ = 2 di [0, 0,01], |R₁(0,01)| ≤ (2/2)(0,01)² = 10⁻⁴ &lt; 10⁻³, sehingga T₁(0,01) = 1,01 sudah lebih dari cukup! Latihan: Tentukan jarak maksimum |x| dari 0 agar T₁(x) = 1 untuk cos x memiliki galat ≤ 0,005 (gunakan M₂ = 1). Kunci: (1/2)x² ≤ 0,005 ⇒ x² ≤ 0,01 ⇒ |x| ≤ 0,1 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas linearisasi sistem persamaan diferensial (Buku 35–37).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 1 Subbab A dengan kriteria kuantitatif sisa Bab 7. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hingga T₄ atau T₅ secara berlebihan padahal soal hanya meminta ketelitian 1–2 desimal pada |x − a| = 0,01.</p>

  </details>

  <details>
  <summary><h3>B. Kapan deret baku dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi di mana substitusi ke deret Maclaurin baku (atau deret geometri Buku 31) adalah jalur tercepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi merupakan komposisi/perkalian dari eᵘ, sin u, cos u, ln(1+u), (1+u)^α, atau 1/(1−u)</li>
    <li>Titik sasaran x cukup dekat dengan pusat nol (atau u(x) kecil)</li>
    <li>Menghindari perhitungan turunan ke-n yang rumit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur deret baku dipilih ketika fungsi sasaran dapat dinyatakan secara aljabar atau kalkulus sederhana (turunan/integral) dari enam deret Maclaurin standar di sekitar u = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Enam deret induk: eᵘ, sin u, cos u, ln(1 + u), (1 + u)^α, dan 1/(1 − u). Jika u(x) → 0 di sekitar x = 0, substitusi langsung menghemat seluruh perhitungan turunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri ∫₀^{0,5} sin(x²)/x dx, jangan menurunkan sin(x²)/x berkali-kali; cukup pakai deret baku sin u: sin(x²)/x = x − x⁵/6 + x⁹/120 − …, lalu integralkan suku demi suku. Latihan: Jelaskan mengapa ekspansi Maclaurin f(x) = (1 − cos x)/x² paling cepat dicari dengan deret baku daripada turunan berulang di x = 0. Kunci: Di x = 0 fungsi berbentuk 0/0 sehingga turunan berulang membutuhkan L'Hôpital berulang, sedangkan deret baku cos x langsung memberi 1/2 − x²/24 + x⁴/720 − …</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila argumen u dekat dengan 0 (atau pusat deret induknya).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan efisiensi Bab 3–5 dan Bab 12 dalam satu kriteria pemilihan strategi. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung f'(0), f''(0), f'''(0), f⁽⁴⁾(0) dengan aturan rantai/hasil bagi yang panjang padahal fungsi dapat langsung disusun dari deret baku.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Taylor pada pusat sembarang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan pusat harus digeser ke a ≠ 0 dan memilih a yang optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tidak terdefinisi atau tidak mulus di x = 0 (misal ln x, √x)</li>
    <li>Titik sasaran jauh dari 0 sehingga Maclaurin divergen atau lambat</li>
    <li>Masalah meminta perilaku lokal di sekitar titik khusus x = a</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi pusat sembarang a ≠ 0 diperlukan apabila x = 0 berada di luar daerah analitik fungsi atau |x| terlalu besar relatif terhadap radius konvergensi maupun efisiensi orde.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pindah pusat: pilih a ≠ 0 terdekat ke x yang memiliki nilai f(a) dan f⁽ᵏ⁾(a) eksak (seperti a = kπ/6, kπ/4, kπ/3, 1, e, atau kuadrat/kubus sempurna).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung sin(3,1) hingga 4 desimal, memakai Maclaurin di a = 0 butuh hingga x¹¹/11!, sedangkan memindah pusat ke a = π ≈ 3,14159 memberi h = 3,1 − π ≈ −0,04159 sehingga T₁(3,1) = −(3,1 − π) = 0,04159 sudah memiliki galat ≤ (0,042)³/6 ≈ 1,2×10⁻⁵! Latihan: Mengapa aproksimasi f(x) = ln x di x = 2,8 sebaiknya memakai pusat a = e (atau jika ingin nilai rasional eksak di ln, memakai identitas ln(2,8) = ln(e) + ln(2,8/e))? Kunci: Karena ln x tidak terdefinisi di 0 (Maclaurin tidak ada), sedangkan di a = e nilai ln e = 1 dan semua turunannya sederhana (1/eⁿ), dengan jarak |2,8 − e| ≈ 0,0817 sangat kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik transformasi konformal atau percepatan deret lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 6 ke dalam peta keputusan strategis Bab 16. Sumber: Stewart Calculus §11.10–11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai pusat a = 0 pada x = 3 atau x = 5 hanya karena hafal rumus Maclaurin.</p>

  </details>

  <details>
  <summary><h3>D. Kapan pendekatan numerik lain lebih tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas keunggulan deret Taylor dibandingkan metode numerik lain (akar, interpolasi, integrasi numerik) yang dibahas di Buku 33.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari akar persamaan f(x) = 0 lebih efisien dengan metode bagi dua atau Newton-Raphson</li>
    <li>Fungsi diketahui hanya lewat tabel titik diskrit (bukan rumus analitik) membutuhkan interpolasi, bukan Taylor</li>
    <li>Integral berosilasi cepat atau selang lebar lebih tepat memakai Simpson/trapesium komposit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode numerik non-Taylor (Buku 33) lebih tepat apabila turunan orde tinggi sulit/tidak tersedia, data hanya berupa titik diskrit, atau masalah berupa pencarian akar dan integrasi pada selang lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: (1) Rumus analitik mulus &amp; dekat pusat ⇒ Taylor; (2) Data diskrit tanpa rumus ⇒ Interpolasi polinomial; (3) Mencari akar ⇒ Newton-Raphson/Bagi Dua; (4) Integral selang lebar atau turunan sulit ⇒ Simpson/Trapesium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kita hanya punya tabel suhu tiap jam tanpa rumus f(t), kita tidak bisa menghitung f'(a), f''(a) secara analitik sehingga harus memakai interpolasi/selisih terhingga (Buku 33), bukan deret Taylor. Latihan: Untuk menghitung ∫₀^{10} sin(x²)/x dx, mengapa aturan integrasi numerik komposit lebih praktis daripada deret Maclaurin? Kunci: Pada x = 10, suku deret Maclaurin mencapai 10^{2k+1}/[(2k+1)(2k+1)!] yang membesar drastis sebelum meluruh dan rawan pembatalan numerik (catastrophic cancellation).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail algoritma metode numerik menjadi cakupan penuh Buku 33 dan tidak dijabarkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara Buku 32 (deret Taylor analitik) dan Buku 33 (aproksimasi numerik). Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret Taylor adalah satu-satunya cara menghitung semua nilai numerik di kalkulus.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun peta pemilihan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum alur keputusan berjenjang (decision tree) dari identifikasi fungsi hingga verifikasi hasil akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Cek apakah masalah analitik atau diskrit/akar (Buku 32 vs 33)</li>
    <li>Langkah 2: Cek kedekatan dengan a = 0 dan kecocokan dengan 6 deret baku</li>
    <li>Langkah 3: Tentukan orde n dari batas galat ε lalu verifikasi hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan pribadi adalah diagram alur ringkas yang membimbing pembaca memilih metode aproksimasi tercepat dengan jaminan galat yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur 4 pertanyaan: (1) Apakah ada rumus analitik? (Ya → lanjut; Tidak → Buku 33). (2) Apakah x dekat 0 dan cocok deret baku? (Ya → Maclaurin/Substitusi; Tidak → Geser pusat a). (3) Apakah |R₁| ≤ ε? (Ya → Linear; Tidak → Cari n dari Rₙ ≤ ε). (4) Apakah deret berganti tanda monoton? (Ya → Uji Leibniz; Tidak → Sisa Lagrange).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masalah: hampiri √(16,08) dengan galat &lt; 10⁻⁵. Jawab berjenjang: (1) Rumus analitik √x; (2) Tidak terdefinisi di 0 → geser pusat ke a = 16 (deret binomial 4(1 + u)^{1/2} dengan u = 0,08/16 = 0,005); (3) Orde 1 memberi galat ≤ (1/8)(0,005)²·4 = 1,25×10⁻⁵ (&gt; 10⁻⁵), maka naik ke orde 2: T₂ = 4(1 + 0,0025 − 0,000003125) = 4,0099875 dengan galat ≤ 4·(1/16)(0,005)³ = 3,125×10⁻⁸ &lt; 10⁻⁵! Latihan: Terapkan alur 4 pertanyaan untuk memilih strategi terbaik menghampiri e^{−0,1} dengan galat &lt; 10⁻⁶. Kunci: Analitik → dekat 0 &amp; baku eᵘ → bukan linear (R₁ ≈ 0,005) → berganti tanda monoton di x = −0,1, sehingga cukup cari suku (0,1)^{n+1}/(n+1)! &lt; 10⁻⁶: n = 4 memberi 10⁻⁵/120 ≈ 8,33×10⁻⁸ &lt; 10⁻⁶, jadi pakai T₄(−0,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai panduan ringkas sebelum tinjauan terpadu Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan mensintesiskan seluruh teknik Bab 1–15 terhadap batas Buku 33. Sumber: OpenStax Calculus Volume 2 §6.3–6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung tanpa melewati tahap pemilihan pusat dan pengecekan apakah orde linear sudah cukup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Terpadu Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menyatukan kembali seluruh peta konsep Buku 32—koefisien, deret baku, daerah berlaku, batas galat, dan kesetaraan analitik—serta menyertakan ujian mandiri terpadu. Tidak ada materi baru di luar cakupan Bab 1–16.</p>

<p><strong>Catatan:</strong> Sebagai jembatan menuju tiga bab aplikasi dan studi kasus penutup (Bab 18–20), bab ini menguji penguasaan pembaca secara menyeluruh dan terintegrasi.</p>

  <details>
  <summary><h3>A. Peta koefisien dan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau kembali hubungan antara turunan di pusat a, koefisien deret cₙ, dan sifat geometri lokal polinomial Tₙ(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus universal cₙ = f⁽ⁿ⁾(a)/n! dan makna Tₙ⁽ᵏ⁾(a) = f⁽ᵏ⁾(a)</li>
    <li>Pengaruh pergeseran pusat a terhadap bentuk pangkat (x − a)ⁿ</li>
    <li>Membaca nilai turunan f⁽ⁿ⁾(a) terbalik dari koefisien cₙ yang sudah diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta koefisien-pusat adalah hubungan dua arah: dari turunan menuju koefisien (cₙ = f⁽ⁿ⁾(a)/n!), dan dari koefisien deret menuju nilai turunan tingkat tinggi (f⁽ⁿ⁾(a) = n! cₙ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diketahui f(x) = ∑_{n=0}^∞ cₙ (x − a)ⁿ pada selang terbuka sekitar a, maka f⁽ⁿ⁾(a) = n! cₙ tanpa perlu menurunkan f secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui deret Taylor f(x) di pusat a = 3 adalah 5 − 2(x − 3) + 7(x − 3)² − (x − 3)³ + … Maka f(3) = 5, f'(3) = −2, f''(3) = 2!·7 = 14, dan f'''(3) = 3!·(−1) = −6. Latihan: Jika f(x) = arctan(x²) = x² − x⁶/3 + x¹⁰/5 − …, tentukan f⁽⁶⁾(0) dan f⁽⁴⁾(0). Kunci: f⁽⁶⁾(0) = 6! · (−1/3) = 720 · (−1/3) = −240; f⁽⁴⁾(0) = 0 (koefisien x⁴ adalah 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembacaan dua arah koefisien dan turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan Bab 2, Bab 6, dan Bab 12 Subbab C. Sumber: Stewart Calculus §11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien cₙ dengan n! saat diminta menentukan f⁽ⁿ⁾(a) dari deret yang sudah jadi.</p>

  </details>

  <details>
  <summary><h3>B. Peta deret dasar dan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel rujukan lengkap enam deret Maclaurin baku beserta operasi turunan, integral, dan komposisinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1/(1 − x), eˣ, sin x, cos x, ln(1 + x), dan (1 + x)^α</li>
    <li>Keterkaitan turunan dan integral antar-deret baku</li>
    <li>Deret turunan penting seperti arctan x dan 1/(1 − x)²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta deret dasar adalah himpunan terstruktur enam deret Maclaurin induk beserta daerah konvergensi masing-masing yang menjadi sumber sebagian besar ekspansi dalam kalkulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan: (1) 1/(1−x) = ∑ xⁿ (|x| &lt; 1); (2) eˣ = ∑ xⁿ/n! (ℝ); (3) sin x = ∑ (−1)ᵏ x^{2k+1}/(2k+1)! (ℝ); (4) cos x = ∑ (−1)ᵏ x^{2k}/(2k)! (ℝ); (5) ln(1+x) = ∑ (−1)^{n−1} xⁿ/n (−1 &lt; x ≤ 1); (6) (1+x)^α = ∑ (α pilih k) xᵏ (|x| &lt; 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1/(1 − x) = ∑ xⁿ, turunan memberi 1/(1 − x)² = ∑ n x^{n−1}; substitusi x → −x² lalu integrasi memberi arctan x = ∑ (−1)ⁿ x^{2n+1}/(2n + 1). Latihan: Dengan mengintegralkan deret (1 − t²)^{−1/2} dari 0 ke x, tuliskan tiga suku tak nol pertama deret Maclaurin arcsin x. Kunci: (1 − t²)^{−1/2} = 1 + t²/2 + 3t⁴/8 + … ⇒ arcsin x = x + x³/6 + 3x⁵/40 + … (|x| &lt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan deret fungsi khusus seperti fungsi Bessel atau Legendre.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 3, Bab 4, dan Bab 5 menjadi satu referensi cepat. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara deret sin x (penyebut (2k+1)!) dan deret arctan x (penyebut 2k+1 tanpa faktorial).</p>

  </details>

  <details>
  <summary><h3>C. Peta daerah berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau kembali perbedaan antara daerah konvergensi deret pangkat, daerah analitik fungsi, dan syarat sisa menuju nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga nilai R yang mungkin: R = 0, 0 &lt; R &lt; ∞, dan R = ∞</li>
    <li>Peran singularitas terdekat (termasuk singularitas kompleks seperti ±i pada 1/(1+x²))</li>
    <li>Syarat lim_{n→∞} Rₙ(x) = 0 sebagai jembatan ke f(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta daerah berlaku memetakan himpunan titik x di mana deret Taylor konvergen (diperoleh dari uji rasio/akar Buku 31) dan memastikan titik tersebut memenuhi Rₙ(x) → 0 (Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 1/(1 + x²), jarak dari pusat a ke singularitas kompleks ±i di bidang kompleks adalah R = √(a² + 1); sehingga di a = 0, R = 1, dan di a = 2, R = √5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = 1/(x² + 4) terdefinisi mulus di seluruh ℝ, tetapi singularitas kompleksnya berada di x = ±2i pada jarak 2 dari pusat 0, sehingga deret Maclaurin-nya hanya konvergen untuk |x| &lt; 2. Latihan: Tentukan radius konvergensi deret Taylor f(x) = 1/(x² + 9) di pusat a = 4 (petunjuk: jarak dari 4 ke ±3i). Kunci: R = √((4 − 0)² + 3²) = √(16 + 9) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan bidang kompleks di sini hanya sebagai intuisi geometris jarak R, tanpa perhitungan residu atau integral kontur.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 31 (radius konvergensi), Bab 6 (pergeseran), dan Bab 9–10 (analitik vs C^∞). Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena 1/(x² + 9) tidak pernah berpenyebut nol di sumbu real, radius konvergensinya pasti R = ∞.</p>

  </details>

  <details>
  <summary><h3>D. Peta batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua alat utama pembatas galat—Sisa Lagrange dan Uji Deret Berganti Tanda—serta kapan masing-masing paling menguntungkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa Lagrange: berlaku umum untuk semua fungsi C^{n+1}, memerlukan M</li>
    <li>Uji Deret Berganti Tanda: sangat ringkas tanpa turunan ke-(n+1), tetapi butuh tanda berganti dan |suku| turun monoton</li>
    <li>Pengenalan singkat sisa integral Rₙ(x) = (1/n!) ∫ₐˣ (x − t)ⁿ f⁽ⁿ⁺¹⁾(t) dt sebagai pelengkap teori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta batas galat merangkum perangkat penjamin ketelitian aproksimasi Taylor beserta syarat sah masing-masing metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lagrange: |Rₙ(x)| ≤ [sup_{t∈[a,x]} |f⁽ⁿ⁺¹⁾(t)| / (n+1)!] |x − a|^{n+1}. 2. Leibniz (berganti tanda monoton): |Rₙ(x)| ≤ |a_{n+1}(x)|. 3. Sisa Integral: Rₙ(x) = (1/n!) ∫ₐˣ (x − t)ⁿ f⁽ⁿ⁺¹⁾(t) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri ∫₀^{0,2} e^{−t²} dt menggunakan 2 suku (t − t³/3), hasilnya 0,2 − 0,008/3 ≈ 0,197333; karena deret integralnya berganti tanda dan turun monoton, galatnya langsung dibatasi oleh suku ketiga (0,2)⁵/(2!·5) = 0,00032/10 = 3,2×10⁻⁵ tanpa perlu menghitung turunan ke-5 dari e^{−t²}! Latihan: Mana alat batas galat yang paling praktis untuk T₃(0,5) dari f(x) = eˣ? Kunci: Sisa Lagrange (karena pada x = 0,5 semua suku deret e^{0,5} bertanda positif, sehingga uji deret berganti tanda tidak berlaku).</p>
  <h4>Batas Cakupan</h4>
  <p>Sisa integral hanya diperkenalkan rumusnya tanpa latihan manipulasi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 7, Bab 8, dan persiapan aplikasi Bab 18–19. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sisa Lagrange pada integral ∫ e^{−t²} dt dengan mencari turunan ke-5 yang sangat panjang padahal uji deret berganti tanda jauh lebih mudah.</p>

  </details>

  <details>
  <summary><h3>E. Ujian mandiri atas deret Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penguasaan terpadu seluruh konsep Buku 32 melalui rangkaian soal diagnosis lintas bab.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: Penurunan deret pusat bukan nol dan interval konvergensi</li>
    <li>Soal 2: Limit orde tinggi dengan pembatalan antarsuku</li>
    <li>Soal 3: Penentuan orde dan jaminan galat Lagrange serta konsep analitik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ujian mandiri adalah evaluasi komprehensif tanpa bantuan langkah bertahap untuk memastikan kesiapan pembaca sebelum masuk ke bab aplikasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria kelulusan mandiri: jawaban memuat ekspansi/rumus tepat, pusat dan interval konvergensi benar, justifikasi M sah, dan tidak ada kekeliruan konseptual Bab 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal Diagnostik: Tentukan 3 suku tak nol pertama deret Maclaurin f(x) = e^{−x} cos x, lalu hitung lim_{x→0} [e^{−x} cos x − (1 − x)] / x³. Jawab: e^{−x} = 1 − x + x²/2 − x³/6 + … dan cos x = 1 − x²/2 + … ⇒ e^{−x} cos x = 1 − x + (1/2 − 1/2)x² + (−1/6 + 1/2)x³ + … = 1 − x + x³/3 + …; maka limitnya = 1/3. Latihan Ujian Mandiri: (a) Tentukan deret Taylor f(x) = 1/x di a = 4 beserta interval konvergensinya; (b) Tentukan batas galat T₂(4,1) dengan sisa Lagrange. Kunci: (a) ∑_{n=0}^∞ [(−1)ⁿ / 4^{n+1}](x − 4)ⁿ pada (0, 8); (b) f'''(t) = −6/t⁴, pada [4, 4,1] maksimum mutlak di t = 4 yaitu M = 6/256 = 3/128, sehingga |R₂(4,1)| ≤ (3/128)(0,1)³/6 = (0,001)/256 ≈ 3,91×10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Berisi soal diagnostik ringkas; latihan aplikasi penuh tersedia di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teori/latihan dasar (Bab 1–17) dan mengantar ke aplikasi numerik Bab 18–20. Sumber: OpenStax Calculus Volume 2 §6.3–6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan soal ujian tanpa memeriksa ulang koefisien awal dengan turunan langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi: Menghitung Nilai Numerik dari Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini mempraktikkan perhitungan nilai konstanta dan fungsi transenden (e, π, trigonometri, logaritma) menggunakan deret Taylor dengan jaminan ketelitian angka desimal. Implementasi algoritma komputer dibahas pada Ilmu Komputer/Buku 33.</p>

<p><strong>Catatan:</strong> Sebelum ada kalkulator elektronik, seluruh tabel logaritma, sinus, dan konstanta π dihitung menggunakan deret Taylor dengan trik pengurangan argumen dan pergeseran pusat.</p>

  <details>
  <summary><h3>A. Menghitung nilai dengan pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai hampiran fungsi transenden di titik dekat 0 (|x| ≤ 0,3) dengan ketelitian terjamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi polinomial Maclaurin dengan skema bersarang (Horner) agar hemat hitung</li>
    <li>Penerapan jaminan galat Lagrange atau deret berganti tanda</li>
    <li>Contoh perhitungan e^{0,2} dan sin(0,15)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan numerik berpusat di nol memanfaatkan cepatnya peluruhan |x|ⁿ/n! saat |x| kecil untuk memperoleh 4–6 angka di belakang koma hanya dengan 3–4 suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Horner untuk T₃(x) = c₀ + c₁ x + c₂ x² + c₃ x³: tulis sebagai c₀ + x(c₁ + x(c₂ + c₃ x)) untuk meminimalkan jumlah perkalian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung sin(0,15) dengan galat &lt; 10⁻⁶. T₃(0,15) = 0,15 − (0,15)³/6 = 0,15 − 0,003375/6 = 0,15 − 0,0005625 = 0,1494375. Karena T₃ = T₄, |R₄(0,15)| ≤ (0,15)⁵/120 ≈ 6,33×10⁻⁷ &lt; 10⁻⁶. Latihan: Hitung cos(0,1) menggunakan T₄(0,1) dan tentukan batas galatnya. Kunci: T₄(0,1) = 1 − 0,01/2 + 0,0001/24 ≈ 0,99500417; karena T₄ = T₅, |R₅(0,1)| ≤ (0,1)⁶/720 ≈ 1,39×10⁻⁹.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk titik sasaran dekat 0; titik jauh dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung metode Bab 3 dan Bab 7–8 ke perhitungan numerik presisi. Sumber: Purcell-Varberg-Rigdon Kalkulus Jilid 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung pangkat desimal seperti (0,15)³ ditulis 0,03375 alih-alih 0,003375.</p>

  </details>

  <details>
  <summary><h3>B. Memindahkan pusat untuk sasaran jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai fungsi di titik sasaran jauh dari 0 dengan memindah pusat ke titik istimewa terdekat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi sudut trigonometri dengan periodisitas dan kuadran sebelum ekspansi</li>
    <li>Pemilihan pusat π/6, π/4, π/3, atau π/2 pada fungsi trigonometri</li>
    <li>Pemilihan pusat pangkat sempurna atau eᵏ pada akar dan logaritma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi pemindahan pusat memperkecil jarak h = |x − a| ke kisaran kecil sebelum polinomial Taylor dievaluasi, sehingga jumlah suku tetap minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk sudut θ: kurangi kelipatan 2π atau gunakan simetri ke [0, π/2], lalu pilih pusat a ∈ {0, π/6, π/4, π/3, π/2} terdekat. 2. Gunakan |h| ≤ π/12 ≈ 0,262 pada setiap kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung sin(46°) hingga 5 desimal. Pusat a = π/4 (45°), h = 1° = π/180 ≈ 0,0174533 rad. T₂(x) = (√2/2)[1 + h − h²/2] ≈ 0,7071068(1 + 0,0174533 − 0,0001523) ≈ 0,719340 (eksak sin 46° ≈ 0,7193398). Batas galat |R₂| ≤ h³/6 ≈ 8,9×10⁻⁷. Latihan: Hitung cos(31°) dengan T₁(x) di pusat a = π/6 (30°) dan taksir batas galatnya (pakai π/180 ≈ 0,01745). Kunci: T₁ = cos(π/6) − sin(π/6)·h = √3/2 − (1/2)(0,01745) ≈ 0,866025 − 0,008727 = 0,857298; |R₁| ≤ (0,0175)²/2 ≈ 1,53×10⁻⁴ (eksak cos 31° ≈ 0,857167).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma CORDIC pada perangkat keras kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 6 pada perhitungan numerik nyata. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa h = x − a harus negatif jika titik sasaran berada di sebelah kiri pusat (misal 44° terhadap pusat 45°).</p>

  </details>

  <details>
  <summary><h3>C. Menjamin angka yang dapat dipercaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan berapa banyak digit di belakang koma dari Tₙ(x) yang dijamin benar oleh batas galat E.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung selang [Tₙ(x) − E, Tₙ(x) + E]</li>
    <li>Memeriksa apakah kedua batas selang memiliki digit awal yang sama setelah pembulatan</li>
    <li>Kasus perbatasan pembulatan (misal 1,49999 vs 1,50001)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah digit pada hasil hampiran dinyatakan dapat dipercaya (guaranteed digits) apabila batas bawah Tₙ(x) − E dan batas atas Tₙ(x) + E menghasilkan angka yang identik pada posisi desimal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selang [L, U] = [Tₙ(x) − E, Tₙ(x) + E]. Jika pembulatan ke d desimal pada L dan U menghasilkan nilai yang sama, maka d desimal tersebut dijamin tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika T₃(0,2) = 1,221333 dan E = 0,0002, maka selangnya [1,221133, 1,221533]. Pada 2 angka desimal keduanya membulat ke 1,22 (terjamin!); pada 3 desimal, batas bawah 1,221 dan batas atas 1,222 berbeda sehingga digit ke-3 belum terjamin. Latihan: Jika T₄(x₀) = 0,5403023 dan batas galat |R₄| ≤ 2,5×10⁻⁵, berapa angka di belakang koma yang pasti dijamin oleh selang [T₄ − E, T₄ + E]? Kunci: Selang = [0,5402773, 0,5403273]. Pada 3 desimal, keduanya membulat ke 0,540 (terjamin); pada 4 desimal, 0,5403 (keduanya membulat ke 0,5403! Jadi 4 angka desimal dijamin benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembulatan IEEE-754 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8 Subbab E dengan teknik verifikasi selang kepercayaan. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |Rₙ| ≤ 10⁻⁴ selalu menjamin 4 digit desimal pertama sama tanpa mengecek selang [Tₙ − E, Tₙ + E] saat digit dekat batas pembulatan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung nilai trigonometri dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan identitas transformasi (seperti Machin untuk π dan ln[(1+u)/(1−u)]) untuk menghitung konstanta matematika secara efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung π lewat rumus Machin: π/4 = 4 arctan(1/5) − arctan(1/239)</li>
    <li>Menghitung ln 2 lewat ln[(1+u)/(1−u)] = 2(u + u³/3 + u⁵/5 + …) dengan u = 1/3</li>
    <li>Mengapa transformasi argumen kecil menghemat ratusan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akselerasi aljabar deret adalah pemanfaatan identitas trigonometri atau logaritma untuk mengubah argumen besar menjadi argumen kecil |u| ≤ 1/3 sebelum memasukkan ke deret Taylor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. ln[(1 + u)/(1 − u)] = 2 ∑_{k=0}^∞ u^{2k+1}/(2k + 1) (|u| &lt; 1). Untuk menghitung ln N: pilih u = (N − 1)/(N + 1). 2. π = 16 arctan(1/5) − 4 arctan(1/239).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung ln 2 (N = 2), ambil u = (2 − 1)/(2 + 1) = 1/3. Tiga suku pertama memberi 2(1/3 + 1/81 + 1/1215) = 2(0,333333 + 0,012346 + 0,000823) = 0,693004 (eksak ln 2 ≈ 0,693147, galat sudah ≈ 1,4×10⁻⁴ hanya dengan 3 suku, dibandingkan &gt; 3000 suku pada deret ln(1 + 1)!). Latihan: Gunakan dua suku pertama rumus ln[(1 + u)/(1 − u)] dengan u = 1/2 untuk menghampiri ln 3. Kunci: 2(1/2 + 1/24) = 1 + 1/12 ≈ 1,0833 (eksak ln 3 ≈ 1,0986).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian rumus Machin memakai identitas tan(α + β) dapat dilakukan pembaca sebagai pengayaan tanpa pembahasan panjang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi identitas aljabar dengan deret Bab 4. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ln 2 langsung dari 1 − 1/2 + 1/3 − 1/4 + … dengan harapan cepat akurat dalam 5 suku.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan perhitungan numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumentasi perhitungan numerik berbasis deret Taylor yang transparan, mulai dari pilihan pusat hingga digit terjamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencantumkan fungsi, target, pusat terpilih, dan alasan efisiensi</li>
    <li>Menampilkan perhitungan Tₙ(x) dan batas galat E secara terpisah</li>
    <li>Menyimpulkan selang hasil dan digit yang dapat dipercaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perhitungan numerik adalah dokumen ringkas hasil komputasi manual/terstruktur yang membuktikan bahwa nilai hampiran yang disajikan memenuhi spesifikasi ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komponen wajib: Target → Pusat &amp; Transformasi → Orde n &amp; Tₙ(x) → Bukti batas galat E → Selang [Tₙ − E, Tₙ + E] → Nilai final yang terjamin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target: e^{0,1}. Pusat a = 0, n = 3. T₃(0,1) = 1 + 0,1 + 0,005 + 0,0001667 = 1,1051667. Dengan M = 2 pada [0, 0,1], E = 2(0,1)⁴/24 ≈ 8,33×10⁻⁶. Selang: [1,105158, 1,105175]. Nilai terjamin: 1,1052 (4 desimal). Latihan: Susun laporan ringkas untuk perhitungan √(4,04) memakai T₁(4,04) di pusat a = 4. Kunci: Target √4,04; pusat a = 4 (h = 0,04); T₁ = 2 + 0,04/4 = 2,01; M = |f''(4)| = 1/(4·8) = 1/32; E = (1/32)(0,04)²/2 = 2,5×10⁻⁵; selang [2,009975, 2,010025] → 2,01 (2 desimal terjamin penuh, eksak ≈ 2,009975).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar format laporan rekayasa perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan menjadi contoh langsung untuk studi kasus Bab 20. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil akhir tanpa menyertakan selang kepercayaan atau justifikasi batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Aproksimasi Fungsi dan Sisa Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini mengintegrasikan deret Taylor dengan topik kalkulus lain: aproksimasi terjamin, limit bentuk tak tentu, integral tak elementer, perbandingan pusat, dan penulisan solusi lengkap.</p>

<p><strong>Catatan:</strong> Soal-soal di dunia nyata jarang muncul dalam satu kotak terisolasi. Pembaca dilatih menggabungkan ekspansi, integrasi suku demi suku, dan pembatasan galat sekaligus.</p>

  <details>
  <summary><h3>A. Latihan aproksimasi dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi aproksimasi fungsi gabungan dan menyertakan jaminan batas galat yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghampiri fungsi hasil kali/komposisi sederhana</li>
    <li>Menggabungkan batas galat atau memilih deret berganti tanda</li>
    <li>Menyatakan interval nilai eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi terjamin pada fungsi gabungan menuntut kesesuaian antara polinomial hasil manipulasi deret dan metode pembatasan sisa yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila f(x) menghasilkan deret berganti tanda monoton pada titik evaluasi, gunakan suku pertama yang dibuang; jika tidak, turunkan f⁽ⁿ⁺¹⁾ atau batas selang untuk sisa Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri e^{−0,1} cos(0,1) menggunakan ekspansi hingga derajat 2: e^{−x} cos x = 1 − x + x³/3 + … (suku x² bernilai 0). Pada x = 0,1, T₂(0,1) = 1 − 0,1 = 0,9, dan suku berikutnya (0,1)³/3 ≈ 3,33×10⁻⁴ (eksak e^{−0,1} cos(0,1) ≈ 0,900317, selisih 3,17×10⁻⁴). Latihan: Tentukan hampiran T₃(0,2) untuk f(x) = x e^{−x} dan hitung selisihnya terhadap suku ke-4 (0,2)⁴/6. Kunci: x e^{−x} = x − x² + x³/2 − x⁴/6 + …; T₃(0,2) = 0,2 − 0,04 + 0,004 = 0,164; suku buangan pertama (0,2)⁴/6 ≈ 2,67×10⁻⁴ (eksak 0,2 e^{−0,2} ≈ 0,163746, galat ≈ 2,54×10⁻⁴).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propagasi galat pembulatan mesin (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3, Bab 8, dan Bab 12 dalam soal aplikasi terpadu. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa suku x² pada e^{−x} cos x saling meniadakan sehingga T₂(0,1) sebenarnya sudah berketelitian orde x³.</p>

  </details>

  <details>
  <summary><h3>B. Latihan limit lewat ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan limit lintas topik yang memuat komposisi eksponensial, trigonometri, logaritma, dan akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih derajat ekspansi yang tepat di pembilang dan penyebut</li>
    <li>Menangani pembatalan suku orde rendah</li>
    <li>Menggunakan notasi o(xⁿ) secara rapi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan limit lintas topik menguji ketangkasan pembaca menggabungkan berbagai deret baku Bab 3–5 untuk mengekstrak koefisien suku dominan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan setiap komponen hingga derajat pangkat terendah tak nol pada penyebut, sederhanakan pembatalan, lalu ambil x → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung lim_{x→0} [√(1 + x²) − cos x] / x⁴. Tulis √(1 + x²) = 1 + x²/2 − x⁴/8 + o(x⁴) dan cos x = 1 − x²/2 + x⁴/24 + o(x⁴). Selisih pembilang: x² + (−1/8 − 1/24)x⁴ + … = x² − x⁴/6 + …! Karena suku x² tidak saling meniadakan (1/2 − (−1/2) = 1 ≠ 0), maka [x² + o(x²)] / x⁴ → +∞! Latihan: Hitung lim_{x→0} [√(1 + x²) − e^{x²/2}] / x⁴. Kunci: √(1 + x²) = 1 + x²/2 − x⁴/8 + o(x⁴); e^{x²/2} = 1 + x²/2 + x⁴/8 + o(x⁴). Selisih = (−1/8 − 1/8)x⁴ = −x⁴/4 ⇒ limit = −1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk limit di titik berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas latihan Bab 11 dengan menyertakan deret binomial Bab 5. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru mengira suku x² pada √(1 + x²) − cos x saling meniadakan, padahal tandanya berlawanan sehingga menjadi +x².</p>

  </details>

  <details>
  <summary><h3>C. Latihan integral lewat deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghampiri integral tentu fungsi yang tidak memiliki antiturunan elementer melalui integrasi suku demi suku deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengembangkan integran menjadi deret Maclaurin/Taylor</li>
    <li>Mengintegralkan polinomial suku demi suku pada batas [a, b]</li>
    <li>Menentukan batas galat hasil integral (terutama via deret berganti tanda)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi deret Taylor mengubah ∫ₐᵇ f(x) dx (untuk fungsi tanpa antiturunan tertutup seperti e^{−x²}, sin(x)/x, atau cos(x²)) menjadi deret bilangan konvergen yang mudah dibatasi galatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∫ₐᵇ f(x) dx = ∫ₐᵇ (∑ cₙ xⁿ) dx = ∑ [cₙ / (n + 1)] (b^{n+1} − a^{n+1}), berlaku asalkan [a, b] berada di dalam interior selang konvergensi deret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hampiri ∫₀^{0,5} cos(x²) dx dengan galat &lt; 10⁻⁵. Ekspansi: cos(x²) = 1 − x⁴/2! + x⁸/4! − … Integralkan di [0, 0,5]: [x − x⁵/10 + x⁹/216 − …]₀^{0,5} = 0,5 − (0,5)⁵/10 + (0,5)⁹/216 − … Suku kedua (0,5)⁵/10 = 0,003125; suku ketiga (0,5)⁹/216 ≈ 9,04×10⁻⁶ &lt; 10⁻⁵! Karena deret berganti tanda monoton, dua suku pertama saja memberi 0,5 − 0,003125 = 0,496875 dengan galat &lt; 9,04×10⁻⁶. Latihan: Gunakan 3 suku pertama deret Maclaurin untuk menghampiri ∫₀^{0,3} sin(x)/x dx dan tentukan batas galatnya. Kunci: sin(x)/x = 1 − x²/6 + x⁴/120 − … ⇒ integral ≈ [x − x³/18 + x⁵/600]₀^{0,3} = 0,3 − 0,0015 + 4,05×10⁻⁶ = 0,29850405; batas galat = suku ke-4 = (0,3)⁷/(7·5040) ≈ 6,2×10⁻⁹.</p>
  <h4>Batas Cakupan</h4>
  <p>Integral tak wajar pada selang tak hingga tidak dihitung memakai deret Maclaurin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi paling ikonik dari OpenStax §6.4 dan Stewart §11.10 yang melengkapi integrasi numerik Buku 33. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan pangkat baru (n + 1) saat mengintegralkan xⁿ, atau lupa mengintegralkan suku x² menjadi x³/3 sebelum memasukkan batas integral.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan dua pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketelitian dan jumlah suku antara pusat a = 0 dan pusat a ≠ 0 pada masalah hampiran nilai maupun integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada selang jauh dari 0 (misal [1, 1,2])</li>
    <li>Mengukur penghematan orde n dengan memindah pusat ke titik tengah selang</li>
    <li>Memverifikasi kedua pusat menuju nilai yang konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua pusat menguji seberapa besar pengurangan galat atau penurunan orde n yang dicapai saat pusat ekspansi digeser mendekati titik atau selang target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk integral ∫ₐᵇ f(x) dx jauh dari 0, memilih pusat di titik tengah c = (a + b)/2 membuat jarak maksimum |x − c| ≤ (b − a)/2, jauh lebih kecil daripada jarak ke 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghampiri √1,9 menggunakan T₁: pusat a = 1 memberi jarak h = 0,9, sehingga T₁(1,9) = 1 + 0,45 = 1,45 (eksak ≈ 1,3784, galat 0,0716). Namun pusat a = 2 (atau jika memakai kuadrat sempurna a = 1,96 = 1,4²) memberi T₁(1,9) = 1,4 + (−0,06)/(2,8) ≈ 1,37857 (galat hanya 1,7×10⁻⁴, 400 kali lebih akurat pada orde yang sama!). Latihan: Bandingkan batas galat T₁ untuk sin(3,1) jika memakai pusat a = π vs pusat a = 3π/4 (dengan π ≈ 3,1416). Kunci: Pada a = π, |3,1 − π| ≈ 0,0416 ⇒ |R₁| ≤ (0,042)²/2 ≈ 8,8×10⁻⁴; pada a = 3π/4 ≈ 2,356, |3,1 − 2,356| ≈ 0,744 ⇒ |R₁| ≤ (0,744)²/2 ≈ 0,277 (lebih dari 300 kali lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aproksimasi multipusat (spline/Padé).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis latihan Bab 14 Subbab C–D ke skenario lintas topik. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat hanya berdasarkan angka bulat tanpa memperhatikan kedekatannya dengan target atau kemudahan nilai f(a).</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi soal lintas topik (ekspansi/integral/limit + batas galat + kesimpulan) secara sistematis dan siap diaudit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan metode dan pusat yang dipilih di awal</li>
    <li>Menampilkan langkah aljabar dan integrasi/limit secara runtut</li>
    <li>Menyertakan bukti batas galat dan angka akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi lengkap lintas topik adalah paparan tertulis yang memadukan konstruksi deret, operasi kalkulus (limit atau integral), serta verifikasi galat dalam satu alur logis tanpa celah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format: (1) Pemilihan Strategi &amp; Deret; (2) Eksekusi Operasi (Substitusi/Integral/Limit); (3) Pembatasan Galat (Lagrange/Leibniz); (4) Kesimpulan Akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal: Hampiri ∫₀^{0,2} ln(1 + x²) dx hingga galat &lt; 10⁻⁵. Solusi: (1) Gunakan deret ln(1 + u) dengan u = x² (|x| &lt; 1); (2) ∫₀^{0,2} (x² − x⁴/2 + x⁶/3 − …) dx = [x³/3 − x⁵/10 + x⁷/21 − …]₀^{0,2} ≈ 0,008/3 − 0,00032/10 = 0,0026667 − 0,000032 = 0,0026347; (3) Deret berganti tanda monoton, suku ke-3 = (0,2)⁷/21 ≈ 6,1×10⁻⁷ &lt; 10⁻⁵; (4) Nilai integral ≈ 0,002635 dengan galat &lt; 6,1×10⁻⁷. Latihan: Susun solusi lengkap untuk menghampiri ∫₀^{0,4} e^{−x²} dx dengan 3 suku tak nol pertama beserta batas galatnya. Kunci: (1) e^{−x²} = 1 − x² + x⁴/2 − x⁶/6 + …; (2) ∫₀^{0,4} (1 − x² + x⁴/2) dx = 0,4 − (0,064)/3 + (0,01024)/10 = 0,4 − 0,021333 + 0,001024 ≈ 0,379691; (3) Deret berganti tanda monoton, suku ke-4 = (0,4)⁷/(6·7) = 0,0016384/42 ≈ 3,90×10⁻⁵; (4) Nilai ≈ 0,37969 dengan galat &lt; 3,9×10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Penulisan dibatasi pada tingkat penyelesaian soal kalkulus analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 sebagai latihan persiapan penuh menuju studi kasus Bab 20. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pembuktian batas galat pada soal integral deret dan hanya menuliskan hasil penjumlahan tiga suku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Memilih Orde Aproksimasi untuk Suatu Masalah</h2></summary>

<p><strong>Batas bab:</strong> Bab penutup ini menyajikan enam studi kasus utuh untuk melatih pengambilan keputusan pemilihan pusat, orde n, dan penyusunan laporan akhir yang dapat diaudit. Seluruh metode merujuk pada teori Bab 1–19.</p>

<p><strong>Catatan:</strong> Sebagai penutup Buku 32, bab ini mempertemukan semua keterampilan teknis dalam skenario pemecahan masalah nyata dari awal hingga akhir.</p>

  <details>
  <summary><h3>A. Kasus nilai fungsi di titik dekat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan studi kasus hampiran fungsi di dekat nol (misal e^{0,15} atau sin(0,12)) dengan memilih orde minimal yang memenuhi toleransi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pusat a = 0</li>
    <li>Penentuan M yang ketat namun mudah dibuktikan</li>
    <li>Pemilihan orde n terkecil dengan margin aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus dekat nol adalah skenario target dengan |x| ≤ 0,3 di mana ekspansi Maclaurin konvergen sangat cepat sehingga orde 2 hingga 4 sudah memberi ketelitian tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan [M / (n + 1)!] |x|^{n+1} ≤ ε untuk n = 1, 2, 3, … lalu hitung Tₙ(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus: Hitung e^{0,15} dengan galat &lt; 5×10⁻⁵. Pilih a = 0. Pada [0, 0,15], f⁽ⁿ⁺¹⁾(t) = eᵗ ≤ e^{0,15} &lt; 2 (atau batas aman M = 2). Uji n = 2: 2(0,15)³/6 ≈ 1,125×10⁻³ (gagal). Uji n = 3: 2(0,15)⁴/24 ≈ 4,22×10⁻⁵ &lt; 5×10⁻⁵ (lulus!). Hitung T₃(0,15) = 1 + 0,15 + 0,01125 + 0,0005625 = 1,1618125. Jadi e^{0,15} ∈ [1,16177, 1,16186]. Latihan: Kasus: Tentukan orde n minimum dan nilai hampiran cos(0,2) agar galat &lt; 10⁻⁵ (M = 1). Kunci: Uji n = 2 (T₂ = T₃): |R₃(0,2)| ≤ (0,2)⁴/24 ≈ 6,67×10⁻⁵ (gagal); uji n = 4 (T₄ = T₅): |R₅(0,2)| ≤ (0,2)⁶/720 ≈ 8,89×10⁻⁸ &lt; 10⁻⁵ (lulus). Nilai T₄(0,2) = 1 − 0,02 + 0,0016/24 ≈ 0,9800667.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu titik dekat nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 8 dan Bab 18 Subbab A dalam format kasus utuh. Sumber: OpenStax Calculus Volume 2 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas M = 3 untuk e^{0,15} padahal 2 sudah jelas merupakan batas atas yang sah (e^{0,15} &lt; e^{0,5} &lt; 2), sehingga terpaksa memakai orde lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Kasus nilai fungsi jauh dari pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus di mana titik sasaran jauh dari 0 dengan membandingkan pemindahan pusat vs penambahan orde di nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung beban orde jika tetap di a = 0</li>
    <li>Menggeser pusat ke titik istimewa terdekat a ≠ 0</li>
    <li>Membandingkan efisiensi dan galat akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus jauh dari nol menuntut keputusan strategis antara menaikkan orde di pusat 0 (sering tidak efisien) atau memindahkan pusat ke a ≠ 0 agar jarak h = |x − a| menjadi kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan n₀ (di a = 0) vs nₐ (di pusat baru a) pada toleransi ε yang sama; pilih pusat dengan n lebih kecil dan perhitungan koefisien paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus: Hitung cos(1,05) dengan galat &lt; 10⁻⁴. Jika memakai a = 0, (1,05)⁶/720 ≈ 1,86×10⁻³ dan baru lulus di n = 8 ((1,05)¹⁰/10! ≈ 4,5×10⁻⁷). Sebaliknya, geser pusat ke a = π/3 ≈ 1,047198 sehingga h = 1,05 − π/3 ≈ 0,002802 rad! Dengan T₁(1,05) = 1/2 − (√3/2)(0,002802) ≈ 0,497573, batas galatnya |R₁| ≤ (0,00281)²/2 ≈ 3,95×10⁻⁶ &lt; 10⁻⁴! Orde turun dari n = 8 menjadi hanya n = 1! Latihan: Kasus: Untuk menghampiri √(25,2) dengan galat &lt; 10⁻⁵, tentukan pusat terbaik dan orde minimum yang diperlukan. Kunci: Pusat a = 25 (h = 0,2); T₁(25,2) = 5 + 0,2/10 = 5,02 dengan |R₁| ≤ [1/(4·125)](0,2)²/2 = 4×10⁻⁵ (&gt; 10⁻⁵); naik ke n = 2: |R₂| ≤ [3/(8·3125)](0,2)³/6 = 1,6×10⁻⁷ &lt; 10⁻⁵. Jadi n = 2 cukup: T₂(25,2) = 5,02 − 0,00004 = 5,01996.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pemilihan satu pusat tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 6, Bab 14 Subbab D, dan Bab 18 Subbab B. Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menghitung 10 suku di pusat 0 untuk cos(1,05) padahal pusat π/3 hanya butuh 2 suku (orde 1).</p>

  </details>

  <details>
  <summary><h3>C. Kasus tuntutan ketelitian tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang orde aproksimasi untuk tuntutan ketelitian ketat (misal 10⁻⁸ atau 8 angka desimal) serta menjaga konsistensi digit antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan orde n untuk ε = 10⁻⁸</li>
    <li>Menggunakan manipulasi pengurangan argumen bila diperlukan</li>
    <li>Menjaga presisi digit antara melebihi target akhir (guard digits)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus ketelitian tinggi memerlukan kombinasi orde n yang cukup dan penggunaan digit pengaman (guard digits, minimal 2–3 digit ekstra di belakang target) selama perhitungan antara agar galat pembulatan tidak merusak jaminan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika target ε = 10^{−d}, lakukan seluruh hitung antara minimal hingga d + 3 angka di belakang koma, dan pastikan batas galat Taylor ≤ 0,5 × 10^{−d} (jika dibulatkan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus: Hitung sin(0,1) dengan galat &lt; 10⁻⁹. Karena koefisien genap nol: T₅(0,1) memiliki |R₆(0,1)| ≤ (0,1)⁷/7! = 10⁻⁷/5040 ≈ 1,98×10⁻¹¹ &lt; 10⁻⁹! Dengan guard digits (12 desimal): x = 0,1; −x³/6 = −0,000166666667; +x⁵/120 = +0,000000083333; jumlah = 0,099833416667 (eksak ≈ 0,099833416647, galat ≈ 2×10⁻¹¹). Latihan: Kasus: Tentukan orde minimum Tₙ(x) untuk e^{0,1} agar galat &lt; 10⁻⁸ (gunakan M = 2). Kunci: 2(0,1)^{n+1}/(n+1)! &lt; 10⁻⁸ ⇔ (n+1)! · 10^{n+1} &gt; 2×10⁸. Uji n = 4: 120·10⁵ = 1,2×10⁷ (gagal); uji n = 5: 720·10⁶ = 7,2×10⁸ &gt; 2×10⁸ (lulus!). Jadi n = 5 cukup.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis galat pembulatan mesin IEEE-754 dalam skala besar dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan prosedur Bab 8 dan Bab 18 Subbab C pada skenario presisi tinggi. Sumber: Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan setiap suku ke 6 desimal di tengah jalan padahal target ketelitian akhir adalah 10⁻⁸.</p>

  </details>

  <details>
  <summary><h3>D. Kasus aproksimasi untuk limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde ekspansi yang tepat pada kasus limit rumit yang mengandung pembatalan bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganalisis derajat efektif penyebut lebih dahulu</li>
    <li>Mengantisipasi pembatalan suku orde rendah di pembilang</li>
    <li>Memverifikasi kecukupan orde sebelum menyimpulkan nilai limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus aproksimasi limit adalah pemilihan orde minimal k pada ekspansi Taylor pembilang dan penyebut sedemikian rupa sehingga suku tak nol pertama di pembilang dan penyebut dapat dibandingkan secara sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kasus limit: jika penyebut ~ c xᵐ, kembangkan pembilang minimal sampai xᵐ; jika hasil pembilang hingga xᵐ bernilai nol, naikkan orde bertahap hingga suku tak nol muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus: Hitung lim_{x→0} [e^{x²} − 1 − sin(x²)] / (x² (1 − cos x)²). Penyebut: x²(x²/2 + o(x²))² = x⁶/4 + o(x⁶) (derajat 6). Kembangkan pembilang hingga x⁶: e^{x²} = 1 + x² + x⁴/2 + x⁶/6 + o(x⁶); sin(x²) = x² − x⁶/6 + o(x⁶). Maka pembilang = (1 + x² + x⁴/2 + x⁶/6) − 1 − (x² − x⁶/6) + o(x⁶) = x⁴/2 + x⁶/3 + o(x⁶)! Perhatikan bahwa suku x⁴ tidak habis! Jadi lim = lim (x⁴/2)/(x⁶/4) = lim 2/x² = +∞! Latihan: Kasus: Hitung lim_{x→0} [sin(x²) − x² cos x] / x⁴. Kunci: sin(x²) = x² − x⁶/6 + o(x⁶); x² cos x = x²(1 − x²/2 + o(x²)) = x² − x⁴/2 + o(x⁴). Pembilang = +x⁴/2 + o(x⁴) ⇒ limit = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk limit satu peubah di sekitar titik berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 11 dan Bab 19 Subbab B dalam studi kasus analisis orde. Sumber: MIT OCW 18.01SC Part B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang suku lebih rendah yang ternyata tidak saling meniadakan, atau langsung mengasumsikan pembilang berderajat sama dengan penyebut.</p>

  </details>

  <details>
  <summary><h3>E. Kasus perhitungan integral dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi studi kasus integral tak elementer mulai dari pemilihan orde, evaluasi numerik, hingga pembuktian batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan berapa suku integran yang dibutuhkan untuk target ε</li>
    <li>Mengintegralkan suku demi suku pada batas [a, b]</li>
    <li>Membuktikan batas galat hasil integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus integral terjamin adalah perancangan polinomial Taylor bagi integran f(x) agar ∫ₐᵇ Tₙ(x) dx memenuhi toleransi ε terhadap ∫ₐᵇ f(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk deret integral berganti tanda monoton, cari m terkecil agar |∫ₐᵇ suku_{m+1}(x) dx| ≤ ε. Untuk deret bertanda sama, integralkan batas Lagrange: |∫ₐᵇ Rₙ(x) dx| ≤ ∫ₐᵇ |Rₙ(x)| dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus: Hitung ∫₀¹ e^{−x²} dx dengan galat &lt; 0,005. Ekspansi: e^{−x²} = ∑_{k=0}^∞ (−1)ᵏ x^{2k}/k!. Integral di [0, 1]: ∑_{k=0}^∞ (−1)ᵏ / [k!(2k+1)] = 1 − 1/3 + 1/10 − 1/42 + 1/216 − … Uji suku ke-5 (k = 4): 1/216 ≈ 0,00463 &lt; 0,005! Jadi empat suku pertama (k = 0..3) cukup: 1 − 1/3 + 1/10 − 1/42 = 1 − 0,333333 + 0,1 − 0,023810 = 0,742857, dengan galat &lt; 0,00463 &lt; 0,005 (eksak ≈ 0,746824). Latihan: Kasus: Tentukan banyak suku tak nol minimum deret Maclaurin untuk ∫₀^{0,5} (1 − cos x)/x dx agar galatnya &lt; 10⁻⁴, lalu hitung nilainya. Kunci: (1 − cos x)/x = x/2 − x³/24 + x⁵/720 − … ⇒ integral = x²/4 − x⁴/96 + x⁶/4320 − … Di x = 0,5: suku 1 = 0,0625; suku 2 = −0,0625/96 ≈ −6,51×10⁻⁴; suku 3 = (0,5)⁶/4320 ≈ 3,62×10⁻⁶ &lt; 10⁻⁴. Jadi 2 suku cukup: 0,0625 − 0,0006510 = 0,061849.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kuadratur Gauss atau Romberg (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 19 Subbab C dengan desain orde Bab 8. Sumber: OpenStax Calculus Volume 2 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan orde n hanya dari nilai integran di x = b tanpa mengintegralkan suku buangan (padahal integrasi menambahkan faktor pembagi (pangkat + 1) yang memperkecil galat).</p>

  </details>

  <details>
  <summary><h3>F. Kasus menulis laporan pemilihan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan akhir pemilihan orde aproksimasi secara lengkap, terstruktur, dan dapat diaudit ulang oleh pihak lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan: Masalah, Pusat &amp; Alasan, Orde &amp; Justifikasi Galat, Hasil, Selang Jaminan</li>
    <li>Transparansi asumsi batas atas M</li>
    <li>Verifikasi konsistensi angka signifikan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pemilihan orde adalah dokumen penutup yang merangkum seluruh rantai keputusan matematis dari perumusan masalah hingga sertifikasi selang ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat auditabel: (1) Masalah &amp; Toleransi ε; (2) Pilihan Pusat a; (3) Penentuan Orde n beserta pertidaksamaan galatnya; (4) Evaluasi Tₙ(x) dengan guard digits; (5) Selang [Tₙ − E, Tₙ + E] dan kesimpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan untuk e^{0,15} (ε = 5×10⁻⁵): Masalah = hampiri e^{0,15} dengan galat &lt; 5×10⁻⁵; Pusat = a = 0 (karena |0,15| kecil dan e⁰ = 1 eksak); Orde = n = 3 (dengan M = 2 pada [0, 0,15], 2(0,15)⁴/24 ≈ 4,22×10⁻⁵ &lt; 5×10⁻⁵); Hasil = T₃(0,15) = 1,1618125; Jaminan = e^{0,15} ∈ [1,161770, 1,161855], 4 angka di belakang koma (1,1618) terjamin benar. Latihan: Susun laporan pemilihan orde 5 komponen untuk kasus menghampiri √(25,2) pada Subbab B dengan toleransi ε = 10⁻⁵. Kunci: (1) Masalah: √25,2 dengan ε = 10⁻⁵; (2) Pusat: a = 25 (kuadrat sempurna terdekat, h = 0,2); (3) Orde: n = 2 (|R₂| ≤ [3/(8·3125)](0,2)³/6 = 1,6×10⁻⁷ &lt; 10⁻⁵); (4) Hasil: T₂(25,2) = 5,019960; (5) Jaminan: √25,2 ∈ [5,0199598, 5,0199602], terjamin 5 angka desimal (5,01996).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 32; proyek komputasi numerik skala besar dilanjutkan pada Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh pembelajaran Bab 1–20 dan menutup Buku 32 sebelum beralih ke Buku 33 (Aproksimasi Numerik dalam Kalkulus). Sumber: Stewart Calculus §11.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai orde n = 3 atau n = 2 langsung sebagai kesimpulan tanpa menyertakan ketaksamaan sisa yang membuktikannya.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em> (Chapter 6: Power Series, §6.3 Taylor and Maclaurin Series &amp; §6.4 Working with Taylor Series). OpenStax, Rice University. <a href="https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series">https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series</a> dan PDF resmi <a href="https://assets.openstax.org/oscms-prodcms/media/documents/calculus-volume-2_-_WEB.pdf">https://assets.openstax.org/oscms-prodcms/media/documents/calculus-volume-2_-_WEB.pdf</a></li>
  <li>Stewart, J. (2016/2021). <em>Calculus: Early Transcendentals</em> (8th/9th ed., Chapter 11: §11.10 Taylor and Maclaurin Series &amp; §11.11 Applications of Taylor Polynomials). Cengage Learning. Ringkasan adaptasi terbuka: <a href="https://math.libretexts.org/Bookshelves/Calculus/Map%3A_Calculus__Early_Transcendentals_(Stewart)/11%3A_Infinite_Sequences_And_Series/11.10%3A_Taylor_and_Maclaurin_Series">https://math.libretexts.org/Bookshelves/Calculus/Map%3A_Calculus__Early_Transcendentals_(Stewart)/11%3A_Infinite_Sequences_And_Series/11.10%3A_Taylor_and_Maclaurin_Series</a></li>
  <li>Purcell, E. J., Varberg, D., &amp; Rigdon, S. E. <em>Kalkulus</em> Jilid 2 (edisi terjemahan Bahasa Indonesia, Bab Deret Tak Hingga &amp; Deret Taylor/Maclaurin). Jakarta: Penerbit Erlangga.</li>
  <li>Dawkins, P. <em>Paul's Online Math Notes: Calculus II — Taylor Series</em>. Lamar University. <a href="https://tutorial.math.lamar.edu/classes/calcii/taylorseries.aspx">https://tutorial.math.lamar.edu/classes/calcii/taylorseries.aspx</a></li>
  <li>Jerison, D. (2010). <em>18.01SC Single Variable Calculus: Unit 5 — Part B: Taylor Series</em>. Massachusetts Institute of Technology (MIT OpenCourseWare). <a href="https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/">https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/</a></li>
</ul>
