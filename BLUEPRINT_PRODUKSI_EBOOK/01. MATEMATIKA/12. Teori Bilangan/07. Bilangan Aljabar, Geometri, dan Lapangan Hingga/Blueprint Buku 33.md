<h1>Geometri Bilangan: Titik Kisi dan Teorema Minkowski</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 07. Bilangan Aljabar, Geometri, dan Lapangan Hingga | Berkas: Blueprint Buku 33.md | Level: Sarjana Awal / Olimpiade Lanjut | Struktur: 18 Bab, 92 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan penguasaan geometri bilangan klasik: struktur kisi Λ = B·Zⁿ dan determinannya, pencacahan titik kisi pada daerah sederhana (Teorema Pick, lingkaran Gauss, elips), hubungan subkisi dan kongruensi, Teorema Blichfeldt dan Teorema Minkowski beserta pembuktiannya, aplikasi pada Teorema Dua/Empat Kuadrat, batas bilangan kelas, aproksimasi Diophantine Dirichlet, serta kajian kasus elips.</p>

<p><strong>Batas Cakupan:</strong> Berfokus pada geometri bilangan klasik di R², R³, dan R⁴ (hingga Teorema Minkowski I dan Bentuk Linier). Teori reduksi kisi lanjut (LLL/BKZ), kriptografi pasca-kuantum, dan pengepakan bola dimensi tinggi hanya disinggung sebagai wawasan pengantar.</p>

