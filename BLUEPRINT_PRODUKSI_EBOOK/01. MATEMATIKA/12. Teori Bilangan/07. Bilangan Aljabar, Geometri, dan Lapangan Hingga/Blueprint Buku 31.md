<h1>Lapangan Bilangan Kuadrat, Unit, dan Normnya</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 07. Bilangan Aljabar, Geometri, dan Lapangan Hingga | Berkas: Blueprint Buku 31.md | Level: Sarjana Awal / Olimpiade Lanjut | Struktur: 18 Bab, 92 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan pemahaman mendalam tentang lapangan bilangan kuadrat Q(√d), sifat konjugat, jejak, dan norma multiplikatif, klasifikasi gelanggang bilangan bulat aljabar O_{Q(√d)}, penentuan grup unit (berhingga untuk d &lt; 0 dan dibangkitkan unit fundamental untuk d &gt; 0 via persamaan Pell), uji ketakteruraian beserta kegagalan faktorisasi tunggal di domain non-UFD, hingga kajian kasus terpadu pada Q(√2).</p>

<p><strong>Batas Cakupan:</strong> Berfokus pada lapangan kuadratik berderajat 2 atas Q, norma, unit, dan persamaan Pell terkait. Perluasan polinomial atas lapangan hingga diserahkan ke Buku 32, geometri bilangan dan teorema Minkowski ke Buku 33, serta teori kelas ideal Dedekind penuh dan Teorema Unit Dirichlet berderajat ≥ 3 ke literatur lanjut.</p>

<h2>Daftar Bab Buku 31</h2>
<ol>
  <li>Bab 1: Gagasan lapangan bilangan kuadrat (5 subbab)</li>
  <li>Bab 2: Konjugat dan norma (6 subbab)</li>
  <li>Bab 3: Sifat multiplikatif norma (5 subbab)</li>
  <li>Bab 4: Bilangan bulat aljabar (5 subbab)</li>
  <li>Bab 5: Unit bernorma satu (5 subbab)</li>
  <li>Bab 6: Unit bernorma minus satu (5 subbab)</li>
  <li>Bab 7: Menemukan unit dari Pell (6 subbab)</li>
  <li>Bab 8: Kelompok unit dan pembangkitnya (5 subbab)</li>
  <li>Bab 9: Norma dan keteruraian (5 subbab)</li>
  <li>Bab 10: Tafsiran unit pada penyelesaian persamaan (5 subbab)</li>
  <li>Bab 11: Tabel unit kecil (5 subbab)</li>
  <li>Bab 12: Kesalahan umum lapangan kuadrat (5 subbab)</li>
  <li>Bab 13: Latihan norma (5 subbab)</li>
  <li>Bab 14: Latihan unit (5 subbab)</li>
  <li>Bab 15: Soal cerita menyusun solusi dari unit (5 subbab)</li>
  <li>Bab 16: Menaksir banyak solusi (5 subbab)</li>
  <li>Bab 17: Lapangan kuadrat dan Pell (5 subbab)</li>
  <li>Bab 18: Kajian kasus unit pada lapangan akar dua (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan lapangan bilangan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan lapangan Q(√d) untuk bilangan bulat bebas kuadrat d, struktur ruang vektor berdimensi 2 atas Q, serta pembedaan lapangan real dan imajiner.</p>
  <details>
  <summary><h3>A. Definisi bilangan bebas kuadrat dan lapangan Q(√d)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat d ≠ 0, 1 bebas kuadrat dan konstruksi himpunan {a + b√d : a, b ∈ Q}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat d ≠ 0, 1 bebas kuadrat dan konstruksi himpunan {a + b√d : a, b ∈ Q}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat bilangan bulat d bebas kuadrat (tidak habis dibagi kuadrat bilangan prima p²)</li>
    <li>Ketetapan ketertutupan penjumlahan, pengurangan, perkalian, dan pembagian</li>
    <li>Alasan Q(√d) merupakan perluasan kuadratik berderajat 2 atas Q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapangan kuadrat Q(√d) = {a + b√d | a, b ∈ Q} dengan d ∈ Z, d ≠ 1, bebas kuadrat (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan d ke bilangan prima; pastikan semua eksponen bernilai 1. 2. Tulis elemen sebagai pasangan (a, b). 3. Untuk invers (a + b√d)⁻¹, kalikan pembilang dan penyebut dengan (a − b√d) sehingga diperoleh (a − b√d)/(a² − db²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√5), invers dari 3 + √5 adalah (3 − √5)/(9 − 5) = (3 − √5)/4. Latihan: tentukan invers dari 2 − √7 dalam Q(√7) dan nyatakan dalam bentuk a + b√7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan berderajat 3 atau lebih (kubik/siklotomik).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari teori keterbagian dan bilangan rasional; menjadi dasar definisi konjugat pada Bab 2 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai d = 8 atau d = 12 yang tidak bebas kuadrat sehingga √8 = 2√2 mengulang lapangan Q(√2).</p>
  </details>
  <details>
  <summary><h3>B. Basis {1, √d} dan ketunggalan representasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap elemen Q(√d) memiliki tepat satu pasangan koordinat rasional (a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap elemen Q(√d) memiliki tepat satu pasangan koordinat rasional (a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakrasionalan √d saat d bebas kuadrat</li>
    <li>Pembuktian kebebasan linier himpunan {1, √d} atas Q</li>
    <li>Operasi aljabar berbasis koordinat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a₁ + b₁√d = a₂ + b₂√d dengan a_i, b_i ∈ Q, maka a₁ = a₂ dan b₁ = b₂ (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Andaikan b₁ ≠ b₂, maka √d = (a₂ − a₁)/(b₁ − b₂) ∈ Q. 2. Kontradiksi dengan sifat √d irasional untuk d bebas kuadrat. 3. Simpulkan b₁ = b₂ dan a₁ = a₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x + 2√3 = 5 + y√3 dengan x, y ∈ Q, maka langsung diperoleh x = 5 dan y = 2. Latihan: buktikan bahwa {1 + √2, 1 − √2} juga membentuk basis Q(√2) atas Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Basis integral O_{Q(√d)} yang berbeda saat d ≡ 1 (mod 4) ditunda ke Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung sifat terdefinisi-baik dari peta konjugat pada Bab 2 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira a + b√d = 0 dapat dipenuhi oleh bilangan rasional tak nol a, b.</p>
  </details>
  <details>
  <summary><h3>C. Lapangan kuadrat real versus imajiner</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat dasar Q(√d) untuk d > 0 (tertanam di R) dan d < 0 (tertanam di C \ R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat dasar Q(√d) untuk d > 0 (tertanam di R) dan d < 0 (tertanam di C \ R).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Embedding lapangan real σ₁, σ₂ : Q(√d) → R saat d > 0</li>
    <li>Embedding kompleks konjugat saat d < 0</li>
    <li>Implikasi geometris terhadap ukuran himpunan unit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q(√d) disebut lapangan kuadrat real jika d > 0 dan imajiner jika d < 0 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda d. 2. Jika d > 0, nilai √d bersifat real sehingga urutan (<, >) terwarisi dari R. 3. Jika d < 0, √d = i√|d| dan norma selalu tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Q(√2) dan Q(√3) adalah lapangan real (berunit tak hingga), sedangkan Q(√−1) = Q(i) dan Q(√−5) adalah lapangan imajiner (berunit hingga). Latihan: klasifikasikan d = −3, 6, −11, dan 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji topologi kompleks maupun fungsi analitik atas C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung Bab 5–6 tentang unit bernorma ±1 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda ketidaksamaan a < b secara langsung pada elemen Q(√−2).</p>
  </details>
  <details>
  <summary><h3>D. Aritmetika penjumlahan dan perkalian elemen</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan operasi aljabar pada Q(√d) secara sistematis beserta hukum distributif dan asosiatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan operasi aljabar pada Q(√d) secara sistematis beserta hukum distributif dan asosiatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perkalian (a + b√d)(c + e√d)</li>
    <li>Komponen rasional dan komponen √d</li>
    <li>Pengecekan hukum gelanggang komutatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(a + b√d)(c + e√d) = (ac + bde) + (ae + bc)√d (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan keempat pasangan suku. 2. Ganti (√d)² dengan d. 3. Kumpulkan suku tanpa √d dan suku berkoefisien √d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Q(√6): (2 + √6)(3 − 2√6) = (6 − 12) + (−4 + 3)√6 = −6 − √6. Latihan: hitung (4 + 3√5)² − (4 − 3√5)² dalam Q(√5).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan notasi matriks representasi reguler.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kelancaran hitung sebelum memasuki konjugat dan norma di Bab 2 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan tanda negatif saat mengganti (√−5)² dengan −5.</p>
  </details>
  <details>
  <summary><h3>E. Isomorfisme lapangan dan keunikan d bebas kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa Q(√d₁) ≅ Q(√d₂) jika dan hanya jika d₁ = d₂ untuk d₁, d₂ bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa Q(√d₁) ≅ Q(√d₂) jika dan hanya jika d₁ = d₂ untuk d₁, d₂ bebas kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta isomorfisme lapangan φ</li>
    <li>Syarat d₁d₂ merupakan kuadrat sempurna</li>
    <li>Eliminasi duplikasi representasi lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q(√d₁) ≅ Q(√d₂) ⇔ d₁/d₂ ∈ (Q×)²; untuk bebas kuadrat berarti d₁ = d₂ (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis d₁ = k²d₁' dan d₂ = m²d₂' dengan bagian bebas kuadrat. 2. Bandingkan d₁' dan d₂'. 3. Jika sama, lapangan identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Q(√18) identik dengan Q(√2) karena 18 = 3²·2, sedangkan Q(√2) tidak isomorfik dengan Q(√3) karena 2·3 = 6 bukan kuadrat. Latihan: kelompokkan {Q(√12), Q(√27), Q(√20), Q(√45)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Grup Galois penuh untuk perluasan derajat tinggi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan ketepatan indeks d di seluruh tabel Bab 11 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Q(√2) dan Q(√6) isomorfik karena keduanya berderajat 2 atas Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konjugat dan norma</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan automorfisme konjugat, jejak (trace), dan norma beserta peran dasarnya dalam menguji keterbagian dan unit.</p>
  <details>
  <summary><h3>A. Konjugat lapangan dan sifat involusi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan peta konjugat α ↦ ᾱ = a − b√d dan membuktikan sifat automorfisme berorde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan peta konjugat α ↦ ᾱ = a − b√d dan membuktikan sifat automorfisme berorde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi ᾱ = a − b√d untuk α = a + b√d</li>
    <li>Sifat (ᾱ)̄ = α (involusi)</li>
    <li>Kekalan penjumlahan dan perkalian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjugat dari α = a + b√d adalah ᾱ = a − b√d; berlaku <span style="text-decoration:overline">α + β</span> = ᾱ + β̄ dan <span style="text-decoration:overline">αβ</span> = ᾱβ̄ (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan bagian rasional a. 2. Balik tanda koefisien √d menjadi −b. 3. Periksa bahwa α = ᾱ jika dan hanya jika α ∈ Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Q(√11), konjugat 5 − 2√11 adalah 5 + 2√11, dan hasil kalinya 25 − 44 = −19 ∈ Q. Latihan: buktikan bahwa konjugat dari (1 + √3)/(2 − √3) sama dengan (1 − √3)/(2 + √3).</p>
  <h4>Batas Cakupan</h4>
  <p>Konjugat Galois untuk perluasan derajat n > 2 tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mendefinisikan norma dan jejak pada subbab B–C (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan konjugat lapangan real Q(√2) dengan konjugat kompleks (konjugat kompleks 1 + √2 tetap 1 + √2, bukan 1 − √2).</p>
  </details>
  <details>
  <summary><h3>B. Jejak (trace) elemen lapangan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jejak Tr(α) = α + ᾱ dan mengaitkannya dengan polinomial minimal α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jejak Tr(α) = α + ᾱ dan mengaitkannya dengan polinomial minimal α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi Tr(α) = α + ᾱ = 2a</li>
    <li>Linieritas jejak atas Q</li>
    <li>Koefisien tengah polinomial karakteristik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α = a + b√d, Tr(α) = α + ᾱ = 2a ∈ Q (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan α dan ᾱ sehingga suku ±b√d saling meniadakan. 2. Periksa Tr(α + β) = Tr(α) + Tr(β) dan Tr(qα) = q Tr(α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√13), α = (3 + √13)/2 memiliki Tr(α) = 3 ∈ Z. Latihan: hitung jejak dari α = 4 − 7√2 dan β = (5 + √21)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Trace map umum untuk ekstensi medan berhingga ada di Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai bersama norma untuk mengidentifikasi bilangan bulat aljabar di Bab 4 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 sehingga menulis Tr(a + b√d) = a alih-alih 2a.</p>
  </details>
  <details>
  <summary><h3>C. Norma aljabar N(α) = α·ᾱ</h3></summary>
  <p><strong>Catatan:</strong> Menghitung norma kuadratik sebagai hasil kali elemen dengan konjugatnya dan menafsirkan tandanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung norma kuadratik sebagai hasil kali elemen dengan konjugatnya dan menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi N(α) = αᾱ = a² − db²</li>
    <li>Tanda norma pada d < 0 (selalu ≥ 0) vs d > 0 (bisa negatif)</li>
    <li>Kriteria N(α) = 0 ⇔ α = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N(a + b√d) = (a + b√d)(a − b√d) = a² − db² ∈ Q (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuadratkan bagian rasional a. 2. Kurangi d kali kuadrat koefisien b. 3. Pastikan N(α) = 0 hanya terjadi saat a = b = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q(√−5), N(2 + √−5) = 4 + 5 = 9; di Q(√2), N(1 + √2) = 1 − 2 = −1. Latihan: hitung norma dari 3 + 2√−2 dan 5 − 2√6.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk norma kubik tidak tercakup di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung Bab 3 tentang multiplikativitas norma (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira N(α) harus selalu bernilai tak negatif ketika d > 0.</p>
  </details>
  <details>
  <summary><h3>D. Polinomial karakteristik dan minimal elemen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun polinomial monik berderajat ≤ 2 yang dipenuhi α memakai Tr(α) dan N(α).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun polinomial monik berderajat ≤ 2 yang dipenuhi α memakai Tr(α) dan N(α).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x² − Tr(α)x + N(α) = 0</li>
    <li>Pembedaan α ∈ Q (derajat 1) dan α ∉ Q (derajat 2)</li>
    <li>Hubungan dengan definisi bilangan bulat aljabar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap α ∈ Q(√d) memenuhi x² − Tr(α)x + N(α) = 0 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Tr(α) dan N(α). 2. Bentuk f(x) = x² − Tr(α)x + N(α). 3. Periksa koefisien f(x) apakah berada di Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = (1 + √5)/2: Tr(α) = 1 dan N(α) = −1, sehingga polinomial minimalnya x² − x − 1 = 0. Latihan: tentukan polinomial minimal dari (1 + √−7)/2 dan 2 − √3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji polinomial minimal untuk elemen primitif derajat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjadi kriteria keanggotaan bilangan bulat aljabar di Bab 4 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada koefisien jejak (menulis x² + Tr(α)x + N(α) alih-alih −Tr(α)x).</p>
  </details>
  <details>
  <summary><h3>E. Invers elemen menggunakan konjugat dan norma</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksplisit α⁻¹ = ᾱ / N(α) untuk α ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus eksplisit α⁻¹ = ᾱ / N(α) untuk α ≠ 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas α · (ᾱ / N(α)) = 1</li>
    <li>Keunggulan metode norma dibanding sistem linier</li>
    <li>Pengujian invers di dalam Z[√d]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α ≠ 0 di Q(√d), berlaku α⁻¹ = ᾱ / N(α) (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ᾱ dan N(α). 2. Pastikan N(α) ≠ 0. 3. Bagi masing-masing komponen ᾱ dengan N(α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = 5 + 2√6, N(α) = 25 − 24 = 1, maka α⁻¹ = 5 − 2√6 ∈ Z[√6]. Untuk α = 3 + √2, N(α) = 7, maka α⁻¹ = (3 − √2)/7 ∉ Z[√2]. Latihan: tentukan invers 4 + √15 dan 2 + √−3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk elemen tak nol dalam lapangan kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung syarat N(u) = ±1 untuk unit di Bab 5–6 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah hasil pembagian oleh N(α) tetap berupa bilangan bulat aljabar saat mencari unit.</p>
  </details>
  <details>
  <summary><h3>F. Sifat norma pada elemen rasional dan konjugat</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa N(q) = q² untuk q ∈ Q dan N(ᾱ) = N(α) untuk setiap α ∈ Q(√d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa N(q) = q² untuk q ∈ Q dan N(ᾱ) = N(α) untuk setiap α ∈ Q(√d).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus khusus b = 0 menghasilkan N(q) = q²</li>
    <li>Kesamaan N(ᾱ) = ᾱ·α = N(α)</li>
    <li>Penerapan N(qα) = q²N(α)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap q ∈ Q dan α ∈ Q(√d), berlaku N(q) = q², N(qα) = q²N(α), dan N(ᾱ) = N(α) (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan b = 0 ke a² − db². 2. Substitusikan ᾱ = a − b√d ke rumus norma. 3. Faktor keluar skalar q² saat menghitung N(qα).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√7), N(3(2 + √7)) = 9·(4 − 7) = −27, sama dengan N(6 + 3√7) = 36 − 63 = −27. Latihan: verifikasi N(2ᾱ) = 4N(α) untuk α = 5 − 2√3 di Q(√3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji norma perluasan derajat lebih tinggi (qⁿ).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan norma di Bab 3 dan Bab 13 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis N(qα) = q·N(α) alih-alih q²·N(α).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat multiplikatif norma</h2></summary>
<p><strong>Catatan:</strong> Membuktikan sifat N(αβ) = N(α)N(β) dan menggunakannya untuk menurunkan identitas Diophantine, uji keterbagian, serta batasan faktor.</p>
  <details>
  <summary><h3>A. Bukti formal multiplikativitas N(αβ) = N(α)N(β)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat multiplikatif langsung dari kekalan perkalian peta konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sifat multiplikatif langsung dari kekalan perkalian peta konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas (αβ)̄ = ᾱβ̄</li>
    <li>Hukum komutatif perkalian di Q(√d)</li>
    <li>Generalisasi N(αⁿ) = N(α)ⁿ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N(αβ) = (αβ)(αβ)̄ = (αᾱ)(ββ̄) = N(α)N(β) (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis N(αβ) memakai definisi konjugat. 2. Gunakan sifat homomorfisme konjugat. 3. Susun ulang faktor menjadi N(α)N(β).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q(√−1), α = 1 + 2i (N=5) dan β = 2 + i (N=5) menghasilkan αβ = 5i dengan N(5i) = 25 = 5×5. Latihan: verifikasi N(α³) = N(α)³ untuk α = 1 + √2.</p>
  <h4>Batas Cakupan</h4>
  <p>Determinan matriks representasi reguler hanya disinggung singkat di subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membuktikan kriteria unit N(u) = ±1 dan uji keteruraian di Bab 9 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira norma bersifat aditif, padahal umumnya N(α + β) ≠ N(α) + N(β).</p>
  </details>
  <details>
  <summary><h3>B. Norma sebagai alat pembangkit identitas Brahmagupta–Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sifat multiplikatif norma menjadi identitas jumlah/selisih kuadrat klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah sifat multiplikatif norma menjadi identitas jumlah/selisih kuadrat klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (a² + b²)(c² + e²) = (ac − be)² + (ae + bc)²</li>
    <li>Versi umum (a² − db²)(c² − de²) = (ac + bde)² − d(ae + bc)²</li>
    <li>Cara cepat membangkitkan solusi baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d = −1 diperoleh identitas Brahmagupta–Fibonacci; untuk d > 0 diperoleh komposisi solusi persamaan Pell (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih dua elemen dengan norma kecil. 2. Kalikan keduanya di Q(√d). 3. Ambil norma kedua ruas untuk menghasilkan identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari N(2 + i) = 5 dan N(3 + 2i) = 13: (2+i)(3+2i) = 4 + 7i, sehingga 65 = 4² + 7² (dan dari (2−i)(3+2i)=8+i diperoleh 65 = 8² + 1²). Latihan: nyatakan 13×17 = 221 sebagai jumlah dua kuadrat dengan dua cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Komposisi Gauss penuh atas bentuk kuadrat biner berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori norma langsung dengan Bab 7 tentang solusi Pell (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat memilih konjugat salah satu faktor sehingga dua cara dekomposisi menghasilkan pasangan sama.</p>
  </details>
  <details>
  <summary><h3>C. Implikasi keterbagian: α | β ⇒ N(α) | N(β)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keterbagian dalam gelanggang O_{Q(√d)} turun menjadi keterbagian bilangan bulat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana keterbagian dalam gelanggang O_{Q(√d)} turun menjadi keterbagian bilangan bulat biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi α | β dalam O_{Q(√d)}</li>
    <li>Syarat perlu N(α) | N(β) dalam Z</li>
    <li>Ketidakberlakuan kebalikannya secara umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika β = αγ dengan α, β, γ ∈ O_{Q(√d)}, maka N(β) = N(α)N(γ) sehingga N(α) | N(β) di Z (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(α) dan N(β). 2. Jika N(α) ∤ N(β), simpulkan seketika α ∤ β. 3. Jika N(α) | N(β), periksa apakah β/α benar-benar berada di O_{Q(√d)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], N(2) = 4 dan N(1 + √−5) = 6; karena 4 ∤ 6, maka 2 ∤ (1 + √−5). Contoh tandingan kebalikan: N(1+2i)=5 membagi N(2+i)=5, namun (2+i)/(1+2i) = (4−3i)/5 ∉ Z[i]. Latihan: uji apakah 1 + √−2 membagi 3 + √−2 di Z[√−2].</p>
  <h4>Batas Cakupan</h4>
  <p>Keterbagian ideal dibahas di buku lanjutan teori bilangan aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menguji ketakteruraian di Bab 9 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan α | β hanya karena N(α) | N(β) tanpa mengecek hasil bagi β/α.</p>
  </details>
  <details>
  <summary><h3>D. Representasi matriks 2×2 dan kaitan dengan determinan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan perkalian oleh α = a + b√d pada basis {1, √d} dengan matriks M_α dan determinannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan perkalian oleh α = a + b√d pada basis {1, √d} dengan matriks M_α dan determinannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks M_α = [[a, db], [b, a]]</li>
    <li>Trace(M_α) = Tr(α) dan det(M_α) = N(α)</li>
    <li>Bukti alternatif multiplikativitas lewat det(AB) = det(A)det(B)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta α ↦ M_α adalah monomorfisme gelanggang Q(√d) → M₂(Q) dengan det(M_α) = a² − db² = N(α) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung α·1 = a + b√d (kolom 1) dan α·√d = db + a√d (kolom 2). 2. Susun matriks 2×2. 3. Ambil trace dan determinan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = 3 + 2√2, M_α = [[3, 4], [2, 3]] memiliki det(M_α) = 9 − 8 = 1 dan Tr(M_α) = 6. Latihan: tuliskan matriks M_α untuk α = 2 − √5 dan cek det(M_α²) = det(M_α)².</p>
  <h4>Batas Cakupan</h4>
  <p>Teori matriks umum diasumsikan sebagai prasyarat aljabar linier.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya intuisi geometris untuk Bab 7 dan Buku 33 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan faktor d pada baris/kolom yang keliru dalam matriks M_α.</p>
  </details>
  <details>
  <summary><h3>E. Norma elemen berpangkat dan pembatasan faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan bahwa setiap faktor tak unit α dari bilangan bulat p memenuhi |N(α)| ∈ {p, p²} untuk p prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan bahwa setiap faktor tak unit α dari bilangan bulat p memenuhi |N(α)| ∈ {p, p²} untuk p prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus p = αβ dengan α, β tak unit</li>
    <li>Konsekuensi N(α) = ±p</li>
    <li>Penerapan pada persamaan x² − dy² = ±p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p prima di Z terurai sebagai p = αβ (tak unit) dalam O_{Q(√d)}, maka N(α) = ±p dan N(β) = ±p (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil norma: p² = N(α)N(β). 2. Karena α, β bukan unit, |N(α)|, |N(β)| > 1. 3. Simpulkan |N(α)| = |N(β)| = p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[i], karena 13 = 3² + 2², diperoleh 13 = (3+2i)(3−2i) dengan N(3±2i) = 13. Sebaliknya di Z[i], 3 tak terurai karena x² + y² = 3 tak punya solusi bulat. Latihan: selidiki keteruraian p = 17 di Z[i] dan p = 3 di Z[√−2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan hukum splitting/ramifikasi ideal prima (Dedekind).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani sifat multiplikatif ke analisis ketakteruraian Bab 9 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mempertimbangkan tanda negatif (−p) saat d > 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bilangan bulat aljabar</h2></summary>
<p><strong>Catatan:</strong> Menentukan gelanggang bilangan bulat O_{Q(√d)} dan menjelaskan munculnya faktor setengah untuk d ≡ 1 (mod 4).</p>
  <details>
  <summary><h3>A. Definisi bilangan bulat aljabar dan sifat gelanggang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan bulat aljabar sebagai akar polinomial monik berkoefisien bulat Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan bilangan bulat aljabar sebagai akar polinomial monik berkoefisien bulat Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat monik (koefisien tertinggi = 1) di Z[x]</li>
    <li>Kesetaraan α ∈ O_{Q(√d)} ⇔ Tr(α), N(α) ∈ Z</li>
    <li>Sifat O_{Q(√d)} ∩ Q = Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α ∈ Q(√d) adalah bilangan bulat aljabar jika dan hanya jika Tr(α) ∈ Z dan N(α) ∈ Z (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk α = a + b√d, periksa 2a ∈ Z dan a² − db² ∈ Z. 2. Simpulkan a = u/2, b = v/2 dengan u, v ∈ Z dan u² − dv² ≡ 0 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>α = (1 + √5)/2 memenuhi Tr = 1 ∈ Z dan N = −1 ∈ Z, sehingga α ∈ O_{Q(√5)}. Sebaliknya (1 + √2)/2 memiliki N = −1/4 ∉ Z. Latihan: uji keanggotaan (1 + √−3)/2 dan (1 + √−5)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penutupan jumlah/hasil kali bilangan bulat aljabar derajat umum tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari klasifikasi dua kasus d mod 4 pada subbab B–C (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pecahan dengan penyebut 2 bukan bilangan bulat aljabar.</p>
  </details>
  <details>
  <summary><h3>B. Kasus d ≡ 2 atau 3 (mod 4): gelanggang Z[√d]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa saat d ≡ 2 atau 3 (mod 4), bilangan bulat aljabar tepat berbentuk a + b√d dengan a, b ∈ Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa saat d ≡ 2 atau 3 (mod 4), bilangan bulat aljabar tepat berbentuk a + b√d dengan a, b ∈ Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis residu kuadrat mod 4 (hanya 0 dan 1)</li>
    <li>Eliminasi kemungkinan u, v ganjil</li>
    <li>Basis integral {1, √d}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d ≡ 2, 3 (mod 4), maka O_{Q(√d)} = Z[√d] = {a + b√d | a, b ∈ Z} (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis u² − dv² ≡ 0 (mod 4). 2. Jika v ganjil maka v² ≡ 1 (mod 4), sehingga u² ≡ d ≡ 2 atau 3 (mod 4), mustahil. 3. Maka v dan u keduanya genap, sehingga a, b ∈ Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 2, 3, 6, 7, −1, −2, −5, gelanggang bilangannya masing-masing adalah Z[√2], Z[√3], Z[√6], Z[√7], Z[i], Z[√−2], Z[√−5]. Latihan: verifikasi tidak ada solusi u, v ganjil untuk u² − 3v² ≡ 0 (mod 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan diskriminan lapangan 4d dirangkum di subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan pencarian unit untuk lapangan seperti Q(√2) dan Q(√3) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasukkan (1 + √3)/2 sebagai elemen bilangan bulat aljabar.</p>
  </details>
  <details>
  <summary><h3>C. Kasus d ≡ 1 (mod 4): gelanggang Z[(1+√d)/2]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa saat d ≡ 1 (mod 4), muncul basis integral {1, ω} dengan ω = (1 + √d)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa saat d ≡ 1 (mod 4), muncul basis integral {1, ω} dengan ω = (1 + √d)/2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paritas sama u ≡ v (mod 2)</li>
    <li>Definisi ω = (1 + √d)/2 dan persamaan ω² − ω − (d−1)/4 = 0</li>
    <li>Contoh klasik bilangan bulat Eisenstein Z[ω] (d = −3) dan cincin emas (d = 5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d ≡ 1 (mod 4), maka O_{Q(√d)} = Z[ω] = {a + bω | a, b ∈ Z}, dengan ω = (1 + √d)/2 (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis u² − dv² ≡ u² − v² ≡ 0 (mod 4), sehingga u ≡ v (mod 2). 2. Jika keduanya ganjil, tulis u = 2a + 1, v = 2b + 1, menghasilkan (a − b) + (2b + 1)ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 5, ω = (1 + √5)/2 adalah unit fundamental dengan N(ω) = −1. Pada d = −3, ω = (1 + √−3)/2 memiliki N(ω) = 1 (akar keenam satuan). Latihan: nyatakan (3 + 5√13)/2 dalam basis {1, (1 + √13)/2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan Z[(1+√d)/2] untuk teori kelas ideal di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menganalisis unit setengah bulat pada Q(√5), Q(√13), Q(√21) (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira unit fundamental Q(√5) adalah 2 + √5 padahal sebenarnya φ = (1 + √5)/2 yang lebih kecil (φ³ = 2 + √5).</p>
  </details>
  <details>
  <summary><h3>D. Diskriminan lapangan kuadrat D</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan diskriminan D untuk kedua kasus modulo 4 dan menafsirkan kegunaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan diskriminan D untuk kedua kasus modulo 4 dan menafsirkan kegunaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus D = d jika d ≡ 1 (mod 4) dan D = 4d jika d ≡ 2, 3 (mod 4)</li>
    <li>Hitung lewat det([[1, ω], [1, ω̄]])²</li>
    <li>Diskriminan sebagai indeks ukuran kisi O_{Q(√d)}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D = d (d ≡ 1 mod 4) dan D = 4d (d ≡ 2, 3 mod 4) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan basis integral {1, ω}. 2. Hitung (ω − ω̄)². 3. Periksa tanda D sama dengan tanda d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>D(Q(√5)) = 5, D(Q(√−3)) = −3, D(Q(√−1)) = −4, dan D(Q(√2)) = 8. Latihan: hitung diskriminan dari Q(√−7), Q(√−5), dan Q(√17).</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan diskriminan dengan ramifikasi prima tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat struktur kisi dengan Geometri Bilangan di Buku 33 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis D = d untuk d = −1 atau d = 2 alih-alih 4d.</p>
  </details>
  <details>
  <summary><h3>E. Basis integral dan indeks subgelanggang Z[√d] dalam O_{Q(√d)}</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan Z[√d] sebagai subgelanggang berindeks 2 di dalam O_{Q(√d)} ketika d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Z[√d] sebagai subgelanggang berindeks 2 di dalam O_{Q(√d)} ketika d ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks [O_{Q(√d)} : Z[√d]] = 2 saat d ≡ 1 (mod 4)</li>
    <li>Kegagalan faktorisasi tertentu jika hanya memakai Z[√d]</li>
    <li>Contoh nyata pada d = −3 dan d = 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika d ≡ 1 (mod 4), Z[√d] ⊂ O_{Q(√d)} adalah subgelanggang berindeks 2 (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan luas sel dasar kedua kisi. 2. Identifikasi elemen setengah bulat yang hilang dari Z[√d]. 3. Tunjukkan perbedaan sifat unit atau faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−3], 4 = 2×2 = (1+√−3)(1−√−3) tampak tidak unik karena ω = (1+√−3)/2 tidak termasuk; di O_{Q(√−3)} = Z[ω], faktorisasi tersebut unik (up to units). Latihan: periksa apakah (3 + √13)/2 merupakan unit di O_{Q(√13)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Orde non-maksimal umum (conductor f > 1) hanya disinggung sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengingat wajib saat mencari unit pada Bab 5–8 (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencari solusi bulat x² − dy² = ±1 untuk d ≡ 1 (mod 4) sehingga melewatkan unit dengan penyebut 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Unit bernorma satu</h2></summary>
<p><strong>Catatan:</strong> Membuktikan kriteria unit N(u) = ±1 dan mengklasifikasi lengkap seluruh unit bernorma +1 pada lapangan kuadrat imajiner maupun real.</p>
  <details>
  <summary><h3>A. Bukti kriteria u unit ⇔ N(u) = ±1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan antara keterbalikan elemen dalam O_{Q(√d)} dan nilai norma ±1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan antara keterbalikan elemen dalam O_{Q(√d)} dan nilai norma ±1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi grup unit O_{Q(√d)}×</li>
    <li>Arah (⇒) menggunakan multiplikativitas N(uv) = N(1) = 1</li>
    <li>Arah (⇐) menggunakan u⁻¹ = ±ū ∈ O_{Q(√d)}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u ∈ O_{Q(√d)} adalah unit jika dan hanya jika N(u) = ±1 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika uv = 1 di O_{Q(√d)}, maka N(u)N(v) = 1 di Z sehingga N(u) = ±1. 2. Jika N(u) = ±1, maka u·(±ū) = 1 dengan ±ū ∈ O_{Q(√d)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Z[√3], 2 + √3 adalah unit karena N(2 + √3) = 4 − 3 = 1, sehingga inversnya 2 − √3 ∈ Z[√3]. Latihan: uji apakah 5 + 2√6 dan 4 + √14 merupakan unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Grup unit untuk lapangan berderajat ≥ 3 (Teorema Unit Dirichlet umum) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 6 (unit bernorma −1) dan Bab 7 (solusi Pell) (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elemen dengan N(u) = ±1 di Q(√d) pasti unit di O_{Q(√d)} tanpa memastikan u ∈ O_{Q(√d)}.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi lengkap unit lapangan kuadrat imajiner (d < 0)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara eksak seluruh grup unit O_{Q(√d)}× untuk setiap d < 0 bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara eksak seluruh grup unit O_{Q(√d)}× untuk setiap d < 0 bebas kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kasus: d = −1 (4 unit), d = −3 (6 unit), dan d < −3 (2 unit)</li>
    <li>Ketidakmungkinan N(u) = −1 saat d < 0</li>
    <li>Analisis batas a² + |d|b² = 1 atau u² + |d|v² = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>O_{Q(√d)}× = {±1, ±i} (d = −1); {±1, ±ω, ±ω²} (d = −3); dan {±1} (semua d < −3) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk d ≡ 2, 3 (mod 4), selesaikan a² + |d|b² = 1. 2. Untuk d ≡ 1 (mod 4), selesaikan u² + |d|v² = 4. 3. Daftarkan seluruh pasangan (a, b) atau (u, v).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√−7) (d ≡ 1 mod 4): u² + 7v² = 4 hanya memiliki solusi (±2, 0), sehingga unitnya hanya {±1}. Latihan: buktikan bahwa Z[√−5] hanya memiliki dua unit yaitu {±1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kasus d < 0 (norma definit positif).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding kontras terhadap kasus real yang berjumlah tak hingga di Bab 7 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa dua unit tambahan ±(1 + √−3)/2 dan ±(1 − √−3)/2 saat d = −3.</p>
  </details>
  <details>
  <summary><h3>C. Unit bernorma +1 pada lapangan kuadrat real</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi solusi bulat (x, y) pada x² − dy² = 1 sebagai unit bernorma +1 dalam Z[√d].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi solusi bulat (x, y) pada x² − dy² = 1 sebagai unit bernorma +1 dalam Z[√d].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan empat tanda (±x ± y√d)</li>
    <li>Pangkat unit uⁿ tetap bernorma +1</li>
    <li>Sifat tertutup grup unit bernorma positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan U⁺ = {u ∈ O_{Q(√d)}× | N(u) = +1} adalah subgrup dari O_{Q(√d)}× (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa N(1) = 1. 2. Jika N(u) = N(v) = 1 maka N(uv) = 1 dan N(u⁻¹) = 1. 3. Cari solusi terkecil dengan x, y > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Z[√7], 8 + 3√7 bernorma 64 − 63 = 1; kuadratnya 127 + 48√7 juga bernorma 16129 − 16128 = 1. Latihan: cari unit terkecil > 1 bernorma +1 dalam Z[√11].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis khusus eksistensi solusi Pell x² − dy² = 1 dirinci di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi separuh dari struktur grup penuh yang dilengkapi oleh Bab 6 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya ada empat unit (±x ± y√d) saat d > 0.</p>
  </details>
  <details>
  <summary><h3>D. Asosiasi elemen dan pengaruh unit terhadap keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hubungan asosiasi α ~ β ⇔ α = uβ untuk suatu unit u ∈ O_{Q(√d)}×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan hubungan asosiasi α ~ β ⇔ α = uβ untuk suatu unit u ∈ O_{Q(√d)}×.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi asosiasi α ~ β</li>
    <li>Kesetaraan α | β dan β | α ⇔ α ~ β</li>
    <li>Persamaan N(α) = ±N(β) sebagai syarat perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua elemen α, β ∈ O_{Q(√d)} disebut berasosiasi jika terdapat unit u sehingga α = uβ (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi α/β. 2. Periksa apakah hasil bagi adalah bilangan bulat aljabar. 3. Pastikan N(α/β) = ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[i], 3 + 2i berasosiasi dengan −2 + 3i (dikali i), −3 − 2i (dikali −1), dan 2 − 3i (dikali −i). Latihan: tuliskan keenam asosiasi dari 2 + ω dalam Z[ω] dengan ω = (1 + √−3)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Kelas ideal belum didefinisikan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai saat mendefinisikan ketakteruraian dan faktorisasi di Bab 9 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 3 + 2i dan −2 + 3i sebagai dua faktor prima berbeda dalam faktorisasi Z[i].</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan cepat unit setengah bulat bernorma +1</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan u² − dv² = 4 dengan u, v ganjil untuk d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan u² − dv² = 4 dengan u, v ganjil untuk d ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk unit (u + v√d)/2 bernorma +1</li>
    <li>Verifikasi kubus unit setengah bulat selalu kembali ke Z[√d]</li>
    <li>Contoh d = 21 dan d = 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d ≡ 1 (mod 4), unit setengah bulat bernorma +1 memenuhi u² − dv² = 4 dengan u, v ganjil (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji v = 1, 3, 5, ... ganjil. 2. Cek apakah dv² + 4 adalah kuadrat sempurna u². 3. Ambil u, v terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 21: untuk v = 1, 21(1) + 4 = 25 = 5², sehingga (5 + √21)/2 adalah unit bernorma +1 (bukan di Z[√21]). Latihan: hitung kuadrat dan pangkat tiga dari (5 + √21)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel lengkap d > 50.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap bagi kasus d ≡ 1 (mod 4) di Bab 11 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan solusi dengan penyebut 2 ketika d ≡ 1 (mod 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Unit bernorma minus satu</h2></summary>
<p><strong>Catatan:</strong> Mengkaji syarat perlu dan akibat eksistensi unit bernorma −1, serta membuktikan bahwa kuadrat unit bernorma −1 menghasilkan unit bernorma +1.</p>
  <details>
  <summary><h3>A. Syarat perlu modulo 4 dan faktor prima p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa x² − dy² = −1 tidak memiliki solusi bila d habis dibagi bilangan prima p ≡ 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa x² − dy² = −1 tidak memiliki solusi bila d habis dibagi bilangan prima p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi x² − dy² ≡ −1 (mod p)</li>
    <li>Ketiadaan residu kuadrat −1 mod p untuk p ≡ 3 (mod 4)</li>
    <li>Larangan d ≡ 3 (mod 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika N(u) = −1 memiliki solusi pada O_{Q(√d)}, maka −1 adalah residu kuadrat modulo setiap faktor prima ganjil p | d, sehingga tak ada prima p ≡ 3 (mod 4) yang membagi d (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan d ke prima. 2. Periksa adakah prima p ≡ 3 (mod 4) dalam faktorisasi d. 3. Jika ada, simpulkan langsung tak ada unit bernorma −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 3, 6, 7, 11, 14, 15, 21 (semua punya faktor prima 3, 7, atau 11 ≡ 3 mod 4), tidak mungkin ada unit bernorma −1. Latihan: gunakan uji ini untuk menyaring d ∈ {10, 12, 13, 19, 26, 30}.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat perlu ini belum cukup (contoh tandingan: d = 34 di subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai hasil simbol Legendre dari Buku 15 (Rumpun 04) (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua d yang hanya memiliki faktor prima p ≡ 1 (mod 4) pasti memiliki unit bernorma −1.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan kuadrat: N(u) = −1 ⇒ N(u²) = +1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana unit fundamental bernorma −1 membangkitkan unit terkecil bernorma +1 lewat pengkuadratan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bagaimana unit fundamental bernorma −1 membangkitkan unit terkecil bernorma +1 lewat pengkuadratan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat N(u²) = N(u)² = (−1)² = +1</li>
    <li>Pola tanda bergantian: N(uᵏ) = (−1)ᵏ</li>
    <li>Kaitannya dengan persamaan Pell positif dan negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ε adalah unit fundamental dengan N(ε) = −1, maka ε² adalah unit terkecil > 1 bernorma +1 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari unit fundamental ε bernorma −1. 2. Kuadratkan ε untuk memperoleh solusi terkecil Pell positif. 3. Ambil pangkat ganjil untuk seluruh solusi Pell negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√2], ε = 1 + √2 (N=−1) menghasilkan ε² = 3 + 2√2 (N=+1) dan ε³ = 7 + 5√2 (N=−1). Di Z[√10], ε = 3 + √10 (N=−1) menghasilkan ε² = 19 + 6√10 (N=+1). Latihan: hitung ε² dan ε³ untuk ε = 4 + √17.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksistensi unit fundamental secara umum dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan struktur selang-seling tanda norma di seluruh buku (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil 3 + 2√2 sebagai unit fundamental Z[√2] padahal 1 + √2 lebih kecil.</p>
  </details>
  <details>
  <summary><h3>C. Contoh eksplisit unit bernorma −1 pada d = 2, 5, 10, 13, 17</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan unit terkecil bernorma −1 pada bilangan kuadratik awal, baik berbentuk bulat maupun setengah bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan unit terkecil bernorma −1 pada bilangan kuadratik awal, baik berbentuk bulat maupun setengah bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d = 2: 1 + √2</li>
    <li>d = 5: (1 + √5)/2</li>
    <li>d = 10: 3 + √10, d = 13: (3 + √13)/2, d = 17: 4 + √17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d = k² + 1 selalu ada unit langsung k + √d dengan N(k + √d) = k² − (k² + 1) = −1 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah d berbentuk k² + 1. 2. Bila ya, langsung uji k + √d. 3. Bila d ≡ 1 (mod 4), uji juga bentuk setengah bulat (u + v√d)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 26 = 5² + 1, langsung didapat 5 + √26 (N = −1). Untuk d = 29 (bukan k²+1, ≡ 1 mod 4), dihitung (5 + √29)/2 dengan N = (25−29)/4 = −1. Latihan: cari unit bernorma −1 untuk d = 37 dan d = 53.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus d = 61 yang memerlukan koefisien besar diringkas sebagai tantangan di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bank contoh untuk Bab 14 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uji bentuk setengah bulat pada d = 5, 13, 29.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian ketiadaan unit bernorma −1 pada d = 3, 7, 15</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan bukti langsung ketiadaan solusi x² − dy² = −1 melalui kongruensi modulo 3 atau modulo 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperagakan bukti langsung ketiadaan solusi x² − dy² = −1 melalui kongruensi modulo 3 atau modulo 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi x² − 3y² ≡ −1 (mod 3)</li>
    <li>Reduksi x² − 7y² ≡ −1 (mod 7)</li>
    <li>Kasus umum d ≡ 3 (mod 4): x² + y² ≡ 3 (mod 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d ≡ 3 (mod 4), maka x² − dy² ≡ x² + y² ≡ 0, 1, 2 (mod 4), tidak pernah ≡ 3 ≡ −1 (mod 4) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi kedua ruas persamaan x² − dy² = −1 ke modulo 4. 2. Daftarkan seluruh kemungkinan kuadrat {0, 1} mod 4. 3. Tunjukkan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 15, x² − 15y² = −1 menjadi x² + y² ≡ 3 (mod 4), mustahil karena jumlah dua kuadrat mod 4 hanya mungkin 0, 1, atau 2. Latihan: buktikan x² − 23y² = −1 tidak memiliki solusi bulat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan kongruensi dasar dari Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan bahwa unit fundamental Q(√3) (yaitu 2 + √3) dan Q(√7) (yaitu 8 + 3√7) bernorma +1 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak adanya unit bernorma −1 berarti tidak ada unit tak trivial sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Contoh tandingan d = 34: syarat perlu belum cukup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa meskipun 34 = 2 × 17 tidak memiliki faktor prima 3 mod 4, persamaan x² − 34y² = −1 tidak bersolusi bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa meskipun 34 = 2 × 17 tidak memiliki faktor prima 3 mod 4, persamaan x² − 34y² = −1 tidak bersolusi bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi 34 = 2 × 17 (prima ganjil 17 ≡ 1 mod 4)</li>
    <li>Pengamatan unit fundamental 35 + 6√34 (N = +1)</li>
    <li>Hubungan dengan paritas panjang periode pecahan lanjut √34</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tak ada p ≡ 3 (mod 4) membagi d tidak menjamin eksistensi unit bernorma −1; contoh terkecilnya adalah d = 34 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa faktor prima 34 = 2 × 17. 2. Hitung unit fundamentalnya 35 + 6√34 (N = 1225 − 1224 = +1). 3. Simpulkan tidak ada unit bernorma −1 karena panjang periode √34 genap (4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa langsung: 35² − 34×6² = 1225 − 1224 = +1. Latihan: hitung (35+6√34)² = 2449 + 420√34 sebagai unit kedua dan verifikasi normanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian panjang periode pecahan lanjut berada di Rumpun 06 (Buku 24–28).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah over-generalization syarat perlu pada subbab A (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x² − 34y² = −1 pasti punya solusi hanya karena 17 ≡ 1 (mod 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menemukan unit dari Pell</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan pencarian unit pada O_{Q(√d)} secara langsung dengan solusi persamaan Pell x² − dy² = ±1.</p>
  <details>
  <summary><h3>A. Padanan langsung unit dengan solusi Pell positif</h3></summary>
  <p><strong>Catatan:</strong> Memetakan setiap solusi bulat positif (x, y) dari x² − dy² = 1 ke unit x + y√d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan setiap solusi bulat positif (x, y) dari x² − dy² = 1 ke unit x + y√d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi satu-satu pada Z[√d]</li>
    <li>Hubungan solusi minimal (x₁, y₁) dengan unit fundamental</li>
    <li>Kasus khusus d ≡ 1 (mod 4): Pell termodifikasi u² − dv² = ±4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d > 0 bebas kuadrat, unit di Z[√d] tepat bersesuaian dengan solusi bulat x² − dy² = ±1 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai d. 2. Cari pasangan bilangan bulat positif (x₁, y₁) terkecil. 3. Bentuk unit ε = x₁ + y₁√d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 14, solusi Pell terkecil adalah (15, 4) karena 15² − 14·4² = 225 − 224 = 1, sehingga unit fundamental Q(√14) adalah 15 + 4√14. Latihan: temukan unit fundamental dari solusi Pell untuk d = 15 dan d = 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma ekspansi pecahan lanjut lengkap merujuk ke Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah masalah aljabar abstrak menjadi masalah pencarian solusi bulat yang terhitung (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penyebut 2 ketika d ≡ 1 (mod 4) sehingga melewatkan solusi u² − dv² = ±4.</p>
  </details>
  <details>
  <summary><h3>B. Membangkitkan seluruh unit dari solusi minimal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus rekursi pangkat εⁿ = x_n + y_n√d untuk menghasilkan deretan solusi Pell tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rumus rekursi pangkat εⁿ = x_n + y_n√d untuk menghasilkan deretan solusi Pell tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi rekursi x_{n+1} = x₁x_n + dy₁y_n</li>
    <li>Relasi rekursi y_{n+1} = x₁y_n + y₁x_n</li>
    <li>Formula bentuk tertutup Binet untuk x_n dan y_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x_n + y_n√d = (x₁ + y₁√d)ⁿ, dengan x_n = (εⁿ + ε̄ⁿ)/2 dan y_n = (εⁿ − ε̄ⁿ)/(2√d) (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ε = x₁ + y₁√d. 2. Kalikan terus dengan ε untuk memperoleh x_n, y_n. 3. Cek N(x_n + y_n√d) = N(ε)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 3 (ε = 2 + √3): ε¹ = 2 + √3, ε² = 7 + 4√3, ε³ = 26 + 15√3. Verifikasi: 26² − 3·15² = 676 − 675 = 1. Latihan: hitung solusi keempat (x₄, y₄) pada d = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji laju pertumbuhan asimtotik regulator secara analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mendasari konsep pembangkit grup unit di Bab 8 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan komponen secara terpisah (x₁ⁿ, y₁ⁿ) alih-alih pangkat aljabar (x₁ + y₁√d)ⁿ.</p>
  </details>
  <details>
  <summary><h3>C. Pencarian bertahap (brute-force terarah) untuk d kecil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma coba y = 1, 2, 3, ... dan mengecek apakah dy² ± 1 kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma coba y = 1, 2, 3, ... dan mengecek apakah dy² ± 1 kuadrat sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan √(dy² + 1) dan √(dy² − 1)</li>
    <li>Penghentian pada y₁ pertama</li>
    <li>Pemanfaatan sifat kuadrat mod 4 atau mod 10 untuk memangkas uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena N(x + y√d) = ±1, maka x = √(dy² ± 1) harus berupa bilangan bulat positif (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai y = 1. 2. Hitung dy² − 1 dan dy² + 1. 3. Jika salah satunya kuadrat sempurna x², hentikan dan peroleh x + y√d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 6: y=1 → 5, 7 (bukan); y=2 → 23, 25 = 5²! Diperoleh unit fundamental 5 + 2√6. Latihan: gunakan metode ini untuk menemukan unit fundamental d = 7 (8+3√7) dan verifikasi d = 19 (170+39√19, karena 19·39²+1 = 28900 = 170²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak efektif untuk d dengan unit sangat besar (seperti d = 61 atau d = 109).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi latihan perhitungan nyata sebelum Bab 11 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada solusi pertama N = +1 tanpa memeriksa apakah ada solusi lebih kecil untuk N = −1.</p>
  </details>
  <details>
  <summary><h3>D. Pell negatif dan deteksi dini ketiadaannya</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pengujian kongruensi Bab 6 dengan pencarian Pell negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan pengujian kongruensi Bab 6 dengan pencarian Pell negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian y terkecil untuk dy² − 1 = x²</li>
    <li>Uji kongruensi modulo faktor prima d</li>
    <li>Kasus d = k² + 1 langsung terpecahkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (x₁, y₁) adalah solusi terkecil Pell negatif, maka (x₁² + dy₁², 2x₁y₁) adalah solusi terkecil Pell positif (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat perlu Bab 6. 2. Jika lolos, uji dy² − 1 untuk y = 1, 2, ... bersama dy² + 1. 3. Bila ditemukan, kuadratkan untuk mendapatkan solusi positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 10, y=1 menghasilkan 10(1) − 1 = 9 = 3², sehingga (3, 1) adalah solusi Pell negatif terkecil. Kuadratnya memberi (19, 6) untuk Pell positif (361 − 360 = 1). Latihan: lakukan hal serupa untuk d = 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria penuh pecahan lanjut ada di Buku 24–28.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi hubungan antara Bab 6 dan Bab 7 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 1/2 pada d ≡ 1 (mod 4) ketika mencari Pell negatif.</p>
  </details>
  <details>
  <summary><h3>E. Contoh unit mengejutkan pada d = 23 dan d = 19</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa nilai d kecil dapat memiliki unit fundamental yang jauh lebih besar dibanding d di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa nilai d kecil dapat memiliki unit fundamental yang jauh lebih besar dibanding d di sekitarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan d = 15 (4 + √15), d = 19 (170 + 39√19), d = 23 (24 + 5√23)</li>
    <li>Penyebab variasi lonjakan ukuran koefisien</li>
    <li>Peringatan kehati-hatian dalam perhitungan manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien unit fundamental tidak monoton terhadap d (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi 24² − 23·5² = 576 − 575 = 1. 2. Verifikasi 170² − 19·39² = 28900 − 28899 = 1. 3. Bandingkan dengan d = 15 yang hanya (4, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lihat kontras tiga bilangan berurutan: d=15 → 4+√15, d=19 → 170+39√19, d=23 → 24+5√23. Latihan: cek norm dari 24 + 5√23 dan kuadratnya (1151 + 240√23).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis atas batas Dirichlet/Schur untuk log ε tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke tabel referensi Bab 11 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerah menguji brute-force terlalu dini lalu menyimpulkan tidak ada unit tak trivial.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan ukuran solusi minimal Pell positif dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa ketika solusi negatif ada, solusi positif minimalnya selalu kira-kira kuadrat dari solusi negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa ketika solusi negatif ada, solusi positif minimalnya selalu kira-kira kuadrat dari solusi negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi x₊ = x₋² + dy₋² = 2x₋² + 1</li>
    <li>Relasi y₊ = 2x₋y₋</li>
    <li>Akibat: jumlah digit solusi positif sekitar dua kali jumlah digit solusi negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ε₋ = x₋ + y₋√d adalah solusi minimal Pell negatif, maka ε₊ = ε₋² = (2x₋² + 1) + 2x₋y₋√d adalah solusi minimal Pell positif (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil (x₋, y₋) dengan x₋² − dy₋² = −1. 2. Gunakan dy₋² = x₋² + 1 untuk memperoleh x₊ = 2x₋² + 1. 3. Hitung y₊ = 2x₋y₋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 17: solusi negatif (4, 1) (N = 16 − 17 = −1) langsung memberi solusi positif (2·16 + 1, 2·4·1) = (33, 8); cek: 33² − 17·8² = 1089 − 1088 = 1. Latihan: gunakan rumus cepat ini pada d = 26 (solusi negatif 5 + √26).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila persamaan Pell negatif memiliki solusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan hubungan Bab 6 dan Bab 7 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis x₊ = 2x₋² − 1 (tanda keliru) alih-alih 2x₋² + 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kelompok unit dan pembangkitnya</h2></summary>
<p><strong>Catatan:</strong> Merumuskan struktur grup O_{Q(√d)}× ≅ {±1} × Z untuk d > 0 (kasus khusus Teorema Unit Dirichlet) serta metode memverifikasi sebuah unit benar-benar fundamental.</p>
  <details>
  <summary><h3>A. Struktur grup O_{Q(√d)}× ≅ {±1} × ⟨ε⟩</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa seluruh unit lapangan kuadrat real berbentuk tepat ±εⁿ dengan n ∈ Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa seluruh unit lapangan kuadrat real berbentuk tepat ±εⁿ dengan n ∈ Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi unit fundamental ε > 1 terkecil</li>
    <li>Tanda ± dari torsion subgroup {±1}</li>
    <li>Pembangkitan seluruh unit dari satu elemen ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap d > 0 bebas kuadrat, terdapat tepat satu unit ε > 1 sehingga O_{Q(√d)}× = {±εⁿ | n ∈ Z} (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil semua unit u > 1 (subgrup diskrit dalam R>0). 2. Petakan ke ln(u) > 0 (subgrup diskrit dalam R). 3. Elemen minimum positif ln(ε) membangkitkan seluruh subgrup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q(√2), setiap unit berbentuk ±(1 + √2)ⁿ; pada Q(√3), setiap unit berbentuk ±(2 + √3)ⁿ. Latihan: nyatakan −(7 − 5√2) dalam bentuk ±(1 + √2)ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti umum untuk derajat r₁ + r₂ − 1 ≥ 2 ditunda ke teori bilangan aljabar tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak teoretis bagian unit Bab 5–7 (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor tanda −1 sehingga mengklaim −ε bukan elemen grup unit.</p>
  </details>
  <details>
  <summary><h3>B. Pembedaan empat asosiasi: ε, −ε, ε⁻¹, −ε⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menormalisasi sembarang unit u ≠ ±1 menjadi unit > 1 dengan mengambil tanda dan invers yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menormalisasi sembarang unit u ≠ ±1 menjadi unit > 1 dengan mengambil tanda dan invers yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian empat kuadran berdasarkan tanda u dan apakah |u| > 1</li>
    <li>Aturan normalisasi: jika u < 0 ganti −u; jika u < 1 ganti u⁻¹</li>
    <li>Urutan logaritmik ln|u|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap unit u ≠ ±1 tepat berkorespondensi dengan satu dari empat nilai ±ε±ⁿ dengan ε > 1, n ≥ 1 (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika u < 0, kalikan −1. 2. Jika 0 < u < 1, ambil inversnya (±ū). 3. Hasilnya selalu unit > 1 yang sama besar dengan εⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk u = 1 − √2 ≈ −0,414: kalikan −1 menjadi √2 − 1 ≈ 0,414, lalu inverskan menjadi 1 + √2 ≈ 2,414 > 1. Jadi u = −(1 + √2)⁻¹. Latihan: normalisasi unit −(7 − 4√3) dan 5 − 2√6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji grup topologis pada bilangan p-adik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan terus-menerus pada soal verifikasi unit fundamental Bab 14 (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa 0 < 5 − 2√6 < 1 masih merupakan unit positif, hanya saja berpangkat negatif.</p>
  </details>
  <details>
  <summary><h3>C. Uji apakah u > 1 benar-benar fundamental (bukan pangkat lebih tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membuktikan u ≠ vᵏ untuk k ≥ 2 melalui batas bawah elemen v > 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara membuktikan u ≠ vᵏ untuk k ≥ 2 melalui batas bawah elemen v > 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: jika u = vᵏ dengan v = (a+b√d)/2 > 1, maka b ≥ 1 dan a ≥ 1</li>
    <li>Batas k ≤ ln(u) / ln(v_min)</li>
    <li>Verifikasi tidak ada solusi Pell yang lebih kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan u > 1 fundamental, cukup buktikan tidak ada unit v dengan 1 < v < u (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir batas atas b dari v < u (karena v = (a+b√d)/2 > b√d − 1). 2. Cek semua bilangan bulat positif b di bawah batas tersebut. 3. Jika tak ada yang bernorma ±1, u terbukti fundamental.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apakah 3 + 2√2 fundamental di Z[√2]? Cek b = 1: a² − 2 = ±1 → a = 1 (norma −1)! Jadi 1 + √2 < 3 + 2√2 dan ternyata 3 + 2√2 = (1 + √2)². Latihan: buktikan 5 + 2√6 adalah unit fundamental Q(√6).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode regulator komputasional (Buchmann) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan besar saat menggunakan tabel atau pencarian acak (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sembarang unit bernorma +1 pertama yang ditemukan tanpa memeriksa apakah itu kuadrat dari unit bernorma −1.</p>
  </details>
  <details>
  <summary><h3>D. Regulator lapangan kuadrat real R_K = ln(ε)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan regulator sebagai ukuran logaritmik dari unit fundamental lapangan kuadrat real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan regulator sebagai ukuran logaritmik dari unit fundamental lapangan kuadrat real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi R_K = ln(ε) > 0</li>
    <li>Urutan ukuran regulator kecil (Q(√5): ln φ ≈ 0,481) ke besar</li>
    <li>Kaitannya dengan rumus jumlah kelas Dirichlet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lapangan kuadrat real K = Q(√d), regulator didefinisikan sebagai R_K = ln(ε) (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan unit fundamental ε > 1. 2. Hitung logaritma natural ln(ε). 3. Bandingkan besarnya antar-d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R_{Q(√5)} = ln((1+√5)/2) ≈ 0,481; R_{Q(√2)} = ln(1+√2) ≈ 0,881; R_{Q(√3)} = ln(2+√3) ≈ 1,317. Latihan: hitung pendekatan dua desimal regulator Q(√6) = ln(5+2√6).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus jumlah kelas analitik (L(1, χ)) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengenalan karakterisasi unit di Bab 11 (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 alih-alih logaritma natural ln.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung unit fundamental dengan indeks eksponen</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pangkat n ketika diberikan sebuah unit u = εⁿ secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pangkat n ketika diberikan sebuah unit u = εⁿ secara acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rasio ln(u) / ln(ε)</li>
    <li>Pembuktian kesamaan eksak dengan perpangkatan ulang</li>
    <li>Penggunaan tanda untuk membedakan +εⁿ dan −εⁿ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika u > 1 dan u ∈ ⟨ε⟩, maka n = ln(u) / ln(ε) harus tepat berupa bilangan bulat positif (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi u menjadi |u'| > 1. 2. Hitung n ≈ ln|u'| / ln(ε). 3. Periksa eksak apakah εⁿ = |u'|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Z[√2], diberikan u = 17 + 12√2. Karena ln(17+12√2)/ln(1+√2) = 4, dan (1+√2)⁴ = 17+12√2, maka n = 4. Latihan: tentukan n sehingga 26 + 15√3 = (2 + √3)ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik hanya dipakai untuk menemukan kandidat n; konfirmasi tetap wajib eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 14 (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil pendekatan ln tanpa verifikasi eksak perkalian aljabar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Norma dan keteruraian</h2></summary>
<p><strong>Catatan:</strong> Memakai norma untuk membuktikan elemen tak teruraikan, memperagakan runtuhnya faktorisasi tunggal di Z[√−5], dan membedakan elemen tak teruraikan dari elemen prima.</p>
  <details>
  <summary><h3>A. Definisi elemen tak teruraikan (irreducible)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan konsep tak teruraikan: bukan nol, bukan unit, dan setiap faktorisasi π = αβ mengharuskan salah satu faktornya berupa unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan konsep tak teruraikan: bukan nol, bukan unit, dan setiap faktorisasi π = αβ mengharuskan salah satu faktornya berupa unit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat α tak nol dan tak unit (|N(α)| > 1)</li>
    <li>Konsekuensi faktorisasi α = βγ ⇒ N(β)=±1 atau N(γ)=±1</li>
    <li>Contoh tak teruraikan di Z[√−5]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |N(α)| = p dengan p prima di Z, maka α pasti tak teruraikan dalam O_{Q(√d)} (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung |N(α)|. 2. Jika prima, langsung simpulkan α tak teruraikan. 3. Jika komposit (misalnya p²), periksa apakah ada elemen dengan norma ±p yang membaginya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[i], 1 + i (N=2) dan 2 + i (N=5) keduanya tak teruraikan karena normanya prima. Di Z[√−5], 2 (N=4) tak teruraikan karena x² + 5y² = 2 tidak bersolusi bulat. Latihan: buktikan 3 (N=9) tak teruraikan di Z[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria tak teruraikan belum menjamin sifat prima (lihat subbab D).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan implikasi keterbagian Bab 3 subbab C (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap elemen yang tak teruraikan pasti memiliki norma prima (contoh tandingan: 2 di Z[√−5] bernorma 4).</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan faktorisasi tunggal di Z[√−5]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa 6 = 2·3 = (1 + √−5)(1 − √−5) merupakan dua faktorisasi berbeda menjadi elemen tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa 6 = 2·3 = (1 + √−5)(1 − √−5) merupakan dua faktorisasi berbeda menjadi elemen tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma keempat faktor: N(2)=4, N(3)=9, N(1±√−5)=6</li>
    <li>Bukti ketiadaan elemen bernorma 2 atau 3 di Z[√−5]</li>
    <li>Bukti 2 tidak berasosiasi dengan 1 ± √−5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam Z[√−5], 6 = 2·3 = (1 + √−5)(1 − √−5) adalah dua faktorisasi tak teruraikan yang tidak saling berasosiasi (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan x² + 5y² = 2 dan x² + 5y² = 3 tidak memiliki solusi bulat. 2. Simpulkan 2, 3, 1+√−5, 1−√−5 semuanya tak teruraikan. 3. Bandingkan normanya (4 vs 6) untuk membuktikan tidak berasosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 9 di Z[√−5]: juga ditemukan 9 = 3·3 = (2 + √−5)(2 − √−5). Karena 3 tidak berasosiasi dengan 2±√−5 (meski sama-sama bernorma 9, karena (2+√−5)/3 ∉ Z[√−5]), ini juga bukan faktorisasi tunggal. Latihan: periksa faktorisasi 21 di Z[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemulihan faktorisasi tunggal memakai ideal (Teorema Dedekind) dibahas di literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi lahirnya teori ideal oleh Kummer dan Dedekind (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan faktorisasi tunggal terjadi karena salah mencari unit.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian elemen dengan norma kuadrat prima (p²)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan suatu bilangan prima rasional p tetap tak teruraikan (inert) atau terurai (split) di O_{Q(√d)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan suatu bilangan prima rasional p tetap tak teruraikan (inert) atau terurai (split) di O_{Q(√d)}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan N(α) = ±p sebagai syarat keteruraian</li>
    <li>Kasus split: p = ππ̄</li>
    <li>Kasus inert: p tetap tak teruraikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p prima di Z tetap tak teruraikan di O_{Q(√d)} jika dan hanya jika tak ada α ∈ O_{Q(√d)} dengan N(α) = ±p (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji eksistensi solusi bulat persamaan norma sama dengan ±p. 2. Jika ada solusi α, faktorkan p = αᾱ. 3. Jika tak ada, p tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−2]: 3 = (1+√−2)(1−√−2) (split), 11 = (3+√−2)(3−√−2) (split), sedangkan 5 tetap tak teruraikan karena x² + 2y² = 5 tak bersolusi. Latihan: uji status keteruraian p = 3, 5, 7 di Z[√−1].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh splitting melalui simbol Legendre hanya disinggung secara kontekstual.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun jembatan ke Bab 13 tentang latihan norma (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kedua tanda +p dan −p untuk lapangan real (d > 0).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan elemen tak teruraikan versus elemen prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa 2 di Z[√−5] tak teruraikan tetapi BUKAN elemen prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa 2 di Z[√−5] tak teruraikan tetapi BUKAN elemen prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi elemen prima: π | αβ ⇒ π | α atau π | β</li>
    <li>Bukti 2 | (1+√−5)(1−√−5) = 6, tetapi 2 ∤ (1±√−5)</li>
    <li>Di daerah faktorisasi tunggal (UFD), kedua konsep berimpit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap elemen prima adalah tak teruraikan, namun kebalikannya gagal di domain non-UFD seperti Z[√−5] (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan 2 | 6 = (1+√−5)(1−√−5). 2. Periksa (1±√−5)/2 = 1/2 ± (1/2)√−5 ∉ Z[√−5]. 3. Simpulkan 2 bukan prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Begitu pula 3 di Z[√−5] membagi (2+√−5)(2−√−5)=9 tetapi tidak membagi salah satu faktornya. Latihan: tunjukkan 1 + √−5 juga bukan elemen prima di Z[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal Z[i] adalah PID/UFD cukup dirangkum.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan salah kaprah terbesar mahasiswa teori bilangan aljabar (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan secara refleks bahwa semua bilangan bulat aljabar tak teruraikan adalah prima.</p>
  </details>
  <details>
  <summary><h3>E. Faktorisasi dengan pembagian berulang berbasis norma</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur praktis memfaktorkan α ∈ O_{Q(√d)} ke elemen tak teruraikan dengan memeriksa faktor prima dari |N(α)|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur praktis memfaktorkan α ∈ O_{Q(√d)} ke elemen tak teruraikan dengan memeriksa faktor prima dari |N(α)|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip terminasi karena |N(α)| bilangan asli terhingga</li>
    <li>Pembagian oleh faktor bernorma terkecil</li>
    <li>Peringatan ketidakunikan bila d tidak UFD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α = βγ dengan β, γ bukan unit, maka 1 < |N(β)| < |N(α)| sehingga proses pemecahan selalu berakhir (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung |N(α)|. 2. Faktorkan |N(α)| di Z. 3. Cari faktor β bernorma prima p (atau p²) yang membagi α. 4. Ulangi pada hasil bagi α/β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktorkan 5 + i di Z[i]: N(5+i) = 26 = 2·13. Karena (5+i)/(1+i) = 3 − 2i (N=13 prima), diperoleh 5 + i = (1+i)(3−2i). Latihan: faktorkan 4 + 2i di Z[i] dan 6 + 3√−2 di Z[√−2].</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi kelas ideal untuk domain non-UFD di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjadi persiapan latihan Bab 13 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi akhir dengan mengalikan kembali seluruh faktor hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran unit pada penyelesaian persamaan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan faktorisasi di O_{Q(√d)} dan grup unitnya untuk menyelesaikan persamaan Diophantine seperti x² + 2 = y³ dan persamaan norma umum.</p>
  <details>
  <summary><h3>A. Metode faktorisasi pada x² + 2 = y³ (Mordell)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan seluruh solusi bulat x² + 2 = y³ dengan bekerja di dalam UFD Z[√−2] yang berunit {±1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan seluruh solusi bulat x² + 2 = y³ dengan bekerja di dalam UFD Z[√−2] yang berunit {±1}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi (x + √−2)(x − √−2) = y³</li>
    <li>Bukti kedua faktor saling prima di Z[√−2]</li>
    <li>Masing-masing faktor adalah kubus sempurna: x + √−2 = (a + b√−2)³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−2], seluruh solusi bulat x² + 2 = y³ adalah (x, y) = (±5, 3) (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan x² + 2 = y³ di Z[√−2]. 2. Buktikan x ganjil dan gcd(x+√−2, x−√−2) = 1. 3. Samakan x + √−2 = (a + b√−2)³ (unit ±1 adalah kubus). 4. Bandingkan koefisien √−2: 1 = b(3a² − 2b²), sehingga b = 1, a = ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari a = ±1, b = 1 diperoleh x = a³ − 6ab² = ±(1 − 6) = ∓5 dan y = a² + 2b² = 3. Cek: (±5)² + 2 = 27 = 3³. Latihan: periksa langkah mana yang akan gagal bila mencoba metode yang sama di Z[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim persamaan Mordell umum y² = x³ + k terselesaikan dengan metode ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan sifat UFD, unit, dan norma dari Bab 5–9 (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa kedua faktor benar-benar saling prima sebelum menyimpulkan masing-masing adalah kubus.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan norma N(α) = c: peran unit dalam kelas solusi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika α₀ adalah satu solusi N(α) = c, maka u·α₀ juga solusi untuk setiap unit u ∈ O_{Q(√d)}×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa jika α₀ adalah satu solusi N(α) = c, maka u·α₀ juga solusi untuk setiap unit u ∈ O_{Q(√d)}×.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat N(uα₀) = N(u)N(α₀) = c (untuk N(u) = +1)</li>
    <li>Perbedaan antara c dan −c saat N(u) = −1</li>
    <li>Pengelompokan solusi ke orbit unit berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk N(u) = +1, himpunan solusi x² − dy² = c tertutup terhadap perkalian oleh u ∈ U⁺ (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari satu atau beberapa solusi dasar α₀ dengan norma c. 2. Kalikan α₀ dengan pangkat unit positif ε² (atau ε bila N(ε)=+1). 3. Hasilkan seluruh keluarga solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² − 2y² = 7: solusi dasar α₀ = 3 + √2 (N=7). Kalikan dengan ε² = 3 + 2√2 → 13 + 9√2 (cek: 169 − 162 = 7!). Kalikan konjugat 3 − √2 dengan 3 + 2√2 → 5 + 3√2 (cek: 25 − 18 = 7). Latihan: bangkitkan 2 solusi baru dari α₀ = 4 + √2 pada x² − 2y² = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan jumlah pasti orbit solusi dasar untuk c komposit besar tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 15 tentang soal cerita berbasis orbit unit (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan konjugat ᾱ₀ sehingga hanya memperoleh separuh dari seluruh keluarga solusi.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan kasus c = 1, c = −1, dan c ≠ ±1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur solusi persamaan norma berdasarkan nilai ruas kanan c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan struktur solusi persamaan norma berdasarkan nilai ruas kanan c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>c = ±1: tepat satu orbit yang dihasilkan unit</li>
    <li>c = ±2 atau ±p: bisa nol, satu, atau dua orbit</li>
    <li>Peran unit bernorma −1 menghubungkan x² − dy² = +c dan −c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat solusi untuk N(α) = c dan terdapat unit ε bernorma −1, maka εα otomatis menjadi solusi untuk N(α) = −c (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa eksistensi solusi untuk +c. 2. Bila N(ε) = −1, kalikan solusi +c dengan ε. 3. Dapatkan solusi untuk −c seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 2 (ε = 1 + √2, N = −1): dari α = 3 + √2 (N = +7), dikalikan 1 + √2 menghasilkan 5 + 4√2 (N = 25 − 32 = −7). Latihan: dari x² − 5y² = 4 (misal 3 + √5), gunakan φ = (1+√5)/2 atau 2+√5 untuk memperoleh solusi x² − 5y² = −4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji teorema norma Hasse untuk ekstensi berderajat > 2.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan penguasaan Bab 6 tentang tanda norma (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap x² − 2y² = 7 dan x² − 2y² = −7 harus dicari secara terpisah dari nol.</p>
  </details>
  <details>
  <summary><h3>D. Mencari semua solusi dasar di dalam interval fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas atas nilai |y| untuk menemukan perwakilan dari setiap kelas asosiasi solusi N(α) = c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas atas nilai |y| untuk menemukan perwakilan dari setiap kelas asosiasi solusi N(α) = c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: setiap orbit solusi x² − dy² = c (c > 0) memuat solusi dengan 0 ≤ y ≤ y_max</li>
    <li>Rumus batas Nagell: y ≤ √(c(ε − 1) / (2d))</li>
    <li>Verifikasi manual untuk semua y di rentang tersebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan batas Nagell, pencarian orbit solusi N(α) = c untuk c > 0 bersifat berhingga (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan unit terkecil ε > 1 bernorma +1. 2. Hitung batas y_max ≈ √(c(ε − 1)/(2d)). 3. Uji y = 0..⌊y_max⌋ apakah dy² + c kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x² − 3y² = 13 (ε = 2 + √3 ≈ 3,732): y_max = √(13·2,732/6) ≈ 2,43. Coba y=0→13 (tidak), y=1→16=4²! (solusi 4±√3), y=2→25=5²! (solusi 5±2√3). Latihan: terapkan batas Nagell pada x² − 2y² = 7 (ε = 3 + 2√2).</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk batas untuk c < 0 diperoleh serupa melalui √(|c|(ε + 1)/(2d)).</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri sifat tebak-menebak dalam mencari orbit solusi (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan unit bernorma −1 langsung pada rumus batas tanpa mengkuadratkannya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Peringatan kegagalan unit pada persamaan pangkat genap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa unit non-trivial u (seperti 1 + √2) tidak otomatis berupa kubus/kuadrat sehingga menyulitkan kasus d > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa unit non-trivial u (seperti 1 + √2) tidak otomatis berupa kubus/kuadrat sehingga menyulitkan kasus d > 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Z[√−2], unit {±1} memenuhi (±1)³ = ±1</li>
    <li>Di Z[√2], unit 1 + √2 bukan kuadrat maupun kubus</li>
    <li>Perlunya memisahkan tiga kasus residu mod 3: α = ε^r β³ dengan r ∈ {0, 1, 2}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada UFD dengan grup unit tak hingga, jika αβ = yⁿ dengan gcd(α, β) = 1, maka α = u·γⁿ dengan u ∈ {±ε⁰, ±ε¹, ..., ±ε^{n−1}} (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi eksponen unit modulo n. 2. Bagi analisis menjadi n kasus berbeda. 3. Selesaikan atau eliminasi tiap kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[√2], untuk y² = xα, kita harus memeriksa kedua kasus α = ±γ² dan α = ±(1 + √2)γ² (dan variasi invers tanda). Latihan: tuliskan daftar lengkap perwakilan unit mod pangkat 3 pada Z[√3].</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian persamaan Thue penuh tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan perbedaan mendasar antara lapangan imajiner dan real pada Bab 10 (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan unit begitu saja saat menerapkan metode faktorisasi pada lapangan kuadrat real.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel unit kecil</h2></summary>
<p><strong>Catatan:</strong> Menyediakan tabel rujukan cepat unit fundamental, tanda norma, jenis gelanggang, dan diskriminan untuk nilai d kecil yang paling sering muncul.</p>
  <details>
  <summary><h3>A. Tabel unit fundamental real untuk d = 2 hingga 15</h3></summary>
  <p><strong>Catatan:</strong> Merangkum d bebas kuadrat positif kecil beserta basis integral, unit fundamental ε > 1, dan nilai N(ε).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum d bebas kuadrat positif kecil beserta basis integral, unit fundamental ε > 1, dan nilai N(ε).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d = 2, 3, 5, 6, 7, 10, 11, 13, 14, 15</li>
    <li>Pembedaan d ≡ 1 (mod 4) vs d ≡ 2, 3 (mod 4)</li>
    <li>Verifikasi langsung setiap baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap entri memenuhi ε ∈ O_{Q(√d)}, ε > 1, dan N(ε) = ±1 (Alaca &amp; Williams, 2004, Tabel 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan residu d mod 4. 2. Catat apakah d ≡ 1 (mod 4) memakai ω = (1+√d)/2. 3. Periksa N(ε) = ±1 secara manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris kunci: d=2 → 1+√2 (N=−1); d=3 → 2+√3 (N=+1); d=5 → (1+√5)/2 (N=−1); d=6 → 5+2√6 (N=+1); d=7 → 8+3√7 (N=+1); d=10 → 3+√10 (N=−1); d=11 → 10+3√11 (N=+1); d=13 → (3+√13)/2 (N=−1); d=14 → 15+4√14 (N=+1); d=15 → 4+√15 (N=+1). Latihan: verifikasi N(ε) untuk d = 11, 13, dan 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang d > 40 merujuk ke tabel penuh Alaca &amp; Williams (2004).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung sebagai rujukan Bab 13–17 (Alaca &amp; Williams, 2004, Tabel 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 2 + √5 sebagai unit fundamental d = 5 alih-alih (1 + √5)/2.</p>
  </details>
  <details>
  <summary><h3>B. Tabel unit fundamental real untuk d = 17 hingga 39</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi rentang menengah d = 17, 19, 21, 22, 23, 26, 29, 30, 31, 33, 34, 35, 37, 38, 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi rentang menengah d = 17, 19, 21, 22, 23, 26, 29, 30, 31, 33, 34, 35, 37, 38, 39.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kasus unit sangat kecil (d = 17: 4+√17, d = 26: 5+√26, d = 37: 6+√37)</li>
    <li>Identifikasi lonjakan ekstrem (d = 19, 31, 34)</li>
    <li>Tanda norma +1 vs −1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh d pada tabel merupakan bilangan bulat bebas kuadrat (Alaca &amp; Williams, 2004, Tabel 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai d berbentuk k²±1 atau k²+4 (≡ 1 mod 4). 2. Cek nilai N(ε). 3. Perhatikan kasus d = 34 (N = +1 meski prima ganjilnya 17 ≡ 1 mod 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sorotan kunci: d=17 → 4+√17 (N=−1); d=21 → (5+√21)/2 (N=+1); d=23 → 24+5√23 (N=+1); d=26 → 5+√26 (N=−1); d=29 → (5+√29)/2 (N=−1); d=34 → 35+6√34 (N=+1); d=37 → 6+√37 (N=−1). Latihan: verifikasi norm untuk d = 21, 29, dan 34.</p>
  <h4>Batas Cakupan</h4>
  <p>Koefisien besar d = 31 (1520 + 273√31) cukup dicatat sebagai contoh non-monotonisitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas referensi untuk soal cerita Bab 15 (Alaca &amp; Williams, 2004, Tabel 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghilangkan bilangan tidak bebas kuadrat (18, 20, 24, 27, 28, 32, 36) dari daftar.</p>
  </details>
  <details>
  <summary><h3>C. Tabel ringkasan lapangan kuadrat imajiner</h3></summary>
  <p><strong>Catatan:</strong> Merangkum basis integral, diskriminan D, jumlah unit |O_{Q(√d)}×|, dan status UFD untuk d = −1, −2, −3, −5, −6, −7, −10, −11, −13, −15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum basis integral, diskriminan D, jumlah unit |O_{Q(√d)}×|, dan status UFD untuk d = −1, −2, −3, −5, −6, −7, −10, −11, −13, −15.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sembilan nilai Heegner (daftar UFD imajiner: −1, −2, −3, −7, −11, −19, −43, −67, −163)</li>
    <li>Grup unit berhingga</li>
    <li>Pembeda D = d vs D = 4d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapangan kuadrat imajiner hanya memiliki 9 nilai d dengan faktorisasi tunggal (Teorema Baker–Heegner–Stark) (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai d ∈ {−1, −2, −3, −7, −11} sebagai UFD. 2. Tandai d = −5, −6, −10, −13, −15 sebagai non-UFD. 3. Catat jumlah unitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>d=−1: Z[i], D=−4, 4 unit, UFD; d=−3: Z[ω], D=−3, 6 unit, UFD; d=−5: Z[√−5], D=−20, 2 unit, non-UFD; d=−7: Z[(1+√−7)/2], D=−7, 2 unit, UFD. Latihan: tentukan D dan jumlah unit untuk d = −11 dan d = −15.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti Teorema Baker–Heegner–Stark jauh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan penting untuk Bab 9 dan 13 (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Z[√−5] memiliki sifat faktorisasi tunggal karena |d| kecil.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan perbandingan diskriminan dan sifat unit</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan cepat memeriksa bentuk unit berdasarkan residu d mod 4 dan faktor prima d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan aturan cepat memeriksa bentuk unit berdasarkan residu d mod 4 dan faktor prima d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist 3 langkah menentukan bentuk unit</li>
    <li>Ringkasan tanda norma</li>
    <li>Daftar nilai d berbentuk k² + 1 dan k² − 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d = k² − 1 bebas kuadrat (k ≥ 2), k + √d selalu unit bernorma +1; untuk d = k² + 1 bebas kuadrat, k + √d selalu unit bernorma −1 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek d = k²±1 atau k²+4. 2. Cek residu mod 4. 3. Cek faktor prima p ≡ 3 (mod 4) untuk menyingkirkan N = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>d = 8 = 3²−1 bukan bebas kuadrat (basis √2), d = 15 = 4²−1 bebas kuadrat → 4+√15 (N=+1); d = 24 = 5²−1 merujuk ke d = 6 (5+2√6, N=+1). Latihan: gunakan aturan ini untuk d = 35 dan d = 50 (ingat 50 = 25·2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa aturan pintas struktural.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab referensi menuju daftar kesalahan umum Bab 12 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus k + √d tanpa mereduksi faktor kuadrat dalam d (contoh d = 50 = 5²·2).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsistensi nilai kuadrat ε² dari tabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memeriksa ulang entri tabel dengan menghitung ε² dan membandingkan N(ε²) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara memeriksa ulang entri tabel dengan menghitung ε² dan membandingkan N(ε²) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus cepat kuadrat: (a + b√d)² = (a² + db²) + 2ab√d</li>
    <li>Pengujian untuk d = 2, 5, 10</li>
    <li>Deteksi kesalahan cetak pada tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap unit ε pada tabel wajib memenuhi N(ε²) = (a² − db²)² = 1 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil a, b dari tabel. 2. Hitung a² − db². 3. Kuadratkan ε untuk memperoleh unit terkecil bernorma +1 bila N(ε) = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari d = 10: ε = 3 + √10 → N = −1; ε² = (9 + 10) + 6√10 = 19 + 6√10 → N = 361 − 360 = +1. Latihan: hitung ε² untuk d = 13 (ε = (3 + √13)/2) dan verifikasi hasilnya di Z[√13].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup verifikasi komputasi paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kebiasaan verifikasi sebelum Bab 12 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai tabel yang salah ketik tanpa melakukan pengecekan a² − db² = ±1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum lapangan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan lima kesalahan konseptual dan komputasional tersering saat bekerja dengan lapangan kuadrat, bilangan bulat aljabar, unit, dan norma.</p>
  <details>
  <summary><h3>A. Lupa kasus setengah bulat pada d ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan membatasi O_{Q(√d)} menjadi Z[√d] ketika d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi kekeliruan membatasi O_{Q(√d)} menjadi Z[√d] ketika d ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik d = 5, d = −3, d = 13, d = 21</li>
    <li>Akibat: kehilangan unit fundamental dan status UFD</li>
    <li>Solusi: selalu periksa d mod 4 di baris pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada d ≡ 1 (mod 4), unit setengah bulat (u + v√d)/2 dapat lebih kecil daripada seluruh unit di Z[√d] (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d mod 4. 2. Bila 1, gunakan basis {1, (1+√d)/2}. 3. Bila 2 atau 3, gunakan basis {1, √d}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan: menyebut unit fundamental Q(√5) adalah 2+√5 (N=−1). Benar: (1+√5)/2 (N=−1) karena ((1+√5)/2)³ = 2+√5. Latihan: koreksi klaim bahwa Z[√−3] hanya memiliki 2 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada teorema klasifikasi Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan pembaca sebelum mengerjakan Bab 13–14 (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penyebut 2 berarti pecahan biasa (bukan bilangan bulat aljabar).</p>
  </details>
  <details>
  <summary><h3>B. Menyangka N(α) = ±1 cukup tanpa mengecek α ∈ O_{Q(√d)}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa banyak elemen rasional di Q(√d) memiliki norma ±1 tetapi bukan unit karena bukan bilangan bulat aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa banyak elemen rasional di Q(√d) memiliki norma ±1 tetapi bukan unit karena bukan bilangan bulat aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 3/5 + (4/5)i di Q(i) dengan N = 9/25 + 16/25 = 1</li>
    <li>Contoh 11/7 + (6/7)√2 di Q(√2) dengan N = (11/7)² − 2(6/7)² = (121 − 72)/49 = 1</li>
    <li>Syarat ganda: α ∈ O_{Q(√d)} DAN N(α) = ±1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan {α ∈ Q(√d) | N(α) = 1} memuat tak hingga banyak elemen non-bulat, sedangkan grup unit O_{Q(√d)}× hanya memuat bilangan bulat aljabar (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa Tr(α) ∈ Z. 2. Periksa N(α) ∈ Z (khususnya ±1). 3. Baru simpulkan α adalah unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Q(√−1), α = (3 + 4i)/5 memenuhi N(α) = 25/25 = 1, tetapi Tr(α) = 6/5 ∉ Z, sehingga α bukan unit Z[i]. Latihan: periksa apakah (3 + 2√2) dan (11 + 6√2)/5 merupakan unit di Z[√2].</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri titik rasional pada lingkaran/hiperbola dibahas secara terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan definisi Bab 5 subbab A (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya x² − dy² = 1 atas bilangan rasional saat diminta mencari unit.</p>
  </details>
  <details>
  <summary><h3>C. Mengacaukan tak teruraikan dengan prima di domain non-UFD</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan menyimpulkan bahwa faktorisasi menjadi tak teruraikan pasti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah kesalahan menyimpulkan bahwa faktorisasi menjadi tak teruraikan pasti tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh Z[√−5]: 6 = 2·3 = (1+√−5)(1−√−5)</li>
    <li>Perbedaan sifat prima vs tak teruraikan</li>
    <li>Perlunya uji UFD terlebih dahulu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya di daerah faktorisasi tunggal (UFD) setiap elemen tak teruraikan otomatis bersifat prima (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan apakah gelanggang O_{Q(√d)} adalah UFD. 2. Bila tidak, jangan mengasumsikan faktorisasi tunggal. 3. Uji langsung sifat prima π | αβ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan: "karena 2 tak teruraikan di Z[√−5] dan 2 | 6, maka 2 harus membagi 1+√−5 atau 1−√−5." Kenyataannya 2 tidak membagi keduanya. Latihan: berikan contoh tandingan serupa untuk angka 14 di Z[√−5] (petunjuk: 2·7 vs (3+√−5)(3−√−5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori ideal Dedekind tidak dipaksakan masuk ke buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan peringatan Bab 9 subbab D (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan lema Euclid pada sembarang gelanggang bilangan bulat kuadrat.</p>
  </details>
  <details>
  <summary><h3>D. Melupakan konjugat dalam solusi persamaan norma</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa membuang solusi negatif y < 0 (atau konjugat ᾱ) menghilangkan separuh solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa membuang solusi negatif y < 0 (atau konjugat ᾱ) menghilangkan separuh solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara x + y√d dan x − y√d</li>
    <li>Kasus dua orbit tak berasosiasi (seperti 3+√2 dan 3−√2 untuk N=7)</li>
    <li>Penerapan saat mencari semua solusi bilangan asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α bukan bilangan rasional dan N(α) = c, maka α dan ᾱ keduanya bernorma c namun belum tentu berasosiasi (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setelah menemukan α₀, selalu tulis juga ᾱ₀. 2. Periksa apakah α₀/ᾱ₀ ∈ O_{Q(√d)}. 3. Bila tidak, keduanya membentuk dua orbit terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² − 2y² = 7: α₀ = 3+√2 dan ᾱ₀ = 3−√2 memiliki rasio (3+√2)/(3−√2) = (11+6√2)/7 ∉ Z[√2], sehingga keduanya tak berasosiasi dan wajib diikutsertakan keduanya. Latihan: cek apakah 2+i dan 2−i berasosiasi di Z[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk elemen non-rasional α ∉ Q.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari jawaban tidak lengkap pada Bab 10 dan 15 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya satu orbit lalu mengklaim telah menemukan semua solusi positif.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan rumus norma tanpa menyesuaikan basis ω</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan kesalahan menuliskan N(a + bω) = a² − db² ketika ω = (1 + √d)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan kesalahan menuliskan N(a + bω) = a² − db² ketika ω = (1 + √d)/2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tepat untuk d ≡ 1 (mod 4): N(a + bω) = a² + ab + ((1−d)/4)b²</li>
    <li>Perbandingan dengan (u² − dv²)/4</li>
    <li>Contoh konkret di Z[√−3] dan Z[√5]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ω = (1 + √d)/2, maka N(a + bω) = a² + ab − ((d − 1)/4)b² (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah a + bω menjadi ((2a+b) + b√d)/2. 2. Terapkan rumus N = ((2a+b)² − db²)/4. 3. Sederhanakan menjadi a² + ab − ((d−1)/4)b².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[ω] dengan d = −3: N(a + bω) = a² + ab + b². Untuk 1 + ω: N = 1+1+1 = 3 (bukan 1+3 = 4!). Latihan: turunkan rumus N(a + bω) untuk d = 5 dan hitung N(2 + 3ω).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini khusus basis {1, (1+√d)/2}.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan hitung pada semua soal d ≡ 1 (mod 4) di Bab 13–14 (Alaca &amp; Williams, 2004, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti ω langsung dengan √d saat menghitung norma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan norma</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan berjenjang untuk mengasah perhitungan norma, jejak, invers, keterbagian, dan uji ketakteruraian dengan variasi angka baru.</p>
  <details>
  <summary><h3>A. Latihan dasar menghitung norma, jejak, dan invers</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran operasi inti pada lapangan kuadrat real dan imajiner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih kelancaran operasi inti pada lapangan kuadrat real dan imajiner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket soal Z[√d] untuk d = 2, 3, −1, −2, −5</li>
    <li>Paket soal Z[ω] untuk d = 5, −3, −7, 13</li>
    <li>Pengecekan hasil dengan mengalikan α·α⁻¹ = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban diverifikasi lewat α + ᾱ = Tr(α) dan α·ᾱ = N(α) (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis gelanggang berdasarkan d mod 4. 2. Hitung Tr dan N. 3. Tulis α⁻¹ = ᾱ/N(α) dalam bentuk sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk α = 4 − √−3 dalam Q(√−3), Tr = 8, N = 19, invers = (4 + √−3)/19. Latihan: hitung Tr, N, dan invers dari: (a) 5 − 3√2, (b) (3 + √−7)/2, (c) 2 + 5√−1, dan (d) (7 − √13)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1–4 (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyederhanakan pecahan saat pembilang dan penyebut memiliki faktor persekutuan.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membuktikan keterbagian dan non-keterbagian dengan norma</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji N(α) | N(β) sebagai penyaring awal dan pembagian langsung sebagai konfirmasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan uji N(α) | N(β) sebagai penyaring awal dan pembagian langsung sebagai konfirmasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus N(α) ∤ N(β) (gagal langsung)</li>
    <li>Kasus N(α) | N(β) namun β/α ∉ O_{Q(√d)}</li>
    <li>Kasus pembagian eksak β/α ∈ O_{Q(√d)}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α | β dalam O_{Q(√d)} mengharuskan β/α ∈ O_{Q(√d)} (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(α) dan N(β). 2. Cek apakah N(α) membagi N(β). 3. Bila membagi, hitung β·ᾱ/N(α) dan cek apakah hasilnya bulat aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji apakah 2 + √−1 membagi 7 + i di Z[i]: N(2+i)=5, N(7+i)=50 (membagi!); hasil bagi (7+i)(2−i)/5 = (15−5i)/5 = 3 − i ∈ Z[i], jadi membagi. Latihan: uji (a) 1+√−2 membagi 5+√−2, (b) 2−i membagi 3+4i, dan (c) 3 membagi 4+√−5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan teori ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3 subbab C (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada langkah 2 ketika N(α) | N(β) tanpa mengecek apakah hasil bagi benar-benar bulat.</p>
  </details>
  <details>
  <summary><h3>C. Latihan faktorisasi elemen di Z[i] dan Z[√−2]</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan bilangan bulat Gaussian dan Z[√−2] menjadi produk faktor tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memfaktorkan bilangan bulat Gaussian dan Z[√−2] menjadi produk faktor tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan faktor prima Z terlebih dahulu</li>
    <li>Mencari pembagi bernorma prima terkecil</li>
    <li>Verifikasi ulang dengan perkalian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[i] dan Z[√−2] adalah domain Euclidean sehingga faktorisasinya unik hingga unit (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(α). 2. Faktorkan N(α) menjadi prima. 3. Uji pembagian oleh faktor bernorma prima terkecil secara berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: faktorkan 10 di Z[i]: 10 = 2·5 = (1+i)(1−i)(2+i)(2−i) = −i(1+i)²(2+i)(2−i). Latihan: faktorkan secara lengkap: (a) 13 + i di Z[i], (b) 7 + 4i di Z[i], dan (c) 11 + 2√−2 di Z[√−2].</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada domain UFD sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan prosedur Bab 9 subbab E (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan faktor bernorma 2 atau 5 yang sebenarnya masih bisa terurai.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menguji ketakteruraian di Z[√−5] dan Z[√−6]</h3></summary>
  <p><strong>Catatan:</strong> Menyelidiki faktorisasi ganda di domain non-UFD dan membuktikan setiap faktor tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelidiki faktorisasi ganda di domain non-UFD dan membuktikan setiap faktor tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan solusi x² + 5y² = c untuk c kecil</li>
    <li>Pengecekan solusi x² + 6y² = c untuk c kecil</li>
    <li>Konfirmasi ketidakasosiasian dua faktorisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x² + |d|y² = k tak bersolusi untuk setiap pembagi sejati k | N(α), maka α tak teruraikan (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan pembagi sejati |N(α)|. 2. Uji ketiadaan solusi x² + |d|y² = k. 3. Susun bukti dua faktorisasi berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√−6], 10 = 2·5 = (2 + √−6)(2 − √−6). Karena x² + 6y² = 2 dan 5 tak bersolusi bulat, keempat faktor tak teruraikan. Latihan: temukan dua faktorisasi berbeda dari 22 di Z[√−6] (2·11 vs (4 + √−6)(4 − √−6)) dan buktikan tak berasosiasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyentuh hitungan grup kelas ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kajian Bab 9 subbab B (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa 2 dan 2+√−6 tidak saling berasosiasi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan tantangan identitas komposisi norma</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perkalian elemen di Q(√d) untuk membangun representasi bilangan komposit besar sebagai bentuk kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan perkalian elemen di Q(√d) untuk membangun representasi bilangan komposit besar sebagai bentuk kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi x² + y² = N untuk hasil kali 3 prima</li>
    <li>Komposisi x² + 2y² = N</li>
    <li>Komposisi x² − 2y² = N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pilihan konjugat berbeda menghasilkan kombinasi tanda berbeda dalam perkalian (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis masing-masing faktor sebagai norma. 2. Pilih tanda konjugat untuk tiap faktor. 3. Kalikan dan ambil bagian real/imajiner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5×13×17 = 1105. Dari (2+i)(3+2i)(4+i) = (4+7i)(4+i) = 9 + 32i, diperoleh 1105 = 9² + 32². Latihan: cari minimal dua representasi lain dari 1105 = x² + y² dengan membalik tanda konjugat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai algoritma Cornacchia.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 3 subbab B dengan latihan mandiri (Alaca &amp; Williams, 2004, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda ketika mengalikan tiga bilangan kompleks berturut-turut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan unit</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan sistematis untuk menemukan, menormalisasi, membangkitkan, dan membuktikan kefundamentalan unit pada lapangan kuadrat real.</p>
  <details>
  <summary><h3>A. Latihan menguji keanggotaan grup unit</h3></summary>
  <p><strong>Catatan:</strong> Menyaring kandidat elemen yang diberikan agar hanya elemen bulat aljabar bernorma ±1 yang lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyaring kandidat elemen yang diberikan agar hanya elemen bulat aljabar bernorma ±1 yang lolos.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Campuran elemen bulat aljabar dan pecahan non-bulat</li>
    <li>Campuran norma ±1, ±2, ±4</li>
    <li>Penggunaan syarat Tr, N ∈ Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u ∈ O_{Q(√d)}× ⇔ Tr(u) ∈ Z dan N(u) = ±1 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Tr(u) dan pastikan bulat. 2. Hitung N(u) dan pastikan bernilai +1 atau −1. 3. Tuliskan invers u⁻¹ bila lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (3 + √5)/2 adalah unit (= φ²) karena Tr = 3 ∈ Z dan N = (3² − 5)/4 = 1. Latihan: uji (a) 7 + 4√3, (b) (5 + 3√5)/2, (c) (2 + √3)/1, dan (d) (1 + √10)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4–5 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai elemen bernorma 1 sebagai non-unit hanya karena berpenyebut 2.</p>
  </details>
  <details>
  <summary><h3>B. Latihan mencari unit fundamental dengan pencarian y</h3></summary>
  <p><strong>Catatan:</strong> Menemukan unit fundamental untuk d menengah memakai pencarian nilai y terkecil secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan unit fundamental untuk d menengah memakai pencarian nilai y terkecil secara rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal d = 14, 15, 22, 26, 29</li>
    <li>Catatan pemakaian persamaan u² − dv² = ±4 untuk d = 29</li>
    <li>Verifikasi akhir norm = ±1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cari y ≥ 1 terkecil sehingga dy² ± 1 kuadrat sempurna (atau v ≥ 1 ganjil untuk dv² ± 4 saat d ≡ 1 mod 4) (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa d mod 4. 2. Uji berurutan y = 1, 2, 3, ... . 3. Hentikan pada solusi pertama dan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d = 22: pencarian hingga y = 42 memberikan 22·42² + 1 = 38809 = 197², sehingga unit fundamentalnya 197 + 42√22 (cek: 197² − 22·42² = 38809 − 38808 = 1). Latihan: cari unit fundamental untuk d = 26, d = 37, dan d = 29.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk d yang melompat besar disarankan memakai bantuan kalkulator/Python.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih disiplin perhitungan Bab 7 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kemungkinan N = −1 sebelum berhenti di solusi N = +1.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membuktikan tidak adanya unit bernorma −1</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bukti ringkas dan kedap-celah memakai aritmetika modulo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti ringkas dan kedap-celah memakai aritmetika modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian d = 7, 11, 15, 23, 35</li>
    <li>Pilihan modulus tepat (4 atau faktor prima p ≡ 3 mod 4)</li>
    <li>Pengamatan bentuk umum d ≡ 3 (mod 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontradiksi muncul saat residu kuadrat −1 modulo p tidak ada untuk p ≡ 3 (mod 4) (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan x² − dy² = −1. 2. Reduksi modulo p (dengan p | d, p ≡ 3 mod 4) atau mod 4. 3. Tunjukkan tak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada d = 35, reduksi mod 7 menghasilkan x² ≡ −1 ≡ 6 (mod 7); padahal kuadrat mod 7 hanya {0, 1, 2, 4}. Latihan: buktikan ketiadaan unit bernorma −1 untuk d = 19, d = 22, dan d = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus khusus d = 34 (diperlukan periode pecahan lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 6 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan bahwa d = 22 punya solusi karena 22 ≡ 2 (mod 4) tanpa mengecek faktor prima 11 | 22.</p>
  </details>
  <details>
  <summary><h3>D. Latihan normalisasi dan penulisan unit dalam basis ⟨ε⟩</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sembarang unit bertanda atau kecil (< 1) ke bentuk standar ±εⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah sembarang unit bertanda atau kecil (< 1) ke bentuk standar ±εⁿ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani unit negatif −u</li>
    <li>Menangani unit 0 < u < 1 via invers konjugat</li>
    <li>Menentukan eksponen n lewat rasio logaritma lalu verifikasi eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap u ∈ O_{Q(√d)}× tepat memiliki satu representasi ±εⁿ dengan n ∈ Z (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tanda s = sign(u). 2. Jika |u| < 1, gunakan invers dan balik tanda eksponen n. 3. Verifikasi eksak ε^|n|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Q(√5), φ = (1+√5)/2; untuk u = (√5 − 1)/2 ≈ 0,618 = φ⁻¹, jadi s = +, n = −1. Latihan: nyatakan −(17 − 12√2) di Q(√2) dan 7 − 4√3 di Q(√3) dalam bentuk ±εⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai tabel ε dari Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8 subbab B dan E (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda eksponen (menulis n = +2 alih-alih n = −2) untuk unit antara 0 dan 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangkitkan pangkat unit ε², ε³, ε⁴</h3></summary>
  <p><strong>Catatan:</strong> Menghitung deretan pangkat unit fundamental dan memeriksa pola tanda norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung deretan pangkat unit fundamental dan memeriksa pola tanda norma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan rekursif untuk menghemat kerja</li>
    <li>Pengecekan N(εⁿ) = N(ε)ⁿ</li>
    <li>Pola paritas x_n dan y_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan εⁿ = ε·ε^{n−1} untuk meminimalkan risiko kesalahan aritmetika (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari ε¹. 2. Kalikan terus dengan ε. 3. Verifikasi norma di setiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d = 6 (ε = 5 + 2√6, N = +1): ε² = 49 + 20√6 (cek: 2401 − 2400 = 1). Latihan: hitung ε², ε³, ε⁴ untuk d = 5 (ε = (1+√5)/2) dan amati hubungannya dengan bilangan Fibonacci dan Lucas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teori deret Lucas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan soal cerita Bab 15 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor 1/2 dalam perkalian (a + b√5)/2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita menyusun solusi dari unit</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan masalah geometris, penjumlahan berurutan, dan sistem bilangan bulat menjadi persamaan norma lapangan kuadrat lalu menyelesaikannya memakai unit.</p>
  <details>
  <summary><h3>A. Masalah bilangan segitiga yang juga kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Mengubah T_k = k(k+1)/2 = m² menjadi persamaan Pell x² − 2y² = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah T_k = k(k+1)/2 = m² menjadi persamaan Pell x² − 2y² = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x = 2k + 1 dan y = 2m</li>
    <li>Diperoleh (2k+1)² − 8m² = 1 → x² − 2y² = 1</li>
    <li>Pembangkitan solusi dari unit ε = 3 + 2√2 = (1 + √2)²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan segitiga-kuadrat dihasilkan oleh pangkat genap unit fundamental Q(√2): (1 + √2)^{2n} (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis k(k+1)/2 = m². 2. Kalikan 8 dan tambah 1: (2k+1)² − 2(2m)² = 1. 3. Ambil solusi Pell positif (x_n, y_n) dengan x_n ganjil dan y_n genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>n=1: 3+2√2 → k=1, m=1 (T₁=1); n=2: 17+12√2 → k=8, m=6 (T₈=36=6²); n=3: 99+70√2 → k=49, m=35 (T₄₉=1225=35²). Latihan: hitung bilangan segitiga-kuadrat keempat (n=4).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan fakta unit Q(√2) dari Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya terapan langsung teori unit pada problem klasik (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah y_n genap sehingga m = y_n/2 benar-benar bulat.</p>
  </details>
  <details>
  <summary><h3>B. Rumah bernomor berurutan (teka-teki Ramanujan)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah jumlah nomor rumah sebelum rumah nomor h sama dengan jumlah setelahnya hingga N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah jumlah nomor rumah sebelum rumah nomor h sama dengan jumlah setelahnya hingga N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan 1+2+...+(h−1) = (h+1)+...+N</li>
    <li>Reduksi ke 2h² = N(N+1) → (2N+1)² − 2(2h)² = 1</li>
    <li>Kaitan erat dengan bilangan segitiga-kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi jumlah seimbang tepat ekuivalen dengan (2N + 1)² − 8h² = 1 (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sederhanakan deret menjadi h² = N(N+1)/2. 2. Gunakan solusi Pell x_n + y_n√2 = (1+√2)^{2n}. 3. Hitung N = (x_n − 1)/2 dan h = y_n/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N antara 50 dan 500: dari n=4 diperoleh x₄=577, y₄=408 → N = 288, h = 204. Cek: 204² = 41616 = 288×289/2! Latihan: cari pasangan (N, h) berikutnya setelah N = 288.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji variasi batas lain di luar rentang dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A dengan narasi masalah klasik terkenal (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan sisi kanan sebagai (h−1)² alih-alih h² saat menyederhanakan deret.</p>
  </details>
  <details>
  <summary><h3>C. Tripel Pythagoras dengan dua sisi siku berselisih satu</h3></summary>
  <p><strong>Catatan:</strong> Mencari semua tripel (a, a+1, c) menggunakan persamaan Pell x² − 2y² = −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari semua tripel (a, a+1, c) menggunakan persamaan Pell x² − 2y² = −1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari a² + (a+1)² = c² → (2a+1)² − 2c² = −1</li>
    <li>Pembangkitan oleh pangkat ganjil unit fundamental (1+√2)^{2n−1}</li>
    <li>Contoh berurutan (3,4,5), (20,21,29), (119,120,169)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tripel Pythagoras berselisih satu dibangkitkan langsung oleh (1 + √2)^{2n−1} = x_n + c_n√2 dengan a = (x_n − 1)/2 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan persamaan a² + (a+1)² = c² dengan 2. 2. Bentuk kuadrat sempurna (2a+1)² − 2c² = −1. 3. Ambil pangkat ganjil dari 1 + √2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>n=1: 1+√2 (trivial); n=2: (1+√2)³ = 7+5√2 → a=3, a+1=4, c=5; n=3: (1+√2)⁵ = 41+29√2 → a=20, 21, 29. Latihan: cari tripel keempat dari (1+√2)⁷.</p>
  <h4>Batas Cakupan</h4>
  <p>Tripel Pythagoras umum dibahas di cabang teori bilangan dasar (Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan peran unit bernorma −1 dalam geometri segitiga siku (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil pangkat genap (norma +1) yang malah tidak memenuhi selisih satu.</p>
  </details>
  <details>
  <summary><h3>D. Masalah susunan pasukan berbentuk persegi dan selisih 1</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan cerita pasukan yang dapat diatur dalam grid persegi a×a atau tiga grid b×b bersisa 1 sebagai x² − 3y² = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan cerita pasukan yang dapat diatur dalam grid persegi a×a atau tiga grid b×b bersisa 1 sebagai x² − 3y² = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model persamaan a² − 3b² = 1</li>
    <li>Pemakaian unit fundamental Q(√3): ε = 2 + √3</li>
    <li>Pengembangan skenario dengan c = 2 atau c = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap susunan yang memenuhi a² − 3b² = 1 diperoleh dari (2 + √3)ⁿ = a_n + b_n√3 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terjemahkan kalimat ke persamaan kuadrat dua peubah. 2. Identifikasi d = 3. 3. Bangkitkan solusi berturut-turut dengan ε = 2 + √3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Solusi terkecil: (2, 1) → a=2, b=1 (4 = 3·1 + 1); kedua: (7, 4) → 49 = 3·16 + 1; ketiga: (26, 15) → 676 = 3·225 + 1. Latihan: cari ukuran pasukan pertama di atas 1000 prajurit.</p>
  <h4>Batas Cakupan</h4>
  <p>Skenario tidak mensyaratkan faktor tambahan di luar x² − dy² = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai Q(√3) dari Bab 11 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan bahwa kedua bilangan a dan b bernilai positif.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan pasangan solusi di dalam batas tertentu</h3></summary>
  <p><strong>Catatan:</strong> Memilih jumlah solusi N(α) = c yang jatuh di rentang 1 ≤ x ≤ M menggunakan pertumbuhan eksponensial εⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jumlah solusi N(α) = c yang jatuh di rentang 1 ≤ x ≤ M menggunakan pertumbuhan eksponensial εⁿ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis x_n ≈ εⁿ / 2</li>
    <li>Menaksir batas indeks n ≤ ln(2M) / ln(ε)</li>
    <li>Memeriksa solusi ujung secara eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak solusi positif x² − dy² = 1 dengan x ≤ M kira-kira sama dengan ⌊ln(2M) / ln(ε)⌋ (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil ε > 1 bernorma +1. 2. Hitung ln(2M)/ln(ε). 3. Uji nilai n di sekitar batas atas tersebut secara eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berapa solusi x² − 3y² = 1 dengan 1 ≤ x ≤ 1000? ε = 2+√3 ≈ 3,732 → ln(2000)/ln(3,732) ≈ 5,77. Cek n=5: 362 + 209√3 (362 ≤ 1000), n=6: 1351 + 780√3 (> 1000). Jadi tepat ada 5 solusi! Latihan: hitung banyak solusi x² − 2y² = 1 dengan 1 ≤ x ≤ 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan asimtotik hanya dipakai membatasi n; jumlah pasti wajib dihitung eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke Bab 16 tentang taksiran jumlah solusi (Stewart &amp; Tall, 2025, Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ε bernorma −1 langsung tanpa mengambil ε² ketika mencari solusi +1 saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak solusi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis laju pertumbuhan eksponensial pangkat unit untuk menaksir banyaknya solusi persamaan norma di dalam selang besar tanpa menghitung satu per satu.</p>
  <details>
  <summary><h3>A. Rumus asimtotik x_n ≈ (1/2)εⁿ dan y_n ≈ εⁿ/(2√d)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pendekatan akurat x_n dan y_n karena konjugat |ε̄| = ε⁻¹ < 1 meluruh cepat ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan pendekatan akurat x_n dan y_n karena konjugat |ε̄| = ε⁻¹ < 1 meluruh cepat ke nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku peluruh (ε̄)ⁿ = (±1)ⁿ ε⁻ⁿ → 0</li>
    <li>Kesalahan pendekatan < 1 untuk n ≥ 2</li>
    <li>Kecepatan pertumbuhan eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena |ε̄| = 1/ε < 1, maka x_n = round(εⁿ / 2) untuk n cukup besar (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ε > 1. 2. Hitung εⁿ / 2. 3. Buktikan bahwa untuk |ε̄ⁿ|/2 < 0,5, bilangan bulat terdekat pasti tepat sama dengan x_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 3 (ε = 2+√3 ≈ 3,73205): n=3 → ε³/2 ≈ 25,990 → x₃ = 26 (tepat!); n=4 → ε⁴/2 ≈ 96,997 → x₄ = 97 (tepat!). Latihan: taksir x₅ pada d = 2 (ε = 1+√2 ≈ 2,41421) lalu cek hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isu presisi titik mengambang untuk n > 50.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan formula Binet dari Bab 7 subbab B (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan biasa saat n = 1 di mana suku |ε̄|/2 masih cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir cacah solusi x² − dy² = 1 dengan x ≤ M</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan banyaknya solusi di bawah M langsung dengan regulator R_K = ln(ε).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan banyaknya solusi di bawah M langsung dengan regulator R_K = ln(ε).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus cacah ≈ ln(2M) / R_K</li>
    <li>Hubungan berbanding terbalik: regulator besar berarti solusi sangat jarang</li>
    <li>Perbandingan d = 2, d = 3, dan d = 19</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang [1, M], cacah solusi Pell positif berbanding lurus dengan ln(M) dan berbanding terbalik dengan regulator ln(ε) (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari unit fundamental ε > 1 bernorma +1. 2. Hitung R = ln(ε). 3. Bagi ln(2M) dengan R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hingga M = 10⁶: ln(2·10⁶) ≈ 14,51. Pada d=2 (ε²=5,828, R=1,763) ada ≈ 8 solusi; pada d=3 (R=1,317) ada ≈ 11 solusi; pada d=19 (ε=170+39√19, R=5,829) hanya ≈ 2 solusi! Latihan: taksir cacah solusi hingga M = 10⁹ untuk d = 6 dan d = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran ini hanya menghitung solusi positif (x, y > 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan makna praktis regulator Bab 8 subbab D (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan M (skala linier) alih-alih ln(M) (skala logaritmik).</p>
  </details>
  <details>
  <summary><h3>C. Taksiran cacah solusi untuk persamaan norma umum N(α) = c</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan taksiran satu orbit dengan jumlah orbit dasar t untuk menaksir total solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalikan taksiran satu orbit dengan jumlah orbit dasar t untuk menaksir total solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah orbit dasar t</li>
    <li>Rumus total ≈ t · ln(2M / √c) / ln(ε₊)</li>
    <li>Ketergantungan t terhadap faktorisasi prima c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika N(α) = c memiliki t orbit unit yang tidak berasosiasi, total solusi positif dengan x ≤ M mendekati t·ln(2M/√c)/ln(ε₊) (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan seluruh solusi dasar (t buah) memakai batas Nagell. 2. Hitung kepadatan logaritmik satu orbit. 3. Kalikan dengan t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² − 2y² = 7 ada t = 2 orbit (dari 3+√2 dan 3−√2). Hingga M = 1000, tiap orbit menyumbang ≈ 3–4 solusi sehingga total ≈ 7–8 solusi positif. Latihan: hitung tepat banyak solusi x² − 2y² = 7 dengan 1 ≤ x ≤ 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus jumlah orbit dari teori bentuk kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 10 subbab D dan subbab B bab ini (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan selalu hanya ada 1 orbit (t = 1) untuk setiap nilai c.</p>
  </details>
  <details>
  <summary><h3>D. Cacah titik bulat pada lingkaran x² + y² = N (lapangan imajiner)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kasus real (O(ln M) solusi) dengan kasus imajiner (jumlah solusi berhingga).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kasus real (O(ln M) solusi) dengan kasus imajiner (jumlah solusi berhingga).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran |O_{Q(√−1)}×| = 4</li>
    <li>Rumus Jacobi r₂(N) = 4(d₁(N) − d₃(N))</li>
    <li>Dampak langsung grup unit berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d < 0, persamaan N(α) = N selalu memiliki hanya berhingga banyak solusi bulat (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan N menjadi prima. 2. Hitung pembagi N ≡ 1 (mod 4) dikurangi pembagi ≡ 3 (mod 4). 3. Kalikan dengan 4 (banyak unit Z[i]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 65 = 5·13: pembagi ≡ 1 mod 4 adalah {1, 5, 13, 65} (4 buah), pembagi ≡ 3 mod 4 adalah ∅ (0 buah), sehingga r₂(65) = 4(4−0) = 16 titik bulat. Latihan: hitung r₂(25) dan r₂(45) lalu daftar titik kuadran pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian rumus Jacobi r₂(N) tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan menuju Bab 1–2 Buku 33 (pencacahan titik kisi lingkaran) (Stewart &amp; Tall, 2025, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira r₂(N) adalah jumlah cara tak berurutan alih-alih pasangan terurut (x, y) ∈ Z².</p>
  </details>
  <details>
  <summary><h3>E. Pertumbuhan rasio konvergen x_n / y_n menuju √d</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana deretan solusi Pell menghasilkan hampiran rasional luar biasa akurat bagi √d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana deretan solusi Pell menghasilkan hampiran rasional luar biasa akurat bagi √d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih |x_n/y_n − √d| = 1 / (y_n(x_n + y_n√d)) < 1 / (2√d·y_n²)</li>
    <li>Kesalahan menurun seperti ε⁻²ⁿ</li>
    <li>Kaitan erat dengan aproksimasi Diophantine</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap solusi Pell (x_n, y_n) memenuhi |x_n/y_n − √d| < 1 / (2√d · y_n²) (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi x_n² − dy_n² = ±1 dengan y_n²(x_n/y_n + √d). 2. Perkirakan penyebut dengan 2√d. 3. Hitung akurasi desimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 2: x₃/y₃ = 7/5 = 1,400 (galat 0,014); x₄/y₄ = 17/12 ≈ 1,4167 (galat 0,0025); x₅/y₅ = 41/29 ≈ 1,4138 (galat 0,0004). Latihan: hitung galat |97/56 − √3| dari solusi x₄, y₄ pada Q(√3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum Teorema Hurwitz/Dirichlet berada di Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 31 dengan Buku 24–28 (pecahan lanjut) (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung galat tanpa menyertakan faktor 2√d pada penyebut sehingga estimasi terlalu longgar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Lapangan kuadrat dan Pell</h2></summary>
<p><strong>Catatan:</strong> Merangkum keterkaitan struktural antara teori aljabar lapangan kuadrat, pecahan lanjut periodik, persamaan Pell termodifikasi, serta pengantar menuju teori kelas ideal.</p>
  <details>
  <summary><h3>A. Peta korespondensi tiga bahasa: aljabar, Pell, dan pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memetakan satu fakta yang sama ke tiga sudut pandang berbeda: unit O_{Q(√d)}×, solusi Pell, dan konvergen √d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan satu fakta yang sama ke tiga sudut pandang berbeda: unit O_{Q(√d)}×, solusi Pell, dan konvergen √d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahasa aljabar: unit ε = x + y√d</li>
    <li>Bahasa Diophantine: solusi x² − dy² = ±1</li>
    <li>Bahasa aproksimasi: konvergen ke-(kL−1) dari √d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga pendekatan menghasilkan pasangan bilangan bulat positif minimal (x₁, y₁) yang identik (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari √d. 2. Konvergen pecahan lanjut menghasilkan (x, y) minimal. 3. Terjemahkan ke unit fundamental lapangan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 7: pecahan lanjut √7 = [2; 1, 1, 1, 4] (periode 4). Konvergen ke-3 adalah 8/3, tepat bersesuaian dengan solusi Pell (8, 3) dan unit fundamental 8 + 3√7! Latihan: cocokan d = 6 = [2; 2, 4] dengan unit fundamental 5 + 2√6.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti periodisitas Lagrange dirujuk ke Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 24–28 dan Buku 31 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil konvergen yang salah indeks sehingga menghasilkan norm ≠ ±1.</p>
  </details>
  <details>
  <summary><h3>B. Pell termodifikasi x² − dy² = ±4 pada d ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tuntas mengapa pada d ≡ 1 (mod 4), unit setengah bulat berkaitan dengan persamaan ±4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara tuntas mengapa pada d ≡ 1 (mod 4), unit setengah bulat berkaitan dengan persamaan ±4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan (2a + b)² − db² = 4·N(a + bω)</li>
    <li>Kasus ketika tidak ada unit setengah bulat (misal d = 17: unit 4 + √17 ∈ Z[√17])</li>
    <li>Kasus ketika muncul unit setengah bulat (d = 5, 13, 21, 29)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d ≡ 1 (mod 4), solusi unit di O_{Q(√d)} tepat bersesuaian dengan u² − dv² = ±4 dengan u ≡ v (mod 2) (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa u, v ganjil terlebih dahulu untuk u² − dv² = ±4. 2. Jika ditemukan, unit fundamental berupa setengah bulat. 3. Jika hanya genap, bagi 2 dan kembali ke Z[√d].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>d = 5 → u=1, v=1 → 1−5=−4 (setengah bulat (1+√5)/2); d = 21 → u=5, v=1 → 25−21=+4 (setengah bulat (5+√21)/2); d = 17 → tak ada solusi ganjil kecil, unit 4+√17 ∈ Z[√17]. Latihan: uji apakah d = 33 memiliki unit fundamental di Z[√33] (23 + 4√33, karena 23² − 33·4² = 529 − 528 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kriteria penuh berdasarkan kelas kongruensi d mod 8 tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4, 7, dan 11 (Alaca &amp; Williams, 2004, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua d ≡ 1 (mod 4) wajib memiliki unit fundamental berbentuk setengah bulat (contoh tandingan: d = 17, d = 33).</p>
  </details>
  <details>
  <summary><h3>C. Implikasi terhadap kelas ekuivalensi bentuk kuadrat biner</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas hubungan antara x² − dy² dan representasi bilangan oleh bentuk ax² + bxy + cy².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara ringkas hubungan antara x² − dy² dan representasi bilangan oleh bentuk ax² + bxy + cy².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskriminan Δ = b² − 4ac</li>
    <li>Hubungan Δ = D dengan diskriminan lapangan</li>
    <li>Bentuk utama x² − dy² mewakili kelas identitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap unit bernorma +1 mengawetkan bentuk kuadrat utama melalui transformasi linier berdeterminan +1 (SL₂(Z)) (Alaca &amp; Williams, 2004, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis matriks M_ε dari Bab 3 subbab D. 2. Pastikan det(M_ε) = +1. 3. Lihat bahwa M_ε memetakan kisi solusi ke dirinya sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 3, M_ε = [[2, 3], [1, 2]] memiliki det = 1; transformasi (x', y') = (2x+3y, x+2y) mempertahankan x'² − 3y'² = x² − 3y². Latihan: verifikasi bahwa matriks untuk d = 6 ([[5, 12], [2, 5]]) mempertahankan x² − 6y².</p>
  <h4>Batas Cakupan</h4>
  <p>Teori grup kelas penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesinambungan menuju teori bilangan aljabar lanjut (Alaca &amp; Williams, 2004, Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan matriks dengan determinan −1 yang membalik tanda x² − dy².</p>
  </details>
  <details>
  <summary><h3>D. Sekilas jembatan menuju teori ideal dan bilangan kelas</h3></summary>
  <p><strong>Catatan:</strong> Mengantar pembaca melihat bagaimana kegagalan faktorisasi tunggal di Z[√−5] diselesaikan melalui ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengantar pembaca melihat bagaimana kegagalan faktorisasi tunggal di Z[√−5] diselesaikan melalui ideal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi singkat ideal (2, 1 + √−5)</li>
    <li>Perkalian ideal (2, 1+√−5)² = (2)</li>
    <li>Jumlah kelas h_K = 2 pada Q(√−5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Q(√−5), faktorisasi 6 = 2·3 = (1+√−5)(1−√−5) menjadi tunggal pada tingkat ideal prima (Stewart &amp; Tall, 2025, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perkenalkan ideal non-utama P = (2, 1+√−5). 2. Tunjukkan P² = (2). 3. Lihat bahwa (6) terurai menjadi P²·Q·Q̄ secara unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasnya: (2) = P², (3) = Q·Q̄, (1+√−5) = P·Q, dan (1−√−5) = P·Q̄. Kedua cara mengalikan menghasilkan P²·Q·Q̄ yang sama! Latihan: periksa dengan intuisi yang sama bahwa elemen 2 di Z[√−5] tidak bisa menjadi ideal utama tunggal yang prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi lengkap Dedekind domain sengaja dibatasi sebagai wawasan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup konseptual sebelum kajian kasus Bab 18 (Stewart &amp; Tall, 2025, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elemen 2 di Z[√−5] dan ideal (2) adalah objek prima yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan singkat lapangan kuadrat vs kubik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa struktur unit jauh lebih rumit ketika derajat perluasan naik ke 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa struktur unit jauh lebih rumit ketika derajat perluasan naik ke 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapangan kuadrat real: rank unit = 1 (satu pembangkit ε)</li>
    <li>Lapangan kubik real murni (misal Q(∛2)): rank unit = 1 tapi 2 embedding kompleks</li>
    <li>Lapangan kubik real total: rank unit = 2 (dua unit fundamental)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Teorema Unit Dirichlet, rank bebas grup unit adalah r₁ + r₂ − 1, yang bernilai 0 untuk d < 0 dan 1 untuk d > 0 (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah embedding real r₁. 2. Hitung jumlah pasang embedding kompleks r₂. 3. Hitung rank = r₁ + r₂ − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Q(√−5): r₁=0, r₂=1 → rank 0 (unit hingga). Q(√2): r₁=2, r₂=0 → rank 1 (satu pembangkit). Q(∛2): r₁=1, r₂=1 → rank 1 (unit ∛2 − 1 bernorma 1). Latihan: verifikasi bahwa (∛2 − 1)(∛4 + ∛2 + 1) = (∛2)³ − 1³ = 1 sehingga N(∛2 − 1) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar intuitif derajat 3.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka perspektif ke teori bilangan aljabar tingkat pascasarjana (Alaca &amp; Williams, 2004, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua lapangan real berderajat n selalu memiliki rank unit n − 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus unit pada lapangan akar dua</h2></summary>
<p><strong>Catatan:</strong> Menyusun kajian kasus terpadu pada lapangan kuadrat paling fundamental, Q(√2), mencakup basis integral, unit fundamental, sifat Euclidean, deret bilangan Pell, hingga aplikasi aproksimasi.</p>
  <details>
  <summary><h3>A. Fondasi Z[√2]: basis, norma, dan sifat Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa O_{Q(√2)} = Z[√2] dan membuktikan algoritma pembagian dengan sisa bernorma < |N(β)|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa O_{Q(√2)} = Z[√2] dan membuktikan algoritma pembagian dengan sisa bernorma < |N(β)|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena 2 ≡ 2 (mod 4), basis integralnya {1, √2}</li>
    <li>Bukti N(x + y√2) = x² − 2y² bernilai |r| ≤ 1/2·|N(β)|</li>
    <li>Akibat: Z[√2] adalah UFD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap α, β ∈ Z[√2] (β ≠ 0), terdapat γ, ρ ∈ Z[√2] dengan α = βγ + ρ dan |N(ρ)| < |N(β)| (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung α/β = u + v√2 ∈ Q(√2). 2. Bulatkan u, v ke bilangan bulat terdekat a, b (|u−a| ≤ 1/2, |v−b| ≤ 1/2). 3. Peroleh |N((u−a)+(v−b)√2)| ≤ 1/4 + 2(1/4) = 3/4 < 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bagi α = 5 + 3√2 oleh β = 2 + √2: α/β = (5+3√2)(2−√2)/2 = (4 + √2)/2 = 2 + 0,5√2. Pembulatan γ = 2 memberi ρ = (5+3√2) − (4+2√2) = 1 + √2, dengan |N(ρ)| = 1 < |N(β)| = 2. Latihan: lakukan pembagian Euclidean untuk α = 7 + 2√2 dan β = 3 + √2.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat Euclidean hanya dibuktikan untuk d = 2 (kasus norm-Euclidean klasik).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1–4 pada satu objek konkret (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil nilai mutlak |N(ρ)| saat memeriksa syarat sisa lebih kecil dari pembagi.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian lengkap ε = 1 + √2 adalah unit fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan bukti kedap-celah bahwa tidak ada unit Z[√2] yang berada di antara 1 dan 1 + √2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan dengan bukti kedap-celah bahwa tidak ada unit Z[√2] yang berada di antara 1 dan 1 + √2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat u = a + b√2 > 1 dan N(u) = ±1</li>
    <li>Bukti 0 < u⁻¹ = |a − b√2| < 1 memaksa a ≥ 1 dan b ≥ 1</li>
    <li>Nilai minimum tercapai tepat di (a, b) = (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena a ≥ 1 dan b ≥ 1 untuk setiap unit u = a + b√2 > 1, nilai minimum u tepat adalah 1 + √2 (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misal u = a + b√2 > 1 dengan N(u) = ±1. 2. Karena ū = ±u⁻¹, maka |ū| < 1. 3. Jumlahkan: 2a = u + ū > 0 ⇒ a ≥ 1; kurangkan: 2b√2 = u − ū > 0 ⇒ b ≥ 1. 4. Jadi u ≥ 1 + √2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari ketidaksetaraan ini langsung mustahil ada unit di interval (1, 1 + √2). Latihan: gunakan argumen yang persis sama untuk membuktikan 2 + √3 adalah unit fundamental Z[√3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan pecahan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti percontohan dari Bab 8 subbab C (Alaca &amp; Williams, 2004, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kemungkinan ū bernilai negatif (−u⁻¹) saat menyimpulkan tanda a dan b.</p>
  </details>
  <details>
  <summary><h3>C. Deretan bilangan Pell dan Pell–Lucas dari (1 + √2)ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi koefisien (1 + √2)ⁿ = H_n + P_n√2 dengan relasi rekursi dan sifat keterbagiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi koefisien (1 + √2)ⁿ = H_n + P_n√2 dengan relasi rekursi dan sifat keterbagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan Pell: P₀=0, P₁=1, P₂=2, P₃=5, P₄=12, P₅=29</li>
    <li>Bilangan setengah Pell–Lucas: H₀=1, H₁=1, H₂=3, H₃=7, H₄=17, H₅=41</li>
    <li>Identitas H_n² − 2P_n² = (−1)ⁿ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekursi: P_{n+1} = 2P_n + P_{n−1} dan H_{n+1} = 2H_n + H_{n−1} (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari H₀=1, P₀=0 dan H₁=1, P₁=1. 2. Terapkan rekursi ×2 + suku sebelumnya. 3. Cek selalu H_n² − 2P_n² = (−1)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5: H₅ = 2(17)+7 = 41, P₅ = 2(12)+5 = 29; cek: 41² − 2·29² = 1681 − 1682 = −1 = (−1)⁵! Latihan: hitung H₆, P₆, H₇, dan P₇ serta periksa identitas normanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat aritmetika lanjut bilangan Pell (seperti prima Pell) tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum pola pangkat dari Bab 7 dan 15 (Alaca &amp; Williams, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rekursi menjadi P_{n+1} = P_n + P_{n−1} (Fibonacci) alih-alih 2P_n + P_{n−1}.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi prima rasional dan faktorisasi penuh di Z[√2]</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan ketiga perilaku prima rasional di Z[√2]: bercabang (p=2), terurai (p ≡ ±1 mod 8), dan tetap inert (p ≡ ±3 mod 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan ketiga perilaku prima rasional di Z[√2]: bercabang (p=2), terurai (p ≡ ±1 mod 8), dan tetap inert (p ≡ ±3 mod 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>p = 2 = (√2)² (bercabang/ramified)</li>
    <li>p = 7 = (3+√2)(3−√2) dan p = 17 = (5+2√2)(5−2√2) (terurai/split)</li>
    <li>p = 3, 5, 11, 13 tetap tak teruraikan (inert)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam Z[√2], prima ganjil p terurai jika dan hanya jika simbol Legendre (2/p) = +1, yaitu p ≡ ±1 (mod 8) (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa p = 2 (khusus: (√2)²). 2. Untuk p ganjil, hitung p mod 8. 3. Jika 1 atau 7, cari x² − 2y² = ±p; jika 3 atau 5, p tetap tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi: 23 ≡ 7 (mod 8) → 5² − 2(1)² = 23 → 23 = (5+√2)(5−√2)! Sebaliknya 19 ≡ 3 (mod 8) tetap tak teruraikan. Latihan: klasifikasikan p = 29, 31, 41, dan 43 dalam Z[√2].</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada hukum resiprositas kuadratik (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan tema norma dan keteruraian dengan contoh lengkap (Stewart &amp; Tall, 2025, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 3 bisa terurai di Z[√2] karena 3 − 2 = 1² (salah: tanda seharusnya x² − 2y² = ±3).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis dan jembatan ke Buku 32–33</h3></summary>
  <p><strong>Catatan:</strong> Menarik benang merah dari Q(√2) menuju teori polinomial atas lapangan hingga (Buku 32) dan titik kisi geometris (Buku 33).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menarik benang merah dari Q(√2) menuju teori polinomial atas lapangan hingga (Buku 32) dan titik kisi geometris (Buku 33).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Q(√2) ≅ Q[x]/(x² − 2) sebagai cikal bakal Buku 32</li>
    <li>Kisi Z[√2] di bidang sebagai pengantar Buku 33</li>
    <li>Rangkuman daftar pustaka dan peta kompetensi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapangan kuadrat Q(√d) adalah kuosien gelanggang polinomial Q[x]/(x² − d) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan konstruksi formal polinomial tak teruraikan x² − 2 dengan adjungsi √2. 2. Bandingkan dengan konstruksi F_{p²} = F_p[x]/(f(x)) di Buku 32. 3. Peta geometris titik (x, y) di Z² menuju Buku 33.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x² − 2 tak teruraikan di Q[x] menghasilkan Q(√2); di F₅[x], x² − 2 juga tak teruraikan sehingga F₅[x]/(x² − 2) membangun lapangan hingga F₂₅ dengan 25 elemen! Latihan: periksa apakah x² − 2 terurai di F₇[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi teknis Buku 32 dan 33.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Blueprint Buku 31 sekaligus transisi langsung ke Buku 32 (Alaca &amp; Williams, 2004; Stewart &amp; Tall, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap x² − 2 tak teruraikan di semua lapangan F_p (faktanya di F₇, 3² = 9 ≡ 2 mod 7).</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Alaca, Ş., &amp; Williams, K. S. (2004). <em>Introductory Algebraic Number Theory</em>. Cambridge University Press. ISBN 978-0-521-54011-7. URL: https://www.cambridge.org/core/books/introductory-algebraic-number-theory/9F53B233CD4D717B1A31ECD117FFEA7D</li>
  <li>Stewart, I., &amp; Tall, D. (2025). <em>Algebraic Number Theory and Fermat's Last Theorem</em> (5th ed.). Chapman &amp; Hall / Routledge. ISBN 978-1-032-61093-1. URL: https://www.routledge.com/Algebraic-Number-Theory-and-Fermats-Last-Theorem/Stewart-Tall/p/book/9781032610931</li>
  <li>Lidl, R., &amp; Niederreiter, H. (2008). <em>Finite Fields</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-06567-2. URL: https://www.cambridge.org/gb/universitypress/subjects/mathematics/algebra/finite-fields-2nd-edition</li>
</ol>