<h2>Daftar Bab Buku 33</h2>
<ol>
  <li>Bab 1: Gagasan titik kisi (5 subbab)</li>
  <li>Bab 2: Mencacah titik kisi pada daerah sederhana (6 subbab)</li>
  <li>Bab 3: Kisi dan keterbagian (5 subbab)</li>
  <li>Bab 4: Gagasan himpunan simetris dan cembung (5 subbab)</li>
  <li>Bab 5: Teorema Minkowski (6 subbab)</li>
  <li>Bab 6: Menerapkan teorema Minkowski (5 subbab)</li>
  <li>Bab 7: Hubungan luas dan banyak titik (5 subbab)</li>
  <li>Bab 8: Kisi pada daerah elips (5 subbab)</li>
  <li>Bab 9: Aplikasi pada aproksimasi bilangan (5 subbab)</li>
  <li>Bab 10: Tafsiran geometris hasil aritmetika (5 subbab)</li>
  <li>Bab 11: Tabel daerah dan titik kisi (5 subbab)</li>
  <li>Bab 12: Kesalahan umum geometri bilangan (5 subbab)</li>
  <li>Bab 13: Latihan mencacah titik kisi (5 subbab)</li>
  <li>Bab 14: Latihan menerapkan Minkowski (5 subbab)</li>
  <li>Bab 15: Soal cerita menemukan titik kisi (5 subbab)</li>
  <li>Bab 16: Menaksir banyak titik kisi (5 subbab)</li>
  <li>Bab 17: Geometri bilangan dan Dirichlet (5 subbab)</li>
  <li>Bab 18: Kajian kasus pencacahan titik kisi pada elips (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan titik kisi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan kisi bilangan bulat Zⁿ, kisi umum Λ = A·Zⁿ, basis kisi, sel fundamental, dan determinan (covolume) kisi.</p>
  <details>
  <summary><h3>A. Titik kisi Z² dan representasi koordinat bulat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan Z² = {(x, y) : x, y ∈ Z} dan menafsirkan sifat diskritnya terhadap bidang R².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan Z² = {(x, y) : x, y ∈ Z} dan menafsirkan sifat diskritnya terhadap bidang R².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi Z² dan perluasan ke Zⁿ</li>
    <li>Jarak minimum antar-titik berbeda = 1</li>
    <li>Struktur grup abel bebas terhadap penjumlahan vektor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kisi standar Zⁿ = {(x₁, ..., x_n) ∈ Rⁿ | x_i ∈ Z} merupakan subgrup diskrit aditif dari Rⁿ (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot pasangan bilangan bulat pada sumbu Kartesius. 2. Gunakan sifat penutupan jumlah/selisih dua vektor titik kisi. 3. Periksa jarak Euclidean terkecil antar-dua titik berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z², titik (3, −2) dan (−1, 4) membentuk titik tengah ((3−1)/2, (−2+4)/2) = (1, 1) ∈ Z² karena paritas koordinatnya sama. Latihan: tentukan jarak minimum dari (2, 5) ke himpunan titik kisi yang berbeda darinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji kisi non-Euclidean pada ruang hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pencacahan Bab 2 dan definisi kisi umum pada subbab B (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik tengah dua titik kisi Z² sembarang selalu berupa titik kisi.</p>
  </details>
  <details>
  <summary><h3>B. Kisi umum Λ = {a₁v₁ + ... + a_nv_n : a_i ∈ Z}</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kisi penuh (full-rank lattice) di Rⁿ yang dibangkitkan oleh basis vektor bebas linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan kisi penuh (full-rank lattice) di Rⁿ yang dibangkitkan oleh basis vektor bebas linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis kisi v₁, ..., v_n ∈ Rⁿ bebas linier</li>
    <li>Matriks pembangkit B = [v₁ ... v_n]</li>
    <li>Contoh kisi heksagonal A₂ dan kisi tergeser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kisi Λ berperingkat penuh di Rⁿ adalah himpunan Λ = B·Zⁿ = {Σ a_i v_i | a_i ∈ Z} dengan B matriks n×n tak singular (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan vektor basis bebas linier (det B ≠ 0). 2. Bentuk semua kombinasi linier bulatnya. 3. Gambarkan beberapa sel jajaran genjang berdekatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi Λ dengan basis v₁ = (2, 1) dan v₂ = (1, 3) memuat (0, 0), (2, 1), (1, 3), (3, 4), (1, −2), dan seluruh kombinasi bulatnya. Latihan: periksa apakah (4, 7) dan (5, 5) anggota kisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kisi berperingkat penuh (rank = dimensi ruang Rⁿ).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan determinan kisi pada subbab C (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kombinasi linier real (subruang) alih-alih kombinasi linier bulat (kisi).</p>
  </details>
  <details>
  <summary><h3>C. Sel fundamental dan determinan kisi det(Λ)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan paralelepiped fundamental P dan membuktikan luas/volumenya tidak bergantung pada pilihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan paralelepiped fundamental P dan membuktikan luas/volumenya tidak bergantung pada pilihan basis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paralelepiped fundamental P = {Σ t_i v_i | 0 ≤ t_i < 1}</li>
    <li>Rumus det(Λ) = |det(B)|</li>
    <li>Invariansi terhadap transformasi unimodular U ∈ GL_n(Z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan kisi det(Λ) = |det(B)| sama dengan volume n-dimensi sel fundamental dan invarian atas perubahan basis (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun vektor basis sebagai kolom matriks B. 2. Hitung |det(B)|. 3. Pastikan jika B' = BU dengan |det U| = 1, maka |det B'| = |det B|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk v₁ = (2, 1), v₂ = (1, 3): det(Λ) = |2·3 − 1·1| = 5. Untuk basis lain w₁ = (3, 4), w₂ = (1, 3): |3·3 − 4·1| = 5 (identik!). Latihan: hitung det(Λ) untuk kisi dengan basis (3, 1) dan (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji kisi dengan determinan irasional secara analitik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Parameter kunci di dalam Teorema Minkowski Bab 5 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil tanda mutlak |det(B)| sehingga menghasilkan volume negatif.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi unimodular dan kesetaraan basis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dua himpunan vektor membangkitkan kisi yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan dua himpunan vektor membangkitkan kisi yang persis sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks unimodular: entri bulat Z dan det(U) = ±1</li>
    <li>Bukti: U⁻¹ tetap berentri bulat</li>
    <li>Operasi baris/kolom elementer bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua matriks basis B₁ dan B₂ membangkitkan kisi yang sama jika dan hanya jika B₂ = B₁U untuk suatu matriks unimodular U ∈ GL_n(Z) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung U = B₁⁻¹B₂. 2. Periksa seluruh entri U bilangan bulat. 3. Pastikan |det(U)| = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>v₁ = (3, 1) dan v₂ = (2, 1) membangkitkan seluruh Z² karena |3·1 − 1·2| = 1. Sebaliknya (2, 0) dan (0, 2) hanya membangkitkan subkisi berindeks 4. Latihan: uji apakah {(4, 1), (3, 1)} membentuk basis Z².</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus perubahan basis kisi berperingkat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat subkisi pada Bab 3 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira det(U) = 2 masih cukup untuk menjamin dua vektor membentuk basis kisi Z².</p>
  </details>
  <details>
  <summary><h3>E. Vektor primitif dan garis pandang dari titik asal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa titik kisi (a, b) ≠ (0, 0) terlihat langsung dari (0, 0) jika dan hanya jika gcd(a, b) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa titik kisi (a, b) ≠ (0, 0) terlihat langsung dari (0, 0) jika dan hanya jika gcd(a, b) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik kisi primitif: gcd(a₁, ..., a_n) = 1</li>
    <li>Ketiadaan titik kisi lain di ruas garis terbuka dari asal</li>
    <li>Kepadatan titik primitif di bidang = 6/π²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kisi v = (a, b) ∈ Z² \ {(0, 0)} disebut terlihat (visible) dari titik asal ⇔ gcd(a, b) = 1 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(|a|, |b|). 2. Jika d = 1, tak ada titik kisi antara (0, 0) dan (a, b). 3. Jika d > 1, titik (a/d, b/d) menghalangi garis pandang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik (3, 5) terlihat dari (0, 0) karena gcd(3, 5) = 1. Titik (6, 9) terhalang oleh (2, 3) dan (4, 6) karena gcd(6, 9) = 3. Latihan: daftar semua titik kisi terlihat di dalam persegi 1 ≤ x, y ≤ 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji pembuktian analitik kepadatan 6/π².</p>
  <h4>Keterkaitan</h4>
  <p>Penting saat mencari vektor kisi primitif terpendek di Bab 6 dan 17 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (a, b) terlihat hanya bila kedua koordinatnya bilangan prima.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mencacah titik kisi pada daerah sederhana</h2></summary>
<p><strong>Catatan:</strong> Menghitung secara eksak banyaknya titik kisi di dalam persegi panjang, segitiga siku, poligon kisi (Teorema Pick), dan lingkaran/elips kecil.</p>
  <details>
  <summary><h3>A. Pencacahan pada persegi panjang sejajar sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik kisi tertutup dan terbuka dalam [a, b] × [c, d].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung titik kisi tertutup dan terbuka dalam [a, b] × [c, d].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tertutup: (⌊b⌋ − ⌈a⌉ + 1)(⌊d⌋ − ⌈c⌉ + 1)</li>
    <li>Pemisahan titik dalam (interior) vs titik batas</li>
    <li>Perhatian pada koordinat ujung tak bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk selang tertutup bulat [x₁, x₂] × [y₁, y₂], banyak titik kisi tepat (x₂ − x₁ + 1)(y₂ − y₁ + 1) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bulatkan batas bawah ke atas (⌈a⌉) dan batas atas ke bawah (⌊b⌋). 2. Hitung panjang selang + 1 pada tiap sumbu. 3. Kalikan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam [0,5, 4,2] × [1, 3,8]: x ∈ {1, 2, 3, 4} (4 nilai) dan y ∈ {1, 2, 3} (3 nilai), total 12 titik kisi. Latihan: hitung titik kisi pada persegi terbuka (−2,5, 2,5) × (−1,5, 1,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk daerah miring gunakan Teorema Pick di subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan luas versus jumlah titik di Bab 7 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis b − a alih-alih b − a + 1 untuk banyak titik bulat inklusif.</p>
  </details>
  <details>
  <summary><h3>B. Pencacahan segitiga siku dan ruas garis diagonal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik kisi pada segitiga dengan titik sudut (0, 0), (a, 0), (0, b) dan titik pada sisi miringnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung titik kisi pada segitiga dengan titik sudut (0, 0), (a, 0), (0, b) dan titik pada sisi miringnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak titik kisi pada ruas garis (0, 0)–(a, b) = gcd(a, b) + 1</li>
    <li>Simetri pencerminan dalam persegi panjang a × b</li>
    <li>Rumus interior: ((a−1)(b−1) − gcd(a, b) + 1)/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas garis dari (0, 0) ke (a, b) (a, b ∈ Z) memuat tepat gcd(|a|, |b|) + 1 titik kisi termasuk kedua ujungnya (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total titik interior persegi panjang: (a−1)(b−1). 2. Kurangi titik interior diagonal: gcd(a, b) − 1. 3. Bagi dua karena simetri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga (0,0), (6,0), (0,4): gcd(6,4)=2; interior persegi = 5×3 = 15; interior diagonal = 1; interior segitiga = (15−1)/2 = 7 titik! Latihan: hitung titik kisi interior segitiga (0,0), (5,0), (0,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk titik sudut di Z².</p>
  <h4>Keterkaitan</h4>
  <p>Membantu membuktikan Hukum Resiprositas Kuadratik (titik kisi Eisenstein) di Rumpun 04 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi titik diagonal sebelum membagi dua.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Pick: L = I + B/2 − 1</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan menerapkan Teorema Pick untuk menghitung luas atau titik interior poligon sederhana bertitik sudut kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan Teorema Pick untuk menghitung luas atau titik interior poligon sederhana bertitik sudut kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi I = titik interior, B = titik batas</li>
    <li>Syarat mutlak: poligon sederhana (tidak berpotongan sendiri, tanpa lubang)</li>
    <li>Menghitung B tiap sisi memakai gcd(|Δx|, |Δy|)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap poligon sederhana bertitik sudut di Z², berlaku Luas = I + B/2 − 1 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung titik batas B = Σ gcd(|Δx_i|, |Δy_i|) atas semua sisi. 2. Hitung luas dengan rumus tali sepatu (shoelace). 3. Hitung I = Luas − B/2 + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Belah ketupat |x| + |y| ≤ 1 memiliki sudut (±1, 0), (0, ±1): B = 4, Luas = 2, sehingga I = 2 − 4/2 + 1 = 1 (yaitu titik asal!). Latihan: cari jumlah titik kisi interior segitiga (0,0), (4,1), (1,3) menggunakan Teorema Pick.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Pick TIDAK berlaku langsung di dimensi 3 (contoh tandingan: tetrahedron Reeve).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan klasik antara geometri dan aritmetika sebelum Bab 7 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Pick pada poligon yang titik sudutnya bukan bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>D. Pencacahan eksak titik kisi dalam lingkaran kecil x² + y² ≤ R²</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fungsi lingkaran Gauss G(R) = |{(x, y) ∈ Z² : x² + y² ≤ R²}| untuk R kecil memakai simetri kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fungsi lingkaran Gauss G(R) = |{(x, y) ∈ Z² : x² + y² ≤ R²}| untuk R kecil memakai simetri kuadran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan: 1 (asal) + 4R (sumbu) + 4·titik kuadran I</li>
    <li>Nilai awal: G(0)=1, G(1)=5, G(2)=13, G(3)=29, G(4)=49, G(5)=81</li>
    <li>Perbandingan dengan luas πR²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G(R) = 1 + 4R + 4 Σ_{x=1}^{R} ⌊√(R² − x²)⌋ untuk R ∈ Z⁺ (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung titik asal (1). 2. Tambahkan 4R titik di sumbu koordinat. 3. Untuk x = 1..R, hitung y maksimal = ⌊√(R² − x²)⌋ lalu kalikan 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R = 3: 1 + 12 + 4(⌊√8⌋ + ⌊√5⌋ + 0) = 13 + 4(2 + 2) = 29 titik (bandingkan π·3² ≈ 28,27). Latihan: hitung G(6) dengan rumus di atas dan bandingkan dengan π·36 ≈ 113,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran asimtotik galat E(R) = |G(R) − πR²| dibahas di Bab 7 dan 16.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung kajian kasus Bab 8 dan 18 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung titik di sumbu (x=0 atau y=0) dua kali saat mengalikan simetri kuadran dengan 4.</p>
  </details>
  <details>
  <summary><h3>E. Pencacahan menggunakan rumus penjumlahan irisan garis (slicing)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik kisi pada daerah cembung tak teratur dengan menjumlahkan jumlah titik pada tiap garis vertikal x = k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung titik kisi pada daerah cembung tak teratur dengan menjumlahkan jumlah titik pada tiap garis vertikal x = k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Irisan garis x = k pada rentang [x_min, x_max]</li>
    <li>Batas bawah/atas y sebagai fungsi dari k</li>
    <li>Keunggulan untuk daerah berbentuk parabola atau elips</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daerah D ⊂ R², |D ∩ Z²| = Σ_{k=⌈x_min⌉}^{⌊x_max⌋} |{y ∈ Z : (k, y) ∈ D}| (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang bilangan bulat x. 2. Untuk setiap k, hitung selang y yang memenuhi pertidaksamaan daerah. 3. Jumlahkan seluruh bilangan bulat y pada tiap irisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elips x²/4 + y²/1 ≤ 1: k=−2→{0}(1); k=−1→{0}(1); k=0→{−1,0,1}(3); k=1→{0}(1); k=2→{0}(1). Total = 7 titik kisi! Latihan: hitung titik kisi pada daerah y² ≤ 4 − x dengan x ≥ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya praktis manual untuk diameter kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang secara sistematis pada Bab 8 (elips) (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa titik ujung di mana √(...) bernilai tepat bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>F. Pencacahan titik kisi pada belah ketupat |x| + |y| ≤ r</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak bilangan kuadrat terpusat 2r² + 2r + 1 untuk titik kisi dalam norma ℓ₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus eksak bilangan kuadrat terpusat 2r² + 2r + 1 untuk titik kisi dalam norma ℓ₁.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>r = 0→1, r = 1→5, r = 2→13, r = 3→25</li>
    <li>Hubungan dengan deret 1 + 4(1 + 2 + ... + r)</li>
    <li>Perbandingan terhadap luas 2r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat r ≥ 0, |{(x, y) ∈ Z² : |x| + |y| ≤ r}| = 2r² + 2r + 1 (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lapisan ke-k (|x| + |y| = k) berisi tepat 4k titik untuk k ≥ 1. 2. Jumlahkan 1 + Σ_{k=1}^r 4k. 3. Sederhanakan menjadi 2r² + 2r + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 3: 2(9) + 2(3) + 1 = 25 titik (luas belah ketupat 2·9 = 18; selisih +7 berasal dari titik batas B = 4r = 12). Latihan: hitung banyak titik kisi pada |x| + |y| ≤ 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk r bilangan bulat tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 subbab A–D dengan bentuk ℓ₁ (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 2r² + 1 tanpa menambahkan suku batas 2r.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kisi dan keterbagian</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan subkisi berindeks m dengan kongruensi, keterbagian, ideal bilangan bulat aljabar, serta menentukan indeks [Zⁿ : Λ] = det(Λ).</p>
  <details>
  <summary><h3>A. Subkisi Λ ⊂ Zⁿ dan indeks [Zⁿ : Λ] = det(Λ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika Λ adalah subkisi dari Zⁿ, maka indeks grup [Zⁿ : Λ] tepat sama dengan determinan kisi det(Λ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika Λ adalah subkisi dari Zⁿ, maka indeks grup [Zⁿ : Λ] tepat sama dengan determinan kisi det(Λ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh subkisi genap (2Z)² berindeks 4</li>
    <li>Contoh subkisi x + y ≡ 0 (mod 3) berindeks 3</li>
    <li>Kaitan banyak titik Zⁿ dalam satu sel fundamental</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap subkisi berperingkat penuh Λ ⊂ Zⁿ, banyaknya kelas koset Zⁿ/Λ tepat sama dengan det(Λ) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan basis Λ. 2. Hitung indeks = |det(B)|. 3. Artinya setiap kotak fundamental berisi rata-rata tepat 1 titik Λ per det(Λ) titik Zⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Subkisi Λ = {(x, y) ∈ Z² : x ≡ 2y (mod 5)} memiliki basis (2, 1) dan (5, 0) dengan |det| = 5, tepat sesuai 5 kelas residu mod 5! Latihan: cari basis dan indeks subkisi {(x, y) ∈ Z² : 2x + 3y ≡ 0 (mod 7)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji bentuk normal Smith secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membuktikan Teorema Dua Kuadrat Fermat di Bab 6 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira indeks subkisi sama dengan hasil kali modulus dari dua kongruensi yang tidak independen.</p>
  </details>
  <details>
  <summary><h3>B. Keterbagian kisi sebagai syarat kongruensi simultan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem kongruensi linier homogen a_i x + b_i y ≡ 0 (mod m_i) sebagai subkisi di Z².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan sistem kongruensi linier homogen a_i x + b_i y ≡ 0 (mod m_i) sebagai subkisi di Z².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penutupan terhadap jumlah dan kelipatan bulat</li>
    <li>Perhitungan determinan via perkalian indeks</li>
    <li>Keterkaitan langsung dengan Bab 1–4 Buku 06–08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan solusi bulat dari sistem kongruensi linier homogen selalu membentuk subkisi Λ ⊂ Zⁿ (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua kongruensi homogen (ruas kanan 0). 2. Cek sifat subgrup. 3. Tentukan indeks subkisi dari orde bayangan peta Zⁿ → ⊕ Z/m_iZ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Solusi x ≡ y (mod 2) dan x ≡ −y (mod 3) membentuk subkisi berindeks 2×3 = 6 dengan basis (1, 5) dan (0, 6) (det = 6; cek: 1≡5 mod 2 dan 1≡−5 mod 3). Latihan: cari indeks dan basis subkisi x ≡ 2y (mod 5) dan y ≡ 0 (mod 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem non-homogen membentuk koset (geseran kisi), bukan subkisi melalui titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Rumpun 02 (kongruensi) ke Rumpun 07 (kisi) (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan solusi kongruensi tak homogen (misal x ≡ 1 mod 5) merupakan kisi (padahal tidak memuat (0, 0)).</p>
  </details>
  <details>
  <summary><h3>C. Kisi dan bilangan bulat aljabar kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan elemen O_{Q(√d)} (dari Buku 31) menjadi titik kisi di bidang R².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan elemen O_{Q(√d)} (dari Buku 31) menjadi titik kisi di bidang R².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus d < 0: a + b√−|d| ↦ (a, b√|d|)</li>
    <li>Kasus d > 0: a + b√d ↦ (a + b√d, a − b√d) (Minkowski embedding)</li>
    <li>Hubungan det(Λ) dengan akar diskriminan: det(Λ) = √|D| (d&gt;0) atau √|D|/2 (d&lt;0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melalui embedding Minkowski, gelanggang bilangan bulat O_{Q(√d)} membentuk kisi di R² dengan determinan √|D|/2 (untuk d < 0) atau √|D| (untuk d > 0) (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil basis integral {1, ω} dari Buku 31. 2. Hitung vektor citranya di R². 3. Hitung determinan matriks 2×2-nya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[i] (D = −4): basis (1, 0) dan (0, 1) → det = 1 = √4/2. Pada Z[√2] (D = 8): basis (1, 1) dan (√2, −√2) → det = |−2√2| = 2√2 = √8! Latihan: hitung det(Λ) untuk kisi Z[(1 + √−3)/2] di C ≅ R².</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perluasan kuadratik (derajat 2).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara utuh Buku 31 dan Buku 33 (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 ketika membandingkan luas embedding kompleks (real+imajiner) dengan nilai mutlak diskriminan.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Blichfeldt (fondasi pembuktian Minkowski)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap daerah S dengan volume > det(Λ) memuat dua titik berbeda yang selisihnya merupakan vektor kisi tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap daerah S dengan volume > det(Λ) memuat dua titik berbeda yang selisihnya merupakan vektor kisi tak nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan S oleh salinan sel fundamental P + v (v ∈ Λ)</li>
    <li>Penumpukan kembali ke dalam satu sel P memakai prinsip sarang merpati</li>
    <li>Hasil: ∃ x, y ∈ S (x ≠ y) sehingga x − y ∈ Λ \ {0}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S ⊂ Rⁿ terukur dengan vol(S) > det(Λ), maka terdapat dua titik berbeda x, y ∈ S sehingga x − y ∈ Λ \ {0} (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi S ke irisan-irisan S ∩ (P + v). 2. Geser setiap irisan kembali ke P dengan mengurangkan v. 3. Karena jumlah volumenya > vol(P), pasti ada dua titik bertumpuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z² (det = 1), setiap cakram berluas > 1 (misal jari-jari R > 1/√π ≈ 0,564) memuat dua titik yang selisihnya vektor bulat tak nol. Latihan: gunakan Blichfeldt untuk membuktikan setiap daerah luas 3,1 pada Z² memuat 4 titik berbeda yang seluruh selisih berpasangannya anggota Z².</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mensyaratkan cembung atau simetris (syarat itu dipakai pada Minkowski).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung membuktikan Teorema Minkowski di Bab 5 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x dan y sendiri merupakan titik kisi (padahal yang pasti titik kisi adalah selisihnya x − y).</p>
  </details>
  <details>
  <summary><h3>E. Prinsip sarang merpati kontinu pada kisi Zⁿ</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan Teorema Blichfeldt secara intuitif sebagai generalisasi kontinu dari prinsip sarang merpati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan Teorema Blichfeldt secara intuitif sebagai generalisasi kontinu dari prinsip sarang merpati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Versi diskrit: m + 1 merpati dalam m sarang</li>
    <li>Versi kontinu: total luas > luas kotak ⇒ ada tumpang tindih</li>
    <li>Penggunaan praktis untuk membatasi jarak titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan himpunan S bervolume > k·det(Λ) di Rⁿ menjamin minimal k + 1 titik berbeda di S yang seluruh selisih berpasangannya anggota Λ (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi volume S dengan det(Λ). 2. Ambil bilangan bulat k = ⌈vol(S)/det(Λ)⌉ − 1. 3. Simpulkan ada sedikitnya k + 1 titik dengan beda di Λ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z², sembarang daerah berluas 2,5 (> 2·1) pasti memiliki 3 titik berbeda p₁, p₂, p₃ yang seluruh selisih p_i − p_j merupakan titik kisi Z²! Latihan: berapa luas minimal agar selalu ada 5 titik yang selisihnya di kisi berdeterminan 3?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa ketidaksamaan volume.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun intuisi kuat menuju Bab 4–5 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira luas tepat sama dengan det(Λ) cukup (bila daerah terbuka bisa gagal — wajib > atau kompak).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gagasan himpunan simetris dan cembung</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan sifat simetris pusat dan kecembungan beserta pengecekannya pada kotak, belah ketupat, elips, dan oktagon.</p>
  <details>
  <summary><h3>A. Himpunan simetris pusat (centrally symmetric)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan S simetris pusat terhadap titik asal: jika x ∈ S maka −x ∈ S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan S simetris pusat terhadap titik asal: jika x ∈ S maka −x ∈ S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi S = −S</li>
    <li>Keharusan 0 ∈ S bila S juga cembung dan tak kosong</li>
    <li>Contoh simetris vs tak simetris (segitiga)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S ⊂ Rⁿ disebut simetris pusat jika −x ∈ S untuk setiap x ∈ S (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang vektor x ∈ S. 2. Substitusikan −x ke pertidaksamaan pendefinisi S. 3. Jika pertidaksamaan tetap terpenuhi, S simetris pusat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kotak |x| ≤ a, |y| ≤ b; belah ketupat |x| + |y| ≤ c; dan elips x²/a² + y²/b² ≤ 1 semuanya simetris pusat. Sebaliknya segitiga (0,0), (2,0), (0,2) TIDAK simetris pusat! Latihan: uji simetri pusat untuk daerah |x − 2y| ≤ 3 dan |x + y| ≤ 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Simetri terhadap titik selain asal memerlukan pergeseran koordinat dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Salah satu dari dua syarat geometris utama Teorema Minkowski (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simetri sumbu x saja sudah cukup untuk Minkowski.</p>
  </details>
  <details>
  <summary><h3>B. Himpunan cembung (convex set)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan sifat cembung: setiap ruas garis yang menghubungkan dua titik S berada seluruhnya di dalam S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan sifat cembung: setiap ruas garis yang menghubungkan dua titik S berada seluruhnya di dalam S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus t·x + (1−t)·y ∈ S untuk 0 ≤ t ≤ 1</li>
    <li>Irisan dua himpunan cembung selalu cembung</li>
    <li>Contoh tandingan non-cembung (cincin/bintang/huruf L)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S ⊂ Rⁿ disebut cembung jika ∀ x, y ∈ S dan ∀ t ∈ [0, 1], berlaku tx + (1 − t)y ∈ S (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah S merupakan irisan pertidaksamaan linier atau norm |·| ≤ c. 2. Bila ya, S otomatis cembung. 3. Bila tidak, cari dua titik yang titik tengahnya jatuh di luar S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran berlubang 1 ≤ x² + y² ≤ 4 simetris pusat namun TIDAK cembung (titik tengah (2, 0) dan (−2, 0) adalah (0, 0) yang berada di luar!). Latihan: buktikan bahwa himpunan |x| ≤ 2 atau |y| ≤ 2 (tanda tambah '+') tidak cembung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji analisis cembung lanjutan seperti konjugat Fenchel.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat kedua Teorema Minkowski di Bab 5 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai himpunan berbentuk salib (simetris tapi tak cembung) dalam Teorema Minkowski.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi simetris + cembung: sifat (x − y)/2 ∈ S</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lema kunci bahwa jika S simetris pusat dan cembung, maka x, y ∈ S ⇒ (x − y)/2 ∈ S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan lema kunci bahwa jika S simetris pusat dan cembung, maka x, y ∈ S ⇒ (x − y)/2 ∈ S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena y ∈ S dan simetris ⇒ −y ∈ S</li>
    <li>Karena x, −y ∈ S dan cembung ⇒ (1/2)x + (1/2)(−y) ∈ S</li>
    <li>Asal muasal faktor 2ⁿ dalam Teorema Minkowski!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S simetris pusat dan cembung, maka S/2 − S/2 = S (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari daerah K yang simetris dan cembung. 2. Skalakan menjadi S = (1/2)K (volumenya menjadi vol(K)/2ⁿ). 3. Terapkan Blichfeldt pada S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R², jika K adalah kotak [−a, a] × [−b, b] (luas 4ab), maka S = (1/2)K memiliki luas ab. Inilah alasan mengapa syarat volume Minkowski adalah vol(K) > 2²·det(Λ) = 4·det(Λ)! Latihan: hitung rasio volume K terhadap (1/2)K di dimensi n = 3 dan n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar langsung pembuktian Teorema Minkowski.</p>
  <h4>Keterkaitan</h4>
  <p>Jantung geometris Bab 5 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa faktor skala di dimensi n adalah 2ⁿ (bukan 2n!).</p>
  </details>
  <details>
  <summary><h3>D. Norma Minkowski dan bola satuan di Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Melihat himpunan cembung simetris kompak sebagai bola satuan dari suatu norma ||x||_K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat himpunan cembung simetris kompak sebagai bola satuan dari suatu norma ||x||_K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma ℓ₁ (belah ketupat), ℓ₂ (lingkaran/bola), ℓ_∞ (persegi/kubus)</li>
    <li>Perbandingan volume ketiganya di R²</li>
    <li>Mengukur ketajaman batas Minkowski</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R², bola satuan dengan norma ℓ_∞ memiliki luas 4, ℓ₂ berluas π ≈ 3,14, dan ℓ₁ berluas 2 (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih norma yang sesuai dengan bentuk pertidaksamaan soal. 2. Hitung luas/volume bola satuan radius r. 3. Selesaikan vol(B_r) > 2ⁿ det(Λ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B_r norma ℓ₁ (|x|+|y| ≤ r), luasnya 2r²; agar > 4, cukup r > √2 ≈ 1,414 (titik kisi terdekat (1, 0) berjarak 1). Latihan: hitung volume bola satuan ℓ₁ (oktahedron) di R³: |x|+|y|+|z| ≤ r (rumus 4r³/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk norma klasik ℓ₁, ℓ₂, ℓ_∞.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memilih bentuk daerah K paling tajam pada Bab 6 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira luas daerah |x| + |y| ≤ r adalah r² alih-alih 2r².</p>
  </details>
  <details>
  <summary><h3>E. Cek contoh tandingan: batas 2ⁿ det(Λ) bersifat tajam</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan kotak terbuka (−1, 1)ⁿ bahwa volume tepat sama dengan 2ⁿ tidak menjamin titik kisi tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan dengan kotak terbuka (−1, 1)ⁿ bahwa volume tepat sama dengan 2ⁿ tidak menjamin titik kisi tak nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kotak terbuka (−1, 1)² berluas 4 = 2²·1</li>
    <li>Hanya memuat satu titik kisi, yaitu (0, 0)</li>
    <li>Mengapa ketidaksamaan ketat '>' (atau tertutup kompak '≥') wajib</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan terbuka S, syarat vol(S) > 2ⁿ det(Λ) tidak dapat diganti menjadi ≥ (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil S = (−1, 1)ⁿ yang simetris pusat dan cembung. 2. Hitung volumenya: 2ⁿ = 2ⁿ det(Zⁿ). 3. Periksa tidak ada vektor bulat tak nol di dalam S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R², kotak terbuka (−1, 1) × (−1, 1) berluas tepat 4 namun tidak berisi satu pun titik kisi tak nol! Sebaliknya kotak tertutup [−1, 1]² (luas 4) memuat 8 titik kisi tak nol di batasnya. Latihan: berikan contoh tandingan terbuka serupa untuk kisi Λ dengan determinan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan himpunan terbuka vs kompak diulas formal pada Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah klaim keliru saat batas volume tepat sama dengan 2ⁿ det(Λ) (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis vol(K) ≥ 2ⁿ det(Λ) untuk himpunan terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Minkowski</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Teorema Tubuh Cembung Minkowski beserta varian kompak, varian titik ganda (k·2ⁿ), dan versi bentuk linier.</p>
  <details>
  <summary><h3>A. Pernyataan dan bukti lengkap Teorema Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap himpunan cembung simetris pusat K ⊂ Rⁿ dengan vol(K) > 2ⁿ det(Λ) memuat minimal satu titik kisi tak nol v ∈ Λ \ {0}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap himpunan cembung simetris pusat K ⊂ Rⁿ dengan vol(K) > 2ⁿ det(Λ) memuat minimal satu titik kisi tak nol v ∈ Λ \ {0}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: definisikan S = (1/2)K dengan vol(S) = vol(K)/2ⁿ > det(Λ)</li>
    <li>Langkah 2: terapkan Blichfeldt pada S untuk memperoleh x ≠ y dengan x − y ∈ Λ \ {0}</li>
    <li>Langkah 3: gunakan simetri &amp; kecembungan pada x − y = 2((x−y)/2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Minkowski: jika K ⊂ Rⁿ cembung, simetris pusat, dan vol(K) > 2ⁿ det(Λ), maka K ∩ (Λ \ {0}) ≠ ∅ (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan K cembung. 2. Pastikan K simetris pusat. 3. Hitung vol(K) dan buktikan > 2ⁿ det(Λ). 4. Simpulkan ada titik kisi tak nol v ∈ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z² (det = 1), cakram radius R = 1,2 memiliki luas π(1,44) ≈ 4,52 > 4, sehingga dijamin memuat titik kisi tak nol (benar: (±1, 0), (0, ±1)). Latihan: hitung radius minimal bola 3D di Z³ agar Minkowski menjamin titik kisi tak nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti tidak bersifat konstruktif (hanya menjamin eksistensi).</p>
  <h4>Keterkaitan</h4>
  <p>Teorema sentral seluruh Buku 33 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa Minkowski TIDAK memberi tahu cara menemukan titik kisinya secara langsung.</p>
  </details>
  <details>
  <summary><h3>B. Varian kompak: syarat vol(K) ≥ 2ⁿ det(Λ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bila K juga tertutup dan terbatas (kompak), ketidaksamaan ketat '>' dapat dilonggarkan menjadi '≥'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila K juga tertutup dan terbatas (kompak), ketidaksamaan ketat '>' dapat dilonggarkan menjadi '≥'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi dari luar oleh K_m = (1 + 1/m)K</li>
    <li>Tiap K_m memuat titik kisi tak nol v_m ∈ Λ</li>
    <li>Himpunan diskrit ∩ kompak bersifat hingga ⇒ v_m muncul berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K kompak, cembung, simetris pusat, dan vol(K) ≥ 2ⁿ det(Λ), maka K memuat minimal satu titik kisi tak nol (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Skalakan K menjadi (1 + 1/m)K dengan volume > 2ⁿ det(Λ). 2. Peroleh v_m ∈ (1 + 1/m)K ∩ (Λ \ {0}). 3. Karena semua v_m berada di dalam himpunan terbatas 2K ∩ Λ (hingga), ada satu titik v yang berada di semua K_m, sehingga v ∈ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kotak tertutup [−1, 1]² berluas 4 = 2²·1, sehingga varian kompak menjamin ada titik kisi tak nol (terdapat 8 titik di pinggirnya!). Latihan: terapkan varian kompak pada belah ketupat tertutup |x| + |y| ≤ √2 di Z².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila K tak terbatas atau tak tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna pada bukti Teorema Empat Kuadrat dan Dua Kuadrat di Bab 6 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan varian kompak pada pertidaksamaan ketat (seperti x² + y² < 4/π).</p>
  </details>
  <details>
  <summary><h3>C. Teorema titik kisi ganda: vol(K) > k·2ⁿ det(Λ)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Minkowski untuk menjamin minimal k pasang titik kisi tak nol ±v₁, ..., ±v_k di dalam K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas Minkowski untuk menjamin minimal k pasang titik kisi tak nol ±v₁, ..., ±v_k di dalam K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan Blichfeldt versi k + 1 titik bertumpuk</li>
    <li>Menghasilkan sedikitnya 2k titik kisi tak nol (berpasangan ±v)</li>
    <li>Ketidakpastian: titik-titik tersebut tidak dijamin bebas linier</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K cembung simetris pusat dengan vol(K) > k·2ⁿ det(Λ), maka K memuat sekurang-kurangnya k pasang titik kisi tak nol ±v_i (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Blichfeldt pada (1/2)K untuk memperoleh k+1 titik x₀, ..., x_k bertumpuk. 2. Urutkan dan ambil selisih x_j − x₀ ∈ Λ \ {0}. 3. Pastikan semua berpasangan ±.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z², lingkaran berjari-jari R = 2 memiliki luas 4π ≈ 12,57 > 3·4 = 12, sehingga dijamin memuat minimal 3 pasang (6) titik kisi tak nol (faktanya ada 12!). Latihan: berapa jari-jari minimal agar dijamin ada minimal 5 pasang titik kisi tak nol di Z²?</p>
  <h4>Batas Cakupan</h4>
  <p>Titik yang dihasilkan belum tentu membentuk basis kisi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menaksir jumlah titik kisi di Bab 7 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan k dengan 2 (k adalah jumlah PASANG ±v, total titik tak nolnya minimal 2k).</p>
  </details>
  <details>
  <summary><h3>D. Teorema Bentuk Linier Minkowski (Minkowski Linear Forms)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan Minkowski ke dalam sistem pertidaksamaan linier |L_i(x)| ≤ c_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan Minkowski ke dalam sistem pertidaksamaan linier |L_i(x)| ≤ c_i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem n bentuk linier L_i(x) = Σ a_{ij} x_j dengan D = |det(a_{ij})| > 0</li>
    <li>Syarat volume: Π c_i ≥ D (versi kompak) atau > D</li>
    <li>Menjamin solusi bulat x ∈ Zⁿ \ {0} dengan |L_i(x)| ≤ c_i</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |det(a_{ij})| = D dan c₁···c_n > D (dengan c_i > 0), maka ada x ∈ Zⁿ \ {0} sehingga |L_i(x)| < c_i untuk semua i = 1..n (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pandang kotak paralelepiped |L_i(x)| < c_i. 2. Hitung volumenya lewat perubahan variabel: 2ⁿ(c₁···c_n)/D. 3. Syarat > 2ⁿ tepat setara dengan c₁···c_n > D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem |x − √2·y| < 1/10 dan |y| < 11: D = 1, hasil kali c₁c₂ = 1,1 > 1 → dijamin ada (x, y) ≠ (0, 0) dengan |x − √2·y| < 0,1 dan |y| ≤ 10! (Contoh: (7, 5) memberi |7 − 5√2| ≈ 0,071). Latihan: uji syarat bentuk linier untuk |x − √3·y| < 0,05 dan |y| < 21.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dimensi 2 dan 3.</p>
  <h4>Keterkaitan</h4>
  <p>Alat utama aproksimasi Diophantine Bab 9 dan 17 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor 2ⁿ sehingga salah menuntut c₁···c_n > 2ⁿ D.</p>
  </details>
  <details>
  <summary><h3>E. Sekilas Teorema Pertama dan Kedua Minkowski (successive minima)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep λ₁ ≤ λ₂ ≤ ... ≤ λ_n (minimum berurutan) sebagai pengantar teori kisi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep λ₁ ≤ λ₂ ≤ ... ≤ λ_n (minimum berurutan) sebagai pengantar teori kisi modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>λ₁ = panjang vektor kisi tak nol terpendek</li>
    <li>Teorema II Minkowski: λ₁···λ_n vol(B) ≤ 2ⁿ det(Λ)</li>
    <li>Kegunaan dalam kriptografi berbasis kisi (pengantar singkat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimum berurutan λ₁ ≤ ... ≤ λ_n memenuhi λ₁ⁿ ≤ λ₁···λ_n ≤ 2ⁿ det(Λ) / vol(B) (Cassels, 2012, Bab VIII).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami λ₁ sebagai faktor pengali terkecil sehingga λ₁K memuat 1 titik kisi tak nol. 2. λ_k adalah faktor terkecil sehingga λ_k K memuat k vektor kisi bebas linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kisi Z² dan bola ℓ₂: λ₁ = λ₂ = 1, hasil kali λ₁λ₂ = 1 ≤ 4/π ≈ 1,273! Latihan: hitung λ₁ dan λ₂ untuk kisi Λ dengan basis (2, 0) dan (1, √3) terhadap lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian Teorema II Minkowski di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi gambaran umum posisi Minkowski dalam riset matematika modern (Cassels, 2012, Bab VIII).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira vektor kisi kedua terpendek selalu bebas linier dari vektor pertama (harus mengecualikan kelipatan skalar ±k·v₁).</p>
  </details>
  <details>
  <summary><h3>F. Bukti Minkowski untuk dimensi 1 sebagai pemeriksaan dasar</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kebenaran dan ketajaman Teorema Minkowski pada kasus paling sederhana n = 1 (garis bilangan R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran dan ketajaman Teorema Minkowski pada kasus paling sederhana n = 1 (garis bilangan R).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan cembung simetris pusat di R adalah interval [−r, r] (atau (−r, r))</li>
    <li>Kisi penuh di R adalah dZ (det = d)</li>
    <li>Syarat panjang 2r > 2d ⇔ r > d (atau r ≥ d untuk kompak)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dimensi 1, interval [−r, r] dengan panjang 2r ≥ 2d memuat titik kisi tak nol ±d ∈ dZ (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis interval simetris (−r, r) berpanjang 2r. 2. Bandingkan dengan 2¹·d = 2d. 3. Simpulkan r > d sehingga d ∈ (−r, r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 5, interval terbuka (−5, 5) berpanjang tepat 10 memuat 0 saja (gagal!), sedangkan (−5,1, 5,1) berpanjang 10,2 > 10 memuat ±5. Latihan: jelaskan mengapa batas ini tepat sejalan dengan contoh tandingan Bab 4.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ilustratif dimensi n = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca pemula memverifikasi intuisi Teorema Minkowski Bab 5.A (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang interval (−r, r) adalah r alih-alih 2r.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menerapkan teorema Minkowski</h2></summary>
<p><strong>Catatan:</strong> Memperagakan bukti klasik nan elegan dari Teorema Minkowski: Teorema Dua Kuadrat Fermat, Teorema Empat Kuadrat Lagrange, dan batas diskriminan lapangan kuadrat.</p>
  <details>
  <summary><h3>A. Bukti Teorema Dua Kuadrat Fermat menggunakan Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap prima p ≡ 1 (mod 4) dapat ditulis sebagai p = x² + y² dengan bantuan kisi dan cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap prima p ≡ 1 (mod 4) dapat ditulis sebagai p = x² + y² dengan bantuan kisi dan cakram.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksistensi u dengan u² ≡ −1 (mod p) karena p ≡ 1 (mod 4)</li>
    <li>Subkisi Λ = {(a, b) ∈ Z² : b ≡ ua (mod p)} dengan det(Λ) = p</li>
    <li>Cakram x² + y² < 2p berluas 2πp > 4p ⇒ ada titik kisi tak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 0 < a² + b² < 2p dan a² + b² ≡ a²(1 + u²) ≡ 0 (mod p), maka pasti a² + b² = p (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari u sehingga u² ≡ −1 (mod p). 2. Bentuk subkisi Λ berindeks p. 3. Terapkan Minkowski pada cakram radius √(2p) (luas 2πp ≈ 6,28p > 4p). 4. Dapatkan 0 < a² + b² < 2p kelipatan p ⇒ tepat p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 13: pilih u = 5 (25 ≡ −1 mod 13). Subkisi {(a, b) : b ≡ 5a mod 13} memuat (3, 2) karena 2 ≡ 15 (mod 13), dan 3² + 2² = 13 < 26! Latihan: cari titik kisi (a, b) bernorma p untuk p = 17 (u = 4) dan p = 29 (u = 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Minkowski membuktikan eksistensi; mencari pasangan spesifik tetap memakai reduksi kisi/Cornacchia.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak aplikasi 2D langsung dari Bab 3 dan Bab 5 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil cakram radius √p (luas πp < 4p) yang gagal memenuhi syarat volume Minkowski.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Teorema Empat Kuadrat Lagrange dengan kisi 4D</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap bilangan asli N merupakan jumlah empat kuadrat bulat x² + y² + z² + w² = N melalui bola 4D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap bilangan asli N merupakan jumlah empat kuadrat bulat x² + y² + z² + w² = N melalui bola 4D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi cukup ke prima ganjil p (berkat identitas Euler 4-kuadrat)</li>
    <li>Eksistensi u, v sehingga u² + v² + 1 ≡ 0 (mod p) (pigeonhole)</li>
    <li>Kisi 4D berdeterminan p² dan bola 4D radius √(2p) bervolume 2π²p² > 16p²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume bola 4D berjari-jari R adalah (π²/2)R⁴; untuk R = √(2p), volumenya 2π²p² ≈ 19,74p² > 2⁴p² = 16p² (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun subkisi Λ ⊂ Z⁴ berindeks p² dari kongruensi c ≡ ua + vb dan d ≡ va − ub (mod p). 2. Cek bahwa a²+b²+c²+d² ≡ 0 (mod p). 3. Terapkan Minkowski dengan R = √(2p) untuk mendapat 0 < a²+b²+c²+d² < 2p ⇒ tepat p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi konstanta: π²/2 × (2p)² = 2π²p² ≈ 19,739 p² > 16 p²! Untuk p = 7: u = 2, v = 1 → 4+1+1=6; pakai u = 2, v = 3 → 4+9+1=14≡0 (mod 7)! Solusinya: 7 = 2² + 1² + 1² + 1². Latihan: cari pasangan (u, v) dengan u² + v² + 1 ≡ 0 (mod 11) dan (mod 13).</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas Euler 4-kuadrat diasumsikan untuk merangkai kasus komposit.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan luar biasa Minkowski di dimensi 4 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengingat volume bola 4D (memakai 4/3 π R³ alih-alih (π²/2)R⁴).</p>
  </details>
  <details>
  <summary><h3>C. Mencari bilangan bulat aljabar bernorma kecil di O_{Q(√d)}</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Minkowski untuk menjamin setiap ideal I ≠ 0 pada O_{Q(√d)} memuat elemen tak nol α dengan |N(α)| ≤ M_K · N(I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan Minkowski untuk menjamin setiap ideal I ≠ 0 pada O_{Q(√d)} memuat elemen tak nol α dengan |N(α)| ≤ M_K · N(I).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas Minkowski untuk d < 0: M_K = (2/π)√|D|</li>
    <li>Batas Minkowski untuk d > 0: M_K = (1/2)√D</li>
    <li>Bukti langsung semua lapangan dengan M_K < 2 adalah PID/UFD (misal d = −1, −2, −3, −7)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas ideal O_{Q(√d)} memuat ideal berjarak norma ≤ M_K (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung diskriminan D dari Buku 31. 2. Hitung batas M_K = (2/π)√|D| (untuk d < 0) atau (1/2)√D (untuk d > 0). 3. Jika ⌊M_K⌋ = 1, simpulkan seketika bilangan kelas h_K = 1 (UFD!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek d = −7 (D = −7): M_K = (2/π)√7 ≈ 1,68 < 2 ⇒ h = 1 (UFD!). Cek d = −5 (D = −20): M_K = (2/π)√20 ≈ 2,85 ⇒ cukup cek ideal norma 2! Latihan: hitung batas Minkowski untuk d = −11 (D = −11) dan d = 5 (D = 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum rumus untuk lapangan derajat 2 (n = 2).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara tuntas Buku 31 (status UFD) dengan Teorema Minkowski (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus (2/π)√|D| untuk lapangan kuadrat real d > 0 (seharusnya (1/2)√D).</p>
  </details>
  <details>
  <summary><h3>D. Penerapan pada eksistensi vektor kisi pendek di R² (algoritma Gauss)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan batas Minkowski ||v|| ≤ √(4/π · det Λ) dengan prosedur pengurangan vektor ala Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan batas Minkowski ||v|| ≤ √(4/π · det Λ) dengan prosedur pengurangan vektor ala Gauss.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dua vektor basis u, v dengan ||u|| ≤ ||v||</li>
    <li>Langkah proyeksi: kurangkan q·u dengan q = round(⟨u, v⟩ / ||u||²)</li>
    <li>Jaminan terminasi menghasilkan sudut 60°–120°</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi kisi Gauss di R² menemukan vektor kisi tak nol terpendek dalam waktu polinomial (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika ||v|| < ||u||, tukar keduanya. 2. Hitung q = round(⟨u, v⟩ / ||u||²). 3. Ganti v ← v − qu. 4. Berhenti saat q = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mulai dari basis u = (11, 4), v = (6, 2) (det = 2): q = round((66+8)/137) = 1 → v' = (−5, −2); tukar → u = (−5, −2), v = (11, 4); q = round((−55−8)/29) = −2 → v' = (1, 0)! Vektor terpendeknya (1, 0). Latihan: jalankan reduksi Gauss pada basis (7, 5) dan (4, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk dimensi tinggi diperlukan algoritma LLL (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat non-konstruktif Minkowski dengan alat konstruktif 2D (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan floor ⌊·⌋ alih-alih round saat menghitung q sehingga konvergensi melambat.</p>
  </details>
  <details>
  <summary><h3>E. Bukti Teorema Minkowski tentang diskriminan |D| > 1</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa tidak ada lapangan bilangan berderajat n ≥ 2 yang tidak bercabang di semua prima (|D_K| > 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa tidak ada lapangan bilangan berderajat n ≥ 2 yang tidak bercabang di semua prima (|D_K| > 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum batas Minkowski M_K = (n!/nⁿ)(4/π)^{r₂}√|D|</li>
    <li>Karena norma ideal integral ≥ 1, wajib M_K ≥ 1</li>
    <li>Akibat: |D| ≥ (nⁿ/n!)² (π/4)^{2r₂} > 1 untuk semua n ≥ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lapangan bilangan aljabar K ≠ Q memiliki diskriminan |D_K| > 1 (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil ideal K = O_K sehingga N(I) = 1. 2. Terapkan syarat batas Minkowski ≥ 1. 3. Kuadratkan kedua ruas untuk memperoleh batas bawah |D_K|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2, r₂ = 1 (imajiner): |D| ≥ (4/2)²(π/4)² = π²/4 ≈ 2,47 ⇒ |D| ≥ 3 (tercapai tepat di Q(√−3) dengan D = −3!). Untuk n = 2, r₂ = 0 (real): |D| ≥ 4 (tercapai di Q(√5) dengan D = 5). Latihan: hitung batas bawah Minkowski untuk |D| pada lapangan kubik real total (n=3, r₂=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti tidak diuraikan penuh untuk n umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi teoretis utama Minkowski (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan faktor r₁ (bukan r₂) pada pangkat (4/π).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Hubungan luas dan banyak titik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis hubungan antara jumlah titik kisi |D ∩ Z²| dan luas Area(D) beserta batas galatnya melalui kotak satuan dan analisis batas (keliling).</p>
  <details>
  <summary><h3>A. Pendekatan kotak satuan berpusat di titik kisi</h3></summary>
  <p><strong>Catatan:</strong> Memasangkan setiap titik kisi p ∈ Z² dengan persegi satuan Q_p = p + [−1/2, 1/2)² berluas 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasangkan setiap titik kisi p ∈ Z² dengan persegi satuan Q_p = p + [−1/2, 1/2)² berluas 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh kotak Q_p saling lepas dan melingkupi bidang R²</li>
    <li>Daerah yang tercover ≈ daerah D</li>
    <li>Selisih hanya terjadi di sepanjang kurva batas ∂D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika daerah D dibungkus dalam perluasan D₊ dan mencakup penyusutan D₋ sejauh δ = √2/2, maka Area(D₋) ≤ |D ∩ Z²| ≤ Area(D₊) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan tiap titik kisi dengan kotak satuan seluas 1. 2. Tandai kotak yang seluruhnya di dalam D dan yang menyentuh batas ∂D. 3. Luas gabungan kotak tepat sama dengan banyak titik kisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lingkaran radius R: semua titik dengan jarak ≤ R − 1/√2 pasti tercover, dan kotak dari titik dalam D pasti berada di dalam radius R + 1/√2, sehingga π(R − 1/√2)² ≤ G(R) ≤ π(R + 1/√2)². Latihan: hitung batas bawah dan atas untuk R = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus dimensi 2 dengan kisi Z².</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara rigor mengapa |D ∩ Z²| ≈ Area(D) (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung keliling lingkaran sebagai pengganti luas saat menaksir titik dalam.</p>
  </details>
  <details>
  <summary><h3>B. Teorema galat O(Keliling) untuk daerah cembung berbatas mulus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas klasik ||D ∩ Z²| − Area(D)| ≤ c · Keliling(D) + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas klasik ||D ∩ Z²| − Area(D)| ≤ c · Keliling(D) + 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pita batas sekitar ∂D sebesar √2</li>
    <li>Banyak kotak yang memotong kurva berbanding lurus dengan panjang kurva</li>
    <li>Konsekuensi saat daerah diperbesar skala t: |tD ∩ Z²| = t² Area(D) + O(t)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daerah kompak cembung D ⊂ R², selisih |tD ∩ Z²| − t²Area(D) bertumbuh paling cepat seperti O(t·Keliling(D)) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas daerah asal Area(D) dan keliling L(D). 2. Pada skala t, luas tumbuh kuadratik (t²) sedangkan galat batas tumbuh linier (t). 3. Galat relatif menuju 0 sebagai O(1/t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lingkaran radius R: G(R) = πR² + O(R). Cek R = 10: π·100 ≈ 314,16 vs eksak G(10) = 317 (galat hanya +2,84, jauh di bawah 2πR ≈ 62,8!). Latihan: bandingkan G(R) dan πR² untuk R = 4 (49 vs 50,27) dan R = 5 (81 vs 78,54).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah galat optimal Gauss Circle Problem (O(R^{1/2+ε})) merupakan masalah terbuka terkenal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.D ke penaksiran Bab 16 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira galat absolut |G(R) − πR²| selalu menuju 0 saat R membesar (faktanya galat absolutnya membesar tanpa batas!).</p>
  </details>
  <details>
  <summary><h3>C. Generalisasi untuk kisi Λ: |D ∩ Λ| ≈ Area(D) / det(Λ)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kepadatan titik kisi dari 1 menjadi 1 / det(Λ) saat bekerja dengan kisi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan kepadatan titik kisi dari 1 menjadi 1 / det(Λ) saat bekerja dengan kisi umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan kisi ρ(Λ) = 1 / det(Λ)</li>
    <li>Contoh kisi heksagonal A₂ (lebih rapat daripada kisi persegi pada jarak minimum sama)</li>
    <li>Penskalaan luas oleh faktor determinan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kisi penuh Λ ⊂ Rⁿ dan daerah cembung D yang diskalakan oleh t, berlaku lim_{t→∞} |tD ∩ Λ| / vol(tD) = 1 / det(Λ) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume daerah D. 2. Hitung determinan kisi det(Λ). 3. Taksir banyak titik dengan vol(D) / det(Λ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi A₂ dengan jarak minimum 1 memiliki basis (1, 0) dan (1/2, √3/2), determinannya √3/2 ≈ 0,866. Jadi di daerah luas 100 terdapat sekitar 100/0,866 ≈ 115 titik kisi (lebih rapat daripada Z² yang hanya ≈ 100!). Latihan: taksir banyak titik kisi det = 5 di dalam persegi 20 × 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas densitas pengepakan bola dimensi 8 dan 24 (Viazovska).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.C dengan penaksiran praktis Bab 16 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan Area(D) dengan det(Λ) alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>D. Teorema titik interior oleh Steinhaus / Nosarzewska</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan batas eksplisit tanpa konstanta tak diketahui: untuk daerah cembung kompak D ⊂ R², |D ∩ Z²| ≥ Area(D) − (1/2)Keliling(D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan batas eksplisit tanpa konstanta tak diketahui: untuk daerah cembung kompak D ⊂ R², |D ∩ Z²| ≥ Area(D) − (1/2)Keliling(D).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tajam Nosarzewska: Area(D) − L/2 ≤ |D ∩ Z²| ≤ Area(D) + L/2 + 1</li>
    <li>Verifikasi pada persegi a × b</li>
    <li>Verifikasi pada lingkaran radius R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap himpunan kompak cembung D ⊂ R² dengan luas A dan keliling L, berlaku A − L/2 ≤ |D ∩ Z²| ≤ A + L/2 + 1 (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A dan L. 2. Hitung interval [A − L/2, A + L/2 + 1]. 3. Pastikan cacah titik kisi eksak jatuh tepat di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lingkaran R = 3: A ≈ 28,27, L ≈ 18,85 → interval [18,85, 38,70]. Nilai eksak G(3) = 29 jatuh tepat di tengah! Latihan: uji ketaksamaan Nosarzewska untuk persegi tertutup [0, 3] × [0, 4] (A=12, L=14, eksak=20).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk dimensi 2 dan kisi Z².</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jaminan angka pasti untuk Bab 16 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +1 pada batas atas sehingga persegi 3×4 (A+L/2 = 19 vs eksak 20!) melampaui batas.</p>
  </details>
  <details>
  <summary><h3>E. Kasus ekstrem: daerah sangat tipis dan panjang (jarum)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa daerah berluas sangat besar tetap bisa memiliki nol titik kisi bila kelilingnya jauh lebih besar dari luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa daerah berluas sangat besar tetap bisa memiliki nol titik kisi bila kelilingnya jauh lebih besar dari luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh strip tipis [0,1, 0,9] × [0, 1000] dengan luas 800 tetapi 0 titik kisi!</li>
    <li>Mengapa Minkowski mensyaratkan simetri pusat</li>
    <li>Pelajaran: rasio A / L menentukan akurasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas besar tidak menjamin eksistensi titik kisi jika tidak ada simetri pusat terhadap titik kisi atau batasan keliling (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk persegi panjang di antara dua garis kisi paralel y = 0 dan y = 1. 2. Perpanjang sumbu x tanpa batas. 3. Amati luas → ∞ sedangkan |D ∩ Z²| = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persegi panjang (0, 1000) × (0,1, 0,9) memiliki luas 800 tetapi memuat nol titik kisi! Sebaliknya bila digeser ke pusat asal (−500, 500) × (−0,4, 0,4), Minkowski berlaku dan memuat 999 titik kisi pada sumbu y = 0! Latihan: berikan contoh daerah cembung simetris pusat di R² yang panjang dan tipis namun tetap memuat titik kisi tak nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada intuisi kegagalan bila syarat simetri dilepas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat alasan setiap hipotesis Minkowski di Bab 5 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan "karena luas > 4 maka pasti ada titik kisi" tanpa memeriksa apakah daerahnya simetris pusat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kisi pada daerah elips</h2></summary>
<p><strong>Catatan:</strong> Mengkaji pencacahan, simetri, transformasi linier ke lingkaran, dan titik kisi ekstrem pada daerah elips ax² + bxy + cy² ≤ M.</p>
  <details>
  <summary><h3>A. Elips standar x²/a² + y²/b² ≤ 1 dan luas πab</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan bentuk elips baku dengan pemetaan linier dari lingkaran satuan dan rumus luas πab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan bentuk elips baku dengan pemetaan linier dari lingkaran satuan dan rumus luas πab.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas elips = πab</li>
    <li>Syarat Minkowski untuk elips standar: πab > 4 (atau ≥ 4 untuk kompak)</li>
    <li>Simetri 4-kuadran di sumbu koordinat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk elips standar E(a, b) = {(x, y) : x²/a² + y²/b² ≤ 1}, berlaku |E(a, b) ∩ Z²| = πab + O(a + b) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi semi-sumbu a dan b. 2. Cek titik sumbu: 1 + 2⌊a⌋ + 2⌊b⌋. 3. Tambahkan 4 kali titik kuadran I: 4 Σ_{x=1}^{⌊a⌋} ⌊b√(1 − x²/a²)⌋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 3, b = 2 (luas 6π ≈ 18,85): sumbu = 1 + 6 + 4 = 11. Kuadran I: x=1 → y=1 (⌊2√8/3⌋=1); x=2 → y=1 (⌊2√5/3⌋=1); x=3 → 0. Total = 11 + 4(2) = 19 titik kisi (verifikasi batas: pada x=2, y=1 berlaku 4/9 + 1/4 = 25/36 ≤ 1; pada x=1, y=2 berlaku 1/9 + 1 > 1). Latihan: hitung titik kisi eksak E(4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Elips miring dengan suku xy dibahas di subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjadi pondasi kajian kasus Bab 18 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan 4 pada titik-titik yang terletak tepat di sumbu x atau y.</p>
  </details>
  <details>
  <summary><h3>B. Elips miring dari bentuk kuadrat definit positif Q(x, y) = ax² + bxy + cy² ≤ M</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bentuk kuadrat definit positif ke jumlah dua kuadrat lewat kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah bentuk kuadrat definit positif ke jumlah dua kuadrat lewat kuadrat sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat definit positif: a > 0 dan diskriminan Δ = b² − 4ac < 0</li>
    <li>Luas elips: 2πM / √|Δ|</li>
    <li>Penerapan langsung Minkowski: 2πM / √|Δ| > 4 ⇒ M > (2/π)√|Δ|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bentuk definit positif Q(x, y) = ax² + bxy + cy², luas daerah Q(x, y) ≤ M tepat sama dengan 2πM / √(4ac − b²) (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek a > 0 dan D = 4ac − b² > 0. 2. Lengkapi kuadrat: Q = a(x + (b/2a)y)² + (D/(4a))y². 3. Hitung luas elips = π·√(M/a)·√(4aM/D) = 2πM/√D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(x, y) = 2x² + 2xy + 3y² ≤ 10: D = 24 − 4 = 20, sehingga luas = 20π/√20 = 2π√5 ≈ 14,05. Latihan: hitung luas elips 3x² − 2xy + 5y² ≤ 14 dan taksir banyak titik kisinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk indefinit (hiperbola) memiliki luas tak hingga sehingga tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat langsung materi bentuk kuadrat dari Rumpun 04–05 (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 di pembilang rumus luas elips (menulis πM/√|Δ| alih-alih 2πM/√|Δ|).</p>
  </details>
  <details>
  <summary><h3>C. Mencari nilai minimum tak nol Q(x, y) lewat Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas klasik Hermite γ₂ = 2/√3 (dan versi Minkowski 2/π) untuk minimum bentuk kuadrat definit positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas klasik Hermite γ₂ = 2/√3 (dan versi Minkowski 2/π) untuk minimum bentuk kuadrat definit positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas Minkowski: min Q(x, y) ≤ (2/π)√|Δ| ≈ 0,637√|Δ|</li>
    <li>Batas tajam Hermite (kisi heksagonal): min Q(x, y) ≤ √(|Δ|/3) ≈ 0,577√|Δ|</li>
    <li>Contoh optimal: Q(x, y) = x² + xy + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bentuk kuadrat definit positif biner ax² + bxy + cy² memiliki solusi bulat (x, y) ≠ (0, 0) dengan Q(x, y) ≤ (2/π)√(4ac − b²) (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung D = 4ac − b². 2. Hitung batas atas M = ⌊(2/π)√D⌋. 3. Uji nilai-nilai kecil (x, y) hingga menemukan Q(x, y) ≤ M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Q(x, y) = x² + xy + y² (D = 3): batas Minkowski memberi min ≤ (2/π)√3 ≈ 1,10 ⇒ min ≤ 1! Tercapai di (1, 0) dengan Q = 1. Latihan: hitung batas minimum Minkowski untuk Q(x, y) = 2x² + 2xy + 5y² (D = 36) dan temukan titik minimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta Hermite dimensi tinggi (n ≥ 9) merupakan masalah terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi cantik gabungan Bab 5 dan Bab 8.B (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik (0, 0) dihitung sebagai nilai minimum.</p>
  </details>
  <details>
  <summary><h3>D. Simetri dan perubahan sumbu (rotasi) pada elips</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa titik kisi pada elips miring TIDAK lagi memiliki simetri 4-lipat, melainkan hanya simetri pusat (x, y) ↔ (−x, −y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa titik kisi pada elips miring TIDAK lagi memiliki simetri 4-lipat, melainkan hanya simetri pusat (x, y) ↔ (−x, −y).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya simetri cermin terhadap sumbu x dan y saat b ≠ 0</li>
    <li>Keharusan memeriksa kuadran I &amp; II secara terpisah (lalu gandakan ×2 untuk III &amp; IV)</li>
    <li>Pengecekan batas y_max = √(4aM / D)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elips miring dengan b ≠ 0 selalu memiliki simetri 2-lipat (x, y) ↔ (−x, −y), sehingga titik tak nol selalu berjumlah genap (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas |y| ≤ √(4aM / D). 2. Untuk y = 0, hitung selang x (genap − 1 + asal). 3. Untuk tiap y > 0, selesaikan pertidaksamaan kuadrat terhadap x lalu kalikan hasilnya dengan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Q(x, y) = 2x² + 2xy + 3y² ≤ 6 (D = 20): y_max = √(48/20) ≈ 1,55 → y ∈ {0, 1}. Untuk y = 0: 2x² ≤ 6 ⇒ x ∈ {−1,0,1} (3 titik). Untuk y = 1: 2x² + 2x − 3 ≤ 0 ⇒ x ∈ [−1,82, 0,82] ⇒ x ∈ {−1, 0} (2 titik). Total = 3 + 2(2) = 7 titik kisi! Latihan: hitung titik kisi pada x² + xy + y² ≤ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada elips 2D.</p>
  <h4>Keterkaitan</h4>
  <p>Teknik praktis utama untuk menyelesaikan soal Bab 13 dan 18 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya kuadran I lalu mengalikan 4 pada elips miring.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi elips ke kisi heksagonal pada x² + xy + y² ≤ M</h3></summary>
  <p><strong>Catatan:</strong> Melihat bentuk Q(x, y) = x² + xy + y² sebagai jarak kuadrat pada kisi heksagonal A₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat bentuk Q(x, y) = x² + xy + y² sebagai jarak kuadrat pada kisi heksagonal A₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan (x, y) ↦ (x + y/2, y√3/2)</li>
    <li>Simetri 6-lipat kisi heksagonal (sama dengan unit Z[ω] Buku 31!)</li>
    <li>Jumlah titik kisi selalu ≡ 1 (mod 6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi bulat x² + xy + y² ≤ M tepat bersesuaian dengan elemen bilangan bulat Eisenstein Z[ω] bernorma ≤ M (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang x² + xy + y² = N(x + yω). 2. Gunakan sifat 6 unit Z[ω] untuk membagi pencarian menjadi 6 sektor. 3. Hitung titik di satu sektor lalu kalikan 6 + 1 (titik asal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M = 4: solusi tak nol bernorma 1 (6 buah), norma 3 (6 buah: seperti (1, 1) dan asosiasinya), norma 4 (6 buah: (±2, 0) dst). Total = 1 + 6 + 6 + 6 = 19 titik! Latihan: hitung banyak titik kisi x² + xy + y² ≤ 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus bentuk Eisenstein.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara memukau Bab 4–5 Buku 31 dengan Bab 8 Buku 33 (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan norma 3 saat mencacah titik di dalam lingkaran M = 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi pada aproksimasi bilangan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan Teorema Bentuk Linier Minkowski dan prinsip sarang merpati untuk membuktikan hasil aproksimasi rasional terhadap bilangan irasional dan simultan.</p>
  <details>
  <summary><h3>A. Aproksimasi Dirichlet |α − p/q| < 1/q² via Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap α ∈ R dan Q ≥ 1, terdapat bulat p, q dengan 1 ≤ q ≤ Q dan |qα − p| < 1/Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap α ∈ R dan Q ≥ 1, terdapat bulat p, q dengan 1 ≤ q ≤ Q dan |qα − p| < 1/Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paralelepiped |qα − p| < 1/Q dan |q| < Q + ε</li>
    <li>Luas = 4(1 + ε/Q) > 4</li>
    <li>Implikasi langsung: |α − p/q| < 1/(qQ) ≤ 1/q²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan irasional α, terdapat tak hingga banyak pecahan p/q (gcd(p, q) = 1) sehingga |α − p/q| < 1/q² (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk sistem linier L₁ = qα − p, L₂ = q (D = 1). 2. Tetapkan c₁ = 1/Q dan c₂ = Q + ε. 3. Karena c₁c₂ > 1, Minkowski menjamin solusi tak nol (p, q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = √2 ≈ 1,4142 dan Q = 5: Minkowski menjamin ada 1 ≤ q ≤ 5 dengan |q√2 − p| < 0,2. Solusinya adalah p/q = 7/5 = 1,400 (|5√2 − 7| ≈ 0,071 < 0,2!). Latihan: cari pecahan p/q untuk α = π dengan Q = 8 (petunjuk: 22/7).</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian pecahan terbaik secara algoritmik memakai pecahan lanjut (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan klasik menuju Bab 17 (Dirichlet) (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan q ≠ 0 (bila q = 0 maka |p| < 1/Q ≤ 1 memaksa p = 0, kontradiksi dengan (p, q) ≠ (0, 0)).</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi simultan dua bilangan irasional α, β</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk sembarang α, β ∈ R dan Q ≥ 1, ada bulat q, p₁, p₂ dengan 1 ≤ q ≤ Q² sehingga |qα − p₁| < 1/Q dan |qβ − p₂| < 1/Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk sembarang α, β ∈ R dan Q ≥ 1, ada bulat q, p₁, p₂ dengan 1 ≤ q ≤ Q² sehingga |qα − p₁| < 1/Q dan |qβ − p₂| < 1/Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan Minkowski di R³ (kisi Z³)</li>
    <li>Sistem 3 bentuk linier: |qα − p₁| < 1/Q, |qβ − p₂| < 1/Q, |q| ≤ Q²</li>
    <li>Hasil kali c₁c₂c₃ = 1/Q · 1/Q · Q² = 1 ≥ D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap α, β ∈ R, terdapat tak hingga banyak bilangan asli q sehingga max(|α − p₁/q|, |β − p₂/q|) < q^{−3/2} (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Teorema Bentuk Linier Minkowski di dimensi 3. 2. Pastikan c₁c₂c₃ ≥ 1. 3. Ambil q > 0 (ganti tanda seluruh vektor bila q < 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan α = √2 dan β = √3 pada Q = 2 (q ≤ 4): periksa q = 2 → 2√2 ≈ 2,83 (p₁=3, galat 0,17 < 0,5), 2√3 ≈ 3,46 (p₂=3, galat 0,46 < 0,5)! Latihan: cari q ≤ 9 sehingga |q√2 − p₁| < 1/3 dan |q√3 − p₂| < 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 2 bilangan simultan (perumuman ke n bilangan: eksponen −1 − 1/n).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan Minkowski pada dimensi ≥ 3 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung batas atas q sebagai Q alih-alih Q² di dimensi 3.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi bentuk linier tak homogen (sekilas Minkowski–Khintchine)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas perbedaan aproksimasi homogen (qα − p ≈ 0) dan non-homogen (qα − p ≈ γ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas perbedaan aproksimasi homogen (qα − p ≈ 0) dan non-homogen (qα − p ≈ γ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bilangan irasional α agar {qα mod 1} padat di [0, 1]</li>
    <li>Tidak bisa langsung memakai simetri pusat Minkowski</li>
    <li>Aplikasi praktis pada rotasi lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila α irasional, untuk setiap γ ∈ R dan ε > 0 terdapat bulat p, q sehingga |qα − p − γ| < ε (Teorema Kronecker 1D) (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan aproksimasi homogen untuk mendapatkan |q₀α − p₀| = δ < ε. 2. Kelipatan m·(q₀α − p₀) berjalan dengan langkah δ di [0, 1). 3. Pilih m sehingga mδ jatuh dekat γ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = √2 dan γ = 0,5, ε = 0,1: dari q₀ = 5, 5√2 − 7 ≈ 0,07107. Kelipatan m = 7 memberi 7×0,07107 ≈ 0,4975 (jarak ke 0,5 hanya 0,0025!). Latihan: gunakan langkah 0,07107 untuk mendekati γ = 0,3 dengan galat < 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Kronecker dimensi tinggi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan aproksimasi di Bab 9 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Teorema Bentuk Linier Minkowski langsung berlaku untuk ruas kanan γ ≠ 0.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Minkowski untuk konstanta aproksimasi Hurwitz 1/(√5 q²)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan batas Minkowski 1/2q² dengan konstanta optimal Hurwitz 1/√5 q².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan batas Minkowski 1/2q² dengan konstanta optimal Hurwitz 1/√5 q².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta dasar Dirichlet: 1/q²</li>
    <li>Peningkatan daerah berbentuk |xy| ≤ c (daerah bintang non-cembung)</li>
    <li>Peran rasio emas φ = (1 + √5)/2 sebagai bilangan paling sulit dihampiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas |α − p/q| < 1/(√5 q²) selalu memiliki tak hingga banyak solusi untuk setiap irasional α (Teorema Hurwitz) (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan 1/1 = 1 (Dirichlet), 1/2 = 0,5 (Minkowski diagonal), dan 1/√5 ≈ 0,447 (Hurwitz). 2. Perhatikan mengapa √5 muncul dari Q(√5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rasio emas φ = (1+√5)/2, konvergen F_{n+1}/F_n memenuhi |φ − F_{n+1}/F_n| ≈ 1/(√5 F_n²). Latihan: hitung |φ − 13/8| dan bandingkan dengan 1/(√5 · 64).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Hurwitz tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke unit fundamental φ di Buku 31 (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 1/√5 bisa diperkecil lagi menjadi 1/3 untuk seluruh bilangan irasional.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan praktis pada rasio roda gigi dan komposisi nada</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aproksimasi rasional untuk memilih rasio bilangan bulat kecil paling akurat bagi konstanta kontinu (misal 2^{7/12} atau π).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan aproksimasi rasional untuk memilih rasio bilangan bulat kecil paling akurat bagi konstanta kontinu (misal 2^{7/12} atau π).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio frekuensi kwinta sempurna 3/2 vs 2^{7/12} ≈ 1,4983</li>
    <li>Rasio gigi jam terhadap tahun tropis 365,2422</li>
    <li>Pemilihan penyebut q paling hemat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi rasional q-terbaik meminimalkan |qα − p| untuk ukuran penyebut q yang diizinkan (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan toleransi galat ε dan batas atas penyebut Q. 2. Cari p/q terbaik. 3. Interpretasikan dalam satuan praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = 0,2422 (pecahan hari tahun kabisat): 1/4 = 0,25 (galat 0,0078 — kalender Julian), sedangkan 8/33 ≈ 0,2424 (galat 0,0002 — hampir setara kalender Gregorian 97/400 = 0,2425!). Latihan: cari pecahan berpenyebut ≤ 12 yang paling mendekati log₂(3/2) ≈ 0,58496 (mengapa oktaf dibagi 12 nada!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa pemodelan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai guna nyata teori aproksimasi (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio berpenyebut terlalu besar yang tidak efisien secara mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran geometris hasil aritmetika</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan sifat aljabar abstrak—pembuktian ketidaksamaan, jumlah kuadrat, FPB, dan hukum resiprositas—ke dalam gambar titik kisi yang jernih.</p>
  <details>
  <summary><h3>A. Pembuktian geometris gcd(a, b) sebagai kombinasi linier</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan semua nilai ax + by sebagai jarak kelipatan gcd pada kisi garis sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan semua nilai ax + by sebagai jarak kelipatan gcd pada kisi garis sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis ax + by = c bergerak sejajar</li>
    <li>Jarak antar-garis yang menyentuh titik kisi tepat proporsional dengan gcd(a, b)</li>
    <li>Solusi Bézout adalah titik kisi pertama pada garis terdekat ke asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan {ax + by | x, y ∈ Z} membentuk kisi 1D di garis bilangan dengan jarak minimum gcd(a, b) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot vektor (a, b) dan garis normal ax + by = 0. 2. Geser garis paralel sampai menyentuh titik kisi pertama. 3. Nilai c pada garis itu tepat sama dengan gcd(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3x + 5y = 1: garis bergerak dari 0 sampai menyentuh (2, −1) di mana 3(2)+5(−1)=1! Semua solusi lain berada di garis yang sama berjarak vektor (−5, 3). Latihan: gambarkan garis 4x + 6y = c untuk c = 0, 2, 4 dan jelaskan mengapa c = 1 tidak menyentuh titik kisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dua peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 07 (kongruensi linier) ke bahasa visual kisi (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis ax + by = 1 selalu menyentuh titik kisi meski gcd(a, b) > 1.</p>
  </details>
  <details>
  <summary><h3>B. Bukti geometris Eisenstein untuk Hukum Resiprositas Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan identitas Σ ⌊kq/p⌋ + Σ ⌊kp/q⌋ = ((p−1)/2)((q−1)/2) sebagai pencacahan titik kisi di dalam persegi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan identitas Σ ⌊kq/p⌋ + Σ ⌊kp/q⌋ = ((p−1)/2)((q−1)/2) sebagai pencacahan titik kisi di dalam persegi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi panjang (0, p/2) × (0, q/2) tanpa titik diagonal</li>
    <li>Pemisahan oleh diagonal y = (q/p)x</li>
    <li>Kaitan jumlah titik dengan simbol Legendre</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena gcd(p, q) = 1 untuk dua prima ganjil berbeda, tidak ada satu pun titik kisi di diagonal y = (q/p)x pada rentang 1 ≤ x ≤ (p−1)/2 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total titik kisi di dalam persegi panjang ((p−1)/2)((q−1)/2). 2. Bagian bawah diagonal berisi Σ ⌊kq/p⌋ titik. 3. Bagian atas diagonal berisi Σ ⌊kp/q⌋ titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 5, q = 7: ((5−1)/2)((7−1)/2) = 2×3 = 6 titik. Bawah diagonal (k=1,2): ⌊7/5⌋ + ⌊14/5⌋ = 1 + 2 = 3; atas diagonal (j=1,2,3): ⌊5/7⌋ + ⌊10/7⌋ + ⌊15/7⌋ = 0 + 1 + 2 = 3. Jumlah = 3 + 3 = 6! Latihan: verifikasi gambar titik kisi Eisenstein untuk p = 3, q = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memaparkan langkah geometris Lema Gauss–Eisenstein (bukti penuh di Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keindahan visual tertinggi dari pencacahan titik kisi (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas inklusif p/2 yang tidak bulat secara keliru.</p>
  </details>
  <details>
  <summary><h3>C. Tafsiran geometris identitas Σ d(k) (hiperbola Dirichlet)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata banyak pembagi τ(n) dengan mencacah titik kisi positif di bawah hiperbola xy ≤ N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata banyak pembagi τ(n) dengan mencacah titik kisi positif di bawah hiperbola xy ≤ N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak pembagi τ(k) = banyak pasangan (x, y) ∈ (Z⁺)² dengan xy = k</li>
    <li>Total Σ_{k=1}^N τ(k) = titik kisi positif di bawah xy = N</li>
    <li>Trik hiperbola Dirichlet: 2 Σ_{x=1}^{⌊√N⌋} ⌊N/x⌋ − ⌊√N⌋²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{k=1}^N τ(k) = 2 Σ_{x=1}^{⌊√N⌋} ⌊N/x⌋ − ⌊√N⌋² = N ln N + (2γ − 1)N + O(√N) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi daerah xy ≤ N menjadi dua sayap simetris terhadap garis y = x. 2. Hitung titik di tiap kolom x ≤ ⌊√N⌋ lalu kalikan 2. 3. Kurangi persegi [1, ⌊√N⌋]² yang terhitung dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 10 (⌊√10⌋ = 3): 2(⌊10/1⌋ + ⌊10/2⌋ + ⌊10/3⌋) − 3² = 2(10 + 5 + 3) − 9 = 27! Cek manual: τ(1)+...+τ(10) = 1+2+2+3+2+4+2+4+3+4 = 27! Latihan: hitung Σ_{k=1}^{16} τ(k) dengan trik hiperbola.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran lanjut O(N^{1/3}) (Dirichlet Divisor Problem) di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori fungsi aritmetik (Buku 10–14) dengan geometri titik kisi (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi ⌊√N⌋² sehingga menghitung dua kali titik-titik di dalam persegi sudut.</p>
  </details>
  <details>
  <summary><h3>D. Tafsiran geometris persamaan Pell x² − dy² = 1 (titik kisi hiperbola)</h3></summary>
  <p><strong>Catatan:</strong> Melihat deretan solusi Pell sebagai titik kisi di atas kurva hiperbola asimtotik y = ±x/√d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat deretan solusi Pell sebagai titik kisi di atas kurva hiperbola asimtotik y = ±x/√d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak titik kisi ke garis asimtot y = x/√d meluruh eksponensial</li>
    <li>Aksi perkalian oleh matriks M_ε mengawetkan luas dan hiperbola</li>
    <li>Kaitan erat dengan Buku 31</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi linier M_ε dari unit fundamental ε bernorma +1 merupakan geseran hiperbolik yang memetakan titik kisi hiperbola ke titik kisi berikutnya (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan dua cabang hiperbola x² − dy² = 1. 2. Tandai solusi (1, 0), (x₁, y₁), (x₂, y₂). 3. Amati luas sektor hiperbolik antar-solusi berurutan selalu sama (regulator R_K!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 2, solusi positif (1,0), (3,2), (17,12), (99,70) makin merapat ke garis y = x/√2 ≈ 0,7071x. Latihan: hitung jarak tegak lurus titik (17, 12) ke garis x − √2 y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji geometri hiperbolik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali Buku 31 dan Buku 33 (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik kisi hiperbola berjarak Euclidean konstan (yang konstan adalah jarak hiperbolik/regulator).</p>
  </details>
  <details>
  <summary><h3>E. Tafsiran geometris dari jumlah tiga dan empat titik pada kisi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan paritas koordinat (mod 2) pada kisi Zⁿ sebagai versi diskrit Teorema Minkowski.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan paritas koordinat (mod 2) pada kisi Zⁿ sebagai versi diskrit Teorema Minkowski.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Z² hanya ada 2² = 4 kelas paritas (G,G), (G,P), (P,G), (P,P)</li>
    <li>5 titik kisi mana pun di Z² pasti memiliki dua titik dengan titik tengah bulat</li>
    <li>Perluasan ke Zⁿ: 2ⁿ + 1 titik kisi menjamin titik tengah bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Zⁿ, setiap himpunan berisi ≥ 2ⁿ + 1 titik kisi memuat dua titik berbeda yang titik tengahnya juga berupa titik kisi Zⁿ (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan setiap titik menurut paritas tiap koordinatnya mod 2. 2. Karena ada 2ⁿ kelas, titik ke-(2ⁿ + 1) pasti mengulang satu kelas. 3. Jumlah dua titik sekelas habis dibagi 2 di setiap koordinat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil 5 titik di Z²: (0,0), (1,0), (0,1), (1,1), (3,5). Titik (3,5) sekelas paritas dengan (1,1) (sama-sama ganjil–ganjil), sehingga titik tengahnya (2, 3) ∈ Z²! Latihan: berapa titik minimal di Z³ agar selalu ada dua titik bertitik tengah di Z³?</p>
  <h4>Batas Cakupan</h4>
  <p>Termasuk masalah kombinatorika titik kisi klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih transisi berpikir dari paritas diskrit ke Minkowski kontinu (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 2n + 1 alih-alih 2ⁿ + 1 di dimensi n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel daerah dan titik kisi</h2></summary>
<p><strong>Catatan:</strong> Menyediakan tabel referensi cepat luas, volume, syarat Minkowski, dan nilai cacah titik kisi eksak untuk daerah klasik di R² dan R³.</p>
  <details>
  <summary><h3>A. Tabel nilai G(R) lingkaran Gauss x² + y² ≤ R² (R = 0..10)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cacah titik kisi eksak G(R), nilai πR², dan galat G(R) − πR².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum cacah titik kisi eksak G(R), nilai πR², dan galat G(R) − πR².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R = 0→1, 1→5, 2→13, 3→29, 4→49, 5→81</li>
    <li>R = 6→113, 7→149, 8→197, 9→253, 10→317</li>
    <li>Amati perubahan tanda galat positif vs negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap nilai dihitung eksak melalui G(R) = 1 + 4R + 4 Σ_{x=1}^R ⌊√(R² − x²)⌋ (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai R untuk membaca G(R) cepat. 2. Bandingkan dengan πR². 3. Periksa batas Nosarzewska |G(R) − πR²| ≤ πR + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa R = 10: G(10) = 317, πR² ≈ 314,16, galat = +2,84. Periksa R = 4: G(4) = 49, πR² ≈ 50,27, galat = −1,27. Latihan: verifikasi entri tabel R = 6 (113 titik kisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang R > 10 memerlukan perhitungan skrip.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan latihan Bab 13 dan Bab 18 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai R = 5 sebagai 80 (lupa titik asal (0, 0)).</p>
  </details>
  <details>
  <summary><h3>B. Tabel syarat volume Minkowski untuk daerah klasik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus volume, dimensi n, dan nilai parameter r minimal agar Minkowski menjamin titik kisi tak nol di Zⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum rumus volume, dimensi n, dan nilai parameter r minimal agar Minkowski menjamin titik kisi tak nol di Zⁿ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi [−r, r]²: luas 4r², syarat r ≥ 1</li>
    <li>Lingkaran x² + y² ≤ r²: luas πr², syarat r ≥ 2/√π ≈ 1,128</li>
    <li>Belah ketupat |x| + |y| ≤ r: luas 2r², syarat r ≥ √2 ≈ 1,414; Bola 3D: r ≥ (6/π)^{1/3} ≈ 1,241</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap himpunan kompak cembung simetris pusat K_r ⊂ Rⁿ, batas Minkowski dicapai saat vol(K_r) = 2ⁿ det(Λ) (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih baris sesuai bentuk daerah dan dimensi. 2. Kalikan batas bawah r dengan (det Λ)^{1/n} untuk kisi umum. 3. Pastikan himpunan kompak (atau gunakan '>' bila terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kisi determinan 7 di R², lingkaran berjari-jari r ≥ 2√(7/π) ≈ 2,985 dijamin memuat titik kisi tak nol. Latihan: hitung batas r minimal untuk oktahedron 3D |x| + |y| + |z| ≤ r di Z³ (volume 4r³/3 = 8 ⇒ r = 6^{1/3} ≈ 1,817).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk dimensi ≥ 4 merujuk ke rumus volume bola umum.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama untuk Bab 6 dan Bab 14 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar ke-n dari det(Λ) saat menskalakan radius r.</p>
  </details>
  <details>
  <summary><h3>C. Tabel cacah titik kisi elips kecil E(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan jumlah titik kisi eksak untuk elips x²/a² + y²/b² ≤ 1 dengan a, b bulat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan jumlah titik kisi eksak untuk elips x²/a² + y²/b² ≤ 1 dengan a, b bulat kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E(2,1) = 7, E(3,1) = 9, E(3,2) = 19</li>
    <li>E(4,2) = 25, E(5,2) = 31, E(5,3) = 45</li>
    <li>Perbandingan dengan πab</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan nilai E(a, b) selalu ganjil karena titik asal (0, 0) tunggal dan titik lain berpasangan ± (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa paritas: E(a, b) wajib ganjil. 2. Bandingkan selisih E(a, b) − πab. 3. Pastikan E(a, b) = E(b, a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek E(4, 2) = 25 vs π·8 ≈ 25,13 (sangat akurat, selisih hanya −0,13!). Cek E(5, 3) = 45 vs π·15 ≈ 47,12 (selisih −2,12). Latihan: verifikasi bahwa E(3, 2) = 19 (jangan tertukar dengan elips ketat/lain).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk semi-sumbu bulat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan latihan Bab 13 dan 18 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat bahwa jumlah titik kisi pada daerah simetris pusat yang memuat (0, 0) selalu ganjil.</p>
  </details>
  <details>
  <summary><h3>D. Tabel batas Minkowski M_K untuk lapangan kuadrat kecil</h3></summary>
  <p><strong>Catatan:</strong> Merangkum diskriminan D dan batas Minkowski M_K untuk d = −1, −2, −3, −5, −6, −7, −11 dan d = 2, 3, 5, 6, 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum diskriminan D dan batas Minkowski M_K untuk d = −1, −2, −3, −5, −6, −7, −11 dan d = 2, 3, 5, 6, 7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Real: M_K = (1/2)√D</li>
    <li>Imajiner: M_K = (2/π)√|D|</li>
    <li>Identifikasi langsung kasus UFD saat M_K < 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika M_K < 2, maka seluruh kelas ideal bernilai prinsipal (h_K = 1, sehingga O_{Q(√d)} adalah UFD) (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung D. 2. Hitung M_K. 3. Periksa semua prima rasional p ≤ ⌊M_K⌋ untuk menentukan apakah h_K = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = −11 (D = −11): M_K = (2/π)√11 ≈ 2,11 → cukup uji prima p = 2! Karena x² + x + 3 ≡ 0 (mod 2) tak punya akar, (2) inert dan h = 1 (UFD!). Latihan: hitung M_K untuk d = −19 (D = −19) dan d = 13 (D = 13).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hingga |d| ≤ 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkuman tabel lintas Buku 31 dan 33 (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai D = −11 dikali 4 menjadi −44 (salah: −11 ≡ 1 mod 4 sehingga D = −11!).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan volume bola satuan ω_n untuk dimensi n = 1..6</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai eksak dan desimal ω_n = π^{n/2} / Γ(n/2 + 1) agar siap dipakai dalam Minkowski dimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan nilai eksak dan desimal ω_n = π^{n/2} / Γ(n/2 + 1) agar siap dipakai dalam Minkowski dimensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ω₁ = 2, ω₂ = π ≈ 3,142, ω₃ = 4π/3 ≈ 4,189</li>
    <li>ω₄ = π²/2 ≈ 4,935, ω₅ = 8π²/15 ≈ 5,264, ω₆ = π³/6 ≈ 5,168</li>
    <li>Fakta menarik: ω_n mencapai puncak pada n = 5 lalu turun ke 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume bola satuan n-dimensi ω_n = π^{n/2} / Γ(n/2 + 1) memenuhi rekursi ω_n = (2π/n) ω_{n−2} (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai ω_n untuk menghitung radius Minkowski R = 2 (det(Λ) / ω_n)^{1/n}. 2. Bandingkan dengan volume kubus 2ⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z⁶ (det = 1): 2⁶ / ω₆ = 64 / 5,168 ≈ 12,38 ⇒ R ≥ 12,38^{1/6} ≈ 1,522. Latihan: gunakan rekursi ω_n = (2π/n)ω_{n−2} untuk menghitung ω₇.</p>
  <h4>Batas Cakupan</h4>
  <p>Dimensi n > 6 dirujuk ke tabel fungsi Gamma.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi Minkowski di R³ dan R⁴ (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira volume bola satuan selalu membesar seiring bertambahnya dimensi n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum geometri bilangan</h2></summary>
<p><strong>Catatan:</strong> Mengulas lima kekeliruan yang paling sering menjebak saat mencacah titik kisi dan menerapkan Teorema Minkowski.</p>
  <details>
  <summary><h3>A. Melewatkan syarat simetri pusat atau kecembungan</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan kegagalan langsung Teorema Minkowski jika salah satu dari dua syarat geometris diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan kegagalan langsung Teorema Minkowski jika salah satu dari dua syarat geometris diabaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal tanpa simetri: strip panjang (0, 1000) × (0,1, 0,9)</li>
    <li>Contoh gagal tanpa cembung: cincin atau tanda tambah '+' raksasa</li>
    <li>Selalu cek kedua syarat sebelum menghitung volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Minkowski hanya berlaku untuk himpunan yang sekaligus cembung DAN simetris pusat (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek −x ∈ K untuk setiap x ∈ K. 2. Cek ruas garis di dalam K. 3. Baru hitung vol(K) dan bandingkan dengan 2ⁿ det(Λ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daerah berbentuk salib terbatas (|x| ≤ 0,5 dan |y| &lt; 1) atau (|y| ≤ 0,5 dan |x| &lt; 1) berluas 3 dan simetris pusat, namun memuat nol titik kisi tak nol karena tidak cembung. Latihan: identifikasi syarat mana yang gagal pada segitiga sama sisi berpusat di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum syarat wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4 subbab A–B (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis "luas > 4 maka pasti ada titik kisi tak nol" untuk sembarang daerah.</p>
  </details>
  <details>
  <summary><h3>B. Lupa faktor 2ⁿ pada batas volume Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan membandingkan vol(K) langsung dengan det(Λ) (yang hanya syarat Blichfeldt!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi kekeliruan membandingkan vol(K) langsung dengan det(Λ) (yang hanya syarat Blichfeldt!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blichfeldt: vol(S) > det(Λ) (hanya menjamin x − y ∈ Λ)</li>
    <li>Minkowski: vol(K) > 2ⁿ det(Λ) (menjamin v ∈ K ∩ Λ \ {0})</li>
    <li>Di R²: 4 det(Λ); di R³: 8 det(Λ); di R⁴: 16 det(Λ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali 2ⁿ wajib selalu hadir dalam Teorema Minkowski dimensi n (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat dimensi ruang n. 2. Hitung 2ⁿ terlebih dahulu. 3. Kalikan dengan det(Λ) sebelum dibandingkan dengan vol(K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan fatal: di Z³, mengira bola radius 1 (volume 4,19 > 1) memenuhi Minkowski. Padahal syaratnya > 8! (Kebetulan di Z³ titik (1,0,0) ada di batas, tetapi untuk kisi berdeterminan 1 bisa gagal jika berbentuk miring). Latihan: hitung batas volume Minkowski untuk kisi berdeterminan 3 di R⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Membedakan dengan jelas dari Teorema Blichfeldt (Bab 3.D).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling umum pada Bab 6 dan 14 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 2n det(Λ) alih-alih 2ⁿ det(Λ) saat n ≥ 3.</p>
  </details>
  <details>
  <summary><h3>C. Salah menghitung titik sumbu atau titik asal dua kali</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist anti-hitung-ganda pada pencacahan simetris lingkaran dan elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan checklist anti-hitung-ganda pada pencacahan simetris lingkaran dan elips.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik asal (0, 0): selalu dihitung 1 kali</li>
    <li>Titik sumbu (±k, 0) dan (0, ±k): masing-masing pasangan 2 kali (bukan 4)</li>
    <li>Hanya titik kuadran terbuka (x > 0, y > 0) yang dikali 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah titik kisi daerah simetris sumbu = 1 + 2(sumbu x > 0) + 2(sumbu y > 0) + 4(kuadran I terbuka) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan titik menjadi 4 kelompok saling lepas. 2. Hitung tiap kelompok. 3. Jumlahkan dan pastikan hasil akhir ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika salah menghitung titik (1, 0) sebagai bagian kuadran I, G(1) akan keluar 9 (salah!) alih-alih 5! Latihan: periksa perhitungan yang keliru menghasilkan G(2) = 17 dan temukan titik mana yang terhitung ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus daerah simetris terhadap kedua sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan pada Bab 2, 8, dan 13 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengali 4 pada elips miring yang hanya memiliki simetri 2-lipat.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan rumus luas elips salah pada bentuk kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menekankan kembali rumus 2πM / √(4ac − b²) agar tidak tertukar dengan πM / √(ac − b²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekankan kembali rumus 2πM / √(4ac − b²) agar tidak tertukar dengan πM / √(ac − b²).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskriminan: Δ = b² − 4ac</li>
    <li>Perbandingan: bila ditulis ax² + 2hxy + by² ≤ M maka luasnya πM / √(ab − h²)</li>
    <li>Bila ditulis ax² + bxy + cy² ≤ M maka luasnya 2πM / √(4ac − b²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua konvensi penulisan koefisien silang (2h vs b) menghasilkan konstanta 2 yang berbeda di dalam akar (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa koefisien suku xy apakah genap (2h) atau umum (b). 2. Pilih rumus yang tepat sesuai konvensi. 3. Uji rumus pada kasus khusus x² + y² ≤ 1 (harus menghasilkan π).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² + y² ≤ 1 (a=1, b=0, c=1, M=1): 2π(1)/√(4−0) = π (benar!). Pada 2x² + 2xy + 2y² ≤ 2 (setara x²+xy+y² ≤ 1): a=1, b=1, c=1 → 2π/√3 ≈ 3,628. Latihan: uji kedua rumus pada 3x² + 4xy + 2y² ≤ 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus bentuk definit positif (4ac − b² > 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8 subbab B (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai b² − 4ac yang negatif langsung ke dalam tanda akar tanpa nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>E. Mengira Teorema Minkowski menjamin titik kisi di batas yang diminta</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa Minkowski selalu menghasilkan titik kisi tak nol, tetapi bisa jadi titik itu tidak memiliki sifat ekstra (misal bebas linier atau primitif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa Minkowski selalu menghasilkan titik kisi tak nol, tetapi bisa jadi titik itu tidak memiliki sifat ekstra (misal bebas linier atau primitif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: menghasilkan (2, 0) alih-alih vektor primitif (1, 0)</li>
    <li>Trik perbaikan: jika v = k·w ∈ K (k ≥ 2), maka w = v/k juga di dalam K karena 0 ∈ K dan K cembung!</li>
    <li>Pengamatan untuk vektor primitif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap himpunan cembung simetris pusat yang memuat titik kisi tak nol v pasti juga memuat vektor kisi primitifnya w = v / gcd(v) (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila Minkowski menghasilkan vektor v = (v₁, ..., v_n), hitung d = gcd(|v₁|, ..., |v_n|). 2. Bagi v dengan d untuk memperoleh w. 3. Karena w adalah kombinasi cembung (1/d)v + (1 − 1/d)·0, w tetap di dalam K!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembuktian Dua Kuadrat Fermat, meski Minkowski menjamin 0 < a² + b² < 2p, a dan b otomatis saling prima karena bila d > 1 maka d² | p (mustahil!). Latihan: buktikan bahwa vektor terpendek kisi Λ selalu bersifat primitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika titik asal tidak berada di dalam K.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketepatan argumen bukti di Bab 6 dan 14 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim dua titik yang dihasilkan dari varian vol > 2·2ⁿ det(Λ) pasti tidak segaris dengan titik asal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan mencacah titik kisi</h2></summary>
<p><strong>Catatan:</strong> Latihan terstruktur mencacah titik kisi pada persegi panjang, segitiga, poligon Pick, lingkaran, elips, dan irisan garis.</p>
  <details>
  <summary><h3>A. Latihan persegi panjang, segitiga, dan Teorema Pick</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksak titik batas B, interior I, dan luas memakai Teorema Pick.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan eksak titik batas B, interior I, dan luas memakai Teorema Pick.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga poligon dengan titik sudut bulat</li>
    <li>Cek silang dengan rumus shoelace</li>
    <li>Satu soal kebalikan: cari luas dari I dan B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas = I + B/2 − 1 untuk poligon sederhana bertitik sudut kisi (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung B = Σ gcd(|Δx_i|, |Δy_i|). 2. Hitung luas dengan shoelace. 3. Hitung I dan verifikasi dengan gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0,0), (5,2), (2,4): B = gcd(5,2)+gcd(3,2)+gcd(2,4) = 1+1+2 = 4; Luas = |20 − 4|/2 = 8; maka I = 8 − 2 + 1 = 7 titik interior! Latihan: hitung I dan B untuk jajargenjang (0,0), (4,1), (6,4), (2,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2 subbab A–C (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung gcd pada sisi miring poligon.</p>
  </details>
  <details>
  <summary><h3>B. Latihan mencacah titik kisi pada lingkaran dan cincin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tepat banyak titik kisi dalam lingkaran R = 7 serta daerah cincin 9 < x² + y² ≤ 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tepat banyak titik kisi dalam lingkaran R = 7 serta daerah cincin 9 < x² + y² ≤ 25.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>G(7) dengan simetri kuadran</li>
    <li>Pengurangan dua nilai G(R) untuk cincin</li>
    <li>Periksa batas terbuka vs tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah titik kisi cincin R₁² < x² + y² ≤ R₂² tepat sama dengan G(R₂) − G(R₁) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung G(R₂) dan G(R₁). 2. Kurangkan keduanya. 3. Bila cincin tertutup di dalam (≥ R₁²), tambahkan kembali titik tepat pada lingkaran x² + y² = R₁².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin 9 < x² + y² ≤ 25 memiliki G(5) − G(3) = 81 − 29 = 52 titik kisi. Bila batas dalamnya ≥ 9, tambahkan 4 titik (±3, 0), (0, ±3) menjadi 56 titik! Latihan: hitung titik kisi pada cincin 4 ≤ x² + y² ≤ 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Hingga R = 10 untuk perhitungan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2.D dan Tabel 11.A (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah batas dalam berupa '<' atau '≤'.</p>
  </details>
  <details>
  <summary><h3>C. Latihan mencacah titik kisi elips standar dan elips miring</h3></summary>
  <p><strong>Catatan:</strong> Menghitung eksak titik kisi pada dua elips standar dan satu elips miring dengan metode irisan garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung eksak titik kisi pada dua elips standar dan satu elips miring dengan metode irisan garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E(3, 1) dan E(5, 2)</li>
    <li>Elips miring 2x² + 2xy + y² ≤ 5</li>
    <li>Verifikasi simetri ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua hasil pencacahan daerah simetris pusat yang memuat (0, 0) wajib bernilai ganjil (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang y. 2. Selesaikan pertidaksamaan x untuk tiap y ≥ 0. 3. Gandakan hasil y > 0 lalu tambahkan hasil y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 2x² + 2xy + y² ≤ 5 (cek: D = 8 − 4 = 4, y_max = √(40/4) = √10 ≈ 3,16): y=0→{−1,0,1}(3); y=1→2x²+2x−4≤0→{−2,−1,0,1}(4); y=2→2x²+4x−1≤0→{−2,−1,0}(3); y=3→2x²+6x+4≤0→{−2,−1}(2). Total = 3 + 2(4+3+2) = 21 titik! Latihan: hitung titik kisi pada x² + xy + 2y² ≤ 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Maksimal 3–4 baris nilai y.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8 subbab A dan D (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan hasil untuk y > 0.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menghitung titik kisi terlihat (primitif) dari asal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak titik kisi primitif (gcd = 1) di dalam berbagai persegi dan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung banyak titik kisi primitif (gcd = 1) di dalam berbagai persegi dan segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi 1 ≤ x, y ≤ 5</li>
    <li>Kaitan dengan fungsi Euler φ(k)</li>
    <li>Perbandingan dengan kepadatan 6/π² ≈ 0,608</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam persegi 1 ≤ x, y ≤ N, jumlah titik terlihat tepat sama dengan 2 Σ_{k=1}^N φ(k) − 1 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk N kecil, uji pasangan (x, y) apakah gcd(x, y) = 1. 2. Cek menggunakan rumus 2 Σ φ(k) − 1. 3. Bagi dengan N² untuk mengamati rasio mendekati 6/π².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 4: 2(φ(1)+φ(2)+φ(3)+φ(4)) − 1 = 2(1+1+2+2) − 1 = 11 titik terlihat dari 16 (rasio 0,6875). Latihan: hitung banyak titik terlihat pada 1 ≤ x, y ≤ 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 1.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1 subbab E (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung titik (1, 1) dua kali dalam rumus 2 Σ φ(k) − 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan determinan dan indeks subkisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung det(Λ) dan memeriksa apakah sebuah vektor v termasuk anggota subkisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung det(Λ) dan memeriksa apakah sebuah vektor v termasuk anggota subkisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis 2×2 dan 3×3</li>
    <li>Pengecekan keanggotaan v ∈ Λ dengan menyelesaikan B·a = v (cek a ∈ Zⁿ)</li>
    <li>Uji kesetaraan dua basis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v ∈ Λ = B·Zⁿ jika dan hanya jika B⁻¹v ∈ Zⁿ (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung |det(B)|. 2. Pecahkan B·a = v memakai aturan Cramer atau eliminasi. 3. Jika semua a_i bulat, v ∈ Λ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kisi Λ berbasis (3, 1), (1, 2) (det = 5). Uji (7, 4): selesaikan 3a+b=7, a+2b=4 ⇒ a = 2, b = 1 ∈ Z (anggota!). Latihan: uji apakah (5, 5) dan (4, 6) anggota kisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga matriks 3×3.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 1.C dan Bab 3.A (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek apakah det(B) membagi koordinat v (syarat yang tidak perlu dan tidak cukup).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan menerapkan Minkowski</h2></summary>
<p><strong>Catatan:</strong> Latihan membuktikan eksistensi titik kisi tak nol, batas minimum bentuk kuadrat, aproksimasi rasional, dan batas diskriminan dengan Teorema Minkowski.</p>
  <details>
  <summary><h3>A. Latihan menghitung syarat volume Minkowski di R² dan R³</h3></summary>
  <p><strong>Catatan:</strong> Menentukan parameter batas minimal (radius, sisi, atau konstanta) agar Minkowski berlaku pada berbagai kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan parameter batas minimal (radius, sisi, atau konstanta) agar Minkowski berlaku pada berbagai kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi berdeterminan 1, 3, 7, 10</li>
    <li>Daerah persegi, belah ketupat, lingkaran, bola, silinder</li>
    <li>Pembedaan syarat '>' (terbuka) vs '≥' (kompak)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Silinder x² + y² ≤ r², |z| ≤ h memiliki volume 2πr²h; agar Minkowski di Z³ berlaku cukup 2πr²h ≥ 8 ⇔ r²h ≥ 4/π (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis rumus volume daerah K. 2. Pastikan cembung &amp; simetris pusat. 3. Selesaikan vol(K) ≥ 2ⁿ det(Λ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silinder x² + y² ≤ r², |z| ≤ 2 di Z³: volume 4πr² ≥ 8 ⇒ r ≥ √(2/π) ≈ 0,798 (titik kisi terdekat (0, 0, 1) berada di dalam!). Latihan: cari tinggi h minimal agar silinder x² + y² ≤ 1/2, |z| ≤ h memuat titik kisi tak nol di Z³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab A–B (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas alas πr² kali h alih-alih 2h untuk silinder simetris [−h, h].</p>
  </details>
  <details>
  <summary><h3>B. Latihan pembuktian dua kuadrat untuk p = 37 dan p = 41</h3></summary>
  <p><strong>Catatan:</strong> Mengulangi seluruh langkah bukti Minkowski untuk menemukan (a, b) sehingga a² + b² = p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulangi seluruh langkah bukti Minkowski untuk menemukan (a, b) sehingga a² + b² = p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari u dengan u² ≡ −1 (mod p)</li>
    <li>Membentuk subkisi b ≡ ua (mod p)</li>
    <li>Menemukan titik pendek di dalam cakram x² + y² < 2p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 0 < a² + b² < 2p dan p | (a² + b²), pasti a² + b² = p (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari u sehingga u² ≡ −1 (mod p). 2. Gunakan reduksi Gauss pada basis (1, u) dan (0, p). 3. Verifikasi a² + b² = p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 37, u = 6 (36 ≡ −1 mod 37). Vektor (1, 6) langsung memberi 1² + 6² = 37! Latihan: jalankan seluruh prosedur lengkap (reduksi Gauss) untuk p = 41 (u = 9) dan p = 53 (u = 23).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus prima p ≡ 1 (mod 4).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab A dan D (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih u yang salah tanda kuadrat sehingga 1 + u² tidak habis dibagi p.</p>
  </details>
  <details>
  <summary><h3>C. Latihan batas minimum bentuk kuadrat definit positif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas Minkowski (2/π)√(4ac − b²) lalu menemukan titik kisi tak nol yang mencapainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas Minkowski (2/π)√(4ac − b²) lalu menemukan titik kisi tak nol yang mencapainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Q = 3x² + 2xy + 5y²</li>
    <li>Bentuk Q = 2x² + 3xy + 4y²</li>
    <li>Bandingkan dengan batas tajam Hermite √(D/3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>min_{(x,y)≠(0,0)} Q(x, y) ≤ (2/π)√(4ac − b²) (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung D = 4ac − b². 2. Hitung batas M = ⌊(2/π)√D⌋. 3. Uji nilai kecil (x, y) hingga memperoleh nilai ≤ M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q = 3x² + 2xy + 5y² (D = 60 − 4 = 56): M = ⌊(2/π)√56⌋ = ⌊4,76⌋ = 4. Tercapai di (1, 0) dengan Q = 3 ≤ 4! Latihan: lakukan hal sama untuk Q = 5x² + 6xy + 3y² (D = 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya 2 peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8 subbab C (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik (1, 0) selalu merupakan minimum (pada 5x² + 6xy + 3y², (1, −1) memberi 5−6+3 = 2 < 3 < 5!).</p>
  </details>
  <details>
  <summary><h3>D. Latihan Teorema Bentuk Linier Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jaminan eksistensi solusi bulat tak nol pada sistem pertidaksamaan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jaminan eksistensi solusi bulat tak nol pada sistem pertidaksamaan linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem 2 variabel dan 3 variabel</li>
    <li>Perhitungan determinan matriks koefisien D</li>
    <li>Memastikan syarat c₁···c_n > D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |det(A)| = D dan Π c_i > D, terdapat x ∈ Zⁿ \ {0} dengan |L_i(x)| < c_i (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks A dari koefisien bentuk linier. 2. Hitung D = |det(A)|. 3. Pilih c_i agar Π c_i > D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |2x + y| < 1/2 dan |x + 3y| < 11: D = |6 − 1| = 5; c₁c₂ = 5,5 > 5 ⇒ dijamin ada solusi tak nol (cek: untuk (x, y) = (−1, 2), |2(−1)+2| = 0 < 0,5 dan |−1+6| = 5 < 11). Latihan: cari batas atas c₂ minimal untuk |x − √5·y| < 0,1 dan |y| < c₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk solusi spesifik kadang perlu pencarian cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab D (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan nilai D = |det A| yang bukan 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membuktikan ketiadaan solusi/batas atas pakai batas Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Menyusun argumen membuktikan O_{Q(√d)} adalah UFD untuk d = −2, −3, −7, −11, dan d = 2, 3, 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun argumen membuktikan O_{Q(√d)} adalah UFD untuk d = −2, −3, −7, −11, dan d = 2, 3, 5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung M_K = (2/π)√|D| atau (1/2)√D</li>
    <li>Mengecek semua prima p ≤ ⌊M_K⌋</li>
    <li>Menyimpulkan h_K = 1 bila tak ada ideal tak utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap prima p ≤ ⌊M_K⌋ inert (atau semua faktor prima idealnya berupa ideal utama), maka O_{Q(√d)} adalah UFD (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung D. 2. Hitung M_K. 3. Periksa setiap prima p ≤ M_K. 4. Bila M_K < 2, tidak perlu uji prima sama sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = 3 (D = 12): M_K = (1/2)√12 = √3 ≈ 1,73 < 2 ⇒ langsung terbukti h = 1 (UFD tanpa uji prima!). Latihan: buktikan Z[√6] adalah UFD (D = 24, M_K ≈ 2,45 → cukup cek p = 2: 2 = −(2+√6)(−2+√6), karena N(2+√6) = 4 − 6 = −2, sehingga ideal (2) = (2 + √6)² bersifat utama).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk d kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat tuntas Buku 31 dan Buku 33 (Stewart &amp; Tall, 2025, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji norm negatif tidak diperhitungkan saat d > 0 (pada d = 6, N(2 + √6) = −2 sudah utama!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita menemukan titik kisi</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan masalah praktis—penempatan menara/pohon di kebun kisi, jarak aman robot pada grid, hingga penyusunan paket kotak—menjadi masalah titik kisi dan Minkowski.</p>
  <details>
  <summary><h3>A. Kebun pohon apel dan titik buta (garis pandang terhalang)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan titik kisi terlihat (gcd = 1) pada masalah garis pandang seorang pengamat di (0, 0) dalam kebun N × N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan titik kisi terlihat (gcd = 1) pada masalah garis pandang seorang pengamat di (0, 0) dalam kebun N × N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hutan Euclid (Euclid's orchard)</li>
    <li>Pohon yang tertutup oleh pohon lain dengan gcd > 1</li>
    <li>Jumlah pohon terlihat pada N × N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grid N × N, sebuah pohon di (x, y) tak terlihat dari (0, 0) jika dan hanya jika gcd(x, y) > 1 (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan grid 1 ≤ x, y ≤ N. 2. Tandai pohon dengan gcd(x, y) = 1. 3. Hitung rasionya terhadap N².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kebun 10 × 10 (100 pohon), banyak pohon terlihat = 2(φ(1)+...+φ(10)) − 1 = 2(32) − 1 = 63 pohon! Latihan: berapa banyak pohon yang tidak terlihat di dalam kebun 8 × 8?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan ketebalan batang pohon.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi menyenangkan dari Bab 1.E (Stewart &amp; Tall, 2025, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung gcd(1, 0) secara keliru sebagai 0 alih-alih 1.</p>
  </details>
  <details>
  <summary><h3>B. Pemasangan sensor pada kisi dan jaminan deteksi jarak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan luas sel fundamental dan Minkowski untuk menentukan radius jangkauan minimal sensor di posisi kisi Λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan luas sel fundamental dan Minkowski untuk menentukan radius jangkauan minimal sensor di posisi kisi Λ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi sensor pada kisi persegi (det = a²) vs heksagonal (det = a²√3/2)</li>
    <li>Jangkauan maksimal agar tak ada celah kosong (covering radius)</li>
    <li>Keunggulan efisiensi kisi heksagonal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi persegi jarak a, covering radius adalah a/√2 ≈ 0,707a; pada kisi heksagonal jarak a, covering radius lebih kecil: a/√3 ≈ 0,577a (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan pusat segitiga/persegi sel fundamental. 2. Hitung jarak titik terjauh itu ke simpul kisi terdekat. 3. Bandingkan luas cakupan sensor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jarak antar-sensor a = 10 m, kisi persegi butuh radius 7,07 m, sedangkan kisi heksagonal hanya butuh 5,77 m (hemat 33% luas tumpang tindih!). Latihan: hitung luas sel fundamental dan covering radius untuk kisi persegi panjang 6 m × 8 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi permukaan datar 2D ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa sarang lebah / seluler memakai kisi heksagonal (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan radius pengepakan (a/2) dengan radius penutupan (a/√2 atau a/√3).</p>
  </details>
  <details>
  <summary><h3>C. Mencari rute kisi terpendek dan titik perhentian berjarak bulat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Teorema Pythagoras dan titik kisi primitif untuk merencanakan jalur diagonal bertitik henti bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan Teorema Pythagoras dan titik kisi primitif untuk merencanakan jalur diagonal bertitik henti bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak Euclidean √(Δx² + Δy²)</li>
    <li>Pemilihan tripel Pythagoras (3,4,5), (5,12,13)</li>
    <li>Jumlah titik kisi yang dilewati sepanjang ruas garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas garis dari (x₁, y₁) ke (x₂, y₂) memuat tepat gcd(|x₂ − x₁|, |y₂ − y₁|) + 1 titik kisi (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih Δx dan Δy. 2. Hitung d = gcd(|Δx|, |Δy|). 3. Bagi langkah menjadi d segmen sama besar (Δx/d, Δy/d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah robot bergerak lurus dari (1, 2) ke (13, 11): Δx = 12, Δy = 9, gcd = 3, sehingga robot melewati 4 titik kisi ((1,2), (5,5), (9,8), (13,11)) dengan panjang tiap segmen 5 satuan! Latihan: tentukan semua titik kisi di antara (2, −1) dan (14, 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa memperhitungkan rintangan di grid.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2 subbab B (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang jarak 15 lalu mengira ada 15 titik kisi di sepanjang garis.</p>
  </details>
  <details>
  <summary><h3>D. Pengepakan cakram di dalam kotak dan pembuktian tak ada ruang tersisa</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Blichfeldt/luas untuk membuktikan kapan sejumlah benda pasti beririsan atau menyentuh titik kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan Blichfeldt/luas untuk membuktikan kapan sejumlah benda pasti beririsan atau menyentuh titik kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengepakan 5 titik pada persegi 2×2 (setidaknya 2 berjarak ≤ √2)</li>
    <li>Pengepakan lingkaran dalam daerah cembung simetris</li>
    <li>Penggunaan prinsip sarang merpati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila N titik diletakkan dalam daerah berluas A, dan cakram berjari-jari r saling lepas memenuhi N·πr² > A₊, maka pasti ada dua titik berjarak < 2r (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan tiap titik dengan cakram radius r. 2. Hitung total luas N·πr². 3. Bandingkan dengan luas wadah yang sedikit diperbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sembilan titik diletakkan di dalam persegi 2×2: bagi menjadi 4 persegi 1×1, minimal 1 persegi memuat 3 titik, dan 17 titik pasti memuat dua titik berjarak ≤ √2/2. Latihan: gunakan Blichfeldt untuk menunjukkan bahwa dari 5 titik di dalam persegi 1×1, minimal dua titik berjarak ≤ √2/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa batas eksistensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih intuisi Blichfeldt Bab 3.D (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbesar wadah sebesar r saat cakram dapat menyentuh tepi kotak.</p>
  </details>
  <details>
  <summary><h3>E. Menemukan jam astronomi / resonansi dua siklus mendekati sinkron</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aproksimasi Dirichlet / Minkowski untuk memprediksi kapan dua fenomena periodik hampir sejajar kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aproksimasi Dirichlet / Minkowski untuk memprediksi kapan dua fenomena periodik hampir sejajar kembali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode P₁ dan P₂ dengan rasio irasional α = P₁/P₂</li>
    <li>Mencari q₁, q₂ sehingga |q₁P₁ − q₂P₂| < ε</li>
    <li>Contoh klasik siklus bulan sinodik (29,5306 hari) vs tahun tropis (365,2422 hari)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Meton: 19 tahun tropis ≈ 235 bulan sinodik (selisih hanya ~2 jam!) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio α = P₂/P₁. 2. Cari pecahan p/q terdekat dengan penyebut q kecil. 3. Periksa selisih mutlak |qP₂ − pP₁|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>365,2422 / 29,53059 ≈ 12,36827. Cek 235/19 ≈ 12,36842 (galat 0,00015)! Cek: 19 × 365,2422 = 6939,60 hari vs 235 × 29,53059 = 6939,69 hari (hanya berselisih 0,09 hari ≈ 2 jam!). Latihan: periksa keakuratan siklus 8 tahun ≈ 99 bulan sinodik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemodelan aritmetika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab cerita dengan aplikasi nyata Bab 9 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan kasar 12 bulan/tahun yang meleset 11 hari setiap tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak titik kisi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis akurasi taksiran |D ∩ Λ| ≈ vol(D) / det(Λ) di dimensi 2 dan 3, galat batas, dan batas atas/bawah cepat.</p>
  <details>
  <summary><h3>A. Taksiran utama dan batas galat pada daerah skala besar tD</h3></summary>
  <p><strong>Catatan:</strong> Menaksir |tD ∩ Λ| saat faktor skala t sangat besar (t = 10, 100, 1000).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir |tD ∩ Λ| saat faktor skala t sangat besar (t = 10, 100, 1000).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus utama: t² Area(D) / det(Λ)</li>
    <li>Galat relatif menurun seperti O(1/t)</li>
    <li>Perhitungan batas bawah/atas via Nosarzewska</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika t → ∞, |tD ∩ Z²| / (t² Area(D)) → 1 dengan laju galat O(1/t) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas dan keliling D. 2. Skalakan luas oleh t² dan keliling oleh t. 3. Sajikan taksiran dalam bentuk interval [t²A − tL/2, t²A + tL/2 + 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran radius R = 100: taksiran utama π·100² ≈ 31.416 titik; batas Nosarzewska memberi [31.102, 31.731]. Nilai sebenarnya 31.417! Latihan: hitung interval taksiran untuk lingkaran R = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Galat O(√R) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 7 subbab B dan D (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan keliling tanpa faktor skala t sehingga interval galat terlalu sempit.</p>
  </details>
  <details>
  <summary><h3>B. Taksiran titik kisi di dalam bola 3D (x² + y² + z² ≤ R²)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan volume bola (4/3)πR³ terhadap cacah titik kisi eksak di R³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan volume bola (4/3)πR³ terhadap cacah titik kisi eksak di R³.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran utama: (4/3)πR³</li>
    <li>Galat tumbuh sebanding luas permukaan: O(R²)</li>
    <li>Cek kecil R = 1 (7 titik), R = 2 (33 titik), R = 3 (123 titik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R³, cacah titik kisi dalam bola radius R memenuhi G₃(R) = (4/3)πR³ + O(R²) (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume bola (4/3)πR³. 2. Taksir galat kasar memakai luas permukaan 4πR². 3. Untuk R kecil hitung lewat irisan bidang z = k (G(√(R² − k²))).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R = 3: G₃(3) = G(3) + 2(G(√8) + G(√5) + G(0)) = 29 + 2(25 + 21 + 1) = 29 + 94 = 123 titik! Bandingkan dengan (4/3)π·27 ≈ 113,10 (selisih +9,90). Latihan: hitung G₃(2) menggunakan irisan z = 0, ±1, ±2 (harus 33 titik).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dimensi 3.</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi langsung lingkaran Gauss Bab 2.D (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan keliling 2πR alih-alih luas permukaan 4πR² sebagai skala galat di R³.</p>
  </details>
  <details>
  <summary><h3>C. Taksiran titik kisi pada segitiga dan poligon besar tanpa menggambar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan luas shoelace dan Teorema Pick untuk menaksir titik interior poligon besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan luas shoelace dan Teorema Pick untuk menaksir titik interior poligon besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila keliling besar, I ≈ Area − B/2</li>
    <li>Memisahkan konstribusi titik batas B</li>
    <li>Cepat untuk poligon bersudut raksasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada poligon kisi berskala t, jumlah titik interior I = t²A − tB/2 + 1 (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A dan B poligon dasar. 2. Skalakan I_t = t²A − tB/2 + 1. 3. Perhatikan keseksamaan rumus (bukan sekadar pendekatan!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga (0,0), (3,0), (0,4) memiliki A = 6, B = 12. Pada skala t = 10 ((0,0), (30,0), (0,40)): I = 600 − 60 + 1 = 541 titik interior eksak! Latihan: hitung jumlah titik interior tepat untuk segitiga (0,0), (50,0), (0,120).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tepat jika semua titik sudut berada di Z².</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan eksak Teorema Pick pada skala raksasa (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan B dengan t ketika menskalakan poligon.</p>
  </details>
  <details>
  <summary><h3>D. Taksiran kepadatan titik kisi pada kisi umum det(Λ) = m</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan taksiran titik kisi pada elips dan lingkaran saat hanya menghitung titik yang memenuhi kongruensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan taksiran titik kisi pada elips dan lingkaran saat hanya menghitung titik yang memenuhi kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: x² + y² ≤ R² dengan x + y ≡ 0 (mod 2) ⇒ ≈ (1/2)πR²</li>
    <li>Contoh: x² + y² ≤ R² dengan x ≡ 0 (mod 3), y ≡ 0 (mod 2) ⇒ ≈ (1/6)πR²</li>
    <li>Perbandingan rasio 1/m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subkisi Λ ⊂ Z² berindeks m, cacah titik Λ dalam daerah besar D mendekati Area(D) / m (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung indeks m = det(Λ) dari kongruensi. 2. Hitung luas daerah D. 3. Bagi Area(D) dengan m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam lingkaran radius R = 100 (luas ≈ 31.416), ada sekitar 31.416/5 ≈ 6.283 titik kisi dengan x ≡ 2y (mod 5). Latihan: taksir banyak titik kisi dalam lingkaran R = 40 yang memenuhi x ≡ y (mod 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi kongruensi di batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3.A dan Bab 7.C (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik (0, 0) harus dikurangi pada setiap perhitungan skala besar.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir nilai minimum N pada daerah elips untuk memuat K titik</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus luas elips agar dapat mencari M minimal sehingga Q(x, y) ≤ M memuat minimal K titik kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membalik rumus luas elips agar dapat mencari M minimal sehingga Q(x, y) ≤ M memuat minimal K titik kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus balik: M ≈ K·√(4ac − b²) / (2π)</li>
    <li>Pengecekan batas bawah dan atas di sekitar M</li>
    <li>Aplikasi pada estimasi kapasitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memuat sekitar K titik kisi di dalam ax² + bxy + cy² ≤ M, pilih M ≈ K·√|Δ| / (2π) (Cassels, 2012, Bab II).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung √(4ac − b²). 2. Kalikan K/(2π). 3. Uji nilai bulat M di sekitar taksiran tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar elips x² + xy + y² ≤ M memuat sekitar K = 100 titik: M ≈ 100·√3 / (2π) ≈ 27,6. Uji nilai bulat M = 28! Latihan: taksir M agar lingkaran x² + y² ≤ M memuat sekitar 200 titik kisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan awal yang wajib diverifikasi bila menuntut nilai eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 18 (Cassels, 2012, Bab II).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 2 di penyebut pada rumus balik M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Geometri bilangan dan Dirichlet</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan secara utuh metode geometris Minkowski dengan Prinsip Sarang Merpati Dirichlet, termasuk aproksimasi Diophantine, Teorema Unit Dirichlet, dan perbandingannya.</p>
  <details>
  <summary><h3>A. Dua jalan membuktikan |α − p/q| < 1/q²: Dirichlet vs Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bukti sarang merpati Dirichlet (1842) dan bukti geometris Minkowski (1891).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan bukti sarang merpati Dirichlet (1842) dan bukti geometris Minkowski (1891).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dirichlet: membagi [0, 1) menjadi Q interval dan meletakkan Q+1 titik {kα}</li>
    <li>Minkowski: meletakkan paralelepiped |qα − p| < 1/Q, |q| ≤ Q di Z²</li>
    <li>Kelebihan Minkowski: langsung naik ke dimensi n untuk aproksimasi simultan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua metode menghasilkan batas yang sama tajamnya |α − p/q| < 1/(qQ), namun Minkowski menyatukan banyak pembuktian dalam satu kerangka geometris (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel perbandingan asumsi, alat, dan dimensi. 2. Bandingkan batas yang dihasilkan. 3. Amati kesetaraan keduanya pada dimensi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q = 10, keduanya menjamin ada 1 ≤ q ≤ 10 sehingga |qα − p| < 0,1. Latihan: tuliskan bukti Dirichlet singkat untuk Q = 7 tanpa memakai konsep luas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji pembuktian Teorema Roth (aproksimasi |α − p/q| < 1/q^{2+ε}).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5 dan Bab 9 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode Dirichlet gagal di dimensi 3 (sebenarnya masih bisa memakai kisi kubus [0, 1)³ dengan Q³ sel!).</p>
  </details>
  <details>
  <summary><h3>B. Geometri di balik Teorema Unit Dirichlet (d > 0 vs d < 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas bagaimana Minkowski membuktikan eksistensi unit fundamental ε > 1 pada lapangan kuadrat real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas bagaimana Minkowski membuktikan eksistensi unit fundamental ε > 1 pada lapangan kuadrat real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Embedding logaritmik u ↦ ln|u| memetakan unit ke kisi 1D di R</li>
    <li>Minkowski pada kotak |x| ≤ a, |y| ≤ b dengan 4ab > 4√D menjamin ada elemen bernorma ≤ √D</li>
    <li>Karena jumlah ideal norma ≤ √D berhingga, diperoleh dua elemen seideal ⇒ rasionya adalah unit!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Unit Dirichlet untuk lapangan kuadrat real dapat dibuktikan langsung melalui Teorema Minkowski pada persegi panjang simetris (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat persegi panjang tipis dengan luas tetap > 4√D (perkecil lebar a, perbesar tinggi b). 2. Dapatkan elemen α_k dengan |N(α_k)| ≤ √D dan |α_k| makin kecil. 3. Dua elemen dengan ideal sama menghasilkan unit ε = α_i / α_j ≠ ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√2) (√D = √8 ≈ 2,83): persegi panjang |x| ≤ 0,5 dan |y| ≤ 6 memiliki luas 4(3) = 12 > 4√8 ≈ 11,31; dijamin memuat elemen tak nol (misal 1 − √2 ≈ −0,414 dengan konjugat 1 + √2 ≈ 2,414)! Latihan: hitung luas minimal persegi panjang pada Q(√3) (√D = √12).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti umum untuk r₁ + r₂ − 1 ≥ 2 menggunakan hiperbidang logaritmik di R^{r₁+r₂−1}.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara utuh Buku 31 (Teorema Unit) dan Buku 33 (Minkowski) (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lingkaran alih-alih persegi panjang tipis (lingkaran hanya memberi batas norma, tak bisa menghasilkan elemen dengan |α| → 0).</p>
  </details>
  <details>
  <summary><h3>C. Teorema Finiteness of Class Number via Minkowski</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa jumlah kelas ideal h_K selalu berhingga untuk setiap lapangan bilangan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa jumlah kelas ideal h_K selalu berhingga untuk setiap lapangan bilangan aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelas ideal memuat satu ideal integral bernorma ≤ M_K</li>
    <li>Banyaknya ideal integral bernorma ≤ M_K pasti berhingga</li>
    <li>Akibat: jumlah kelas ideal h_K < ∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas Minkowski membuktikan bahwa bilangan kelas h_K selalu berhingga untuk setiap lapangan bilangan aljabar K (Stewart &amp; Tall, 2025, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas M_K = (n!/nⁿ)(4/π)^{r₂}√|D|. 2. Setiap kelas ideal punya perwakilan bernorma ≤ M_K. 3. Karena hanya ada berhingga banyak ideal bernorma ≤ M_K, maka h_K berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Q(√−5) (M_K ≈ 2,85), ideal bernorma ≤ 2 hanya (1) dan P = (2, 1+√−5). Jadi h_K ≤ 2 (faktanya tepat 2!). Latihan: buktikan secara ringkas bahwa h_{Q(√−1)} = 1 memakai M_K = 4/π ≈ 1,27.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk intuisi struktural kelas ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak pengantar teori bilangan aljabar (Stewart &amp; Tall, 2025, Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira h_K ≤ ⌊M_K⌋ selalu tepat sama (banyak prima ≤ M_K bisa inert atau menghasilkan ideal yang sama).</p>
  </details>
  <details>
  <summary><h3>D. Bandingkan sifat: Minkowski (cembung) vs Blichfeldt (umum) vs Dirichlet (diskrit)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta keputusan memilih alat bukti paling ringkas sesuai soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan peta keputusan memilih alat bukti paling ringkas sesuai soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minkowski: bila mencari 1 vektor kisi tak nol di daerah cembung simetris</li>
    <li>Blichfeldt: bila daerah tak cembung/tak simetris dan cukup mencari selisih x − y</li>
    <li>Dirichlet: bila mencari masalah sisa mod 1 atau aproksimasi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga teorema saling melengkapi: Dirichlet (kombinatorik), Blichfeldt (volume umum), Minkowski (volume + cembung simetris) (Cassels, 2012, Bab III).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah daerah cembung dan simetris pusat. 2. Bila tidak, coba Blichfeldt atau metode paritas/sarang merpati Dirichlet. 3. Bila ya, pakai Minkowski.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan Dua Kuadrat Fermat gunakan Minkowski; untuk membuktikan dua titik di daerah berbentuk huruf L memiliki beda bulat gunakan Blichfeldt; untuk membuktikan ada 1 ≤ k ≤ n sehingga a_1+...+a_k ≡ 0 mod n gunakan Dirichlet. Latihan: pilih alat paling tepat untuk membuktikan ada dua titik dari 5 titik di persegi 1×1 yang berjarak ≤ 1/√2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai peta strategi pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu transisi ke metode olimpiade pada Rumpun 08 (Cassels, 2012, Bab III).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan Minkowski pada masalah diskrit tanpa membentuk kisi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar masalah pengepakan bola dan kisi kriptografi (LWE/SVP)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan peran modern geometri bilangan dalam ilmu komputer kontemporer (sekilas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan peran modern geometri bilangan dalam ilmu komputer kontemporer (sekilas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah Vektor Terpendek (SVP) sebagai dasar kriptografi pasca-kuantum</li>
    <li>Perbedaan dimensi kecil (mudah via Gauss/Minkowski) vs dimensi 500+ (sangat sulit)</li>
    <li>Kaitannya dengan standar modern</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam dimensi n besar, meskipun Teorema Minkowski menjamin keberadaan vektor pendek λ₁ ≤ √n·det(Λ)^{1/n}, menemukannya secara komputasional sangat sulit (Cassels, 2012, Bab VIII).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami perbedaan antara bukti eksistensi (Minkowski) dan algoritma pencarian. 2. Lihat lonjakan kesulitan seiring naiknya dimensi n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kisi Z^n, Minkowski menjamin ||v|| ≤ √n (faktanya λ₁ = 1). Pada kisi acak berdimensi 500, menemukan vektor terpendek itu menjadi asumsi keamanan kriptografi modern! Latihan: hitung batas atas √n untuk n = 16 dan n = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar wawasan; tidak membahas protokol kriptografi secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori klasik dengan teknologi masa kini (Cassels, 2012, Bab VIII).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena Minkowski membuktikan eksistensi vektor pendek maka algoritmanya mudah dicari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pencacahan titik kisi pada elips</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus terpadu pada daerah elips E(a, b) dan elips miring Q(x, y) ≤ M: pencacahan eksak, batas Minkowski, galat terhadap luas, serta penutup seluruh Rumpun 07.</p>
  <details>
  <summary><h3>A. Analisis lengkap elips standar x²/25 + y²/9 ≤ 1</h3></summary>
  <p><strong>Catatan:</strong> Mencacah seluruh titik kisi E(5, 3) secara eksak baris demi baris dan membandingkannya dengan luas πab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencacah seluruh titik kisi E(5, 3) secara eksak baris demi baris dan membandingkannya dengan luas πab.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas = 15π ≈ 47,12</li>
    <li>Titik sumbu: 1 + 10 + 6 = 17 titik</li>
    <li>Titik kuadran I: x=1→2, x=2→2, x=3→2, x=4→1, x=5→0 (7 buah) ⇒ total 17 + 4(7) = 45 titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada E(5, 3), |E(5, 3) ∩ Z²| = 45, dengan galat −2,12 terhadap luas 15π (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tiap kolom x = 1..5 memakai y_max = ⌊3√(1 − x²/25)⌋. 2. Jumlahkan kuadran I dan kalikan 4. 3. Tambahkan titik sumbu dan asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek batas x=3: 9/25 + 4/9 = 0,36 + 0,444 = 0,804 ≤ 1 (y=2 masuk!); cek x=4: 16/25 + 4/9 = 1,084 > 1 (y=2 di luar, y=1 masuk!). Total eksak = 45! Latihan: hitung ulang titik kisi pada batas ketat x²/25 + y²/9 < 1 (kurangi 4 titik di ujung sumbu: (±5, 0) dan (0, ±3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Satu kasus lengkap untuk memantapkan ketelitian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, 7, 8, dan 11 (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah titik ujung (3, 2) benar-benar berada di dalam atau tepat di batas elips.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi batas Nosarzewska pada E(5, 3)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keliling pendekatan Ramanujan untuk E(5, 3) dan mengecek apakah |45 − 47,12| jauh di dalam batas ±L/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung keliling pendekatan Ramanujan untuk E(5, 3) dan mengecek apakah |45 − 47,12| jauh di dalam batas ±L/2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Ramanujan: L ≈ π(a + b)(1 + 3h/(10 + √(4−3h))) dengan h = (a−b)²/(a+b)²</li>
    <li>Untuk a=5, b=3: h = 4/64 = 1/16, L ≈ 25,53</li>
    <li>Interval Nosarzewska: [34,36, 60,89] memuat eksak 45</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A − L/2 ≤ |E(a, b) ∩ Z²| ≤ A + L/2 + 1 berlaku untuk setiap elips (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A = πab. 2. Hitung L ≈ π(3(a+b) − √((3a+b)(a+3b))). 3. Bandingkan nilai eksak dengan [A − L/2, A + L/2 + 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan rumus pendek Ramanujan: 3(8) − √(18·14) = 24 − √252 ≈ 24 − 15,87 = 8,13 → L ≈ π(8,13) ≈ 25,53. Interval [47,12 − 12,77, 47,12 + 12,77 + 1] = [34,35, 60,89]. Eksak 45 aman di tengah! Latihan: hitung interval yang sama untuk E(4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan keliling Ramanujan memiliki galat < 0,01%.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keakuratan Bab 7 subbab D (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keliling elips sama dengan π(a + b) (terlalu kecil saat a >> b).</p>
  </details>
  <details>
  <summary><h3>C. Analisis lengkap elips miring x² + xy + 2y² ≤ 7</h3></summary>
  <p><strong>Catatan:</strong> Mencacah titik kisi eksak elips miring (D = 7), menghitung luas, dan memverifikasi batas minimum Minkowski.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencacah titik kisi eksak elips miring (D = 7), menghitung luas, dan memverifikasi batas minimum Minkowski.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskriminan D = 4(1)(2) − 1 = 7</li>
    <li>Luas = 2π(7)/√7 = 2π√7 ≈ 16,62</li>
    <li>Batas minimum Minkowski = (2/π)√7 ≈ 1,68 ⇒ min = 1 (tercapai di (±1, 0))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Q(x, y) = x² + xy + 2y² (D = 7), Q merepresentasikan norma di Z[(1 + √−7)/2] (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas y_max = √(4·1·7/7) = 2 → y ∈ {0, 1, 2}. 2. Selesaikan pertidaksamaan kuadrat x untuk tiap y. 3. Gunakan simetri 2-lipat (gandakan y > 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>y=0: x² ≤ 7 → {−2,−1,0,1,2} (5 titik). y=1: x²+x−5 ≤ 0 → x ∈ [−2,79, 1,79] → {−2,−1,0,1} (4 titik). y=2: x²+2x+1 ≤ 0 → (x+1)² ≤ 0 → {−1} (1 titik!). Total = 5 + 2(4+1) = 15 titik kisi! (Bandingkan luas 16,62, selisih −1,62). Latihan: pisahkan 15 titik tersebut berdasarkan normanya (0, 1, 2, 4, 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan langsung dengan norma d = −7 di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara indah Buku 31, Bab 3, Bab 6, dan Bab 8 (Stewart &amp; Tall, 2025, Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa titik batas tepat (−1, 2) yang menghasilkan x² + xy + 2y² = 1 − 2 + 8 = 7.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh penskalaan elips terhadap rasio eksak/luas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio |E(ka, kb) ∩ Z²| / (πk²ab) untuk k = 1, 2, 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rasio |E(ka, kb) ∩ Z²| / (πk²ab) untuk k = 1, 2, 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>k=1: E(3, 2) = 19, luas 6π ≈ 18,85 (rasio 1,008)</li>
    <li>k=2: E(6, 4) ≈ 75, luas 24π ≈ 75,40 (rasio ≈ 0,995)</li>
    <li>Pola konvergensi rasio menuju 1,000</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi rasio |tD ∩ Z²| / Area(tD) → 1 merupakan inti penaksiran volume oleh kisi (Cassels, 2012, Bab I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas untuk beberapa nilai skala k. 2. Hitung titik kisi eksak atau batas Nosarzewska. 3. Plot rasio mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada k = 1 (E(3, 2)): galat relatif +0,8%. Pada k = 10 (E(30, 20), luas ≈ 1885): galat relatif turun ke < 0,2%! Latihan: taksir batas maksimal galat relatif untuk E(30, 20) dengan L ≈ 158,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi konvergensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian empiris elips (Cassels, 2012, Bab I).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan galat absolut ikut mengecil menuju nol saat k membesar.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Rumpun 07 (Buku 31, 32, dan 33)</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh Rumpun 07 dengan menyatukan ketiga pilarnya: Lapangan Kuadrat, Lapangan Hingga, dan Geometri Bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup seluruh Rumpun 07 dengan menyatukan ketiga pilarnya: Lapangan Kuadrat, Lapangan Hingga, dan Geometri Bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 31: aljabar bilangan bulat O_{Q(√d)}, norma, dan unit Pell</li>
    <li>Buku 32: aljabar polinomial F[x] dan lapangan hingga F_{p^n}</li>
    <li>Buku 33: geometri kisi Λ, Teorema Minkowski, dan aproksimasi Diophantine</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga buku Rumpun 07 bersama-sama membangun jembatan dari teori bilangan elementer (Rumpun 01–06) menuju teori bilangan aljabar dan aplikasi modern (Cassels, 2012; Lidl &amp; Niederreiter, 2008; Stewart &amp; Tall, 2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami keterkaitan: Q(√d) ↔ F_p[x]/(f) ↔ kisi Minkowski di R². 2. Lakukan uji mandiri dari Bab 13–14 ketiga buku. 3. Bersiap melangkah ke Rumpun 08 (Aplikasi, Metode Olimpiade, dan Masalah Terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penyatuan: bilangan prima p = 5 terurai di Z[i] menjadi (2+i)(2−i) (Buku 31), karena x² + 1 = (x−2)(x−3) di F₅[x] (Buku 32), dan keberadaannya dijamin oleh cakram Minkowski berluas 2π·5 > 4·5 (Buku 33)! Latihan: ulangi sintesis tiga sudut pandang yang sama untuk prima p = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 33 dan Rumpun 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi estafet menuju Rumpun 08 (Blueprint Buku 34–39).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan ketiga bidang tersebut sebagai topik terpisah tanpa benang merah struktur bersama.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Cassels, J. W. S. (2012). <em>An Introduction to the Geometry of Numbers</em> (Classics in Mathematics). Springer. ISBN 978-3-642-62035-5. URL: https://books.google.com/books/about/An_Introduction_to_the_Geometry_of_Numbe.html?id=XyVrCQAAQBAJ</li>
  <li>Stewart, I., &amp; Tall, D. (2025). <em>Algebraic Number Theory and Fermat's Last Theorem</em> (5th ed.). Chapman &amp; Hall / Routledge. ISBN 978-1-032-61093-1. URL: https://www.routledge.com/Algebraic-Number-Theory-and-Fermats-Last-Theorem/Stewart-Tall/p/book/9781032610931</li>
  <li>Lidl, R., &amp; Niederreiter, H. (2008). <em>Finite Fields</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-06567-2. URL: https://www.cambridge.org/gb/universitypress/subjects/mathematics/algebra/finite-fields-2nd-edition</li>
</ol>
